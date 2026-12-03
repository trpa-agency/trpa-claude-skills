# Handoff

**Last updated:** 2026-12-03 by Mason Bindl with Claude
**Branch:** main
**Handed to:** nobody yet

## Where it stands

Sixteen skills are in the marketplace. Today adds `trpa-data-validation`, built from the Dec. 3, 2026 design note: a QA loop that reads a repo's memory and code, tunes itself in the project's `docs/VALIDATION.md`, checks code against claims and data against code, scores findings (Definite error, Likely error, Likely correct), and writes a lead summary. It carries `scripts/profile_data.py` (standard library; null, blank, whitespace, N/A tokens, padded values, mixed types, APN format by county, year checks, year over year by group), tested on a synthetic CSV with planted problems. APN patterns and parcel baselines in `references/` were verified against maps.trpa.org on Dec. 3. It has not been run on a live project yet.

The 2026-10-28 `trpa-storymap-to-webpage` work and the 2026-10-26 `trpa-monitoring-dashboard` and `ltinfo-platform` work stand.

## Next steps

1. Run `trpa-data-validation` end to end on a live pipeline. The residential units pipeline is the best first test: it has known spatial nulls, the 2023 to 2025 unit deficit, and `PARCEL_SPLIT` APNs. Fix gaps, then build `dist/trpa-data-validation.zip` and upload to claude.ai and Cowork.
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
