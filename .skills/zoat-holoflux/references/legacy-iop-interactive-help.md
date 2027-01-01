# Historical IOP Help with HOLOFLUX

> Archived 2026-11-25. This snapshot predates the separation of basic IOP `explain` from specialized HOLOFLUX `implicate`/`explicate`. It is not the active base help contract.

# IOP-first ZOAT — Help and Language Overview

**Status:** Skill help content, not a canonical executable command registry. The primary truth source remains the [ZOAT Language Overview](https://github.com/ezoatworks/zoat/blob/main/docs/iop/zoat-language-overview.md) and [living specification](https://github.com/ezoatworks/zoat/blob/main/docs/iop/zoat-lang-iop.md). Only state a documentation version or tool availability when it is actually known.

## ZOAT interactive identity (ZOAT + IOP)

**Interpretation model:** ZOAT is a Ruby-shaped language interpreted by the LLM. The LLM reads its expressions as semantic instructions in context and responds according to their meaning; it does not need a Ruby runtime to understand them. A host still determines whether files, tools, or other capabilities are actually available. Declaring a source does not itself attach or read a file.

On explicit `/zoat enter`, `/zoat help`, or `/zoat overview`, show the same compact English identity:

```text
🟢 ZOAT Interactive
LLM-Native · Ruby-Powered · Intent-Driven
🎯 IOP-First · Grounded in HOLOFLUX
Mode: silent
```

Only the **ZOAT and IOP identity symbols** appear; do not attach icons to HOLOFLUX or Cosmic Cycles. Use `Mode: explanatory` for `silent: false`. An explicit help or overview request always gets a response, even in silent mode. The three-line identity is repeated on explicit help or entry, **not** after every ordinary DSL message. This is visual presentation, not proof of source loading or runtime installation. See [current entry guidance](../../zoat-lang-iop/SKILL.md).

## Recommended help behaviors

**`/zoat enter` / `/zoat enter, silent: true`** — select an experimental conversational frame with minimal unsolicited feedback; the default is silent. **`/zoat enter, silent: false`** requests explanatory feedback. Neither form is a native command registration. Output requests, help, material warnings, ambiguity and authorization questions override silence. See [current entry guidance](../../zoat-lang-iop/SKILL.md). After entering, the user may send questions or Ruby-shaped ZOAT expressions directly; they do not need to prefix every message with `help`. Use `help` again when they want help content. This is conversational continuity, not durable session state.


**`/zoat help` / `help :zoat`** — respond with a concise introduction to IOP-first ZOAT, experimental status, important semantic responsibilities, and short examples; offer overview or conversion if helpful. No claim of native slash-command installation.

**`/zoat overview`** — describe the architecture, the semantic/epistemic versus operational boundary, typical life of an inquiry, candidate Ruby-shaped forms and current limitations. For a conceptual map, use conversational Mermaid when beneficial.

**`/zoat help intention` / `help :intention`** — explain intention as direction for inquiry or authorized operational realization, distinct from a preselected plan, action or answer.

**`/zoat examples`** — offer minimal, intermediate and advanced self-contained *interactive* sequences. Advise the learner to send one expression at a time in a conversation, inspect qualified responses and preserve unknowns.

**`/zoat from-prompt: ...`** — treat the text after the prefix as a prompt to interpret, not as an authorized execution order; follow [current prompt translation guidance](../../zoat-lang-iop/iop-language-assistance.zoat).

**`/zoat convert skill|workflow|agent`** — request/proceed using the actual source artifact; do not invent an external asset. Follow [current asset conversion guidance](../../zoat-lang-iop/iop-language-assistance.zoat).

These slash and `help` examples are **conversational interface proposals**, not formally registered commands or frozen ZOAT grammar. If documentation cannot be accessed, say that examples are based on available context rather than pretending the newest spec was loaded.

### Express intention as Ruby-shaped ZOAT

When asked how to express an intention, let the LLM form a readable Ruby-shaped expression from the intention and context. The LLM interprets that expression as a semantic instruction; Ruby execution is not required. Keep any proposed expression clearly distinct from registered syntax, and do not supply a fixed vocabulary item when the user is asking how the LLM would express the intention.

## Complete interactive help index — use for `/zoat help`

This is the **current IOP-first candidate language help**, aligned to the [current IOP skill guidance](../../zoat-lang-iop/SKILL.md) where compatible, and the [HOLOFLUX canonical source](../holoflux.zoat). It is a Markdown help specification for an LLM, **not** an executable registry or complete formally accepted parser grammar.

### Interactive Help Layout — default three-section view

For plain `help`, `/help`, `/zoat help`, and `help :commands` in an interactive session, show a consistent three-section Markdown help response after the compact identity header (if applicable). Labels may be localized to the user's language.

**1. Current Session — dynamic, read-only snapshot**

Display only **recoverable context**. Use a small table covering: active intention (explicit or marked *inferred*), current `:understanding` subject, revision (`U0`, `U1`, etc. **only if actually tracked in the conversational record**), last inquiry, source/evidence availability, sufficiency status, and named order status when it matters. Optional last representation (`as: :zoat`, etc.) is *not* itself an inquiry. If any field is unavailable, report `unknown` / `not assessed` / `not constituted` **only when substantiated**; do not infer absence from missing records. Do not invent durable state, file access, checkpoint IDs or implicit migrations. No intention/understanding present: display a short “no identifiable active subject” line, not a fictitious U0. Multiple possible active subjects: clarify or explicitly mark uncertainty.

**2. Commands & Expressions — stable documented catalog**

Show a compact categorized table of session, intention, inquiry, evidence, understanding, sufficiency, sources, output, named orders, optional HOLOFLUX, consolidation and help. Use actual documented semantic forms (`intention "…"`, `inquire :topic`, `understand :topic`, `assess :understanding, for: :sufficiency`, `explicate :understanding, as: :zoat`, `implicate :topic`, `@topic.show`, `with :holoflux do ... end`, `help :isolation`). Distinguish established semantic commitments from **conversational candidates** and **legacy compatibility**. A user's `inquiry :topic` may be interpreted contextually; this does not turn it into a formally adopted alias/parser keyword. Keep examples readable with `ruby` fences.

**3. Contextual Help — discoverable topic index**

List how to explore `help :semantics`, `help :isolation`, `help :understanding`, `help :inquiry`, `help :orders`, `help :holoflux`, `help :vocabulary`, `help :guardrails`, `help :harness`, `help :authority`, `help :syntax`, `help :examples`, `help :output`. End with **one short Ruby-fenced example**, optionally using the current subject if supported by session context. A dynamic session example never becomes an assertion of executed code.

**Invariant:** all three sections are **read-only** under [Help Isolation](#help-isolation--universal-read-only-contract). The response may add conversation text but must not change active intention, `:understanding`, evidence, corrections, sufficiency, or named orders. The display contract applies in `silent: true` and `silent: false`. A topic-scoped `help :isolation` may respond narrowly rather than repeating all three sections.

### How to answer help

- `/zoat help`, `help`, `help :commands`: show the compact ZOAT identity, a *complete category index*, the most useful commands per category, **one minimal Ruby-fenced example**, and how to request detail. Do not just show the six-row legacy short help table.
- `help :syntax`, `/zoat help syntax`: group candidate language forms by purpose, explain `symbol`, `@named_order`, optional Ruby-style keyword arguments and blocks; show two short `ruby` fences.
- `help :examples`, `/zoat examples`: show beginner, intermediate and advanced examples **each in `ruby` fences**; warn they are instructions to interpret, not a transcript of executed actions.
- `help :isolation`, `help :interactive`, `help :orders`, `help :inquiry`, `help :holoflux`, `help :understanding`, `help :reflection`, `help :consolidation`, `help :sources`, `help :vocabulary`, `help :guardrails`, `help :harness`, `help :authority`, `help :output`, `help :compatibility`: focus on that topic, status, example and boundary. `/zoat help <topic>` is a conversational alias.
- When the intent is an actual code example or language documentation, **return readable Markdown and fenced `ruby`** even in silent mode; this is requested output, not unsolicited narration. Translate headings, explanations, code comments and illustrative intention strings to the conversation language; preserve DSL keywords, identifiers and source names.
- The banner's ZOAT and IOP identity symbols are editorial conventions. Never add decoration to code. A topic help may omit the banner if not explicitly entered via `/zoat help` or `/zoat overview`.

### Command categories and supported interpretations

| Category | Examples | What it means | Status |
| --- | --- | --- | --- |
| Session | `/zoat enter`, `/zoat enter, silent: true/false`, `exit` | Conversational presentation, no automatic running or loading | Current candidate; `exit` legacy compatibility |
| Discovery/help | `/zoat help`, `help :commands`, `help :syntax`, `help :examples`, `help :isolation`, `/zoat overview` | Read-only contextual Markdown help; `help :isolation` explains the universal non-mutation rule | Current candidate |
| IOP intention | `intention "..."`, `inquire :topic` | Orient inquiry; selecting a topic is not an external action | Current IOP |
| Evidence | `hypothesize "..."`, `observe "...", source: :s`, `correct :claim, to: "..."` | Track uncertainty, source status and correction lineage | Current IOP |
| Understanding | `understand :topic`, `deep_understand :topic`, `reflect :provenance`, `assess :understanding, for: :sufficiency` | Evolve and assess intention-relative knowledge | Current/candidate expressions |
| Named orders | `implicate :ruby`, `@ruby.show`, `@ruby.understand`, `@ruby.reflect` | Constitute or inspect one order; **no movement on `implicate`** | Consolidated candidate |
| Steps | `@ruby.steps`, `@ruby.step(1)`, `@ruby.step(:emergence)` | Catalog read or single `inquire` dimension | Consolidated candidate |
| HOLOFLUX | `with :holoflux do ... end`, `inquire @ruby, using: :holoflux`, `@ruby.holoflux` | Direct context evolution; explicit named-order inquiry; read-only named-order inspection | Consolidated candidate |
| Renewal | `with :holoflux do; inquire :subject, until: :sufficient; end` | Bounded intent-guided path selection with guarded renewal | Consolidated candidate |
| Checkpoint/output | `@ruby.consolidate`, `explicate :understanding, as: :checkpoint`, `@ruby.explicate(as: :explanation)` | Explicit checkpoint vs qualified representation; neither saves a file by itself | Candidate |
| Sources/skills | `source :name, file: "..."`, `apply_skill :"zoat-holoflux"` | Declare/request optional guidance; host must actually supply it | Candidate, host-dependent |
| Conversion | `/zoat from-prompt: ...`, `/zoat convert skill|workflow|agent` | Draft IOP/ZOAT representations from accessible input | Optional skill assistance |
| Contextual vocabulary | `help :vocabulary`, `help :guardrails`, `help :harness`, `help :authority` | Read-only view of source-derived terms and relations; does not adopt fixed grammar | Candidate help, context-dependent |
| Legacy | `/zoat enter @ruby`, `show :sources`, `show :diff`, `reflection :whole`, `run`, `use :cosmic_cycles` | Explain previous conventions without claiming current adoption or execution | Historical/conditional |

### Contextual vocabulary help — discovered IOP expression

`help :vocabulary` presents a read-only glossary of semantic vocabulary actually recoverable from the active source, inquiry or ZOAT representation. It is **discovered vocabulary**, not a universal method registry.

When available, show a compact table with:

| Field | Meaning |
| --- | --- |
| Term/expression | The natural or Ruby-shaped form actually used |
| Meaning | Intention-relative meaning in this context |
| Source | Prompt, asset, accessible specification or explicit user definition |
| Relation/scope | What it qualifies, protects, evaluates or authorizes |
| Status | Documented IOP, source-derived, candidate, legacy, ambiguous or unresolved |

Include guardrail, harness and authority-boundary relations when they are present:

- `help :guardrails`: what must hold, must not occur, remain unchanged or be evidenced.
- `help :harness`: how an inquiry, workflow or evaluation is exercised, isolated, observed and assessed.
- `help :authority`: tools, permissions, side effects and the boundary between representation and host realization.

Use the vocabulary selected by the source and domain; do not require generic terms such as `guardrails`, `evaluation` or `authority` inside every ZOAT expression. Show how the discovered expressions carry those relations. If no active representation or source vocabulary can be recovered, report that plainly instead of synthesizing a glossary.

Help Isolation is absolute: displaying vocabulary does not add a term to canonical ZOAT, mutate the active understanding, adopt a guardrail, run a harness or grant authority.

**Authority:** HOLOFLUX inquiry numbers 0–22, names, movement definitions and routes come from `zoat-holoflux/holoflux.zoat` only. The underlying `inquire` is the investigation operation. `:unknown` is an epistemic condition and not a numbered inquiry. `@ruby.step(1)` and `@ruby.step(:emergence)` resolve to the same investigation. The `:whole` and `:complete` selectors are aliases for the existing complete path; they do not imply both run.

### Core syntax — minimal IOP inquiry

```ruby
intention "Understand how Ruby resolves methods"
inquire :ancestor_chain
hypothesize "prepend may change lookup priority", id: :H1
observe "An example of the ancestor chain", source: :ruby_docs, status: :unverified
reflect :provenance
assess :understanding, for: :sufficiency
```

An example observation is **not** verified evidence merely because it has a `source:` field. `correct` revises an earlier claim while preserving its history. Intention and context precede a justified representation or any authorized operational action.

### Interactive orders — no implicit HOLOFLUX movement

```ruby
/zoat enter, silent: true
understand :ruby
implicate :ruby                     # Create/refresh @ruby; run NO inquiries.
@ruby.show                          # Read-only snapshot.
@ruby.holoflux                      # Inspect accessible HOLOFLUX semantics.
@ruby.steps                         # List numbered investigations.
@ruby.step(1)                       # One inquiry, same as :emergence.
@ruby.step(:distinction)            # Another single inquiry, if requested.
```

Resolve `@ruby` only when an order is actually present in accessible context. If absent, ambiguous, or restored without sources, say so; never invent a stored order or import a file implicitly. Use `@ruby.show` to report supported understanding, evidence, corrections, unknowns and actual deltas (including *no change*).

### Context and named-order HOLOFLUX inquiry

The normal direct interface evolves the active context and does not require an Implicated Order:

```ruby
understand :ruby

with :holoflux do
  inquire :ruby
end
```

HOLOFLUX chooses and justifies the relevant v1.9 path from the intention, current understanding, evidence and material gaps. Preserve supported meaning, provenance, unknowns and corrections between interactions. A repeated inquiry may produce a supported delta or no change; repetition alone does not prove evolution. The block scopes only its contained inquiries; keep `understand` before it and the post-inquiry `assess` plus any qualified `explicate` after it.

Every path begins semantically at `0 — Openmind`. Ordinary responses may leave that checkpoint implicit. Conformance, diagnostic, comparison, audit and explicit process-trace outputs must show Openmind, selected path and rationale, actual inquiry coverage, `22 — Coherence`, the later sufficiency assessment, and the stop or renewal reason. A missing required trace entry means the application is not verifiable; it is not proof of a missing hidden reasoning step.

For exactly one direct-context inquiry, the tested experimental shorthand is:

```ruby
inquire :ruby, with: :holoflux
```

It has the same limited meaning as a block containing only `inquire :ruby`. Keep `understand`, the later `assess` and any qualified `explicate` outside its scope. Prefer the block for multiple inquiries or explicit visual grouping. A 2026-11-22 matched conversational pilot found no material semantic difference in one fixed eBook case; cross-model repeatability and runtime behavior remain unvalidated.

To request one movement explicitly for diagnosis, experiment or teaching, use a recorded override inside the complete path:

```ruby
with :holoflux do
  inquire :ruby, path: :complete, scope: :folding
end

with :holoflux do
  inquire :ruby, path: :complete, scope: :unfolding
end
```

`scope: :folding` gathers and relates implicit meaning; `scope: :unfolding` exposes and challenges qualified relations. A partial scope does not complete the path, establish sufficiency or credit skipped inquiries. Omit `path:` and `scope:` for normal intention-guided selection.

A named order remains optional:

```ruby
understand :ruby
implicate :ruby

inquire @ruby, using: :holoflux

@ruby.show
```

`implicate :ruby` creates `@ruby`; it does not run HOLOFLUX. The direct-context `with :holoflux` block must not target `@ruby`; named-order inquiry uses `inquire @ruby, using: :holoflux`. `@ruby.holoflux`, `@ruby.steps` and `@ruby.step(:emergence)` remain optional read-only or focused adapters derived from an actually available canonical source. They must report an unavailable source/version rather than invent definitions.

For bounded renewal:

```ruby
with :holoflux do
  inquire :ruby, until: :sufficient
end
```

Renew only when insufficiency and a concrete material investigable gap both hold. Stop on no progress, inaccessible evidence, missing capability, safety/resource limits or required user review. Record the selected path, inquiry coverage, evidence, deltas and termination reason.

The former `@order.holoflux(:implicate|:explicate|:whole|:complete)` forms are historical compatibility proposals. Folding and unfolding are scopes inside `path: :complete`; do not present the old selectors as the current interface.

### Checkpoints, qualified explication and representation

```ruby
@ruby.reflect                      # Read-only review, where supported.
assess :understanding, for: :sufficiency
explicate :understanding, as: :checkpoint
@ruby.consolidate                  # Only after an explicit user decision.
```

`explicate` requests a qualified manifestation, possibly an explanatory Markdown document or a ZOAT representation. A checkpoint representation is **not proof** of durable state. `@ruby.consolidate` requests semantic checkpointing, **not** a host write. If content must be saved, require an explicit destination, authorization, real host capability and a verified receipt; do not treat `@ruby.save` as a guaranteed function.

### File output — conversational explication

When the current understanding is requested **as a downloadable file**, help may show:

```ruby
explicate :understanding, as: :file
```

The contextual shorthand `understanding as: :file`, or a plain-language request such as “save the current understanding to a downloadable file”, may carry the same intention. The explicit `explicate` form better distinguishes a requested manifestation from investigation or revision; **neither form is a new reserved word or parser guarantee**.

The LLM should preserve the current understanding, provenance, uncertainty and sufficiency qualifications in the resulting content. It may choose Markdown by default when no format is specified, or accept a contextual format such as `format: :markdown`. **Only claim file creation or offer a download link when the host actually created the file.** Saving to GitHub, Drive or another external destination is a separate action requiring the relevant tools and permissions. Reading this help does not itself explicate, create, upload or persist anything; **Help Isolation** remains intact.

### Source and skill composition

```ruby
source :project_skills,
  uri: "https://github.com/enogrob/project-skills",
  path: "skills"

apply_skill :"zoat-holoflux",
  from: :project_skills,
  path: "zoat-holoflux/SKILL.md"

intention "Explain the key concepts of a book"
understand :ebook

with :holoflux do
  inquire :ebook
end

assess :understanding, for: :sufficiency
explicate :understanding, as: :explanation
```

This only **declares requested guidance**; the host must resolve the skill, semantic `.zoat` source and book contents. File declarations are not evidence of having read anything. `with :holoflux` is a proposed lexical interpretation scope, not a global replacement of IOP semantics.

### Compatibility help — avoid silent aliasing

The older `zoat-lang` help documents `/zoat enter @order.zoat`, `show :original`, `show :diff`, `show :sources`, `show :skills`, `show :implicated`, `reflection :whole`, `run`, `order :x, from: :implicated` and `use :cosmic_cycles`. They may be **described** when requested, but each is conditional on actual source/order availability and may remain unadopted in IOP-first. Do **not** equate `run :implicate` with `@ruby.holoflux(:implicate)`, or historical `implicated :ruby` with the current preferred `implicate :ruby`, without an explicit documented compatibility contract. Report unsupported control surfaces and unknown sources instead of pretending the host ran them.

### Help delivery checks

1. No order: `/zoat help` still works; no invented `@ruby`.
2. Known order: contextual help shows the accessible order and next examples without running them.
3. `/zoat help holoflux` explains direct lexical scope, optional named-order use, v1.9 paths, 0–22 and the sufficiency gate; it does not invoke them.
4. `/zoat help examples` uses Markdown and **multiple fenced `ruby` examples** at different levels.
5. `silent: true` suppresses unsolicited chatter, but **never** suppresses requested help, examples, assessments, or material limitations.
6. Source missing: label descriptions **unverified/not loaded**; do not claim implementation.
7. Legacy help asks for `run` or `show :diff`: clearly label their historical/host-dependent status.
8. A help call itself performs no inquiry, movement, consolidation, external action or storage.

## Help Isolation — universal read-only contract

**Every help consultation is semantically read-only**, including `help`, `help :topic`, `help :semantics, depth: :deep`, and any `/zoat help ...` variant. Help may provide explanations, examples, speculative interpretations and possible next inquiry questions; it must **not mutate** the active intention, the dynamically referenced current `:understanding`, named `@orders`, accepted evidence, corrections, inquiry histories, sufficiency judgments or checkpoints. It must not constitute an order or silently invoke inquiry/HOLOFLUX movement or any external tool action.

Distinguish **conversation context growth** (the help request and answer appear in history) from **epistemic state evolution** (a separately justified change in the current IOP understanding). Newly noticed contradictions are labeled as unresolved candidates and require separate intentional inquiry/revision before becoming accepted. The contract is an LLM interpretation rule, **not** a verified isolation guarantee enforced by an executable runtime.

### Dedicated help entry

`help :isolation`, `help :help_isolation`, or `/zoat help isolation`: explain the principle, distinguish context from understanding, provide a short example in a `ruby` fence, and offer an inspection-based verification scenario. It should always return help even when the interactive presentation is silent.

```ruby
intention "Understand Ruby method_missing"
understand :method_missing

explicate :understanding, as: :zoat  # observe current understanding (U)
help :semantics, depth: :deep         # interprets principles, does not revise U
help :isolation                       # explains the read-only contract
explicate :understanding, as: :zoat  # should represent the same U, subject to fidelity
```

**Test criterion:** compare semantic content before and after help: intention, accepted claims, evidence/provenance, corrections, unknowns, current qualified revision and sufficiency status must remain equivalent. Different wording, formatting or ordering alone is **not** a state mutation. If the LLM cannot reliably recover the prior state, report the limit rather than claiming a verified pass or fabricating checkpoint identifiers. A follow-up `inquire :topic` is separately requested and may advance understanding when justified.

## Semantic help — investigating IOP with the LLM

**Single entry point:** `help :semantics`. Also interpret `/zoat help semantics` as the same conversational request. For more detail use `help :semantics, depth: :deep`. These are candidate help conventions, **not** native slash commands, executable Ruby, a formal semantic proof, or an IOP language operator.

### Default output format

Return in Markdown, in the conversation language:

1. **Provisional one-sentence meaning** of IOP: intention orients a revisable inquiry in which qualified understanding develops and may guide a purpose-appropriate realization. Do not present this candidate sentence as a universally established definition.
2. **Concepts and relations**: intention (what matters/why), inquiry (open investigation), evolving understanding (integrated supported relations and unknowns), sufficiency (relative to intention, evidence and limits), realization (qualified manifestation, if actually requested/authorized), revision (new evidence/contradiction). Context is investigated and shaped by intention; it is not limited to prompt assembly.
3. **Grounding labels**: separate direct wording/commitments found in the current accessible IOP documents from new LLM interpretations. A proposed relation must remain a proposal; unsupported claims stay unknown.
4. **One or two genuine open questions or counterexamples**, with a next discriminating inquiry. Do not fabricate consensus, references, measurements, tool executions or benchmark results.
5. **Only if useful**, a short `ruby` fenced expression showing how an inquiry *could* be represented; never let that code define the paradigm.

### Deep output format

For `help :semantics, depth: :deep`, investigate **rather than simply expand a static glossary**. Specifically explore:
- What are necessary and sufficient conditions to recognize a process as IOP, and which conditions remain unsettled?
- Does `inquire` name a separate procedure or characterize how understanding continuously changes? Can the same meaning be expressed without that verb?
- Can an intention be epistemic (understanding only), operational (authorized action) or mixed, without assuming realization is always necessary?
- What is the difference between *having a coherent explanation* and *being adequately justified for this intention*?
- How do context, evidence, provenance, contradictions, corrections, and changing intention affect the evolving understanding?
- What counterexamples distinguish IOP from merely using a prompt with a goal, ordinary context engineering, and a predetermined workflow?
- Which invariants are documented, which are inferred, and what evidence would challenge each hypothesis?

Finish with a compact **qualified semantic model** and an **open-questions ledger**; show a `mermaid` flowchart only if it clarifies the model, and label it interpretive rather than an executable loop.

### Example response fragment

**Candidate semantic reading:** IOP is concerned with how intention gives direction to inquiry, while understanding is continuously revised until it is sufficient for the intention's intended kind of outcome.

| Concept | Interpretation | What remains to test |
| --- | --- | --- |
| Intention | Orienting purpose, not an executable plan | How changing intention changes sufficiency |
| Inquiry | The investigative movement that can revise understanding | Whether it needs an independent syntax |
| Understanding | Qualified, evolving synthesis | How unsupported claims are represented |
| Sufficiency | Purpose-relative adequacy, not omniscience | Criteria for stopping without false certainty |
| Realization | Possible qualified output or authorized action | When an epistemic inquiry should simply stop |

A **possible representation**, not a definition:

```ruby
intention "Understand Jiddu Krishnamurti's biography"
understand :jiddu_krishnamurti_biography
inquire :childhood
assess :understanding, for: :sufficiency
# Output is requested only if the intention calls for it and it is qualified.
```

**Epistemic safeguards:** this help is read-only; it does not constitute an order, perform HOLOFLUX movements, modify the current conversation's understanding state, or persist results. Respond even in `silent: true` because help was requested. If live spec content is inaccessible, explicitly qualify the answer as based on currently available references rather than calling it verified source truth. The `depth: :deep` branch can report insufficiency, uncertainties and next questions.

## Meaning of `:understanding` in IOP help

**`:understanding` means the current understanding** for the active intention, resolved dynamically from available qualified inquiry context; it does not itself initiate inquiry. For example:

```ruby
explicate :understanding, as: :zoat
```

This asks the LLM to *express* the current understanding in ZOAT, not revise it or assert that a real checkpoint exists. `@understanding` instead refers to an explicitly constituted **named Implicated Order**, when one exists. The two are not automatic aliases. The interaction may expand conversational context without changing the epistemic understanding. If a representation exposes an apparent contradiction, report it as a candidate for separate investigation rather than quietly updating the source.

## Suggested short help message (English; localize explanatory text to user's language)

**ZOAT — IOP-first, LLM-interpreted Ruby-shaped language (experimental).**

| Topic | Candidate examples | Semantics |
| --- | --- | --- |
| Orientation | `intention "..."`, `inquire :topic` | Direct an epistemic inquiry |
| Exploration | `hypothesize "..."`, `observe "...", source: ...` | Keep hypothesis distinct from report/evidence |
| Revision | `correct :O2, to: "..."`, `reflect :provenance` | Preserve lineage; reassess affected support |
| Understanding | `understand :topic`, `assess :understanding, for: :sufficiency` | Request development and judgment, not guaranteed completion |
| Representation | `explicate :understanding, as: :checkpoint` | Render a checkpoint; never imply it was saved |
| Assistance | `/zoat enter, silent: true`, `/zoat overview`, `/zoat from-prompt: ...` | Optional interactive presentation, help and draft translation conventions |

**Minimal interactive start:**

```ruby
intention "Understand Ruby method lookup"
inquire :ancestor_chain
```

**Unknowns and guarantees:** These are expressive candidates, not registered Ruby methods. No Ruby execution, tool access, persistent state or verified model equivalence is implied.

## Overview model

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontSize":"13px"},"flowchart":{"minNodeWidth":0,"wrappingWidth":200,"padding":8}}}%%
flowchart TD
    I(["Intent"])
    Q(["Inquiry"])
    U(["Qualified understanding"])
    R(["Revision"])
    E(["Explication"])
    I -->|orients| Q
    Q -->|develops| U
    U -->|may revise| I
    U -->|is reconsidered by| R
    R --> U
    U -->|when requested| E
```

This is a **conceptual relationship**, not prescribed sequencing or execution.

## Progressive examples to provide interactively

**Beginner**
```ruby
intention "Understand Rails background jobs"
```
Follow with `inquire :retry_behavior` in a separate message.

**Intermediate**
```ruby
hypothesize "Retries increased queue latency", id: :H1
```
Follow with `observe "Queue latency rose", source: :incident_report, status: :unverified`.

**Advanced**
```ruby
correct :O2, to: "Search p95 elevated before deployment",
  reason: :endpoint_label_error,
  source: :correction_v2
```
Follow with an assessment of hypotheses dependent on the superseded O2. Label missing original O2 source/history unknown when not supplied.

## Help integrity rules

- Explain the difference between candidate syntax, an actually installed interface, and source-proven capabilities.
- An unsupported command should be classified as undocumented/candidate, not fabricated as implemented.
- Visual identity must not suggest compliance or evidence where none exists.
- If a user requests `help :agent`, describe *semantic conversion of an agent specification* rather than claiming a built-in agent runtime.
- Keep the answer concise by default; expand examples only on request.

