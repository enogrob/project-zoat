---
name: zoat-visual-infograph
description: >-
  Define, interpret, and evaluate the experimental HOLOFLUX organic visual language
  independently of image generation, subject matter, or medium. Use when deriving
  visual vocabulary, grammar, semantic mappings and editorial identity from
  inspected canonical references, then briefing or reviewing original expressions.
metadata:
  version: "0.5.1"
---

# ZOAT Visual Infograph — Experimental v0.5.1

**Mission:** make a transferable visual language, not an image-template collection.

> Learn the visual grammar, not the composition. Preserve the identity, not the image.

## Semantic-deck source and composition boundary

When the selected input is a deck, resolve its canonical semantic units from `zoat-visual-rich/decks/README.md` and its namespaced manifest and DSL. The **deck registry, definitions, and stored card assets live in `zoat-visual-rich`**. This skill designs and evaluates the visual realization of a chosen single unit, subset, relationship, or full deck. No imposed count or layout; a `focus: :correspondence` request can realize only `deck-hermetic:2`. Do not import historical reference imagery unrelated to the chosen subject. Distinguish generating a new individual image from cropping an existing card sheet.

## Deck-aware visual realization — v0.5.0

**Canonical ownership and authority.** Read `../zoat-visual-rich/decks/README.md`, the chosen `decks/<deck-id>/deck.zoat`, and its `manifest.json` **before** composing. `zoat-visual-rich` owns deck definitions, stable IDs, provenance, aliases and retained card assets. This skill owns **interpretation into original visual composition, briefing and evaluation**, not the deck schema or inventory. Keep `as: :zoat, kind: :deck` as the experimental semantic-deck output convention handled by `zoat-visual-rich`; a visual request can instead use `as: :infograph` or an explicit individual-card representation. These are authoring conventions, not implemented runtime syntax.

**Permitted scopes** — choose from source semantics and user intention, never infer a fixed deck size:

| Visual scope | Meaning | Acceptance |
| --- | --- | --- |
| `single_card` | One selected stable card/principle, e.g. `deck-hermetic:2`, `focus: :correspondence` | Exactly the selected unit, original standalone image |
| `subset` | Named selected units and their relevant relations | No extra units or fabricated ordering |
| `full_deck` | Every canonical unit in the selected manifest | Correct unit count, unique IDs and individual-artwork evidence when individual cards requested |
| `relational_infograph` | Semantic relations between selected or all units | Relationship fidelity; not required to resemble a card grid |
| `cover` / `poster` / `banner` | Editorial synthesis of the chosen whole or focus | Appropriate output profile and text hierarchy |

**Canonical counts:** `deck-cosmic-cycles` **is** AI COSMOS (aliases `ai-cosmos`, `cosmos`): 23 cards numbered 0–22, with Coherence at 22 and symbolic return 22→0; the old `references/cosmos.json` and `assets/cosmos` are *original crops*, not individually recreated illustrations. `deck-egyptian` separately has 23 actual cards 0–22. `deck-hermetic` has only seven Kybalion principles numbered 1–7; `focus: :correspondence` selects #2, not the entire deck. `deck-krishnamurti` and `deck-david-bohm` each propose 0–21 arcanas plus **return event** 22 (not card 22). `deck-consciousness` is a semantic-only 23-card editorial derivation of Cosmic Cycles. Never silently transfer numbering or subject matter among decks.

**Semantic-driven visual brief** — read `references/semantic-driven-composition.md`; record selected canonical IDs, available semantic source/evidence, `context` / `light` / `shadow` / `insight` / `question` as relevant, relationship graph, ordering/nonlinearity, meaningful motifs, excluded reference subjects, intended output geometry, asset provenance and explicit image acceptance tests. `light` and `shadow` are editorial possibilities/risks, not automatically moral good/evil; no guaranteed psychological progress or historical one-to-one Tarot correspondence. Layout follows relationships: standalone card, modular journey, nonlinear constellation, bridging map or justified hybrid. Visual references orient **style** and never invent subject meaning.

**Provenance and execution gate:** if manifest status is `semantic_only`, no card image is available until independently produced. If source is `original_crops`, label it as such rather than `independently_illustrated`. A generated montage subsequently cropped into image files **fails** an order requiring independent illustrations. For each requested image verify selected ID, semantic depiction, readable title where requested, absence of copied unrelated subjects, actual file existence, native geometry and any required accessibility caption. Record pass/partial/fail, not an unsupported claim of completion. Image generation occurs through host capabilities and may fail the scope requirement; the ZOAT declaration itself cannot force an image tool to output independently.

**Example request (illustrative syntax, not parser grammar):**

```ruby
workspace :hermetic_correspondence_visual do
  use_skill :"zoat-cosmic-cycles"
  use_skill :"zoat-visual-rich"
  use_skill :"zoat-visual-infograph"

  scope "correspondence" do
    source :deck, id: :"deck-hermetic"
    intention { purpose "Explain symbolic correspondence without treating analogy as proof." }
    implicate do
      understand :correspondence
      preserve :source_basis, :limits
    end
    explicate do
      explain :understanding,
        as: :infograph,
        focus: :correspondence,
        output: "correspondence.webp"
    end
  end
end
```

## Responsibilities and limits

This skill is the successor to `holoflux-organic-visual-language`. The discontinued `zoat-illustrated-infographics` is consolidated into this visual reference and evaluation package. The earlier names are historical references only. Keep the three-layer language, editorial role and review gates; do not assume an implemented renderer.

This skill describes **visual vocabulary, relationships, editorial identity, and evaluation**. It does not generate images, implement a renderer, approve publication, provide a ZOAT interpreter, or make philosophical or technical claims true. This skill defines the visual contract for infograph realization and review; `zoat-cosmic-cycles` can guide continuity and selective revision. Do not conflate **IOP (paradigm)**, **ZOAT (declarative semantic representation)**, and **HOLOFLUX (separate semantic/visual project)**.

Read `references/visual-vocabulary.md`, `references/visual-grammar.md`, `references/visual-semantics.md`, `references/editorial-identity.md`, `references/composition-patterns.md`, `references/organic-background-field.md`, `references/pdf-visual-elements.md`, and `references/canonical-examples.md` as needed. Their tentative mappings are **hypotheses**, not fixed universal meanings.

## Model-image selection and evidence gate (v0.5.1)

When the intention calls for a particular editorial identity and reference images are available, **select from inspected model images rather than copying a generic layout**. Consult [reference-selection.md](references/reference-selection.md) and [references/README.md](references/README.md). Offer the user 2–4 distinct relevant references when selection would help; otherwise select one primary and up to two supporting images and record why. **Inspect actual image pixels in the current session** before stating a model was used.

For every reference, distinguish selected **visual grammar** (palette, organic flows, semantic connections, title hierarchy) from **forbidden reference content** (subject matter, names, reference logos, proprietary layout, fictional validation badges). HOLOFLUX is the visual language of this skill; **do not put the words HOLOFLUX, ZOAT, IOP, GitHub source URLs or source-verification badges into an unrelated deliverable** unless those are independently part of the active subject. A source-check status is report metadata, not visual content.

A generated image may approximate a user's portrait/brand; do not describe it as an exact faithful photograph or canonical logo without an actual inspected asset-preserving method. Reject outputs with leaked skill/project branding or claimed self-approval, including after multiple failed attempts. An inspected source/skill is not a verified artwork.

## Source and inspection gate

Use genuinely accessible **rendered reference images/pages** for visual claims, not filenames or citations alone. Eight original WebPs are bundled under `references/`, with provenance in `references/README.md`. Two ten-page user-uploaded HOLOFLUX/IOP PDFs were visually inspected during the 2026-10-24 pilot (page selection documented in `VALIDATION-CHECKPOINT-2026-10-24.md`); those PDF bytes are **not bundled in this new skill**, and their equivalence to repository PDFs is unproven. In new sessions, reopen/rerender pages rather than treating prior notes as direct inspection. If inaccessible, record `reference_uninspected`; do not pretend compliance.

## Applying the language

1. Identify a **grounded intention**, target audience, concepts, relations, evidence and unknowns. Separate subject content from reference style.
2. Extract observable style properties from relevant actual references: modern sans-serif hierarchy; bright, breathable white/light editorial field; vivid luminous multicolored flows; organic particle networks and connected-node meshes; semantic rather than decorative organization.
3. Consider the **HOLOFLUX red core** as an optional expressive token, never a required centerpiece or a logo. Choose its role only when the current meaning warrants it. Select the composition topology from `references/composition-patterns.md`, justifying why it expresses the relationships rather than reproduces another context image.
4. Select visual tokens **because they express the new content**. Spheres, vortices, loops, particles and portraits are optional; none is a required layout or guaranteed meaning.
5. Develop an **original composition** appropriate to the role and medium. Covers prioritize a dominant contemporary sans-serif title and whole-work thesis; contextual explanations prioritize subordinate headings and an inspectable relationship. Other media may require different hierarchies.
6. Before realization, make a brief naming: `intent`, `allowed_content`, `role`, `visual_tokens`, `mapping_rationale`, `forbidden_reference_content`, `original_composition_plan`, and `source_limits`. These are review fields, **not new ZOAT commands**.
7. Independently review actual results for semantic fidelity, visual identity, organic visibility, title hierarchy, composition independence, source integrity, and active-scope isolation. If a generated image evaluates/approves itself, ignore that self-claim and flag `self_approval_leakage`.
8. Preserve references actually viewed, observations, review decisions, revisions and explicit human approval separately. Aesthetic resemblance and completed generation do not authorize publication.

## Non-copying rule — required

**`reference_composition_independence`:** reject outputs that lift a reference's subject, portrait, title, text, relative arrangement, staged icon sequence, review strip or distinctive signature composition without authorization grounded in the current intention. The result must be recognizably in the visual family **without** being an adaptation/copy of any reference page. Importing HOLOFLUX or IOP lettering because the style source contains it fails if the new topic is different.

## Known regressions

- Ancient subject → sepia/historical serif film-poster drift.
- Cover and context imagery leak into one another (`semantic_scope_leakage`).
- Model draws assessment badges or “Visual Review” declaring itself successful (`self_approval_leakage`).
- PDF-only generation reproduces portraits, title and vortex arrangement rather than transferable style.
- Very faint organic mesh fails `organic_visual_density`.
- Strong style that changes the topic or invents quotations fails `semantic_fidelity`.

The bundled checkpoint records evidence and experiment status; do not call these general failure rates or claim reliable runtime scope isolation.

## Three-layer visual language — experimental v0.3

Distinguish **(1) Organic Semantic Background Field** (ambient / relational / emergent), **(2) Semantic Elements** (optional red core, ribbons, meshes, spheres, loops and domain-specific imagery), and **(3) Composition** (distributed network, bridge, layer, constellation, journey, emergence etc.). Ground the choice of each layer independently in intended meaning and editorial function; visual coherence does not require identical element arrangement. Consult `references/organic-background-field.md` and source observations in `references/pdf-visual-elements.md`. Record `background_field_integration` separately from visual density and semantic fidelity.

## Compositional variety — required review

Review `composition_pattern_variety` **across related context images**: compare actual structures (centralized, distributed, bridging, layered, orbital, journey) and their semantic reasons; do not pass a series merely because titles, colors or subjects differ. Repetition is justified only when relations in the different topics truly require the same topology, and the reason is recorded. Visual novelty by itself is not semantic correctness.

## Evaluation and status

Record each criterion as pass / partial / fail / not evaluated with **visible evidence**. `pdf_only` is an experiment, **not** the default. New language meanings and graphical associations should be evaluated across at least two unrelated subjects before promotion. Source integrity, actual image generation, independent review and human publication approval are separate statuses.

**Next research step:** use the same inspected style references to brief **two original compositions on a topic absent from source examples**, then independently score whether the identity transfers without copying subjects/layout. Preserve failures; do not rewrite the vocabulary to fit a single generated image.

## Chromatic balance — corrective generation/review gate

**Spectrum-first, not green/red-first.** In full-spectrum editorial illustrations, use a **luminous rainbow-like range** across the composition: blue, cyan, turquoise, green, yellow, orange, red, magenta and violet where visually meaningful. Do not reduce HOLOFLUX's broad chromatic language to dominant green fields plus a red core merely because ZOAT is GREEN RAY and the optional HOLOFLUX core is red. Distribute hue families, light and saturation with clarity, contrast, legibility and subject-dependent emphasis rather than repeating fixed left/red and right/green zones.

**Exceptions are explicit:** a ZOAT product thumbnail may intentionally prioritize green, a HOLOFLUX core remains characteristically red/magenta when present, and a deliberately restrained palette may suit a particular insight. These localized product/token accents **must not silently control the entire cover or an unrelated context**. The optional core may be small/off-center/absent. A rainbow is **an available expressive spectrum**, not a mandated fixed stripe pattern, numeric quota, gradient order or claim of universal color semantics.

Before generating, record `palette_scope` (full spectrum / justified constrained palette), `chromatic_focal_points`, `hue_distribution_plan`, `product_accent_exceptions`, and `forbidden_palette_bias`. After generation, inspect actual hue distribution and score `spectrum_balance` separately from `semantic_color_fidelity`, text readability, background integration and composition variety. Mark `spectrum_balance: fail` when green/red overwhelm a requested polychromatic composition despite visually present secondary colors. See `references/color-dynamics-proposal.md`.

## v0.4 optional expressive controls — evidence-bounded

Color functions and role-sensitive character repetition are now **optional, reviewable controls**, not new mandatory layers or universal semantic laws. Read `references/color-dynamics-proposal.md` and `references/character-repetition-proposal.md`. Use color for identity, differentiation, meaningful transitions or ambience; record why. When characters are requested or meaningful, document relevance, provenance/permissions, continuity, and necessity of recurrence; absence is valid. The established background/elements/composition three-layer architecture remains unchanged.

## Semantic-driven image composition — experimental

ZOAT semantic representations may guide both image content **and original composition**. Read [semantic-driven-composition.md](references/semantic-driven-composition.md) when a source explicitly supplies `journey`, `arcana`, `path`, `interweave`, nonlinearity or `cycle` semantics. **Semantic structure inspires visual composition; visual references guide aesthetic identity. Neither overrides source meaning.** Separate semantics from aesthetic tokens, infer no mandatory progress from numbering, and choose the composition topology from actual relationships. Respect 0–21 cards plus event-22 return versus distinct 0–22-card decks; avoid swapping these numbering systems. An archetypal composition does not require copied deck images, deities or fixed layouts. `zoat-visual-rich` owns existing reusable deck assets. Actual independent cards require individual generation and review; cropped montage outputs do not satisfy that requirement.

## v0.4 optional editorial composition families

See `references/visual-composition-families-proposal.md` for **Archetypal Modular / Journey Deck** and **Semantic Narrative / Asymmetric Conceptual Narrative** as **optional editorial organizations** that can combine existing relationship topologies. They are not templates and do not establish a validated transfer rate. Select them only when the current concepts require modular/cyclic or asymmetric/contrasting exposition. Never import Egyptian iconography, 0–22 numbering, programming-language motifs, captions, or reference layouts from style-only material.

## Reference subject independence — regression gate

**`reference_subject_independence`:** when reference files are selected for *visual style*, the resulting illustration must not borrow their **subject matter**, recognizable people, symbolic world, title, storyline, domain diagrams, brand copy or distinctive arrangement unless expressly supported by the current active intention and its subject sources. A user-confirmed HOLOFLUX identity form, background or Zoatworks logo may guide appearance, but this does not authorize importing Sphinx/Egyptian Deck content, programming languages, or other reference-only material into a new topic.

**Observed negative trial (2026-10-25):** an intended original image without characters generated a two-panel poster recycling the *AI COSMOS / Sphinx* and *From Code to Intent* subjects and arrangements, including figures and an unrequested legend about the visual language. The observed failure is `reference_subject_independence: fail`, `active_scope_isolation: fail` and `character_absence: fail`; the cause at the generation/host/prompt boundary remains undetermined. Do not describe this as proof the underlying language cannot transfer.

**Pre-generation contract (review record, not a new ZOAT directive):**
- `active_intention`, `authorized_subject_facts` and `editorial_role` must be individually explicit;
- list `style_only_references` and `forbidden_reference_content` (titles, characters, motifs, layout, diagrams, domain labels);
- list `allowed_characters` (empty for no-character tests), `selected_topology` and `background_mode`;
- require **one independent image per active `create_infograph` rendering action**, not one per enclosing ZOAT scope; review is external, never an in-image approval strip.

**Acceptance:** generated content comes exclusively from the active subject and contains only requested editorial components. An independent post-generation inspector records precise imported material, unwanted panels/characters and whether the visual identity transferred without copying. Mark failures `revision_requested` and preserve output and decision. Test on a subject not represented in references before claiming the gate is reliable.

**Relationship to earlier criteria:** `reference_composition_independence` concerns copying arrangement; `reference_subject_independence` concerns copying *content*. Both must pass. `prior_intention_leakage` concerns importing topics from earlier unrelated test runs and should be recorded separately.

## Brand integrity and visual-series continuity — retained v0.3.1 contract

For branded editorial artifacts, declare `brand_assets`, source/provenance, authorized spelling, placement constraints and whether a mark is canonical or merely approximated. Brand marks and QR codes are **content assets**, not freely interchangeable HOLOFLUX visual tokens. If a canonical mark is required, inspect the actual accessible reference and verify shape, type and proportions; otherwise record `brand_reference_uninspected` and do not claim fidelity. A QR code must encode the approved literal destination, remain scannable in the delivered raster/vector export and be visually checked or independently decoded before passing. Do not treat an image model's depiction as evidence that a QR is functional.

For related assets, keep a lightweight **series continuity record** with `asset_id`, `editorial_role`, `semantic_relations`, `selected_topology`, `background_mode`, `palette_scope`, `hue_distribution`, `focal_placement`, `visual_tokens`, `reference_images_actually_inspected` and `review_status`. Compare actual rendered layouts, not only textual prompts, for centralization, reading path, distribution of focal mass, typography and footer organization. Where a similar topology recurs, document the semantic reason or revise the composition. Color swaps alone do not constitute compositional variety.

Keep brand/QR conformance, semantic fidelity, reference subject independence, reference composition independence, spectrum balance and series composition variety as **separate review decisions** with evidence. Image realization belongs to the host renderer; no automatic publishing or self-approval is authorized. The v0.4 options are descriptive and conditional, never automatic evidence of aesthetic or semantic correctness.

## v0.4 integrated realization and review protocol

**Non-negotiable separation:** a documented grammar rule is not proof that an image passed it. Previous unsuccessful Automation MOP covers remain failures, not validated exemplars. No image, renderer, reference or independent reviewer is bundled by this release.

### Before generation — one active editorial scope

Record `active_intention`, `authorized_subject_facts`, `editorial_role` (cover/context/banner), `audience`, `style_only_references` (actual rendered items inspected), `forbidden_reference_content`, `allowed_characters`, `source_limits`, and brand provenance. If the active generation process requires images and they were not directly viewed, mark `blocked: visual_reference_uninspected`; do not claim fidelity or proceed as though inspected.

Build a semantic brief: concepts, relations, uncertainty, scope of each claim and primary reading purpose. Choose **background field** (ambient/relational/emergent), **foreground elements**, and **composition topology** independently. Record `selected_topology`, `topology_rationale`, `original_composition_plan`, `relation_to_previous_assets`; do not default to a left title, central orb, repeated islands or scenic cell tower. For a cover, prioritize a dominant modern sans-serif title and a recognizable whole-work thesis on a bright, breathable editorial field.

Select `palette_scope` (full spectrum or evidence-justified constrained), `chromatic_focal_points`, `hue_distribution_plan`, `product_accent_exceptions`, `forbidden_palette_bias`. Colors can differentiate or connect, but cannot assert unsupported causal/semantic meaning. For character inclusion record `character_relevance`, `character_provenance`, `character_repetition_control`; do not reproduce style-reference portraits. A modular or asymmetric composition family must be justified by actual content, not design fashion.

### After generation — independent acceptance gates

Inspect **the delivered image at original and thumbnail scale**, against the actual viewed reference renders and preceding series assets; assess each as `pass`, `partial`, `fail` or `not_evaluated`, with visible evidence: `semantic_fidelity`, `source_integrity`, `reference_subject_independence`, `reference_composition_independence`, `active_scope_isolation`, `editorial_hierarchy`, `organic_visual_density`, `background_field_integration`, `spectrum_balance`, `semantic_color_fidelity`, `color_accessibility`, `composition_pattern_variety`, `character_relevance` (when used), `brand_fidelity` and `qr_decode` (when present). The latter requires decoding the actual final deliverable, not merely generating a QR-shaped mark.

If a mandatory gate fails, mark `revision_requested` and explain the *specific* failure; never issue a pass from generation text alone. Preserve render, source evidence, revisions and independent reviewer observations. **Human approval remains a separate publication gate.** Two unrelated successful subjects and inspected results are required before claiming generalized reliable transfer; this documentation consolidation is not that experiment.

## Editorial output profiles and optional Zoatworks signature — v0.4.0 extension

When the requested output medium is an illustrated infograph, select a **profile**, not a copied composition. These defaults govern delivery geometry only; semantic organization and source-grounded visual grammar still take priority.

| Profile | Default size | Orientation | Format |
| --- | --- | --- | --- |
| Blog / repository cover | 2000×1125 px (16:9) | Landscape | WebP |
| Panoramic banner | 1920×480 px (4:1) | Landscape | WebP |
| A4 print infographic | 210×297 mm | **Portrait**, landscape available | PDF |
| A3 print infographic | 297×420 mm | **Portrait**, landscape available | PDF |

Platform-specific requirements and explicit user sizes override presets. For raster output at 300 DPI, A4 ≈ 2480×3508 px; A3 ≈ 3508×4961 px in portrait, reverse dimensions for landscape. PDF must preserve page geometry, readability and vector quality when available; raster DPI values are not a mandate to rasterize PDF output. A4/A3 require a print-aware layout rather than stretching a digital cover. Other ratios and representations remain valid when requested.

**Zoatworks signature default: omitted.** Insert Zoatworks **only when explicitly requested**. When inserted, keep the unit in the **bottom-right**, in a single horizontal visual sequence: **canonical green logo + exact `Zoatworks` wordmark + QR code**. The logo and wordmark must be faithfully derived from accessible canonical artwork, visually integrated (not arbitrarily pasted), subordinate to the illustration, and leave a functional/scannable QR. Require an explicitly approved QR target and decode the final exported image; otherwise report `brand_reference_uninspected` or `qr_decode: unverified`. Do not assume that requesting a visually themed infographic automatically requests Zoatworks branding.

The `zoat-lang` skill may express these as requested representation properties, but does not replace this skill's visual or export review. Output and brand defaults are editorial conventions, **not** adopted ZOAT grammar or evidence that a renderer exists.


## Candidate visual action contract — independent outputs and selective revision (2026-11-01)

This is **skill-level experimental guidance**, not installed ZOAT syntax or proof of automatic rendering, persistence, approvals, or tool execution. It extracts the still-useful visual requirements from the older semantic-continuity proposal without reinstating its broader host assumptions.

- Each `create_infograph :target, from: :understanding` requests **one standalone image** with an identifiable semantic basis and independent evaluation. Two actions in the same scope mean two independently generated deliverables, not a diptych, collage, or a single output cropped afterward. A composite remains valid if **one** explicit action requests that composition.
- A selected, accessible understanding can produce distinct cover and contextual views. Resolve sources, inspected visual references, permissions, required output geometry, capability and modality for **each** action. Do not silently substitute Mermaid, SVG, or programmatic rasterization when the requested deliverable calls for image-model illustration.
- Evaluate each delivered file separately for cardinality, semantic correspondence, reference fidelity, dimensions/format and requested restrictions. Report `pass`, `partial`, or `fail` based on actual inspection; a single composite returned for two separate actions is a cardinality failure.
- When one action fails, propose a **bounded correction only for that action**; do not regenerate an accepted sibling or silently mutate approved source understanding. Actual preservation and revision receipts are host responsibilities and must be verified, not inferred from the LLM's declarations.
- Parameter examples such as `as: :illustrated_infograph`, `realization: :image_model`, `format: :webp`, `background: :white` are candidates, not universal defaults. Explicit user output, print and platform requirements take precedence over illustrative profile suggestions.

Evidence boundary: no cross-model reliability or general renderer-conformance result is claimed here. Keep separate artifact identities and an auditable result per action before claiming successful multi-output realization.
