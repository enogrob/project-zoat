# ZOAT Core IOP Ontology

The Core IOP ontology is a conceptual reference for the kinds of things involved in an intention-directed inquiry, their relationships, and the constraints on interpreting ZOAT expressions. It makes existing semantic commitments easier to inspect. It introduces no additional architecture layer. The cross-cutting [Language Evolution Module](zoat-lang-iop-guide.md#language-evolution-module) may propose changes to these commitments through the governed evolution process; approved and verified incorporation is needed before a candidate changes the canonical ontology.

ZOAT remains experimental Ruby-shaped semantic notation interpreted in context by an LLM. This document does not define an executable Ruby API, an OWL ontology, or a required runtime.

## Contents

- [Architecture](#architecture)
- [Concepts](#concepts)
- [Relationships](#relationships)
- [Interpretation contract](#interpretation-contract)
- [Example](#example)
- [Validation and open questions](#validation-and-open-questions)
- [References](#references)

## Architecture

The ontology describes Core IOP. AI assets use the core concepts and may add their own domain vocabulary. The host supplies tools, permissions and observed results. The ontology does not grant any of them.

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontSize":"13px"},"flowchart":{"minNodeWidth":0,"wrappingWidth":200,"padding":8,"nodeSpacing":36,"rankSpacing":44}}}%%
flowchart LR
  D(["🧩 AI assets"]) -->|use| C(["🎯 Core IOP"])
  C -.->|request| H(["⚙️ Host"])
  D -.->|request| H
  style C fill:#FFF1BF,stroke:#C8A84E,color:#3E342C
  style D fill:#DDF3E8,stroke:#78AA91,color:#3E342C
  style H fill:#D9EAF7,stroke:#7AA6C2,color:#3E342C
```

Solid arrows show conceptual use. Dashed arrows show capability requests. The diagram does not prescribe an execution pipeline.

## Concepts

| Concept | Meaning | Related expression |
| --- | --- | --- |
| 🎯 Intention | Purpose and scope that guide inquiry or a requested outcome | `intention` |
| 🔎 Inquiry | Focused investigation of a question or relationship | `inquire` |
| 📚 Source | Identifiable material or context from which information may be obtained | `source` |
| 👁️ Observation | What was observed or reported, qualified by its origin and scope | `observe` |
| 💬 Claim | A proposition whose support can be assessed | A statement in context |
| 💭 Hypothesis | A provisional explanation to investigate | `hypothesize` |
| 🔬 Evidence | Material that supports or challenges a specific claim | `require_evidence` requests support |
| 🧠 Understanding | The evolving integration of relevant findings and uncertainties for an intention | `understand` |
| ⚖️ Assessment | Judgment against a criterion, including sufficiency for the intention | `assess` |
| 📖 Explanation | A representation of understanding in a requested form | `explain` |
| ⚡ Realization | A requested or observed concrete outcome, subject to host capabilities and authorization | Host-dependent request |

An expression can refer to a concept without creating an independent object. In particular, a source declaration does not establish access, and an evidence request does not establish support.

## Relationships

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontSize":"13px"},"flowchart":{"minNodeWidth":0,"wrappingWidth":200,"padding":8,"nodeSpacing":36,"rankSpacing":44}}}%%
flowchart TD
  I(["🎯 Intention"]) -->|guides| Q(["🔎 Inquiry"])
  I -->|scopes| U(["🧠 Understanding"])
  Q -->|contributes to| U
  S(["📚 Source"]) -->|may provide| E(["🔬 Evidence"])
  E -->|supports or challenges| C(["💬 Claim"])
  C -->|is considered in| U
  U -->|is assessed by| A(["⚖️ Assessment"])
  A -->|uses criteria from| I
  U -->|may be expressed through| X(["📖 Explanation"])
  U -.->|may inform| R(["⚡ Realization"])
  R -.->|observed feedback may revise| U
  style I fill:#FFF1BF,stroke:#C8A84E,color:#3E342C
  style Q fill:#D9EAF7,stroke:#7AA6C2,color:#3E342C
  style S fill:#D9EAF7,stroke:#7AA6C2,color:#3E342C
  style E fill:#E8DDF5,stroke:#A68BC4,color:#3E342C
  style C fill:#FFF1BF,stroke:#C8A84E,color:#3E342C
  style U fill:#DCEFD6,stroke:#86A878,color:#3E342C
  style A fill:#ECEBE8,stroke:#9C9992,color:#3E342C
  style X fill:#ECEBE8,stroke:#9C9992,color:#3E342C
  style R fill:#D9EAF7,stroke:#7AA6C2,color:#3E342C
```

This is a conceptual relationship diagram. Evidence supports or challenges a particular claim; it does not establish the entire understanding automatically. Dashed edges denote conditional relationships.

## Interpretation contract

1. **Intention scope** — For ordinary Core IOP use, interpret one evolving understanding per active intention. A named subject in `understand :request_routing` or `understand :request_lifecycle` identifies a focus within it. A new intention establishes a new scope unless the conversation explicitly links the scopes.
2. **Integration** — Subsequent inquiries can refine, challenge or leave understanding unchanged. Preserve material unknowns and distinguish inference from observation.
3. **Evidence** — Identify the claim, source and scope of support. When evidence is corrected or withdrawn, reconsider dependent claims and preserve the reason for revision.
4. **Sufficiency** — Assess adequacy for the original intention and stated criteria. Sufficiency can be partial or indeterminate. It does not imply operational authorization.
5. **Representation** — Explanation changes the form of the understanding. It need not change the understanding itself.
6. **Host boundary** — Tool access, execution, persistence and permissions require actual host capabilities and results. A ZOAT expression alone supplies none of them.
7. **History** — Do not assume durable or automatic checkpoints. An explicit evolution request compares accessible prior and current understanding, and reports a missing prior state as indeterminate. HOLOFLUX may provide additional guidance when explicitly used.

These are interpretation guidelines. The conceptual relationships do not introduce mandatory constructors or an automatic execution order.

## Example

### Exploring the Core IOP ontology

```ruby
intention "Understand how Core IOP concepts relate"

source :ontology,
  from: "docs/zoat-core-iop-ontology.md"

inquire :concepts, :relationships,
  from: :ontology

understand :core_iop_structure

inquire :semantic_constraints,
  from: :ontology

understand :core_iop_semantics

assess :understanding, for: :sufficiency

explain :understanding, as: :mermaid
```

### What this example demonstrates

| Expression | Role in this inquiry |
| --- | --- |
| `intention` | Sets the purpose of understanding Core IOP relationships |
| `source` | Identifies the ontology document as the material to consult |
| `inquire` | Focuses on concepts and relationships, then interpretation constraints |
| `understand` | Integrates each focus into the understanding for the same intention |
| `assess` | Checks sufficiency for understanding the relationships |
| `explain` | Requests a Mermaid representation of the understanding |

The first inquiry connects intention, inquiry and understanding. The second adds the constraint that named understanding focuses belong to one evolving understanding for the active intention. It also distinguishes evidence support from host authorization.

### Understanding evolution

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontSize":"13px"},"flowchart":{"minNodeWidth":0,"wrappingWidth":200,"padding":8,"nodeSpacing":36,"rankSpacing":44}}}%%
flowchart LR
  I(["🎯 Intention"]) --> U1(["🧠 Initial understanding"])
  U1 -->|integrate constraints| U2(["🧠 Current understanding"])
  U2 -->|assess sufficiency| A(["⚖️ Assessment"])
  style I fill:#FFF1BF,stroke:#C8A84E,color:#3E342C
  style U1 fill:#DCEFD6,stroke:#86A878,color:#3E342C
  style U2 fill:#DCEFD6,stroke:#86A878,color:#3E342C
  style A fill:#ECEBE8,stroke:#9C9992,color:#3E342C
```

The two understanding nodes show conceptual stages of one evolving understanding. The diagram does not imply that the host saved checkpoints or executed a workflow.

A particular inquiry could also be represented as a knowledge graph linking its intention, sources, claims and assessment. That graph would be an instance of the conceptual model.

## Validation and open questions

Use paired examples to check whether an interpretation preserves intention scope, integrates a second inquiry, and revises only claims affected by corrected evidence. Compare the results with an ordinary-language prompt under matched conditions before claiming an accuracy benefit.

Open questions include how to reference understanding across distinct intentions and how to exchange a structured graph between hosts. RDF/OWL and automated reasoning are optional research directions. No formal reasoner or conformance tests are supplied by this document.

## References

- [Source ontology](zoat-source-ontology.md) — source-specific dimensions and provenance.

- [Interactive learning guide](zoat-lang-iop-guide.md) — examples and learning path.
- [ZOAT Lang IOP skill](../.skills/zoat-lang-iop/SKILL.md) and [companion guidance](../.skills/zoat-lang-iop/iop-language-assistance.zoat) — conversational interpretation and help.
- [Project overview](../README.md) — architecture and host boundaries.
- [Ontology, taxonomy and knowledge graphs — video](https://www.youtube.com/watch?v=DIRcJBbRRUo) — conceptual background; the application to ZOAT is a proposed design.

### Agent and RAG selection

The experimental `agent:` selector identifies a specialized role and `rag:` identifies a retrieval collection. These are AI asset conventions that can inform an inquiry. A `from:` selector identifies a direct source. Host capabilities and permissions remain separate. See the [RAG catalog guide](zoat-rag-catalog.md).
