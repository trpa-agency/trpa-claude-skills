# Accessible patterns for the TRPA stack

Patterns for each library in `trpa-dashboard-stack` and each place TRPA publishes. Use these when building; check for them when auditing.

## Page shell

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">  <!-- never maximum-scale or user-scalable=no -->
  <title>Residential Allocations | TRPA Tools</title>                       <!-- page, then site -->
</head>
<body>
  <a class="skip-link" href="#main">Skip to main content</a>
  <header>...</header>
  <main id="main" tabindex="-1">
    <h1>Residential Allocations</h1>
    ...
  </main>
</body>
</html>
```

```css
.skip-link { position: absolute; left: -9999px; }
.skip-link:focus { left: 1rem; top: 1rem; z-index: 1000; background: #fff; color: var(--trpa-navy); padding: .5rem 1rem; }
:focus-visible { outline: 2px solid var(--brand-primary-text); outline-offset: 2px; }
@media (prefers-reduced-motion: reduce) { * { animation: none !important; transition: none !important; } }
```

If a sticky header is taller than about 60 px, add `scroll-padding-top` equal to its height on `html` so tabbing never hides the focused control behind it (2.4.11).

## Status messages

One live region per page, updated by script, for loading, result counts, and errors that do not move focus (4.1.3):

```html
<div id="status" role="status" aria-live="polite" class="visually-hidden"></div>
```

```js
const say = msg => { const s = document.getElementById('status'); s.textContent = ''; setTimeout(() => s.textContent = msg, 50); };
say(`${rows.length} parcels match`);
```

`calcite-loader` needs its `label` attribute ("Loading parcel data"); it does not announce itself without one.

## Plotly charts

Plotly draws SVG with no accessible name, shows values only on hover, and its modebar buttons are not keyboard reachable. So each chart needs three things:

1. A container that names the chart and states the takeaway.
2. The same numbers in a real table, one click away.
3. No information that exists only in the hover label.

```html
<figure class="chart">
  <figcaption id="cap-units">Residential units built per year, 2012 to 2025. Construction peaked at 412 units in 2021.</figcaption>
  <div id="chart-units" role="img" aria-labelledby="cap-units"></div>
  <details>
    <summary>Show the data table</summary>
    <table id="tbl-units"><caption>Residential units built per year</caption>...</table>
  </details>
</figure>
```

```js
Plotly.newPlot('chart-units', traces, layout, {
  displayModeBar: false,      // not keyboard reachable; offer a CSV link instead
  responsive: true
});
// build the table from the same array the traces use, so they cannot drift
```

`role="img"` hides the SVG internals from screen readers on purpose; the table carries the detail. For color, follow the chart rules in `brand-contrast.md` (direct labels, outlines, or dash and marker symbols).

## ArcGIS Maps SDK for JavaScript

The map view supports arrow keys to pan and plus and minus to zoom once it has focus, so keep it in the tab order. What the page has to add:

- **A name.** `aria-label` on the `arcgis-map` element or the view container: "Map of monitoring sites in the Lake Tahoe Basin".
- **A non-map path to the same facts.** A list or AG Grid of the features with the same attributes the popup shows, and clicking a row zooms the map. This is the alternative for 1.1.1 and for 2.5.7, since panning by drag has no single click equivalent in the SDK.
- **Popups as structured HTML.** Use a heading, then a definition list or table. Do not put information only in symbol color; the popup or legend says it in words.
- **Legend.** Include the Legend widget or a hand built legend in HTML, not a PNG.
- **Drawing tools.** If users draw areas, offer click to place vertices (polygon mode). Rectangle and freehand draw by drag fail 2.5.7 unless polygon mode is also offered.
- **Symbology.** Point and line symbols need 3:1 against the basemap where the user has to find them. Add a white or navy halo on busy imagery.
- **Widgets.** Esri widgets carry their own ARIA. Check the current Esri Accessibility Conformance Report for the SDK version you load before claiming a widget conforms.

## Calcite components

- Every `calcite-combobox`, `calcite-select`, `calcite-switch`, `calcite-slider`, `calcite-segmented-control`, `calcite-input-date-picker`, and `calcite-loader` needs a `label` attribute, or must sit inside a `calcite-label`. A native `<label>` around a Calcite component does not label it, because the native label cannot reach into the shadow DOM. This was the most common failure in the tools repo scan.
- `calcite-action` uses `text` as its name; icon only actions need `text` even when `text-enabled` is off.
- Icon only `calcite-button` needs `label`.
- `scale="s"` controls can fall under 24 by 24 pixels. Measure them in the browser and add spacing if they do (2.5.8).

## AG Grid

Recent AG Grid versions render `role="grid"` with keyboard navigation built in. What the page has to add:

- A visible heading right above the grid, and confirm in the axe pass that the `role="grid"` element has an accessible name.
- `ensureDomOrder: true` so screen readers read rows in visual order.
- For small grids (under a few hundred rows), `suppressColumnVirtualisation: true` and `suppressRowVirtualisation: true` so every cell exists in the DOM.
- Custom cell renderers with buttons or links need text or `aria-label`, same as anywhere else.
- Status of filters ("Showing 42 of 1,206 parcels") goes in the live region.

## LT Info embeds

The LT Info shell (header, navigation, cards, the iframe element) belongs to ESA. The page inside the iframe belongs to us.

- Our embedded page still needs `lang`, a `<title>`, and its own heading structure. Start at `<h2>` if the card already shows a heading, so the outline reads correctly inside the host page.
- It must reflow at the card's narrowest width and never trap focus.
- The iframe element's `title` is set in the CMS. Give Jeanne the title text with the embed URL when requesting a new embed.
- Problems in the shell itself (host contrast, navigation, the status colors listed in `brand-contrast.md`) go to Jeanne for ESA; log them in the audit report as "vendor".

## Esri hosted apps (StoryMaps, Experience Builder, Dashboards, Instant Apps)

Esri builds the app frame; TRPA is responsible for what it configures in it.

- Alt text on every image and every embedded map card. StoryMaps prompts for it; do not leave the field blank or set it to the filename.
- Heading levels in order. Do not pick a heading level for its size.
- Theme colors from `brand-contrast.md`, never orange or olive for text.
- No text inside images: export charts as live embeds or include the numbers in the text.
- Map popups and legends as above.
- A story that cannot be made accessible in the builder is a reason to rebuild it with `trpa-storymap-to-webpage`, where we control the HTML.

## Jekyll and GitHub Pages sites (data.trpa.gov, tools.trpa.gov)

- Fix the layout once (`_layouts/default.html` or the tools shell) and every page inherits it: `lang`, skip link, `<main>`, focus style, live region.
- Markdown headings start at `##` when the layout prints the page title as `<h1>`.
- Add `a11y_check.py --fail-on fail` to the Pages workflow so a missing alt or label blocks the deploy.

## Documents (PDF, Word, PowerPoint)

The Title II rule covers documents posted on agency sites, with exceptions for archived content and documents posted before the compliance date that nobody needs to use a current service. This skill does not remediate PDFs, but an audit lists them.

- Build accessibility in the source file: real heading styles, alt text, table header rows, reading order, and the built in Accessibility Checker in Word or PowerPoint before exporting.
- Export as tagged PDF. Check with the Acrobat Pro accessibility checker.
- Scanned PDFs without OCR fail outright.
- Prefer publishing the content as an HTML page with the PDF as the secondary download.
