---
layout_id: academic_defense_deck
kind: layout
summary: Dense academic-defense deck — sidebar-TOC chrome, multi-panel substance boards mapped to the 5-module structure (cover, roadmap, background, goal, architecture, attention-types, mechanism, complexity, results, ablation, conclusion, outlook+QA). Navy structure + soft-blue panels + pastel diagram nodes + ONE red highlight; embeds the paper's own figures, redraws its tables/charts, and lands concrete numbers on every block.
canvas_format: ppt169
page_count: 12
page_types: [cover, toc, content, ending]
---

# Academic Defense Deck Layout — Design Specification

> Engine-neutral SVG skeletons for an **information-dense academic-defense deck** (答辩 / 开题 /
> 中期 / detailed 文献汇报), paired with mode `academic` (**dense-defense** profile) + visual style
> `academic-defense` + brand `academic-navy`. Pass this directory at Step 3 to load the roster; the
> Strategist maps pages in `spec_lock.md ## page_layouts`, the Executor inherits the chrome + panel
> structure and **recolors from `spec_lock.colors`**. This is the dense, committee-grade counterpart
> to `academic_paper_report` (which is minimalist single-accent).

---

## I. Template Overview

| Property | Description |
|---|---|
| **Template Name** | academic_defense_deck |
| **Use Cases** | 学位论文答辩, 开题 / 中期报告, detailed 文献汇报, 课题组汇报 |
| **Design Tone** | Rigorous, structured, confident; dense-but-organized — 提炼关键词 · 能画图绝不打字, density tamed by a grid + tint system, not whitespace |
| **Theme Mode** | White field framed by navy chrome + soft-blue panels + pastel diagram nodes + ONE red highlight |
| **Mode / Visual style** | `academic` (dense-defense) / `academic-defense` |

## II. Canvas Specification

| Property | Value |
|---|---|
| **Format** | Standard 16:9 |
| **Dimensions** | 1280 × 720 px |
| **viewBox** | `0 0 1280 720` |
| **Margins** | Left/Right 64px |
| **Header band** | y 0–44 (eyebrow + section + progress dots; 1px rule at y44) |
| **Body band** | y 60–672 (section title at ~84–116, panels below) |
| **Footer band** | y 680–710 (1px rule y680; presenter · nav circles · page no.) |

## III. Persistent chrome (every content page)

**This roster uses the left-sidebar-TOC chrome** (the 答辩 signature; best for content-rich decks):

- **Left sidebar** (`x 0–176`, fill `#F2F5FA`, 1px right border): a navy brand block at the top
  (`h ≈ 92`: paper short-title + arXiv id), then the **5-module list** down the rail. The **current
  module** is a filled navy pill (`rx 8`) with a red left tab and white text; inactive modules show a
  muted grey number + name. A tiny `课题组 · 文献汇报` line sits at the bottom.
- **Body** runs `x ≈ 196 → 1232`. Each page is titled `»» N.N  <assertion>` (red `»»` + navy title)
  with a thin rule ending in a navy dot, usually followed by a one-line tinted **intro band**.
- **Slim footer** (`y ≈ 684`): 1px rule, left module · source, right `NN / 12` page number (mono).
- **Cover** is a full navy field (no sidebar). There are **no full-page section dividers** — the
  sidebar carries module navigation, freeing every page for content.

> ⚠️ **Mono font caveat**: the mono stack (`SF Mono / Consolas`) has **no CJK glyphs** — any text run
> containing Chinese MUST use the sans stack, or it renders as tofu (this includes table cells that
> mix a number with a Chinese note). Reserve mono for pure-ASCII runs (page numbers, `arXiv:…`,
> `O(n²·d)`, `3.3e18`, BLEU values). Avoid Unicode sub/superscripts (`₁ ᵀ`) and box-glyph marks
> (`✕ ✓ U+2715/2713`) — write `h1`, `QK^T`, `√d_k`, `×`, and draw checkmarks as a `<polyline>`. Avoid
> `baseline-shift` tspans; write formulas linearly (`softmax( QK^T / √d_k ) · V`).

## IV. Type scale (px; projector-legible sans)

| Role | Size | Weight | Notes |
|---|---|---|---|
| Cover title | 88–96 | 700 | paper title, 1–2 lines, white on navy |
| Section title (page) | 26–30 | 700 | numbered assertion `2.1 …`; navy square ▪ + rule ending in a dot |
| Section-divider name | 72–76 | 700 | module name, white on navy |
| Divider giant numeral | 440 | 700 | solid **dim navy tone-on-tone** (`#244F7A`-ish), NOT white+opacity (svglib drops text fill-opacity) |
| Panel label | 17–18 | 700 | beside a numbered tab (navy 26×26 square, white number) |
| KPI / decisive number | 88–96 | 700 | navy, or **red** for the single most decisive metric |
| Keyword lead | 16 | 600 | • bullet + short clause; sub-line 13–14 muted |
| Caption / axis / meta | 12–13 | 400 | muted; figure caption `图 N · …` |

## V. Page roster (12 worked-example pages → 5 modules)

| # | Template SVG | Module | Board structure (what makes it substantive) |
|---|---|---|---|
| 01 | `..._01_cover.svg` | — | Navy field, red accent rule, title + subtitle + one-line contribution, author/venue meta, faint attention-matrix decoration |
| 02 | `..._02_roadmap.svg` | — | 5 numbered module rows, each with its **sub-topics + page range** (so the agenda itself informs) |
| 03 | `..._03_background.svg` | 1 | 4-column substance block (顺序计算/长程依赖/卷积/注意力) each with a complexity mini-stat + an RNN-chain vs self-attention contrast diagram (O(n) vs O(1)) |
| 04 | `..._04_goal.svg` | 1 | 目标 panel (4 numbered goals) + 核心贡献 panel (accent) + a navy thesis band |
| 05 | `..._05_architecture.svg` | 2 | Embedded architecture figure + **hyperparameter grid** (N=6, d_model=512, d_ff=2048, h=8, d_k=64, dropout=0.1) + per-layer encoder/decoder breakdown |
| 06 | `..._06_attention_types.svg` | 2 | 3 attention-type cards (Q/K/V source chips + role) + positional-encoding panel with the sinusoidal formula |
| 07 | `..._07_mechanism.svg` | 3 | Formula hero + embedded scaled-attention figure + redrawn 4-step flow + embedded multi-head figure |
| 08 | `..._08_complexity.svg` | 3 | **Redrawn Table 1** (self-attn highlighted) + n<d "why faster" analysis + path-length bar comparison |
| 09 | `..._09_results.svg` | 3 | **Redrawn Table 2** (FLOPs column, winning row) + BLEU bar chart + KPI band (41.8 / 28.4 + training cost) |
| 10 | `..._10_ablation.svg` | 3 | **Redrawn Table 3** (heads / d_k / dropout / PE) + embedded attention-visualization figure + findings with numbers |
| 11 | `..._11_conclusion.svg` | 4 | 4 takeaway cards + 结论 panel + 对本组启发 panel (accent) — each point carries a concrete fact |
| 12 | `..._12_outlook_qa.svg` | 5 | 参考价值 / 局限与后续 panels + navy `谢谢聆听 · Q & A` band with references |

> The SVGs are the canonical worked example (the *Attention Is All You Need* defense deck), kept with
> real content and the paper's own cropped figures (architecture, attention schematics, attention
> visualization) so the Executor sees a fully-resolved, substance-rich board. Inherit the **sidebar
> chrome, grid, panel/tab system, substance discipline (§ visual-style 3b), pastel-node diagrams, and
> the recolor discipline** — then substitute the new deck's own content, figures, and tables.

## VI. Diagram-node palette (recolor from brand `academic-navy`)

Pastel fills with navy/ink text and a darker hairline border — for flow/architecture nodes only:
blue `#DCE6F5`/`#9DB6DC`, green `#DCEBDC`/`#9CC79B`, purple `#E4DEF0`/`#B7A9D6`,
yellow `#FBF1CE`/`#E0C97A`, pink `#F8DEE2`/`#E3A7B0`, neutral `#EEF1F5`/`#CAD2DE`.
Arrows: navy 2px line + `marker-end` triangle (arrow fill = line stroke). Panels: `rx` 8–10, fill
`#EEF3FA` (blue) / `#F4F6F9` (grey) / white+border; takeaway/alert `#FBEEEC` + red left bar.
