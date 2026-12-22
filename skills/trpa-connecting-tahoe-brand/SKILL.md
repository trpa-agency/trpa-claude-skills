---
name: trpa-connecting-tahoe-brand
description: "Connecting Tahoe brand guidelines, the TRPA transportation sub-brand for plan and public outreach sites that carry the Connecting Tahoe logo. Use this skill whenever building or restyling a web page, project site, story map rebuild, chart, map, or handout for Connecting Tahoe, the Transportation Systems Management and Operations (TSMO) Plan, or any transportation plan or outreach site that should match the TSMO Plan site. Covers the six guide colors and their text-safe steps, Open Sans 800 teal headings, the white header led by the Connecting Tahoe logo, hero, band, card, and footer patterns, the chart colorway and Plotly layout, and the data-brand=\"connecting-tahoe\" token layer. Trigger on: Connecting Tahoe, TSMO, TSMO Plan, transportation plan website, transportation outreach page, transportation project site, corridor plan site, Connecting Tahoe colors or logo. Not for staff transportation tools (use trpa-brand) or Transportation Tracker embeds (use ltinfo-platform)."
---

# Connecting Tahoe brand

Connecting Tahoe is the TRPA sub-brand for transportation plans and public outreach. It reads as a cousin of the agency brand: the same Open Sans, the same corner radius, but a teal and lake blue palette, heavier headings, and a white header that leads with the Connecting Tahoe logo.

The reference build is the TSMO Plan site, https://trpa-agency.github.io/TSMO/ (repo `trpa-agency/TSMO`). When a pattern is not covered here, copy what that site does.

## When this brand applies

Pick the brand by the program the page serves, not by taste.

| You are building | Brand |
|---|---|
| A transportation plan or outreach site that carries the Connecting Tahoe logo | This skill |
| A transportation tool for staff (analysis, QA, internal maps) | `trpa-brand` |
| A chart or map that transportation.laketahoeinfo.org embeds | `ltinfo-platform` and `trpa-transportation-tracker` |
| Anything else on trpa.gov or tools.trpa.gov | `trpa-brand` |

If a transportation page does not carry the Connecting Tahoe logo, it is an agency page. A request that names Connecting Tahoe has answered the question. When a transportation plan page is requested with no brand named, ask which one before building.

## What is settled and what is not

This matters because the brand is young, and guessing fills the gaps badly.

- **From the Connecting Tahoe Style Guide:** six hex colors and the logo. The guide gives hex values only, with no color names and no typeface.
- **From the TSMO Plan site:** color names, the darker text steps, the neutrals, the type treatment, and every page pattern below.
- **Set aside for now:** the guide's illustrations and graphics. The transportation team asked that they stay out of web work, so do not recreate or imitate them.
- **Not in this skill:** logo formats other than the full color PNG. The transportation team holds the rest on the agency file share. Ask for them when a job needs a white or one color logo; do not recolor the PNG.

## Color palette

### The six guide colors

| Token | Hex | On white | Use |
|---|---|---|---|
| `--ct-teal` | `#044554` | 10.58 | Dark anchor. Headings, footer, dark bands |
| `--ct-blue` | `#2B94D1` | 3.35 | Primary as a fill, card accents, chart series 1, the lake in the logo. Not for text |
| `--ct-red` | `#BA5B53` | 4.46 | Accent fills, highlights, subject features on maps. Just under the text threshold |
| `--ct-sage` | `#54746A` | 5.14 | Muted green. Secondary fills, chart series 6. Passes as text |
| `--ct-green` | `#98CA4D` | 1.93 | Bright green. Fill only |
| `--ct-gold` | `#E4CB3F` | 1.63 | Fill only. Focus ring color |

### Text steps

Blue, Red, Green, and Gold fall short of 4.5 to 1 on white, so words, links, and buttons use a darker step of the same hue. This is the rule people break most often: a link in `--ct-blue` looks on brand and fails contrast.

| Token | Hex | On white | Use |
|---|---|---|---|
| `--ct-blue-text` | `#2273A3` | 5.19 | Links, buttons, kickers, Calcite brand color. Hover is `#1B5E86` |
| `--ct-red-text` | `#A7524B` | 5.31 | Red words, beta chips, danger, the "we are here" marker |
| `--ct-green-text` | `#5B792E` | 4.98 | Green words, success, completed steps |
| warning text | `#7D6F22` | 5.04 | Gold darkened for words on the warning tint |

White text passes on `--ct-blue-text` (5.19), `--ct-red-text` (5.31), and teal (10.58). White text on raw Blue (3.35) or raw Red (4.46) fails at normal sizes, so a button fill is the text step, never the raw color.

### Neutrals, tints, and dark surfaces

| Token | Hex | Use |
|---|---|---|
| body text | `#2B5561` | Paragraph text, one step lighter than teal headings. 8.16 on white |
| gray text | `#5A6C73` | Help text, captions, credits, labels. 5.49 on white |
| border | `#DCE3E6` | Hairlines, card and control borders |
| page tint | `#F3F7F8` | Page and alternating band background, tinted toward teal |
| `--ct-blue-light` | `#E6F2F9` | Wells, selected rows, icon tiles, outline button hover |
| `--ct-mist` | `#BFDDEE` | Text and eyebrows on teal (7.45). Fill only on white |
| `--ct-teal-deep` | `#03323D` | Hero scrims and overlays behind white text |
| `--ct-logo-brown` | `#9C6213` | Logo middle ring, sampled from the file, not in the guide. Chart series 7 |
| `--ct-logo-green` | `#679650` | Logo outer ring, sampled from the file, not in the guide. Chart series 8 |

Grays are tinted toward teal, never pure. Do not bring in the agency's navy tinted grays or Tahoe Living's cream.

On teal, use white, Mist, Gold (6.51), or Green (5.49) for text and marks. Blue on teal is 3.15, so it works only as a large mark.

Two pairs to avoid on the light blue well (`--ct-blue-light`): green text (4.37) and warning text (4.42). Put those on white or on their own tints.

### Status colors

| State | Color | Tint behind it |
|---|---|---|
| Success, complete | `#5B792E` | `#EFF7E3` |
| Warning, pending | Gold fill, `#7D6F22` for words | `#FAF6DC` |
| Danger, error | `#A7524B` | `#F8EEED` |
| Info, selected | `--ct-blue` fill, `--ct-blue-text` for words | `#E6F2F9` |

## Use the token layer first

The shared stylesheet in `trpa-agency/tools` already carries this brand. Link it, set one attribute, and write component CSS against the semantic tokens so the page follows any later change to the brand.

```html
<link rel="stylesheet" href="https://trpa-agency.github.io/tools/assets/trpa-tokens.css" />
<body data-brand="connecting-tahoe">
```

Under `data-brand="connecting-tahoe"` the semantic tokens resolve to:

| Token | Value |
|---|---|
| `--brand-primary`, `--brand-primary-text` | `#2273A3` |
| `--brand-primary-hover` | `#1B5E86` |
| `--brand-primary-light` | `#E6F2F9` |
| `--brand-dark` | `#044554` |
| `--brand-accent`, `--brand-accent-text` | `#BA5B53`, `#A7524B` |
| `--brand-text` | `#2B5561` |
| `--brand-page`, `--gray-bg` | `#F3F7F8` |
| `--gray-border`, `--gray-text` | `#DCE3E6`, `#5A6C73` |
| `--brand-radius`, `--brand-radius-control` | 8px, 7px (the agency corners) |
| `--chart-1` to `--chart-8` | the colorway below |

The layer also maps the Calcite variables (`--calcite-color-brand` and its hover and press states, text, and border), so Calcite buttons and controls come out in the brand without overrides. Note that `--brand-primary` is the text step, not raw Blue: buttons and links read it and pass contrast. Reach for `--ct-blue` only for data marks and decorative fills.

When a page must be self-contained (an emailed file, an offline handout), paste this block instead of the link:

```css
:root {
  --ct-teal: #044554;  --ct-blue: #2B94D1;  --ct-red: #BA5B53;
  --ct-sage: #54746A;  --ct-green: #98CA4D; --ct-gold: #E4CB3F;
  --ct-blue-text: #2273A3; --ct-red-text: #A7524B; --ct-green-text: #5B792E;
  --ct-teal-deep: #03323D; --ct-blue-light: #E6F2F9; --ct-mist: #BFDDEE;
  --ct-logo-green: #679650; --ct-logo-brown: #9C6213;
  --body-text: #2B5561; --gray-text: #5A6C73; --gray-border: #DCE3E6; --page-bg: #F3F7F8;
}
```

## Typography

The style guide names no typeface, so the brand keeps the agency's Open Sans and sets itself apart with weight.

```html
<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;600;700;800&display=swap" rel="stylesheet" />
```

| Element | Weight | Size | Color |
|---|---|---|---|
| Hero h1 | 800 | `clamp(2.6rem, 7vw, 5rem)`, line height 1.02 | White on the scrim |
| Section h2 | 800 | `clamp(1.6rem, 3.2vw, 2.2rem)` | Teal |
| Card h3 | 700 | 1.1rem | Teal |
| Kicker or eyebrow | 700 | 0.76rem, uppercase, letter spacing 0.1em | `--ct-blue-text` on light, Mist on teal |
| Body | 400 | 1rem to 1.05rem, line height 1.6 | `#2B5561` |
| Caption, credit | 400 | 0.72rem to 0.88rem | `#5A6C73` |

Weight 800 is the signature. Load it explicitly; the agency font link stops at 700, and a browser will fake the heavier weight badly. Uppercase is for kickers and small labels only. Headings, buttons, and labels are sentence case.

## Logo

Files in `logos/`:

- `connecting-tahoe-logo.png`: the full color logo on a transparent background. The lake sits inside three open rings (blue, brown, green) beside a stacked teal wordmark.
- `TRPALogo_COLOR.png`: the agency color logo that sits beside it in the header.

Rules:

- The logo has dark lettering, so it goes on white or a very light background only. Keep it off teal, navy, and photographs.
- It leads the header at 62px tall. The TRPA color logo follows at 46px, set off by a hairline. On phones both shrink but keep their order.
- Do not stretch, recolor, crop the rings, or add a shadow.
- The wordmark in the file measures `#0F4554`, a little lighter than the guide's teal. Use the guide's `#044554` everywhere outside the logo file.
- Where partner or funder logos are needed, put them in a white band above the footer, not in the header.

## Page patterns

`assets/page-template.html` is a working starter with every pattern below: copy it, replace the copy, and delete the bands you do not need. It links the token file and reads the semantic tokens.

### Header

White, sticky, about 76px tall, with a hairline and a faint teal shadow under it. Left to right: Connecting Tahoe logo, a two line title (small uppercase "Connecting Tahoe" over the plan name in teal 700), section links pushed right, then the TRPA logo behind a hairline. Agency pages use either a thin white header (map tools) or a navy band (table and document pages). Connecting Tahoe pages always use the white one, taller to fit two logos, because the logo cannot sit on a dark bar.

```css
header.topbar { position: sticky; top: 0; z-index: 1000; background: #fff; color: var(--ct-teal);
  box-shadow: 0 1px 0 var(--gray-border), 0 1px 6px rgba(4,69,84,.08); }
.bar .logo.program img { height: 62px; }
.bar .logo.agency-logo { padding-left: 1rem; border-left: 1px solid var(--gray-border); }
.bar .logo.agency-logo img { height: 46px; }
nav.sections a { color: var(--ct-teal); font-weight: 600; text-decoration: none; }
nav.sections a:hover { background: var(--ct-blue-light); }
nav.sections a.on { box-shadow: inset 0 -3px 0 var(--ct-blue); }
```

Below about 1200px the section links collapse into a menu button so the two logos never crowd each other.

### Hero

A full bleed photo over `--ct-teal-deep`, with a teal-deep gradient scrim so white text holds contrast. Eyebrow in Mist, h1 at 800, a one line subtitle, then two buttons: a solid primary and a ghost with a white border. Recheck the text against the photo whenever the photo changes; a scrim tuned to one image can fail on the next. With no photo, a solid `--ct-teal-deep` hero at a shorter height is fine; do not substitute a stock image or an illustration.

### Bands and kickers

Sections alternate white and the page tint, with generous vertical padding (5rem, 3.5rem on phones). Each opens with a kicker, then an h2. Long form sections use a split layout: text on one side, a full height photo on the other, stacking on phones.

### Buttons

```css
.btn { font: 700 .95rem 'Open Sans', sans-serif; padding: .72rem 1.2rem; border-radius: 8px; border: 2px solid transparent; }
.btn.primary { background: var(--ct-blue-text); color: #fff; }
.btn.primary:hover { background: #1B5E86; }
.btn.outline { color: var(--ct-blue-text); border-color: var(--ct-blue-text); background: #fff; }
.btn.outline:hover { background: var(--ct-blue-light); }
.btn.ghost { color: #fff; border-color: rgba(255,255,255,.75); background: rgba(3,50,61,.25); }  /* on photos and teal only */
```

### Cards

White, a 1px border in the border gray, 10px radius, and one colored edge: a 5px left edge in `--ct-blue` for document and contact cards, or a 5px top edge in any palette color for a set of named items such as plan goals. The colored edge is decoration, so the raw palette colors are fine there. Card text stays teal and body text.

### Schedule

Plan sites nearly always show a schedule. Use an ordered list drawn as a line of steps, with state carried by color and by words, never color alone:

| State | Line and dot | Label |
|---|---|---|
| Done | `--ct-green-text` | Date in `--ct-green-text` |
| Current | `--ct-red-text` | Date in `--ct-red-text`, plus a "We are here" pill (white on `--ct-red-text`) |
| Upcoming | `--ct-mist` line, white dot with a Mist border | Date in gray text |

The steps run across on wide screens and down the left edge on phones. On the page tint, darken the done date to `#4F6927`, since `--ct-green-text` is close to the limit there.

### Footer

Teal background, Mist text, white 600 weight links. Keep it short: the plan or agency name and a link to trpa.gov or the project contact.

### Focus ring

```css
:focus-visible { outline: 3px solid var(--ct-gold); outline-offset: 2px; box-shadow: 0 0 0 2px var(--ct-teal); }
```

The gold and teal pair shows on white, on the tint, on photos, and on teal, which a single color ring cannot do. Do not remove focus outlines without this replacement.

## Charts and maps

### Colorway

```javascript
const CT_COLORS = [
  '#2B94D1',  // Blue
  '#044554',  // Teal
  '#BA5B53',  // Red
  '#98CA4D',  // Green
  '#E4CB3F',  // Gold
  '#54746A',  // Sage
  '#9C6213',  // Ring brown
  '#679650',  // Ring green
];
```

The six guide colors in order, then the two logo ring colors. Keep to four series where you can. Green and Gold are under 3 to 1 on white, so a chart that uses them needs a second channel: direct labels on the marks, a thin teal outline, or a pattern. Do not swap in darker colors to dodge this, since the text steps are for words and would make charts drift from the brand.

### Plotly layout

```javascript
const CT_LAYOUT = {
  font: { family: 'Open Sans, system-ui, sans-serif', color: '#2B5561', size: 13 },
  title: { font: { color: '#044554', size: 16 } },
  paper_bgcolor: 'transparent',
  plot_bgcolor: 'transparent',
  margin: { t: 30, r: 20, b: 40, l: 50 },
  xaxis: { gridcolor: '#DCE3E6', linecolor: '#DCE3E6', tickfont: { color: '#5A6C73' } },
  yaxis: { gridcolor: '#DCE3E6', linecolor: '#DCE3E6', tickfont: { color: '#5A6C73' } },
  colorway: CT_COLORS,
  hoverlabel: { font: { family: 'Open Sans, sans-serif' } }
};
```

Extend the layout by spreading it, so chart settings add to the brand settings instead of replacing them:

```javascript
Plotly.newPlot('chart', traces, {
  ...CT_LAYOUT,
  barmode: 'group',
  legend: { orientation: 'h', y: 1.12 },
  yaxis: { ...CT_LAYOUT.yaxis, title: { text: 'Minutes' }, automargin: true }
}, { responsive: true, displayModeBar: false });
```

Put the chart's title in an HTML heading above it, not in a Plotly title, so it takes the 800 weight teal heading style and sits in the page outline. Give the chart container `role="img"` and an `aria-label` that states the finding, and follow it with a data table or a one sentence summary; `trpa-accessibility` has the full pattern. Grouped bars with more than three groups get cramped on a phone, so switch to horizontal bars or one small chart per group under about 640px.

For a single series, use Blue. For sequential data, run tints from `#E6F2F9` through Blue to Teal. For good and bad, use the green and red text steps, not raw Green and Red, when the marks are small.

### Maps

- Selection: `--brand-primary` at 28 percent fill with a 2px outline.
- Subject or focus feature: Red at 50 percent fill with a 3px outline.
- Buffers and study areas: a dashed Red outline with no fill.
- Basemap: `gray-vector`, so the palette reads over it.

## Writing and accessibility

These are public pages for residents, workers, and visitors, so write in plain language and spell out an acronym the first time it appears (the TSMO site does this in its title). The TRPA writing rules in `trpa-brand` apply in full: Oxford commas, "percent" spelled out, sentence case headings, and abbreviated months with dates.

Every Connecting Tahoe page must meet the agency accessibility target. Give each photo alt text, keep a skip link and the focus ring, and check a linked PDF before publishing it. Use `trpa-accessibility` for the scan and the contrast calculator; the ratios in this skill were computed with its `contrast.py` on Dec. 22, 2026 and should be rerun if a value changes.

## Relationship to other TRPA brands

| Element | TRPA agency | Connecting Tahoe |
|---|---|---|
| Primary | TRPA Blue `#0072CE` | Blue `#2B94D1` as a fill, `#2273A3` for text and buttons |
| Dark | Navy `#003B71` | Teal `#044554` |
| Accent | Orange `#E87722` | Red `#BA5B53` |
| Web font | Open Sans, headings at 700 | Open Sans, headings at 800 |
| Corners | 8px cards, 7px controls | The same |
| Header | Thin white with the TRPA color logo on map tools, navy with the white logo on table and document pages | Always white, Connecting Tahoe logo first, TRPA color logo second |
| Neutrals | Tinted toward navy | Tinted toward teal |

Pair this skill with `trpa-dashboard-stack` when the page has charts, maps, or tables, and with `trpa-storymap-to-webpage` when the page replaces a story map, as the TSMO site did.

## Design system and tokens

The living reference is the TRPA Design System page, which shows this brand under its preview switch: https://tools.trpa.gov/qa/data/design-system.html (served at https://trpa-agency.github.io/tools/qa/data/design-system.html until the tools.trpa.gov DNS is live; the path drops `qa/` when the page is promoted).

The token file is `assets/trpa-tokens.css` in the `trpa-agency/tools` repo. When a brand value changes, change it there, on the design system page, and in this skill together, so a rule changes in every place or in none.
