---
brand_id: academic-graphite
kind: brand
summary: Academic graphite — white field, ONE graphite (dark-grey) accent, cool-grey neutrals; the neutral grayscale alternative to academic-blue
primary_color: "#2B3138"
---

# Academic Graphite — Brand Specification

> Identity-only preset. No SVG page roster — pages are composed freely under these constraints.
> 视觉降噪 discipline: a white field, a cool-grey scale, and the **darkest** graphite as the single accent — emphasis by tone, not hue.

## I. Brand Overview

| Property | Value |
|---|---|
| Brand Name | Academic Graphite |
| Use Cases | Paper-reading / 文献汇报, journal clubs, research reports — when a neutral, hue-free, high-grade grayscale is preferred over navy |
| Tone | Restrained, neutral, precise, archival |

## II. Color Scheme

| Role | HEX | Provenance | Notes |
|---|---|---|---|
| primary (accent) | `#2B3138` | brand (fact) | Graphite (near-black grey). The single accent — section tabs, the decisive number, key nodes, title rule. Emphasis is *tone*, not color. |
| text-on-primary | `#FFFFFF` | brand (fact) | White on graphite fills / bars. |
| background | `#FFFFFF` | brand (fact) | Pure white field. |
| surface / secondary-bg | `#F4F5F6` | approx | Light cool-grey — key-message bar, panels, table zebra. |
| border / divider | `#E3E5E8` | approx | Light grey — hairline rules, table grid, box edges. |
| body-text | `#1C2024` | approx | Near-black ink for running copy. |
| muted-text | `#5E646C` | approx | Mid grey — captions, axis labels, source/meta. |
| helper-text | `#9097A0` | approx | Light grey — page numbers, fine print. |
| alert (rare) | `#B3261E` | approx | A genuine caution ONLY — < 1% of the deck. Not a second theme color. |

**视觉降噪:** a pure grayscale deck — white + greys, graphite as the darkest emphasis tone. No hue, no gradients; flat fills. (Choose `academic-blue` if you want one chromatic accent.)

## III. Typography

| Role | Family | Weight |
|---|---|---|
| title | `"Helvetica Neue", Arial, "Microsoft YaHei", "PingFang SC", sans-serif` | 700 |
| body | `"Helvetica Neue", Arial, "Microsoft YaHei", "PingFang SC", sans-serif` | 400 |
| serif-title (optional) | `Georgia, "Times New Roman", "Songti SC", SimSun, serif` | 700 |
| mono-meta | `"SF Mono", Consolas, "Courier New", monospace` | 400 |

> Projector-legible sans by default (body ≥ 16px on the 1280×720 canvas). System-safe stacks only — no `@font-face`.

## IV. Logo

No logo lockup; the cover uses a typographic title plus presenter / venue / date lines.

- Cover: title as the hero, a thin graphite rule beneath it; presenter · advisor/group · date below.
- Per-page: a slim graphite section tab (top-left) + a mono page number as corner furniture.
- Color: title inherits body ink `#1C2024`, or `#FFFFFF` reversed on a graphite bar.

## V. Voice & Tone

- Formality: rigorous, precise, measured — claim, then evidence, then caveat.
- Person: 中性书面 (neutral written register).
- Emoji: avoid.
- Abbreviations: spell-out-first-use; define terms before using them.

## VI. Icon Style

- Preference: thin stroke, geometric, monoline.

> Use the `tabler-outline` library. Icons inherit ink `#1C2024` or the graphite accent — single color, never multicolor.
