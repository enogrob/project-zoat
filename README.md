![ZOAT — AI-Native Language](images/cover.webp)

# Project ZOAT

**ZOAT — LLM-Native. Ruby-Powered. Intent-Driven. Grounded in HOLOFLUX.**

> **Intention · Evolving Understanding · Coherent Realization**

ZOAT is an **experimental, LLM-native language** for Intent-Oriented Programming (IOP). It explores how intentions, context, evolving understanding, and domain-specific knowledge can be expressed in coherent, inspectable forms.

## Contents

- [Getting Started](#getting-started)
- [Overview](#overview)
- [Concepts Map](#concepts-map)
- [Key Characteristics](#key-characteristics)
- [Conceptual Architecture](#conceptual-architecture)
- [Relationship to HOLOFLUX](#relationship-to-holoflux)
- [Scope and Status](#scope-and-status)
- [Experiments and Contributions](#experiments-and-contributions)
- [Research Directions](#research-directions)
- [References](#references)

## Getting Started

ZOAT is an experiment you can try in a conversational LLM today. You do **not** need Ruby, a parser, a special skill, or a local installation. These are candidate semantic requests interpreted by a model, not executable Ruby programs. Source access, visual rendering, memory, and actions depend on the host.

| Resource | Where to start |
| --- | --- |
| Public introduction and hands-on learning path | [ZOAT — Beyond Context Engineering](https://enogrob.github.io/artificial-intelligence/software-engineering/ruby/ai-native/2026/12/26/zoat-beyond-context-engineering.html) — scheduled for December 26, 2026; this link becomes available after a site build on or after that date. |
| Interactive language guide | [ZOAT Interactive IOP-first Guide](https://github.com/ezoatworks/zoat/blob/main/docs/iop/zoat-lang-iop-guide.md) |
| Language overview | [ZOAT Language Overview](https://github.com/ezoatworks/zoat/blob/main/docs/iop/zoat-language-overview.md) |
| Definitions and semantic obligations | [Living Specification](https://github.com/ezoatworks/zoat/blob/main/docs/iop/zoat-lang-iop.md) · [IOP Semantic Contract v0.1](https://github.com/ezoatworks/zoat/blob/main/docs/iop/v0.1-semantic-contract.md) |
| Why Ruby-shaped notation? | [Ruby notation rationale](https://github.com/ezoatworks/zoat/blob/main/docs/ruby-dsl-for-zoat.md) |
| Evidence and replication | [Experiments and replication kit](experiments/README.md) · [Blank results template](experiments/results-template.md) |

### Quick Start — copy and paste

Open a fresh conversation in your preferred LLM. Paste this optional portable setup once:

```text
Interpret ZOAT as an experimental Ruby-shaped notation for Intent-Oriented
Programming, not executable Ruby. Treat intention as purpose, inquire as
focused investigation, understand as qualified understanding, assess as a
sufficiency check, and explain as a representation request. Distinguish
supplied or supported information from assumptions, hypotheses and
unknowns. Do not claim unperformed source access or actions.
```

Then send this example:

```ruby
intention "Understand Rails architecture"

inquire :components
inquire :dependencies
inquire :design_decisions

understand :architecture
assess :understanding, for: :sufficiency
explain :understanding, as: :mermaid
```

<details>
<summary>Illustrative result — what to look for</summary>

A conceptual map should distinguish Rails components and their relationships, identify that optional application patterns are not mandatory framework components, and qualify any evidence or version limitations. A requested Mermaid representation should contain editable code; actual rendering is host-dependent. Compare the model's output with your intention rather than requiring an exact diagram. This is a description of an expected result, not a recorded model execution.

</details>

In the same conversation, try another expression of the current understanding:

```ruby
explain :understanding, as: :study_guide
```

A different form should preserve the material meaning, uncertainties, and limitations of the current understanding. Read the introductory article for beginner through advanced examples with fold/unfold illustrative results, interactive learning and source-grounded inquiry, when published.

## Overview

ZOAT places **intention at the center** of a semantic approach to AI-native work. Understanding can evolve as evidence, context, and questions change. Coherent realization seeks to preserve meaningful relationships between what is intended, what is understood, and what is expressed.

The project explores a reusable semantic foundation across different subject areas and applications.

## Concepts Map

The diagram illustrates the conceptual relationships among ZOAT's core characteristics.

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontSize":"13px"},"flowchart":{"wrappingWidth":200,"minNodeWidth":0,"padding":8}}}%%
flowchart TD
    I(["🎯 Intention"]):::context
    U(["🧠 Evolving Understanding"]):::understanding
    Z(["🟢 ZOAT · AI-Native Language"]):::core
    C(["⚖️ Semantic Judgment / Coherence"]):::understanding
    K(["📚 Knowledge Reuse"]):::context
    D(["🧩 Extensible Domain Languages"]):::projection
    R(["⚡ Coherent Realization"]):::projection
    I -->|orients| Z
    U <-->|refines| Z
    Z -->|seeks| C
    K -.->|preserved context| U
    Z -.->|specialization| D
    C -->|supports| R
    U -->|informs| R
    R -.->|feedback, when justified| U
    classDef context fill:#D9EAF7,stroke:#7AA6C2,color:#3E342C
    classDef understanding fill:#DCEFD6,stroke:#86A878,color:#3E342C
    classDef core fill:#E3D1F2,stroke:#8050A1,color:#3E342C
    classDef projection fill:#CDEEE4,stroke:#317C6B,color:#3E342C
```

## Key Characteristics

| Characteristic | Public meaning |
| --- | --- |
| **Intention** | Purpose guides inquiry, expression, and relevant actions. |
| **Evolving Understanding** | Meaning can be refined as context, evidence, and perspectives change. |
| **Interactive Refinement** | Dialogue supports contextual exploration and improvement. |
| **Semantic Coherence** | Intended meaning and its expression should remain aligned. |
| **Knowledge Reuse** | Qualified understanding may be reused with its context and limits. |
| **Extensible Domain Languages** | The semantic approach can be specialized for different knowledge domains. |
| **Coherent Realization** | Understanding can inform explanations, artifacts, and other inspectable outcomes. |

These characteristics describe the project's design direction; individual capabilities remain experimental.

## Conceptual Architecture

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontSize":"13px"},"flowchart":{"wrappingWidth":200,"minNodeWidth":0,"padding":8}}}%%
flowchart TD
    P(["🎯 IOP · Intent-Oriented Programming"]):::context
    Z(["🟢 ZOAT · AI-Native Language"]):::core
    H(["🔴 HOLOFLUX · relational unfolding"]):::relational
    U(["📥 IMPLICATE · contextual understanding"]):::understanding
    E(["📤 EXPLICATE · inspectable realization"]):::projection
    CY(["🌀 Cosmic Cycles · optional movement guidance"])
    RF(["⚖️ Judgment · discernment and coherence"]):::guidance
    P -->|paradigm| Z
    Z -->|expresses| U
    U -->|coherent expression| E
    H -.->|relational perspective| U
    H -.->|unfolding of meaning| E
    CY -.->|guides understanding| U
    CY -.->|guides realization and reflection| E
    E --> RF
    RF -.->|qualified feedback when justified| U
    classDef context fill:#D9EAF7,stroke:#7AA6C2,color:#3E342C
    classDef understanding fill:#DCEFD6,stroke:#86A878,color:#3E342C
    classDef core fill:#E3D1F2,stroke:#8050A1,color:#3E342C
    classDef relational fill:#CDEEE4,stroke:#317C6B,color:#3E342C
    classDef guidance fill:#FFE4A8,stroke:#936600,color:#3E342C
    classDef projection fill:#ECEBE8,stroke:#9C9992,color:#3E342C
```

## Relationship to HOLOFLUX

**ZOAT** is the proposed semantic language for IOP. **HOLOFLUX** offers a complementary conceptual perspective on how meaning relates and unfolds between implicit understanding and explicit expression. **Cosmic Cycles** provides reusable, optional guidance for movements of understanding, realization, and reflection; it is not another mandatory stage, a storage model, or a replacement for HOLOFLUX.

These diagrams illustrate conceptual relationships rather than a prescribed implementation or processing sequence.

## Scope and Status

ZOAT is an **experimental semantic language project**. This public overview presents its vision, core concepts and intended characteristics. It does not imply a production-ready implementation or independently verified capabilities.

## Experiments and Contributions

The project welcomes **observed results, including failures**, rather than unsupported claims of superiority. The [replication kit](experiments/README.md) contains exact copy-and-paste trial inputs for architecture and epistemic revision, links to previously documented IOP-001 records, and a matched-comparison procedure. Use the [results template](experiments/results-template.md) to document the model, date, configuration, input, actual unedited response, criteria and limitations.

Two earlier IOP-001 studies recorded qualitative, user-supplied responses, with important limitations. Neither establishes independent replication, superior accuracy, state persistence, or an executable runtime. See the linked U5 and U7 records in the kit.

If submitting a result through a repository issue or pull request, include both successes and failures, protect confidential data, and distinguish observations from interpretations. Do not submit secrets, proprietary code, or personal information in model transcripts.

## Research Directions

The public introduction is a single self-contained article. Further investigations can develop independently:

- **Epistemics:** evidence, hypotheses, sufficiency, uncertainty and revision.
- **AI assets:** semantic representation and fidelity of prompts, skills, workflows and agent definitions.
- **Learning:** interactive inquiry, study materials, exercises and learner-demonstrated understanding.
- **Ruby in AI:** expressive DSL notation, interpretation, and host boundaries.
- **Evaluation:** controlled comparisons, correction recovery, reproducibility and failure analysis.

These are research directions, not promises of delivered capabilities or announcements of already-published articles.

## References

- <a href="https://www.routledge.com/Wholeness-and-the-Implicate-Order/Bohm/p/book/9780415289795"><img src="images/wholeness-and-the-implicate-order.jpg" alt="Cover of Wholeness and the Implicate Order by David Bohm" width="128" height="206" align="left" hspace="16"></a>

**David Bohm** · [*Wholeness and the Implicate Order* (1980)](https://www.routledge.com/Wholeness-and-the-Implicate-Order/Bohm/p/book/9780415289795)

Wholeness, interconnectedness, and the conceptual relationship between implicate and explicate order.

<br clear="all">

- <a href="https://books.google.com.br/books/about/A_Beginner_s_Guide_to_Constructing_the_U.html?id=3JwMAwAAQBAJ"><img src="images/schneider-book-cover.jpg" alt="Cover of A Beginner’s Guide to Constructing the Universe by Michael S. Schneider" width="128" height="165" align="left" hspace="16"></a>

**Michael S. Schneider** · [*A Beginner's Guide to Constructing the Universe* (1994)](https://books.google.com.br/books/about/A_Beginner_s_Guide_to_Constructing_the_U.html?id=3JwMAwAAQBAJ)

Mathematical archetypes, natural patterns, symmetry, geometry, and proportion.

<br clear="all">

- [Project HOLOFLUX — public conceptual foundation](https://github.com/enogrob/project-holoflux)
- [ZOAT public repository](https://github.com/enogrob/project-zoat)

---

**Zoatworks — Turning Complexity into Understanding**
