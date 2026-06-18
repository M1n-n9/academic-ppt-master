# Mode: academic

Paper-reading / journal-club reporting. Carry an audience through one paper in five fixed beats —
background & purpose → technical path → findings → conclusions & discussion → outlook & reference
value — so a busy committee grasps the core contribution in minutes. For literature reports,
journal clubs, research-progress shares, group seminars, qualifying talks.

---

## 1. Narrative skeleton

**Five modules, in order** (the spine — one or more pages each; module 3 carries the most pages):

1. **研究背景与目的 — Background & purpose.** Two or three sentences: the field this paper sits in, and the core problem the authors set out to solve. No literature dump, no history lesson.
2. **技术路径 — Technical path.** The authors' idea, their entry point, and the overall research logic. Prefer a flow diagram of the approach over a paragraph.
3. **研讨成果 — Findings (the core ⭐).** The key experiments, the headline data, and the decisive figures — explained in plain language. Spend the most pages here; this is the report.
4. **研究结论与讨论 — Conclusions & discussion.** What the paper concludes; then connect it to *your own* project — what it implies, what it changes for your work.
5. **展望与借鉴 — Outlook & reference value.** The paper's core takeaway, its limitations, and its reference value to the group / to you — and what you would do next.

**Assertion titles.** Every content page's title is a full-sentence *assertion* — the takeaway the audience should leave with ("Self-attention removes the recurrence bottleneck") — never a bare topic label ("Method", "Results"). (Assertion-Evidence design, Michael Alley.)

**One message per page.** Each page makes exactly one point, backed by one piece of evidence (a figure, a number, a diagram). If a page wants two messages, split it.

**Extract, don't transcribe — the 3-second rule.** Put keywords and the single core conclusion on the slide; the prose belongs in the speaker notes. A reviewer should get the point in three seconds. Aim for ≤ ~6 lines of text per page.

**Show the mechanism — 能画图绝不打字.** Any process, architecture, or causal chain becomes a diagram (flowchart, pipeline, loop, system map), not a paragraph. Reserve bullets for genuinely list-like content.

The five beats advance paper-style: claim → evidence → implication.

---

## 2. Page-structure tendencies

- Open each module with a **section divider** (anchor: big module number 1–5 + the module name).
- Alternate rhythm: a **dense** evidence page (figure / table / diagram) followed by a **breathing** page (one assertion + whitespace), so the committee can breathe.
- **Breathing**: background, conclusion, outlook (a single claim, generous whitespace). **Dense**: technical path (a pipeline diagram) and findings (figure + plain-language takeaway, then a data table).
- **视觉降噪**: white field, **one** dark accent (navy or graphite), neutrals for everything else. The accent marks the single thing that matters on the page (the decisive number, the key node).
- On evidence pages, a figure or diagram occupies the visual center; text annotates it, never buries it.

> Structure serves comprehension under scrutiny. Layout / chart geometry lives in [`templates/charts/`](../../templates/charts/) and [`executor-base.md`](../executor-base.md); this mode decides *the five-beat argument and which beat each page serves*. Pair with visual style `academic-clean` and a `academic-*` brand; the layout roster is `templates/layouts/academic_paper_report/`.

---

## 2b. Density profile — pick one at confirmation

The five-beat spine is fixed; the **page density** is a choice driven by the visual style:

| Profile | Pair with | Page character | When |
|---|---|---|---|
| **minimal** | `academic-clean` + `academic-blue/graphite` | One assertion + one visual + generous whitespace; ≤ ~6 lines. | Conference talks, keynote-style reading reports, when the room is large and the message must be skimmable. |
| **dense-defense** | `academic-defense` + `academic-navy` | Committee-grade evidence per page: persistent chrome (header/footer), 2–4 numbered tinted panels, diagrams + embedded figures + redrawn charts + KPI + a takeaway box. | 学位论文答辩, 开题/中期报告, detailed journal clubs — when the deck must *stand alone* and survive close reading by a panel. This is the look of polished 答辩 decks. |

**Dense-defense page-structure tendencies** (when this profile is chosen):

- **Frame every content page in chrome.** Either a header+footer band set, or — preferred for
  content-rich decks — a **left sidebar TOC** that lists all five modules with the current one
  highlighted (the 答辩 signature; orients the committee at every page). Cover is the only unframed page; this profile uses **no full-page section dividers** (the sidebar carries navigation).
- **Each page is a paneled board, not a single sentence.** Translate the page's one message into 2–4 panels that *prove* it, often a 3–4-column substance block (icon + headline + a 2–3 line fact + a bold mini-stat).
- **Substance over decoration — every block must teach something.** Land concrete, source-grounded specifics on each panel: real numbers (`h=8`, `d_model=512`, `O(n²·d)`, `28.4 BLEU`, `3.5 天 × 8 GPU`), the paper's **redrawn tables** (complexity / results / ablation / hyperparameters, winning cell highlighted), real charts, and the paper's **own figures** (architecture, mechanism, attention visualizations). A page that looks dense but states nothing is the main failure mode — avoid it. (See visual-style `academic-defense` §3b.)
- **能画图绝不打字 is mandatory here:** technical-path and mechanism pages MUST center a diagram and/or the paper's figure; findings MUST include a chart or table, not prose.
- **Scale page count to the material.** A defense / detailed report is typically **10–16 pages** — give the mechanism, complexity, results, and ablation their *own* boards rather than compressing them. A viewer should finish actually understanding the method, the numbers, and the takeaways.
- Keep the **two-color discipline**: navy structure, soft-blue tints, the pastel set for diagram nodes, red for at most one decisive fact per page. Density is organized by the grid + tint system, not relieved by emptiness — and not faked by empty keywords.
- Still **one message per page** at the argument level — the panels are the *evidence* for that message.

> Dense-defense layout roster: `templates/layouts/academic_defense_deck/` (12 worked-example pages). Chart geometry: `templates/charts/`.

---

## 3. Speaker-notes register

Precise, academic, and honest. Define a term before using it. State the claim, then the evidence, then the caveat ("the gain holds on WMT'14 EN→DE, but the ablation set is small"). Distinguish what the paper *shows* from what you *infer*. Use measured quantitative language ("≈2 BLEU over the prior best", not "way better"). Each note bridges to the next beat; in modules 4–5 it ties the finding back to the group's own research. Anticipate the reviewer's likely question and answer it in the notes.

---

## 4. Page skeleton example

```
Module 3 (findings), dense:    assertion title — "Attention alone matches RNNs at a fraction of the compute"
                               + the architecture figure (or result chart) centered + one-line takeaway
Module 3 (findings), table:    a results table; the single decisive number in the accent color
Module 4 (conclusions), breath: one assertion + a 2–3 sentence implication for our own project
Notes:                         "The headline result is X. Evidence: figure N / table M. Caveat: …. For our work this suggests …."
```
