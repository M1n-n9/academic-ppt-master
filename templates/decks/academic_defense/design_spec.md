---
deck_id: academic_defense
kind: deck
summary: One-path academic-defense preset — fuses the academic-navy brand + academic_defense_deck layout and recommends mode academic (dense-defense profile). Pass this single path at Step 3 to set up a 答辩 / 开题 / 中期 / detailed 文献汇报 deck.
canvas_format: ppt169
page_count: 12
primary_color: "#16365C"
---

# Academic Defense Deck — Design Specification

> **Fused preset.** Identity = `academic-navy` brand · Structure = `academic_defense_deck` layout ·
> Recommended mode = `academic` (dense-defense profile) · Recommended visual style = `academic-defense`.
> Pass this directory at Step 3 to load the whole dense-defense setup from one path, then supply the
> paper (PDF / URL / Markdown). Natively editable PPTX, SVG → DrawingML, **no HTML**. The dense,
> committee-grade counterpart to the `academic_paper` minimalist preset.

## I. Template Overview

| Property | Value |
|---|---|
| Deck Name | academic_defense (Academic Defense Deck) |
| Use Cases | 学位论文答辩, 开题 / 中期报告, detailed 文献汇报, 课题组汇报 |
| Design Intent | A committee reads a stand-alone deck under scrutiny: every page is a chrome-framed multi-panel board that *proves* one message with diagrams, embedded paper figures, charts/tables, KPI, and a takeaway box. Dense but organized — the polished 答辩 look. |
| Mode | `academic` · dense-defense (五模块：研究背景与目的 · 技术路径 · 研讨成果 · 研究结论与讨论 · 展望与借鉴) |
| Visual style | `academic-defense` (navy chrome, numbered soft-tinted panels, pastel-node diagrams + embedded figures, charts/tables/KPI, takeaway box) |
| Theme Mode | White field framed by navy chrome + soft-blue panels + pastel diagram nodes + ONE red highlight |

## II. Color Scheme (from brand `academic-navy`)

| Role | HEX | Notes |
|---|---|---|
| background | `#FFFFFF` | white field |
| navy (anchor) | `#16365C` | chrome, section titles, panel tabs, table header, arrows, key nodes |
| navy-deep | `#0E2742` | cover / divider field, gradient floor |
| accent (red) | `#C0392B` | the single critical fact / caution / decisive contrast — < 10% of deck |
| panel-tint | `#EEF3FA` | soft-blue panel / key-message band |
| panel-tint-2 | `#F4F6F9` | light blue-grey panel, table zebra |
| accent-tint | `#FBEEEC` | takeaway / alert box fill (with red bar) |
| border | `#D8E0EC` | hairlines, panel edges, chrome rules, table grid |
| body text | `#1C2430` | running copy & titles |
| muted text | `#5B6573` | captions, labels, axis text, source/meta |
| helper text | `#8A93A0` | page numbers, fine print, inactive nav |

> Diagram-node pastel set (nodes only, navy/ink text): blue `#DCE6F5`/`#9DB6DC`, green
> `#DCEBDC`/`#9CC79B`, purple `#E4DEF0`/`#B7A9D6`, yellow `#FBF1CE`/`#E0C97A`, pink
> `#F8DEE2`/`#E3A7B0`, neutral `#EEF1F5`/`#CAD2DE`. 视觉降噪 by organization: navy structure +
> soft-blue tints + the fixed pastel set + ONE red highlight — never a rainbow.

## III. Typography

| Role | Family | Weight |
|---|---|---|
| title | `"Helvetica Neue", Arial, "Microsoft YaHei", "PingFang SC", sans-serif` | 700 |
| body | `"Helvetica Neue", Arial, "Microsoft YaHei", "PingFang SC", sans-serif` | 400 |
| mono-meta (ASCII only) | `"SF Mono", Consolas, "Courier New", monospace` | 400 |

> Projector-legible: body ≥ 15px on 1280×720; panel labels 17–18px bold; section titles 26–30px;
> KPI 88–96px. **Mono is ASCII-only** (no CJK glyphs) — any Chinese run uses the sans stack.

## IV. Page Roster (from layout `academic_defense_deck`) & module map

Sidebar-TOC chrome on every content page; **no full-page dividers**. 12 worked-example pages:

| File | Role | Module |
|---|---|---|
| `..._01_cover.svg` | cover | — |
| `..._02_roadmap.svg` | toc | — (5 modules + sub-topics) |
| `..._03_background.svg` | content | ① 4-column瓶颈分析 + O(n) vs O(1) 对比图 |
| `..._04_goal.svg` | content | ① 研究目标 + 三大核心贡献 |
| `..._05_architecture.svg` | content | ② 架构图 + 超参数表 + 每层结构 |
| `..._06_attention_types.svg` | content | ② 三种注意力 + 位置编码公式 |
| `..._07_mechanism.svg` | content | ③ 公式 + 论文图 + 四步流程 |
| `..._08_complexity.svg` | content | ③ 复杂度表 (Table 1) + 路径对比 |
| `..._09_results.svg` | content | ③ 结果表 (Table 2) + BLEU 柱状图 + KPI |
| `..._10_ablation.svg` | content | ③ 消融表 (Table 3) + 注意力可视化 |
| `..._11_conclusion.svg` | content | ④ 结论 + 对本组启发 |
| `..._12_outlook_qa.svg` | ending | ⑤ 展望与借鉴 + Q&A |

> Modules ②–③ get multiple boards (mechanism / complexity / results / ablation) — **don't compress
> them**. Each page lands concrete numbers, a redrawn table/chart, or the paper's own figure. The
> bundled SVGs are the worked *Attention Is All You Need* example, fully resolved.

## V. Usage
1. Pass `templates/decks/academic_defense/` at Step 3 — identity + structure load together; the Strategist locks `mode: academic` (dense-defense), `visual_style: academic-defense`, brand `academic-navy`.
2. Supply the paper; the Strategist narrows the Eight Confirmations to deck-content fields (page count, the paper's outline mapped to the 5 modules, which paper figures to embed, tone).
3. **Extract the paper's own figures** (architecture, mechanism schematic, key result plot) to `images/` and embed them in white figure-panels with `图 N ·` captions, beside redrawn pastel-node diagrams.
4. Executor inherits the chrome + panel grid, recolors from `spec_lock.colors`, and hand-writes each page as a dense board that proves one message — diagrams over prose, one red highlight, one takeaway box.
