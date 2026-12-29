# Decisions

Newest first. One entry per decision someone could reasonably re-litigate. Record the why, not the what; the what is in git.

## 2026-12-29: laws-of-ux reviews stop at eight findings, and design questions get a short answer

**Why:** The first skill-creator tests showed the skill's "about eight findings" cap did not hold: the review listed eight rows, added five more under a second heading, and packed two or three problems into some rows. The cap is now firm, one problem per row, with a Left out line that counts what was dropped and offers to list it. The same tests showed a placement question ("where should the year filter go") answered at 628 words with seven unrequested add-ons, against 409 words with no skill. The skill now has a third mode, Advise, which answers first, gives the deciding reasons and the alternatives, adds only what the advice needs to work, and aims for about 300 words. After the edit, two clean review runs each listed exactly eight findings and two question runs came in at 360 and 338 words with the same recommendation.
**Alternatives considered:** Dropping the cap (the no-skill review listed 19 or more findings and caught an export bug the capped review did not list, but nothing in it said what to fix first); keeping a second "lower priority" list (that is the long list again under another name).
**Revisit if:** staff ask for the left out items most of the time, a capped review leaves out something that should have blocked a release, or the Advise mode cuts advice people needed.

## 2026-12-29: laws-of-ux carries original guidance and links to the source, not the source text

**Why:** The Laws of UX site (lawsofux.com, Jon Yablonski) is licensed CC BY-NC-ND 4.0, which does not allow derivatives, so `laws-of-ux` uses the principle names, links to the site, and writes its own decision rules and review format for TRPA pages. It is one SKILL.md with no `references/` folder. It decides structure, interaction, and emphasis only: the stack, brand, `dataviz`, `trpa-accessibility`, and `trpa-dashboard-qa` skills win in their own areas, and the skill says so. Numbers in it marked default (four visible filters, a combobox past about 10 options) are house starting points, not research findings. The name has no `trpa-` prefix; it matches the plugin name already installed on Mason's machine.
**Alternatives considered:** Copying or paraphrasing the site's law summaries into `references/` (the license rules that out).
**Revisit if:** skill-creator test prompts show it firing on top of `trpa-dashboard-stack` or `trpa-accessibility` instead of beside them, the site's license changes, or the agency wants every skill name to carry the `trpa-` prefix.

## 2026-12-22: Connecting Tahoe is its own brand skill, scoped to sites that carry its logo

**Why:** The tools repo added a `data-brand="connecting-tahoe"` token layer and a design system section on Dec. 22, 2026, but no skill, so Claude built Connecting Tahoe pages from `trpa-brand` plus one attribute and had no source for the white header, the 800 weight headings, or which colors fail as text. `trpa-connecting-tahoe-brand` carries those. Its values come from three places and the skill says which: the six colors and the logo from the Connecting Tahoe Style Guide, names, text steps, neutrals, and page patterns from the TSMO Plan site, and contrast ratios computed with `trpa-accessibility/scripts/contrast.py`. The guide's illustrations and graphics are left out because the transportation team asked that they stay out of web work for now. Scope follows the design system page: staff transportation tools stay agency, and Transportation Tracker embeds stay Lake Tahoe Info. The starter template defines fallback values before it links the token file, so a page still renders in the brand if the cross site stylesheet fails and still follows the token file when it loads. The skill ships its own copy of the TRPA color logo because the header needs both logos and claude.ai takes one skill folder at a time.
**Alternatives considered:** A section inside `trpa-brand` (that skill triggers on every agency request, and the white header contradicts its navy shell); a section inside `trpa-transportation-tracker` (that skill is about Lake Tahoe Info embeds, which this brand does not cover); linking the token file with no fallback (an unstyled public page when GitHub Pages hiccups).
**Revisit if:** the transportation team releases the illustrations or other logo formats, names a typeface, or decides which other transportation sites carry the brand.

## 2026-12-18: The agency accessibility target is WCAG 2.2 AA, checked by a static scan plus axe-core

**Why:** The ADA Title II rule requires WCAG 2.1 AA (compliance dates moved to April 26, 2027 and April 26, 2028 by the April 20, 2026 interim final rule). WCAG 2.2 AA contains all of 2.1 AA plus six criteria, so building to 2.2 meets the rule and its likely next revision in one pass. `trpa-accessibility` pairs a standard library source scanner (runs anywhere, gates a Pages workflow) with axe-core run in a browser, because the first test on `tools/permitting/public-notice.html` showed each catches what the other cannot: the scan found unlabeled Calcite switches in source, axe confirmed them and found a 3.09:1 header link whose color comes from rendered CSS. The brand chart sequence stays as is; series that fail 3:1 (orange, olive, ice) pass by direct labels, outlines, or a second channel instead of new colors.
**Alternatives considered:** Targeting 2.1 AA only (meets the rule, rework later); axe-core or pa11y alone (needs Node or a browser, cannot run in every environment); darkening the chart palette (breaks brand recognition for a fix labels already give).
**Revisit if:** DOJ changes the required standard or dates again, counsel decides which compliance date applies to TRPA, or the agency adopts a different testing tool.

## 2026-12-03: Data validation recomputes totals from raw inputs and checks the published copy

**Why:** The first live run of `trpa-data-validation` on the Parcel Development History pipeline found its residential reconciliation compared the output to the pipeline's own deduplicated frame, so a unit lost in deduplication showed a difference of zero. The published layer had also been hand edited to fix that loss, and the code would undo the edit on the next run. Neither shows up in the pipeline's QA tables. The skill now treats raw input totals and the published copy as the comparisons that count.
**Alternatives considered:** Trusting the pipeline's QA tables when they exist (they share its bugs); checking only the local output (misses hand edits).
**Revisit if:** pipelines start publishing directly from tested code with no hand edits, and their reconciliations read raw inputs.

## 2026-12-03: Data validation tuning lives in each project repo; the agency conventions in the skill are proposed, not adopted

**Why:** `trpa-data-validation` is installed read only from this marketplace, so a project cannot tune it by editing it. Expected values, known exceptions, accepted tests, and realistic edge cases go in the project's own `docs/VALIDATION.md`, which travels with the code the same way the handoff docs do (see 2026-10-23, repo memory lives in tracked docs). The APN formats in `references/conventions.md` are verified against all 61,275 parcels on maps.trpa.org. The null, blank, and N/A rule, field naming, and year formats are the skill's opinion: the agency has argued about them for a decade without settling, so the skill reports departures as findings for the project lead rather than errors to fix.
**Alternatives considered:** A per project fork of the skill (drifts, and staff would edit agency rules); writing tuning to Claude auto memory (machine local); declaring the conventions agency standard now (no one with authority has adopted them).
**Revisit if:** TRPA adopts a data standard, at which point `conventions.md` cites it and departures become errors.

## 2026-10-28: The story map skill's image script needs Pillow

**Why:** `trpa-storymap-to-webpage` has to resize story images (often 5,000 pixels wide) and strip their EXIF, because drone photos carry GPS. The standard library cannot decode or re-encode JPEG or PNG. Pillow ships with `arcgispro-py3`, which every machine that runs TRPA skills already has, so `prep_images.py` uses it. The extractor and the link checker stay standard library, as the repo's scripts rule asks.
**Alternatives considered:** Standard library only (pages would ship the full-size originals, about 45 MB for one story, with GPS left in); ImageMagick (not installed on agency machines).
**Revisit if:** someone without ArcGIS Pro needs to run the skill; then document `pip install pillow` in the SKILL.md.

## 2026-10-26: The monitoring skill carries copies of the LT Info templates; the Monitoring repo stays canonical

**Why:** A skill is how the templates reach every machine and claude.ai, so `trpa-monitoring-dashboard` ships them in `assets/templates/` and the Arcade files in `assets/popups/`. The kit itself (CSS, JS, fragment modules) is not copied: pages load it by absolute URL from `https://trpa-agency.github.io/Monitoring/ltinfo/kit/`, so one fix reaches every page and the copies cannot drift from it. The templates are edited and verified in `trpa-agency/Monitoring/ltinfo/`, where the preview server, the review frame, and the Pages deploy are, and recopied here after.
**Alternatives considered:** Templates only in the Monitoring repo, with the skill pointing at them (no offline copy for claude.ai and Cowork); copying the kit into the skill too (two kits to keep in step, and pages built from the copy would miss fixes).
**Revisit if:** ESA publishes a versioned kit (requested framework change 6), or staff start authoring in ESA's repository and the templates move there.

## 2026-10-23: Pod engagement docs live in the tools repo, the process lives here as trpa-pod

**Why:** Department engagement folders, the intake template, and the beta app scaffold sit in `trpa-agency/tools` next to the betas they produce, so an engagement and its output share one repo and one commit history. The process itself is a skill here so every machine and staff member runs an engagement the same way. The tools repo is public, so engagement notes are role-level only, and the skill repeats that rule.
**Alternatives considered:** Everything in the skills repo (separates engagements from their outputs); everything in the tools repo (process does not reach other machines as a skill).
**Revisit if:** engagements start producing mostly non-app outputs and the tools repo stops being the natural home.

## 2026-10-23: Keep one plugin per skill in the marketplace

**Why:** Staff already install skills individually and the README documents that flow. One bundled plugin would be one install and one update, but it would break every existing install and force a reinstall.
**Alternatives considered:** One `trpa-skills` plugin holding every skill under `skills/`.
**Revisit if:** the skill count grows past twenty and staff complain about the install line, or a managed settings rollout requires every machine to carry the full set.

## 2026-10-23: Repo memory lives in tracked docs, not in Claude Code auto memory

**Why:** Auto memory sits in `~/.claude/projects/<repo>/memory/` on one machine and never reaches a coworker. The `autoMemoryDirectory` setting needs an absolute path, so it cannot point into a clone. The only memory that travels is what is committed, so `CLAUDE.md` imports `docs/HANDOFF.md` and `docs/CONTEXT.md` at launch and `docs/DECISIONS.md` is read on demand.
**Alternatives considered:** Pointing auto memory at the repo (impossible with a relative path); relying on session transcripts (machine local); writing everything into `CLAUDE.md` (grows past the 200 line adherence limit).
**Revisit if:** Claude Code ships shared or repo-scoped auto memory.

## 2026-10-23: Claude sessions need the GitHub App to push here

**Why:** A Claude session attached this repo and could clone and fetch but not push; the org has not installed the Claude GitHub App. Until it is installed, Claude work arrives as a patch or a local branch and Mason pushes.
**Alternatives considered:** Pushing with a personal token from a session (not allowed; secrets stay out of sessions).
**Revisit if:** an org admin installs the app at https://github.com/apps/claude/installations/select_target or reconnects GitHub from claude.ai settings.

## 2026-10-09: Evals and iteration output are gitignored

**Why:** Skills are the deliverable. Eval runs and workspaces are large, machine specific, and change every iteration.
**Alternatives considered:** Committing `evals/` prompts without results.
**Revisit if:** the team wants `claude plugin eval` in CI, which needs the case folders tracked.
