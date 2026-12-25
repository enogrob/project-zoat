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
- [Experiments and Contributions](#experiments-and-contributions)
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

### Quick Start — apply the public skill

For a host that supports skills and can access GitHub, request the public
skill with this candidate ZOAT notation,

```ruby
apply_skill :"zoat-lang-iop",
  path: "https://github.com/enogrob/project-zoat/blob/main/skills/zoat-lang-iop/SKILL.md"
```

or you can copy this shorter form.

```text
Interpret ZOAT as experimental Ruby-shaped notation for Intent-Oriented
Programming. Treat 'intention' as purpose, 'inquire' as focused investigation,
'understand' as qualified understanding, 'assess' as a sufficiency check and
'explain' as a request for representation. Distinguish supported information
from assumptions, hypotheses and unknowns. Do not claim source access or
actions that did not occur. These expressions are not executable Ruby programs.
```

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

The architecture describes the three layers of responsibility. The diagram shows ZOAT Lang concepts,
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
```

### Core IOP

Core IOP describes how a purpose guides inquiry toward qualified understanding.
The following expressions are interpreted in context.

| Element&nbsp;&nbsp;&nbsp; | Role | Example |
| --- | --- | --- |
| 📖&nbsp;Explanation | Expresses understanding in a requested form | `explain :understanding, as: :study_guide` |
| 🔎&nbsp;Inquiry | Focuses questions and relevant investigation | `inquire :controllers` |
| 🎯&nbsp;Intention | States what the user wants to understand | `intention "Understand Rails routing"` |
| ⚖️&nbsp;Sufficiency | Checks whether understanding meets the intention | `assess :understanding, for: :sufficiency` |
| 🧠&nbsp;Understanding | Summarizes the current supported understanding | `understand :request_lifecycle` |

These are semantic requests, not a fixed execution pipeline. Revise the
understanding when new evidence warrants it.

<details open>
<summary>ZOAT example — Understand Rails architecture</summary>

This example shows how an intention guides inquiry, understanding, sufficiency assessment and explanation.

```ruby
intention "Understand Rails architecture"

inquire :components, :dependencies, :design_decisions

understand :architecture

assess :understanding, for: :sufficiency
explain :understanding, as: :mermaid
```

If understanding is insufficient, further inquiry can refine it before explanation.

</details>

### AI domain

The domain describes the participants and resources relevant to an intention.

For example, consider a proposed review of a Rails change. The following
roles and resources are illustrative and do not grant host capabilities.

| Element&nbsp;&nbsp;&nbsp; | Role | Example |
| --- | --- | --- |
| 🤖&nbsp;Agent | Participant with a purpose and responsibilities | `agent`, `goal`, `knows`, `scope`, `produces` |
| 📄&nbsp;Artifact | Expected output | `produces`, `explain` |
| 📌&nbsp;Event | Trigger or occurrence relevant to the work | `on` |
| 🗂️&nbsp;Memory | Context retained within a stated scope | `remembers` |
| 🔌&nbsp;MCP | Protocol connection to external tools, resources and prompts | `mcp`, `server`, `expose` |
| 🛡️&nbsp;Policy | Constraints on work | `follows`, `policy`, `prohibit`, `require_approval` |
| 📚&nbsp;RAG | Retrieval and generation using relevant source material | `rag`, `retrieve`, `generate` |
| 🧭&nbsp;Skill | Reusable specialized guidance | `apply_skill`, `skills` |
| 📚&nbsp;Source | Information to consult | `source` |
| ⚙️&nbsp;Tool | Capability needed for a task | `uses`, `tools` |
| 🔄&nbsp;Workflow | Coordination of activities | `discover`, `select`, `execute` |

These are contextual expressions. The host supplies capabilities and enforces policies.

<details>
<summary>ZOAT example — Rails architecture review</summary>

The following is illustrative, Ruby-shaped ZOAT notation. The named review
skill and repository reader must be supplied by the host. The policy describes
a constraint; the host must enforce it.

```ruby
intention "Review ownership rules in a Rails change"

source :rails_guides,
  uri: "https://guides.rubyonrails.org/"

source :proposed_change,
  text: "Project owners may edit tasks; other users may only view them."

agent :rails_reviewer do
  goal "Review ownership rules"
  knows :ruby, :rails
  uses :repository_reader
  follows :read_only_review
  prohibit :file_modification
  remembers :review_decisions, scope: :session
  produces :review_memo
end

invoke :rails_reviewer,
  with: :proposed_change,
  question: "What ownership tests should be considered?",
  as: :findings

understand :ownership_rules, from: :findings

assess :understanding, for: :sufficiency
explain :understanding, as: :review_memo
```

The review request is the event that starts this example. A workflow can
inspect the supplied change, assess risks and summarize findings. Source
access, tool use, memory and execution depend on the host. The example does
not establish that a review ran or that a memo was saved.

</details>

Interactive help explains these concepts and their context without changing
the active understanding. Try `help :architecture` or `help :intention`.
ZOAT Interactive is a conceptual grouping for help and optional review.
The optional ZOAT Reviewer is a review role, not an automatic step of help.
When separately available, request `invoke :zoat_reviewer, with: :review_target`
with an identified source. A review needs actual source content.

<details>
<summary>ZOAT example — RAG and MCP scopes</summary>

RAG (retrieval-augmented generation) is a retrieval and generation pattern in the AI domain. MCP (Model Context Protocol) connects applications to server tools, resources and prompts at the host boundary. These scopes are proposed teaching notation. The host must supply retrieval, generation and authorized connections and enforce read-only access.

```ruby
rag :rails_knowledge do
  knowledge :rails_guides, uri: "https://guides.rubyonrails.org/"
  retrieve :context, from: :rails_guides, for: :intention
  generate :answer, with: [:intention, :context]
end

mcp :rails_repository do
  server :repository_server
  expose :repository_reader
  policy :read_only
end

agent :rails_reviewer do
  goal "Review Rails architecture"
  uses :rails_knowledge, :rails_repository
  prohibit :file_modification
end
```

Try `help :rag` or `help :mcp` for read-only interactive help.

</details>

### Realization requests

`use` and `execute` can express requests to use a capability or perform work.
Their exact meaning depends on the contextual notation and host integration.
A request alone does not run an action or grant permission.

### Host realization

The host supplies the model interface, source and tool integrations,
permissions, state storage when available, and observed results for verification. MCP is one protocol for exposing server capabilities.

| Element | Role | Example |
| --- | --- | --- |
| 🔌 MCP | Model Context Protocol connection to server tools, resources and prompts | `mcp`, `server`, `expose` |

For example, describing a Rails reviewer does not grant repository access or
establish that tests ran.

Dotted arrows indicate capability requests from Core IOP and AI Domain to the host. The host determines whether and how to perform the requested work.

The layers describe responsibilities, not a mandatory execution sequence.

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

---

**Zoatworks — Turning Complexity into Understanding**

## Study Mode and ZOAT

See the [public skill introduction](skills/zoat-lang-iop/references/introduction.md#study-mode-and-learning-resources) for the three-layer mapping and a guarded learning example. Use `help :study_mode` or `help :learning_resources` for read-only guidance. Native activation depends on the host.
