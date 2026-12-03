# TRPA data conventions

What this skill checks a project against. The APN formats are verified against the live parcel layer. The null rule, field names, and year formats are the skill's proposed agency standard: TRPA has not formally adopted them, so report departures as findings for the project lead to decide, not as errors to fix on sight.

## APN formats

APN is always a string. Never store it as a number; Douglas County and many California APNs lose their leading zeros.

| County code | County | Pattern | Example |
|---|---|---|---|
| EL | El Dorado, including CSLT, 2018 and later | `NNN-NNN-NNN` | `029-010-016` |
| EL | El Dorado, including CSLT, before 2018 | `NNN-NNN-NN` | `080-155-11` |
| PL | Placer, every year | `NNN-NNN-NNN` | `094-340-010` |
| DG | Douglas | `NNNN-NN-NNN-NNN` | `1319-07-002-013` |
| WA | Washoe | `NNN-NNN-NN` | `048-041-03` |
| CC | Carson City | `NNN-NNN-NN` | `007-021-14` |

El Dorado County added a leading zero to the last segment in 2018 (`080-155-11` became `080-155-011`). Historical data keeps the old form for 2012 to 2017, so the El Dorado check depends on the record's year. With no year column, accept either form for El Dorado and say so in the report. The same parcel under both forms in one year is a double count; see the Parcel Development History pipeline in `trpa-agency/Reporting`, where `canonical_apn()` in `utils.py` pads the old form.

Verified Dec. 3, 2026: all 61,275 parcels on `Parcels/FeatureServer/0` match their county pattern, with no null, empty, or space padded APNs; on the multi-year `Cumulative_Accounting/MapServer/0` layer (855,301 rows, 2012 to 2025) El Dorado follows the year rule with zero exceptions and Placer is 3-digit in every year. Note that `JURISDICTION` is `CSLT` for the city while `COUNTY` stays `EL`; check APN format by `COUNTY`, not `JURISDICTION`.

Common departures to flag:

- Dashes missing (`029010016`) or extra spaces (`029-010-016 `)
- Leading zeros dropped (`29-010-16`), usually from a numeric round trip through Excel
- California APNs with a fourth segment or a suffix from Accela
- `PARCEL_SPLIT` or retired APNs carried forward without a successor mapping

## Null, blank, and N/A

One rule, applied everywhere:

| Situation | Store | Not |
|---|---|---|
| Value unknown or not collected | real null | empty string, `N/A`, `0`, `-`, `None` as text |
| Value known not to apply (a field that has no meaning for this record) | real null, with the reason in a separate status or note field when it matters | `N/A` text in the value field |
| Value known to be zero | `0` in a numeric field | null |
| Text field that is intentionally empty | real null | empty string or spaces |

Why: a real null is the only form every tool (SQL, pandas, arcpy, Arcade, Plotly) treats as missing. Empty strings, spaces, and `N/A` text pass `IS NOT NULL` filters, count as values, and sort as data. Whitespace only strings are the worst case because they look empty in every viewer and are not.

Some layers use null to mean something specific, such as `TOWN_CENTER` null for a parcel outside every town center. That is a known exception, not missing data: record it in the project's `docs/VALIDATION.md` so a completeness check does not flag it, and suggest a yes or no field when the meaning matters to readers.

Report each form as its own count. When a column mixes forms, the finding is a Definite error if the code filters or counts on that column, and a Likely error otherwise.

## Field names

- Upper snake case in geodatabases and services: `APN`, `TAX_YEAR`, `UNITS_RESIDENTIAL`. This matches the existing maps.trpa.org services.
- No spaces, no leading digits, 30 characters or fewer. Shapefile exports cut names at 10, so avoid shapefiles for anything that will be validated.
- The same concept keeps the same name across tables: `APN`, not `APN` in one and `Parcel_APN` in another. Flag drift across a project's tables.
- Year fields end in `_YEAR` or are named `YEAR`. Date fields end in `_DATE`.

## Years and dates

- Years are four digit integers (`2025`), never text, never two digit, never `2025.0`.
- Say which year it is: calendar year by default, fiscal year only with an `FY_` prefix and the fiscal year boundaries stated in METHODS.md.
- Dates are ISO 8601 (`2025-07-01`) in CSV and text. In geodatabases use a Date field.
- Plausible ranges: parcel and permit years 1900 to the current year; monitoring years from the program start in METHODS.md. Anything outside is a finding.
