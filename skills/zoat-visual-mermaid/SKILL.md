---
name: zoat-visual-mermaid
description: >
  Canonical Mermaid visual standard for HOLOFLUX, COSMOS, IOP, FACTORIES,
  blogs, ebooks, READMEs, architecture, epistemic runtimes, and technical
  documentation across all Mermaid diagram types. Applies a Semantic + Epistemic
  Visual Vocabulary wherever each diagram type supports it: shape encodes
  structural type, color encodes semantic/epistemic status, emoji identifies the
  concept, edges encode relation semantics, and grouping encodes context or
  boundaries. Prefers natural Mermaid geometry and inline Mermaid blocks for Markdown
  documentation; supports deterministic mmdc 12.0.0 rendering for explicit export
  requirements or temporary visual validation.
metadata:
  color_profiles_revision: "1"
  emoji_policy_revision: "3"
---

# Visual Zoat Mermaid

## Visual profiles and output defaults

**Required profile:** Every invocation of `zoat-visual-mermaid` uses `visual_profile: :conversational` with functional emojis in eligible visible concept labels. This applies when the call contains only `apply_skill`; no profile or emoji option is required. Do not silently switch profiles or omit eligible emojis. Apply the [conversational profile](references/conversational-profile.md) and its [palette options](references/conversational-color-profiles.md). Preserve semantic and epistemic fidelity. Explicit user requests for plain labels, or exact-text, syntax and accessibility constraints, override emoji insertion only for the affected labels.

The required conversational profile prioritizes concise capsules, restrained readable colors, functional emojis, and natural geometry. In ordinary flowcharts its capsule convention takes precedence over semantic-profile node shape and grouping defaults; source-grounded edges and truthful domain meaning still prevail. Other diagram families keep their native notation. Use subgraphs for meaningful boundaries when they help explain the architecture. The conversational profile permits a single ungrouped context when grouping adds no information. See the architecture example in the conversational profile.

**Delivery:** editable fenced `mermaid` blocks are the default Markdown source. For Jekyll publication, declare the separate `zoat-visual-blog` adapter to add `mermaid: true` and transform the opening `mermaid` fence into `mermaid!` only in publication output. This adaptation never changes the diagram body, shape, colors, labels or topology. The final target renderer must be checked independently.

## Purpose

Mermaid is a semantic visual language, not a box-sizing system.

The primary goal is to make meaning visible while preserving natural Mermaid
geometry.

The canonical model is:

```text
SHAPE
→ structural entity type

COLOR
→ semantic / epistemic status

EMOJI
→ concept identity

EDGE
→ relation type / epistemic force

SUBGRAPH
→ context / perspective / boundary
```

The diagram should remain understandable even when color or emoji is ignored.

## Delivery format: Markdown blocks by default

For Markdown documentation, READMEs, architecture notes, and conversational explanations, deliver diagrams directly in fenced `mermaid` blocks. The editable block is the maintained source and the primary reading experience; do not replace it with an image or a link to a separate diagram file.

- Do not create SVG/PNG diagram files or duplicate `.mmd` files in the project merely because a renderer is available.
- Export separate diagram artifacts only when the user requests them or an explicitly selected target requires them, such as a PDF or a publication pipeline without Mermaid support. Preserve editable Mermaid source when exporting.
- Temporary rendering for syntax or visual validation is allowed. Keep validation artifacts in a temporary location; do not turn them into documentation deliverables or links unless requested.
- For Jekyll, use the publishing adapter to convert the opening fence to `mermaid!` in publication output without changing the diagram body. A downstream Jekyll renderer may generate SVG internally; that does not change the authored Markdown delivery format.
- Explicit user or project format requirements take precedence. Renderer availability alone never selects the delivery format.

## Core principles

1. **Semantics first.**
2. **Natural geometry.**
3. **Small, stable visual vocabulary.**
4. **Consistent meanings across diagrams.**
5. **No presentation hacks in Mermaid source.**
6. **Renderer owns geometry; publication layer owns global presentation scale.**

Do not redesign a graph merely to make all diagrams occupy the same canvas size.

A diagram may naturally be wider, taller, or denser when its meaning requires it.

## Scope and applicability

These rules apply to **all Mermaid diagram types**, not only flowcharts. Apply the
semantic intent through the notation and visual channels that the selected type
actually provides. The vocabulary is shared; its syntax is not forced onto every
diagram.

Semantic fidelity is mandatory in every diagram: every native construct must
retain the meaning of the domain being modeled. Epistemic integrity is mandatory
whenever a diagram represents knowledge, sources, observations, claims, evidence,
hypotheses, uncertainty, contradiction, validation, or accepted understanding.
Do not impose epistemic categories on diagrams that model only chronology,
structure, interaction, or quantitative data.

For each diagram, use the applicable channels:

- **Structure:** use native shapes, symbols, node kinds, stereotypes, or task/event
  types to distinguish meaningful structural roles. Do not invent shape meanings
  where the diagram type has no shape vocabulary.
- **Color:** use the canonical semantic palette when styling is supported and
  color helps distinguish semantic or epistemic status. Do not color every item
  just to apply the palette; preserve data-series colors and type-specific color
  meanings when those are the diagram's primary semantics.
- **Identity:** add one functional emoji to each visible concept label whenever a
  recommended symbol clearly identifies that concept and the target Mermaid
  syntax supports it. This applies across diagram types, not only to flowchart
  nodes or diagram roots. Keep repeated concepts on the same emoji. Do not add
  emoji to relation syntax, exact data values, IDs, or identifiers; use a native
  display label or alias when available to keep those exact strings unchanged.
  Omit emoji only for the affected label when syntax does not support it, no
  suitable symbol exists, exact text must remain untouched, or the emoji would
  materially impair comprehension. Formal or dense diagram types are not by
  themselves a reason to omit emoji. If an entire diagram has no eligible labels,
  record the concrete reason in surrounding documentation or review notes.
- **Relations:** use native arrows, links, dependencies, associations, containment,
  ordering, or other connectors to express the relation actually modeled. Use
  solid/dotted epistemic force only where the notation supports it and the relation
  really is accepted vs uncertain; never reinterpret chronology, cardinality,
  dependency, or message order as evidential strength.
- **Boundaries:** use labeled `subgraph` boundaries for real flowchart scopes. The conversational profile permits an ungrouped flowchart when it has no useful boundary to show. For other
  diagram types, use their native grouping mechanism wherever the modeled context,
  actor, layer, phase, namespace, or responsibility boundary is supported. Preserve
  the actual domain meaning; do not force flowchart syntax into another notation.

If a visual channel is unavailable, ambiguous, or misleading for a diagram type,
leave it unused and preserve meaning in labels, structure, or a legend. Do not
convert a diagram to a flowchart solely to gain access to shapes or styling.

### Guidance by diagram family

These are semantic mappings, not mandatory syntax templates. Mermaid capabilities
vary by diagram type and version; use only syntax supported by the target renderer.

- **Flowcharts:** map node shapes to structural roles and edge styles to relation
  semantics. Use labeled `subgraph` boundaries for real contexts, phases, layers,
  actors or responsibilities. Follow the selected profile's grouping policy.
- **Sequence diagrams:** treat participants as actors or systems, messages as
  interactions, and `activate`/`deactivate` as execution state. Use participant
  boxes for actual actor or context groupings. Do not use arrow style to imply
  evidence strength unless that is genuinely what the message represents.
- **Class diagrams:** use classes, interfaces, stereotypes, associations, and
  multiplicities for their structural meanings. Put functional emoji in visible
  class/interface labels or stereotypes when supported, but preserve class IDs,
  member names, and signatures exactly. Apply semantic color to classes only when
  status is relevant; do not confuse class kind or relationship type with
  epistemic status.
- **ER diagrams:** preserve entity, attribute, relationship, and cardinality
  semantics. Keep provenance, evidence, claims, and understanding distinct in
  names or annotations when relevant; do not substitute colors for cardinality.
- **State diagrams:** distinguish states from transitions and use initial/final,
  choice, fork, or join pseudostates only when the modeled control flow requires
  them. Add functional emoji to eligible visible state labels (for example,
  validation or accepted completion), without changing state IDs or transition
  syntax. A choice or validation state may use uncertainty styling when it
  represents a genuinely unresolved gate.
- **Mind maps:** treat hierarchy as decomposition or association as intended by
  the content, not automatically as causality or evidence. Style major branches by
  semantic category only when the categories are meaningful and consistent.
- **Gantt, timeline, and journey diagrams:** preserve task, milestone, date,
  sequence, actor, stage, and score meanings. Distinguish status with color only
  when status is present in the source information; do not imply epistemic status
  through schedule or journey position.
- **Git graphs:** commits, branches, merges, and tags represent repository history.
  Keep branch/merge structure truthful; apply semantic styling only where it adds
  a separate, clear status dimension.
- **Requirement diagrams:** retain requirement types, IDs, verification status,
  and trace relationships. A requirement is not evidence of its own satisfaction.
- **Architecture, C4, block, packet, and similar structural diagrams:** use native
  components, actors, boundaries, layers, and connectors for the entities and
  relationships they represent. Group only real system or responsibility
  boundaries.
- **Data-focused diagrams** such as pie, XY chart, quadrant, Sankey, and similar
  plots: prioritize accurate values, units, labels, axes, categories, and legends.
  Add a functional emoji to eligible category or series display labels when
  supported, but never alter numeric values, units, IDs, or exact source labels.
  Use color for data categories or series as appropriate; do not force node shapes
  or epistemic relations into a notation that does not support them.

The list is illustrative, not exhaustive. Apply the same reasoning to newer or
specialized Mermaid diagram types.

## Composition guidance

Prefer:

- `flowchart TD` for conceptual and epistemic diagrams;
- one obvious reading direction;
- concise labels;
- meaningful convergence;
- 0–2 lateral supporting branches per level when possible;
- rich semantic pastels by default; retain the soft profile when selected;
- consistent functional emoji coverage for eligible concept labels;
- labeled subgraphs for real context, layer, boundary, perspective,
  phase or actor grouping in flowcharts, following the selected profile.

`LR` is allowed when the semantics are genuinely horizontal or when it materially
improves readability.

The former diagram from **"12. From DSL to Mermaid"** remains a useful example of
clear semantic composition, but it is **not** a mandatory size, topology, node-count,
or footprint target.

## Semantic + Epistemic Visual Vocabulary

### Shape = structural type

Use a small shape vocabulary.

| Structural role | Preferred Mermaid form | Typical concepts |
|---|---|---|
| orientation / state / synthesis / result | rounded `([text])` | Intent, Observation, Understanding, Result |
| process / assertion / transformation | rectangle `[text]` | Action, Claim, Evidence, Projection |
| unresolved state / question / tension | rounded `([text])` | Unknown, Open question, Contradiction; use uncertainty or contradiction color |
| branching decision / gate | diamond `{text}` | Decision or validation with explicitly labeled alternative outcomes |
| source / store / corpus | cylinder `[(text)]` | Source, Reference, Dataset, Knowledge Store |
| context / layer / perspective / actor boundary | `subgraph` | Context, Perspective, Runtime Layer, Responsibility |

Do **not** assign one unique shape to every concept.

Reuse the same shape whenever the structural category is the same.

### Color = semantic or epistemic status

Default **rich pastel** profile (color-profile revision 1). It uses clearer hue
separation and stronger borders while retaining pale fills and the existing role
meanings. The original palette remains available as **soft pastel**.

```text
classDef context fill:#D6EAF8,stroke:#496F91,color:#3E342C,stroke-width:2px;
classDef observation fill:#CDEEE4,stroke:#317C6B,color:#3E342C,stroke-width:2px;
classDef claim fill:#FFE6A3,stroke:#936600,color:#3E342C,stroke-width:2px;
classDef evidence fill:#E3D1F2,stroke:#8050A1,color:#3E342C,stroke-width:2px;
classDef hypothesis fill:#FFD9B3,stroke:#A96023,color:#3E342C,stroke-width:2px;
classDef uncertainty fill:#F6CBD8,stroke:#9D4968,color:#3E342C,stroke-width:2px;
classDef contradiction fill:#F5C6BD,stroke:#A84B3D,color:#3E342C,stroke-width:2px;
classDef understanding fill:#DDEDC0,stroke:#607C2E,color:#3E342C,stroke-width:2px;
classDef projection fill:#E6E9ED,stroke:#657180,color:#3E342C,stroke-width:2px;
classDef orchestration fill:#D5D8F6,stroke:#6267A5,color:#3E342C,stroke-width:2px;
```

Recommended meanings:

- `context` — source, framing, provenance, environment;
- `observation` — observed or reported state;
- `claim` — assertion requiring support;
- `evidence` — support, measurement, corroboration;
- `hypothesis` — provisional explanation or mechanism;
- `uncertainty` — unresolved, incomplete, unknown;
- `contradiction` — conflict or incompatible support;
- `understanding` — synthesized accepted understanding;
- `projection` — explicit representation or action derived from understanding;
- `orchestration` — coordination, capability, system-level control.

Color must communicate role, not decoration.

Choose one profile consistently for related diagrams: **rich** for new work by
default, **soft** when explicitly requested or when preserving an established
soft-styled series. Do not recolor existing diagrams solely because the default
changed. Profiles retain the same roles; do not alternate hues within a role for
variety or introduce unsupported statuses to use more colors.

Classify actual content before styling. Evidence, observations, hypotheses and
coordination should not all default to context blue or projection gray when
their distinct roles are present. A diagram with few genuine roles can still
have few colors. Preserve categorical data colors and native diagram semantics.

Use quiet neutral group backgrounds so role colors remain legible. Check text,
outlines, connectors and labels in the actual light/dark viewer; pale node fills
still need explicit dark node text on a dark page.

Use one semantic role palette across light and dark viewers; do not recolor roles
just to match the host theme. When the target theme is known, tune only the
renderer-supported canvas and inherited theme variables (such as background,
general text, default edges, edge-label backgrounds and group surfaces), while
keeping each role's explicit node fill, outline and text together. Mermaid source
does not reliably detect the host's active theme, so do not claim one block will
automatically adapt to every light/dark renderer. Use host-driven theming only
when the target renderer documents it; otherwise validate the selected
configuration in each required target theme and state any limitation. For the
exact rich/soft palettes, light/dark theme-variable starting points and contrast
checks, read
[Color profiles](references/color-profiles.md) when selecting, adapting or
reviewing diagram color. Diagram-specific styling limitations remain explicit.

### Emoji = concept identity

Recommended vocabulary (functional identities, not decoration):

**Project identities**
- 🟢 ZOAT Lang / declarative language
- 🔴 HOLOFLUX / semantic integration
- 🌀 Cosmic Cycles / optional movement guidance (distinct from the COSMOS knowledge system; do not combine the names)
- 🎯 IOP / Intent-Oriented Programming (use when naming the paradigm; do not replace other specific node identities)

**Language and semantic concepts**
- 📚 Source
- 🔖 Reference
- 🌐 Context / Scope
- 🎯 Intention
- 🧭 Orientation
- 👁️ Observation
- 🔎 Inquiry
- 📥 Implicate / Enfolding (inward integration of understanding)
- 🔬 Evidence
- 🧠 Understanding
- 💡 Insight
- 🔗 Relation / Connection
- 💬 Claim
- 💭 Hypothesis
- 🧩 Structure
- ⚡ Realization / Transformation (turning understanding into concrete change)
- 📤 Explicate / Unfolding (outward expression of understanding)
- 📐 Projection / Explicit Form
- 📄 Artifact
- ⚖️ Judgment
- ❓ Unknown / Question

**Actions, continuity, and outcomes**
- ▶️ Action
- ⚙️ Capability / Tool
- 🧪 Experiment
- 💾 Checkpoint / Preserved State
- 🔄 Continuity / Revision
- 📦 Package / Delivery
- 📌 Declared
- ⛔ Contradiction
- ⚠️ Warning / Limitation
- ❌ Failed
- ✅ Accepted Result / Verified

**Reusable-order identities (experimental; keep identical in Mermaid and visual text)**
- 🌱 Implicated Order / Minimal Coherent Whole (MCW) — reusable contextual seed; not a source file, produced solution, or proof of persistence
- 🗺️ Minimal Sufficient Understanding (MSU) — selected relationships sufficient for the current intention; not the whole seed
- 📝 Intention-bearing Order / bounded IOP order — asks for inquiry and realization; do not replace 🟢 ZOAT Lang identity
- 🌿 Explanatory Potential / Explication Subject — topic rooted in an implicated relation, **not** a completed output
- 📖 Explanation / Learning Material — a requested or observed explanation (qualify as declared vs verified separately)
- 💻 Code / Software Solution — a requested or observed code outcome (do not mark as verified without tests)
- ❔ Quiz / Assessment — generated or requested assessment, distinct from ❓ Unknown / Question
- 🧬 Relational Identity — continuity of constitutive relations, not a URI or brand symbol
- 🧷 Grounded Dependency / Traceability — a subject or output linked back to its essential relation and source
- 🌱 → 🌿 is a *potential unfolding* relation; draw a solid result edge only after the particular output exists. In Mermaid use a dashed, labeled relation for unperformed potential.

**Existing identities remain canonical:** 📥 Implicate, 📤 Explicate, 🌐 Context, 🔗 Relation, 🔖 Reference, 📚 Source, 🧠 Understanding, 📄 Artifact, 🧪 Experiment, 💾 Checkpoint, 🔄 Continuity and ✅ Verified are unchanged. An `implicated_order` may use 🌱 as its *concept label* while an ordinary `order` uses 📝. Do not put emoji inside exact DSL identifiers, Ruby fences, URLs, or source code. The emojis are editorial mapping conventions, not language keywords, statuses, or COSMOS arcana renumbering.

**Semantic rule:** Implicate and Explicate identify complementary semantic movements, not merely data compression/decompression or synonyms of Inquiry and Realization. Project identity emoji identify projects or paradigms; concept emoji identify language/epistemic concepts; status emoji identify observed or verified states. Do not use ✅ for a merely declared action, an unreviewed artifact, or an unverified checkpoint. A projection is not automatically a produced artifact; a checkpoint is not an accepted result. Preserve explicit user choices and exact identifiers.

Use at most one functional emoji per visible concept label unless there is a strong
semantic reason to do otherwise. Apply one wherever a recommended symbol clearly
fits and the diagram syntax permits it; do not limit emoji to roots or major nodes.
Keep the same concept on the same emoji throughout a diagram and document. These identities apply to both the semantic and conversational (formerly `zoat-visual-chatgpt`) profiles unless overridden by an explicit user request.

Functional emoji are required for eligible labels. Record the specific reason for any omission.
An explicit user instruction to omit them takes precedence. Do not infer that
preference from a technical topic, professional tone, plain Markdown, or an
emoji-free source. Never claim that the reader requested omission unless that
instruction is actually present in the task context. Otherwise, omit only the
specific labels affected by the concrete syntax, exact-text, symbol-availability
or comprehension constraints below; do not generalize a local exception to the
whole diagram.

Never change an identifier, exact label, command, requirement ID, or data value to
insert emoji. Prefer a syntax-supported display alias or label. If none exists, or
if no symbol clearly fits, omit emoji only from that item. Do not use diagram
density or formality as blanket exemptions; omit an emoji only when it would
materially reduce comprehension. Reviewers should be able to identify eligible
labels and the concrete reason for any diagram-wide omission.

### Edge = relation semantics

Primary accepted structural, operational, or semantic relation:

```text
-->
```

Hypothesis, uncertainty, weak association, unresolved relation, or relation under inquiry:

```text
-.->
```

In Mermaid source, use:

```text
-. label .->
```

Use short edge labels such as:

- `supports`
- `derived from`
- `observes`
- `qualifies`
- `unresolved`
- `inquiry`
- `projects`
- `revises`

Use feedback loops for revision, re-evaluation, inquiry, learning, or recurrence.

Do not visually imply evidential strength unless the content actually establishes it.

### Subgraph = context / perspective / boundary

**Semantic profile:** every authored or revised flowchart must use at
least one explicitly labeled `subgraph` representing an actual modeled scope.
**Conversational profile:** use labeled subgraphs when they clarify real
boundaries. An ungrouped diagram is appropriate for a single simple context.
Group nodes by meaningful boundaries, not merely to satisfy syntax. A diagram
with one real context may use that context as its single boundary; diagrams with
multiple phases or responsibilities must expose those distinctions.

Use subgraphs to make these boundaries explicit:

- context;
- perspective;
- runtime layer;
- environment;
- responsibility;
- actor boundary;
- phase.

Do not use subgraphs as decorative containers, create one arbitrary box per node,
or add dummy nodes to manufacture groups. Keep shared responsibilities in one
shared subgraph instead of duplicating them under each caller or movement. Preserve
all cross-boundary relations, correction paths and feedback loops. Label boundaries
with their domain meaning rather than generic names such as "Group 1".

For non-flowchart diagrams, use native equivalents (such as participant boxes,
namespaces or composite states) when they express a real supported boundary. If
the notation has no applicable grouping construct, explain that limitation near
the diagram; do not convert its type solely to gain subgraphs.

A semantic-profile flowchart without meaningful labeled subgraphs fails the review gate. This is
a grouping requirement, not a requirement for yellow backgrounds; node colors
retain their semantic roles and boundary styling must not imply an unsupported
epistemic status.

## Epistemic integrity

Whenever any part of a diagram models knowledge, preserve these distinctions in
the relevant nodes, labels, and relationships:

```text
Citation ≠ Source
Source ≠ Evidence
Evidence ≠ Claim
Claim ≠ Understanding
Operational success ≠ Epistemic acceptance
Retrieval ≠ Semantic extraction
Generated citation span ≠ Source passage
```

Additional rules:

- a source is not evidence merely because it contains a supporting statement;
- evidence supports or challenges claims but is not itself the claim;
- a claim does not become understanding because it is repeated;
- an unknown is not an error;
- a contradiction is not automatically falsification;
- successful tool execution is not epistemic validation;
- retrieval success does not imply semantic correctness.

## Canonical example

```mermaid
flowchart TD
    subgraph INPUT["📚 Sources and observations"]
        S[(📚 Source)]:::context
        O([👁️ Observation]):::observation
    end
    subgraph INQUIRY["🔎 Claims, evidence and inquiry"]
        C[💬 Claim]:::claim
        E[🔬 Evidence]:::evidence
        U([❓ Unknown]):::uncertainty
        V[🧪 Experiment]:::evidence
    end
    subgraph OUTCOME["🧠 Understanding and projection"]
        X([🧠 Understanding]):::understanding
        P[📐 Projection]:::projection
    end
    S --> O
    O --> C
    O --> E
    C -. unresolved .-> U
    E --> V
    U -. inquiry .-> V
    V --> X
    X --> P

    classDef context fill:#D6EAF8,stroke:#496F91,color:#3E342C,stroke-width:2px;
    classDef observation fill:#CDEEE4,stroke:#317C6B,color:#3E342C,stroke-width:2px;
    classDef claim fill:#FFE6A3,stroke:#936600,color:#3E342C,stroke-width:2px;
    classDef evidence fill:#E3D1F2,stroke:#8050A1,color:#3E342C,stroke-width:2px;
    classDef uncertainty fill:#F6CBD8,stroke:#9D4968,color:#3E342C,stroke-width:2px;
    classDef understanding fill:#DDEDC0,stroke:#607C2E,color:#3E342C,stroke-width:2px;
    classDef projection fill:#E6E9ED,stroke:#657180,color:#3E342C,stroke-width:2px;
```

This example is a semantic reference, not a required topology or footprint.

## Refactor mode

When applying this skill to an existing diagram:

1. read the surrounding content;
2. identify the Mermaid diagram type and what it is meant to communicate;
3. identify entity types, relation types, native type-specific semantics, and
  whether the diagram represents epistemic concepts;
4. preserve domain semantics, not accidental topology or styling;
5. when epistemic concepts are present, keep sources, observations, claims,
  evidence, uncertainty, contradiction, and accepted understanding distinct;
6. map structural roles to native shapes or symbols where supported;
7. apply semantic colors only where useful and supported;
8. add a functional emoji to every eligible visible concept label, preserving
  exact identifiers and values through native display labels where supported;
  record any diagram-wide omission with its concrete syntax or comprehension
  reason;
9. encode accepted vs uncertain relations only through a supported, truthful
   relation convention;
10. apply the selected profile's grouping policy to real flowchart boundaries; for other
    diagram types apply supported native grouping and explain concrete limitations;
11. preserve domain-specific meanings such as ordering, cardinality, dates, and
  data values;
12. render and inspect the result with the target Mermaid renderer when available.

Rebuild only when semantic clarity, reading order, or visual coherence requires it.

Do **not** reconstruct merely to match another diagram's size.

## Sizing and rendering

## Mandatory conversational geometry verification

When `visual_profile: :conversational` is applied to an existing Markdown document, **inspect and revise every Mermaid block**; declaring a profile or using capsule shapes alone is not evidence that the rendered diagram changed. This is a source-plus-render verification requirement, not an optional styling suggestion.

For each flowchart, check and record:
1. Short and long labels can have **different natural node widths**. Do not normalize widths or heights.
2. Nodes grow with text up to an approximately **200px soft label-wrapping threshold**, after which longer labels wrap. Outer node width can exceed 200px because of padding and shape geometry.
3. Text should be **slightly smaller than surrounding Markdown prose** (reference: 13px for ~16px Markdown body).
4. Prefer natural geometry first; where the preview is incorrect, try a **per-diagram, renderer-supported** `theme: base`, `themeVariables.fontSize: 13px`, `flowchart.minNodeWidth: 0`, `flowchart.wrappingWidth: 200`, and modest `flowchart.padding: 8`. Treat these as candidates, not universal guarantees.
5. Check the real target renderer: compare at least one short label and one long label in the rendered output, verify line wrapping and relative font size, and report any option ignored or stripped. If the target does not honor the needed controls, disclose that limitation and adjust host-level configuration where supported. Do not claim a visual pass from source inspection alone.

6. **Leave an auditable review record.** For each revised flowchart, record the applied profile and skill version, the applicable source-level checks, renderer and version, actual render command and output path, visual observations and revisions, and whether the final target Markdown preview was inspected. Mark each check `pass`, `partial`, `fail`, or `not_evaluated`. Include the criteria applicable to the selected profile (for example, capsule shapes and concise labels for conversational flowcharts), and distinguish source review from rendered review. A successful render command or skill declaration alone is not evidence of visual inspection. If the target renderer cannot be reached, mark its preview `not_evaluated` and state why.

Preserve semantics, IDs, labels, topology and supported diagram-specific notation while adapting presentation. Avoid artificial `<br/>`, fixed node widths, invisible spacing, or changes made solely to equalize nodes. A Mermaid init directive is scoped to its own fenced block; repeat it for each affected diagram when needed.


### Source-level rule

Do not encode final presentation size into Mermaid source.

Default authoring intent for both `:semantic` and `:conversational` profiles:
**content-sized nodes up to a readable wrapping threshold**, with node text
slightly smaller than surrounding Markdown body text. Short labels should remain
narrow; longer labels may grow until roughly 200px of label wrapping width, then
wrap into additional lines. `wrappingWidth` is a soft text-wrap threshold, **not**
a fixed node width or an exact maximum outer width (padding and geometry add space).
Use roughly 13px Mermaid labels when Markdown body text is around 16px; adapt to
actual surrounding typography, accessibility, and renderer behavior.

Prefer the renderer's natural sizing when it already meets these goals. When it
does not, apply the smallest supported local configuration needed to achieve them.
Renderer-specific adaptation is allowed when a Markdown preview shows that
its default minimum width, inner padding, wrapping threshold, or typography
distorts the intended natural geometry. For flowcharts, tune local `minNodeWidth`,
`padding`, or `wrappingWidth` only when supported by the target renderer: reduce
excess minimum width or padding on short nodes, or prevent meaningful labels from
wrapping into unnecessarily tall nodes. Keep `minNodeWidth` low (including `0`
when supported) so nodes retain different natural widths based on their labels;
`wrappingWidth` sets a label line-wrap threshold and must not be used to make all
nodes a common fixed width. If text appears too large in the actual target preview,
adjust `themeVariables.fontSize` under Mermaid's `base` theme only when that
renderer supports it. Mermaid versions and renderers differ in which settings
they honor (for example, `padding` may be ignored); test each needed setting in
the real preview and remove options that have no visible effect. These settings
adapt label layout; they must not force equal node dimensions or fit a
predetermined canvas.

Configure each fenced Mermaid diagram independently. Repeat verified init settings in every affected block; a renderer configuration in one block does not carry over to another.

Avoid:

- `minNodeWidth`, `padding`, or `wrappingWidth` chosen only to force equal
  node dimensions or match a canvas footprint;
- invisible padding;
- artificial spaces;
- artificial `<br/>` only to equalize boxes;
- per-diagram pixel width rules;
- adding or removing semantic nodes merely to fill space.

Example of a **conditional** Mermaid init configuration for a renderer that
supports these options (validate before adopting; unsupported settings must not
be relied upon):

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "13px"}, "flowchart": {"wrappingWidth": 200, "minNodeWidth": 0, "padding": 8}}}%%
flowchart LR
    A(["📥 Implicate"] --> B(["🧠 Understanding grows with context"])
    B --> C(["📤 Explicate"])
```

Do not use forced line breaks or CSS fixed widths to mimic this behavior.
If a host strips Mermaid init directives, enforce the desired typography and
wrapping in that host's diagram configuration when available, without claiming
that Markdown source alone can control it.

### Natural geometry

Let Mermaid determine the natural geometry of:

- node shapes;
- label width;
- edge routing;
- branch spacing;
- graph bounds.

Different shapes are expected to have different natural dimensions.

That difference is semantic and intentional.

### Deterministic rendering

When temporary visual validation is useful, or an explicitly requested export/publication target requires static rendering, prefer:

```text
@mermaid-js/mermaid-cli@12.0.0
```

Static rendering pipeline for those cases (not the default Markdown deliverable):

```text
Mermaid source
→ mmdc 12.0.0
→ static SVG
→ preserve viewBox and internal geometry
→ optional single global display scale
→ responsive presentation
```

The publishing layer may reduce or enlarge the whole SVG uniformly.

It must not independently resize nodes or normalize individual diagrams with different
fixed CSS widths.

Responsive presentation may use:

```css
max-width: 100%;
height: auto;
```

For environments such as GitHub or VS Code that render Mermaid directly, keep the
same semantic source and allow the host renderer to present it naturally.

## Layout defaults

For flowcharts, prefer:

```text
flowchart TD
nodeSpacing: 36
rankSpacing: 44
curve: basis
fontSize: 13px (target Mermaid label size for ~16px Markdown body text)
wrappingWidth: ~200px (soft label break threshold, where supported)
minNodeWidth: 0 (where supported; short nodes must not be inflated)
```

These are defaults, not immutable laws.

Increase spacing before reducing typography.

Split a diagram when the semantic load becomes excessive.

Do not add nodes merely to reach a target node count.

## Compact labels and decision diamonds

Use a short concept label in each node, usually 2–5 words; retain a number or
qualifier when needed to distinguish its role. Put definitions, caveats, examples
and secondary explanations in surrounding prose or a nearby table. Keep edge
labels short as well. Preserve exact names where shortening would change meaning.

Use rounded nodes for open questions, unknowns and tensions that describe a
state rather than branch the flow. Keep their uncertainty or contradiction color;
shape describes structural role, not certainty. A question alone does not require
a diamond.

Reserve diamonds for genuine decisions or gates with explicit alternative paths.
Use a short question and label the outgoing alternatives (for example, supported /
revise). If no alternatives are modeled, prefer a rounded state or a process
rectangle, according to its actual role.

Before reducing font size or adding sizing controls, shorten labels and move
explanation outside nodes. Split a diagram only when it combines distinct questions
or boundaries that are clearer separately. Keep each resulting diagram meaningful
on its own and preserve shared concepts and return relationships. Do not split a
small coherent diagram merely to meet a node-count or canvas-size target.

## Shape consistency

Variation is encouraged when it carries meaning.

The rule is:

```text
same structural meaning
→ same shape

different structural meaning
→ shape may differ
```

Do not vary shapes for decoration.

## Document-wide consistency

Across one document or product family, ensure:

- the same concepts use the same semantic colors;
- the same structural roles use the same shapes;
- emojis retain their meanings;
- solid and dotted edges retain their meanings;
- labels stay concise;
- subgraphs represent the same kinds of boundaries;
- terminology remains consistent.

Consistency means **semantic consistency**, not identical diagram dimensions.

## Avoid

- arbitrary shape variation;
- decorative colors;
- decorative emojis;
- hub-and-spoke layouts with many equal branches unless the domain actually is hub-and-spoke;
- automatic `LR` for every graph;
- missing required flowchart subgraphs, decorative containers, or unnecessary nesting;
- long prose inside nodes;
- forced equal pixel heights;
- wrapper growth to compensate for graph design;
- rebuilding a graph only to imitate a golden footprint;
- hiding uncertainty behind solid arrows;
- visually collapsing Source, Evidence, Claim, and Understanding.

## Authoring syntax

Use the Mermaid fence required by the current environment.

For ordinary Markdown / GitHub / VS Code:

````markdown
```mermaid
...
```
````

For Jekyll repositories that explicitly require `mermaid!`, use:

````markdown
```mermaid!
...
```
````

Fence conversion is a publishing concern. Do not modify diagram semantics during
that conversion.

## Quality gate

Reject a result that silently uses a different profile or omits eligible functional emojis. Review the actual Mermaid source for conversational capsules, concise labels, meaningful relationships and consistent visual identity. If rendering is unavailable, report that visual inspection remains unverified.

Before accepting a diagram, verify:

- Is the semantic purpose clear?
- Are the rules adapted to this diagram type instead of imposed literally?
- Does every native construct preserve the modeled domain's meaning?
- If epistemic concepts are present, are their roles and relationships kept
  distinct without overstating support or acceptance?
- Is operational success kept separate from epistemic validation or acceptance?
- Does every eligible visible concept label have a consistent functional emoji?
- If emoji were omitted for a reader preference, is that preference explicitly
  present in the user instructions rather than inferred or invented?
- Are any emoji omissions limited to specific syntax, exact-text, missing-symbol,
  or comprehension constraints, with a concrete reason for diagram-wide omission?
- Does each shape encode a structural role?
- Does each color encode semantic or epistemic status?
- Is the selected rich/soft profile consistent, with quiet boundaries and readable text, edges and labels in the intended light/dark viewer?
- Are emojis functional rather than decorative?
- Do edge styles reflect actual relation semantics?
- Are native meanings such as chronology, cardinality, dependencies, scores, or
  data values preserved?
- Are Source, Observation, Claim, Evidence, Unknown, Contradiction, and Understanding kept distinct?
- Are labels concise, with explanatory detail outside nodes?
- Are diamonds limited to decisions with labeled alternative paths, and open
  questions represented as states without implying acceptance?
- Does the flowchart follow the selected profile's grouping policy? Semantic
  flowcharts require meaningful labeled subgraphs. Conversational flowcharts use
  them when they clarify real boundaries.
- Are shared responsibilities grouped once, with cross-boundary relations and
  correction/feedback paths preserved?
- For other diagram types, is native grouping applied where appropriate, with any
  concrete notation limitation explained?
- Are subgraphs meaningful rather than decorative or arbitrary?
- Did the author avoid sizing hacks?
- Is natural geometry preserved?
- For Markdown delivery, is the diagram embedded as a fenced Mermaid block without unsolicited image files or duplicate sources?
- If static rendering is required or used temporarily for validation, is the SVG viewBox preserved?
- If scaling is needed, is it applied uniformly to the whole SVG?
- Does the diagram remain understandable without relying solely on color?

## Guiding principles

> Preserve semantic meaning, not existing topology.

> Shape expresses what kind of thing it is.

> Color expresses what epistemic or semantic status it has.

> Emoji identifies the concept.

> Edge style expresses the nature of the relation.

> Let the renderer preserve natural geometry.

> Consistency is semantic consistency, not identical footprint.
