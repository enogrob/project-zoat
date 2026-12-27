---
name: zoat-visual-text
description: >
  Canonical semantic visual standard for text-based explanatory components across
  HOLOFLUX, COSMOS, IOP, FACTORIES, blogs, ebooks, READMEs, technical documentation,
  learning materials, and AI-native publications. Defines how callouts, shoutouts,
  insight blocks, evidence blocks, questions, warnings, examples, references,
  definitions, takeaways, and related textual visual primitives encode meaning.
  Reuses the same Semantic + Epistemic Visual Vocabulary as zoat-visual-mermaid:
  component type encodes editorial/structural role, color encodes semantic or
  epistemic status, emoji identifies the concept, emphasis encodes force or
  importance, and grouping encodes context or perspective.
---

# Visual Zoat Text 

## Purpose

Text-based visual components are a semantic language, not decoration.

The primary goal is to make meaning visible inside prose without breaking the
reading flow or reducing complex distinctions to generic colored boxes.

The canonical model is:

```text
BLOCK TYPE
→ editorial / structural role

COLOR
→ semantic / epistemic status

EMOJI
→ concept identity

EMPHASIS
→ force / importance / state

GROUPING
→ context / perspective / section
```

A component must remain understandable even when color, border styling, or emoji
is ignored.

## Core principles

1. **Semantics first.**
2. **Meaning before decoration.**
3. **Small, stable visual vocabulary.**
4. **Consistent meanings across documents and media.**
5. **Progressive enhancement.**
6. **Readable without CSS or JavaScript.**
7. **Preserve epistemic distinctions.**
8. **Do not turn every paragraph into a callout.**
9. **Publication layer owns presentation; source owns semantics.**
10. **Use the least visually forceful component that communicates the meaning.**

## Scope

This skill applies to text-oriented visual components such as:

- shoutouts;
- callouts;
- insight blocks;
- key ideas;
- context blocks;
- intent blocks;
- observations;
- claims;
- evidence;
- hypotheses;
- unknowns;
- contradictions;
- validation blocks;
- understanding blocks;
- projections;
- warnings;
- examples;
- definitions;
- references;
- quotes;
- takeaways;
- “try this” blocks;
- connections;
- notes;
- checkpoints;
- implementation tips;
- prompts for reflection;
- glossary cards;
- compact comparison blocks.

It does **not** replace `zoat-visual-mermaid`.

Use `zoat-visual-mermaid` when meaning depends primarily on:

- relations;
- flows;
- sequence;
- dependency;
- topology;
- architecture;
- state transitions;
- graph structure;
- chronology best expressed diagrammatically.

Use this skill when meaning can remain primarily textual but benefits from
visual semantic emphasis.

## Semantic fidelity

Every visual text component must represent the actual role of the content.

Do not choose a component because it is visually attractive.

Examples:

```text
Evidence
≠ interesting fact

Warning
≠ important paragraph

Insight
≠ summary

Claim
≠ evidence

Question
≠ uncertainty

Takeaway
≠ understanding
```

A component label must preserve the conceptual distinction present in the source.

## Canonical visual grammar

### Block type = editorial / structural role

The block type answers:

> What kind of communicative act is this?

Recommended structural families:

| Structural role | Preferred component | Typical content |
|---|---|---|
| framing | Context / Background | environment, source framing, provenance |
| orientation | Intent / Goal | objective, direction, purpose |
| observation | Observation | reported or measured state |
| assertion | Claim | statement requiring support |
| support | Evidence | measurement, corroboration, source-backed support |
| provisional explanation | Hypothesis | possible mechanism or explanation |
| unresolved state | Unknown / Open Question | missing information, unresolved inquiry |
| conflict | Contradiction / Tension | incompatible evidence or interpretations |
| synthesis | Understanding / Insight | integrated meaning or accepted synthesis |
| explicit output | Projection / Takeaway | consequence, artifact, explicit conclusion |
| operation | Action / Try This | next step, exercise, practical action |
| caution | Warning | risk, caveat, misuse, failure mode |
| illustration | Example | concrete instance |
| terminology | Definition | term and meaning |
| source orientation | Reference | external or internal source |
| conceptual bridge | Connection | relation to another concept |
| completion | Checkpoint / Result | accepted state, completion criterion |

Do not create one unique component for every concept.

Reuse the same component type whenever the communicative role is the same.

## Semantic + Epistemic Visual Vocabulary

This skill shares the semantic vocabulary of `zoat-visual-mermaid`.

### Color = semantic or epistemic status

Canonical semantic palette:

```text
context        fill #D9EAF7   stroke #7AA6C2
observation    fill #DDF3E8   stroke #78AA91
claim          fill #FFF1BF   stroke #C8A84E
evidence       fill #E8DDF5   stroke #A68BC4
hypothesis     fill #F8DFC4   stroke #C9986D
uncertainty    fill #F6D6DD   stroke #BF7C89
contradiction  fill #F4CFC8   stroke #B96B5D
understanding  fill #DCEFD6   stroke #86A878
projection     fill #ECEBE8   stroke #9C9992
orchestration  fill #DDE3F4   stroke #8998C8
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

Color communicates role, not decoration.

Do not recolor a block merely to create visual variety.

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

Use at most one functional emoji in a component heading unless there is a strong
semantic reason otherwise.

The same concept should keep the same emoji across one document or product family. For ChatGPT responses, apply the same identities to visible text and diagrams while respecting user instructions, plain-text legibility, and the delivery surface. The retired `zoat-visual-chatgpt` behavior is incorporated into the `zoat-visual-mermaid` conversational profile for Mermaid diagrams; it is not a separate skill requirement.

Emoji is functional, not decorative.

Do not add emoji to:

- exact identifiers;
- code;
- commands;
- URLs;
- requirement IDs;
- data values;
- quotations where exact text must be preserved.

### Worked visual-text identity example

Use the same identities in ChatGPT explanations, Markdown callouts, and Mermaid labels. In particular, a projection is an explicit form, an artifact is an actual produced item, and a checkpoint is stored state—not acceptance.

```markdown
> 💬 **Claim:** The output should satisfy the intention.
>
> 🔬 **Evidence:** An inspected file and an actual tool receipt exist.
>
> 📐 **Projection:** A proposed representation of the understanding.
>
> 📄 **Artifact:** The file observed after realization.
>
> ⚖️ **Judgment:** Compare the observed artifact to the intention.
>
> 💾 **Checkpoint:** Record the artifact identity and current state.
>
> ✅ **Accepted result:** Mark only after the required verification.
```

Preserve these distinct states in ChatGPT output; do not replace the accepted-result symbol with a checkpoint symbol or imply that an observed artifact is already accepted.

### Emphasis = force / importance / state

Use visual emphasis conservatively.

Recommended levels:

```text
neutral
→ ordinary explanatory component

accented
→ relevant semantic distinction

strong
→ warning, contradiction, accepted result, explicit decision

critical
→ only for genuine risk, invalid state, or severe warning
```

Do not use maximum emphasis simply because a paragraph is important.

Importance and epistemic status are different dimensions.

### Grouping = context / perspective / section

Group multiple blocks only when they share a real:

- context;
- perspective;
- phase;
- responsibility;
- source;
- inquiry;
- conceptual layer;
- learning objective.

Do not use container-within-container layouts purely for decoration.

## Semantic components

### Context

Use for framing, provenance, environment, assumptions, or surrounding conditions.

Preferred identity:

```text
🌐 CONTEXT
```

Do not use Context as a generic introduction box.

### Intent

Use when stating purpose, direction, desired outcome, or explicit orientation.

Preferred identity:

```text
🎯 INTENT
```

Intent is not the same as a task description.

### Observation

Use for what was seen, measured, reported, or externally observed.

Preferred identity:

```text
👁️ OBSERVATION
```

Observation is not automatically Evidence.

### Claim

Use for an assertion that may require support or validation.

Preferred identity:

```text
💬 CLAIM
```

A claim should not visually imply that it is already accepted.

### Evidence

Use for data, corroboration, source-backed support, measurements, or observations
that actually bear on a claim.

Preferred identity:

```text
🔬 EVIDENCE
```

A source is not evidence merely because it contains a relevant sentence.

### Hypothesis

Use for provisional explanations or mechanisms under inquiry.

Preferred identity:

```text
🧩 HYPOTHESIS
```

Do not render a hypothesis as accepted understanding.

### Unknown

Use for genuine unresolved information.

Preferred identity:

```text
❓ UNKNOWN
```

An unknown is not an error state.

### Open Question

Use when inquiry remains active and can be expressed as a question.

Preferred identity:

```text
❓ OPEN QUESTION
```

An open question may arise from an unknown but is not identical to it.

### Contradiction

Use when support, observations, sources, or interpretations conflict.

Preferred identity:

```text
⚠️ CONTRADICTION
```

A contradiction is not automatically falsification.

### Validation

Use for an experiment, check, verification, or acceptance step.

Preferred identity:

```text
🧪 VALIDATION
```

Operational success is not epistemic acceptance.

### Understanding

Use for synthesized meaning that integrates relevant context, evidence,
constraints, and inquiry.

Preferred identity:

```text
🧠 UNDERSTANDING
```

Do not use Understanding as a visually upgraded Summary.

### Projection

Use when understanding is transformed into an explicit artifact, representation,
decision, specification, or communicated form.

Preferred identity:

```text
📐 PROJECTION
```

### Action

Use for an actual next step or operation.

Preferred identity:

```text
▶️ ACTION
```

### Checkpoint / Accepted Result

Use when a state has actually met defined acceptance conditions.

Preferred identity:

```text
💾 CHECKPOINT
```

Do not use success styling merely because a section is complete.

## Editorial components

Editorial components are useful, but they must not be confused with epistemic roles.

### Key Idea

Use for a concept the reader should retain.

Preferred identity:

```text
💡 KEY IDEA
```

A Key Idea may contain a claim, but does not itself mean the claim is validated.

### Insight

Use for a compact conceptual synthesis that helps the reader see a pattern,
connection, implication, or deeper interpretation.

Preferred identity:

```text
🧠 INSIGHT
```

When the content represents accepted epistemic synthesis, prefer `Understanding`.

### Warning

Use for real risk, caveat, misuse, security concern, data-loss risk, misleading
interpretation, or important constraint.

Preferred identity:

```text
⚠️ WARNING
```

Do not use Warning for ordinary advice.

### Note

Use for secondary information that helps but is not central.

Preferred identity:

```text
📝 NOTE
```

Avoid excessive notes.

### Example

Use for a concrete illustration of a concept.

Preferred identity:

```text
📝 EXAMPLE
```

Examples do not prove a general claim by themselves.

### Definition

Use for explicit terminology.

Preferred identity:

```text
📖 DEFINITION
```

Keep definitions concise.

### Reference

Use to orient the reader toward a source, document, standard, post, section,
book, paper, or repository.

Preferred identity:

```text
📚 REFERENCE
```

A reference is not evidence by default.

### Connection

Use to expose a meaningful relation to another concept, post, system, pattern,
or part of the publication.

Preferred identity:

```text
🔗 CONNECTION
```

### Try This

Use for an exercise, experiment, prompt, implementation suggestion, or practical
reader action.

Preferred identity:

```text
▶️ TRY THIS
```

### Takeaway

Use for the concise explicit point the reader should carry forward.

Preferred identity:

```text
📄 TAKEAWAY
```

A Takeaway summarizes projected meaning. It is not necessarily Understanding.

### Quote

Use only for actual quotations.

Preferred identity:

```text
“ … ”
— Source
```

Do not reformat paraphrases as quotes.

### Related Concept

Use for internal conceptual navigation.

Preferred identity:

```text
🔗 RELATED CONCEPT
```

Prefer direct links when the publication format supports them.

## Epistemic integrity

Whenever text visual components represent knowledge, preserve these distinctions:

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

- a source is not evidence merely because it is authoritative;
- a citation indicates provenance, not correctness;
- evidence may support or challenge a claim;
- evidence is not itself the claim;
- repetition does not convert a claim into understanding;
- an unknown is not a failure state;
- contradiction is not automatically falsification;
- successful execution is not proof of semantic validity;
- retrieval success does not imply correct interpretation;
- summary is not automatically understanding;
- a visually prominent block is not epistemically stronger.

## When to use a visual text component

Create a component only when it materially improves at least one of:

- scanning;
- distinction;
- retention;
- navigation;
- caution;
- conceptual separation;
- epistemic clarity;
- reader action;
- source orientation.

Do not create a component when ordinary prose is clearer.

### Density guideline

Prefer:

- no more than 1 strong callout every few paragraphs;
- one primary semantic role per block;
- short headings;
- concise body text;
- one visual purpose at a time.

If a page becomes a sequence of boxes, the visual hierarchy has failed.

## Composition guidance

Prefer:

- normal prose as the default;
- visual blocks at semantic transitions;
- short block headings;
- 1–3 short paragraphs per block;
- bullets only when they improve scanning;
- consistent internal padding;
- one semantic color per block;
- restrained borders;
- no ornamental shadows required for meaning;
- one functional emoji in the heading where suitable;
- whitespace between adjacent blocks;
- nested components only when the nested relationship is real.

Avoid:

- rainbow pages;
- decorative emoji;
- arbitrary icon changes;
- long essays inside callouts;
- callout inside callout inside callout;
- turning headings into banners without semantic reason;
- using Warning for emphasis;
- using Insight for every interesting sentence;
- using Evidence without actual support;
- using Understanding as a synonym for Summary;
- using color alone to distinguish meaning;
- using block type to imply certainty that the content does not possess.

## Cross-media model

The semantic component is independent of the rendering technology.

Canonical pipeline:

```text
Semantic role
→ component declaration
→ publication adapter
→ visual rendering
```

Example:

```text
Understanding
→ semantic component
→ Jekyll / HTML / EPUB / Markdown adapter
→ rendered block
```

Do not encode publication-specific visual hacks into semantic source unless the
target platform requires it.

## Markdown baseline

Markdown must have a readable fallback.

Generic fallback:

```markdown
> **🧠 Insight**
>
> Understanding emerges from the relation between evidence, context, and inquiry.
```

Evidence:

```markdown
> **🔎 Evidence**
>
> The benchmark shows a measurable change under the observed conditions.
```

Open question:

```markdown
> **❓ Open Question**
>
> What remains unknown after this evidence?
```

Warning:

```markdown
> **⚠️ Warning**
>
> Do not treat successful tool execution as epistemic validation.
```

GitHub-compatible Markdown may use this form when appropriate:

```markdown
> [!NOTE]
> Supporting information.

> [!TIP]
> Practical suggestion.

> [!IMPORTANT]
> Important constraint.

> [!WARNING]
> Significant risk.

> [!CAUTION]
> High-risk consequence.
```

Do not force all semantic components into GitHub's limited native taxonomy.
Use a plain blockquote with explicit semantic heading when the native alert type
would change the meaning.

## Suggested semantic source syntax

When a FACTORY controls preprocessing, prefer a semantic source form such as:

```text
:::context
Source framing or environment.
:::

:::intent
What this section is trying to achieve.
:::

:::evidence
Support for a specific claim.
:::

:::unknown
What remains unresolved.
:::

:::understanding
Synthesized accepted meaning.
:::
```

Alternative compact syntax:

```text
[context]
...
[/context]

[evidence]
...
[/evidence]

[understanding]
...
[/understanding]
```

The exact source syntax is implementation-specific.

The semantic names are canonical.

## HTML semantic rendering

Prefer semantic HTML.

Example:

```html
<aside class="semantic-block semantic-block--understanding"
       data-semantic-role="understanding">
  <header class="semantic-block__title">
    <span aria-hidden="true">🧠</span>
    <span>Understanding</span>
  </header>
  <div class="semantic-block__body">
    <p>Meaning emerges through synthesis, not repetition.</p>
  </div>
</aside>
```

Recommended principles:

- use `aside` for supplementary semantic blocks;
- use `section` when the block is a true document section;
- preserve heading hierarchy;
- do not put critical meaning only in `data-*` attributes;
- emoji may be `aria-hidden` when the adjacent text names the role;
- maintain adequate contrast;
- support keyboard and screen-reader navigation;
- do not require hover for essential meaning.

## CSS guidance

Publication adapters may map the canonical palette to CSS variables.

Example:

```css
:root {
  --semantic-context-bg: #D9EAF7;
  --semantic-context-border: #7AA6C2;

  --semantic-observation-bg: #DDF3E8;
  --semantic-observation-border: #78AA91;

  --semantic-claim-bg: #FFF1BF;
  --semantic-claim-border: #C8A84E;

  --semantic-evidence-bg: #E8DDF5;
  --semantic-evidence-border: #A68BC4;

  --semantic-hypothesis-bg: #F8DFC4;
  --semantic-hypothesis-border: #C9986D;

  --semantic-uncertainty-bg: #F6D6DD;
  --semantic-uncertainty-border: #BF7C89;

  --semantic-contradiction-bg: #F4CFC8;
  --semantic-contradiction-border: #B96B5D;

  --semantic-understanding-bg: #DCEFD6;
  --semantic-understanding-border: #86A878;

  --semantic-projection-bg: #ECEBE8;
  --semantic-projection-border: #9C9992;

  --semantic-orchestration-bg: #DDE3F4;
  --semantic-orchestration-border: #8998C8;
}
```

Example base component:

```css
.semantic-block {
  margin: 1.4rem 0;
  padding: 1rem 1.1rem;
  border: 1px solid;
  border-left-width: 4px;
  border-radius: 0.65rem;
}

.semantic-block__title {
  display: flex;
  align-items: center;
  gap: 0.45rem;
  margin-bottom: 0.55rem;
  font-weight: 700;
}

.semantic-block__body > :first-child {
  margin-top: 0;
}

.semantic-block__body > :last-child {
  margin-bottom: 0;
}
```

Use CSS as presentation.

Do not let CSS invent semantic meaning that is absent from the source.

## Jekyll / FACTORIES guidance

For Jekyll-based FACTORIES, prefer a semantic include or plugin abstraction.

Example source:

```liquid
{% include semantic-block.html
   type="understanding"
   title="Understanding"
   content="Meaning emerges through synthesis, not repetition."
%}
```

Or a Markdown extension transformed during build:

```text
:::understanding
Meaning emerges through synthesis, not repetition.
:::
```

The build layer should map semantic role to:

- canonical emoji;
- canonical palette;
- canonical class;
- accessibility label;
- consistent HTML structure.

Do not copy inline styles into every post.

## README guidance

README files often have limited styling.

Priority order:

1. preserve semantic label;
2. preserve emoji;
3. preserve readable hierarchy;
4. use native GitHub alerts when semantically appropriate;
5. use plain blockquotes otherwise.

Do not sacrifice semantic precision merely to obtain a colored GitHub alert.

## Ebook guidance

In EPUB/PDF/book layouts:

- keep the same semantic roles;
- keep the same functional emoji when supported;
- preserve the canonical color meanings where print/display allows;
- ensure grayscale output remains understandable;
- avoid splitting a short block across pages when possible;
- do not rely on background color alone;
- preserve headings and border cues;
- keep blocks compact enough not to interrupt the reading rhythm.

## Accessibility

A semantic block must remain understandable:

- without color;
- without emoji;
- in grayscale;
- with a screen reader;
- when CSS is missing;
- in narrow layouts.

Required practices:

- role name appears in text;
- color is never the sole signal;
- sufficient contrast;
- semantic heading precedes content;
- emoji is supplemental;
- do not encode meaning only through border style;
- avoid overly dense blocks;
- preserve source reading order.

## Refactor mode

When applying this skill to existing content:

1. read the surrounding section;
2. identify the communicative purpose of the highlighted passage;
3. determine whether a visual component is necessary;
4. classify the content as editorial, semantic, epistemic, operational, or navigational;
5. preserve Source, Observation, Claim, Evidence, Hypothesis, Unknown,
   Contradiction, Understanding, and Projection distinctions where relevant;
6. choose the least forceful component that preserves meaning;
7. apply the canonical semantic color only when useful;
8. add the canonical functional emoji where suitable;
9. keep exact quotes, identifiers, code, commands, and values unchanged;
10. preserve the publication format's accessibility requirements;
11. avoid converting ordinary prose into blocks unnecessarily;
12. inspect the final page, not only the source markup.

Rebuild only when semantic clarity or reading flow requires it.

## Conversion examples

### Plain paragraph → Insight

Before:

```text
The important point is that intent changes the unit of organization.
```

After:

```markdown
> **🧠 Insight**
>
> Intent changes the unit of organization.
```

Use only if this is genuinely a conceptual synthesis.

### Plain paragraph → Evidence

Before:

```text
The benchmark recorded lower latency in all three measured scenarios.
```

After:

```markdown
> **🔎 Evidence**
>
> The benchmark recorded lower latency in all three measured scenarios.
```

Use only when the measurement actually supports a relevant claim.

### Plain paragraph → Warning

Before:

```text
Do not assume a successful API call means the returned information is correct.
```

After:

```markdown
> **⚠️ Warning**
>
> Do not assume a successful API call means the returned information is correct.
```

### Plain paragraph → Unknown

```markdown
> **❓ Unknown**
>
> The available evidence does not yet establish whether the behavior generalizes
> beyond the observed environment.
```

### Plain paragraph → Understanding

```markdown
> **🧠 Understanding**
>
> Retrieval and understanding are separate stages: obtaining a passage does not
> establish that its meaning was extracted correctly.
```

## Component selection guide

Ask these questions in order:

```text
Is this ordinary explanation?
→ keep prose

Is it framing?
→ Context

Is it a purpose or orientation?
→ Intent

Is it something observed?
→ Observation

Is it an assertion needing support?
→ Claim

Does it actually support/challenge a claim?
→ Evidence

Is it a provisional mechanism?
→ Hypothesis

Is something genuinely unresolved?
→ Unknown / Open Question

Is there a conflict?
→ Contradiction

Is this a verification step?
→ Validation

Is this synthesized meaning?
→ Understanding / Insight

Is this an explicit consequence or concise output?
→ Projection / Takeaway

Is it a practical next step?
→ Action / Try This

Is there a real risk?
→ Warning

Is it only illustrating?
→ Example

Is it defining terminology?
→ Definition

Is it pointing elsewhere?
→ Reference / Connection
```

## Relationship to Mermaid

The two standards share semantics but use different visual channels.

```text
MERMAID
shape
color
emoji
edge
subgraph

TEXT VISUALS
block type
color
emoji
emphasis
grouping
```

Canonical correspondence:

| Shared semantic dimension | Mermaid | Text visual |
|---|---|---|
| structural role | node shape / native construct | component type |
| semantic status | node/element color | block color |
| concept identity | emoji in label | emoji in heading |
| relation force | edge style / label | wording, reference, emphasis |
| context | subgraph / grouping | section / grouped components |
| reading order | graph topology | document flow |

Do not force text into Mermaid when prose is clearer.

Do not force relations into prose when a diagram is clearer.

## Document-wide consistency

Across one document or product family:

- same semantic role → same component type;
- same semantic status → same color;
- same concept → same emoji;
- same warning level → same emphasis;
- same terminology → same heading label;
- same conceptual distinction → same visual treatment;
- same publication adapter → same HTML structure.

Consistency means semantic consistency, not identical box sizes.

## Avoid

- decorative shoutouts;
- arbitrary emoji;
- arbitrary colors;
- every paragraph becoming a card;
- callout nesting without semantic need;
- Warning used as “very important”;
- Evidence used for unsupported opinions;
- Insight used for summaries;
- Understanding used for anything merely explanatory;
- Quote used for paraphrase;
- Reference confused with Evidence;
- large blocks that interrupt reading;
- color-only semantics;
- CSS-only labels;
- inaccessible contrast;
- visual components whose headings do not match their content;
- forcing GitHub alert types onto concepts they do not represent;
- using editorial prominence to imply epistemic confidence.

## Quality gate

Before accepting a text visual component, verify:

- Is a visual component actually necessary?
- Is its semantic purpose clear?
- Does the component type match the content?
- Is the role editorial, semantic, or epistemic correctly identified?
- Are Source, Observation, Claim, Evidence, Hypothesis, Unknown,
  Contradiction, Understanding, and Projection kept distinct where relevant?
- Is operational success separate from epistemic acceptance?
- Is the color semantic rather than decorative?
- Is the emoji functional and consistent?
- Would the content still make sense without color?
- Would it still make sense without emoji?
- Is the heading explicit?
- Is the body concise?
- Is the component stronger than necessary?
- Is the surrounding reading flow preserved?
- Is native platform syntax used only when semantically compatible?
- Are exact identifiers, code, commands, URLs, and quotes preserved?
- Is the block accessible?
- Is the same role rendered consistently across the document?
- Has visual density remained under control?

## Guiding principles

> Preserve semantic meaning, not visual novelty.

> Block type expresses what kind of communicative act it is.

> Color expresses semantic or epistemic status.

> Emoji identifies the concept.

> Emphasis expresses force, not truth.

> Grouping expresses context or perspective.

> Ordinary prose remains the default.

> A source is not evidence merely because it is cited.

> A visually stronger block is not epistemically stronger.

> Use the smallest visual vocabulary that makes meaning clearer.

---

## Semantic Visual Thumbnails and Major Arcana (integrated module)

The canonical skill now also supports **Semantic Visual Thumbnails**: compact
image + identifier + name + context + meaningful interpretation. Use this when
a visual identity clarifies a concept, character, scientific model, historical
figure, or narrative milestone. Do not restrict this visual pattern to Tarot.

Supported modes:
- **Inline Thumbnail**: a small image next to contextual explanation.
- **Visual Gallery**: a small responsive collection for meaningful comparison.
- **Symbolic Journey**: numerically indexed narrative stages and a return loop.

For the Developer's AI Journey, use the **22 Major Arcana** strictly as literary
metaphors rather than technical maturity tiers or fortune telling. Preserve
0, I–XXI, including VIII Strength and XI Justice (Rider–Waite–Smith sequence).
The symbolic return is **XXI → 0**; renewed inquiry, not a terminal state.

Read `references/major-arcana.md` and `assets/major-arcana.json` for the complete
mapping; use `examples/arcana-thumbnails.html` and `.css` for a responsive
Jekyll implementation. Featured anchors are 0 The Fool, XII The Hanged Man,
and XXI The World. Do not require 22 large illustrations.

**Art is not bundled**. Only use locally owned, licensed, public-domain-verified,
or newly created art; keep numeric placeholder cards until actual imagery exists.
Keep title, number, interpretation and image alternative text accessible without
CSS, color or JavaScript. Prefer regular prose when thumbnail adds no meaning.
Do not alter Mermaid to simulate thumbnails; Mermaid remains responsible for
relationship structure, not decorative image catalogs.

Usage:

```text
Apply $zoat-visual-text to this post. When imagery clarifies a symbolic
concept, use Semantic Visual Thumbnails. For The Developer's AI Journey show
an ordered Major Arcana index and visually highlight 0, XII, XXI; end XXI → 0.
Keep the engineering analysis primary and don't equate arcs with AI maturity.
```


---

## Collapsible Semantic Journey (integrated pattern)

Use **Collapsible Semantic Journey** for a meaningful ordered collection of narrative paths, when showing every item at once would overwhelm the document. This is an extension of Semantic Visual Thumbnails, not a substitute for prose, chronological diagrams, or epistêmic roles.

- Use native HTML `<details>` with a visible, descriptive `<summary>` for Jekyll. No custom JavaScript required.
- Give each summary a path name, conceptual role and concise order. Hide detailed thumbnails only, never essential claims or warnings.
- Within each expanded panel, retain the **actual image** (authentic/verified licensed artwork when requested), original number, title, alt text, context and destination anchor.
- Preserve the specified sequence, do not silently reorder into numerical order, and do not imply three parallel tracks are consecutive phases.
- Multiple panels must be independently expandable. Do not use the shared HTML `name` attribute unless exclusive expansion is specifically requested.
- Default to **closed** when the expanded content is supplemental; allow a documented optional `open` for editorial previews.
- Provide a meaningful no-image fallback, visible keyboard focus, responsive wrap/grid and reduced-motion friendly styles.
- Native `<details>` must not contain essential navigation inaccessible to readers who leave it closed; keep an outside textual summary or in-page index.
- Avoid Mermaid for thumbnail galleries. Retain Mermaid for genuine flows, structure, and relationships.

**Specific Three Interwoven Paths mapping** (Rider–Waite–Smith numbering, including VIII Strength and XI Justice):

| Path | Semantic dimension | Ordered cards |
|---|---|---|
| Osiris | Transformation | I → IV → VII → X → XIII → XVI → XIX |
| Thoth–Sopdet | Awakening | II → V → VIII → XI → XIV → XVII → XX |
| Horus | Experience | III → VI → IX → XII → XV → XVIII → XXI |

Show **0 — The Fool** outside these paths as their common opening, and **XXI → 0** as the renewed-inquiry loop. These are an editorial interpretation, not universal historical classifications or technological maturity levels. The three paths are interwoven, not successive.

Jekyll implementation: `examples/collapsible-semantic-journey.html`, `.css`, and `references/collapsible-journeys.md`. Use the published authentic-card asset URLs when verified; do not replace genuine card illustrations with lookalike SVGs. Keep source/rights attribution near the gallery or in a linked image-credit section.

Example instruction:

```text
Apply $zoat-visual-text, including Collapsible Semantic Journey.
Render Osiris, Thoth–Sopdet and Horus as three independently expandable
<details> sections, preserving their exact interwoven sequences. Keep
0 outside the paths and XXI → 0 as the closing return. Use authentic
Major Arcana image thumbnails with attribution, responsive layout,
accessible labels, and no JavaScript dependency.
```
