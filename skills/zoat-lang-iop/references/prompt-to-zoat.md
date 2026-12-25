# Prompt → ZOAT — Semantic Translation Protocol

**Goal:** Translate user-authored natural-language intentions into inspectable candidate ZOAT Ruby-shaped expressions, not into secretly executed workflows.

## Human-first translation rules

Prefer an intention that reads naturally to a human, followed by small inquiry movements. **Avoid arrays and nested hashes as the default authoring surface**, while keeping them available for exact collections and machine-readable records. Do not invent fresh ZOAT commands merely to avoid punctuation.

Crucially, concise notation must retain **the same objective** and material constraints. If the prompt requests an illustrated multi-page A4 portrait poster delivered as separate high-resolution PNGs and a quality-preserving PDF with clickable URLs, do not reduce it to `explain :understanding, as: :poster` and silently omit the formats, page separation, visual source assets, URL annotations or deliverable checks. Keep those requirements in readable surrounding prose or a faithful structured representation when the current exploratory syntax cannot capture them clearly.

A grouped query `inquire :role, focus: [:experience, :skills]` and two independent messages `inquire :experience` / `inquire :skills` are **not guaranteed equivalent**. If the relationship or joint focus is material, preserve it explicitly rather than trading meaning for appearance.


### Preserve guardrails inside the ZOAT expression

When the source includes material obligations, prohibitions, invariants, evidence gates, safety/fairness conditions or acceptance boundaries, express them visibly inside the Ruby-shaped representation. Do not omit them from the code-shaped form and recover them only in surrounding prose while claiming ZOAT-only equivalence.

Use the candidate `guardrails :scope do ... end` contract documented in `SKILL.md`, with natural-language arguments to retain the source meaning. Use `require_evidence`, `preserve`, `prohibit`, `verify`, and `disclose` as LLM-interpreted authoring vocabulary, not host execution claims. Use `inquire` when a proposed guardrail is not yet sufficiently defined.

After translation, compare the source contract against the ZOAT expression itself. If a material obligation exists only in a supplemental contract, mark the ZOAT-only result `PARTIAL`. The combined package may be complete, but that does not establish semantic parity for the DSL alone.


### Preserve evaluation and execution harnesses

If the source defines an experiment, runner, review procedure or other harness, retain the relations that determine how results are produced and interpreted: conditions or arms, inputs, isolation, fixed variables, ordering/randomization, repetitions, captured observations, evaluator/blinding, metrics, thresholds, termination and reporting. Express these using source-derived Ruby-shaped vocabulary rather than a mandatory generic template.

Keep three layers distinct:

1. **Guardrail:** a protection, invariant, prohibition or evidence gate.
2. **Harness:** the procedure that exercises and evaluates the task or guardrail.
3. **Host realization:** actual tool execution, permissions, state changes and receipts.

Do not invent a harness when none is supplied. Use `inquire` for missing design choices. After translation, trace each material harness relation from the source to the ZOAT expression; mark the ZOAT-only result `PARTIAL` if any remains only in surrounding prose.

**Illustrative conversational starter** (not a certified translation):

```ruby
intention "Prepare an interview guide for a Rails position",
  kind: :operational

inquire :candidate_background
inquire :company_and_role
understand :interview_alignment
```

Then keep deliverable format, quality, source images, PDF clickable links and execution limits in a separately visible **output contract**. This approach uses semantic simplicity without discarding the user's actual request.

## Manifestation-scoped `explain` (candidate)

When a user asks for a complex artifact, do not flatten the task into top-level action verbs or a long hash. An optional Ruby-shaped `explain :understanding, as: :artifact_type do ... end` block may organize the **conditions of manifestation**, keeping the inquiry separate. This is **not** a standard parser grammar or execution command. Block-specific terms (e.g. `cover`, `context_pages`, `deliver`) are candidates, not newly registered methods.

**Review before accepting the translation:** compare each original requirement to the candidate expression and surrounding state. Do not silently omit source assets, visual/content constraints, geometry, deliverables, clickable links or human acceptance. Do not infer that `apply_skill` installed or ran a helper. `explain :understanding` does not prove the understanding was sufficient or that production is complete.

A concrete source-to-candidate audit appears in the [ZOAT research experiment](https://github.com/ezoatworks/zoat/blob/main/docs/iop/experiments/explain-manifestation-block-2026-11-04.md). Its result is **PARTIAL fidelity**: the compact expression needs the real source/context and separate quality/host validation requirements. Compare it to equivalent well-written natural language before claiming any advantage.

## Interpretation procedure

1. **Extract the stated intention.** Is it epistemic (understand/investigate/compare) or operational (produce/change/send/deploy)? If mixed, preserve both rather than inventing one.
2. **Preserve source wording.** Explicit actors, context, scope, constraints, expected outputs, triggering conditions, and prohibitions should survive. Avoid speculative assumptions.
3. **Identify unknowns.** Mark missing factual premises, tools, inputs, authority, environment and quality criteria. An omission is not permission.
4. **Choose minimal expression.** Prefer the smallest intelligible Ruby-shaped message; add an inquiry only when useful; do not impose a prebuilt multi-step workflow on an epistemic intention.
5. **Offer one interactive next step.** The user can send it in the same conversation; initial text may be enough to begin.
6. **Show a fidelity note.** Explain which properties were preserved and which are unrepresented. Do not claim semantic or functional equivalence was formally verified.
7. **For operational tasks, keep realization separate.** An explication or plan is not a host action.

These are **proposed authoring expressions**, not a frozen grammar or registered functions. The input prompt may itself be sufficient; do not force a conversion when it loses clarity.

## Example A — One-line prompt → one-line ZOAT

Prompt:
> I want to understand how Rails method lookup works.

Candidate:
```ruby
intention "Understand how Rails method lookup works"
```
Next message:
```ruby
inquire :ancestor_chain
```
Unknown: particular Ruby version and application behavior.

## Example B — From a prompt to the beginning of a workflow

Prompt:
> Review my Rails API latency regression, identify evidence gaps, and propose safe remediation options; don't change production.

Candidate:
```ruby
intention "Investigate a Rails API latency regression",
  kind: :epistemic

inquire :observations, :competing_causes,
  context: :rails_api_latency

assess :understanding, for: :causal_sufficiency
```

Later — **a separate operational intention only if the user actually requests a deliverable**:
```ruby
intention "Propose safe remediation options",
  kind: :operational

# The desired output is a proposal, not a production change.
```

A possible organizational *workflow sketch*:
```ruby
# Candidate presentation of possible inquiry activities;
# not a scheduler, agent or executable procedure.
inquire :scope_and_baseline
inquire :evidence_and_confounders
assess :understanding, for: :causal_sufficiency
explain :understanding, as: :incident_review
```

**Do not claim** these phases were run or that the exact command shapes are adopted grammar. The prohibition on changing production remains effective.

## Example C — Outcome-oriented prompt with missing authorization

Prompt:
> When a ticket arrives, summarize it and send a suggested response to the customer.

Interpretation: operational automation is requested. A trigger and external outbound communication are involved, but channel, authentication, reviewer, approval and failure behavior may be unknown.

Candidate:
```ruby
intention "Suggest a customer response for each incoming ticket",
  kind: :operational

inquire :ticket_context, :customer_history
explain :understanding, as: :draft_response
```

Retained requirement: *send to the customer* is a proposed later action, **not fulfilled by drafting**. Record missing delivery channel, approval rule, user permission and error handling; do not assert an automated sender. Explicit realization requires a real host with access, authorization and receipts.

## Example D — Competing intents

Prompt:
> Understand why payments are failing and, if safe, deploy a fix.

Separate the first epistemic intent from the proposed conditional operational intent:

```ruby
intention "Understand why payments fail",
  kind: :epistemic

inquire :failure_patterns, :external_dependencies
```

Possible later conditional objective:
```ruby
intention "Restore reliable payment processing",
  kind: :operational

# Requires explicit safety and deployment authorization.
```

Do not treat `if safe` as satisfied without evidence. Do not invent a deployment command.

## Interactive translation prompt for help

If given `/zoat from-prompt: <user text>`, respond with:

- **Intent type and preserved source statement**
- **Candidate ZOAT** (minimal Ruby-shaped code)
- **Material unknowns**
- **Next interactive message** (when warranted)
- **Boundary** (interpretation versus real host actions)

Do not translate secrets/credentials into published code or unnecessarily repeat sensitive source content.
