---
name: trpa-data-validation
description: "QA and data validation review for TRPA data pipelines, notebooks, and datasets. Use this skill whenever someone asks to validate, QA, QAQC, or sanity check the data or code in a TRPA repo, or asks whether the numbers are right, before a report, dashboard refresh, or annual summary goes out. It loads the repo's own memory and code, tunes itself to the project through a short interview saved in docs/VALIDATION.md, checks that the code does what it claims and the data matches the code's conditions, flags null, blank, whitespace, and N/A ambiguity, checks APN, field name, and year conventions, compares counts to sources of truth on maps.trpa.org and LT Info, flags year over year anomalies, proposes tests and edge cases for the user to accept or reject, scores every finding by confidence, and writes a summary for the project lead. Trigger on: validate this data, QA the pipeline, QAQC, check my numbers, do these totals look right, data validation, review this ETL, null vs blank."
---

# TRPA data validation

A structured QA loop for TRPA data work. It reads the project, learns what the numbers should be, checks the code and the data against each other and against the agency's sources of truth, and ends with a short report a project lead can act on.

This skill is read only for the people using it. Do not edit it to fit a project. Project tuning goes in the project repo at `docs/VALIDATION.md`, which travels with the code and is read on every run.

Two rules hold throughout:

- Every finding gets a confidence level (see below). A finding without one is not done.
- Show the numbers. A finding says what was counted, where, and what was expected.

## Confidence levels

| Level | Meaning | Example |
|---|---|---|
| Definite error | Proven by the data or code; no reasonable reading makes it correct | 312 APNs in El Dorado County do not match `NNN-NNN-NNN`; a filter uses `>` where the method says "at least" |
| Likely error | The evidence points to a problem, but a person with project knowledge could explain it | Units drop 18 percent from 2024 to 2025 with no matching note in the changelog |
| Likely correct | Checked and consistent, with a stated assumption | Parcel count matches the source within 0.1 percent, assuming the source was pulled the same day |

Anything you could not check is listed under "Not checked" in the report with the reason. Do not score it.

## The loop

Run the steps in order. Steps 1 and 2 happen once per project; later runs start at step 3 unless `docs/VALIDATION.md` is missing or the user asks to retune.

### 1. Load the project

Read, in this order, whatever exists:

1. `CLAUDE.md`, `docs/CONTEXT.md`, `docs/HANDOFF.md` (the repo memory from `trpa-repo-handoff`)
2. `docs/VALIDATION.md` (this skill's project tuning)
3. `docs/METHODS.md` and `docs/CHANGELOG.md` (from `trpa-data-engineering`). Older repos keep these elsewhere, often `Methods.md` inside the pipeline folder, plus known issues notes next to the QA data; search for them.
4. The config (`config.yaml`, or `config.py` in older pipelines), then `scripts/` or `steps/`, then `notebooks/`, in run order
5. The output files the code writes, from the paths in the config, and any QA tables the pipeline writes about itself
6. `git log` since the last QA output was written, so you know whether those QA tables still describe the current code

Build a short inventory before checking anything: inputs (with their source system), each transform step, outputs, and the claims the repo makes about them. A claim is any sentence in a docstring, comment, README, METHODS.md, or the user's own words that says what the code does or what the data contains ("drops retired parcels", "one row per APN per year", "units are deed restricted only").

### 2. Tune to the project

If `docs/VALIDATION.md` does not exist, copy `assets/VALIDATION.md` into the repo and fill what the repo already tells you. Then ask for the rest in one message, grouped, and wait:

- Who is the project lead, and who reads the summary?
- Which numbers should come out, and from where do you know them (last year's report, a board memo, a source system)?
- What changes year to year are expected (a new allocation release, a jurisdiction joining, a definition change)?
- Known exceptions that are not errors (for example, `PARCEL_SPLIT` APNs that need parent to successor mapping).
- Which source of truth each input should match.

Write the answers into `docs/VALIDATION.md`. Do not invent expected values; leave a placeholder and list it as an open item.

### 3. Check the code against its claims

For each claim in the inventory, read the code that implements it and decide whether it does what it says. Look hardest at:

- Filters and comparisons: `>` versus `>=`, `!=` against null (SQL and pandas both drop nulls silently), string compares against values with trailing spaces.
- Joins: key type mismatches (APN as number loses leading zeros), many to one joins that multiply rows, left joins whose unmatched rows are never counted.
- Aggregations: sums over columns that mix units, counts that include nulls or duplicates.
- Year handling: fiscal versus calendar year, a year parsed from a date in the wrong time zone, hardcoded years.
- Silent drops: `dropna`, `drop_duplicates`, `inner` joins, `fillna(0)` on a coerced column, and `try` blocks that swallow errors. Every drop should be counted and logged in the unit that matters (units or dollars, not only rows).
- Deduplication rules: `max` or `first` over duplicate keys is only safe when one of the duplicates is a placeholder. When both carry a value, units disappear. Find the case in the data before scoring it.
- The pipeline's own QA: find what each self check compares. A reconciliation that compares the output to the pipeline's own intermediate frame is circular and cannot see anything lost before that frame. The total to compare against is the one computed from the raw input files.

Record each claim as checked with a confidence level, quoting the file and line.

### 4. Check the data against the code

Run the profiler on every input and output table:

```
python scripts/profile_data.py <file.csv> [--apn-col APN --county-col COUNTY] [--year-col YEAR --value-col UNITS --group-col JURISDICTION] [--json out.json]
python scripts/profile_data.py <analyst.csv> --wide --apn-col APN
```

Use `--wide` for analyst files with one column per year (`APN, 2012 Final, 2013 Final, ...`): it melts the year columns into `YEAR` and `VALUE` and also counts, per row, leading blanks (the parcel did not exist yet), trailing blanks, blanks between two years that have values, and rows blank in every year.

It is standard library Python and runs under `arcgispro-py3`. For a feature class or SDE table, export to CSV first (`arcpy.conversion.ExportTable`) or read it with pandas and write a CSV. It reports, per column:

- Real nulls, empty strings, whitespace only strings, and N/A style tokens (`N/A`, `NA`, `null`, `None`, `-`, `0` in a text column), counted separately, because they mean different things and filters treat them differently.
- Leading or trailing whitespace on otherwise valid values.
- Mixed types in one column.
- APN format by county and, for El Dorado, by year, using the patterns in `references/conventions.md`.
- One parcel listed under two APN spellings in the same year with a value on both (`036-380-24` and `036-380-024`), which a pipeline either double counts or silently deduplicates.
- Blank value cells separately from text that is not a number.
- Year values that are not four digit years, or fall outside a plausible range.
- With `--year-col` and `--value-col`, totals by year (and by group) with the year over year percent change. Changes past the threshold in `docs/VALIDATION.md` (default 10 percent) are flagged.

Then confirm the data meets the conditions the code imposes. If the code filters to `STATUS = 'Active'`, the output should have no other status. If the code claims one row per APN per year, count duplicates.

### 5. Check against sources of truth

`references/sources-of-truth.md` names the authoritative source for each common entity and holds baseline counts, so routine checks do not need to fetch. When the check needs current data (a parcel list, APNs flagged as retired or split), pull only the fields you need from the endpoint listed there, with the query patterns in the `trpa-data-services` skill. Compare counts, key coverage (keys in the output missing from the source and the reverse), and a sample of attribute values.

Do these two comparisons on every run, because a pipeline's own QA tables cannot catch them:

1. **Raw inputs against the output.** Recompute the headline totals straight from the raw input files (the profiler's year totals do this) and compare them to the output, year by year. Do not take the totals from the pipeline's QA tables; they may share the pipeline's bugs.
2. **Local output against the published copy.** When the output is also published (a maps.trpa.org service, an LT Info table, an AGOL layer), compare the two year by year. A difference means someone edited one of them by hand, or the local QA tables are stale. Check `last_edited_date` on the differing rows and the git log for the date, and find out whether the code would undo the edit on the next run. A hand fix that the code reverses is a Definite error in the code.

When a fetch returns numbers that differ from the baselines in `references/sources-of-truth.md`, say so in the report. Do not edit this skill; the maintainer refreshes the baselines.

### 6. Expected values and year over year

Compare every headline number to its expected value from `docs/VALIDATION.md`. Then look at the year over year table from step 4. For each flagged change, check the changelog, the expected changes list, and the code history (`git log -p` on the transform) before scoring it. An unexplained swing is a Likely error, not a Definite one.

### 7. Propose tests, then ask how they should work

Propose a short list of tests that would catch the problems this project is prone to, drawn from what you found. For each, give what it asserts and why. Then ask the user, in one message, which to keep and how each should behave: hard fail, warning, or logged count. Write the kept tests to `tests/test_validation.py` with pytest (it ships with `arcgispro-py3`), reading paths from `config.yaml`. Record the decisions in `docs/VALIDATION.md` under Tests.

Good TRPA defaults to propose: APN format and uniqueness per year, no whitespace only strings in key fields, row counts within a tolerance of the source, totals within a tolerance of last year unless an expected change explains it, every dropped row counted in the log.

### 8. Pressure test edge cases

List realistic ways the pipeline could produce a wrong number without failing: a parcel split mid year, a jurisdiction recoding its APNs, a source service returning 1,000 rows because pagination broke, an Accela status value nobody has seen before, a null year on a new record. Ask the user to mark each realistic or not. Add the realistic ones to `docs/VALIDATION.md` under Edge cases, and propose a test for each one that matters.

### 9. Write the report

Use `references/report-template.md`. The top section is for the project lead: plain language, the three to five things that matter, and whether the numbers can go out. Details, file references, and the full findings table follow. Save it as `outputs/validation/validation-report-YYYY-MM-DD.md` and tell the user the path.

### Optional: schema diagram

When the user asks, or when the inventory has more than four tables, draw the data model as a Mermaid `erDiagram` in the report: tables, keys, and join cardinality as the code actually uses them. Mark joins where the cardinality you observed differs from what the code assumes.

## Conventions

`references/conventions.md` holds the agency conventions this skill checks: APN formats by county, field names, year formats, and the null, blank, and N/A rule. Flag departures as findings; do not rewrite a project's data to fix them unless the user asks.

## Pairs with

- `trpa-data-services` for endpoint URLs and query patterns
- `trpa-data-engineering` for pipeline structure, METHODS.md, and CHANGELOG.md
- `trpa-repo-handoff` for the repo memory this skill reads first; record the run in HANDOFF.md
- `trpa-dashboard-qa` for the presentation checks once the data passes
