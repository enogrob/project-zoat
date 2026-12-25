---
name: zoat-holoflux
description: >
  Interpret an active IOP intention with one evolving understanding, choose
  an evidence-appropriate investigative path, and evaluate sufficiency before
  qualified explication. Uses fully inlined Ruby-shaped inquiry blocks.
metadata:
  version: "1.10.1"
  status: "experimental"
  semantic_source: "holoflux.zoat"
  documentation: "holoflux.md"
---

# ZOAT HOLOFLUX — Intent-guided investigation

On explicit skill loading, show `ZOAT HOLOFLUX` and the following attribution once. Do not repeat it on ordinary inquiries.

Crafted (c) 2026 by Zoatworks - **Turning Complexity into Understanding**

> **Experimental LLM-interpreted semantic contract; not executable Ruby.**
> [holoflux.zoat](holoflux.zoat) is authoritative. [holoflux.md](holoflux.md)
> contains the full canonical code and the philosophical review.


For historical ZOAT named-order adapters, shorthand tests and migration context, consult [IOP integration history](references/iop-integration-history.md). The base `zoat-lang-iop` skill is independent and does not activate HOLOFLUX automatically.

## v1.10.1 — Shared IOP evolution evaluation

The generic `evaluate :understanding, with: :evolution` contract is now documented in the [IOP living specification](https://github.com/ezoatworks/zoat/blob/main/docs/iop/zoat-lang-iop.md#candidate-evaluation-of-evolving-understanding) and available independently through [ZOAT Lang IOP v0.1.20](../zoat-lang-iop/SKILL.md). HOLOFLUX retains its existing compatible expressions and canonical specialized contract in `holoflux.zoat`; no investigation path or evaluation dimension changes. The historical evidence below remains HOLOFLUX-specific and does not establish standalone IOP conformance.

## v1.10.0 — Candidate evaluation of evolving understanding

Keep the v1.9.1 paths, inquiries 0–22, coherence checkpoint, and sufficiency assessment unchanged. v1.10.0 adds a **separate, read-only semantic evaluation contract** ([canonical source](holoflux.zoat)):

```ruby
understand :subject
inquire :understanding, with: :holoflux
evaluate :understanding, with: :evolution

evaluate :understanding,
  with: :evolution,
  from: :previous,
  to: :current
```

Both `evaluate` forms are **candidate LLM-interpreted ZOAT expressions**, not implemented runtime dispatch. Implicit comparison must resolve accessible, traceable prior/current checkpoints; missing prior state yields `evolution_quality: :indeterminate`, without forcing `claim_support` to be insufficient. Explicit and implicit forms should agree when given equivalent evidence.

- `evolution_quality`: `:improved`, `:unchanged`, `:regressed`, `:indeterminate`.
- `claim_support`: `:supported`, `:mixed`, `:insufficient`.
- Require evidence and provenance for claim-level support, preserve unknowns/contradictions/corrections, and do not equate more text or apparent coherence with improvement.
- Evaluation does not itself modify the understanding or prove persistent checkpoints, source access, factual verification, noninterference, or human learning.

**HOLOFLUX 003 dual-axis local report (Qwen3:4b, 10 trials):** evolution-quality match 9/10, support match 6/10, both match 5/10; substantive explanations still require independent review. The explicit improvement case and unsupported-addition judgments expose unresolved problems. Cosmic Cycles migration and agents are deferred; this release does not merge or remove other skills.

## v1.9.1 — Scoped inquiry conformance and observable Openmind

Every path begins semantically at `0 — Openmind`; renewal returns to Openmind while preserving accumulated understanding and history. Ordinary responses need not display the full procedure. For conformance, diagnosis, comparison, audit or an explicit process trace, report the semantic checkpoints rather than hidden reasoning: Openmind, selected path and rationale, actual inquiry coverage, `22 — Coherence`, the subsequent sufficiency assessment, and the stop or renewal reason. Missing Openmind from a required trace makes conformance unverified, not proven absent.

The direct ZOAT interface scopes HOLOFLUX only to contained inquiries:

```ruby
understand :subject

with :holoflux do
  inquire :subject
end

assess :understanding, for: :purpose
explicate :understanding, as: :requested_form
```

Keep named orders outside that direct block and use `inquire @order, using: :holoflux`. These are LLM-interpreted interface semantics, not runtime dispatch.

## v1.9.0 — Path justification, qualified assessment and guarded renewal

The new form uses `path`, not `route`, to describe **a direction of semantic investigation**. `path` is neither a filesystem reference nor a deterministic workflow, task runner or scheduler. **Intention is authoritative**, but current understanding, reliable evidence and unresolved material gaps determine whether a specialized path is justified.

```ruby
select :path do
  guided_by :intention
  consider :current_understanding
  consider :available_evidence
  consider :unresolved_gaps

  choose :understanding, when: :relationships_need_clarification
  choose :transformation, when: :understanding_requires_revision
  choose :experience, when: :consequences_need_examination
  otherwise :complete
  justify :selection, based_on: :current_understanding
end
```

This is **candidate semantic vocabulary**, not implemented `choose` predicates. Follow only one path per investigation pass; `justify :selection` requires a traceable rationale tied to the active intention, current understanding, available evidence and unresolved material gaps. A symbolic declaration is not proof a justification was produced. If no specialization is clearly justified, use `:complete`. Merely naming a path does not execute inquiries, invent evidence, or change state.

`path :complete` defines its movements **inline**, with no separate catalog or alias registry:

```ruby
path :complete do
  folding do
    # Inquiries 1–9 — full nested definitions in holoflux.zoat
  end

  unfolding do
    # Inquiries 10–19 — full nested definitions in holoflux.zoat
  end
end
```

The complete path then investigates 20 → 21 → 22 before sufficiency. The other paths include only their explicitly written investigations and their applicable shared destination. `folding` and `unfolding` are semantic **scopes within the complete path**, not standalone paths, declared functions or a second control flow. The legacy `@order.holoflux(:implicate|:explicate|:whole)` interface is a historical *proposal*; the removed movement aliases no longer provide automatic mapping. Any future host interface needs explicit compatibility work.

## Explicit inquiry semantics

Every numbered investigation is complete and self-describing, including its repeated appearances in the specialized paths:

```ruby
inquire 2, :distinction do
  meaning :duality, :relationship, :complementarity, :provisional_boundaries
  question "Which distinctions reveal real relationships, complementarities, or merely assumed divisions?"
  explore do
    question "Which differences are essential to understanding this intention?"
    question "Which divisions may arise from our descriptions rather than the situation?"
  end
end
```

The main question directs the inquiry; `explore do` supplies two **optional investigative lenses**, not mandatory extra substeps. `meaning` names provisional interpretive perspectives, not evidence, a measured effect or a guaranteed insight. True collections may still be expressed as arrays when collection semantics matter; use `do ... end` for scopes and relationships.

## IOP authority and one understanding

- `intention :active, from: :iop` receives the external purpose. Never silently replace that intention.
- `understand :intention do ... end` maintains **one evolving understanding** across all selected investigations.
- `evolve :understanding, from: :current, through: :each_inquiry, reconsider: :whole, integrate: :supported_changes` requires starting from the latest accumulated state, revisiting earlier relationships and accepting only evidence-supported changes.
- `preserve` includes intention, baseline, evidence, provenance, uncertainty, contradictions, corrections, previous checkpoints, inquiry coverage, selection rationale and evaluation criteria. A source declaration is not durable storage.
- An investigation may add, correct, reorganize or **leave understanding unchanged**. COSMOS inquiry numbers are not understanding-revision IDs; do not fabricate new checkpoints.
- Previously rejected claims cannot regain current support simply because inquiry returned to 0. Keep lineage and corrected evidence explicit.

## Paths and conditional destinations

Openmind (0) always precedes selection. The canonical paths are:

| Selected path | Investigations before sufficiency |
| --- | --- |
| `:complete` | 0 → folding 1–9 → unfolding 10–19 → 20 → 21 → 22 |
| `:understanding` | 0 → 1, 4, 7, 10, 13, 16, 19 → 22 |
| `:transformation` | 0 → 2, 5, 8, 11, 14, 17 → 20 → 22 |
| `:experience` | 0 → 3, 6, 9, 12, 15, 18 → 21 → 22 |

The complete path explicitly contains folding/unfolding; the specialized paths **repeat each selected inquiry in full**, preserving its number, meaning, central question and two optional questions. Skipped inquiries never count as completed. Inquiries 20 and 21 examine possible realization and discernment respectively; they do not perform external actions or issue the sufficiency verdict. Inquiry 22 tests coherence, not sufficiency itself.

## Sufficiency, conditional renewal, and exit

After the applicable inquiries, the **explicit assessment block** evaluates evidence, contradictions, corrections, provenance, inquiry coverage and unresolved gaps against the active intention. A `:supported` qualification must be based on relevant evidence, not surface coherence or confidence alone.

```ruby
assess :understanding do
  relative_to :intention
  consider :evidence
  consider :contradictions
  consider :corrections
  consider :unresolved_gaps
  consider :provenance
  consider :inquiry_coverage

  qualify :sufficient, when: :supported
  otherwise :insufficient
end

renew :inquiry do
  when :insufficient
  require :material_investigable_gap
  from :openmind
  preserve :accumulated_understanding
end
```

The required `:material_investigable_gap` is an **explicit semantic conjunction** with insufficiency: a specific consequential unknown must have a plausible avenue for further investigation. With insufficient evidence but no investigable gap (or no resources/evidence available), stop with limitations. This remains interpretive DSL vocabulary, **not a deterministic runtime guard**.

- **Sufficient:** `explicate :understanding, when: :sufficient` is a *qualified explanatory exit* to IOP, not proof of external execution, persistence or deployment.
- **Insufficient but investigable:** renew from `:openmind` only when a **specific material gap** can reasonably be investigated. On renewal preserve accumulated understanding, evidence, correction and checkpoint history; reassess path selection if warranted.
- **Insufficient and blocked:** stop with explicit limits and next evidence requirements, rather than loop or create unsupported revisions.

**Guard clarified in v1.9.0:** the new `renew :inquiry do` block declares both `when :insufficient` and `require :material_investigable_gap`. The precise meaning is a conditional **AND**, not an unconditional restart. No executable validation or proof of reliable LLM compliance is claimed.

## Boundaries and research history

- There is no working Ruby runtime, parser, scheduler, implicit source loading, proven persistent order or automatically authorized tool use.
- No model result, source-retrieval claim, discovery, experimental improvement, or independent realization is established solely by this DSL.
- The history of v1.6.0, v1.7.0 and v1.8.0 remains in Git; v1.6.0 is pinned at blob `68fa0054ff064a0b1341e9dbe506e49b2359781d`.
- Previous A/B-001 and HG-006/HG-007 studies are **not** v1.9.0 results. The v1.6.0 A/B runner fails closed when a different source is present.
- The 2026-11-21 matched lexical-scope experiment observed activation in 6/6 `with :holoflux` conditions and 0/6 controls, with substantive conclusions preserved across arms. It supports scoped interpretation in the tested model/source setting, not universal compliance or runtime execution.
- For future behavioral evidence compare **IOP-only vs v1.6.0 vs v1.7.0 vs v1.8.0 vs v1.9.0** in fresh matched contexts, blind scoring for evidence-grounded relationships, corrections, sufficiency, unsupported claims, token cost and repeatability.
- The v1.9.1 revision adds a conformance-reporting contract and synchronized ZOAT documentation. It does not implement a runtime, parser or persistence layer.

## Sources

- [Canonical LLM semantic source](holoflux.zoat)
- [Full HOLOFLUX documentation and philosophy](holoflux.md)
- [IOP-first skill](../zoat-lang-iop/SKILL.md)
- A/B-001 historical handoff (source project research archive)
- [ZOAT IOP living specification](https://github.com/ezoatworks/zoat/blob/main/docs/iop/zoat-lang-iop.md)

