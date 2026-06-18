# Visual style: academic-clean

Clean academic. A white field, **one** dark accent (navy or graphite), keyword discipline, and
logic diagrams over prose — built for projector legibility and 3-second comprehension under
committee scrutiny. For paper-reading reports, journal clubs, research talks, group seminars.

> Paired layout package: `templates/layouts/academic_paper_report/`. Pass it at Step 3 to inherit the page roster; this file governs aesthetics only and names no colors.

---

## 1. Shape & decoration

- Shape language: rectilinear; thin rules and a single slim accent tab/bar for section signals. Minimal rounding (`rx` 0–4). **Logic diagrams (boxes + arrows, pipelines, loops, system maps) are first-class** — favored over bullet lists for any process, architecture, or mechanism (能画图绝不打字).
- Decoration: almost none. A thin accent rule under the title, a small section index, hairline dividers, and a simple data-highlight box for the decisive number. No drop shadows, no gradients, no clip-art.
- Whitespace: breathing — one message per page, ≤ ~6 lines of text; the figure/diagram gets the visual center.
- Layout: a calm grid; evidence pages center the figure and let text annotate it.

## 2. Typography character

- A highly legible sans for body and labels (projector-safe); an optional restrained serif for titles when the topic is humanities — default is a clean sans throughout. Simple, strong hierarchy: assertion title → key line → annotation.
- Big, bold key conclusions; small precise captions; clean numerals and units for data. Left-aligned.

> Families chosen at confirmation `g`; this style asks for a clear, neutral academic sans (with an optional serif title face), not a specific font. Keep body ≥ 16px on the 1280×720 canvas for projector legibility.

## 3. Using the deck's colors

- White / near-white field; **one** dark accent — deep navy or graphite — does all the emphasis (the decisive number, the key node, the section tab). Grey neutrals for secondary text and rules.
- **视觉降噪**: color marks the single thing that matters on a page, never a rainbow. A rare alert red only for a genuine caution (< 1% of the deck).

> HEX comes from confirmation `e` — lock `academic-blue` (deep navy) or `academic-graphite` (neutral gray). This style only governs how sparingly the accent is applied; it names no colors.

## 4. Texture / elevation

- Flat. Rules and whitespace separate content, not shadows. A data-highlight box is a thin-bordered rectangle, never a raised card.

## 5. Paired image-rendering

`minimalist-swiss` for clean diagram-style illustrations; `blueprint` when the paper's mechanism suits a schematic. Keep figures legible and uncluttered — the figure is the evidence, not decoration.
