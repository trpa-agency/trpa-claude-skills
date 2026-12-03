# TRPA data conventions

What this skill checks a project against. The APN formats are verified against the live parcel layer. The null rule, field names, and year formats are the skill's proposed agency standard: TRPA has not formally adopted them, so report departures as findings for the project lead to decide, not as errors to fix on sight.

## APN formats

APN is always a string. Never store it as a number; Douglas County and many California APNs lose their leading zeros.

| County code | County | Pattern | Example |
|---|---|---|---|
| EL | El Dorado, including CSLT | `NNN-NNN-NNN` | `029-010-016` |
| PL | Placer | `NNN-NNN-NNN` | `094-340-010` |
| DG | Douglas | `NNNN-NN-NNN-NNN` | `1319-07-002-013` |
| WA | Washoe | `NNN-NNN-NN` | `048-041-03` |
| CC | Carson City | `NNN-NNN-NN` | `007-021-14` |

Verified Dec. 3, 2026 against `Parcels/FeatureServer/0` on maps.trpa.org: all 61,275 parcels match their county pattern, with no null, empty, or space padded APNs. Note that `JURISDICTION` is `CSLT` for the city while `COUNTY` stays `EL`; check APN format by `COUNTY`, not `JURISDICTION`.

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
