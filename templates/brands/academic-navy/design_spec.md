---
brand_id: academic-navy
kind: brand
summary: Academic deep-navy defense — white field, deep-navy anchor + restrained red highlight, soft-blue panels, pastel diagram nodes; thesis-defense / open-topic-report / journal-club decks
primary_color: "#16365C"
---

# Academic Navy — Brand Specification

> Identity-only preset for **information-dense academic-defense decks** (答辩 / 开题报告 / 文献汇报).
> A white field carries the deck; a deep-navy anchor does the structure, soft-blue panels group
> content, a restrained red marks the single most critical fact, and a fixed pastel set fills
> diagram nodes. Denser than `academic-blue` — built to match polished defense slides, not minimalist
> whitespace decks. Pair with visual style `academic-defense`.

## I. Brand Overview

| Property | Value |
|---|---|
| Brand Name | Academic Navy |
| Use Cases | 硕博学位论文答辩, 开题/中期报告, 文献汇报 / journal club, 课题组汇报, qualifying talks |
| Tone | Rigorous, structured, confident, committee-facing |

## II. Color Scheme

| Role | HEX | Provenance | Notes |
|---|---|---|---|
| primary (anchor) | `#16365C` | brand (fact) | Deep navy. Header/footer chrome, section titles, panel tabs, key diagram nodes, table header, the structural skeleton. |
| primary-deep | `#0E2742` | approx | Darker navy — cover field, divider field, gradient floor. |
| text-on-primary | `#FFFFFF` | brand (fact) | White on navy fills / chrome / tabs. |
| accent (highlight) | `#C0392B` | brand (fact) | Restrained brick red. The single most critical number, an alert/caution, the decisive contrast row. < 10% of the deck — never decoration. |
| background | `#FFFFFF` | brand (fact) | Pure white field. |
| panel-tint | `#EEF3FA` | approx | Soft blue — primary panel/card fill, grouping background, key-message band. |
| panel-tint-2 | `#F4F6F9` | approx | Light blue-grey — secondary panel, table zebra, neutral box. |
| accent-tint | `#FBEEEC` | approx | Soft red wash — the takeaway/alert box fill (pairs with `accent`). |
| border / divider | `#D8E0EC` | approx | Light blue-grey — hairlines, panel edges, table grid, chrome rules. |
| body-text | `#1C2430` | approx | Near-black ink (blue cast) for running copy and titles. |
| muted-text | `#5B6573` | approx | Slate grey — captions, labels, axis text, source/meta. |
| helper-text | `#8A93A0` | approx | Light slate — page numbers, fine print, inactive nav. |

### Diagram-node pastel set (fixed — for flow/architecture nodes only)
Mirrors the friendly schematic palette of academic figures (and the Transformer paper's own Fig.1/2),
so redrawn diagrams sit beside embedded paper figures without clashing. Each node is a pastel fill
with **navy or near-black text** and a `#1.5px` darker hairline border.

| Node role | Fill | Border | Text |
|---|---|---|---|
| blue node (compute/main) | `#DCE6F5` | `#9DB6DC` | `#16365C` |
| green node (output/ok) | `#DCEBDC` | `#9CC79B` | `#1C2430` |
| purple node (attention/core) | `#E4DEF0` | `#B7A9D6` | `#1C2430` |
| yellow node (transform/gate) | `#FBF1CE` | `#E0C97A` | `#1C2430` |
| pink node (mask/caution) | `#F8DEE2` | `#E3A7B0` | `#1C2430` |
| neutral node (io/data) | `#EEF1F5` | `#CAD2DE` | `#1C2430` |

> The pastel set is **only** for diagram nodes. Running structure (chrome, titles, tabs, KPI numbers)
> stays navy; the single critical fact may go red. Never recolor body text or panels with pastels.

## III. Typography

| Role | Family | Weight |
|---|---|---|
| title | `"Helvetica Neue", Arial, "Microsoft YaHei", "PingFang SC", sans-serif` | 700 |
| body | `"Helvetica Neue", Arial, "Microsoft YaHei", "PingFang SC", sans-serif` | 400 |
| label (tab/eyebrow) | same sans | 600 |
| mono-meta | `"SF Mono", Consolas, "Courier New", monospace` | 400 |

> Projector-legible sans throughout (body ≥ 15px on 1280×720; panel labels 16–18px bold; section
> titles 26–30px). Clean tabular numerals for KPI and tables. System-safe stacks only.

## IV. Logo / chrome furniture

No external logo required; the deck is framed by **persistent chrome** instead:

- **Top header band** (h ≈ 40px): left = institution / report-type eyebrow (mono or 600 sans, navy);
  right = current section name + progress dots (●○○○○). A 1px navy/border rule under it.
- **Bottom footer band** (h ≈ 36px): left = presenter · role; center = section nav circles ①–⑤
  (current filled navy, rest hollow); right = `NN / NN` page number (mono). A 1px rule above it.
- **Cover** has its own full-navy treatment (no chrome); section dividers carry a reduced chrome.
- A small institution crest/logo, if provided, sits top-left of the header (≤ 28px).

## V. Voice & Tone

- Formality: rigorous, structured, measured — claim → evidence → caveat.
- Person: 中性书面 (neutral written register).
- Emoji: avoid.
- Abbreviations: spell-out-first-use; define terms before using them.

## VI. Icon Style

- Preference: thin monoline, geometric, single-color (navy `#16365C`, or red `#C0392B` only on the
  one critical mark). Numbered circle/square tabs are the primary "icon"; topic glyphs (database,
  funnel, gear, chart, target, etc.) are simple inline line drawings.
- Use the `tabler-outline` library when stamping named icons; never multicolor.
