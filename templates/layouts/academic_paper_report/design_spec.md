---
layout_id: academic_paper_report
kind: layout
summary: Paper-reading / journal-club report — 10 archetypes mapped to the 5-module structure (cover, roadmap, section-divider, background, method-pipeline, result-figure, result-table, conclusion, outlook, ending). White field, single dark accent, assertion titles, figure-first.
canvas_format: ppt169
page_count: 10
page_types: [cover, toc, chapter, content, ending]
---

# Academic Paper-Report Layout — Design Specification

> Engine-neutral SVG skeletons for a **paper-reading report** (文献汇报 / journal club), paired with
> mode `academic` + visual style `academic-clean` + a `academic-*` brand. Pass this directory at
> Step 3 to load the roster; the Strategist maps pages in `spec_lock.md ## page_layouts`, the
> Executor inherits the structure and **recolors from `spec_lock.colors`** (§XI). Single accent only —
> this is a paper *report*, distinct from the blue+red `academic_defense` thesis-defense template.

---

## I. Template Overview

| Property | Description |
|---|---|
| **Template Name** | academic_paper_report |
| **Use Cases** | Paper-reading reports, journal clubs, research-progress shares, group seminars |
| **Design Tone** | Rigorous, calm, research-oriented; 提炼关键词 · 视觉降噪 · 能画图绝不打字 · 呼吸感留白 |
| **Theme Mode** | White field + ONE dark accent (navy or graphite) + grey neutrals |
| **Mode / Visual style** | `academic` / `academic-clean` |

## II. Canvas Specification

| Property | Value |
|---|---|
| **Format** | Standard 16:9 |
| **Dimensions** | 1280 × 720 px |
| **viewBox** | `0 0 1280 720` |
| **Margins** | Left/Right 64px, Top 48px, Bottom 40px |
| **Safe area** | x: 64–1216, y: 48–680 |

## III. Page Structure, Type & Color Tokens

**Page chrome (content pages):** a slim accent **section tab** + assertion title at top (no heavy
full-width header bar); an optional one-line **key-message / takeaway** under the title; a generous
content area; a thin footer rule with source · module name · page number.

**Type scale** (px; projector-legible sans, body ≥ 16; optional serif title):

| Role | Size | Weight | Notes |
|---|---|---|---|
| Cover title | 46–52 | 700 | paper title, 1–2 lines |
| Assertion title (page) | 32–34 | 700 | full-sentence takeaway, not a label |
| Section-divider numeral | 200 | 700 | accent, fill-opacity 0.12 (faint) |
| Section-divider name | 38–40 | 700 | the module name |
| Key message / takeaway | 20–22 | 600 | one line under the title |
| Body | 16–18 | 400 | line-height 1.5; ≤ ~6 lines/page |
| Decisive number (stat) | 64–80 | 700 | accent |
| Caption / axis / meta | 12–13 | 400 | mono, muted |

**Placeholder skin** (academic-blue reference; Executor swaps for the locked `academic-*` brand):

| Token | Placeholder hex | Recolors to (`spec_lock.colors`) |
|---|---|---|
| background | `#FFFFFF` | `bg` |
| accent (tab / number / node / rule) | `#14365C` | `accent` / `primary` |
| text on accent | `#FFFFFF` | derived |
| surface (key-message bar / panel) | `#F4F6F9` | `secondary_bg` |
| body text | `#1C2430` | `text` |
| muted text | `#5B6573` | `text_secondary` |
| hairline / border | `#E2E7EE` | `border` |

> 视觉降噪: white + one accent + grey. The accent marks the single thing that matters per page.

## IV. Page Types & rhythm
Cover/divider/ending are **anchor**; background/conclusion/outlook are **breathing** (one assertion + whitespace); method-pipeline/result-figure/result-table are **dense** (a diagram or figure+table). The five modules: ①→background ②→method-pipeline ③→result-figure + result-table ④→conclusion ⑤→outlook.

## V. SVG Page Roster

| File | Role | Rhythm | Module | Structure |
|---|---|---|---|---|
| `academic_paper_report_01_cover.svg` | cover | anchor | — | Paper title (hero) + thin accent rule; reporter · advisor/group · date; venue/year + DOI line. |
| `academic_paper_report_02_roadmap.svg` | toc | anchor | — | The five modules as a numbered roadmap (01–05) with one-line each; current-step accent. |
| `academic_paper_report_03_section_divider.svg` | chapter | anchor | any | Big faint accent numeral (1–5) + module name + one-line framing; slim accent tab. |
| `academic_paper_report_04_background.svg` | content | breathing | ① | Assertion title + 2–3 sentence key message (field + core problem); generous whitespace. |
| `academic_paper_report_05_method_pipeline.svg` | content | dense | ② | Horizontal flowchart of the technical path — 3–5 boxed steps + arrows (logic diagram). |
| `academic_paper_report_06_result_figure.svg` | content | dense | ③ | Assertion title + a large figure placeholder (centered) + one-line plain-language takeaway. |
| `academic_paper_report_07_result_table.svg` | content | dense | ③ | Assertion title + a results table; the single decisive number/row in the accent. |
| `academic_paper_report_08_conclusion.svg` | content | breathing | ④ | Assertion conclusion + 2–3 sentence implication for our own work; one accent highlight box. |
| `academic_paper_report_09_outlook.svg` | content | breathing | ⑤ | Core takeaway + reference value + limitations; 2–3 short keyed points. |
| `academic_paper_report_10_ending.svg` | ending | anchor | — | Thanks / Q&A + key references list + contact; thin accent rule. |

## VI. Layout Patterns
Single-column centered (cover, divider, background, conclusion, ending) · horizontal pipeline (method) · figure-centered with caption (results) · table (data) · numbered roadmap (toc).

## VII. Spacing
Title→content ≥ 32px · key-message bar h≈44 · content block gap 24px · table row 36–40px · footer rule at y≈672 · breathing pages 40–50% empty. Data-highlight box = thin-bordered rect (no shadow), `rx` 0–4.

## VIII. SVG Technical Constraints
viewBox `0 0 1280 720`; `<rect>` backgrounds; one logical line = one `<text>` + inline `<tspan>` (x/y/dy only on real new lines); transparency via `fill-opacity`/`stroke-opacity` (no `rgba()`); **forbidden:** `mask`, `<style>`, `class`, `<foreignObject>`, `textPath`, `@font-face`, `animate*`, `<script>`, `<symbol>`+`<use>`, `<g opacity>`; `clipPath` only on `<image>`; markers (triangle/diamond/oval) in `<defs>` with `orient="auto"`. Raw Unicode (— – → ·); escape XML `& < >`. Chart pages carry `<!-- chart-plot-area: ... -->`.

## IX. Placeholders
`{{PAPER_TITLE}}` `{{AUTHORS}}` `{{VENUE_YEAR}}` `{{DOI}}` `{{REPORTER}}` `{{ADVISOR}}` `{{GROUP}}` `{{DATE}}` `{{MODULE_NUM}}` `{{MODULE_NAME}}` `{{ASSERTION_TITLE}}` `{{KEY_MESSAGE}}` `{{STEP_N_LABEL}}` `{{STEP_N_DESC}}` `{{TAKEAWAY}}` `{{FIGURE_CAPTION}}` `{{TABLE_*}}` `{{STAT_VALUE}}` `{{STAT_LABEL}}` `{{IMPLICATION}}` `{{POINT_N}}` `{{REF_N}}` `{{SOURCE}}` `{{PAGE_NUM}}`.

## X. Components
**Section tab** (slim accent rect + module label). **Assertion title** (full-sentence takeaway). **Pipeline** (boxed steps + arrowhead markers). **Figure box** (placeholder `<rect>` + framed + caption). **Results table** (hairline grid, one accent row/number). **Data-highlight box** (thin accent-bordered rect + big accent number + label). **Footer** (hairline + source · module · page).

## XI. Usage & Recolor
1. Pass this directory at Step 3 (or use the `academic_paper` deck preset, which also brings the brand) so files copy into `<project>/templates/`.
2. Strategist locks `mode: academic`, `visual_style: academic-clean`, an `academic-*` brand; maps pages in `## page_layouts` (`P0N: academic_paper_report_0N_<name>`) and sets `page_rhythm`.
3. Executor batch-reads the roster, then per page maps the placeholder skin → `spec_lock.colors` and fills `{{...}}`. One accent only; assertion titles; figure/diagram first; ≤ ~6 lines of text.
