---
brand_id: academic-blue
kind: brand
summary: Academic deep-navy — white field, ONE deep-blue accent, slate-grey neutrals; paper-reading reports, journal clubs, research talks
primary_color: "#14365C"
---

# Academic Blue — Brand Specification

> Identity-only preset. No SVG page roster — pages are composed freely under these constraints.
> 视觉降噪 discipline: a white field carries the deck; **one** deep-navy accent does all the emphasis.

## I. Brand Overview

| Property | Value |
|---|---|
| Brand Name | Academic Blue |
| Use Cases | Paper-reading / 文献汇报, journal clubs, research-progress reports, group seminars, qualifying talks |
| Tone | Rigorous, precise, calm, research-oriented |

## II. Color Scheme

| Role | HEX | Provenance | Notes |
|---|---|---|---|
| primary (accent) | `#14365C` | brand (fact) | Deep navy. The single accent — section tabs, the decisive number, key diagram nodes, title rule. |
| text-on-primary | `#FFFFFF` | brand (fact) | White on navy fills / accent bars. |
| background | `#FFFFFF` | brand (fact) | Pure white field — every page sits on it. |
| surface / secondary-bg | `#F4F6F9` | approx | Very light blue-grey — key-message bar, panels, table zebra. |
| border / divider | `#E2E7EE` | approx | Light grey-blue — hairline rules, table grid, box edges. |
| body-text | `#1C2430` | approx | Near-black ink (slight blue cast) for running copy. |
| muted-text | `#5B6573` | approx | Slate grey — captions, axis labels, source/meta. |
| helper-text | `#8A93A0` | approx | Light slate — page numbers, fine print. |
| alert (rare) | `#B3261E` | approx | A genuine caution ONLY — < 1% of the deck. Not a second theme color. |

**视觉降噪:** white + navy + grey. Do not introduce a second hue for decoration; rank and emphasize with the single navy accent, scale, and hairline rules. No gradients; flat fills.

## III. Typography

| Role | Family | Weight |
|---|---|---|
| title | `"Helvetica Neue", Arial, "Microsoft YaHei", "PingFang SC", sans-serif` | 700 |
| body | `"Helvetica Neue", Arial, "Microsoft YaHei", "PingFang SC", sans-serif` | 400 |
| serif-title (optional) | `Georgia, "Times New Roman", "Songti SC", SimSun, serif` | 700 |
| mono-meta | `"SF Mono", Consolas, "Courier New", monospace` | 400 |

> Projector-legible sans by default (body ≥ 16px on the 1280×720 canvas). The optional serif title face suits humanities papers. Numerals set cleanly for data. System-safe stacks only — no `@font-face`.

## IV. Logo

No logo lockup; the cover uses a typographic title plus presenter / venue / date lines.

- Cover: title as the hero, a thin navy rule beneath it; presenter · advisor/group · date below.
- Per-page: no mark to stamp — a slim navy section tab (top-left) + a mono page number serve as corner furniture.
- Color: title inherits body ink `#1C2430`, or `#FFFFFF` reversed on a navy bar.

## V. Voice & Tone

- Formality: rigorous, precise, measured — claim, then evidence, then caveat.
- Person: 中性书面 (neutral written register).
- Emoji: avoid.
- Abbreviations: spell-out-first-use; define terms before using them.

## VI. Icon Style

- Preference: thin stroke, geometric, monoline.

> Use the `tabler-outline` library. Icons inherit ink `#1C2430` or the navy accent — single color, never multicolor.
