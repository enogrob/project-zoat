# Semantic Color Profiles

Color-profile revision **1**, introduced 2026-10-19. **Rich pastel** is the default
for new diagrams; **soft pastel** preserves the original appearance. These are
skill profile names, not Mermaid theme names: do not write `theme: rich` or
`theme: soft`.

## Select and preserve a profile

The rich profile's exact `classDef` values are maintained in the parent
[SKILL.md](../SKILL.md#color--semantic-or-epistemic-status). Use its pale fills,
stronger outlines and explicit dark node text. Rich and soft carry the same
semantic roles:

| Role | Color family | Distinction to preserve |
| --- | --- | --- |
| Context | Blue | Sources, framing and environment |
| Observation | Teal / mint | Observed or reported state |
| Claim | Amber | Assertion requiring support |
| Evidence | Lavender | Support or measurement relevant to a claim |
| Hypothesis | Peach | Provisional interpretation or mechanism |
| Uncertainty | Rose | An incomplete or unresolved question |
| Contradiction | Coral | Incompatible accounts or support |
| Understanding | Sage | Synthesized accepted understanding |
| Projection | Cool neutral | Explicit expression or artifact |
| Orchestration | Periwinkle | Coordination and operational capability |

Use rich consistently for a new related set unless the user or project selects
soft. Preserve existing soft diagrams and immutable exports until a scoped
restyling task is selected. Profile selection changes appearance, not source
facts, topology, approval or epistemic status. A small diagram may legitimately
use only two roles; do not add evidence, contradictions or other categories
merely to obtain more hues.

### Soft pastel: original values

Use these definitions when soft is selected. They preserve the previous literal
palette, including its lighter borders:

```text
classDef context fill:#D9EAF7,stroke:#7AA6C2,color:#3E342C,stroke-width:2px;
classDef observation fill:#DDF3E8,stroke:#78AA91,color:#3E342C,stroke-width:2px;
classDef claim fill:#FFF1BF,stroke:#C8A84E,color:#3E342C,stroke-width:2px;
classDef evidence fill:#E8DDF5,stroke:#A68BC4,color:#3E342C,stroke-width:2px;
classDef hypothesis fill:#F8DFC4,stroke:#C9986D,color:#3E342C,stroke-width:2px;
classDef uncertainty fill:#F6D6DD,stroke:#BF7C89,color:#3E342C,stroke-width:2px;
classDef contradiction fill:#F4CFC8,stroke:#B96B5D,color:#3E342C,stroke-width:2px;
classDef understanding fill:#DCEFD6,stroke:#86A878,color:#3E342C,stroke-width:2px;
classDef projection fill:#ECEBE8,stroke:#9C9992,color:#3E342C,stroke-width:2px;
classDef orchestration fill:#DDE3F4,stroke:#8998C8,color:#3E342C,stroke-width:2px;
```

## Boundaries and viewer backgrounds

Keep one semantic role palette across light and dark viewers; the light/dark
columns below tune surrounding and inherited theme variables, not role meanings
or node fill colors. A Mermaid block cannot reliably detect an arbitrary host
theme, so use documented host-driven theming where available or validate the
static configuration against each required viewer theme.

Let nodes carry the role distinctions. Prefer a quiet neutral group background
and a restrained boundary line; broad saturated group fills can obscure the
nodes and imply a status the whole group does not share. A group color can carry
meaning when that meaning actually belongs to the group.

For a customized Mermaid theme, use `theme: base` and supported `themeVariables`.
Set the intended viewer background and relevant text/edge variables explicitly
rather than relying on all derived defaults. The following are starting values
for known light and dark backgrounds, not universal overrides for an unknown
host:

| Theme variable | Light viewer | Dark viewer |
| --- | --- | --- |
| `background` | `#FFFFFF` | `#111827` |
| `darkMode` | `false` | `true` |
| `textColor` and `titleColor` | `#3E342C` | `#E2E8F0` |
| `primaryTextColor` and `nodeTextColor` (inherited labels) | `#3E342C` | `#E2E8F0` |
| Explicit node `classDef` text (`color`) on pale fills | `#3E342C` | `#3E342C` |
| `lineColor` and `defaultLinkColor` | `#64748B` | `#94A3B8` |
| `edgeLabelBackground` | `#FFFFFF` | `#111827` |
| `clusterBkg` | `#F8FAFC` | `#172033` |
| `clusterBorder` | `#CBD5E1` | `#64748B` |

Flowchart edge labels can inherit `nodeTextColor`; keep inherited labels light
on dark surfaces and override each pale node through its explicit `classDef`
text color. Do not set all inherited text dark to fix pale nodes.

Keep the selected node fills and their explicit dark text together on a dark
page. Light text belongs on dark surfaces, not automatically on every node.
Check the actual renderer: group titles, edge labels, notes and inherited text
can use different variables. A Markdown viewer may override configuration or
use a different Mermaid version. Keep the surrounding explanation complete and
legible when diagram styling is unavailable.

## Apply color through native diagram channels

Use `classDef` and classes where the diagram type supports them. Elsewhere, use
the native theme variables, participant/group styling, notes or other supported
channels whose meaning fits the content. Do not change the diagram type solely
to gain more colors or inject fragile CSS to imitate unsupported per-item roles.

Sequence diagrams commonly share participant appearance through `actorBkg`,
`actorBorder` and `actorTextColor`. A shared blue appearance can be appropriate
for actors of the same role; these variables do not by themselves assign a
different role color to each participant. Use actual actor/context boxes and
supported annotations when they add meaning. Distinguish message direction,
return, activation and timing using the sequence notation's own semantics.
A stick-figure actor can place its text directly on the viewer background,
whereas a rectangular participant has a filled text surface. Check both before
sharing `actorTextColor`; use the appropriate native representation or a theme
that keeps both readable.
Preserve data-series colors when quantitative/categorical meaning is primary.

## Readability checks

Aim for at least **4.5:1** contrast for ordinary text against its actual surface.
For important outlines or connectors carrying necessary information, check at
least **3:1** against adjacent colors. A group boundary used only as supplementary
framing need not be given the same prominence as a meaningful edge. Do not infer
whole-diagram accessibility from node contrast alone.

Before accepting a profile application:

- Check node text, group titles, edge labels, notes, arrows and meaningful borders.
- Compare rich and soft on the same content and geometry when evaluating the
  profile itself; inspect both known light and dark viewer backgrounds.
- Retain labels, shapes and relation wording so color is never the only cue.
- Examine dense/narrow views and distinguishability without asserting universal
  color-vision accessibility from a pastel palette.

The semantic vocabulary remains shared with `zoat-visual-text`; that skill's
original literal palette is unchanged by this Mermaid-only update. When matching
text components and diagrams, select and document the presentation profile
deliberately rather than claiming all installations already use identical hex
values. Historical source fingerprints and rendered artifacts keep their meaning.

## Basis

Profile selection is this skill's presentation convention. Native configuration
guidance follows the official [Mermaid theming documentation](https://mermaid.js.org/config/theming.html).
Contrast targets use the W3C explanations of [text contrast](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)
and [non-text contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html),
inspected on 2026-10-19. These checks do not constitute an accessibility audit or
guarantee how every Markdown host will render the diagram. Use the installed
Mermaid version for actual validation; the skill's deterministic renderer remains
mmdc `12.0.0`.

## Revision 1 validation

On 2026-10-19, matched soft/rich flowcharts were rendered on light and dark
backgrounds with mmdc 12.0.0, alongside native sequence-theme samples. Visual
inspection exposed inherited dark edge labels on the dark flowchart; the
configuration above reflects the correction and the samples were rerendered.
The ten rich node text/fill pairs measured 7.91–9.95:1 contrast; rich outline/fill
pairs measured 3.61–4.28:1. These measurements cover those color pairs, not every
viewer, diagram type or accessibility requirement. The original soft values are
preserved and do not inherit the rich outline contrast results.
