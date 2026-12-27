# ZOAT Semantic Deck Registry

**Owner:** `zoat-visual-rich` stores stable namespaces, conceptual definitions and actual visual assets when they exist. **Consumer:** `zoat-visual-infograph` interprets a deck to realize a selected card, a subset or a novel infographic. A deck does not require any given total number of cards.

| Namespace | Units | Note |
| --- | --- | --- |
| `deck-cosmic-cycles` | 23 (0–22) | Canonical AI COSMOS deck; 22 is an actual card (Coherence), returning to 0 |
| `deck-egyptian` | 23 (0–22) | Egyptian Sphinx symbolic composition; 22 is an actual card |
| `deck-hermetic` | 7 (1–7) | Modern Kybalion principles; select `correspondence` individually |
| `deck-krishnamurti` | 22 (0–21) + return event 22 | Editorial concepts inspired by Krishnamurti, not a method or canonical teaching |
| `deck-david-bohm` | 22 (0–21) + return event 22 | Editorial concept mapping inspired by Bohm; not a fixed authorial taxonomy |
| `deck-consciousness` | 23 (0–22) | Experimental semantic derivation of `deck-cosmic-cycles`; no images |

**Existing assets preserved:** legacy `assets/cosmos/` PNG crops and `references/cosmos.json` remain in place unchanged, and are still named **AI COSMOS**. **AI COSMOS and `deck-cosmic-cycles` are equivalent**: `deck-cosmic-cycles` is the canonical deck ID, while `ai-cosmos` / `cosmos` are legacy aliases. Existing 23 source crops remain available; their cropped provenance is preserved, not relabeled as independently generated. The four other original registrations and the derived `deck-consciousness` remain semantic-only.

Use `deck-hermetic:2` or `focus: :correspondence` to request just the second principle. For Krishnamurti and Bohm verify concept selection against sources before publishing as attributed material; do not fabricate quotations. Numbering is visual/editorial scaffolding, not established correspondence or chronological progression.

See [derivation contract](deck-derivation.md) for how a topic may be examined through the cosmic-cycle scaffold and expressed as a separate, named deck.
