![ZOAT — AI-Native Language](images/cover.webp)

# Project ZOAT

**ZOAT — LLM-Native. Ruby-Powered. Intent-Driven.**

> **Intention · Evolving Understanding · Coherent Realization**

ZOAT is an **experimental, LLM-native language** for Intent-Oriented Programming (IOP). It explores how intentions, context, evolving understanding, and domain-specific knowledge can be expressed in coherent, inspectable forms.

## Contents

- [Getting Started](#getting-started)
- [Overview](#overview)
- [Key Characteristics](#key-characteristics)
- [Architecture](#architecture)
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

### Quick Start — apply the public skill

For a host that supports skills and can access GitHub, request the public
skill with this candidate ZOAT notation.

```ruby
apply_skill :"zoat-lang-iop",
  path: "https://github.com/enogrob/project-zoat/blob/main/skills/zoat-lang-iop/SKILL.md"
```

The host must also be able to read the companion files. If it cannot access
the URL, supply the complete `skills/zoat-lang-iop` directory directly.
This notation does not install a native command.

Once the skill is available, try `learn :zoat, from: :beginner` or
`help :architecture`.

## Overview

ZOAT places **intention at the center** of a semantic approach to AI-native work. Understanding can evolve as evidence, context, and questions change. Coherent realization seeks to preserve meaningful relationships between what is intended, what is understood, and what is expressed.

The project explores a reusable semantic foundation across different subject areas and applications.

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

## Architecture

The [ZOAT Lang IOP Guide](https://github.com/ezoatworks/zoat/blob/main/docs/zoat-lang-iop-guide.md#architecture-and-learning-path)
describes three layers of responsibility. The diagram shows ZOAT Lang concepts,
interactive assistance and realization requests alongside the external host.

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontSize":"13px"},"flowchart":{"minNodeWidth":0,"wrappingWidth":200,"padding":8}}}%%
flowchart TD
  C(["🎯 Core IOP"])
  D(["🧩 AI domain"])
  U(["▶️ Use / Execute requests"])
  subgraph I["ZOAT Interactive"]
    Q(["📖 Interactive help"])
    R(["🔍 ZOAT Reviewer · optional"])
  end
  H(["⚙️ Host realization · external"])
  D -->|uses core concepts| C
  Q -->|explains| C
  Q -->|explains| D
  R -->|reviews supplied representation| D
  U -->|requests capabilities from| H
  Q -->|uses available interface and context| H
  style I fill:#F5F5F2,stroke:#B8BAB4,color:#3E342C
  style C fill:#FFE4A8,stroke:#936600,color:#3E342C
  style D fill:#CDEEE4,stroke:#317C6B,color:#3E342C
  style U fill:#E6E9ED,stroke:#657180,color:#3E342C
  style Q fill:#DDEDC0,stroke:#607C2E,color:#3E342C
  style R fill:#E3D1F2,stroke:#8050A1,color:#3E342C
  style H fill:#D6EAF8,stroke:#496F91,color:#3E342C
```

### Core IOP

Core IOP describes how a purpose guides inquiry toward qualified understanding.
The following expressions are interpreted in context.

| Element | Role | Example |
| --- | --- | --- |
| 🎯 Intention | States what the user wants to understand | `intention "Understand Rails routing"` |
| 🔎 Inquiry | Focuses questions and relevant investigation | `inquire :controllers` |
| 🧠 Understanding | Summarizes the current supported understanding | `understand :request_lifecycle` |
| ⚖️ Sufficiency | Checks whether understanding meets the intention | `assess :understanding, for: :sufficiency` |
| 📖 Explanation | Expresses understanding in a requested form | `explain :understanding, as: :study_guide` |

These are semantic requests, not a fixed execution pipeline. Revise the
understanding when new evidence warrants it.

### AI domain

The domain describes the participants and resources relevant to an intention.

| Element | Role |
| --- | --- |
| 🤖 Agent | Participant with a purpose and responsibilities |
| 🧭 Skill | Reusable specialized guidance |
| 📚 Source | Information to consult |
| ⚙️ Tool | Capability needed for a task |
| 🛡️ Policy | Constraints on work |
| 🗂️ Memory | Context retained within a stated scope |
| 🔄 Workflow | Coordination of activities |
| 📄 Artifact | Expected output |
| 📌 Event | Trigger or occurrence relevant to the work |

Interactive help explains these concepts and their context without changing
the active understanding. Try `help :architecture` or `help :intention`.
ZOAT Interactive is a conceptual grouping for help and optional review.
The optional ZOAT Reviewer is a review role, not an automatic step of help.
When separately available, request `invoke :zoat_reviewer, with: :review_target`
with an identified source. A review needs actual source content.

### Realization requests

`use` and `execute` can express requests to use a capability or perform work.
Their exact meaning depends on the contextual notation and host integration.
A request alone does not run an action or grant permission.

### Host realization

The host supplies the model interface, source and tool integrations,
permissions, state storage when available, and observed results for verification.
For example, describing a Rails reviewer does not grant repository access or
establish that tests ran.

The layers describe responsibilities, not a mandatory execution sequence.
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
