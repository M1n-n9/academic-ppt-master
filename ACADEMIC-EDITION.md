# Academic PPT Master

Turn a paper into a **journal-club / paper-reading report** deck — natively editable PPTX, **no
HTML** — built around a fixed **5-module structure** and a clean, single-accent academic look.

## The 5-module structure (`mode: academic`)

| # | Module | What it answers | Typical pages |
|---|---|---|---|
| 1 | **研究背景与目的** | What field, what core problem — in 2–3 sentences | background + problem |
| 2 | **技术路径** | The author's idea, entry point, overall logic | method pipeline (a diagram) |
| 3 | **研讨成果** ⭐ | The core: key experiments, data, figures — in plain language | result figure(s) + table |
| 4 | **研究结论与讨论** | Conclusions; how it connects to *your* work | conclusion + implications |
| 5 | **展望与借鉴** | Core takeaways; reference value to the group / yourself | outlook + takeaways |

The `academic` mode also enforces the hard-won reporting principles (see `references/modes/academic.md`):
**提炼关键词** (keywords, not paragraphs — the 3-second rule), **视觉降噪** (white field + ONE dark
accent), **能画图绝不打字** (logic diagrams / flowcharts over prose), and **呼吸感留白** (breathing
whitespace). Page titles are **assertion sentences** (the takeaway), not topic labels.

## How to invoke

In the Strategist's Eight Confirmations, lock:
1. **Mode** → `academic` (the 5-module spine).
2. **Visual style** → `academic-clean` (white field, single dark accent, keyword discipline, logic-diagram-first, breathing whitespace).
3. **Color** → a `academic-*` brand: `academic-blue` (deep navy, default) or `academic-graphite` (neutral gray). Pass `templates/brands/academic-blue/` at Step 3.
4. **Layout** → pass `templates/layouts/academic_paper_report/` at Step 3 to inherit the 10 page archetypes (cover · roadmap · section-divider · background · method-pipeline · result-figure · result-table · conclusion · outlook · ending).

### Two density profiles — pick by audience

The 5-module spine is fixed; pick how **dense** each page is (see `references/modes/academic.md` §2b):

| Profile | Setup (one path) | Page character | Best for |
|---|---|---|---|
| **minimal** (default) | `templates/decks/academic_paper/` | One assertion + one visual + breathing whitespace | conference talks, skimmable reading reports |
| **dense-defense** | `templates/decks/academic_defense/` | Left-sidebar-TOC chrome; 10–16 substance boards — 4-column瓶颈分析, redrawn complexity/results/ablation tables, hyperparameter grids, the paper's own figures + attention visualizations, charts + KPI; navy + one red highlight | 学位论文答辩, 开题/中期报告, detailed 文献汇报 — decks that must stand alone under a committee |

The **dense-defense** profile pairs mode `academic` + visual style `academic-defense` + brand
`academic-navy` + layout `academic_defense_deck`. It is the look of polished 答辩 slides: a persistent
**left sidebar TOC** (current module highlighted), numbered `»»` assertion titles, soft-tinted panels,
pastel-node flow/architecture diagrams shown beside the paper's *own* figures, **redrawn data tables**
(complexity / results / ablation, winning cell highlighted), charts, big KPI numbers, and a takeaway
box per page. Its discipline is **substance over decoration** — every block lands a concrete number,
table cell, or figure so the committee actually learns the method and the results (visual style
`academic-defense` §3b). See `references/visual-styles/academic-defense.md`.

### One-path shortcut (recommended)
Pass the **deck preset** at Step 3 — it fuses brand + layout and recommends the mode, so the whole
setup loads from one path. Then just give your paper (PDF/URL/Markdown):
- minimal report → `templates/decks/academic_paper/` (`academic-blue` + `academic_paper_report`)
- dense defense → `templates/decks/academic_defense/` (`academic-navy` + `academic_defense_deck`)

### Example request
> “用学术版把这篇论文做成文献汇报 PPT：`templates/decks/academic_paper/` + 这份 PDF。”

## What "clean academic" means here (vs. the built-in `academic_defense`)
- **Single accent.** Deep navy *or* graphite — never blue+red. (`academic_defense` is a thesis-defense
  template with a red second accent; this edition is a *paper-reading report* with one accent.)
- **Assertion-evidence pages.** One full-sentence takeaway headline + one supporting visual.
- **Figures and flowcharts first**, keywords second, paragraphs last.

See `ATTRIBUTION.md` for licensing. To generate and verify a sample end-to-end, install deps into a Python ≥3.10 env, then run `pdf_to_md.py` → `project_manager.py` →
Strategist/Executor → `svg_quality_checker.py` → `finalize_svg.py` → `svg_to_pptx.py`).
