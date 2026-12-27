---
name: zoat-visual-rich
description: Select, design, and publish portable visual components for Jekyll technical posts, complementing zoat-visual-mermaid and zoat-visual-text.
metadata:
  version: "1.4.0"
---

# Visual Zoat Rich 

## Goal
Use visual form to clarify technical meaning, not merely decorate. Produce accessible, responsive, composable visual elements that work in ordinary Jekyll-generated HTML without ChatGPT-specific rendering.

## Canonical ownership of semantic decks

This skill owns the **deck registry**, canonical deck identities and stable card IDs, semantic `.zoat` definitions, manifests, source/provenance and optional **verified individual card assets**. Read [the five-deck registry](decks/README.md) and [semantic deck derivation](decks/deck-derivation.md). Registered decks: `deck-cosmic-cycles`, `deck-egyptian`, `deck-hermetic`, `deck-krishnamurti`, `deck-david-bohm`. `deck-cosmic-cycles` **is** the AI COSMOS deck under its canonical registry name (aliases: `ai-cosmos`, `cosmos`), with 23 cards numbered 0–22, including Coherence at 22 and symbolic return to 0. Existing 23 source crops retain their provenance and paths. Definitions and manifests marked `semantic_only` do **not** imply generated card images.

Support selecting one card or principle, a subset or the whole deck; do not force seven hermetic principles into 22 slots. For derived decks, examine the source meaning and document why mappings do or do not fit. The `zoat-visual-infograph` skill creates new layouts and representations **from** deck semantics, it does not own the canonical deck registry.

## ZOAT-to-ZOAT deck realization contract — experimental

When the intention is to derive or edit a **semantic deck**, declare `zoat-visual-rich` and choose `explicate ... as: :zoat, kind: :deck`. Here **`as` is the representation format** and **`kind` is the semantic artifact type**. This is an authoring convention only until adopted by the canonical ZOAT grammar/runtime; do not claim a Ruby interpreter, parser or automatic deployment. For new orders also declare `zoat-cosmic-cycles` as specified by `zoat-lang`.

The `implicate` phase must inspect the source deck and the selected subject, reason about correspondences *and mismatches*, preserve evidence, source basis and unknowns, and not force the source deck's number of units on a different subject. `explicate` can produce a `.zoat` file, plus optional namespaced manifest identifying original, derived and unresolved units. Do not imply that image assets exist when a deck is semantic-only.

**Selective realization:** accept `focus: :correspondence` to inspect/represent `deck-hermetic:2`, one or multiple units, or whole deck. For actual images, add `zoat-visual-infograph`, which owns new visual composition and inspection; `zoat-visual-rich` remains semantic collection and asset owner. A crop from a collage does not count as a separately generated card.

Read [the derivation contract](decks/deck-derivation.md) and the [derived consciousness example](decks/deck-consciousness/deck.zoat). Any mappings to consciousness are editorial analogies, **not** neuroscience findings or a settled theory.

## When to use
Apply while drafting/revising a blog article, documentation, or technical learning page where semantic thumbnails, cards, comparison panels, timelines, progress bars, diagrams, or user-controlled perspectives make a concept easier to understand.

## Relationship to existing skills
- `zoat-visual-text`: prose hierarchy, quotes, callouts, tables, text semantics.
- `zoat-visual-mermaid`: flowcharts, sequence diagrams, architectural relationships and semantic/epistemic notation.
- `zoat-visual-blog`: Mermaid runtime and Jekyll publishing checks.
- `zoat-visual-rich` (this skill): structured visual cards, responsive layout, accessible interactive perspectives, indicators, SVG and charts.

Do not replace a suitable Mermaid diagram with decorative cards; do not replace a semantic text callout with a confusing custom widget.

## Selection rules
1. Narrative, definition, warning → semantic HTML and zoat-visual-text.
2. Relationships, process, sequence, states → Mermaid (existing skill).
3. Multi-concept summary and side-by-side comparison → responsive visual cards.
   Concept recognition beside an explanation → semantic thumbnail with a visible title and contextual caption.
4. Alternate views of the SAME conceptual system → accessible view switcher; content must remain available when JavaScript is disabled.
5. Quantitative comparisons → real data tables first; add chart only with named units, origin and dates. Never invent measurements.
6. Specialized geometry → inline SVG with title/description or accessible text equivalent.
7. Hero illustrations → optional, editorially relevant, optimized WEBP; meaningful alternative text.
8. Prefer static, progressive enhancement. Avoid heavy JS frameworks, external CDNs, and fragile plugins.

## Consistent visual vocabulary
- Neutral/light base, restrained red accent (`--rv-accent`), clean typographic scale, readable borders.
- Preserve a modest width and avoid over-wide or 'fat' nodes; the Mermaid skill controls Mermaid geometry independently.
- Every component has a visible purpose; avoid visual noise and unnecessary badges.
- Components should inherit blog fonts and not override global headings.
- On narrow screens stack cards vertically, avoid horizontal scroll where possible.

## Semantic thumbnails
Use a semantic thumbnail when a compact image helps readers recognize a concept
and introduces its meaning beside a section, explanation or related-content link.
Pair the image with a visible concept title and a short caption connecting that
concept to the current content. A thumbnail supports the explanation; it does not
replace it or establish evidence for a claim.

- **Anatomy:** image, visible title, contextual meaning in a short caption, and an
  optional descriptive link to the full explanation. An identifier or category is
  optional and must retain its original namespace when present.
- **Selection:** choose only concepts that clarify the reader's question. Use one
  thumbnail beside a relevant section or a small responsive collection. Do not
  require an entire deck, fixed sequence or decorative card on every section.
- **Image treatment:** prefer a supplied individual card asset. A full poster is a
  collection reference, not a legible thumbnail. When deriving a card from it,
  inspect the result, preserve its identity and proportions, and retain meaningful
  content. If embedded text is unreadable at thumbnail size, repeat the relevant
  meaning in visible HTML; never depend on enlarging or hovering to read it.
- **Accessibility:** supply concise alternative text for information contributed
  by the image. If the image only repeats the adjacent title/caption, use empty
  alt text to avoid redundant announcements. A linked image must have an accessible
  destination name through its alt text or visible link text. Keep captions and
  links available without JavaScript, with keyboard focus visible.
- **Layout:** use scoped component styling, responsive images and natural aspect
  ratios. Stack or wrap at narrow widths; verify legibility at 320px. Do not force
  a large hero image or tiny poster into a thumbnail slot.
- **Relationships:** thumbnails identify and introduce concepts; Mermaid explains
  their relationships or processes. Use both only when each answers a distinct
  part of the reader's question.

### Bundled thumbnail collection
For ready-to-use images, read [the thumbnail catalog](references/thumbnail-catalog.md)
and its `ten-movements.json` index. Ten original individual WebP illustrations from
the author's article are bundled under `assets/ten-movements/`, with meanings,
questions, use cases, limits, source links and hashes. Select only relevant assets
and copy them into the destination publication. This collection is separate from
AI COSMOS; its numbers must not be substituted for COSMOS card numbers.

### AI COSMOS: bundled original card crops
All 23 original cards are bundled as exact PNG crops under `assets/cosmos/`.
Read `references/cosmos.json` for their namespaced IDs, titles, meanings, categories,
image paths, source provenance, native sizes and crop coordinates. These are
original-resolution crops, not generated recreations or restored high-resolution
artwork. Use the separate catalog meanings as visible captions when embedded
text is too small. Their cards may serve as thumbnails when their meanings fit
the content:

| Card | Contextual caption example |
| --- | --- |
| Contradiction | Identify assumptions that cannot both hold in this account. |
| Synthesis | Connect separate insights while preserving their differences. |
| Discernment | Examine what is supported, valuable and still unresolved. |

Keep Experience, Understanding and Transformation as categories of this particular
collection, not mandatory categories for every visual component. Preserve the
original card titles and numbers when used; COSMOS numbering is distinct from
workflow-universe responsibility numbering. The collection is an optional lens,
not evidence that the studied source follows the same model.

A native HTML pattern is sufficient; this is not a new Liquid include. Copy the
bundled asset into the destination site and use its actual published path:

```html
<figure class="rv-semantic-thumbnail">
  <img src="/assets/images/18-synthesis.png" alt="" loading="lazy">
  <figcaption>
    <strong>Synthesis</strong>
    <p>Connect separate insights while preserving their differences.</p>
    <a href="#connecting-insights">Explore how these insights connect</a>
  </figcaption>
</figure>
```

Here the empty alt is appropriate only if the illustration adds no information
beyond the visible title and caption. If its imagery carries additional meaning,
provide that meaning in alt text. Apply local responsive CSS when publishing;
the example class does not imply that destination-site styling is installed.

## Built-in components in this package
1. `visual-grid.html`: 2–3 semantic concept cards (`items` passed as Liquid array).
2. `visual-perspectives.html`: no-JS-safe alternate-perspective panels, with progressive button switching.
3. `visual-progress.html`: progress indicator for *grounded quantitative* status, with text labels and units.
4. `visual-timeline.html`: ordered sequence with descriptive labels.
5. Inline native SVG may be placed in a post; supply `role="img"` and `aria-labelledby` with title/desc.

## Authoring workflow
1. Identify reader question and meaning to clarify.
2. Choose the minimum appropriate component based on selection rules.
3. Write the explanation first (never rely only on decorative styling).
4. Insert `include` using the recipe in README / example post.
5. Verify contrast, reduced-motion, keyboard navigation and mobile layout.
6. Build Jekyll and check generated HTML. Confirm links and alt text.
7. If chart/signal is included, verify the values against a cited source.
8. For Mermaid, hand off to zoat-visual-mermaid and zoat-visual-blog.

## Quality gate
- [ ] Every visualization has a named purpose and takeaway.
- [ ] Meaning preserved without JavaScript and without color.
- [ ] Semantic thumbnails have readable titles/captions, appropriate alt text and
      meaningful destinations when linked; embedded card text is not the only explanation.
- [ ] No fabricated numbers, percentages, timestamps, or source labels.
- [ ] Mobile: 320px viewport legible without overflow.
- [ ] Keyboard controls usable, focus visible, panels announced via ARIA.
- [ ] No global CSS collisions or external runtime dependency.
- [ ] No user-generated raw HTML injected without sanitization.
- [ ] Visuals do not imply product implementation is proven when only conceptual.

## Example instruction
"Apply zoat-visual-rich to this Jekyll article. Use a concept card grid and one perspective switcher only where they help comprehension. Preserve existing Mermaid diagrams and follow zoat-visual-mermaid. Deliver the article and all included assets in a publishable Jekyll package."
