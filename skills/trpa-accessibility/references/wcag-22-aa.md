# WCAG 2.2 Level A and AA, for TRPA web work

All 55 success criteria a page must meet for WCAG 2.2 AA. The six new in 2.2 are marked **2.2**; everything else is also in WCAG 2.1 AA, the standard in the Department of Justice Title II rule. 4.1.1 Parsing was removed in 2.2 and W3C treats it as always met for HTML, so it is not listed.

How column: **Scan** means `a11y_check.py` or axe-core finds most failures; **Partial** means a tool finds some and a person confirms; **Manual** means only a person can judge it. Most of the criteria below are Manual: automated tools find the common failures but cannot judge keyboard flow, alt text quality, or reflow, so a clean scan is the start of an audit, not the end.

The official text and the "Understanding" pages are at https://www.w3.org/TR/WCAG22/ and https://www.w3.org/WAI/WCAG22/Understanding/. Cite them in reports.

## Perceivable

| SC | Level | Name | What it means on a TRPA page | How |
|---|---|---|---|---|
| 1.1.1 | A | Non-text Content | Every image, chart, map, and icon button has a text alternative that serves the same purpose. Charts state the finding, not "chart of units" | Partial |
| 1.2.1 | A | Audio-only and Video-only | A transcript for recorded audio, a description for silent video | Manual |
| 1.2.2 | A | Captions (Prerecorded) | Board meeting videos and explainers have accurate captions, not raw auto captions | Manual |
| 1.2.3 | A | Audio Description or Media Alternative | Visual information in video is narrated or described in text | Manual |
| 1.2.4 | AA | Captions (Live) | Live streamed meetings have live captions | Manual |
| 1.2.5 | AA | Audio Description | Prerecorded video describes what is only shown | Manual |
| 1.3.1 | A | Info and Relationships | Headings are real headings, tables have header cells, form fields have labels, lists are lists | Partial |
| 1.3.2 | A | Meaningful Sequence | Source order reads correctly when CSS is off; a panel moved by flexbox order still makes sense | Manual |
| 1.3.3 | A | Sensory Characteristics | Instructions do not rely on shape, color, or position alone ("click the orange arrow") | Manual |
| 1.3.4 | AA | Orientation | Works in portrait and landscape | Manual |
| 1.3.5 | AA | Identify Input Purpose | Fields asking for the user's own name, email, phone, or address carry `autocomplete` | Partial |
| 1.4.1 | A | Use of Color | Color is never the only way to read a chart series, status, or required field | Manual |
| 1.4.2 | A | Audio Control | Nothing plays sound on its own for more than three seconds | Scan |
| 1.4.3 | AA | Contrast (Minimum) | 4.5:1 for text, 3:1 for large text. See `brand-contrast.md` | Scan |
| 1.4.4 | AA | Resize Text | Text zooms to 200 percent without loss; never block zoom in the viewport tag | Partial |
| 1.4.5 | AA | Images of Text | No text baked into images, except logos. Watch infographics and map legends exported as PNG | Manual |
| 1.4.10 | AA | Reflow | At 320 CSS pixels wide (1280 at 400 percent zoom) nothing needs sideways scrolling, except maps, data tables, and charts | Manual |
| 1.4.11 | AA | Non-text Contrast | Input borders, focus rings, icons, and meaningful chart marks reach 3:1 | Partial |
| 1.4.12 | AA | Text Spacing | Nothing clips when line height is 1.5, paragraph spacing 2, letter spacing 0.12, word spacing 0.16 em | Manual |
| 1.4.13 | AA | Content on Hover or Focus | Tooltips can be dismissed with Escape, can be hovered, and stay until moved off. Plotly hover labels fail this if they hold information found nowhere else | Manual |

## Operable

| SC | Level | Name | What it means on a TRPA page | How |
|---|---|---|---|---|
| 2.1.1 | A | Keyboard | Every control, filter, tab, map action, and table works by keyboard alone | Manual |
| 2.1.2 | A | No Keyboard Trap | Focus can always leave the map, the grid, a modal, and an embedded iframe | Manual |
| 2.1.4 | A | Character Key Shortcuts | Single letter shortcuts can be turned off or remapped | Manual |
| 2.2.1 | A | Timing Adjustable | No timeouts, or the user can extend them | Manual |
| 2.2.2 | A | Pause, Stop, Hide | Carousels, animations, and auto refreshing counters can be paused | Partial |
| 2.3.1 | A | Three Flashes | Nothing flashes more than three times a second | Manual |
| 2.4.1 | A | Bypass Blocks | A `<main>` landmark, and a skip link when the header has many links | Scan |
| 2.4.2 | A | Page Titled | A `<title>` that names the page and the site. Embedded pages need one too | Scan |
| 2.4.3 | A | Focus Order | Tab order follows the visual order; no positive `tabindex` | Partial |
| 2.4.4 | A | Link Purpose | Link text says where it goes; no bare "click here" or "more" | Partial |
| 2.4.5 | AA | Multiple Ways | A site has at least two ways to find a page (navigation, search, site map). Single page tools are exempt | Manual |
| 2.4.6 | AA | Headings and Labels | Headings and labels describe their content | Manual |
| 2.4.7 | AA | Focus Visible | The keyboard focus is always visible; `outline: none` needs a replacement | Partial |
| 2.4.11 | AA | Focus Not Obscured (Minimum) **2.2** | A focused control is not fully hidden by a sticky header, a drawer, or a cookie banner | Manual |
| 2.5.1 | A | Pointer Gestures | Pinch and multi finger gestures have a single pointer alternative (map zoom buttons) | Manual |
| 2.5.2 | A | Pointer Cancellation | Actions fire on release, not press | Manual |
| 2.5.3 | A | Label in Name | The accessible name contains the visible label text, so voice users can say what they see | Partial |
| 2.5.4 | A | Motion Actuation | Nothing depends on shaking or tilting the device | Manual |
| 2.5.7 | AA | Dragging Movements **2.2** | Anything done by dragging also works with single clicks: drawing a rectangle on the map, a range slider, a drawer resize handle, reordering a list | Manual |
| 2.5.8 | AA | Target Size (Minimum) **2.2** | Click targets are at least 24 by 24 CSS pixels, or spaced so a 24 pixel circle on each does not overlap another. Inline text links are exempt | Partial |

## Understandable

| SC | Level | Name | What it means on a TRPA page | How |
|---|---|---|---|---|
| 3.1.1 | A | Language of Page | `<html lang="en">` | Scan |
| 3.1.2 | AA | Language of Parts | Spanish passages carry `lang="es"` | Partial |
| 3.2.1 | A | On Focus | Focusing a control does not change the page | Manual |
| 3.2.2 | A | On Input | Changing a select does not navigate away without warning | Manual |
| 3.2.3 | AA | Consistent Navigation | Header and nav repeat in the same order across a site's pages | Manual |
| 3.2.4 | AA | Consistent Identification | The same function has the same name and icon everywhere | Manual |
| 3.2.6 | A | Consistent Help **2.2** | Where a site offers contact or help, it is in the same place on every page | Manual |
| 3.3.1 | A | Error Identification | Errors are described in text, next to the field | Manual |
| 3.3.2 | A | Labels or Instructions | Fields have labels; format hints (APN as 000-000-000) are visible | Partial |
| 3.3.3 | AA | Error Suggestion | Errors say how to fix them | Manual |
| 3.3.4 | AA | Error Prevention | Submissions with legal or financial weight can be reviewed and corrected first | Manual |
| 3.3.7 | A | Redundant Entry **2.2** | A multistep form does not ask for the same thing twice | Manual |
| 3.3.8 | AA | Accessible Authentication (Minimum) **2.2** | Logins do not require a memory or puzzle test; allow paste and password managers | Manual |

## Robust

| SC | Level | Name | What it means on a TRPA page | How |
|---|---|---|---|---|
| 4.1.2 | A | Name, Role, Value | Custom controls expose role, name, and state: Calcite components need their `label` attribute, hand built tabs need `role="tab"` and `aria-selected`, iframes need a `title` | Scan |
| 4.1.3 | AA | Status Messages | "Loading", "42 parcels match", and "Export ready" are announced without moving focus (`role="status"` or `aria-live="polite"`) | Partial |
