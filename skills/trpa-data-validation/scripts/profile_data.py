"""Profile a CSV for the trpa-data-validation skill.

Counts real nulls, empty strings, whitespace only strings, N/A style tokens,
padded values, and mixed types per column; checks APN format by county and
year values (El Dorado by year: 2-digit last segment before 2018, 3-digit
from 2018); flags one parcel listed under two APN spellings in the same year;
and, given a year and value column, totals by year with the year over year
change. With --wide it reads analyst style files with one column per year
(APN, 2012 Final, 2013 Final, ...) and also reports leading, trailing, and
interior blanks per row.

Standard library only. Runs under arcgispro-py3 or any Python 3.9 or later.

Usage:
    python profile_data.py data.csv
    python profile_data.py data.csv --apn-col APN --county-col COUNTY
    python profile_data.py data.csv --year-col YEAR --value-col UNITS --group-col JURISDICTION --yoy-threshold 10
    python profile_data.py data.csv --json profile.json
    python profile_data.py Final2026_Residential.csv --wide --apn-col APN

CSV has no real null, so an empty field is reported as "empty". A field that
holds only spaces is reported as "whitespace". When a CSV came from a
geodatabase or pandas, empty usually means the source was null.
"""

import argparse
import csv
import datetime
import json
import re
import sys
from collections import Counter, defaultdict

NA_TOKENS = {"n/a", "na", "null", "none", "nan", "-", "--", "#n/a", "nil", "unknown", "tbd"}

EL_PAD_YEAR = 2018  # El Dorado added a leading zero to the last APN segment
EL_OLD = r"\d{3}-\d{3}-\d{2}"
EL_NEW = r"\d{3}-\d{3}-\d{3}"
APN_PATTERNS = {
    "EL": EL_NEW,
    "PL": r"\d{3}-\d{3}-\d{3}",
    "CSLT": EL_NEW,
    "DG": r"\d{4}-\d{2}-\d{3}-\d{3}",
    "WA": r"\d{3}-\d{3}-\d{2}",
    "CC": r"\d{3}-\d{3}-\d{2}",
}
ANY_APN = re.compile("^(?:" + "|".join(sorted(set(APN_PATTERNS.values()))) + ")$")
COUNTY_ALIASES = {
    "EL DORADO": "EL", "ELDORADO": "EL", "PLACER": "PL", "DOUGLAS": "DG",
    "WASHOE": "WA", "CARSON CITY": "CC", "CARSON": "CC", "SOUTH LAKE TAHOE": "CSLT",
}
YEAR_RE = re.compile(r"^\d{4}$")
INT_RE = re.compile(r"^[+-]?\d+$")
FLOAT_RE = re.compile(r"^[+-]?(\d+\.\d*|\.\d+|\d+)([eE][+-]?\d+)?$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}([ T].*)?$")
WIDE_YEAR_RE = re.compile(r"(?<!\d)((?:19|20)\d{2})(?!\d)")
THREE_SEG_RE = re.compile(r"^(\d{3})-(\d{3})-(\d{2,3})$")
MAX_EXAMPLES = 5


def apn_pattern(county, year):
    """Return the regex an APN must match, or None when the county is unknown."""
    if county in ("EL", "CSLT"):
        if year is None:
            return "(?:" + EL_OLD + "|" + EL_NEW + ")"
        return EL_OLD if year < EL_PAD_YEAR else EL_NEW
    return APN_PATTERNS.get(county)


def canonical_three_segment(apn):
    """Pad a NNN-NNN-NN APN to NNN-NNN-0NN so two spellings of one parcel collide."""
    m = THREE_SEG_RE.match(apn)
    return f"{m.group(1)}-{m.group(2)}-{m.group(3).zfill(3)}" if m else apn


def read_records(path, args):
    """Yield (columns, records). With --wide, melt year columns into YEAR and VALUE."""
    fh = open(path, newline="", encoding="utf-8-sig")
    reader = csv.DictReader(fh)
    columns = reader.fieldnames or []
    if not args.wide:
        return fh, columns, reader
    year_cols = [(c, int(WIDE_YEAR_RE.search(c).group(1))) for c in columns if WIDE_YEAR_RE.search(c)]
    if not year_cols:
        sys.exit(f"--wide: no column names with a four digit year in {path}. Columns: {', '.join(columns)}")
    id_cols = [c for c in columns if c not in dict(year_cols)]
    args.year_col = args.year_col or "YEAR"
    args.value_col = args.value_col or "VALUE"
    args.wide_year_cols = [c for c, _ in year_cols]

    def melt():
        for row in reader:
            base = {c: row.get(c) for c in id_cols}
            cells = [(y, row.get(c)) for c, y in year_cols]
            blanks = [(row.get(c) or "").strip() == "" for c, _ in year_cols]
            for y, value in cells:
                rec = dict(base)
                rec[args.year_col] = str(y)
                rec[args.value_col] = value
                yield rec, blanks
    return fh, id_cols + [args.year_col, args.value_col], melt()


def kind_of(value):
    if INT_RE.match(value):
        return "integer"
    if FLOAT_RE.match(value):
        return "number"
    if DATE_RE.match(value):
        return "date"
    return "text"


def to_number(value):
    try:
        return float(value.replace(",", ""))
    except (ValueError, AttributeError):
        return None


def add_example(bucket, value):
    if len(bucket) < MAX_EXAMPLES and value not in bucket:
        bucket.append(value)


def profile(path, args):
    fh, columns, reader = read_records(path, args)
    with fh:
        for needed in (args.apn_col, args.county_col, args.year_col, args.value_col, args.group_col):
            if needed and needed not in columns:
                sys.exit(f"Column {needed!r} not in {path}. Columns: {', '.join(columns)}")

        stats = {
            c: {"empty": 0, "whitespace": 0, "na_token": Counter(), "padded": 0,
                "kinds": Counter(), "distinct": set(), "examples": defaultdict(list)}
            for c in columns
        }
        apn = {"checked": 0, "bad_format": 0, "duplicates": 0, "examples": [], "unknown_county": Counter()}
        apn_seen = Counter()
        year_bad = {"count": 0, "examples": []}
        totals = defaultdict(float)
        group_totals = defaultdict(float)
        value_unparsed = 0
        value_blank = 0
        collisions = defaultdict(set)  # (canonical, year) -> raw spellings with a value
        wide_blanks = {"rows": 0, "all_blank_rows": 0, "leading": 0, "trailing": 0, "interior": 0,
                       "interior_examples": [], "all_blank_examples": []}
        this_year = datetime.date.today().year
        rows = 0

        for item in reader:
            row, blanks = item if args.wide else (item, None)
            rows += 1
            if blanks is not None and row[args.year_col] == str(WIDE_YEAR_RE.search(args.wide_year_cols[0]).group(1)):
                key = (row.get(args.apn_col) or "").strip() if args.apn_col else f"row {wide_blanks['rows'] + 2}"
                wide_blanks["rows"] += 1
                filled = [i for i, b in enumerate(blanks) if not b]
                if not filled:
                    wide_blanks["all_blank_rows"] += 1
                    add_example(wide_blanks["all_blank_examples"], key)
                else:
                    wide_blanks["leading"] += filled[0]
                    wide_blanks["trailing"] += len(blanks) - 1 - filled[-1]
                    interior = sum(blanks[filled[0]:filled[-1] + 1])
                    if interior:
                        wide_blanks["interior"] += interior
                        add_example(wide_blanks["interior_examples"], key)
            for c in columns:
                raw = row.get(c)
                s = stats[c]
                if raw is None or raw == "":
                    s["empty"] += 1
                    continue
                if raw.strip() == "":
                    s["whitespace"] += 1
                    add_example(s["examples"]["whitespace"], repr(raw))
                    continue
                stripped = raw.strip()
                if stripped.lower() in NA_TOKENS:
                    s["na_token"][stripped] += 1
                    continue
                if stripped != raw:
                    s["padded"] += 1
                    add_example(s["examples"]["padded"], repr(raw))
                s["kinds"][kind_of(stripped)] += 1
                if len(s["distinct"]) <= 1000:
                    s["distinct"].add(stripped)

            if args.apn_col:
                value = (row.get(args.apn_col) or "").strip()
                if value:
                    apn["checked"] += 1
                    year_key = (row.get(args.year_col) or "").strip() if args.year_col else ""
                    apn_seen[(value, year_key)] += 1
                    year_num = int(year_key[:4]) if YEAR_RE.match(year_key[:4]) and len(year_key) in (4, 6) else None
                    pattern = None
                    if args.county_col:
                        county = (row.get(args.county_col) or "").strip().upper()
                        county = COUNTY_ALIASES.get(county, county)
                        pattern = apn_pattern(county, year_num)
                        if pattern is None:
                            apn["unknown_county"][county or "(blank)"] += 1
                    ok = re.fullmatch(pattern, value) if pattern else ANY_APN.match(value)
                    carries = True
                    if args.value_col:
                        number = to_number((row.get(args.value_col) or "").strip())
                        carries = bool(number)
                    if carries:
                        collisions[(canonical_three_segment(value), year_key)].add(value)
                    if not ok:
                        apn["bad_format"] += 1
                        add_example(apn["examples"], value)

            if args.year_col:
                value = (row.get(args.year_col) or "").strip()
                if value:
                    year_text = value[:-2] if value.endswith(".0") else value
                    if not YEAR_RE.match(year_text) or not (args.min_year <= int(year_text) <= this_year + 1):
                        year_bad["count"] += 1
                        add_example(year_bad["examples"], value)
                    elif args.value_col:
                        cell = (row.get(args.value_col) or "").strip()
                        number = to_number(cell)
                        if cell == "":
                            value_blank += 1
                        elif number is None:
                            value_unparsed += 1
                        else:
                            totals[int(year_text)] += number
                            if args.group_col:
                                group = (row.get(args.group_col) or "").strip() or "(blank)"
                                group_totals[(group, int(year_text))] += number

    if args.apn_col:
        apn["duplicates"] = sum(n - 1 for n in apn_seen.values() if n > 1)
        apn["duplicate_examples"] = [k[0] + (f" ({k[1]})" if k[1] else "") for k, n in apn_seen.most_common(MAX_EXAMPLES) if n > 1]
        apn["unknown_county"] = dict(apn["unknown_county"])
        hits = {k: v for k, v in collisions.items() if len(v) > 1}
        apn["spelling_collisions"] = len(hits)
        apn["spelling_collision_examples"] = sorted(
            {" | ".join(sorted(v)) for v in hits.values()})[:MAX_EXAMPLES]
        apn["spelling_collision_years"] = sorted({k[1] for k in hits})

    report = {"file": path, "rows": rows, "columns": {}}
    for c, s in stats.items():
        kinds = dict(s["kinds"])
        report["columns"][c] = {
            "empty": s["empty"],
            "whitespace_only": s["whitespace"],
            "na_tokens": dict(s["na_token"]),
            "padded": s["padded"],
            "types": kinds,
            "mixed_types": len({"number" if k == "integer" else k for k in kinds}) > 1,
            "distinct": len(s["distinct"]) if len(s["distinct"]) <= 1000 else "over 1000",
            "examples": {k: v for k, v in s["examples"].items()},
        }
    if args.apn_col:
        report["apn"] = apn
    if args.year_col:
        report["year"] = year_bad
    if args.wide:
        report["wide_blanks"] = wide_blanks
    if args.value_col:
        report["value_blank"] = value_blank
        report["value_unparsed"] = value_unparsed
    if args.value_col and totals:
        report["year_over_year"] = yoy(totals, args.yoy_threshold)
        if args.group_col:
            by_group = defaultdict(dict)
            for (group, year), total in group_totals.items():
                by_group[group][year] = total
            report["year_over_year_by_group"] = {g: yoy(t, args.yoy_threshold) for g, t in sorted(by_group.items())}
    return report


def yoy(totals, threshold):
    out = []
    previous = None
    for year in sorted(totals):
        total = totals[year]
        entry = {"year": year, "total": round(total, 4), "change": None, "percent": None, "flag": False}
        if previous is not None:
            entry["change"] = round(total - previous, 4)
            if previous != 0:
                entry["percent"] = round((total - previous) / abs(previous) * 100, 1)
                entry["flag"] = abs(entry["percent"]) > threshold
            else:
                entry["flag"] = total != 0
        out.append(entry)
        previous = total
    return out


def print_report(r, threshold):
    print(f"File: {r['file']}  Rows: {r['rows']:,}")
    print()
    print(f"{'column':<30} {'empty':>7} {'spaces':>7} {'N/A tok':>8} {'padded':>7}  types")
    for c, s in r["columns"].items():
        na = sum(s["na_tokens"].values())
        types = ", ".join(f"{k} {v:,}" for k, v in s["types"].items())
        mark = "  MIXED" if s["mixed_types"] else ""
        print(f"{c[:30]:<30} {s['empty']:>7,} {s['whitespace_only']:>7,} {na:>8,} {s['padded']:>7,}  {types}{mark}")
    print()
    issues = []
    for c, s in r["columns"].items():
        forms = [n for n, v in (("empty", s["empty"]), ("whitespace", s["whitespace_only"]),
                                ("N/A tokens", sum(s["na_tokens"].values()))) if v]
        if len(forms) > 1:
            issues.append(f"{c}: missing values stored {len(forms)} ways ({', '.join(forms)})")
        if s["whitespace_only"]:
            issues.append(f"{c}: {s['whitespace_only']:,} whitespace only values, examples {s['examples'].get('whitespace')}")
        if s["na_tokens"]:
            issues.append(f"{c}: N/A style text {s['na_tokens']}")
        if s["padded"]:
            issues.append(f"{c}: {s['padded']:,} values with leading or trailing spaces, examples {s['examples'].get('padded')}")
        if s["mixed_types"]:
            issues.append(f"{c}: mixed types {s['types']}")
    if "apn" in r:
        a = r["apn"]
        if a["bad_format"]:
            issues.append(f"APN: {a['bad_format']:,} of {a['checked']:,} do not match the county format, examples {a['examples']}")
        if a["duplicates"]:
            issues.append(f"APN: {a['duplicates']:,} duplicate rows (per year when a year column is given), examples {a['duplicate_examples']}")
        if a.get("spelling_collisions"):
            issues.append(f"APN: {a['spelling_collisions']:,} parcel and year pairs listed under two spellings, "
                          f"both carrying a value (double count risk), examples {a['spelling_collision_examples']}, "
                          f"years {a['spelling_collision_years']}")
        if a["unknown_county"]:
            issues.append(f"APN: county values with no known pattern {a['unknown_county']}")
    if r.get("year", {}).get("count"):
        issues.append(f"Year: {r['year']['count']:,} values not a plausible four digit year, examples {r['year']['examples']}")
    if r.get("value_blank"):
        issues.append(f"Value: {r['value_blank']:,} blank cells; say whether blank means 0, unknown, or not applicable")
    if r.get("value_unparsed"):
        issues.append(f"Value: {r['value_unparsed']:,} cells with text that is not a number")
    wb = r.get("wide_blanks")
    if wb and (wb["leading"] or wb["trailing"] or wb["interior"] or wb["all_blank_rows"]):
        issues.append(f"Wide rows: {wb['leading']:,} leading blanks, {wb['trailing']:,} trailing, "
                      f"{wb['interior']:,} interior (between two years with values), examples {wb['interior_examples']}")
        if wb["all_blank_rows"]:
            issues.append(f"Wide rows: {wb['all_blank_rows']:,} rows blank in every year, examples {wb['all_blank_examples']}")
    print("Findings to score:")
    for line in issues or ["none"]:
        print(f"  - {line}")

    def print_yoy(rows, label=""):
        print()
        print(f"Year over year{label} (flag past {threshold} percent)")
        for e in rows:
            pct = "" if e["percent"] is None else f"{e['percent']:+.1f}%"
            change = "" if e["change"] is None else f"{e['change']:+,.2f}"
            print(f"  {e['year']}  {e['total']:>16,.2f}  {change:>14}  {pct:>8}{'  FLAG' if e['flag'] else ''}")

    if "year_over_year" in r:
        print_yoy(r["year_over_year"])
    for group, rows in r.get("year_over_year_by_group", {}).items():
        if any(e["flag"] for e in rows):
            print_yoy(rows, f", {group}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("csv")
    p.add_argument("--wide", action="store_true",
                   help="one column per year (names containing a four digit year); melted to YEAR and VALUE")
    p.add_argument("--apn-col")
    p.add_argument("--county-col", help="county code column (EL, PL, DG, WA, CC); use COUNTY, not JURISDICTION")
    p.add_argument("--year-col")
    p.add_argument("--value-col")
    p.add_argument("--group-col")
    p.add_argument("--yoy-threshold", type=float, default=10.0, help="percent change to flag, default 10")
    p.add_argument("--min-year", type=int, default=1900)
    p.add_argument("--json", help="also write the full profile to this path")
    args = p.parse_args()
    if args.value_col and not args.year_col and not args.wide:
        sys.exit("--value-col needs --year-col")

    report = profile(args.csv, args)
    print_report(report, args.yoy_threshold)
    if args.json:
        with open(args.json, "w", encoding="utf-8") as fh:
            json.dump(report, fh, indent=2, default=str)
        print(f"\nWrote {args.json}")


if __name__ == "__main__":
    main()
