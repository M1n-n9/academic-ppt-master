---
deck_id: academic_paper
kind: deck
summary: One-path academic paper-report preset — fuses the academic-blue brand + academic_paper_report layout and recommends mode academic. Pass this single path at Step 3 to set up a 文献汇报 deck.
canvas_format: ppt169
page_count: 10
primary_color: "#14365C"
---

# Academic Paper-Report Deck — Design Specification

> **Fused preset.** Identity = `academic-blue` brand · Structure = `academic_paper_report` layout ·
> Recommended mode = `academic` · Recommended visual style = `academic-clean`.
> Pass this directory at Step 3 to load the whole academic setup from one path, then supply the paper
> (PDF / URL / Markdown). Natively editable PPTX, SVG → DrawingML, **no HTML**. Single accent only.

## I. Template Overview

| Property | Value |
|---|---|
| Deck Name | academic_paper (Academic Paper-Report) |
| Use Cases | Paper-reading reports, journal clubs, research-progress shares, group seminars (文献汇报) |
| Design Intent | A busy committee grasps one paper's core contribution in minutes, via a fixed 5-module structure with assertion titles and figure-first evidence pages. |
| Mode | `academic` (五模块：研究背景与目的 · 技术路径 · 研讨成果 · 研究结论与讨论 · 展望与借鉴) |
| Visual style | `academic-clean` (white field, single dark accent, keyword discipline, logic-diagram-first, breathing whitespace) |
| Theme Mode | Light — white field + ONE deep-navy accent + grey neutrals |

## II. Color Scheme (from brand `academic-blue`)

| Role | HEX | Notes |
|---|---|---|
| background | `#FFFFFF` | white field |
| primary / accent | `#14365C` | the single accent — section tabs, decisive numbers, key nodes, title rules |
| text-on-accent | `#FFFFFF` | reversed text on navy fills |
| surface / secondary-bg | `#F4F6F9` | key-message bar, panels, table zebra |
| body text | `#1C2430` | running copy |
| muted text | `#5B6573` | captions, axis labels, source/meta |
| border / divider | `#E2E7EE` | hairline rules, table grid |
| alert (rare) | `#B3261E` | genuine caution only, < 1% |

> Swap to `academic-graphite` for a hue-free grayscale variant. 视觉降噪: one accent, never a rainbow.

## III. Typography

| Role | Family | Weight |
|---|---|---|
| title | `"Helvetica Neue", Arial, "Microsoft YaHei", "PingFang SC", sans-serif` | 700 |
| body | `"Helvetica Neue", Arial, "Microsoft YaHei", "PingFang SC", sans-serif` | 400 |
| serif-title (optional) | `Georgia, "Times New Roman", "Songti SC", SimSun, serif` | 700 |
| mono-meta | `"SF Mono", Consolas, "Courier New", monospace` | 400 |

> Projector-legible: body ≥ 16px on the 1280×720 canvas. Assertion titles 32px; cover 48px.

## IV. Page Roster (from layout `academic_paper_report`) & module map

| File | Role | Module |
|---|---|---|
| `academic_paper_report_01_cover.svg` | cover | — |
| `academic_paper_report_02_roadmap.svg` | toc | — (the 5 modules) |
| `academic_paper_report_03_section_divider.svg` | chapter | opens each module |
| `academic_paper_report_04_background.svg` | content | ① 研究背景与目的 |
| `academic_paper_report_05_method_pipeline.svg` | content | ② 技术路径 |
| `academic_paper_report_06_result_figure.svg` | content | ③ 研讨成果 |
| `academic_paper_report_07_result_table.svg` | content | ③ 研讨成果 |
| `academic_paper_report_08_conclusion.svg` | content | ④ 研究结论与讨论 |
| `academic_paper_report_09_outlook.svg` | content | ⑤ 展望与借鉴 |
| `academic_paper_report_10_ending.svg` | ending | — |

> A real deck repeats modules ②–③ pages as the paper needs (e.g. two result-figure pages). The
> Strategist sets `page_rhythm` (anchor/dense/breathing) and `page_layouts` per the roster.

## V. Usage
1. Pass `templates/decks/academic_paper/` at Step 3 — identity + structure load together; the Strategist locks `mode: academic`, `visual_style: academic-clean`, brand `academic-blue`.
2. Supply the paper; the Strategist narrows the Eight Confirmations to deck-content fields (page count, the paper's outline mapped to the 5 modules, tone).
3. Executor inherits the roster, recolors any placeholder skin → these colors, and hand-writes pages with assertion titles, figure-first evidence, ≤ ~6 text lines, breathing whitespace.
