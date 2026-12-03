# Handoff

**Last updated:** 2026-12-03 by Mason Bindl with Claude
**Branch:** main
**Handed to:** nobody yet

## Where it stands

Sixteen skills are in the marketplace. `trpa-data-validation` (added Dec. 3, 2026 from the design note) has had its first live run, on the Parcel Development History pipeline in `trpa-agency/Reporting`. That run found a real bug: the pipeline's S02 deduplication drops 1 unit a year for 2018 to 2025, and its own QA check cannot see it. The report is in that repo at `outputs/validation/validation-report-2026-12-03.md`, with a drafted `docs/VALIDATION.md`; both are uncommitted there. The skill gaps the run exposed are fixed: El Dorado APN format is year aware (2-digit before 2018), the profiler reads wide analyst CSVs with `--wide`, counts blanks separately from bad text, and flags one parcel under two APN spellings, and SKILL.md now requires comparing totals from the raw inputs and the published layer rather than trusting a pipeline's own QA. `dist/trpa-data-validation.zip` is rebuilt.

The 2026-10-28 `trpa-storymap-to-webpage` work and the 2026-10-26 `trpa-monitoring-dashboard` and `ltinfo-platform` work stand.

## Next steps

1. Upload the rebuilt `dist/trpa-data-validation.zip` to claude.ai and Cowork. In `trpa-agency/Reporting`, answer the open items in `docs/VALIDATION.md` (project lead, whether 036-380-024 is 1 or 2 units, the 2024 and 2025 TAU decline), fix S02 and S06 per the report, and commit both files. A second live run on a different kind of pipeline (monitoring data, not parcels) would test the skill beyond APN work.
2. Add the agency REST endpoint directory to `skills/trpa-data-validation/references/sources-of-truth.md` when it is finished, with a baseline count and pull date per row.
3. Install the new skill on each machine: `/plugin marketplace update trpa-claude-skills`, then `/plugin install trpa-storymap-to-webpage@trpa-claude-skills trpa-data-validation@trpa-claude-skills`. Upload `dist/trpa-storymap-to-webpage.zip` to claude.ai and Cowork; an earlier upload of the draft never saved to the profile.
4. Run a second end-to-end test of `trpa-storymap-to-webpage` against the fixed version, ideally on "Lake Tahoe Shoreline Public Safety Facilities" (14 web maps, timelines, a slideshow). Then delete the pre-repo draft in Mason's local `Documents\GitHub\skills\` folder so only this copy remains.
5. Update installs from the 2026-10-26 work: upload `dist/trpa-monitoring-dashboard.zip` and a rebuilt `dist/ltinfo-platform.zip` to claude.ai and Cowork, which do not auto update.
6. Merge `MTB-Edits` in `trpa-agency/Monitoring` and `mtb-edits` in `trpa-agency/tools`. The monitoring skill's template copies load the kit from `https://trpa-agency.github.io/Monitoring/ltinfo/kit/`, which does not exist until that merge deploys.
7. Fix the stale design system links: the page moved from `qa/general/` to `qa/data/` in the tools repo, but `trpa-brand`, `trpa-eip-brand`, `tahoe-living-brand`, `trpa-dashboard-stack`, and the README still link `qa/general/design-system.html`. The README also has five em dashes in its skill table and two headings.
8. Install `trpa-pod` on each machine if not done, and merge `mtb-edits` in the tools repo so the pods folders and `qa/_template/` are live.
9. First real pod engagement with a proper intake doc: Long Range and Transportation Planning (TRIP is live) or Reporting and Accountability (fall reporting season).
10. Run the three eval prompts in `skills/trpa-repo-handoff/evals/` with skill-creator on a real pipeline repo.
11. Extend `trpa-dashboard-qa` into a full app verification skill (data integrity, UX states, security section, placeholder reviewer, runnable check script).
12. Create the "TRPA Skills" Project in claude.ai with project memory on, the repo link, and the maintainer instructions from `README.md`.
13. Decide whether `trpa-data-engineering` (currently an account skill) belongs in this marketplace.

## Open questions

- Who can adopt the null, blank, and N/A rule and the field naming in `trpa-data-validation/references/conventions.md` as an agency standard? Until someone does, the skill reports departures as findings, not errors.
- The story map extractor found 29 web map layers that will not load across 11 of TRPA's 38 public story maps, so those stories already show gaps. Nine are on `maps.trpa.org/server/rest/services/LTW_Base_Data/MapServer`, which was removed or renamed. Who repoints or retires those web maps? `maps.trpa.org` answers "Token Required" even for services that do not exist, so the layer URL ("Service not found") is the reliable check.
- `trpa-monitoring-dashboard` has not been run through skill-creator test prompts after the 2026-10-26 rewrite. Good prompts: "build the Streams program dashboard from the template", "add a highway noise section to the noise page", "write an Arcade popup for the noise sites".
- The Claude GitHub App was installed for trpa-agency on 2026-10-23, but a cloud session still got a 403 on push afterward. Check the app's repository access list includes this repo, then try a fresh session.
- `claude plugin validate ./skills/<skill>` fails by design (no per-plugin manifest); `claude plugin validate .` is the check. It warns that the marketplace's top-level `url` field is ignored, which is harmless.

## Blockers

- Cloud Claude sessions could not push here as of 2026-10-23; commits get applied and pushed from Mason's machine through the desktop app instead.

## Do not

- Do not restructure the marketplace into one bundled plugin. Staff already install skills one at a time; see DECISIONS 2026-10-23.
- Do not commit `evals/` folders. They are gitignored on purpose.
- Do not let `trpa-pod` and `tools/pods/README.md` drift apart. The repo playbook wins; update the skill to match.
- Do not edit the templates in `skills/trpa-monitoring-dashboard/assets/` first. Change `trpa-agency/Monitoring/ltinfo/templates/`, verify there, then recopy.
- Do not point the `trpa-storymap-to-webpage` template's example web maps at a map with a dead layer. The extractor's layer check tells you before you do.

## How to pick up

1. `git pull` on branch `main`.
2. Claude Code 2.1 or later; standard library Python 3.9 or later for the check script.
3. Open Claude Code in the repo and say "pick up this repo".
