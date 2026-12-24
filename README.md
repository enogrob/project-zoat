![ZOAT — AI-Native Language](images/cover.webp)

# Project ZOAT

**ZOAT — LLM-Native. Ruby-Powered. Intent-Driven.**

> **Intention · Evolving Understanding · Coherent Realization**

ZOAT is an **experimental, LLM-native language** for Intent-Oriented Programming (IOP). It explores how intentions, context, evolving understanding, and domain-specific knowledge can be expressed in coherent, inspectable forms.

## Contents

- [Getting Started](#getting-started)
- [Overview](#overview)
- [Concepts Map](#concepts-map)
- [Key Characteristics](#key-characteristics)
- [Conceptual Architecture](#conceptual-architecture)
- [Scope and Status](#scope-and-status)
- [Experiments and Contributions](#experiments-and-contributions)
- [References](#references)

## Getting Started

ZOAT is an experiment you can try in a conversational LLM today. You do **not** need Ruby, a parser, a special skill, or a local installation. These are candidate semantic requests interpreted by a model, not executable Ruby programs. Source access, visual rendering, memory, and actions depend on the host.

| Resource | Where to start |
| --- | --- |
| Public introduction and hands-on learning path | [ZOAT — The Language of Intent in the Age of AI](https://enogrob.github.io/artificial-intelligence/software-engineering/ruby/ai-native/2026/12/21/zoat-beyond-context-engineering.html) |

### Optional ZOAT Lang IOP skill

For hosts that support skills, the public [ZOAT Lang IOP](skills/zoat-lang-iop/SKILL.md)
package provides an introduction, a compact architecture view, examples and
interactive help. Supply the complete `skills/zoat-lang-iop` directory to the host.
Ask “Teach me ZOAT from beginner level” or “Help me understand Core IOP.”
The companion files must be accessible to the host. The skill is optional.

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

The [ZOAT Lang IOP Guide](https://github.com/ezoatworks/zoat/blob/main/docs/zoat-lang-iop-guide.md#architecture-and-learning-path)
describes three layers of responsibility.

```mermaid
flowchart TD
    C(["🎯 Core IOP"])
    D(["🧩 AI domain"])
    H(["⚙️ Host realization"])
    D -->|uses core concepts| C
    H -->|interprets requests| C
    H -->|provides capabilities| D
    style C fill:#FFE4A8,stroke:#936600,color:#3E342C
    style D fill:#CDEEE4,stroke:#317C6B,color:#3E342C
    style H fill:#D6EAF8,stroke:#496F91,color:#3E342C
```

- **Core IOP** frames intention, inquiry, understanding and explanation.
- **AI domain** describes agents, skills, sources, tools and their relationships.
- **Host realization** determines available capabilities, permissions and actual actions.

The layers are conceptual responsibilities, not a mandatory execution sequence.
See the guide for detailed examples.

## Scope and Status

ZOAT is an **experimental semantic language project**. This public overview presents its vision, core concepts and intended characteristics. It does not imply a production-ready implementation or independently verified capabilities.

## Research Directions

The public introduction is a single self-contained article. Further investigations can develop independently:

- **Epistemics:** evidence, hypotheses, sufficiency, uncertainty and revision.
- **AI assets:** semantic representation and fidelity of prompts, skills, workflows and agent definitions.
- **Learning:** interactive inquiry, study materials, exercises and learner-demonstrated understanding.
- **Ruby in AI:** expressive DSL notation, interpretation, and host boundaries.
- **Evaluation:** controlled comparisons, correction recovery, reproducibility and failure analysis.

These are research directions, not promises of delivered capabilities or announcements of already-published articles.

## Origin and Authorship

ZOAT was created by Roberto Nogueira under Zoatworks. The project explores Intent-Oriented Programming (IOP) through Ruby-shaped semantic notation for LLMs.

The public documentation and Git history record the evolution of the language, its concepts, and its experiments.

## Intellectual Property

Original project materials remain the property of their respective copyright holders. Unless otherwise stated in an applicable license or notice, no additional license is granted for these materials.

Third-party materials remain subject to their respective licenses and rights. This notice does not override existing licenses or permissions.

## References

- <a href="https://www.routledge.com/Wholeness-and-the-Implicate-Order/Bohm/p/book/9780415289795"><img src="images/wholeness-and-the-implicate-order.jpg" alt="Cover of Wholeness and the Implicate Order by David Bohm" width="128" height="206" align="left" hspace="16"></a>

**David Bohm** · [*Wholeness and the Implicate Order* (1980)](https://www.routledge.com/Wholeness-and-the-Implicate-Order/Bohm/p/book/9780415289795)

Wholeness, interconnectedness, and the conceptual relationship between implicate and explicate order.

<br clear="all">

- <a href="https://books.google.com.br/books/about/A_Beginner_s_Guide_to_Constructing_the_U.html?id=3JwMAwAAQBAJ"><img src="images/schneider-book-cover.jpg" alt="Cover of A Beginner’s Guide to Constructing the Universe by Michael S. Schneider" width="128" height="165" align="left" hspace="16"></a>

**Michael S. Schneider** · [*A Beginner's Guide to Constructing the Universe* (1994)](https://books.google.com.br/books/about/A_Beginner_s_Guide_to_Constructing_the_U.html?id=3JwMAwAAQBAJ)

Mathematical archetypes, natural patterns, symmetry, geometry, and proportion.

<br clear="all">

- [ZOAT public repository](https://github.com/enogrob/project-zoat)

---

**Zoatworks — Turning Complexity into Understanding**
