# Validation

Project tuning for the `trpa-data-validation` skill. The skill reads this file on every run. Edit it here, not in the skill.

**Project lead:** <name, role>
**Summary readers:** <who gets the lead summary>
**Last tuned:** <YYYY-MM-DD>

## Expected values

| Number | Expected | Tolerance | Source of the expectation |
|---|---|---|---|
| <headline metric> | <value> | <percent or absolute> | <last report, memo, source system> |

## Year over year

**Flag changes larger than:** 10 percent
**Expected changes:** <year, what changed, why: a definition change, a new allocation release, a jurisdiction recoding>

## Sources of truth

| Input | Must match | Key | Tolerance |
|---|---|---|---|
| <input table> | <endpoint or table> | <key> | <tolerance> |

## Known exceptions

Things that look like errors and are not. Each one needs a reason and, if possible, a test that proves it stays bounded.

- <exception, reason, how many rows>

## Tests

| Test | Asserts | Behavior | Decided |
|---|---|---|---|
| <name> | <what> | fail / warn / log | <YYYY-MM-DD> |

## Edge cases

| Scenario | Realistic | Covered by |
|---|---|---|
| <scenario> | yes / no | <test or none> |

## Open items

- <expected values not yet known, questions for the lead>
