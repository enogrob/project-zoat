![ZOAT — AI-Native Language](images/cover.webp)

# Project ZOAT

**ZOAT — LLM-Native. Ruby-Powered. Intent-Driven.**

> **Intention · Evolving Understanding · Coherent Realization**

ZOAT is an **experimental, LLM-native language that implements the
Intent-Oriented Programming (IOP) paradigm at the level of semantic notation**.
It uses Ruby-shaped expressions to describe intentions, inquiry, evolving
understanding and coherent realization. An LLM interprets these expressions in
context. ZOAT does not currently imply an executable Ruby runtime.

### From Ruby objects to intent

Object-Oriented Programming (OOP) and Intent-Oriented Programming (IOP) are programming paradigms.

![OOP = Data + behavior; IOP = Intention + understanding](https://raw.githubusercontent.com/enogrob/project-zoat/c7950d93d3602d4f00e06a6fbc8af0d60242eacb/images/oop-iop-comparison.svg)

Ruby's DSL tradition makes domain concepts readable through declarations.
ZOAT implements the IOP paradigm as experimental Ruby-shaped semantic notation.
An LLM interprets the expressions in context. The host supplies actual
capabilities and permissions.

**Key idea** · ZOAT implements IOP as an experimental language of intent.
The host supplies any actual tool access, execution, permissions and persistence.

## Contents

- [Getting Started](#getting-started)
- [Overview](#overview)
- [Architecture](#architecture)
- [Scope and Status](#scope-and-status)
- [Research Directions](#research-directions)
- [Origin and Authorship](#origin-and-authorship)
- [Intellectual Property](#intellectual-property)
- [References](#references)

## Getting Started

ZOAT is an experiment you can try in a conversational LLM today. You do **not** need Ruby, a parser, a special skill, or a local installation. These are candidate semantic requests interpreted by a model, not executable Ruby programs. Source access, visual rendering, memory, and actions depend on the host.

The optional [ZOAT Lang IOP skill](#optional-zoat-lang-iop-skill) adds interactive help, examples and guided learning when the host can apply it.

| Resource | Where to start |
| --- | --- |
| Public introduction and hands-on learning path | [ZOAT — The Language of Intent in the Age of AI](https://enogrob.github.io/artificial-intelligence/software-engineering/ruby/ai-native/2026/12/21/zoat-beyond-context-engineering.html) |

### Optional ZOAT Lang IOP skill

For hosts that support skills, the public [ZOAT Lang IOP](skills/zoat-lang-iop/SKILL.md)
package provides an introduction, a compact architecture view, examples and
interactive help. Supply the complete `skills/zoat-lang-iop` directory to the host.
Ask “Teach me ZOAT from beginner level” or “Help me understand Core IOP.”
The companion files must be accessible to the host. The skill is optional.

### Quick Start — start ZOAT interactive mode

For a host that can read GitHub sources, use the following conversational
notation to request the skill and enter interactive mode.

```ruby
source :project_zoat,
  uri: "https://github.com/enogrob/project-zoat",
  ref: "main", path: "skills"

apply_skill :"zoat-lang-iop",
  from: :project_zoat,
  path: "zoat-lang-iop/SKILL.md"

/zoat enter, silent: false
```

Example interactive banner

```text
🟢 ZOAT Interactive
LLM-Native · Ruby-Powered · Intent-Driven
🎯 IOP-First · Grounded in HOLOFLUX
Mode: explanatory
```

For minimal unsolicited feedback, use `/zoat enter, silent: true`.
You can then ask `help :architecture` or start with
`intention "Understand Core IOP"`.

These are conversational conventions for an LLM host. They do not install
native slash commands or start a Ruby runtime. The host must be able to read
the files and interpret the request.

For hosts without GitHub access, provide the complete
`skills/zoat-lang-iop` directory, including the companion file.

## Overview

ZOAT centers intention in AI-native work. Through dialogue, inquiry can refine
understanding as evidence, context and perspectives change. The resulting
expression should stay coherent with the original purpose and the qualified
understanding.

That understanding can inform explanations and inspectable artifacts. It may
also be reused with its context and limits. The same semantic approach can be
specialized for different knowledge domains. These capabilities remain
experimental and depend on the host.

## Architecture

ZOAT uses Ruby-shaped semantic notation for Intent-Oriented Programming. Its architecture distinguishes core intent and understanding, AI assets and their relationships, and the host capabilities that realize authorized requests. The diagram provides a compact view of these responsibilities.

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
  H --- SM(["📖 Study Mode · optional host surface"])
  D -->|includes pattern| G(["📚 RAG"])
  H --- M(["🔌 MCP"])
  D -->|uses core concepts| C
  C -.->|requests capabilities from| H
  D -.->|requests capabilities from| H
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
  style SM fill:#D6EAF8,stroke:#496F91,color:#3E342C
```

### Example

```ruby
workspace :skill_guidance do
  source :project_zoat,
    uri: "https://github.com/enogrob/project-zoat",
    ref: "main", path: "skills"

  apply_skill :"zoat-visual-mermaid",
    from: :project_zoat,
    path: "zoat-visual-mermaid/SKILL.md",
    visual_profile: :conversational,
    with: :emoticons

  intention "Understand Rails request routing"
  inquire :routing, :controllers

  understand :request_lifecycle

  assess :understanding, for: :sufficiency
  explain :understanding, as: :mermaid
end

explain :skill_guidance, as: :mermaid
```

The named workspace is proposed notation for grouping the example. The final expression requests a diagram of the workspace itself.

<details>
<summary>Output 1 — Rails request lifecycle</summary>

```ruby
explain :understanding, as: :mermaid
```

```mermaid
flowchart TD
  A(["📩 HTTP request"]) --> B(["⚙️ Rack middleware"])
  B --> C{"🧭 Rails router"}
  C -->|Route matched| D(["▶️ Controller action"])
  C -->|No match| E(["⚠️ Routing error"])
  D -->|Response| F(["📤 Response via middleware"])
  E -->|Error response| F
  F --> G(["📩 Client"])

  classDef context fill:#D6EAF8,stroke:#496F91,color:#3E342C
  classDef process fill:#CDEEE4,stroke:#317C6B,color:#3E342C
  classDef routing fill:#FFE4A8,stroke:#936600,color:#3E342C
  classDef result fill:#DDEDC0,stroke:#607C2E,color:#3E342C
  class A,G context
  class B,D process
  class C routing
  class E,F result
```

This simplified request path illustrates the understanding requested within the workspace. Application-specific routes and callbacks may change the path.

</details>

<details>
<summary>Output 2 — Skill guidance workspace</summary>

```ruby
explain :skill_guidance, as: :mermaid
```

```mermaid
flowchart TD
  subgraph W["Workspace · skill_guidance"]
    A(["📚 Source · project_zoat"]) -->|provides source| B(["🧩 Apply · zoat-visual-mermaid"])
    B -->|visual guidance for| F(["📊 Explain understanding · Mermaid"])
    C(["🎯 Intention · Rails routing"]) -->|focuses| D(["🔎 Inquire · Routing and controllers"])
    D -->|develops| E(["🧠 Understand · Request lifecycle"])
    E -->|assess| G{"⚖️ Sufficient?"}
    G -->|Needs more inquiry| D
    G -->|Sufficient or qualified| F
  end

  classDef source fill:#D6EAF8,stroke:#496F91,color:#3E342C
  classDef guidance fill:#E3D1F2,stroke:#8050A1,color:#3E342C
  classDef core fill:#FFE4A8,stroke:#936600,color:#3E342C
  classDef output fill:#DDEDC0,stroke:#607C2E,color:#3E342C
  class A source
  class B guidance
  class C,D,E,G core
  class F output
```

This diagram describes the workspace declarations and their intended relationships. The source declares the repository, ref and skills path; the skill requests the conversational profile with emoticons. The workspace is proposed notation, and the diagram does not establish that the host loaded the skill.

</details>

```ruby
explain :understanding, as: :emoticons
```

<details>
<summary>Illustrative result — emoticons</summary>

- 📩 **Request** — The client sends an HTTP request.
- 🛠️ **Middleware** — Rack components process the request.
- 🧭 **Routing** — Rails selects the matching controller action.
- ⚙️ **Controller** — The action handles the request and prepares a response.
- 📤 **Response** — The response passes back through middleware to the client.

</details>

These expressions are interpreted in context. Actual tool access and execution depend on the host.

For the detailed layers, tables, Study Mode, and worked examples, see the [complete ZOAT Lang IOP Guide](docs/zoat-lang-iop-guide.md).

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

- [ZOAT public repository](https://github.com/enogrob/project-zoat)
- [Complete ZOAT Lang IOP Guide](docs/zoat-lang-iop-guide.md)

---

**Zoatworks — Turning Complexity into Understanding**
