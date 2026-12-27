

# Text Visual Standard — Semantic Thumbnails / Major Arcana

## Purpose
Add editorial semantic thumbnails to technical posts when a visual symbol explains a concept. Use the 22 Major Arcana as a **literary structure**, not a prediction, universal maturity ladder, or technical standard. Do not force one technology per card.

## Application
- For the *Developer's AI Journey*, use the ordered entries in `../assets/major-arcana.json` from 0 to XXI, then show **XXI → 0** as a renewal loop.
- Display number + name + topical meaning in each thumbnail/card. Preserve roman numerals and names as supplied. Prefer canonical Rider–Waite–Smith VIII Strength and XI Justice order; other traditions differ.
- Featured anchors: **0 — The Fool**, **XII — The Hanged Man**, **XXI — The World**. Use I where a fourth featured anchor is desired.
- Optional 22-item compact visual index; do not insist on 22 full-size images in the article. Allow all 22 to be represented via text miniatures until art is commissioned/licensed.
- Use these for conceptual wayfinding; use Mermaid for actual technical flows or sequence diagrams.
- For Jekyll, prefer `<figure>`, `<img loading="lazy">` and accompanying text, rather than image-only labels. Use real meaningful `alt` text, dimensions, aspect ratios, mobile stacking and sensible fallbacks.
- Do not fetch third-party tarot thumbnails at runtime or assume visual-search thumbnails can be embedded in Jekyll. Use local licensed, public-domain-verified, or originally commissioned images. Do not claim artwork copyright status without verifying work and jurisdiction.
- Never place the complete mapping into an image-generation prompt expecting perfect text fidelity; render exact numbers and names with HTML/CSS.

## Output types
1. **Inline Thumbnail** — 1 symbolic image + numeral + title + 1 insight (for reading flow).
2. **Visual Gallery** — 3–4 hero anchors or a responsive 22-symbol catalog.
3. **Symbolic Journey** — 0..XXI loop ending at 0 with conceptual reflections.

## Quality and accessibility
- Text remains readable without images or JavaScript; don't make arcana art the only source of information.
- Explicitly distinguish story symbolism from historical attribution and software-engineering taxonomy.
- Avoid decorative UI overload: story image supports text, not replaces technical analysis.
- All thumbnails use a consistent 3:5 aspect ratio, `object-fit: cover`, no forced cropping of card titles if present.
- Don't modify existing Mermaid and Jekyll CSS unless explicitly integrated in the project.

## Files
- `../assets/major-arcana.json` — 22 structured entries, ordered 0..XXI.
- `examples/arcana-thumbnails.html` — dependency-free HTML demo with accessible fallbacks.
- `examples/arcana-thumbnails.css` — responsive component styling.
- `README.md` — setup, integration and editorial guidance.


# Semantic Visual Thumbnails — Major Arcana extension

An **additive extension** to `zoat-visual-text`; no existing skill or Jekyll post has been overwritten.

Includes the complete 22 Major Arcana mapping (0 through XXI), with a technical editorial interpretation for *The Developer’s AI Journey*. The mapping is a storytelling device, not a prescribed technology sequence.

## Integration
1. Copy relevant rules from `SKILL.md` into your global `zoat-visual-text` (or install this as a sibling skill).
2. Reference `assets/major-arcana.json` when producing an Arcana index, thumbnails or story loop.
3. In Jekyll, add `examples/arcana-thumbnails.css` to your CSS, adapt `examples/arcana-thumbnails.html` to Liquid/includes, and set image paths to `/assets/images/posts/developers-ai-journey/arcana/<slug>.webp`.
4. **Artwork is not included.** Until the 22 images exist, the demo shows beautiful numeric placeholders. Image URLs are contracts, not a claim files exist.
5. The three core narrative cards: 0, XII, XXI. The closure is XXI → 0.

## Example usage instruction
`Apply zoat-visual-text with its Major Arcana extension to this Jekyll post. Show all 22 as a compact navigable list, with narrative thumbnails for 0, XII and XXI. Preserve technical explanations and the return XXI → 0.`

## Canonical numbering
Rider–Waite–Smith ordering: VIII Strength, XI Justice. Other traditions can use a different VIII/XI arrangement; explicitly select a tradition when publishing.
