# Brand colors against WCAG contrast

Computed Dec. 18, 2026 with `scripts/contrast.py` (the WCAG relative luminance formula). Rerun it when a brand value changes; do not trust a ratio written in a comment.

Thresholds: 4.5:1 for body text, 3:1 for large text (24 px, or 18.66 px bold), and 3:1 for anything that is not text but carries meaning: input borders, focus rings, icons, and chart marks (1.4.11).

## TRPA agency palette

| Token | Hex | On white | On `#F5F5F5` | Text use |
|---|---|---|---|---|
| `--trpa-navy` | `#003B71` | 11.27 | 10.33 | Any size |
| `--trpa-gray-dark` | `#333333` | 12.63 | 11.59 | Any size |
| `--trpa-forest` | `#4A6118` | 6.97 | 6.39 | Any size |
| `--trpa-brick` | `#9C3E27` | 6.71 | 6.15 | Any size |
| `--trpa-gray-medium` | `#666666` | 5.74 | 5.27 | Any size |
| `--trpa-purple` | `#7B6A8A` | 4.92 | 4.51 | Any size, barely |
| `--trpa-blue` | `#0072CE` | 4.89 | 4.48 | Any size on white; fails on `#F5F5F5`, passes on the token `--gray-bg` `#F5F7FA` at 4.55 |
| `--trpa-earth` | `#B47E00` | 3.54 | 3.25 | Large text only; use `#956800` for small text |
| `--trpa-orange` | `#E87722` | 2.96 | 2.72 | Never text; use `#AD5919` for small text. White text on an orange button fails |
| `--trpa-olive` | `#B5A64C` | 2.46 | 2.26 | Never text, and fails 3:1 as a chart mark |
| `--trpa-ice` | `#B4CBE8` | 1.66 | 1.52 | Background only. Navy on ice is 6.79 |

White text on TRPA Blue is 4.89 and passes. Earlier notes that TRPA Blue falls under 4.5 on white were wrong; it is EIP Blue that does.

## EIP palette

| Token | Hex | On white | Text use |
|---|---|---|---|
| `--eip-navy` | `#0B1F41` | 16.32 | Any size |
| `--eip-blue-text` | `#0068A8` | 5.92 | Any size; this is the text step for EIP Blue |
| `--eip-blue` | `#007DC3` | 4.45 | Large text and fills only. White text on an EIP Blue button fails for normal size labels |
| `--eip-orange` | `#F16022` | 3.26 | Large text only; use `--eip-alert-text` `#B5430E` |
| `--eip-green` | `#6EBE44` | 2.30 | Never text. White on green fails; use navy text on green (7.08) |

## Tahoe Living palette

| Token | Hex | On white | On cream `#F7F3ED` | Text use |
|---|---|---|---|---|
| `--tl-text-primary` | `#2C2C2C` | 13.97 | 12.63 | Any size |
| `--tl-forest` | `#2D5A3D` | 7.95 | 7.19 | Any size |
| `--tl-text-secondary` | `#5A5A5A` | 6.90 | 6.24 | Any size |
| `--tl-pine` | `#3D6B4E` | 6.16 | 5.57 | Any size |
| `--tl-sage` | `#5B7B6B` | 4.68 | 4.23 | White cards only; on the cream page use `#526F61` or forest |
| `--tl-terracotta` | `#C4704B` | 3.64 | 3.29 | Large text only; white on terracotta buttons fails |
| `--tl-text-muted` | `#8A8A8A` | 3.45 | 3.12 | Placeholder and disabled only (disabled controls are exempt) |
| `--tl-sky` | `#6BA3BE` | 2.76 | 2.50 | Never text |
| `--tl-gold` | `#D4A843` | 2.21 | 2.00 | Never text |

## Connecting Tahoe palette

Computed Dec. 22, 2026. The page tint is `#F3F7F8` and the light blue well is `#E6F2F9`.

| Token | Hex | On white | On page tint | On teal `#044554` | Text use |
|---|---|---|---|---|---|
| `--ct-teal` | `#044554` | 10.58 | 9.81 | n/a | Any size |
| body text | `#2B5561` | 8.16 | 7.56 | 1.30 | Any size on light |
| gray text | `#5A6C73` | 5.49 | 5.09 | 1.93 | Any size on light; 4.82 on the well |
| `--ct-red-text` | `#A7524B` | 5.31 | 4.93 | 1.99 | Any size on light. White on it is 5.31 |
| `--ct-blue-text` | `#2273A3` | 5.19 | 4.81 | 2.04 | Any size on light; 4.55 on the well. White on it is 5.19 |
| `--ct-sage` | `#54746A` | 5.14 | 4.77 | 2.06 | Any size on light |
| `--ct-green-text` | `#5B792E` | 4.98 | 4.61 | 2.13 | White, the tint, and its own tint (4.52). Fails on the well at 4.37 |
| warning text | `#7D6F22` | 5.04 | 4.67 | 2.10 | White, the tint, and its own tint (4.62). Fails on the well at 4.42 |
| `--ct-red` | `#BA5B53` | 4.46 | 4.13 | 2.37 | Large text and fills only. White on it fails for normal size labels |
| `--ct-blue` | `#2B94D1` | 3.35 | 3.11 | 3.15 | Never small text. White on a Blue button fails; use `--ct-blue-text` as the fill |
| `--ct-green` | `#98CA4D` | 1.93 | 1.79 | 5.49 | Never text on light. Passes as text on teal |
| `--ct-gold` | `#E4CB3F` | 1.63 | 1.51 | 6.51 | Never text on light. Passes on teal; the focus ring pairs it with a teal ring |
| `--ct-mist` | `#BFDDEE` | 1.42 | 1.32 | 7.45 | Text on teal only |

In the Connecting Tahoe chart sequence, Green (1.93) and Gold (1.63) fall under 3:1 on white, so they need the direct labels or teal outline described under Chart colors, with `#044554` in place of navy.

## Semantic tokens in `trpa-agency/tools` `assets/trpa-tokens.css`

Pages should read the semantic tokens, not raw hex. These pairs were checked as the stylesheet sets them:

| Pair | Ratio | Result |
|---|---|---|
| Agency `--brand-primary-text` on `--gray-bg` | 4.55 | Pass |
| Agency `--gray-text` on white | 4.59 | Pass |
| Agency `--gray-text` on `--gray-bg` | 4.28 | **Fail** for help text in inset wells |
| Agency `--status-warning-text` on `--status-warning-light` | 4.33 | **Fail** for warning badges |
| EIP white on `--brand-primary` (button) | 4.45 | **Fail** for normal size button labels |
| EIP `--brand-primary-text` on white or `--gray-bg` | 5.92, 5.52 | Pass |
| Tahoe Living `--brand-primary-text` on `--gray-bg` (cream) | 4.23 | **Fail** for links on the page background |
| Tahoe Living `--status-warning-text` on its light | 5.80 | Pass |
| LT Info `--status-warning-text` on its light | 3.17 | **Fail** |
| LT Info `--status-success` on its light | 3.98 | **Fail** |
| LT Info `--status-danger` on its light | 4.37 | **Fail** |

The LT Info values are sampled from ESA's host site, so the failures are in the vendor's shell too. Our embeds should not copy them for text; report them to Jeanne for ESA. Fix the TRPA token failures in the tools repo first (the canonical source), then recopy wherever the tokens are vendored.

## Chart colors

The default chart sequence is `#0072CE, #003B71, #E87722, #4A6118, #9C3E27, #B5A64C, #7B6A8A, #B4CBE8`. Against a white plot area, orange (2.96), olive (2.46), and ice (1.66) fall under the 3:1 that 1.4.11 asks of marks a reader has to tell apart. Do not change the brand sequence to fix this. Instead do one of these, in order of preference:

1. Label the series directly (text at the line end or on the bar), so color is not the only way to tell them apart. This also satisfies 1.4.1.
2. Give light fills a navy outline: `marker: { line: { color: '#003B71', width: 1 } }` for bars and points.
3. Add a second visual channel: `line.dash` for lines, `marker.symbol` for points, `marker.pattern.shape` for bars.

Any one of these, plus the data table described in `components.md`, makes the chart pass.

## Quick checks

```
python scripts/contrast.py "#5B7B6B" "#FFFFFF" "#F7F3ED"
python scripts/contrast.py --fix "#E87722" "#FFFFFF"
```

`--fix` gives the nearest darker step that passes. Darkening keeps the hue, so it usually still reads as the brand color.
