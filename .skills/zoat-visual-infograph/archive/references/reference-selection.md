# Visual reference selection — inspect, select, separate style from subject

**Status:** Source-grounded editorial selection protocol for `zoat-visual-infograph`. It is not a required DSL keyword, image-renderer feature or evidence that a future image model actually viewed reference pixels.

## Reference catalog and review status

The authoritative asset/provenance list is [README.md](README.md). A generation session must **render or inspect the actual pixels** of each selected asset; a filename, previous-session observation or text description alone is insufficient.

| Asset | Eligible editorial role | Keep | Never transplant into unrelated subject |
| --- | --- | --- | --- |
| `cover-iop.webp` | **Light editorial cover** and title hierarchy | Bright negative space, clear type, vivid anchored relationship mesh | IOP lettering, figure, stages, source layout |
| `cover-holoflux.webp` | **Full-spectrum organic energy** | Connected multicolor streams and high-density luminosity | Bohm/Krishnamurti portraits, HOLOFLUX title, conceptual labels or arrangement |
| `context-holoflux-visual-language.webp` | Explanatory relationship map | Semantic-to-visual linkage and differentiated clusters | The reference's own semantic-model content and center-to-side template |
| `context-semantic-continuity.webp` | **Flow and interconnected stages** | Meaningful luminous bridging, distinct regions, breathable white field | Its programming/verification storyline or exact loop structure |
| `context-bohm-unfolding-intent.webp` | Contextual unfolding | Specific justified correspondence relationships | Bohm identity, wording and symbolism without source justification |
| `context-holoflux-human-ai-loop.webp` | Human-AI interaction when present in source | Revisions, feedback, connecting agents | Forced automation cycle where no workflow is evidenced |
| `context-iop-intent-loop.webp` | Explicit return/correction relation | Feedback/return only where factually grounded | Automatic circular process or source-specific labels |
| `context-krishnamurti-observation.webp` | Contextual reflection when truly relevant | Readable contextual hierarchy | Krishnamurti portrait/teaching in unrelated engineering content |

**Selection preference for the SWARECO interview cover case (observed 2026-11-04):**
- Primary: `cover-iop.webp` for clear white-space editorial hierarchy.
- Supporting: `context-semantic-continuity.webp` for linked concepts and organic flow.
- Optional palette reference: `cover-holoflux.webp` for multicolor range, **not** its recognizable subject or composition.
- Actual source image access was performed in that specific generation session via GitHub's base64 blob response and image rendering; it does **not** establish that any later session inspected the pixels.

## Repeatable selection procedure

1. Establish active intention, subject facts, page role (`cover` vs `context`), medium and user assets.
2. Enumerate actual candidate reference images using [README.md](README.md). **Present a small choice of 2–4 relevant models** when selection is material to the user's goal. Do not force a choice when the user delegated creative direction.
3. Inspect actual pixels for the selected references. Record asset path and Git blob SHA/ref, editorial feature selected, and what subject matter/layout is excluded.
4. Select **one primary reference and at most two supporting references** for clear differentiation. Do not blend every canonical reference without a semantic reason.
5. Produce a brief separating **content facts** from **style-only** references. Refuse to introduce into the user's output: `ZOAT`, `HOLOFLUX`, `IOP`, `source verification`, GitHub URLs, validation badges, conceptual flow diagrams or source portraits solely because a reference or verification skill mentions them. These may appear only when actually part of the active subject or explicitly requested.
6. Use the active subject's actual approved brand assets. If unavailable, use a clearly provisional textual name rather than inventing an authoritative logo. For a candidate portrait, never claim photographic fidelity from a model-generated reconstruction.
7. Render each final page independently, in its requested geometry. Review at reading and thumbnail scale. Apply independent `reference_subject_independence`, `reference_composition_independence`, `spectrum_balance`, `background_field_integration`, `readability`, `brand_fidelity` and `human_acceptance` criteria.
8. If a generated image contains a fictitious verification badge or reference-project branding, mark `active_scope_isolation: fail` / `self_approval_leakage: fail`. Do not call the output compliant simply because a skill was inspected.

## Continuation and human-feedback checkpoint (U4, 2026-11-04)

The SWARECO interview cover experiment demonstrated that **source models can be correctly inspected and an output can still fall short of the intended editorial quality**. The latest selected-reference cover had less subject leakage than prior attempts but the user requested further improvement. Source selection is **not** acceptance.

For subsequent revisions:
- Treat user feedback as **version-specific**, preserving the earlier approved editorial direction without claiming that the current asset is approved.
- Review whether selected organic mesh and luminous streams actually convey source-backed relationships, instead of only functioning as decorative waves.
- Keep cover-focused typography, restrained text and white/light negative space. Do not default to dense card rows, staged icons, repeated infinity rings or full-width scenic wallpaper.
- Keep the visual reference list and the **reason for each selected reference** visible in review metadata, never in the generated page.
- Do not place unrelated project names, GitHub URLs, source-verification status boxes, fake corporate logos or self-granted review stamps in the artwork.
- Distinguish original low-resolution photographs from image-generated portrait interpretations and do not claim likeness preservation without actual evidence.
- Verify exact requested output geometry and native source quality rather than treating resized pixel dimensions as proof of printing fidelity.
- **Stop after one bounded cover revision** when that is the active scope; seek human approval of that exact version before generating context pages or a PDF.

This checkpoint is documented in [ZOAT U4 visual continuation](https://github.com/ezoatworks/zoat/blob/main/docs/iop/experiments/swareco-u4-visual-checkpoint-2026-11-04.md). It is case evidence, **not** a validated universal design method.

## Selection record — illustrative reviewer metadata, not ZOAT syntax

- `primary_reference`: actual inspected asset and blob revision
- `supporting_references`: inspected asset paths and intended editorial contributions
- `active_subject`: grounded user task
- `forbidden_reference_content`: labels, personalities, layouts, and approval/report glyphs that must not leak
- `chosen_relationship_topology`: justified by the actual subject
- `asset_provenance`: photograph, brand, user background, technical claims
- `review`: per-criterion evidence, pass/partial/fail/not evaluated

The **source-verification** skill may check reference identity and access. It must not be turned into visible decoration or self-issued validation artwork.
