# ZOAT IOP-First — Interactive Mode and Presentation

**Status:** Candidate language assistance; not executable Ruby, native slash commands, an installed runtime, a registered command handler or automatically persisted state.

## ZOAT and IOP entry presentation

For an explicit `/zoat enter`, show this compact presentation **once**:

```text
🟢 ZOAT Interactive
LLM-Native · Ruby-Powered · Intent-Driven
🎯 IOP-First · Grounded in HOLOFLUX
Mode: silent
```

**Identity convention:** Use **🟢 beside ZOAT and 🎯 beside IOP-First**. The IOP symbol identifies the IOP-First orientation; `Grounded in HOLOFLUX` remains descriptive without an additional icon. Do not add icons for HOLOFLUX or Cosmic Cycles; do not put icon characters inside DSL expressions, identifiers, or source values. The footer is a presentation state, not evidence of a loaded implementation.

For `/zoat enter, silent: false`, the final line is `Mode: explanatory`. The banner is **not** a claim that a host installed or loaded a command, skill, interpreter or source file.

## Commands as interpreted conversational conventions

| Input | Intended interpretation |
| --- | --- |
| `/zoat enter` | Request interactive conversation; default `silent: true` |
| `/zoat enter, silent: true` | Explicitly select minimal unsolicited feedback |
| `/zoat enter, silent: false` | Enable explanatory unsolicited feedback |
| `/zoat help` | Show identity banner and requested assistance regardless of silence |
| `/zoat overview` | Show identity banner and requested language overview regardless of silence |
| `intention "..." ` | Begin or refine intent even without entry command |
| `explicate :understanding, as: :checkpoint` | Return the requested representation; not a saved artifact |

These are **illustrative interpreted inputs**, not registered native commands or promises that all LLMs will behave the same way.

## Help dispatch and Markdown examples (IOP-first consolidation, 2026-11-08)

**Priority:** IOP-first [help-and-overview.md](help-and-overview.md) supersedes the legacy skill's sparse/older help menus when they conflict; consult `zoat-lang/SKILL.md` for compatibility terminology, not to reactivate old command semantics automatically.

| Conversational input | Required response |
| --- | --- |
| `/zoat help`, `help`, `help :commands` | Full navigable command-category index in Markdown, plus a small `ruby` fence |
| `help :syntax`, `/zoat help syntax` | Ruby-shaped expression forms, keyword arguments, `@order` addressing; two code examples |
| `help :examples`, `/zoat examples` | Beginner, intermediate and advanced `ruby` fenced examples with distinctions |
| `help :holoflux` / `/zoat help holoflux` | Direct inquiry scope with `with :holoflux`, optional named order, v1.9 automatic paths, explicit `path: :complete, scope: :folding|:unfolding`, Openmind trace rules and bounded stop |
| `help :orders`, `help :understanding`, `help :reflection`, `help :sources`, `help :compatibility` | Focused command descriptions, real availability and one example |
| `/zoat enter` | Show banner once, set presentation mode only; no order/movement run |
| `implicate :ruby` | Constitute/refresh the named order; **no** HOLOFLUX movement |
| `with :holoflux do; inquire :subject, until: :sufficient; end` | Request bounded semantic exploration without requiring a named order |

Use **actual Markdown tables and fenced `ruby` code blocks** when showing help. Even in silent mode, fulfill explicit help requests. Do not invent a running parser, source loader, task scheduler or durable state. Before showing live-looking `@ruby.show` results, distinguish what can actually be recovered in the conversation from a purely illustrative rendering.

**Example help output fragment** (the header should be added only as directed above):

```ruby
intention "Understand Ruby method lookup"

understand :method_lookup

with :holoflux do
  inquire :method_lookup, until: :sufficient
end

assess :understanding, for: :method_lookup

# Explicit diagnostic movement, without a named order:
with :holoflux do
  inquire :method_lookup, path: :complete, scope: :folding
end

# Optional named continuity:
implicate :ruby
inquire @ruby, using: :holoflux
@ruby.show
```

No command in this example is executed merely by displaying it; user may submit each expression separately for semantic interpretation.

### Interactive Help Layout — default view

On plain `help`, `/help`, `/zoat help`, or `help :commands`, use these **three headings in order**: **Current Session**, **Commands & Expressions**, **Contextual Help**. The session section is an observational snapshot of active intention, current understanding/revision, last inquiry, sources, sufficiency and any relevant named order (with `unknown` when not recoverable); the command and contextual help sections follow the documented guide. Include one small `ruby` fenced example.

This behavior applies equally when `silent: true`; silence suppresses unsolicited exposition, not requested help. Other `help :topic` requests can be topic-focused. **Never** synthesize a session state solely to populate fields. The layout does not imply a running parser, tools, a persistence layer or a registered command system. See [help-and-overview.md](help-and-overview.md#interactive-help-layout--default-three-section-view). This view obeys [Help Isolation](help-and-overview.md#help-isolation--universal-read-only-contract): inspecting current state does not update it.

### IOP semantics help — explicit request, not a state transition

| Input | Interpretation |
| --- | --- |
| `help :semantics` / `/zoat help semantics` | Read-only Markdown explanation and provisional investigation of IOP's semantic foundations |
| `help :semantics, depth: :deep` | Deeper LLM-led semantic inquiry: counterexamples, necessary/sufficient criteria, open questions |
| `help :syntax` | Forms expressing the paradigm; **not** a substitute for the paradigm's semantics |

The request does **not** run `@order.inquiry`, `@order.holoflux` or `implicate`; no current order is needed. Even in silent mode, display the explicitly requested semantic help. If the user subsequently asks to investigate a chosen question in their current order, treat that as a separate request. See [help-and-overview.md](help-and-overview.md#semantic-help--investigating-iop-with-the-llm).

### Help Isolation in interactive mode — no epistemic transition

Help is a read-only conversational request regardless of `silent: true` or `silent: false`. Examples include `/zoat help`, `help :commands`, `help :semantics, depth: :deep`, `help :vocabulary, topic: :narrative`, and `help :isolation`. The help reply adds ordinary transcript context but **must not** change active intention, current `:understanding`, named orders, accepted sources/claims, corrections, inquiry history, sufficiency or checkpoints. Do not run implied HOLOFLUX moves or silently change the understood subject. The prompt may reveal a potential new inquiry, but that becomes a *proposal*, not a new understanding revision.

A practical inspection test:

```ruby
/zoat enter, silent: true
intention "Understand Ruby method_missing"
understand :method_missing
explicate :understanding, as: :zoat
help :vocabulary, topic: :narrative
help :isolation
explicate :understanding, as: :zoat
```

Compare semantic content, not exact strings. Output differences in prose do not constitute a failed isolation test unless they alter supported claims, unknowns, corrections, intention or sufficiency. This remains an **LLM-interpreted contract**, not proof of runtime-enforced isolation or durable state. See [help-and-overview.md](help-and-overview.md#help-isolation--universal-read-only-contract).

## What silent mode does — and does not do

Silent mode controls **response presentation only**. It does not reduce epistemic scrutiny or introduce automatic approval, execution, source access, persistence, or evidence verification.

- Suppress unsolicited long explanations and repeated identity headers.
- For simple valid state-setting expressions, an empty response is acceptable only if the host supports it; otherwise a neutral one-line acknowledgment is enough.
- For explicit output requests (`understand`, `deep_understand`, `show`, `reflect`, `assess`, `explicate`, `help`, `overview`), **produce the requested content**. Keep it appropriately concise unless detailed output is requested.
- Never hide ambiguity of inquiry identity, contradictory or insufficient evidence, required verification, source limitations, unsafe actions or permissions. Clarify only when material.
- Do not claim an acknowledgment is proof of stored state, tool execution, validated semantics, or host authorization.
- The current mode is a conversational preference. Do not imply it persists after a new session starts or becomes platform configuration.

## Illustrative silent interaction

User:

```text
/zoat enter, silent: true
```

Expected banner:

```text
🟢 ZOAT Interactive
LLM-Native · Ruby-Powered · Intent-Driven
🎯 IOP-First · Grounded in HOLOFLUX
Mode: silent
```

User sends one turn:

```ruby
intention "Understand Ruby method lookup"
```

Expected reply: `Intent noted` (or no prose, if the host permits). No repeated banner.

User:

```ruby
inquire :ancestor_chain
```

Expected reply: `Inquiry focused` (or no prose).

User:

```ruby
assess :understanding, for: :sufficiency
```

Expected reply: a **qualified assessment**, because an explicit result was requested; do not simply suppress it or assert sufficient understanding.

User:

```text
/zoat help
```

Expected: the same three-line ZOAT identity header plus a help response; reflect mode `silent` if known, without other project symbols. Do not show the banner again on unrelated normal turns.

## Illustrative explanatory interaction

User:

```text
/zoat enter, silent: false
```

Expected banner with `Mode: explanatory`.

Following inquiry expressions may receive fuller status and context explanations, while still preserving source, evidence, unknown and sufficiency limits. A switch between modes never rewrites the actual inquiry.

## Acceptance criteria (proposed, not executed)

1. Entering in silent mode shows one compact banner with **the ZOAT and IOP symbols only**.
2. Simple state-setting turns do not generate unsolicited exposition or repeat the banner.
3. Explicit help, overview, understanding, assessment and explication remain visible in silent mode.
4. Material errors, ambiguities, contradictions, insufficient evidence and permissions are never silenced.
5. An explanatory-mode entry changes **presentation only**.
6. The interaction never claims an installed slash command, runtime, persistent memory or external verification without a host receipt.
7. A fresh session cannot be assumed to inherit the previous conversation's silent-mode preference.

The skill can be used as an optional guide. Nothing in this note makes it required for ZOAT interpretation.


## Study Mode help dispatch

Route `help :study_mode`, `help :learning_resources` and scoped architecture queries about `:study_mode` to [Study Mode and learning resources help](help-and-overview.md#study-mode-and-learning-resources-help). Help is read-only and never activates a surface or starts a lesson.

For an explicit native Study Mode request, check actual host capability and activation evidence before starting. If unavailable or unconfirmed, report the limitation and offer the supported manual selection path. Continue with conversational tutoring only when the learner chooses it. Preserve source access qualifications and wait for each answer before feedback and the next question.
