# Academic Visual Enrichment

Use this reference when an academic paper report, thesis defense, journal club,
or technical lecture deck would benefit from generated supporting visuals.

## Trigger

Apply this during Strategist before writing `design_spec.md §VIII` when any of
these are true:

- The user asks for a richer, fuller, less text-heavy academic deck.
- A slide explains a mechanism, taxonomy, ablation, complexity, or research
  motivation but has no supporting figure.
- The source paper lacks a usable figure for the slide's specific teaching goal.

Do not add images just to fill space. Each generated visual must clarify a
research idea, mechanism, comparison, or narrative transition.

## What To Generate

Prefer 2-4 generated academic visuals in a 10-15 page deck:

| Slide need | Generated visual |
|---|---|
| Cover / section opener | Atmospheric research backdrop with no text |
| Mechanism | Schematic concept illustration with empty label zones |
| Attention / token interactions | Heatmap, matrix, or graph-like visual without readable text |
| Positional encoding / sequence modeling | Wave/ribbon/sequence-axis illustration without labels |
| Results / ablation | Abstract evidence panel or measurement motif, not fake chart data |
| Limitations / future work | Research roadmap or branching uncertainty visual |

## Hard Rules

- Keep exact formulas, data values, axes, citations, body copy, and slide titles
  in SVG or formula PNG assets, not inside generated images.
- Default `text_policy: none`. Use `embedded` only for stable visual marks such
  as panel letters A/B/C or a single decorative keyword the user will not edit.
- Generated academic visuals must be provenance-recorded as `Acquire Via: ai`,
  `Status: Pending`, and `Type: Academic Illustration` or a more specific tag.
- Every generated image must have a concrete slide purpose. Avoid generic
  "AI/technology background" prompts.
- Use one deck-wide `image_rendering` and `image_palette`; do not change style
  per slide.
- When using host-native image generation, save the final file at exactly
  `<project_path>/images/<filename>` and update `images/image_prompts.json`
  status to `Generated`.
- When using Codex host-native `imagegen`, recover the actual generated PNG
  from the tool result/session record and save that exact bitmap under
  `<project_path>/images/`. If no generated bitmap can be saved, do not
  reference the image from SVG; retry generation or mark the row
  `Needs-Manual`.
- Record host-native generation provenance in `images/imagegen_manifest.json`
  or `images/image_prompts.json`, including the prompt, output filename, and
  generator/source. A visible chat preview alone is not an acceptable asset.

## Resource-List Pattern

Add rows like:

```markdown
| ai_attention_heatmap.png | 900x520 | P07 attention mechanism support visual | Academic Illustration | ai | Pending | Dense but clean token-attention heatmap and query-key-value flow, no text labels, designed for a right-side local figure block | none | local |
```

Also add the filename to `spec_lock.md images`; append `no-crop` only when the
image is a dense schematic that must not be cropped.

## Prompt Shape

Image_Generator assembles final prompts, but the row `Reference` should already
name the academic intent:

```text
Token-attention heatmap and sparse graph-like connections showing how a query
token attends to several key tokens; no readable labels, no letters, no numbers;
clean zones where SVG labels can sit outside the image.
```

For host-native generation, use this full prompt scaffold:

```text
Use case: scientific-educational
Asset type: academic PPT supporting figure
Primary request: <specific visual intent>
Style/medium: clean academic vector-style raster illustration, crisp geometric
forms, no photorealism
Composition/framing: <local figure block / full-bleed backdrop>, strong
negative space where SVG overlays or captions may sit
Color palette: follow the deck palette; navy and pale blue dominate, red only as
one restrained emphasis point
Text: no readable text, no letters, no numbers, no fake labels
Constraints: do not invent data, formulas, axes, paper titles, logos, or
citations; keep exact content for the SVG layer
```
