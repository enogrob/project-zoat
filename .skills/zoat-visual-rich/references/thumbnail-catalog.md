# Reusable semantic thumbnail catalog

## Ten movements: bundled collection

Read `ten-movements.json` when selecting a thumbnail. It records ten local WebP
assets, namespaced IDs, titles, concise meanings, guiding questions, use cases,
limits, source URLs and SHA-256 hashes. Captions are concise editorial adaptations;
the original article remains the source for its fuller explanations.

The images come from the author's article:
[AI: A Universe in Ten Movements](https://enogrob.github.io/philosophy/ai-native/visual-learning/2026/10/11/ai-a-universe-in-ten-movements.html).
They are conceptual illustrations, not observations or evidence of implemented
systems. Retain collection and source attribution when reusing them.

Select by meaning and reader purpose, not number alone. For example, use
`ten-movements:6` beside an explanation of how contributions connect. Write a
caption specific to those contributions; do not merely repeat the category name.
Use the catalog's alt text as a starting point, inspecting the actual image and
avoiding redundant announcements when adjacent text already conveys its meaning.

Paths in the catalog are relative to the skill root. Copy the selected asset into
the destination site's local image directory and update its published path. The
skill's filesystem path is not a browser URL. Follow the semantic thumbnail
pattern in SKILL.md and verify the actual published layout.

## AI COSMOS: bundled original crops

Read `cosmos.json` to select among 23 cards in `assets/cosmos/`. Each PNG is an
exact rectangular crop of the author-supplied infographic at native resolution.
No card was regenerated, retouched or upscaled. Source hash, source dimensions,
crop coordinates and individual image hashes preserve provenance.

Each entry supplies the card number, original title, meaning, category, image path
and initial alternative text. Use the meaning in a visible caption when the
embedded text becomes unreadable at thumbnail size. Preserve proportions. These
small crops cannot supply high-resolution print artwork; cards 20–22 also have
shorter native dimensions because of their layout in the supplied infographic.

For example, `cosmos:0` is **The Unknown**: *Openness before certainty*, category
**Threshold**. It is distinct from `ten-movements:0`, **Openness**. Select by the
actual meaning and preserve the collection name when displaying a number.

COSMOS card numbers, the article's responsibilities, and workflow-universe
movement/responsibility annotations have separate namespaces. A conceptual
correspondence does not make their numbers interchangeable.
