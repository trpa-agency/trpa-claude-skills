# Sources of truth

The authoritative source for each entity a TRPA project commonly validates against, with baseline numbers so a routine check does not need to fetch. Full URLs, auth, and query patterns are in the `trpa-data-services` skill and its two catalogs; this file says which one wins.

The maintainer refreshes the baselines. When a run fetches a number that differs from one below, report it and leave this file alone.

## Directory

| Entity | Authoritative source | Key | Notes |
|---|---|---|---|
| Parcel geometry and APN list | maps.trpa.org `Parcels/FeatureServer/0` | `APN` | Current parcels only; retired APNs are gone |
| Parcel attributes (jurisdiction, tolerance, county) | maps.trpa.org `Parcel_Joins/FeatureServer/6` | `APN` | |
| Zoning | maps.trpa.org `Zoning/MapServer` | `ZONING_ID` | See `trpa-zoning-services` |
| Permits | LT Info Accela API, Accela Record Details | record number, `APN` | Refreshed nightly from Accela; token required |
| Development rights, banking, pool balances | LT Info `GetDevelopmentRightTransactions`, `GetBankedDevelopmentRights`, `GetDevelopmentRightPoolBalanceReport` | `APN`, transaction ID | Token required |
| Deed restrictions | LT Info `GetDeedRestrictedParcels` | `APN` | Token required |
| IPES scores, land capability | LT Info `GetParcelIPESScores`, `GetParcelsByLandCapability` | `APN` | Token required |
| EIP projects | LT Info `GetProjects` | project number | |
| Threshold evaluations | LT Info `GetThresholdEvaluations` | indicator | |
| Monitoring program data | maps.trpa.org monitoring services and the `LTInfo_Monitoring` table | per program | See `trpa-monitoring-dashboard` |

Tokens live in the project's `.env`. Never put them in this skill, in a report, or in a URL you print.

## Baselines

### Parcels, `Parcels/FeatureServer/0`, pulled Dec. 3, 2026

| Jurisdiction | Parcels |
|---|---|
| CSLT | 15,015 |
| EL (unincorporated) | 14,842 |
| PL | 15,656 |
| WA | 9,453 |
| DG | 6,262 |
| CC | 47 |
| Total | 61,275 |

Every APN matched its county format (see `conventions.md`). A project count of parcels within 0.5 percent of these is Likely correct; a larger gap needs an explanation (a date filter, a jurisdiction subset, retired parcels kept on purpose).

## To add

The full REST endpoint directory the agency maintains is to be added here as it is finished, one row per authoritative endpoint, with a baseline count and pull date for each. Keep rows to what a validation needs: the endpoint, the key, and the number to compare against.
