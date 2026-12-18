# Accessibility audit report template

Save as `docs/accessibility/audit-YYYY-MM-DD.md` in the project repo. Keep the summary readable by someone who has never heard of WCAG; put the detail below it.

```markdown
# Accessibility audit: <site or app name>

**Date:** <Month Day, Year>
**Auditor:** <name> with Claude
**Standard:** WCAG 2.2 Level AA (includes WCAG 2.1 AA, the ADA Title II standard)
**Scope:** <URLs or templates checked>, source in <repo>
**Method:** static scan (a11y_check.py), axe-core <version> in a browser, manual checks 1 to 9 from the trpa-accessibility skill

## Summary

<Two or three plain sentences. What works, what blocks people, and what to fix first.>

| | Blocker | Serious | Minor |
|---|---|---|---|
| TRPA owned | 0 | 0 | 0 |
| Vendor owned | 0 | 0 | 0 |

**Can we say it conforms?** <Yes, every criterion checked and passing / No, with the count of open findings / Not yet, these criteria were not checked: ...>

## Fix first

1. <Blocker, one line each, with the page and the fix>

## Findings, TRPA owned

| # | SC | Severity | Where | What a user experiences | Fix | Found by |
|---|---|---|---|---|---|---|
| 1 | 4.1.2 | Blocker | public-notice.html, three switches | Screen reader says "switch" with no name, so the user cannot tell which setting it changes | Add `label` to each `calcite-switch` | scan, axe |

## Findings, vendor owned

| # | SC | Severity | Where | What a user experiences | Send to |
|---|---|---|---|---|---|

## Manual checks

| Check | Result | Notes |
|---|---|---|
| 1 Keyboard | Pass / Fail / Not checked | |
| 2 Zoom and reflow | | |
| 3 Text spacing | | |
| 4 Color alone | | |
| 5 Alternatives | | |
| 6 Targets | | |
| 7 Dragging | | |
| 8 Screen reader | | |
| 9 Media | | |

## Not checked

<Anything out of scope or not reachable (password pages, PDFs, video), with the reason.>
```

Severity:

- **Blocker:** a person using a keyboard, screen reader, zoom, or voice control cannot complete a task the page exists for.
- **Serious:** the task can be done, but with real difficulty or missing information.
- **Minor:** an annoyance or a best practice that does not block anyone.
