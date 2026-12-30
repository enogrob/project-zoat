---
name: zoat-visual-infograph
description: >-
  Define, interpret, and evaluate the experimental HOLOFLUX organic visual language
  independently of image generation, subject matter, or medium. Use when deriving
  visual vocabulary, grammar, semantic mappings and editorial identity from
  source understanding and optional inspected references, then briefing or reviewing original expressions.
metadata:
  version: "0.5.7"
---

# ZOAT Visual Infograph — Experimental v0.5.7

**Mission:** make a transferable visual language, not an image-template collection.
Learn the visual grammar, not the composition. Preserve the identity, not the image.

## Read only what the current task needs

- [Image catalog](references/README.md): select from ten bundled originals in `assets/references/`. The [23 Cosmic Cycles card references](references/README.md#ai-cosmos--cosmic-cycles-card-references) are a separate conceptual inspiration set linked to existing crops in `zoat-visual-rich`; inspect selected cards and adapt their visual cues to the current subject.
- [Visual language](references/visual-language.md): one consolidated guide for composition, color, output and review.
- [History](archive/README.md): previous instructions, research proposals and experiment records. Consult for provenance or a specific regression, not as a second operating procedure.

This reorganization preserves the current purpose. It does not establish improved visual quality or reliable transfer.

## Working procedure

1. **Define one active scope.** Identify the intention, audience, source-backed concepts and relations, editorial role, output geometry and number of independent images. Separate subject facts, interpretation and unknowns. For a cover, synthesize the whole work; for a context image, represent the particular surrounding section. Keep the two roles distinct.
2. **Derive the visual grammar from understanding.** For both ZOAT scripts and natural-language requests, map source structure and sequence to composition, meaning and identity to color, source relations to visual connections, and relevance to hierarchy. Apply the existing visual language and editorial rules. Use references only when requested or required by the active task. In that case, independently for each image, use the catalog to select one primary image and at most two supporting images. Offer 2–4 relevant alternatives only when a user choice would help. Inspect actual pixels in this session; filenames, hashes and old inspection notes do not count. If required reference images cannot be viewed, report `blocked: visual_reference_uninspected` rather than claiming the style was applied.
3. **Prepare a concise visual brief.** Describe how the understanding informs mesh connections, luminous flows, text grouping and readability. If references are used, describe their style-only contribution. When a figure is relevant, use authorized subject sources and reference-guided digital illustration; omit figures when the subject does not warrant them. Read the relevant parts of the consolidated guide. Choose background field, semantic elements and composition separately. Record the allowed subject content, selected relationships, visible organic treatment, palette, hierarchy, forbidden reference content and acceptance criteria. References supply style; they do not supply the new subject or a layout to copy.
4. **Realize through available host tools when requested.** Distinguish briefing from actual generation. For image-model illustration, use the available image capability; do not silently substitute Mermaid, SVG or programmatic rasterization. **Reference-transfer preflight:** when references are used and the image model supports reference-image inputs, resolve the actual selected image files, inspect their pixels, and pass those same files as image inputs to each independent generation call. Written style descriptions, catalog paths and previously viewed thumbnails are not substitutes for supplying pixels. State which references were actually passed and their style-only roles; explicitly exclude their subject, titles, logos and distinctive composition. If references are required and cannot be delivered, disclose `blocked: visual_reference_not_supplied` and do not claim reference-grounded fidelity. Without references, evaluate against the source understanding and visual contract. A skill declaration supplies neither a renderer nor permissions.
5. **Inspect the actual result.** Inspect the delivered image against the understanding and visual contract at reading and thumbnail scale. Compare selected references when used. Use the guide's review table; record specific visible evidence and `pass / partial / fail / not_evaluated`. A completed tool call, an attractive image or a generated approval badge cannot establish acceptance.
6. **Revise the failed scope selectively.** Identify the concrete deviation and correct only the affected image or relation. Preserve accepted siblings and version-specific feedback. If the scope is one cover revision, stop there; obtain the user's decision on that version before expanding to context pages or PDF assembly.

## Invariants

- Make selected organic meshes, luminous flows and background fields perceptible while keeping text readable. Decorative particles alone do not satisfy a relational brief.
- **Editorial-role preflight for series:** classify each requested image as cover or context before prompting. A cover needs an immediately legible dominant title and meaningful subtitle; context panels need smaller headings, multiple readable explanation blocks and explicit concept relationships. Check text coverage, phone-scale readability and the logical bridge between adjacent panels before final assembly. Do not reuse cover-level sparsity for explanatory scenes.
- **Acceptance evidence:** compare the result with actual inspected references for luminous network density, integrated color, composition independence and editorial hierarchy. A generic pastel network or scattered colorful lines do not alone demonstrate visual-language fidelity; revise selectively when these features fail.
- Keep the HOLOFLUX organic identity while inventing a layout for each subject. Vary topology, focal placement, scale and reading path according to meaning; do not repeat a central orb, ribbon wave or bubble grid by default.
- Use a luminous broad spectrum when requested; a local green ZOAT accent or optional red HOLOFLUX core must not take over the whole palette. A constrained palette remains valid when explicitly justified.
- Keep the red core, orbs, portraits, loops and characters optional. Choose their presence and placement from the subject's meaning.
- When a human character is included, prefer a source-grounded digital illustration integrated with the organic visual language, especially on covers. Use it in context images only when the local passage warrants it; avoid repeating the figure by default.
- Cover titles are horizontally centered by default. Short titles may be left-aligned when the composition benefits; long titles remain centered. Apply a smooth color spectrum to the title letters, starting with black on the left and placing yellow near the middle. Preserve contrast and inspect the rendered title alignment and gradient; revise deviations.
- Apply the cover/context text hierarchy in the visual guide: covers use a prominent title and subtitle to express the whole work; context images use a gentler title and more explanatory text about the local passage, with readability preserved.
- Do not import reference titles, people, project names, logos, diagrams, distinctive arrangements or validation badges into unrelated content.
- Preserve source meaning: arrows, proximity, color, sequence and grouping must not invent causality, certainty or completeness.
- Generate one independent image per requested visual action. A montage cropped into files does not satisfy independent-image or independent-card requests.
- Keep brand/portrait fidelity, QR decoding, source verification, rendering, review and human acceptance separate. Include the Zoatworks signature only when explicitly requested.
- Keep IOP as paradigm, ZOAT as semantic representation, and HOLOFLUX as a separate semantic/visual project. Candidate notation is not executable grammar.

## Conditional reading

For decks, read [semantic and deck inputs](references/visual-language.md#semantic-and-deck-inputs) and the selected registry/manifest in `zoat-visual-rich` before composing. That skill owns deck definitions, IDs and existing card assets; this skill owns original visual composition and review.

For characters, brands, print geometry or a series, use the matching sections of [the guide](references/visual-language.md). Do not load every historical proposal for an ordinary illustration.

## Evidence boundary

This skill defines a visual contract; it does not independently generate, verify or publish an artifact. Two unrelated successful subjects and actual inspected results are required before claiming broader transfer; no general reliability result follows from reorganizing documentation. Preserve failures and unknowns. Human acceptance of the exact version remains separate from source access and technical completion.

## Optional animated explanations

For motion requests, read [the motion guide](references/motion.md). Keep the existing reference selection, visual grammar and review requirements. Plan and inspect the sequence as well as individual frames. Static infographics remain the default.
