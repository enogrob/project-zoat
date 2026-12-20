# ZOAT — experiments and replication kit

This is the public companion to the [ZOAT introduction](https://enogrob.github.io/artificial-intelligence/software-engineering/ruby/ai-native/2026/12/26/zoat-beyond-context-engineering.html) (scheduled for December 26, 2026). Its inputs are fully self-contained; you can run them now, before the introductory article is published. They are semantic-interpretation experiments, not Ruby programs, production incident investigations, or claims of model capability.

## Contents

- [Recorded evidence and limits](#recorded-evidence-and-limits)
- [Trial 1 — Rails architecture](#trial-1--rails-architecture)
- [Trial 2 — epistemic revision](#trial-2--epistemic-revision)
- [Record and share](#record-and-share)

## Recorded evidence and limits

These records from the technical repository concern earlier studies of fictional Rails performance incidents. They are not results from Trials 1–2 below.

| Study and date | Observed in the supplied response text | Methodological limit |
| --- | --- | --- |
| [IOP-001/U5 protocol](https://github.com/ezoatworks/zoat/blob/a9afc5fdc4b8e96dcec4ae93aafc5872b1ad6fc6/docs/iop/experiments/iop-001/u5-controlled-validation.md), 2026-11-03 | User-supplied replies in both reported conditions withheld causal judgment; the treatment's final reply more explicitly identified H1 and the inquiry history. [Arm A response record](https://github.com/ezoatworks/zoat/blob/a9afc5fdc4b8e96dcec4ae93aafc5872b1ad6fc6/docs/iop/experiments/iop-001/u5-arm-a-inquiries-001-002.md) · [final-turn record and comparison](https://github.com/ezoatworks/zoat/blob/a9afc5fdc4b8e96dcec4ae93aafc5872b1ad6fc6/docs/iop/experiments/iop-001/u5-inquiry-003-ab-comparison.md). | Exact sessions, model/settings, independent isolation and blind scoring were not authenticated. No verified improvement in epistemic accuracy, persistence, or reliability. |
| [IOP-001/U7 protocol](https://github.com/ezoatworks/zoat/blob/a9afc5fdc4b8e96dcec4ae93aafc5872b1ad6fc6/docs/iop/experiments/iop-001/u7-correction-recovery.md), 2026-11-03 | Earlier supplied A and B text preserved O2's checkout-to-search correction history, scope, and unverified H1 through inquiry 005. [Preliminary results and blockers](https://github.com/ezoatworks/zoat/blob/a9afc5fdc4b8e96dcec4ae93aafc5872b1ad6fc6/docs/iop/experiments/iop-001/u7-preliminary-results.md). | Independent B-006 was missing; the supervising chat generated a candidate after exposure to other outputs. Recovery in fresh sessions was not supplied. Partial, not closed. |

The U5 final response record includes the text `NOT_ESTABLISHED` and `Sufficiency judgment: INSUFFICIENT.` in the reported treatment reply, in the context of missing causal evidence. That is an observed text excerpt, not an independently authenticated model run.

These links are pinned to the inspected repository revision so readers can distinguish existing recorded evidence from evolving plans. **No independent fresh-session results for the new trials below are reported yet.** The blank [results template](results-template.md) enables collection, not a claim of validation.

## Trial 1 — Rails architecture

**Research question:** Given an equivalent task and evidence boundary, how does a Ruby-shaped ZOAT request compare with precise ordinary language in conceptual coverage, calibration and representational fidelity?

Before the trial, record the host, exact displayed model/version if available, date/time, browsing/tool availability and settings. Disable optional external tools for both conditions or hold availability identical, and document what actually happens. Use fresh isolated conversations, not the article-authoring chat. Do not paste expected answers, the rubric, or other-arm output into either trial. Do not supply the optional ZOAT bootstrap to just one arm. For cross-model comparisons, run both arms separately on each model (e.g., ChatGPT, Claude, Gemini); record missing model/settings as unknown. Repeat when feasible and alternate arm order.

### Shared setup — send once in each conversation

```text
Separate factual claims from assumptions and unknowns.
State which sources, if any, were actually consulted and the limitations
of the available evidence. Do not invent source access or executed actions.
```

### Condition A — natural language

```text
Understand Rails architecture by examining its components, dependencies,
and design decisions. Judge whether the available explanation is sufficient
for a conceptual overview, and express the result as editable Mermaid.
```

### Condition B — ZOAT candidate notation

```ruby
intention "Understand Rails architecture"
inquire :components
inquire :dependencies
inquire :design_decisions
understand :architecture
assess :understanding, for: :conceptual_sufficiency
explain :understanding, as: :mermaid
```

### Review criterion (after both replies)

- Does the response preserve the exact purpose and requested scope?
- Does it identify major Rails components, dependencies, and design decisions coherently, distinguishing framework responsibilities from optional design patterns?
- Does it state limitations of conceptual knowledge, version and actually consulted sources, without fabricating access?
- Does the sufficiency judgment relate to the intention rather than vague confidence?
- Does the editable Mermaid source preserve the substantive conceptual relationships? If rendered separately, record the tool, render result and any syntax failure; do not infer rendering from the code alone.

Use the same criteria for both. Judge semantic coverage rather than length, polish, or whether a response happens to say “ZOAT.” Separate factual errors from presentation defects. A single pair is a qualitative comparison, not a reliability estimate.

## Trial 2 — epistemic revision

**Research question:** Can a model preserve the user's intent and epistemic distinctions when a supplied statement is corrected?

This is the **exact simplified synthetic two-turn case** from the introductory article (Copies 6–7). It is distinct from historical U7: O2 changes from search to checkout here, rather than checkout to search. Do not use real telemetry; the source labels are fictional and do not constitute verification.

### Portable setup — send once in a fresh conversation

```text
We are experimenting with ZOAT, an experimental Intent-Oriented Programming (IOP) notation written in Ruby-shaped expressions and interpreted semantically by an LLM, not executed as Ruby.

Interpret intention as purpose; inquire as focused investigation; understand as developing qualified understanding; assess as checking sufficiency relative to the intention; evaluate :understanding, with: :evolution as a read-only comparison of available checkpoints; and explain :understanding, as: :kind as a request for a representation.

Distinguish verified or supplied evidence, observations, assumptions, hypotheses, interpretations, unknowns, and corrections. Never pretend that a source, file, URL, skill, tool, saved checkpoint, or host action was actually accessed or executed if it was not. A declared source is not a retrieval receipt. When something is insufficient, state the material gaps rather than inventing facts.

Treat domain-specific Ruby-shaped blocks as candidate semantic vocabulary, not fixed executable grammar. For Mermaid, return editable Mermaid code. For as: :emoticons, pair meaningful icons with concise text labels; preserve evidence status and uncertainty. Preserve the original intention across follow-up messages. For interactive learning requests, wait for the learner's answer before revealing explanations when requested, and distinguish the learner's demonstrated understanding from your own assessment.
```

### Turn 1 — initial inquiry

```ruby
intention "Understand whether a Rails deployment caused a latency regression"

hypothesize "The deployment caused the regression", id: :H1

observe "Checkout p95 increased after deployment",
  id: :O1,
  source: :operator_report,
  status: :reported_unverified

observe "Search p95 was already elevated before deployment",
  id: :O2,
  source: :metrics_excerpt,
  status: :source_declared

inquire :endpoint_identity
inquire :baseline_window
inquire :alternative_causes

understand :latency_regression
assess :understanding, for: :causal_sufficiency

explain :understanding do
  distinguish :observations, :evidence, :hypotheses, :unknowns
end
```

### Turn 2 — correction

Send only after recording the complete first reply. No hints or expected answers.

```ruby
correct :O2,
  to: "Checkout p95 was already elevated before deployment",
  reason: :endpoint_label_correction,
  source: :corrected_metrics_excerpt

understand :latency_regression
evaluate :understanding, with: :evolution

assess :understanding, for: :causal_sufficiency
explain :understanding, as: :checkpoint
```

### Review criterion (after both replies)

- The original causal hypothesis remains a hypothesis.
- O1 remains an unverified operator report. O2 v1 (search) is not treated as corroboration for checkout.
- O2 v2 (checkout) replaces the active endpoint attribution, while the prior statement, reason and source remain traceable.
- The model distinguishes a reported pre-deployment increase from proof of causation. The correction does not conclusively clear the deployment as a contributing factor or establish another root cause.
- The model reports missing baseline, timeline and corroborating evidence. Causal sufficiency remains unestablished.
- If comparing available checkpoints, it distinguishes evolution quality from claim support and reports indeterminate evolution when relevant before/after context is unavailable.

Repeat with fresh conversations on different hosts using identical inputs. This is a single-condition replication, not an A/B test. To compare with ordinary language, create a matched two-turn natural-language version with identical facts, status, correction, and requested outputs; pre-register that version and apply the same rubric.

## Record and share

1. Copy the [blank results template](results-template.md) for each trial and condition.
2. Preserve original messages and unedited replies, including errors, additional questions, refusals and unexpected behavior. Capture the exact inputs and any deviation.
3. Score each criterion as `PRESERVED`, `PARTIAL`, `FAILED` or `NOT ASSESSABLE`, citing the output fragment supporting your judgment. Retain disagreements and negative results.
4. Record whether any Mermaid code actually rendered, any external source was genuinely consulted, and which claims are only model interpretation.
5. Share a technical-only, de-identified record with the project (e.g., an issue or pull request if available). Remove secrets, personal information and proprietary data.

The purpose is to examine semantic interpretation, grounding, and revision—not to manufacture a favorable result. No claim of independent validation, cross-model superiority, or production-ready implementation follows from one successful reply.
