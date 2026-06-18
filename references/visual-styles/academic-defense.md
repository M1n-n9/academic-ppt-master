# Visual style: academic-defense

Information-dense academic-defense aesthetic — the polished 答辩 / 开题报告 / 文献汇报 look. A white
field framed by persistent navy chrome (header + footer), content organized into **soft-tinted,
numbered panels**, logic rendered as **flow/architecture diagrams with pastel nodes**, evidence shown
as **real figures + redrawn charts**, and the decisive fact called out with a **KPI number** or a
**highlighted takeaway box**. Dense but never cluttered: density is tamed by a strict grid, consistent
tinted panels, and a two-color discipline (navy structure + one red highlight).

> This is the denser sibling of `academic-clean`. Where `academic-clean` chases minimal whitespace and
> one message per page, `academic-defense` packs a committee-grade amount of evidence per page while
> staying legible — the way real thesis-defense and open-topic decks look. Pair with brand
> `academic-navy` and mode `academic` (use its **dense-defense page-structure** tendencies).

> Paired layout package: `templates/layouts/academic_defense_deck/`. Pass it at Step 3 to inherit the
> chrome + panel archetypes; this file governs aesthetics only and names no colors.

---

## 1. Page chrome (the frame — on every content page)

The signature of the look. Pick **one** chrome system for the whole deck and keep it identical on
every content page (cover + dividers excepted):

**Option A — header + footer bands** (compact, good for ≤ ~10 pages):
- **Top header band**, y ≈ 0–40: left an eyebrow (institution / report type); right the current
  section name + progress dots `●○○○○`. A 1px rule at y ≈ 44.
- **Bottom footer band**, y ≈ 684–720: left presenter · role; center section nav circles ①②③④⑤
  (current filled); right `07 / 28` page number.

**Option B — left sidebar TOC** (the 答辩 signature; best for content-rich decks): a full-height
left rail (`w ≈ 176`, fill a very light tint with a 1px right border) holding a small navy brand
block at top and the **module list** down the side, the **current module highlighted** with a filled
navy pill + a red left tab; inactive modules are muted grey. The body then runs to the right
(`x ≈ 196 → 1232`), each page titled `»» N.N  <assertion>` with a thin rule ending in a dot, and a
slim footer line (module · source · page number). This rail orients the committee at every page and
is what makes a deck read as a polished defense. Prefer Option B for ≥ ~10-page decks.

- Chrome is quiet — navy/grey hairlines and small type — so content owns the body (x ≈ 196–1232 with
  the sidebar; y ≈ 88–672).

## 2. Section title (top of the body)

- A small **navy square** (≈ 10×10) or a red **`»»`** chevron, then a **numbered assertion title**:
  `3.2 复杂度分析：O(1) 路径 + 每层可并行` — number + full-sentence takeaway, 23–28px 700, navy/ink.
- A thin rule under the title spanning the content width, **ending in a small navy dot** on the
  right. Keep ~12px of air, then an optional one-line tinted **intro band** restating the page's
  claim, then the panels.

## 3. Content panels (the body grid)

- Organize the body into **2–4 panels / columns** on a calm grid (gutters ≈ 16–24px). A panel is a
  rounded rect (`rx` 6–10) filled `panel-tint` (#EEF3FA) or `panel-tint-2`, or white with a hairline
  border. **No drop shadows** — tint + hairline separate panels, not elevation.
- Each panel opens with a **numbered tab**: a small navy square/circle with a white number (①/1), or a
  navy number, then a 16–18px 600 panel label.
- **4-column substance block** (the 答辩 workhorse, learned from the 师妹 series): a row of 3–4
  columns, each = a small monoline **icon** (navy, in a tinted circle) + a **bold headline** (16–17px)
  + a **2–3 line explanation that states a specific fact** + a **bold accent mini-stat** (a number /
  complexity / percentage). Use it for backgrounds, significance, comparisons, method facets. This is
  what makes a page read as *evidence*, not bullets.

## 3b. Substance discipline — make every block teach something (MANDATORY)

The single biggest failure mode is a page that *looks* dense but says nothing. Every panel must carry
**concrete, source-grounded information** a viewer can learn from:

- **Numbers, not adjectives.** Prefer `h = 8`, `d_model = 512`, `O(n²·d)`, `28.4 BLEU`, `3.5 天 × 8
  GPU`, `+2.0`, `n ≈ 70 < d = 512` over "很强 / 高效 / 更好". Every column/card should land at least one
  concrete figure, name, or formula.
- **Redraw the paper's real tables and data.** Complexity tables, results tables, ablation tables,
  hyperparameter grids — recreate them with actual values (highlight the winning row / decisive cell).
  A committee learns more from one real table than five keyword cards.
- **Show real charts + the paper's own figures.** Architecture, mechanism schematics, attention
  visualizations, result plots — embed them; pair with redrawn charts that use the deck palette.
- **Keep prose short but specific.** 2–3 line explanations under a headline (not a single keyword, not
  a paragraph) — each line a fact. The full narration still lives in speaker notes.
- **Scale page count to the material.** A paper-reading defense is typically **10–16 pages**: don't
  compress four results into one thin page — give complexity, results, and ablation their own boards.
  A viewer should finish the deck actually understanding the method, the numbers, and the takeaways.

## 4. Diagrams first (能画图绝不打字)

- Any process / architecture / mechanism / causal chain is a **diagram**, never a paragraph:
  - **Pipelines / flows**: pastel node boxes (the brand's fixed diagram-node set; `rx` 6–8) connected
    by navy arrows (`marker-end` triangle, arrow fill = line stroke). Horizontal for stages
    (输入→编码器→解码器→输出), vertical for stacks (Q·K→Scale→Mask→SoftMax→·V).
  - **System maps / loops / Venn / matrices**: same node palette; label edges.
- **Embed the paper's own figures** where they are the evidence (architecture diagram, attention
  schematic). Place a figure inside a white panel with a 13px muted caption (`图 1 · …`); let the
  redrawn diagram and the embedded figure share the pastel palette so they read as one system.
- Redrawn nodes use pastel fills with navy/ink text — friendly, schematic, committee-readable.

## 5. Evidence: charts, tables, KPI

- **Charts** (bar / line / survival-curve / heatmap): redraw cleanly in the deck palette — navy series
  primary, a second muted/red series for contrast, light gridlines, axis labels in muted grey. The
  decisive bar/point is navy or red; the rest grey-blue. Keep it flat and uncluttered.
- **Tables**: navy header row (white text), zebra `panel-tint-2`, hairline grid, and the **winning
  row** lifted with a left navy tab + navy (or red) numerals.
- **KPI**: the headline number set huge (64–96px 700) in navy — or **red for the single most decisive
  metric** — with a small muted label/unit beside or beneath it.

## 6. Highlighted takeaway box

- Each evidence/conclusion page can close with one **takeaway box**: a rounded tinted rect with a left
  accent bar (or a small `!`/✓ circle icon). Neutral takeaway → `panel-tint` + navy bar; genuine
  caution / the single biggest claim → `accent-tint` (#FBEEEC) + red bar and red lead phrase.
- One per page at most. This is the line the committee should remember.

## 7. Color & restraint (视觉降噪 by organization, not emptiness)

- White field; **navy** builds all structure (chrome, titles, tabs, table header, arrows); **soft-blue
  tints** group panels; the **pastel set** fills only diagram nodes; **red** marks at most one thing
  per page and appears on < 10% of pages. Greys carry secondary text and rules.
- Density is disciplined by the grid and the tint system — not by a rainbow. If a page needs a third
  hue to be understood, restructure it.

## 8. Shape, texture, typography character

- Shape: rectilinear panels with modest rounding (`rx` 6–10); pastel nodes `rx` 6–8; arrows thin
  (1.5–2px). Flat — no shadows, no gradients (an optional very-subtle navy cover gradient is allowed).
- Typography: one clean projector-safe sans; strong hierarchy — section title → panel label → keyword
  → caption. Tabular numerals for data. Left-aligned body; centered only inside nodes/KPI.

## 9. Paired image-rendering

`minimalist-swiss` for clean redrawn diagrams; `blueprint` for schematic mechanisms. Embedded paper
figures are kept at full fidelity inside white panels — the figure is the evidence, not decoration.
