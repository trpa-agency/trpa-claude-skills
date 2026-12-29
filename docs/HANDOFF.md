# Handoff

**Last updated:** 2026-12-29 by Mason Bindl with Claude
**Branch:** main
**Handed to:** nobody yet

## Where it stands

Nineteen skills are in the marketplace. `laws-of-ux` (added Dec. 29, 2026) turns the Laws of UX collection into decision rules and a severity-ranked review format for TRPA pages. It is one SKILL.md with original wording, because the source site is licensed CC BY-NC-ND 4.0. It passed `claude plugin validate .` and was fast-forward merged to main on Dec. 29, 2026. Three skill-creator test prompts ran the same day (review a dashboard, place a year filter, build a parcel lookup form), from code only, with no browser and the companion skills off. Round one compared the skill with no skill: 27 of 29 checks each, so no measured gain. Two gaps showed (the review went past its eight finding cap with a side list, and the year filter answer ran half again as long), and the skill was edited for both: the cap is now firm with a Left out line, and a third mode, Advise, answers design questions in about 300 words. Round two, five clean runs of the edited skill: 50 of 50 checks, reviews of exactly eight findings, and year filter answers of 360 and 338 words against 628. Two round two runs were thrown out and rerun because they listed the skill folder and saw the grader file names; test runs should get a copy of the skill with no `evals/` beside it. Mason has not reviewed the outputs. Results are in `skills/laws-of-ux-workspace/` and the test cases in `skills/laws-of-ux/evals/`, both gitignored. `dist/laws-of-ux.zip` is built and matches the committed SKILL.md.

`trpa-connecting-tahoe-brand` (added Dec. 22, 2026, merged to main the same day through pull request 1, which also carried the README install commit) is the brand skill for transportation plan and outreach sites that carry the Connecting Tahoe logo. It was built from the Connecting Tahoe section of the design system page, the `data-brand="connecting-tahoe"` token layer, and the TSMO Plan site (`trpa-agency/TSMO`). It carries the six guide colors with their text steps, contrast ratios computed with `contrast.py`, the white header, page patterns, a schedule pattern, a chart colorway and Plotly layout, both logos, and `assets/page-template.html`, which was previewed at desktop and phone widths and passes the static scan. Three skill-creator test prompts ran with the skill (build an outreach page, restyle a chart, route a staff tool to the agency brand) and all three met their expected outcome; no baseline runs or viewer review were done. The routing test caught one error, now fixed: agency map tools use a white header, not navy. `trpa-brand`, `trpa-dashboard-stack`, `trpa-dashboard-qa`, and `trpa-accessibility/references/brand-contrast.md` now point to the new skill, and `dist/` zips for all five are rebuilt. The two TRPA logo files in `trpa-brand/logos/` were JPEGs with a black background under a `.png` name since the first commit; they are replaced with the transparent PNGs from `trpa-agency/tools/assets/`. In the tools repo, the design system page, the token file comment, and the repo note now name the new skill (branch `mtb-edits`, pushed, not yet merged to main, so the live page still says there is no skill).

`trpa-accessibility` (added Dec. 18, 2026) sets WCAG 2.2 AA as the agency target and carries a static scanner (`a11y_check.py`), an axe-core browser runner (`axe_run.js`), a contrast calculator, every brand color checked for contrast, stack patterns, a manual check list, an audit report template, and an accessibility statement. It has not been through skill-creator test prompts yet. Its first scan of `trpa-agency/tools` (45 pages) found 41 failures, mostly Calcite switches and selects wrapped in native labels, plus focus outlines removed with no replacement, one page without `lang`, and one unlabeled textarea. The token stylesheet in that repo has five text pairs under 4.5:1, listed in the skill's `references/brand-contrast.md`. `trpa-dashboard-qa` now points to the new skill, and the stack skill's claim that TRPA Blue fails on white is corrected (it passes at 4.89; EIP Blue is the one at 4.45). `dist/` zips for the three changed skills are rebuilt.

`trpa-data-validation` (added Dec. 3, 2026 from the design note) has had its first live run, on the Parcel Development History pipeline in `trpa-agency/Reporting`. That run found a real bug: the pipeline's S02 deduplication drops 1 unit a year for 2018 to 2025, and its own QA check cannot see it. The report is in that repo at `outputs/validation/validation-report-2026-12-03.md`, with a drafted `docs/VALIDATION.md`; both are uncommitted there. The skill gaps the run exposed are fixed: El Dorado APN format is year aware (2-digit before 2018), the profiler reads wide analyst CSVs with `--wide`, counts blanks separately from bad text, and flags one parcel under two APN spellings, and SKILL.md now requires comparing totals from the raw inputs and the published layer rather than trusting a pipeline's own QA. `dist/trpa-data-validation.zip` is rebuilt.

The 2026-10-28 `trpa-storymap-to-webpage` work and the 2026-10-26 `trpa-monitoring-dashboard` and `ltinfo-platform` work stand.

## Next steps

1. Review the round two `laws-of-ux` outputs in `skills/laws-of-ux-workspace/laws-of-ux-review-round-2.html` and say whether leaving 10 to 12 smaller issues out of each review is right. Retest the review mode on a real tools page with a browser and the companion skills on, since the planted fixtures were too easy. Then install it on each machine (`/plugin marketplace update trpa-claude-skills`, then `/plugin install laws-of-ux@trpa-claude-skills`) and upload the rebuilt `dist/laws-of-ux.zip` to claude.ai and Cowork.
2. Install `trpa-connecting-tahoe-brand` on each machine (`/plugin marketplace update trpa-claude-skills`, then `/plugin install trpa-connecting-tahoe-brand@trpa-claude-skills`) and upload `dist/trpa-connecting-tahoe-brand.zip`, `dist/trpa-brand.zip`, `dist/trpa-dashboard-stack.zip`, `dist/trpa-dashboard-qa.zip`, and `dist/trpa-accessibility.zip` to claude.ai and Cowork.
3. Install `trpa-accessibility` on each machine (`/plugin marketplace update trpa-claude-skills`, then `/plugin install trpa-accessibility@trpa-claude-skills`) and upload `dist/trpa-accessibility.zip`, `dist/trpa-dashboard-qa.zip`, and `dist/trpa-dashboard-stack.zip` to claude.ai and Cowork. Run skill-creator test prompts: "audit the public notice tool for accessibility", "is this Plotly chart accessible", "write the accessibility statement for tools.trpa.gov".
4. Fix the tools repo accessibility failures, starting with the design system page (other pages copy its patterns) and the five failing token pairs in `assets/trpa-tokens.css`. Then add `a11y_check.py --fail-on fail` to its Pages workflow. Send the LT Info host status color failures to Jeanne.
5. Upload the rebuilt `dist/trpa-data-validation.zip` to claude.ai and Cowork. In `trpa-agency/Reporting`, answer the open items in `docs/VALIDATION.md` (project lead, whether 036-380-024 is 1 or 2 units, the 2024 and 2025 TAU decline), fix S02 and S06 per the report, and commit both files. A second live run on a different kind of pipeline (monitoring data, not parcels) would test the skill beyond APN work.
6. Add the agency REST endpoint directory to `skills/trpa-data-validation/references/sources-of-truth.md` when it is finished, with a baseline count and pull date per row.
7. Install the new skill on each machine: `/plugin marketplace update trpa-claude-skills`, then `/plugin install trpa-storymap-to-webpage@trpa-claude-skills trpa-data-validation@trpa-claude-skills`. Upload `dist/trpa-storymap-to-webpage.zip` to claude.ai and Cowork; an earlier upload of the draft never saved to the profile.
8. Run a second end-to-end test of `trpa-storymap-to-webpage` against the fixed version, ideally on "Lake Tahoe Shoreline Public Safety Facilities" (14 web maps, timelines, a slideshow). Then delete the pre-repo draft in Mason's local `Documents\GitHub\skills\` folder so only this copy remains.
9. Update installs from the 2026-10-26 work: upload `dist/trpa-monitoring-dashboard.zip` and a rebuilt `dist/ltinfo-platform.zip` to claude.ai and Cowork, which do not auto update.
10. Merge `MTB-Edits` in `trpa-agency/Monitoring` and `mtb-edits` in `trpa-agency/tools`. The monitoring skill's template copies load the kit from `https://trpa-agency.github.io/Monitoring/ltinfo/kit/`, which does not exist until that merge deploys.
11. Fix the stale design system links: the page moved from `qa/general/` to `qa/data/` in the tools repo, but `trpa-brand`, `trpa-eip-brand`, `tahoe-living-brand`, `trpa-dashboard-stack`, and the README still link `qa/general/design-system.html`. The README also has five em dashes in its skill table and two headings.
12. Install `trpa-pod` on each machine if not done, and merge `mtb-edits` in the tools repo so the pods folders and `qa/_template/` are live.
13. First real pod engagement with a proper intake doc: Long Range and Transportation Planning (TRIP is live) or Reporting and Accountability (fall reporting season).
14. Run the three eval prompts in `skills/trpa-repo-handoff/evals/` with skill-creator on a real pipeline repo.
15. Extend `trpa-dashboard-qa` into a full app verification skill (data integrity, UX states, security section, placeholder reviewer, runnable check script).
16. Create the "TRPA Skills" Project in claude.ai with project memory on, the repo link, and the maintainer instructions from `README.md`.
17. Decide whether `trpa-data-engineering` (currently an account skill) belongs in this marketplace.

## Open questions

- Which transportation sites besides the TSMO Plan carry the Connecting Tahoe brand (the Regional Transportation Plan, the active transportation plan, corridor plans)? The skill tells Claude to ask when a plan page names no brand. The transportation team also holds the other logo formats and the style guide illustrations, which are left out on their request.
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
