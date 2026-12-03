# Validation report template

Copy this shape. The first section is for the project lead and must read on its own: plain language, no file paths, no jargon. Everything after it is for whoever fixes the findings.

```
# Data validation: <project name>
**Date:** <YYYY-MM-DD>
**Reviewed by:** <person or team> with Claude (follow the repo's attribution rule; some TRPA repos ban staff names)
**Repo and commit:** <repo>, <short hash>
**Scope:** <which scripts, notebooks, and outputs>

## For the project lead

**Can these numbers go out?** Yes / Yes, with the caveats below / No, not yet

<Three to five sentences or bullets. The headline numbers and whether they match what we expected, the biggest problem if any, what changed from last year and whether it is explained, and what has to happen before release.>

| Number | This run | Expected | Last year | Status |
|---|---|---|---|---|
| <headline metric> | <value> | <value and source> | <value> | Likely correct / Likely error / Definite error |

## Findings

| # | Confidence | Area | Finding | Evidence | Suggested fix |
|---|---|---|---|---|---|
| 1 | Definite error | Data | <what is wrong> | <counts, file:line, query> | <fix> |
| 2 | Likely error | Code | ... | ... | ... |
| 3 | Likely correct | Source match | ... | ... | none |

Sort Definite errors first, then Likely errors, then Likely correct.

## Year over year

<Table from the profiler: year, total, change, percent change, flagged, explanation if found.>

## Claims checked

| Claim | Where it is made | Code | Result |
|---|---|---|---|

## Tests

Proposed, kept, and dropped, with the behavior the user chose for each (fail, warn, or log).

## Edge cases

Each scenario, whether the user marked it realistic, and the test that covers it if any.

## Not checked

What was out of reach and why (no access to a token, source down, out of scope).

## Data model

<Optional Mermaid erDiagram.>
```
