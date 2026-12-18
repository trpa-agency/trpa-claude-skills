---
name: trpa-accessibility
description: "TRPA web accessibility standard: build and audit agency web pages, dashboards, maps, embeds, and story maps to WCAG 2.2 Level AA, which also meets the WCAG 2.1 AA standard in the ADA Title II rule for state and local governments. Use this skill whenever someone builds or reviews a TRPA page, tool, dashboard, LT Info embed, StoryMap, Experience Builder app, or Jekyll site, or asks whether it is accessible, ADA compliant, 508 compliant, or meets WCAG. Includes a static HTML scanner, an axe-core browser run, a contrast calculator, brand colors checked against contrast, accessible patterns for Plotly, ArcGIS Maps SDK, Calcite, and AG Grid, a manual check list, and an audit report template. Trigger on: accessibility, accessible, a11y, WCAG, ADA, Title II, Section 508, screen reader, keyboard navigation, color contrast, alt text, accessibility audit, accessibility statement, VPAT."
---

# TRPA accessibility

Every public TRPA web page is built to **WCAG 2.2 Level AA**. This skill is how to build that in and how to prove it.

## The standard and why

- **Legal floor.** The Department of Justice rule under ADA Title II (April 2024) requires state and local government web content and mobile apps to meet WCAG 2.1 Level AA. An interim final rule on April 20, 2026 moved the compliance dates to **April 26, 2027** for entities serving 50,000 or more people and **April 26, 2028** for smaller entities and special districts. The standard itself did not change.
- **Which date is TRPA's** is a legal question this skill does not answer. TRPA is a bi-state compact agency, and whether it counts as a special district or by population has not been decided. Plan for April 26, 2027 until counsel says otherwise.
- **Why 2.2 and not 2.1.** WCAG 2.2 AA contains every 2.1 AA criterion plus six more (focus not hidden, dragging alternatives, 24 pixel targets, consistent help, no redundant entry, accessible login). Building to 2.2 meets the rule and the next revision of it in one pass. When a report states conformance, say "WCAG 2.2 AA, which includes WCAG 2.1 AA."
- **Section 508** (federal grant deliverables) points to WCAG 2.0 AA, which 2.2 AA also covers.

The full criteria list, with what each means on a TRPA page, is in `references/wcag-22-aa.md`.

## What TRPA owns

| Where | Who fixes it |
|---|---|
| Pages in `trpa-agency` repos: tools.trpa.gov, data.trpa.gov, Monitoring and Threshold embeds, story map rebuilds | TRPA, fully |
| The LT Info shell around our embeds | ESA, through Jeanne. The page inside the iframe is ours |
| StoryMaps, Experience Builder, Dashboards on ArcGIS Online and Portal | Esri owns the frame; TRPA owns everything configured in it (alt text, headings, colors, popups) |
| trpa.gov (WordPress) | The site's maintainer; this skill can audit it and write the findings |
| PDFs and Office files posted on any of the above | The author; see the documents section of `references/components.md` |

## Two modes

**Build.** When writing or changing a page, follow `references/components.md` for the shell, charts, maps, Calcite, AG Grid, and embeds, and `references/brand-contrast.md` for colors. Then run the scanner before calling it done. Fix as you go; do not leave accessibility to a final audit.

**Audit.** When asked whether something is accessible, or before a page goes live, run the loop below and write the report.

## The audit loop

### 1. Scope

List the pages or apps in scope with their URLs and source repos. For a site, audit every template (layout) plus a sample of each page type, not every page. Note which parts belong to a vendor.

### 2. Static scan

```
python scripts/a11y_check.py <repo or folder or file>
```

Standard library Python, runs under `arcgispro-py3`. It reports **FAIL** (provable from source), **WARN** (likely, needs a look), and **MANUAL** (a reminder of what a person must check for charts and maps). It follows local stylesheets and checks contrast where a CSS rule sets both a text color and a background. Exit code 1 on any failure, so `--fail-on fail` can gate a GitHub Pages workflow.

It cannot see anything JavaScript renders, inherited colors, or colors that come from a remote stylesheet. That is what step 3 is for.

### 3. Rendered scan with axe-core

Open the live or locally served page in the built-in browser and run `scripts/axe_run.js` through the javascript tool. Prefix the script with `await` so the tool waits for the result. It loads a pinned axe-core, handles the ArcGIS AMD loader, runs the WCAG 2.0, 2.1, and 2.2 A and AA rules, and returns violations with their success criteria plus the items axe could not decide. Run it again after opening each panel, drawer, or tab that starts hidden, since axe only checks what is in the DOM.

Pages behind a password are the user's to sign in to; ask them to sign in in the browser pane, then run it. If a Content Security Policy blocks the script, use Lighthouse in Chrome DevTools.

### 4. Manual checks

Tools cannot judge these. Do each one and record what you saw:

1. **Keyboard.** Unplug the mouse. Tab through the whole page: every control reachable, focus always visible and never hidden under a sticky header, a sensible order, Escape closes dialogs and tooltips, and focus can leave the map, the grid, and any iframe.
2. **Zoom and reflow.** Browser zoom to 400 percent at 1280 pixels wide (or resize the pane to 320 wide). No sideways scrolling for text, nothing cut off. Maps, wide tables, and charts may scroll.
3. **Text spacing.** Apply the 1.4.12 spacing bookmarklet or CSS; nothing clips.
4. **Color alone.** Every chart series, status badge, and map symbol can be told apart without color (labels, shapes, patterns, or text).
5. **Alternatives.** Alt text says what the image is for, not what it is. Each chart states its finding and has a data table. Each map has a list or table with the same facts.
6. **Targets.** Measure small icon buttons and `scale="s"` Calcite controls; under 24 by 24 pixels needs spacing.
7. **Dragging.** Anything done by dragging (map draw, slider, resize handle) also works with clicks.
8. **Screen reader smoke test.** NVDA (free) or Windows Narrator: read the headings list, the landmarks, one form, one chart, and the result count after a filter. Results that change without an announcement fail 4.1.3.
9. **Media.** Captions on video are accurate; transcripts exist for audio.

### 5. Report

Write the report from `references/report-template.md` into the project repo at `docs/accessibility/audit-YYYY-MM-DD.md`. Every finding names the success criterion, where it is, what a user experiences, the fix, and whether it is a **blocker** (stops someone from completing a task), **serious**, or **minor**. Findings in vendor-owned parts go in their own section for Jeanne or Esri.

Do not write "compliant" or "conformant" unless every criterion in `references/wcag-22-aa.md` has been checked and passes. Otherwise say what was checked and what remains.

## Rules that apply everywhere

- `lang="en"` on `<html>`, a `<title>` naming the page and site, one `<h1>`, headings in order, a `<main>` landmark, and a skip link when the header has more than a few links.
- Never `maximum-scale` or `user-scalable=no` in the viewport tag.
- Every form control and every Calcite input has a programmatic label. A native `<label>` around a Calcite component does not label it; use the component's `label` attribute or `calcite-label`.
- Every icon only button has a name.
- Every iframe has a `title`.
- Text colors come from the semantic tokens or the "text use" column of `references/brand-contrast.md`. Orange, olive, ice, EIP green, sky, and gold are never text colors.
- Charts get a caption that states the finding, `role="img"`, and a data table. Maps get a name and a non-map list of the same facts.
- `outline: none` only with a visible replacement; a global `:focus-visible` style is the default.
- Result counts, loading, and errors go to a `role="status"` live region.

## Accessibility statement

Each public site should have an accessibility page: the standard, known gaps, and how to ask for an alternative format. `assets/accessibility-statement.md` is the template. The contact address is a decision for the agency; leave the placeholder until someone names it.

## Pairs with

- `trpa-dashboard-stack` and a brand skill when building.
- `trpa-dashboard-qa` before a deploy; its accessibility section points here.
- `ltinfo-platform` for the embed contract.
- `trpa-storymap-to-webpage` when a story map cannot be fixed in the builder.
- `trpa-repo-handoff`: record accessibility decisions (for example, a known gap accepted until a vendor fix) in the repo's `docs/DECISIONS.md`.
