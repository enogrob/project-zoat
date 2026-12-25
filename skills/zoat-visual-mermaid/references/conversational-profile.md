
# Conversational Mermaid profile — default (migrated from zoat-visual-chatgpt)

This is the default profile of `zoat-visual-mermaid` when no `visual_profile` is specified. Include a functional emoji in each eligible visible concept label when syntax and reader preferences allow it; preserve stable identities, semantic fidelity and accessible labels.

Reproduce the conversational diagram style the user values in chat: clear,
compact and easy to follow. This is a user-defined convention, not an official
or invariant GPT style. User-approved chat examples are the concrete reference;
follow their useful visual characteristics without copying accidental topology.

## Explain one thing clearly

Choose the relationships that answer the reader's question. Prefer short concept
labels, usually 2–5 words, and concise relation verbs. Keep definitions, caveats
and detail in surrounding prose. Use TD for a natural conceptual reading, or LR
when the relationships read better horizontally.

Keep a small coherent diagram together. Split only when distinct questions would
be clearer separately; preserve essential dependencies and feedback paths. Do not
expand a simple explanation into a full architecture or epistemic taxonomy.

## Mandatory conversational geometry verification

When `visual_profile: :conversational` is applied to an existing Markdown document, **inspect and revise every Mermaid block**; declaring a profile or using capsule shapes alone is not evidence that the rendered diagram changed. This is a source-plus-render verification requirement, not an optional styling suggestion.

For each flowchart, check and record:
1. Short and long labels can have **different natural node widths**. Do not normalize widths or heights.
2. Nodes grow with text up to an approximately **200px soft label-wrapping threshold**, after which longer labels wrap. Outer node width can exceed 200px because of padding and shape geometry.
3. Text should be **slightly smaller than surrounding Markdown prose** (reference: 13px for ~16px Markdown body).
4. Prefer natural geometry first; where the preview is incorrect, try a **per-diagram, renderer-supported** `theme: base`, `themeVariables.fontSize: 13px`, `flowchart.minNodeWidth: 0`, `flowchart.wrappingWidth: 200`, and modest `flowchart.padding: 8`. Treat these as candidates, not universal guarantees.
5. Check the real target renderer: compare at least one short label and one long label in the rendered output, verify line wrapping and relative font size, and report any option ignored or stripped. If the target does not honor the needed controls, disclose that limitation and adjust host-level configuration where supported. Do not claim a visual pass from source inspection alone.

Preserve semantics, IDs, labels, topology and supported diagram-specific notation while adapting presentation. Avoid artificial `<br/>`, fixed node widths, invisible spacing, or changes made solely to equalize nodes. A Mermaid init directive is scoped to its own fenced block; repeat it for each affected diagram when needed.

## Use a consistent conversational shape

Use capsules for ordinary flowchart concepts: `ID(["Label"])`. Their ends are
fully rounded; plain rectangles and subtly rounded boxes do not match this
convention. Express decisions through concise labels and labeled outgoing
alternatives rather than switching flowchart shapes.

Let labels and the renderer determine dimensions: nodes should grow naturally
with their labels until a soft wrapping threshold of about 200px, then wrap.
Use ~13px diagram text for surrounding ~16px Markdown body text. This is a
readability proportion, not an unconditional forced font size. Different nodes
must not be normalized to the same width or height. Avoid excessive padding,
forced equal sizes, dummy nodes and line breaks added only for appearance. Preserve native
notation in sequence, state, class, ER and other diagram types rather than
converting everything into a flowchart.

Markdown renderers can impose their own minimum node width, inner padding and
label-wrapping threshold, which may differ from chat. When an observed preview
makes short capsules look too wide or long labels wrap into unnecessarily tall
nodes, inspect the target renderer and tune local flowchart `minNodeWidth`,
`padding`, or `wrappingWidth` when supported. Use these settings to reduce
renderer-added whitespace or prevent awkward wrapping, not to force equal node
sizes. Keep `minNodeWidth` low (including `0` when supported) so each node can
retain a natural width based on its label; `wrappingWidth` is a line-wrap threshold,
not a fixed width for every node. Aim for `wrappingWidth: 200` and
`minNodeWidth: 0` when supported, and compact `padding` (e.g. 8) only when needed.
If node text looks too large next to the Markdown prose, adjust
`themeVariables.fontSize` to approximately `13px` under Mermaid's `base` theme only when
the target renderer supports it. Recheck the actual Markdown preview after each
change and keep only settings that visibly improve it.

Each fenced Mermaid diagram is configured independently: repeat the verified init settings in every affected block. A block's renderer configuration does not carry over to another block.

When `visual_profile: :conversational` is explicitly selected, this profile governs ordinary flowchart shapes while the parent Mermaid skill preserves semantic fidelity. Preserve truthful domain relations and any
explicit project requirements.

## Use color and emoji lightly

Choose a small set of gentle colors that makes the explanation easier to follow.
Keep repeated concepts consistent and use readable text and restrained borders.
Do not enforce a fixed color-to-concept taxonomy, a minimum color count or a
unique color per node. Preserve an established palette unless restyling is asked
for. For a starting palette, read [Color options](conversational-color-profiles.md)
only when useful.

Add a consistent functional emoji to each **eligible** visible concept label, for example 📚 context,
🧭 intention, 🧠 understanding, ⚙️ process or 📄 artifact. Omit it only where the
user requests plain labels, Mermaid syntax does not permit an emoji, exact text
must remain unchanged, no clear concept symbol fits, or accessibility would be
impaired. Preserve exact identifiers, data and labels; avoid clutter. Labels
and relations must remain intelligible without color or emoji.

Use labeled subgraphs when they clarify actual contexts or responsibilities.
A simple diagram may need none. Keep boundaries quiet; a pale yellow frame is
available when it suits the explanation, but is not mandatory. Do not manufacture
groups or add a different background to each group merely for variety.

## Preserve meaning

Use arrows for the relations actually described. Label alternatives and feedback
when relevant. Use dotted links for provisional relationships only when that
meaning is present; do not imply evidence strength through ordinary chronology
or dependencies. A source is not automatically evidence, a generated artifact
is not verification, and an open question is not an error.

The parent `zoat-visual-mermaid` remains the canonical entry point. Do not impose the rigorous semantic/epistemic taxonomy on a short conversational explanation unless requested.

## Deliver and check

Deliver editable fenced `mermaid` blocks inline in chat or Markdown. Export
images or separate diagram files only when requested or required by the target.
Prefer natural Mermaid layout with little or no explicit configuration. Adjust
spacing only to solve an observed readability problem, not to normalize diagrams.

Check that labels are concise, relations are faithful, and styling helps rather
than competes with the explanation. Render temporarily when useful and tools are
available; report only checks actually performed. Keep validation files outside
the project.

## Example

```mermaid
flowchart TD
    C(["📚 Context"])
    I(["🎯 Intention"])
    U(["🧠 Understanding"])

    C -->|informs| I
    I -->|directs inquiry| U
    U -->|refines| I

    style C fill:#D6EAF8,stroke:#496F91,color:#3E342C
    style I fill:#FFE4A8,stroke:#936600,color:#3E342C
    style U fill:#DDEDC0,stroke:#607C2E,color:#3E342C
```

The example illustrates the style, not a mandatory topology, palette or node count.


## Architecture overviews

Use the same default for architecture overviews, including ZOAT study guides.
Add one functional emoji to each eligible concept label, use capsules for
ordinary flowchart concepts, and group genuine responsibility boundaries.
Keep permissions and tool execution distinct from interpretation and
epistemic assessment. Label conditional or feedback relationships explicitly.
A dotted edge should convey uncertainty only when that is its intended meaning.

The example below is a conceptual view. Its arrows describe relationships and
do not specify a mandatory runtime pipeline. The host supplies authorization
and capabilities separately from the notation.

```mermaid
flowchart TD
    subgraph IOP["IOP responsibilities"]
        I(["🧭 Intention"])
        Q(["🔎 Inquiry"])
        U(["🧠 Understanding"])
        I -->|guides| Q
        Q -->|develops| U
        U -->|refines| Q
    end
    subgraph ASSESS["Epistemic assessment"]
        E(["🔬 Evidence"])
        J(["⚖️ Sufficiency judgment"])
        E -->|supports| J
    end
    subgraph HOST["Host boundary"]
        A(["⚙️ Authorized capabilities"])
        R(["📄 Action receipts"])
        A -->|may produce| R
    end
    U -->|assessed by| J
    U -->|may request action| A
    classDef context fill:#D6EAF8,stroke:#496F91,color:#3E342C
    classDef understanding fill:#DDEDC0,stroke:#607C2E,color:#3E342C
    classDef evidence fill:#E3D1F2,stroke:#8050A1,color:#3E342C
    classDef judgment fill:#FFE4A8,stroke:#936600,color:#3E342C
    class I,Q,A context
    class U understanding
    class E evidence
    class J judgment
```

Use plain labels when the reader explicitly requests omission or when
syntax, exact text, or accessibility requires it. Check the target rendering
when available and report any unverified visual properties.
