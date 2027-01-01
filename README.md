![ZOAT — AI-Native Language](images/cover.webp)

# Project ZOAT

**ZOAT — LLM-Native. Ruby-Powered. Intent-Driven.**

> **Intention · Evolving Understanding · Coherent Realization · Governed Language Evolution**

ZOAT is an **experimental, LLM-native language that implements the
Intent-Oriented Programming (IOP) paradigm at the level of semantic notation**.
It uses [Ruby-inspired expressions](https://www.ruby-lang.org/en/) to describe
intentions, inquiry, evolving understanding and coherent realization. An LLM interprets these expressions in
context. ZOAT is also an **evolving language**: it can identify limitations in its own notation and propose evidence-grounded extensions as needs arise. Incorporation is governed by review, validation and explicit approval. ZOAT does not currently imply an executable Ruby runtime.

### From Ruby objects to intent

Object-Oriented Programming (OOP) and Intent-Oriented Programming (IOP) are programming paradigms.

![OOP = Data + behavior; IOP = Intention + understanding](images/oop-iop-comparison.svg)

[Ruby's DSL tradition](https://www.ruby-lang.org/en/about/#blocks-a-truly-expressive-feature) makes domain concepts readable through declarations.
ZOAT implements the IOP paradigm as experimental Ruby-shaped semantic notation.
An LLM interprets the expressions in context. The host supplies actual
capabilities and permissions.

**Key idea** · ZOAT implements IOP as an experimental language of intent.
The host supplies any actual tool access, execution, permissions and persistence.

## Contents

- [Getting Started](#getting-started)
- [ZOAT in ChatGPT — announcement and DSL](resources/plugins/zoat-chatgpt/README.md)
- [Overview](#overview)
- [ZOAT encyclopedia-style overview](docs/zoat-overview.md)
- [Architecture](#architecture)
  - [Language Evolution Module](#language-evolution-module)
- [Core IOP ontology](docs/zoat-core-iop-ontology.md)
- [Source ontology](docs/zoat-source-ontology.md)
- [Catalog organization and alias resolution](docs/zoat-catalogs.md)
- [Blog editor workflow](docs/zoat-blog-editor.md)
- [Source catalog and browsing views](docs/zoat-source-catalog.md)
- [RAG catalog](docs/zoat-rag-catalog.md)
- [ZOAT and HOLOFLUX](#zoat-and-holoflux)
  - [Deep Understanding](#deep-understanding)
- [Scope and Status](#scope-and-status)
- [Research Directions](#research-directions)
- [Origin and Authorship](#origin-and-authorship)
- [License](#license)
- [References](#references)

## Domain modules

The [module catalog](catalogs/modules.zoat) indexes domain folders under [modules/](modules/README.md). Domain files contain workflows and, where relevant, their sources, RAG profiles and agents. Catalog entries with a `definition:` path point to the named declaration in the domain file. Catalogs index the definitions in the domain modules.

## Regression tests

The [documentation guide](docs/README.md) defines the English and visual conventions for updates.

The [live acceptance scenarios](modules/catalogs/tests/live_acceptance.md) and [recorded results](modules/catalogs/tests/live_results.md) cover conversational host behavior. The regression guide also explains the optional local pre-commit hook.

Run `python3 modules/catalogs/tests/run_all.py` from the repository root.
The suite requires Python 3, Git and Ruby with Minitest. See the
[regression guide](modules/catalogs/tests/README.md) for coverage, host
acceptance scenarios and ebook rights review.

## Catalog discovery

The [workflow catalog](catalogs/workflows.zoat) describes coordinated work, including `:blog_post_creation`. The [catalog guide](docs/zoat-catalogs.md) explains resolution and lists the available skills. The [source catalog](catalogs/sources.zoat) identifies this repository as `:project_zoat`. The [catalog index](catalogs/index.zoat) lists sources, agents, agent groups, RAG profiles, skills, sessions, workflows and modules. The [skill catalog](catalogs/skills.zoat) maps stable identifiers and aliases to files under `.skills/`.

```ruby
source :project_zoat,
  uri: "https://github.com/enogrob/project-zoat",
  ref: "main", catalog: "catalogs/skills.zoat"

apply_skill :zoat_lang_iop, from: :project_zoat
```

Catalog-aware hosts can resolve the canonical identifier to `SKILL.md` and read its companion files. Other hosts can open the path listed in the catalog directly. The hidden directory is not an automatic skill installation location. Existing bootstraps using `path: "skills"` should select `catalog: "catalogs/skills.zoat"` and use the canonical skill identifier. The ZIP files under `.skills/` are historical distribution snapshots.

## Getting Started

ZOAT is an experiment you can try in a conversational LLM today. You do **not** need Ruby, a parser, a special skill, or a local installation. These are candidate semantic requests interpreted by a model, not executable Ruby programs. Source access, visual rendering, memory, and actions depend on the host.

The optional [ZOAT Lang IOP skill](#optional-zoat-lang-iop-skill) adds interactive help, examples and guided learning when the host can apply it.

| Resource | Where to start |
| --- | --- |
| Public introduction and hands-on learning path | [ZOAT — The Language of Intent in the Age of AI](https://enogrob.github.io/artificial-intelligence/software-engineering/ruby/ai-native/2026/12/21/zoat-beyond-context-engineering.html) |

### ChatGPT plugin

The 🟢 [ZOAT ChatGPT plugin](https://chatgpt.com/plugins/plugins_6b32b54c1b6481918228bb17287510ea) provides a ChatGPT entry point for ZOAT guidance from the GitHub project catalog. Open the plugin page in ChatGPT to access it if available to your account. You can also use the GitHub bootstrap below.

To start using ZOAT in ChatGPT, type `@ZOAT` in the message box, select the plugin from the suggestions, and enter your request. For example, ask `@ZOAT` to explain Core IOP.

### ZOAT ChatGPT Bridge

The optional [Chrome extension](resources/extensions/zoat-chatgpt-bridge/README.md) adds an Ask ChatGPT action to code blocks on blogs you authorize. It focuses an existing ChatGPT conversation and submits the selected code on click. Installation and limitations are documented in the extension guide. It works with ChatGPT browser tabs, not the Work side panel.

### Optional ZOAT Lang IOP skill

For hosts that support skills, the public [ZOAT Lang IOP](.skills/zoat-lang-iop/SKILL.md)
package provides an introduction, a compact architecture view, examples and
interactive help. Supply the complete `.skills/zoat-lang-iop` directory to the host.
Ask “Teach me ZOAT from beginner level” or “Help me understand Core IOP.”
The companion files must be accessible to the host. The skill is optional.

### Quick Start — start ZOAT interactive mode

For an interactive experience, choose how to open ChatGPT alongside this article.

#### Option 1 — ZOAT ChatGPT Bridge

The [ZOAT ChatGPT Bridge](resources/extensions/zoat-chatgpt-bridge/README.md) can insert code blocks into an existing ChatGPT browser conversation.

1. [Download ZOAT ChatGPT Bridge ZIP](https://github.com/enogrob/project-zoat/raw/refs/heads/main/resources/extensions/zoat-chatgpt-bridge-v1.2.8.zip) and extract it.
2. Open [chrome://extensions](chrome://extensions), enable **Developer mode**, and select **Load unpacked**.
3. Choose the extracted `zoat-chatgpt-bridge-v1.2.8/` folder, which contains `manifest.json`.
4. Open the extension's **Details → Extension options** and authorize this article's blog origin.
5. After authorization, open the [ZOAT blog](https://enogrob.github.io/) or [project-zoat](https://github.com/enogrob/project-zoat) README or a Markdown guide in the first tab. Reload it.
6. Open [ChatGPT](https://chatgpt.com/) in a second browser tab and sign in if needed. Reload it after installing the bridge.
7. To see both pages, use [Chrome split view](https://support.google.com/chrome/answer/16971124). Right-click the Split view icon beside the address bar and select **Pin** if you want a toolbar button. Click it and choose the other tab. Alternatively, right-click a tab and select **Add tab to new split view**.
8. Click **Ask ChatGPT** beside a code block to insert and send it. If the chat already has a draft, review it before sending.

The bridge targets ChatGPT browser tabs. It cannot insert into the ChatGPT side panel.

#### Option 2 — ChatGPT side panel

Install the [ChatGPT Chrome extension](https://chromewebstore.google.com/detail/chatgpt/hehggadaopoacecdllhhajmbjkdcmajg), pin it from the Extensions menu, and click its icon to open the side panel. Keep this article beside the panel to explore selected passages. Copy the bootstrap below into the panel to enter ZOAT interactive mode.

For a host that can read GitHub sources, use the following conversational
notation to request the skill and enter interactive mode.

```ruby
source :project_zoat,
  uri: "https://github.com/enogrob/project-zoat",
  ref: "main", catalog: "catalogs/skills.zoat"

apply_skill :zoat_lang_iop,
  from: :project_zoat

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
`.skills/zoat-lang-iop` directory, including the companion file.

## Overview

For a concise, neutral introduction, see the [ZOAT overview](docs/zoat-overview.md).

ZOAT centers intention in AI-native work. Through dialogue, inquiry can refine
understanding as evidence, context and perspectives change. The resulting
expression should stay coherent with the original purpose and the qualified
understanding.

That understanding can inform explanations and inspectable artifacts. It may
also be reused with its context and limits. The same semantic approach can be
specialized for different knowledge domains. These capabilities remain
experimental and depend on the host.

## Architecture

The [Core IOP ontology](docs/zoat-core-iop-ontology.md) describes the concepts, relationships and interpretation constraints behind ZOAT expressions. The [source ontology](docs/zoat-source-ontology.md) describes source kinds, provenance and evidence across the same layers. The [catalog](docs/zoat-source-catalog.md) covers agent skills and broader reference sources, with specialized browsing views. These references add no runtime layer.

### Architectural intentions

ZOAT Lang IOP explores how AI assets can be described, designed and tested through programming-like notation within an LLM conversation. Existing assets can be converted into ZOAT descriptions to make their intentions, components, relationships and constraints easier to inspect. Preserve references to the original assets and identify any meaning that the description cannot capture.

| Architectural responsibility | Intention |
| --- | --- |
| Core IOP | Guide intention, inquiry, understanding, assessment and explanation. |
| AI domain | Describe existing skills, agents, sources, RAG profiles and workflows; support collaborative design and scenario-based experiments. |
| Host realization | Provide authorized tools and execution capabilities when available, and distinguish simulated results from verified actions. |
| Language Evolution | Propose and review extensions when existing notation is insufficient, with validation and explicit approval before incorporation. |

An LLM can help explore a proposed asset and simulate scenarios. Actual execution and verification depend on host capabilities and observed evidence. These intentions describe the existing architecture and introduce no additional runtime layers.

ZOAT uses Ruby-shaped semantic notation for Intent-Oriented Programming. Its architecture distinguishes core intent and understanding, AI assets and their relationships, and the host capabilities that realize authorized requests. The diagram provides a compact view of these responsibilities, including Language Evolution as a cross-cutting architectural module, not a fourth execution layer. AI assets include Sources, Skills, Agents and RAG. Agents may use skills, sources and RAG profiles. RAG profiles reference logical sources, and the host resolves private locations and checks connector permissions.

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontSize":"13px"},"flowchart":{"minNodeWidth":0,"wrappingWidth":200,"padding":8,"nodeSpacing":36,"rankSpacing":44}}}%%
flowchart TD
  C(["🎯 Core IOP"])
  D(["🧩 AI domain · AI assets"])
  U(["▶️ Use / Execute requests"])
  subgraph I["🟢 ZOAT Interactive"]
    Q(["📖 Interactive help"])
    R(["🔎 ZOAT Reviewer · optional"])
  end
  E(["🔄 Language Evolution · cross-cutting"])
  E -.->|proposes reviewed extensions| C
  E -.->|proposes reviewed extensions| D
  E -.->|proposes reviewed interface changes| H
  C -.->|language gaps| E
  D -.->|language gaps| E
  H(["⚙️ Host realization · external"])
  H ---|optional surface| SM(["📖 Study Mode · optional host surface"])
  D -->|describes| S(["📚 Sources · catalog"])
  D -->|describes| K(["🧭 Skills"])
  D -->|describes| A(["🤖 Agents"])
  D -->|includes pattern| G(["📚 RAG"])
  A -->|uses guidance| K
  A -->|consults| S
  A -->|may use| G
  G -->|references logical source| S
  S -.->|requests authorized access via binding| H
  H ---|may connect through| M(["🔌 MCP"])
  O(["🧩 Core IOP ontology"])
  C ---|conceptual reference| O
  D -->|uses core concepts| C
  C -.->|requests capabilities from| H
  D -.->|requests capabilities from| H
  Q -->|explains| C
  Q -->|explains| D
  R -->|reviews supplied representation| D
  U -->|requests capabilities from| H
  Q -->|uses available interface and context| H
  style E fill:#E3D1F2,stroke:#8050A1,color:#3E342C
  style I fill:#F5F5F2,stroke:#B8BAB4,color:#3E342C
  style S fill:#D6EAF8,stroke:#496F91,color:#3E342C
  style O fill:#FFE6A3,stroke:#936600,color:#3E342C
  style C fill:#FFE6A3,stroke:#936600,color:#3E342C
  style D fill:#CDEEE4,stroke:#317C6B,color:#3E342C
  style U fill:#E6E9ED,stroke:#657180,color:#3E342C
  style Q fill:#DDEDC0,stroke:#607C2E,color:#3E342C
  style R fill:#E3D1F2,stroke:#8050A1,color:#3E342C
  style H fill:#D6EAF8,stroke:#496F91,color:#3E342C
  style SM fill:#D6EAF8,stroke:#496F91,color:#3E342C
  style K fill:#CDEEE4,stroke:#317C6B,color:#3E342C
  style A fill:#D5D8F6,stroke:#6267A5,color:#3E342C
  style G fill:#E3D1F2,stroke:#8050A1,color:#3E342C
  style M fill:#D6EAF8,stroke:#496F91,color:#3E342C
```

### Language Evolution Module

![ZOAT three layers and Language Evolution Module](images/zoat-architecture.webp)

ZOAT is an evolving language. Its **Language Evolution Module** investigates and improves the language itself, as a concrete need arises, across Core IOP, AI Domain and Host Realization. It considers relevant syntax, operators, semantics, composition, types, control flow, modularity, concurrency, verification and execution models from Ruby and other languages and paradigms. It prefers existing expressions and the smallest useful extension.

Unlike the Intent Loop and HOLOFLUX, which develop understanding within an intention, Language Evolution examines the language used to express that intention. It does not self-modify or grant execution capabilities.

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontSize":"13px"},"flowchart":{"minNodeWidth":0,"wrappingWidth":200,"padding":8,"nodeSpacing":36,"rankSpacing":44}}}%%
flowchart TD
  G(["🔎 Identify gap"]) -->|explore| D(["🔎 Discover alternatives"])
  D -->|shape candidate| P(["📌 Propose extension"])
  P -->|evaluate| T(["🧪 Validate / trial"])
  T -->|review evidence| A{"⚖️ Approved and checks passed?"}
  A -->|Yes| I(["⚡ Incorporate and version"])
  A -->|No| R(["🔄 Revise, defer or reject"])
  R -.->|if useful| D
  I -.->|experience| G
  style D fill:#D6EAF8,stroke:#496F91,color:#3E342C
  style A fill:#E3D1F2,stroke:#8050A1,color:#3E342C
  style R fill:#E6E9ED,stroke:#657180,color:#3E342C
  style G fill:#D6EAF8,stroke:#496F91,color:#3E342C
  style P fill:#FFE6A3,stroke:#936600,color:#3E342C
  style T fill:#E3D1F2,stroke:#8050A1,color:#3E342C
  style I fill:#CDEEE4,stroke:#317C6B,color:#3E342C
```

**Implicit evolution.** During ordinary work, a repeated state handoff might expose a genuine composition gap. Check existing Ruby chaining and ZOAT expressions first. If they do not suffice, suggest a bounded candidate, continue the original intention using supported notation and preserve its evidence. No new syntax is silently activated.

**Explicit evolution.** Request discovery and a portable proposal, for example:

```ruby
evolve :zoat, explore: :pipes
```

After examining a returned proposal (replace the illustrative ID and revision with the actual record):

```ruby
evolve :zoat, action: :review, proposal: :pipe_001
evolve :zoat, action: :trial, proposal: :pipe_001, revision: 1
evolve :zoat, action: :incorporate, proposal: :pipe_001, revision: 1
```

The last expression requests incorporation of an exact reviewed candidate. It requires explicit approval, acceptance checks, syntax validation where applicable, an authorized repository write and read-back verification. Without these, the proposal remains unincorporated. `evolve :zoat, action: :export, proposal: :pipe_001` returns a portable record; it does not save it automatically.

See [Language Evolution in the learning guide](docs/zoat-lang-iop-guide.md#language-evolution-module), the [proposal template](modules/zoat/examples/proposal-template.md), and the [canonical module](.skills/zoat-lang-iop/language-evolution.zoat). Start with `help :evolution`.

### Named RAG collections

The [RAG catalog](catalogs/rags.zoat) connects `:krishnamurti` to `:krishnamurti_collection` and `:calibre` to `:calibre_drive`. Both logical sources declare `provider: :google_drive` in the [source catalog](catalogs/sources.zoat). Supply the folder URLs privately in `src/sources.zoat`.

```ruby
list :talks, rag: :krishnamurti

list :ebooks, rag: :calibre
```

The host resolves the source identifier and private location, then checks authorized Drive access. If the location is missing, ask for it. Saving requires private persistent storage and user authorization. See the [RAG guide](docs/zoat-rag-catalog.md) for the resolution flow.

### Source browsing

Use `sources as: :views` to list the specialized views. The commands `skills`, `books`, `docs`, `papers`, `specs`, `tools`, `plugins`, `agents` and `mcp_servers` share the unified catalog and source options.

```ruby
docs domain: :rails
```

```ruby
books action: :discover, for: :cosmology, scope: :available
```

See the [source catalog guide](docs/zoat-source-catalog.md#browse-source-views) for mappings and limitations. Browsing does not execute tools or apply skills.

### Example

```ruby
source :project_zoat,
  uri: "https://github.com/enogrob/project-zoat",
  ref: "main", catalog: "catalogs/skills.zoat"

apply_skill :zoat_visual_mermaid,
  from: :project_zoat,
  visual_profile: :conversational,
  with: :emoticons

intention "Understand Rails request routing"
inquire :routing, :controllers

understand :request_lifecycle

assess :understanding, for: :sufficiency
explain :understanding, as: :mermaid
```

<details>
<summary>Rails request lifecycle — Mermaid output</summary>

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontSize":"13px"},"flowchart":{"minNodeWidth":0,"wrappingWidth":200,"padding":8,"nodeSpacing":36,"rankSpacing":44}}}%%
flowchart TD
  A(["📩 Request"]) --> B(["⚙️ Rack"])
  B --> C{"🧭 Router"}
  C -->|Match| D(["▶️ Controller"])
  C -->|No match| E(["⚠️ Routing error"])
  D --> F(["📤 Response"])
  E --> F

  classDef context fill:#D6EAF8,stroke:#496F91,color:#3E342C
  classDef process fill:#CDEEE4,stroke:#317C6B,color:#3E342C
  classDef routing fill:#FFE6A3,stroke:#936600,color:#3E342C
  classDef error fill:#F5C6BD,stroke:#A84B3D,color:#3E342C
  class A,F context
  class B,D process
  class C routing
  class E error
```

This illustrative path shows routing through Rack to a controller or a routing error. Middleware may return early, and callbacks may alter the response.

</details>

For the detailed layers, tables, Study Mode, and worked examples, see:  
🟢 [complete ZOAT Lang IOP Guide](https://github.com/enogrob/project-zoat/blob/main/docs/zoat-lang-iop-guide.md).

## ZOAT and HOLOFLUX

![Intent-Guided Inquiry](images/context-zoat-holoflux-illustrated.webp)

ZOAT expresses intent and evolving understanding through Ruby-shaped semantic notation. Its optional [HOLOFLUX skill](.skills/zoat-holoflux/README.md) adds a relational approach to inquiry, helping a learner revisit assumptions and express a qualified understanding as evidence changes.

HOLOFLUX in ZOAT is conversational guidance. The broader [HOLOFLUX project](https://github.com/enogrob/project-holoflux#zoat-and-holoflux) explores meaning across representations and includes an experimental Ruby runtime for bounded epistemic work. The ZOAT skill does not establish integration with that runtime.

### Example — understanding Rails request routing

Load the HOLOFLUX skill. It requests ZOAT Lang IOP first if needed.

```ruby
source :project_zoat,
  uri: "https://github.com/enogrob/project-zoat",
  ref: "main", catalog: "catalogs/skills.zoat"

apply_skill :zoat_holoflux,
  from: :project_zoat
```

```ruby
intention "Understand how Rails routes an HTTP request"

@rails_routing = implicate :request_routing

# Checkpoint 1 — record the initial understanding in the conversation.
@rails_routing.show

@rails_routing.holoflux
@rails_routing.step(:complete)

# Checkpoint 2 — record the understanding after inquiry.
@rails_routing.show

assess :understanding, for: :sufficiency
explicate :understanding, as: :mermaid, when: :sufficient

evaluate :understanding,
  with: :evolution,
  from: :previous,
  to: :current
```

The two `show` requests expose the initial and subsequent understanding. Preserve both outputs in the conversation or host storage for comparison. If the baseline is unavailable, evolution is `:indeterminate`. Evaluation considers the quality of change and claim support separately.

This example illustrates the proposed method-style interface. The LLM interprets the notation; the methods are not a Ruby runtime API.

See the [HOLOFLUX assistance](.skills/zoat-holoflux/holoflux-assistance.zoat) and [canonical contract](.skills/zoat-holoflux/holoflux.zoat).

### Deep Understanding

Deep Understanding is the continuous reconstruction of the whole through active investigation of what remains unknown. With the HOLOFLUX skill loaded, the optional experimental profile investigates consequential unknowns, propagates evidence-supported corrections and preserves unresolved gaps. The canonical profile remains the default for ordinary HOLOFLUX requests.

#### Declarative notation — recommended

```ruby
intention "Understand how Rails routes an HTTP request"

deep_understand :request_routing

explicate :understanding, as: :mermaid
```

The declarative operation implicitly constitutes an implicate order, activates HOLOFLUX with the deep understanding profile, defaults to the `:complete` path (23 inquiries) and assesses sufficiency. An explicit `path:` option can override this default; ordinary HOLOFLUX retains canonical path selection. Explication must disclose any remaining limitations.

#### Implicate Order notation — explicit control

```ruby
intention "Understand how Rails routes an HTTP request"

@rails_routing = implicate :request_routing

@rails_routing.show

@rails_routing.holoflux(with: :deep_understanding)
@rails_routing.step(:complete)

@rails_routing.show

assess :understanding, for: :sufficiency

explicate :understanding,
  as: :mermaid,
  when: :sufficient

evaluate :understanding,
  with: :evolution,
  from: :previous,
  to: :current
```

Both forms share the intended investigative semantics. Both examples use the complete path. The explicit form requests visible checkpoints and comparative evaluation; the declarative form does not automatically request comparative evaluation. All canonical inquiry identities and paths are preserved.

These are LLM-interpreted semantic requests, not executable Ruby methods. Behavioral equivalence under matched conditions and improvements in understanding remain to be validated. See the [HOLOFLUX documentation](.skills/zoat-holoflux/holoflux.md) and [skill entry](.skills/zoat-holoflux/SKILL.md).

## Source ontology

The [source ontology](docs/zoat-source-ontology.md) describes source kinds, formats, locations, roles, access and provenance across the existing layers. It explains how material can support an intention through inquiry and evidence. The [agent skills catalog](docs/zoat-source-catalog.md) remains a curated collection within this broader model.

## Agent Skills source catalog

Use `sources` to discover repositories and `skills` to list cataloged candidates with the optional ZOAT Lang IOP guidance. The [source catalog guide](docs/zoat-source-catalog.md) includes usage, pinned references and verification steps.

## Scope and Status

ZOAT is an **experimental semantic language project**. This public overview presents its vision, core concepts and intended characteristics. It does not imply a production-ready implementation or independently verified capabilities.

## Research Directions

The public introduction is a single self-contained article. Further investigations can develop independently:

- **Epistemics:** evidence, hypotheses, sufficiency, uncertainty and revision.
- **AI assets:** semantic representation and fidelity of prompts, skills, workflows and agent definitions.
- **Learning:** interactive inquiry, study materials, exercises and learner-demonstrated understanding.
- **Ruby in AI:** expressive DSL notation, interpretation, and host boundaries.
- **Language evolution:** need-driven, comparative research into language constructs and governed extensions, with observable acceptance checks and versioned proposals.
- **Evaluation:** controlled comparisons, correction recovery, reproducibility and failure analysis.

These are research directions, not promises of delivered capabilities or announcements of already-published articles.

## Origin and Authorship

ZOAT was created by Roberto Nogueira under Zoatworks. The project explores Intent-Oriented Programming (IOP) through Ruby-shaped semantic notation for LLMs.

The public documentation and Git history record the evolution of the language, its concepts, and its experiments.

## License

Original materials in this repository, including ZOAT skills, `.zoat` files, documentation and examples, are licensed under the [Apache License 2.0](LICENSE), unless otherwise indicated.

Third-party materials remain subject to their respective licenses. The license does not grant rights to use project names or trademarks beyond the terms stated in the license.

ZOAT is experimental and its vocabulary may change. See [Scope and Status](#scope-and-status).

## References

- [ZOAT public repository](https://github.com/enogrob/project-zoat)
- [ZOAT (programming language) — Wikipedia draft](https://en.wikipedia.org/wiki/Draft:ZOAT_(programming_language)) (submitted for review)
- [Complete ZOAT Lang IOP Guide](docs/zoat-lang-iop-guide.md)
- [Source catalog](docs/zoat-source-catalog.md)
- [ZOAT Agent Catalog](docs/zoat-agent-catalog.md)
- [ZOAT RAG Catalog](docs/zoat-rag-catalog.md)

---

Crafted (c) 2026 by Zoatworks - **Turning Complexity into Understanding**
