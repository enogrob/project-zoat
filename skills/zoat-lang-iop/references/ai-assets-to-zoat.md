# AI Assets → ZOAT — Skills, Workflows and Agents

**Status:** Candidate **semantic translation** protocol; not a one-to-one source-code compiler, runtime, format adapter, verified behavior clone, or deployed agent. An asset can be represented without being executable.

## Can they be converted?

**Yes, to a ZOAT-oriented semantic representation today**, subject to source completeness and the limits of the candidate language. A skill, workflow, or agent may encode intent, inputs, output expectations, tools, triggers, boundaries, error handling, state/memory and dependencies. These facets can be investigated and represented with Ruby-shaped declarations and natural-language qualifications.

**No general functional equivalence is established**: converting a skill does not install it, a workflow representation does not run stages, and an agent description does not confer tool access, delegated autonomy or memory. Do not claim a universal mechanical conversion.

## Human-first representation of AI assets

The goal is to **make an asset's purpose and relationships understandable to a person**, rather than mechanically copying its JSON/YAML schema into Ruby syntax. Prefer concise descriptions and progressive inquiry. Preserve actual triggers, roles, dependencies, tool boundaries, outputs, permissions, state/stop conditions, and exception handling; a brief ZOAT starter alone is not a full asset conversion.

- Write one clear intention before enumerating implementation details.
- Express investigations and understanding in ordinary Ruby-shaped messages when natural.
- Keep exact input/output schemas and structured data if operational compatibility depends on them; do not treat arrays/hashes as inherently wrong.
- Never equate separate inquiry messages with a grouped/dependent workflow unless the original semantics are demonstrably retained.
- Do not invent `workflow do`, `agent do` or other parser features as existing grammar.
- Clearly separate **human-readable semantic sketch**, **faithful asset contract** and **executable host realization**.

```ruby
# Candidate beginning of an asset conversion, not an installed skill
intention "Understand this skill's purpose"
inquire :instructions
inquire :input_and_output_contract
understand :required_capabilities
```

Only if its source is actually supplied may the interpretation move from an illustrative sketch to a source-grounded conversion. Missing capabilities and tool access remain unknown.

## Conversion fidelity matrix

| Aspect | Skill | Workflow | Agent |
| --- | --- | --- | --- |
| Primary goal | Competence or task guidance | Coordinated process | Delegated role and decision boundaries |
| Activation / trigger | Invocation / conditions | Trigger / start conditions | Goal assignment or event |
| Inputs and outputs | Contract and artifacts | Data flow and stage results | Requests, observations, outputs |
| Tools and permissions | Required tools / file access | Stage-specific integrations | Authorized tool scopes |
| State | Local inputs / references | Progress, dependencies, retry state | Memory and observation limits |
| Completion | Acceptance criteria | End condition and errors | Stopping, escalation, human oversight |
| Conversion risk | Instructions mistaken for capabilities | Diagram mistaken for runnable orchestration | Description mistaken for actual autonomy |

Do not infer missing features. Mark unprovided requirements **unknown**.

## Full-fidelity versus semantic-sketch conversion

Default to **full-fidelity / lossless**: perform a section-by-section conversion that preserves every material source unit and produces a coverage ledger.

Use a compact **semantic sketch** only when the user explicitly asks for a summary, starter, illustration or compressed representation. Always label that sketch `PARTIAL` and list the source areas it does not represent.

Never apply semantic-sketch compression silently, including when the user does not explicitly say complete, full-fidelity, sem-perda or lossless. In full-fidelity mode, preserve domain memories, exact formulas, thresholds, regexes, matrices, templates, examples, legal or technical claims, delivery formats, learning rules and collaboration contracts. Qualify unsupported claims without deleting them.

Guardrails and harnesses must appear in the ZOAT expression, but they are only part of fidelity. Also trace knowledge, literals, schemas, outputs, style, state, errors, metrics and provenance.

A full-fidelity result is `PASS` only when every material source unit is `PRESERVED`, `QUALIFIED`, `UNKNOWN` from the source, or `OMITTED_BY_USER`. Any untraced or compressed material unit makes the result `PARTIAL`.

## Procedure

1. **Read the actual asset** (`SKILL.md`, workflow definition, agent configuration, or pasted prompt). If absent, produce only a labeled illustration, not a purported source-derived conversion.
2. **Classify intent** (epistemic, operational or mixed). Preserve stated boundaries and actual product requirements.
3. **Extract the contract**: trigger, inputs, output, activities, constraints, permissions, tools, dependencies, errors, retry/timeout, checkpoints, acceptance and sources, only when supplied.
4. **Translate meaning** into the smallest clear Ruby-shaped **candidate** representation; preserve source links and map each meaningful asset feature to its source passage.
5. **Distinguish** semantic declarations, proposed process phases and actual host executable operations. Do not write pretend tool adapters or claim a `workflow do`/ `agent do` grammar already exists.
6. **Review losses** in an explicit source-to-ZOAT map and ask about material gaps only when necessary.
7. **Test independently**: meaning fidelity can be checked against source; functional fidelity requires actual comparable actions, host permissions and verified results. Maintain the original asset unchanged unless separately authorized to edit.

## Example 1 — Skill → ZOAT

**Illustrative source** (not a fetched external skill):
> A skill helps reviewers understand Ruby performance regressions, accepts code and metrics, must not change production, and produces a review memo citing available evidence.

Minimal candidate:
```ruby
intention "Review Ruby performance regressions",
  kind: :epistemic

inquire :code_path, :observations, :evidence_quality

assess :understanding, for: :regression_explanation

explicate :understanding, as: :review_memo
```

**Preserved:** intent, inputs as investigation focus, no automatic production change, memo output, evidence sufficiency.

**Not represented or verified:** exact file schemas, invocation mechanism, tool permissions, formatting constraints, source references, version, and reproducible output fidelity. If original skill contains additional instructions, incorporate them explicitly rather than assuming these four lines replace it.

## Example 2 — Workflow → ZOAT

**Illustrative source:**
> On each issue report, classify severity, request missing diagnostics, draft a remediation proposal, obtain human approval before any production intervention, and record outcomes.

Candidate interactive starting sequence:
```ruby
intention "Triage issue reports and propose safe remediation",
  kind: :operational

inquire :reported_severity, :missing_diagnostics

assess :understanding, for: :triage_adequacy

explicate :understanding, as: :remediation_proposal
```

**Illustrative-sketch limitation:** this short example does not preserve the each-report trigger, human approval gate, production prohibition, records, idempotency, errors or retries inside the expression. It is therefore `PARTIAL`. In a full-fidelity conversion, express every material relation inside the ZOAT representation using source-derived Ruby-shaped vocabulary. No universal `trigger`, `step`, `approve` or `run` syntax is implied.

## Example 3 — Agent → ZOAT

**Illustrative source:**
> An assistant researches backend engineering articles weekly, identifies relevant new material, prepares a shortlist, and never sends messages to third parties without approval.

Candidate:
```ruby
intention "Identify worthwhile new backend engineering research",
  kind: :epistemic

inquire :recency, :technical_relevance, :source_quality

explicate :understanding, as: :research_shortlist
```

**Illustrative-sketch limitation:** weekly recurrence, scheduler requirements, browsing/source access, selection criteria, delivery authorization, errors/retries and human review remain absent from this short expression, so it is `PARTIAL`. A full-fidelity agent conversion must express them inside ZOAT. The conversion still does not create autonomy, tool access or a recurring task.

## Workflow realization boundary

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontSize":"13px"},"flowchart":{"minNodeWidth":0,"wrappingWidth":200,"padding":8}}}%%
flowchart TD
    A(["Existing AI asset"])
    I(["Intent and requirements"])
    Z(["Candidate ZOAT representation"])
    V(["Fidelity review"])
    H(["Host integration / authorization"])
    R(["Observed operational result"])
    A -->|inspect source| I
    I -->|translate semantics| Z
    Z -->|compare with source| V
    V -.->|only when implemented| H
    H -->|actual tool receipts| R
```

The dotted transition is conditional. This is not an executed workflow.

## An actionable prompt-to-workflow starter

User prompt:
> I want to track newly reported failures in my Rails service, understand likely root causes, and prepare a weekly review without automatically modifying infrastructure.

Candidate:
```ruby
intention "Understand newly reported Rails service failures",
  kind: :epistemic

inquire :incident_patterns, :sources, :causal_unknowns

assess :understanding, for: :weekly_review_adequacy

explicate :understanding, as: :weekly_review
```

The **weekly cadence**, ingestion source, identity of service, access permissions, storage, delivery destination and actual scheduler must be attached to a real host workflow if operational realization is desired. The description is not sufficient to claim an active scheduled job.

## Source-to-representation review checklist

- [ ] Original asset and version/source identified.
- [ ] Intent is preserved in kind, scope and limits.
- [ ] Inputs, outputs, triggers, required tools and permissions accounted for.
- [ ] No missing instruction silently transformed into executable authority.
- [ ] Dependencies, stop conditions, approval gates, retries and errors preserved or marked absent.
- [ ] Candidate Ruby-shaped forms clearly distinguished from canonical constructs.
- [ ] External effects are not claimed without real host evidence.
- [ ] Semantic and functional validation reported separately.
- [ ] Historical or legacy syntax does not override IOP-first meaning without request.

**Recommendation:** begin with an explicit intention and inspect the source asset; add workflow or agent-specific syntax only after a demonstrated semantic gap that cannot be expressed clearly with existing Ruby-shaped conventions.
