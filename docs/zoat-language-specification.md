# ZOAT Language Specification

Version 0.1.5 · Experimental specification

This document records the current project-zoat interpretation of ZOAT across Core IOP, the AI domain and host realization. ZOAT uses Ruby-shaped notation for intent-oriented conversations with LLMs. This specification describes meaning and expectations. It does not define a Ruby runtime or guarantee host execution.

## Authority and scope

This is the project-level specification and change index. The linked ontology and domain definitions provide the detailed semantics for their subjects. The Lang IOP skill explains interpretation and interaction. The learning guide teaches usage. If sources disagree, record the conflict and review the affected specification and definitions before changing behavior. The external core documentation at [ezoatworks/zoat](https://github.com/ezoatworks/zoat/tree/main/docs) is a separate source whose revision must be checked for cross-repository changes.

| Status | Meaning |
| --- | --- |
| Current | Behavior documented in the linked project material |
| Experimental | Conversational convention or trial subject to validation |
| Proposed | Candidate behavior awaiting review and approval |
| Host-dependent | Requires actual capabilities, authorization and observed results |

## Architecture and ownership

| Responsibility | Specification detail and definitions | Update location |
| --- | --- | --- |
| Core IOP | [Core ontology](zoat-core-iop-ontology.md) and this specification | `docs/zoat-core-iop-ontology.md`, `modules/zoat/core_iop/` |
| AI domain | [Source ontology](zoat-source-ontology.md), [catalog guide](zoat-catalogs.md), domain contracts | `modules/<domain>/`, `catalogs/`, matching `docs/` guides |
| Host realization | Capability and evidence boundaries in this document and [session guide](zoat-sessions.md) | Host integration implementation and its documentation, when one exists |
| Language Evolution | [Evolution contract](../.skills/zoat-lang-iop/language-evolution.zoat) | Contract, [learning guide](zoat-lang-iop-guide.md#language-evolution-module), affected layer definitions |
| Shared construct contracts | [Construct reference](../modules/zoat/language/constructs.zoat) | `modules/zoat/language/` for cross-layer contracts |
| Interaction guidance | [Lang IOP skill](../.skills/zoat-lang-iop/SKILL.md) and [companion](../.skills/zoat-lang-iop/iop-language-assistance.zoat) | `.skills/zoat-lang-iop/` for interpretation and presentation rules |

The three layers describe responsibilities. Language Evolution applies across them. No fixed execution pipeline or mandatory runtime follows from these relationships.

## Notation

Current examples use method-like names, Ruby symbols, keyword arguments and `do ... end` blocks. A host interprets expressions in the active context. Ruby syntax validity can be checked with `ruby -c` on an inert file when Ruby is available. This checks syntax only. A valid Ruby expression may still contain an unknown ZOAT identifier or unsupported semantics.

Use `ruby` fences for Ruby highlighting in ChatGPT. Preserve ZOAT identity in surrounding prose. Native `zoat` highlighting requires host renderer support.

## Layer 1 — Core IOP

| Expression | Current meaning | Boundaries |
| --- | --- | --- |
| `intention "…"` | Establish purpose, scope and constraints | A new intention starts a scope unless explicitly linked |
| `inquire :topic` | Focus investigation on a question or relationship | Select sources or roles when relevant |
| `understand :subject` | Integrate relevant findings into the active understanding | Multiple focuses can contribute to one intention |
| `assess :understanding, for: :sufficiency` | Judge adequacy against the original intention | May be partial or indeterminate |
| `explain :understanding, as: :text` | Represent the current understanding | Preserve evidence and uncertainty across formats |
| `observe`, `hypothesize`, `correct` | Describe observations, provisional explanations and revisions | Preserve provenance and the scope of corrections |
| `require_evidence` | Request support for a specific claim | A request does not establish evidence |

### Core example

```ruby
intention "Understand Rails request routing"
inquire :routes, :controllers

understand :request_lifecycle

assess :understanding, for: :sufficiency
explain :understanding, as: :text
```

The example requests an inquiry. Source access and actual results must be established separately. A claim is a proposition and evidence supports or challenges that specific claim.

## Layer 2 — AI domain

The domain describes resources and collaboration. Catalogs index definitions and do not activate them. Resolve paths relative to the repository root at the selected revision.

| Asset or expression | Meaning | Detailed source |
| --- | --- | --- |
| `source`, `from:` | Identify material and its location or logical identity | [Source ontology](zoat-source-ontology.md), [source guide](zoat-source-catalog.md) |
| `agent`, `agent:`, `invite`, `invoke` | Describe or select a specialized role and request a contribution | [Agent guide](zoat-agent-catalog.md), [catalog](../catalogs/agents.zoat) |
| `apply_skill`, `use_skill` | Request procedural guidance from a resolved skill | [Skill catalog](../catalogs/skills.zoat), [catalog guide](zoat-catalogs.md) |
| `rag`, `rag:` | Describe or select a retrieval collection | [RAG guide](zoat-rag-catalog.md), [catalog](../catalogs/rags.zoat) |
| `session`, `use_session` | Describe a conversational context and its lifecycle | [Session guide](zoat-sessions.md) |
| `workflow`, `phase` | Describe coordinated work and relevant boundaries | [Workflow catalog](../catalogs/workflows.zoat) |
| `module` discovery | Resolve domain files through indexed descriptions | [Module catalog](../catalogs/modules.zoat) |

An agent profile describes a role. The host may apply its guidance in one conversation or provide independently authorized execution capabilities. Report which occurred. For `inquire`, `agent:` selects a role, `rag:` selects a retrieval profile and `from:` identifies a source. If both `rag:` and `from:` are supplied, check membership and report conflicts.

```ruby
intention "Review request routing"
inquire :request_routing,
  agent: :reader,
  from: :rails_guides

assess :understanding, for: :sufficiency
explain :understanding, as: :text
```

This example assumes an identifiable source binding. Report missing or ambiguous bindings and inaccessible material. A declared RAG profile does not establish indexing or successful retrieval.

## Layer 3 — Host realization

The host supplies actual tools, connectors, permissions, storage and execution results. Describe a requested action separately from authorization, execution and verification. A tool or MCP connection is usable only when exposed and authorized in the current host.

| Condition | Expected interpretation |
| --- | --- |
| Declared source or skill | Resolve and read when accessible |
| Requested tool action | Check available capabilities and applicable authorization |
| Missing or denied access | Report the specific limitation and stop dependent work |
| Observed result | Preserve provenance, scope and any error |
| Requested persistence | Save only with authorization and storage support, then verify the write |
| No persistent binding | Offer a portable checkpoint when relevant |

A conversational agent perspective does not establish an independent agent process. A session name does not establish cross-chat memory. Report simulated behavior and unverified results explicitly.

## Cross-cutting Language Evolution

Use the [evolution contract](../.skills/zoat-lang-iop/language-evolution.zoat) for demonstrated language gaps. Consult existing vocabulary first, record the concrete use case, propose the smallest change and compare it with the baseline. Validate syntax, semantics, compatibility and host boundaries with positive and negative examples. Record unresolved checks.

Keep proposals, trials, approval and incorporation distinct. Approval must refer to the exact proposal revision. Incorporation requires authorized edits and verification. Preserve prior behavior or document migration and rollback. Routine access failures do not establish a language gap.

## Language design principles

**Prefer explicit semantic constructs wherever possible.** Use existing constructs when they express the intended meaning clearly and preserve its constraints. Reserve free-text `guidance` for context or constraints that existing constructs cannot clearly express. Avoid adding vocabulary solely to eliminate prose. When a meaningful gap remains, follow Language Evolution.

Keep Markdown available for explanations, rationale and examples. Synchronize examples with the owning `.zoat` definition when behavior changes.

The ZOAT reviewer checks whether a clearer existing construct can replace free-text guidance without losing meaning. It should identify the candidate and any information that would be lost, and retain guidance when replacement would reduce clarity or precision.

## Refinement records

See the [module refinement review](zoat-module-refinement-review.md) for reviewed modules, decisions and validation scope.

## Specification maintenance rule

Whenever a construct changes, update its owning specification and definition in the same change set. Update this index when ownership, layer boundaries or status change. Do not introduce canonical vocabulary through a skill example alone.

1. Identify the affected layer, existing construct, scope and compatibility impact. Record a proposal for new semantics under Language Evolution.
2. Update the semantic definition in the owning module or ontology. Put domain definitions in their domain module, shared Core IOP meanings in the core ontology, and host-specific behavior in the host integration documentation.
3. Update catalog entries when identifiers, paths or discovery metadata change. Refresh the generated visual inventory after catalog or indexed definition changes.
4. Update the Lang IOP skill and companion only when interpretation or interaction guidance changes. Follow their version and revision rules. Update the learning guide and relevant examples after semantics change.
5. Add or revise positive, negative and regression cases in the owning module's tests. Distinguish structural checks from semantic evaluation and observed host execution.
6. Run `python3 modules/catalogs/tests/run_all.py`. Run the inventory updater and its `--check` when applicable. Report skipped or failing checks. Review links and record approval for incorporated language changes.

## Structured construct reference

The [construct contracts](../modules/zoat/language/constructs.zoat) describe selected Core IOP, AI domain and cross-cutting expressions. Each record gives a representative example, purpose, scope, ambiguity behavior and host boundary. Examples are illustrative and do not define exhaustive signatures. The `construct` records are project documentation metadata and introduce no executable or canonical core keyword. Each record is experimental as a structured contract; consult the linked owning definitions for the maturity of individual expressions.

The reference also records shared constraints, workflow coordination and host requests. `cross_cutting` identifies contracts used across layers and introduces no additional architecture layer. Contract examples and options remain descriptive and may vary by context.

Update the record alongside its owning definition and this specification when semantics change. Add a positive and a negative review case for material changes. Record missing coverage explicitly.

### Interactive management

In ZOAT Interactive, ask to list or inspect the contracts, review an expression against them, or draft a proposed revision. The LLM can interpret available contracts and explain findings in the conversation. A request such as `help :constructs` is a suggested shorthand; no registered command or automatic catalog lookup is established here. Use plain language if the host does not recognize it.

For changes, identify the owning layer and revision, prepare positive and negative examples, and follow Language Evolution for new semantics. Saving requires an authorized write and read-back verification. A conversational proposal does not modify the repository.

### Semantic review

The [ZOAT reviewer](../modules/zoat/core_iop/core_iop.zoat) reads the target and relevant contracts, identifies the active intention and compares each expression with its purpose, scope, selectors, evidence requirements and host boundary. Consult the owning domain definition for details beyond the record. If a contract is absent, ambiguous or conflicting, report that limitation and give a provisional finding where possible.

The LLM can perform this review conversationally using available text. Ruby and Tree-sitter checks are optional, separate checks requiring available parsers. Record their actual results or mark them unverified. Semantic consistency does not establish parser acceptance, execution or correctness of external claims.

| Example | Expected semantic finding |
| --- | --- |
| `assess :understanding, for: :sufficiency` after an identifiable intention | Assess against that intention and state evidence gaps |
| `inquire :topic, rag: :missing_collection` with no binding | Report the unresolved collection; do not invent retrieval |
| `invoke :zoat_reviewer` without a discernible target | Request the target if context cannot resolve it |
| A clear expression with Ruby unavailable | Review meaning and mark parser validation unverified |

## Construct review checklist

Record the identifier, owning layer, purpose, inputs, optional arguments, scope, expected interpretation, failure behavior, evidence requirements, host dependencies, compatibility and examples. Record open questions explicitly. The checklist is a documentation convention and introduces no new ZOAT keyword.

## Known limits

This is an initial project-level specification. The vocabulary is open and some domain expressions remain experimental. There is no formal grammar, exhaustive conformance suite or verified cross-host equivalence established here. Existing structural tests do not prove LLM semantic correctness. Use matched prompts and recorded results for cross-host evaluation.
