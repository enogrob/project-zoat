# ZOAT Lang IOP — Interactive Learning Guide

See the [catalog organization and resolution guide](zoat-catalogs.md).

![ZOAT Lang IOP interactive learning guide cover showing Core IOP, AI Domain and Host Realization](../images/zoat-lang-iop-guide-cover.webp)

Learn ZOAT one conversation at a time, from your first intention to source-grounded agent collaboration and evidence-based evaluation. Work through the lessons in order or use the contents to revisit a topic.

> **Learning contract** · The public [ZOAT Lang IOP skill](https://github.com/enogrob/project-zoat/blob/main/.skills/zoat-lang-iop/SKILL.md) and its [companion guidance](https://github.com/enogrob/project-zoat/blob/main/.skills/zoat-lang-iop/iop-language-assistance.zoat) are the starting point for this guide. Check the [project README](https://github.com/enogrob/project-zoat#quick-start--start-zoat-interactive-mode) for the current Quick Start. The guide is teaching material; report discrepancies with the living specification.

## Contents

- [Start here](#start-here)
- [Learning map](#learning-map)
- [Architecture and learning path](#architecture-and-learning-path)
  - [Construct contracts](#construct-contracts)
  - [Language Evolution Module](#language-evolution-module)
- [Core IOP ontology](zoat-core-iop-ontology.md)
- [Agent Skills source catalog](zoat-source-catalog.md)
- [Source ontology](zoat-source-ontology.md)
- [How to practice](#how-to-practice)
- [Level 1 — First conversations](#level-1--first-conversations)
- [Level 2 — Evidence and revision](#level-2--evidence-and-revision)
- [Level 3 — Sources and skills](#level-3--sources-and-skills)
- [Level 4 — AI assets and collaboration](#level-4--ai-assets-and-collaboration)
- [RAG and MCP scopes](#rag-and-mcp-scopes)
- [Level 5 — Host realization and governance](#level-5--host-realization-and-governance)
- [Level 6 — Advanced inquiry and evaluation](#level-6--advanced-inquiry-and-evaluation)
- [Level 7 — Applied projects](#level-7--applied-projects)
- [Continuous case study](#continuous-case-study--projects-and-tasks)
- [Interactive help and vocabulary](#interactive-help-and-vocabulary)
- [Explore examples and catalogs](#explore-examples-and-catalogs)
- [Visualizing a skill's complete architecture](#visualizing-a-skills-complete-architecture)
- [Memory and recall](#memory-and-recall)
- [Discovery sessions and memory](#discovery-sessions-and-memory)
- [Learning checkpoints](#learning-checkpoints)
- [References](#references)

## Start here

### Quick Start — public project

For a better interactive experience, install the [ChatGPT Chrome extension](https://chromewebstore.google.com/detail/chatgpt/hehggadaopoacecdllhhajmbjkdcmajg) and open it alongside this article.

1. Add the extension to Chrome.
2. Open the Extensions menu and pin ChatGPT to the toolbar.
3. Click the pinned ChatGPT icon to open the side panel.
4. Keep this article open beside the chat. You can select passages and explore them in the conversation.
5. Paste the bootstrap below into the chat to enter ZOAT interactive mode.

For a host that can read GitHub, request the public skill and enter the interactive conversation using the same project reference as the [README](https://github.com/enogrob/project-zoat#quick-start--start-zoat-interactive-mode).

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

Use `/zoat enter, silent: true` for minimal unsolicited feedback. Ask `help :architecture` or start with `intention "Understand Core IOP"`.

These are conversational conventions, not installed native commands. The host must read `SKILL.md` and its companion. If it cannot access GitHub, supply the complete `.skills/zoat-lang-iop` directory when authorized. Ask what was actually read; a banner alone does not prove access or runtime activation.

<details>
<summary>Alternative — host without skill support</summary>

```text
Teach me using the ZOAT guide I supplied. Start with intention,
ask one question at a time, wait for my answer and give feedback.
Tell me which material you can access and what remains unavailable.
```

This requests conversational tutoring using the supplied material. It does not install a skill or activate a native study interface.

</details>

## Learning map

Choose a starting point or follow the levels in order. Each level ends with a learning check. The [continuous Rails case](#continuous-case-study--projects-and-tasks) connects all three architectural layers.

| Level | Focus | Evidence of learning |
| --- | --- | --- |
| [1. First conversations](#level-1--first-conversations) | Write an intention and distinguish inquiry, understanding, assessment and explanation. | A focused account of how a Rails request reaches a controller. |
| [2. Evidence and revision](#level-2--evidence-and-revision) | Separate a reported observation, a hypothesis and supporting evidence; revise a claim when its source changes. | A qualified diagnosis of a checkout latency report. |
| [3. Sources and skills](#level-3--sources-and-skills) | Declare a source, inspect access and request relevant guidance. | A source-grounded explanation of Rails routing. |
| [4. AI assets and collaboration](#level-4--ai-assets-and-collaboration) | Describe roles, source scope and handoffs; justify specialist selection. | A bounded Rails review with named responsibilities. |
| [5. Host realization and governance](#level-5--host-realization-and-governance) | Distinguish requested actions, authorization, executed checks and observed receipts. | A release review that identifies its permission and evidence gaps. |
| [6. Advanced inquiry and evaluation](#level-6--advanced-inquiry-and-evaluation) | Compare alternatives using matched inputs, criteria and traceable evidence. | A bounded comparison with explicit limitations. |
| [7. Applied projects](#level-7--applied-projects) | Combine intention, sources, roles, constraints and validation into a coherent project inquiry. | A reviewable project plan with acceptance criteria and unresolved questions. |

## Architecture and learning path

ZOAT explores Intent-Oriented Programming (IOP) through Ruby-shaped expressions interpreted in context by an LLM. The architecture below separates three teaching layers. Each layer answers a different question.

| Layer | Question | Main elements |
| --- | --- | --- |
| 1. Core IOP | What do we want to understand? | Intention, inquiry, understanding, sufficiency, explanation |
| 2. AI domain | What participants and resources does the task describe? | Agents, skills, sources, tools, policies, memory, workflows, artifacts and events |
| 3. Host realization | What can actually happen, under whose authority? | Model interface, source access, tool adapters, permissions, state storage, execution and receipts |

The layers describe responsibilities. They do not require three separate services or a fixed execution sequence. Language Evolution is a cross-cutting module that can propose improvements across the layers; it is not a fourth execution layer. The host can interpret a request conversationally without executing an operational action.

### Architecture overview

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

This architecture view follows the project README. The [source ontology](zoat-source-ontology.md) describes source kinds, roles and provenance. The agent-skill catalog is one collection of sources. Core IOP and the AI domain can request host capabilities. Interactive help and optional review explain or inspect the representation. The AI domain includes Sources, Skills, Agents and RAG. Agents may consult sources, use skill guidance and select RAG profiles. RAG profiles reference logical sources. The host resolves private locations and checks connector permissions. Dotted request edges do not establish execution. Language Evolution feedback identifies potential gaps and proposes reviewed changes; it never grants host capabilities. Expand the diagrams below for layer detail.

### Architectural intentions

ZOAT Lang IOP explores how AI assets can be described, designed and tested through programming-like notation within an LLM conversation. Existing assets can be converted into ZOAT descriptions to make their intentions, components, relationships and constraints easier to inspect. Preserve references to the original assets and identify any meaning that the description cannot capture.

| Architectural responsibility | Intention |
| --- | --- |
| Core IOP | Guide intention, inquiry, understanding, assessment and explanation. |
| AI domain | Describe existing skills, agents, sources, RAG profiles and workflows; support collaborative design and scenario-based experiments. |
| Host realization | Provide authorized tools and execution capabilities when available, and distinguish simulated results from verified actions. |
| Language Evolution | Propose and review extensions when existing notation is insufficient, with validation and explicit approval before incorporation. |

An LLM can help explore a proposed asset and simulate scenarios. Actual execution and verification depend on host capabilities and observed evidence. These intentions describe the existing architecture and introduce no additional runtime layers.

### Layer 1 — Core IOP

The [Core IOP ontology](zoat-core-iop-ontology.md) makes the concepts and relationships in this layer explicit. For ordinary use, multiple `understand` expressions contribute to one evolving understanding scoped to the active intention. The ontology also describes evidence, sufficiency and host boundaries.

Core IOP organizes the work of developing **qualified understanding for a human intention**. The expressions below are interpreted in context. They describe semantic responsibilities and do not prescribe a fixed runtime pipeline.

<details>
<summary>Detailed diagram — Core IOP</summary>

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontSize":"13px"},"flowchart":{"minNodeWidth":0,"wrappingWidth":200,"padding":8,"nodeSpacing":36,"rankSpacing":44}}}%%
flowchart TD
  I(["🎯 Intention"]) -->|frames| Q(["🔎 Inquiry"])
  Q -->|informs| U(["🧠 Understanding"])
  U -->|assessed by| A(["⚖️ Sufficiency"])
  U -->|represented by| E(["📖 Explanation"])
  classDef context fill:#D6EAF8,stroke:#496F91,color:#3E342C
  classDef understanding fill:#DDEDC0,stroke:#607C2E,color:#3E342C
  classDef output fill:#E3D1F2,stroke:#8050A1,color:#3E342C
  class I,Q context
  class U,A understanding
  classDef evidence fill:#E8DDF5,stroke:#A68BC4,color:#3E342C
  class E evidence
```

</details>

The five responsibilities are related without requiring a fixed execution order. Inquiry can examine observations and hypotheses; evidence can support or challenge claims, and revision can change understanding. Sufficiency depends on the intention and may leave unknowns open. The table below explains each element.

#### Core responsibilities

| Element | Meaning | Candidate expressions | Example |
| --- | --- | --- | --- |
| 💬&nbsp;Claim | A proposition whose support can be examined | A statement in context | Only owners may edit tasks |
| 🔬&nbsp;Evidence | Material supporting or challenging a specific claim | `require_evidence`, `observe` | A passing test report |
| 📖&nbsp;Explanation | A requested representation of understanding | `explain` | A Rails request diagram |
| 💭&nbsp;Hypothesis | A provisional explanation | `hypothesize` | A missing ownership check |
| 🔎&nbsp;Inquiry | Focused questions and missing relationships | `inquire` | Which route handles the request? |
| 🎯&nbsp;Intention | Purpose, scope and constraints | `intention` | Understand Rails routing |
| 👁️&nbsp;Observation | What was seen or reported, with provenance | `observe` | A test returned 403 |
| 🔄&nbsp;Revision | A traceable change to an earlier assertion | `correct` | Correct an earlier assumption |
| ⚖️&nbsp;Sufficiency | Adequacy for the original purpose | `assess` | Decide whether evidence is adequate |
| 🧠&nbsp;Understanding | A synthesis with support and unknowns | `understand`, `:understanding` | Summarize the supported access rule |

The first five conversational expressions to learn are `intention`, `inquire`, `understand`, `assess` and `explain`. The other expressions help qualify or revise the inquiry. Claims and evidence are concepts that can be expressed in ordinary language without introducing a new constructor.

#### Explore each responsibility

Expand an element for a copyable example and learning check. Entries follow the table order.

<details>
<summary>💬 Claim</summary>

A claim is a proposition to examine. This example supplies a claim without establishing it.

```ruby
intention "Review task ownership"

claim "Only project owners can edit tasks",
  id: :owner_rule, source: :specification

require_evidence :owner_rule
```

</details>

<details>
<summary>🔬 Evidence</summary>

Identify material that could support or challenge a particular claim. This is a request for evidence.

```ruby
intention "Assess the ownership rule"

require_evidence :owner_rule,
  from: :cross_user_test_results
```

</details>

<details>
<summary>📖 Explanation — choose a representation</summary>

`explain :understanding` requests a representation of the current qualified understanding. The reference needs an identifiable subject in the accessible conversation. Establish an intention and inquiry if none is available.

```ruby
explain :understanding, as: :text
```

```ruby
explain :understanding, as: :mermaid
```

```ruby
explain :understanding, as: :zoat
```

These requests should preserve the relevant relationships, evidence and unknowns. A representation does not itself revise understanding. Mermaid source does not establish a rendered diagram or saved file.

**Try this** · Request text and Mermaid in separate turns. Which qualifications must both preserve?

</details>

<details>
<summary>💭 Hypothesis</summary>

Keep a possible cause provisional until the relevant evidence is available.

```ruby
hypothesize "A missing ownership check caused the failure",
  id: :ownership_gap

inquire :authorization_trace
```

</details>

<details>
<summary>🔎 Inquiry — focus the questions</summary>

Inquiry identifies relationships and gaps worth investigating for the intention. Narrow a broad topic to questions that can be answered from available sources.

```ruby
intention "Understand Rails request routing"

inquire :routes, :controllers

understand :request_lifecycle

```

For the 404 diagnosis, ask for the request method and path, the relevant route definitions and any available routing logs. Record what is missing. New evidence can redirect the inquiry.

**Try this** · Which question would distinguish an incorrect HTTP verb from a missing route?

</details>

<details>
<summary>🎯 Intention — establish purpose and scope</summary>

An intention tells the model why the inquiry matters. Include the subject, desired outcome and constraints that materially affect the answer.

```ruby
intention "Understand how Rails routes an HTTP request"
```

For a diagnosis, the purpose changes and so does the evidence needed.

```ruby
intention "Understand why POST /projects returns 404",
  kind: :epistemic
```

The candidate `kind:` distinguishes an inquiry from an operational goal such as preparing a fix. A request to change a production application still needs separate authorization.

**Try this** · Rewrite the second intention for someone learning Rails routing. What would count as a useful answer?

</details>

<details>
<summary>👁️ Observation</summary>

Record what a source reports and preserve its scope.

```ruby
observe "The request returned 403",
  source: :sample_request_log, revision: :test_run_a
```

</details>

<details>
<summary>🔄 Revision</summary>

Correct a particular report while retaining its earlier scope.

```ruby
observe "Project access failed", id: :O1, source: :report_v1

correct :O1, to: "Task access failed",
  reason: :resource_label_error, source: :report_v2
```

**Combined example — evidence and revision**

Use these fictional reports as exercise inputs. A source declaration or report is not independent verification.

```ruby
observe "Checkout p95 rose before deployment",
  id: :O1, source: :report_v1

correct :O1,
  to: "Search p95 rose before deployment",
  reason: :endpoint_label_error,
  source: :report_v2
```

Retain the earlier assertion as superseded. The corrected report concerns Search. Checkout latency remains unknown from these reports. In a real inquiry, inspect both report versions and their time ranges.

**Try this** · Which claim lost support? What source would you need to answer the Checkout question?

</details>

<details>
<summary>⚖️ Sufficiency — judge adequacy for the purpose</summary>

Assess whether the current understanding answers the original question with the support that purpose requires. Reporting a symptom may be possible while diagnosing its cause remains blocked.

```ruby
assess :understanding, for: :sufficiency
```

If a useful question remains and evidence is accessible, return to inquiry. If evidence is unavailable, report the unresolved question and why it remains open. Ending a round does not establish the missing claim.

**Try this** · Compare sufficiency for describing a latency increase and for proving its cause.

</details>

<details>
<summary>🧠 Understanding — connect findings and qualify claims</summary>

Understanding connects findings to the intention, including their support and remaining uncertainty. An observation records what was seen or reported. Evidence bears on a specific claim. A hypothesis offers a provisional explanation.

```ruby
intention "Understand a checkout latency increase"

hypothesize "A database query contributed to the increase"
inquire :request_metrics, :query_traces

understand :latency_regression

```

No metrics or traces are supplied in this example. The query remains a hypothesis. Even a confirmed latency increase would not establish its cause by itself.

**Try this** · Name one observation that would support the hypothesis and one that would challenge it.

</details>

#### Read the whole conversation

```ruby
intention "Understand Rails request routing"

inquire :routes, :controllers

understand :request_lifecycle

assess :understanding, for: :sufficiency
explain :understanding, as: :text
```

Read each expression as a contribution to the intention. In an interactive session, send the expressions separately and inspect each response. Ask for a concrete request example when a relationship is unclear.

**Learning check** · Explain the difference between an intention, a hypothesis and evidence. Then write one assessment request for your own example.

### Layer 2 — AI assets and their relationships

<details>
<summary>Detailed diagram — AI assets and their relationships</summary>

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontSize":"13px"},"flowchart":{"minNodeWidth":0,"wrappingWidth":200,"padding":8,"nodeSpacing":36,"rankSpacing":44}}}%%
flowchart TD
  I(["🎯 Task intention"]) -->|frames| A(["🤖 Agent role"])
  A -->|requests guidance| S(["🧭 Skill"])
  A -->|consults when relevant| R(["📚 Source"])
  R -->|may provide| E(["🔬 Evidence"])
  A -->|requests capability| T(["⚙️ Tool"])
  A -->|uses scoped context| M(["🗂️ Memory"])
  P(["🛡️ Policy"]) -. governs .-> A
  A -->|declares output| O(["📄 Artifact"])
  A -->|may use| G(["📚 RAG pattern"])
  G -->|references logical source| R
  A -->|may coordinate via| W(["🔄 Workflow"])
  A -->|may request connection| X(["🔌 MCP"])
  X -->|exposes available| T
  classDef context fill:#D6EAF8,stroke:#496F91,color:#3E342C
  classDef guidance fill:#CDEEE4,stroke:#317C6B,color:#3E342C
  classDef governance fill:#FFE6A3,stroke:#936600,color:#3E342C
  classDef output fill:#E3D1F2,stroke:#8050A1,color:#3E342C
  class I,A,R,T,M context
  class E output
  class S,W,G,X guidance
  class P governance
  class O output
```

</details>

The relationships are illustrative. A workflow may coordinate several agents, and a skill may require a tool. A source identifies material that may provide evidence. A skill provides specialized guidance. Neither establishes tool access. The [source ontology](zoat-source-ontology.md) describes provenance and access separately.

| Element&nbsp;&nbsp;&nbsp; | Meaning | Candidate expressions | Example |
| --- | --- | --- | --- |
| 🤖&nbsp;Agent | Participant with a purpose and bounded responsibilities | `agent`, `goal`, `knows`, `scope` | Rails reviewer |
| 📦&nbsp;Artifact | Expected deliverable | `produces`, `explain` | Review memo |
| ⚖️&nbsp;Evaluation | Judgment against defined criteria | `assess` | Review adequacy |
| 📌&nbsp;Event | A source-defined trigger | `on` | A reported issue |
| 🔬&nbsp;Evidence | Observations supporting or challenging a claim | `observe`, `require_evidence` | Test results |
| 🔌&nbsp;MCP | Protocol connection to external tools, resources and prompts | `mcp`, `server`, `expose` | Read-only repository connection |
| 🗂️&nbsp;Memory | Retained context with a stated scope | `remembers` | Decisions in a project |
| 🛡️&nbsp;Policy | Rules and decision boundaries | `follows`, `policy`, `require_approval` | Require release approval |
| 📚&nbsp;RAG | Retrieval and generation using relevant source material | `rag`, `retrieve`, `generate` | Rails Guides review |
| 🧭&nbsp;Skill | Reusable specialized guidance | `apply_skill`, `skills` | Architecture review guidance |
| 📚&nbsp;Source | Identified information and provenance | `source`, `sources`, `recall` | Rails Guides |
| ⚙️&nbsp;Tool | Capability supplied through an integration | `uses`, `tools` | Read a pull request |
| 🔁&nbsp;Workflow | Coordination, dependencies and transfers | `discover`, `select`, `execute`, `hands_off_to` | Review then hand off |

These expressions are contextual candidates. A source may define additional forms. Universal `tool do`, `policy do`, `memory do` and `workflow do` constructors are not established by this diagram.

#### Explore each AI asset

Expand an element for a practical example and learning check. Entries follow the table order. The host must supply actual access and execution.

<details>
<summary>🤖 Agent</summary>

Define a participant with a goal and bounded responsibility. The role is a conversational description. Independent execution requires host support.

```ruby
agent :rails_reviewer do
  goal "Review Rails ownership rules"
  knows :ruby, :rails
  scope :architecture_review
  produces :review_memo
end

invoke :rails_reviewer,
  question: "What should ownership tests cover?"
```

**Try this** · What does the reviewer own, and which decision still needs human approval?

</details>

<details>
<summary>📦 Artifact</summary>

An artifact is an expected deliverable. `produces` describes the output contract. A separate save request needs a bound artifact and an authorized destination.

```ruby
agent :reviewer do
  produces :review_memo
end

explain :understanding, as: :review_memo
save :review_memo, to: "review.md"
```

**Try this** · Which evidence confirms that review.md was written?

</details>

<details>
<summary>⚖️ Evaluation</summary>

Evaluation judges a subject against criteria. State the purpose and inspect evidence for each criterion. A proposed check does not establish a passing result.

```ruby
intention "Assess the review memo"

assess :review_memo,
  for: :accuracy, :source_coverage

explain :understanding, as: :report
```

**Try this** · Which criterion cannot be assessed if the source material is missing?

</details>

<details>
<summary>📅 Event</summary>

An event is a trigger defined by the source contract. The example describes a response to an issue report. A host must supply the event integration.

```ruby
agent :issue_triage do
  on :issue_reported do
    inquire :severity, :missing_diagnostics
    produces :triage_summary
  end
end
```

**Try this** · What input must accompany an issue event for triage to begin?

</details>

<details>
<summary>🔬 Evidence</summary>

Evidence supports or challenges a specific claim. Preserve its source, revision and scope. A requested test result remains unknown until observed.

```ruby
intention "Assess whether the change passes tests"

require_evidence :test_results
observe :test_results

assess :understanding, for: :sufficiency
```

**Try this** · Does a passing result cover the revision under review?

</details>

<details>
<summary>🔌 MCP</summary>

Describe a scoped protocol connection. A named server does not establish an active connection.

```ruby
mcp :repository do
  server :repository_server
  expose :repository_reader
  policy :read_only
end

agent :reviewer do
  goal "Review the supplied change"
  uses :repository
end
```

</details>

<details>
<summary>🗂️ Memory</summary>

Memory describes context retained within a stated scope. A conversational declaration does not prove a durable write or later retrieval.

```ruby
agent :project_reviewer do
  remembers :architecture_decisions,
    scope: :project
end

inquire :available_decision_history
```

**Try this** · How would you verify that a decision survived a new session?

</details>

<details>
<summary>🛡️ Policy</summary>

A policy describes rules and decision boundaries. The host must enforce them where an action occurs.

```ruby
agent :release_reviewer do
  follows :release_policy
  require_approval :production_release
  prohibit :unapproved_deployment
end
```

**Try this** · If tests pass without release approval, what action remains blocked?

</details>

<details>
<summary>📚 RAG</summary>

Describe retrieval followed by generation using the retrieved material. The host supplies both operations.

```ruby
intention "Explain Rails routing from the guides"

rag :rails_docs do
  knowledge :guides, uri: "https://guides.rubyonrails.org/"
  retrieve :routing_passages, from: :guides
  generate :explanation, with: :routing_passages
end
```

</details>

<details>
<summary>🧭 Skill</summary>

A skill supplies reusable specialized guidance. Identify its source and path when the host cannot resolve the skill by name.

```ruby
source :project_zoat,
  uri: "https://github.com/enogrob/project-zoat",
  ref: "main", catalog: "catalogs/skills.zoat"

use_skill :zoat_visual_mermaid,
  visual_profile: :conversational,
  with: :emoticons,
  font_size: 13

intention "Explain Rails request routing"
inquire :routing, from: :rails_guides

understand :request_routing

explain :understanding, as: :mermaid
```

**Try this** · What guidance must the host read before it can apply the skill?

</details>

<details>
<summary>📚 Source</summary>

A source identifies material for inquiry. A declaration records the intended reference. Verify which content and revision were actually read.

```ruby
source :rails_guides,
  uri: "https://guides.rubyonrails.org/"

intention "Understand Rails routing"

inquire :routing, from: :rails_guides
```

**Try this** · If the URL is inaccessible, which claims can you still support?

</details>

<details>
<summary>⚙️ Tool</summary>

A tool is a capability supplied by an integration. A declaration can express a dependency. The host resolves the tool and enforces access.

```ruby
agent :pr_reviewer do
  goal "Review a pull request"
  uses :github_reader
  scope :read_only
end

invoke :pr_reviewer,
  question: "What changed in the supplied pull request?"
```

**Try this** · What result would show the pull request was actually read?

</details>

<details>
<summary>🔁 Workflow</summary>

A workflow describes coordination and dependencies. Discover and select relevant roles before requesting their contributions. A handoff transfers responsibility when the source defines it that way.

```ruby
intention "Review a Rails API design"

discover :required_specialties, from: :intention
select :candidate_agents, by: :required_specialties
justify :selected_roles

execute :selected_roles,
  order: [:architect, :reviewer],
  with: :requirements,
  as: :contributions
```

**Try this** · Which roles were selected, and what happens if a required contribution is missing?

</details>

### Layer 3 — Host realization

The host supplies the capabilities that turn a request into an actual result. Its permissions, available integrations and observed receipts determine what can be claimed.

<details>
<summary>Detailed diagram — Host realization</summary>

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontSize":"13px"},"flowchart":{"minNodeWidth":0,"wrappingWidth":200,"padding":8,"nodeSpacing":36,"rankSpacing":44}}}%%
flowchart TD
  H(["⚙️ Host realization"])
  H --- M(["🧠 Model interface"])
  M --- C(["🌐 Context"])
  H --- T(["⚙️ Capabilities"])
  T --- R(["📚 Source adapter"])
  R --- L(["🧷 Source location binding"])
  R --- A
  T --- D(["🔌 Tool adapter"])
  D --- C1(["🔌 MCP connection"])
  T --- X(["▶️ Execution"])
  H --- A(["🔐 Authorization"])
  A --- P(["⚖️ Approval"])
  H --- S(["🗂️ State"])
  S --- B(["💾 Storage"])
  H --- V(["🔬 Verification"])
  V --- O(["📄 Result receipts"])
  H --- SM(["📖 Study Mode · optional"])
  classDef context fill:#D6EAF8,stroke:#496F91,color:#3E342C
  classDef host fill:#D5D8F6,stroke:#6267A5,color:#3E342C
  classDef governance fill:#FFE6A3,stroke:#936600,color:#3E342C
  classDef evidence fill:#E3D1F2,stroke:#8050A1,color:#3E342C
  class H,M,C,SM context
  class T,R,D,C1,X,S,B,L host
  class A,P governance
  class V,O evidence
```

</details>

The lines group host responsibilities and supporting components. They do not prescribe execution order. The source adapter resolves the location binding and checks authorization for the particular call. Storage can retain a binding only with user authorization and supported persistence. Verification depends on the actual result and the scope of the check.

| Element | Meaning | Candidate expressions | Example |
| --- | --- | --- | --- |
| 🔐&nbsp;Authorization and approval | Permission for a scoped action | `require_approval` | Require approval for a production release (Evidence: Scoped decision and approval receipt) |
| ▶️&nbsp;Execution | Runtime work within an authorized environment | `execute`, `validate` | Request a Rails test run (Evidence: Execution result and affected revision) |
| 🧠&nbsp;Model interface and context | Context supplied to the model | `intention`, `inquire` | Supply the Rails change and review goal (Evidence: Actual response and context scope) |
| 📚&nbsp;Source adapter | Access to identified source material | `source`, `inquire` | Retrieve the Rails routing guide (Evidence: Retrieved content, revision and access status) |
| 🗂️&nbsp;State storage | Retention within a defined scope | `remembers`, `save` | Request storage of a review memo (Evidence: Confirmed write and subsequent read) |
| 🔌&nbsp;Tool adapter | Connection to an available integration | `uses`, `mcp` | Request a read-only repository lookup (Evidence: Tool result or error) |
| 🔍&nbsp;Verification | Checks against observed results | `assess`, `observe` | Check test results for the reviewed revision (Evidence: Test results, revision and coverage) |


#### Host element examples

Expand an element for a candidate request. The host must supply access, permission and results. Entries follow the table order.

<details>
<summary>🔐 Authorization</summary>

An approval requirement does not grant approval.

```ruby
require_approval :production_release
assess :release_approval, for: :evidence
```

**Related scenario**

The host checks whether the specific action, destination and artifact are permitted. A policy expression can describe a requirement. Enforcement and any required human approval happen through the host.

```ruby
require_approval :production_release
```

**Try this** · Tests passed for one revision, but approval covers an older revision. Which decision remains unresolved?

</details>

<details>
<summary>▶️ Execution</summary>

Request a test run in an authorized host and inspect its result.

```ruby
validate :ownership_change do
  test :cross_user_access
end

observe :test_results
```

</details>

<details>
<summary>🧠 Model interface</summary>

Supply bounded context and an intention to a conversational model.

```ruby
intention "Review a Rails change"

source :change, file: "change.diff"
inquire :ownership, from: :change
explain :understanding, as: :review_memo
```

**Related scenario**

The host supplies the model with the context available for the request. A role description or source URL can guide interpretation. Check which material was actually supplied or retrieved. Conversation context may be truncated and does not establish durable memory.

**Try this** · If the model receives a repository URL, what would show that it read the relevant file?

</details>

<details>
<summary>📚 Source adapter</summary>

Request a particular source revision. Confirm retrieval separately.

```ruby
source :routing_guide,
  uri: "https://guides.rubyonrails.org/routing.html"

inquire :route_matching, from: :routing_guide
```

</details>

<details>
<summary>🗂️ State storage</summary>

Declare a retention scope and ask for a confirmed write.

```ruby
remembers :review_decisions, scope: :project
save :review_memo, to: "review.md"
observe :write_receipt
```

**Related scenario**

A stated memory scope describes what should be retained. Durable storage requires a supported write and a later read within the intended scope. Record the artifact or checkpoint version and any access limits.

```ruby
explain :execution, as: :execution_report
save :execution_report, to: "explain.md"
```

The host must bind the report, authorize the write and confirm its result.

</details>

<details>
<summary>🔌 Tool adapter</summary>

Request a read-only capability and inspect the returned result.

```ruby
agent :reviewer do
  goal "Inspect the supplied change"
  uses :repository_reader
  scope :read_only
end

invoke :reviewer, with: :change
```

**Related scenario**

A source adapter retrieves material. A tool adapter requests an integration capability. Execution may run a test or build within an authorized environment. Each result has its own scope and can fail independently.

```ruby
source :review_target, file: "change.diff"

inquire :changed_files, from: :review_target
require_evidence :test_results
```

This requests information and evidence. A host must actually read the file and obtain any test results. A missing file or failed call remains visible.

</details>

<details>
<summary>🔬 Verification</summary>

Match the observed result to the tested revision and criterion.

```ruby
source :test_report, file: "test-report.txt"

assess :test_report, for: :revision_match, :coverage
explain :understanding, as: :report
```

**Related scenario**

A receipt records what a tool or check returned. Match it to the requested action and artifact revision. A passing syntax check establishes syntax for the checked input. Behavioral correctness and deployment require their own evidence.

```ruby
assess :validation, for: :sufficiency
observe :deployment
```

If deployment was not attempted or no receipt is available, report that limit. A proposed validation is not a passed check.

</details>

#### Study Mode — optional host surface

Study Mode belongs to Host realization. Its learning resources and core intentions connect to layers two and one respectively.

<details>
<summary>Study Mode — activation, learning and verification</summary>

Study Mode is an optional host interface for guided learning. It can support questions, step-by-step explanations, practice, feedback and adjustment to the learner's responses. These learning strategies belong to layer two. The intention and assessment of understanding belong to layer one.

The host must support selecting Study Mode and accessing the supplied material. `surface` identifies the requested interface, `open` requests access, and `assess` checks whether activation is confirmed. These are candidate ZOAT expressions and cannot activate the ChatGPT interface by themselves.

##### Study Mode resources and responsibilities

| Element | Meaning | Candidate expressions | Example |
| --- | --- | --- | --- |
| 🃏&nbsp;Analogies and flashcards · layer 2 | Supports comparison and recall | `explain`, `practice` | Compare two concepts and review flashcards |
| 📝&nbsp;Feedback · layer 2 | Responds to the learner's reasoning | `provide`, `assess` | Explain a misconception and invite another attempt |
| 🎯&nbsp;Learning intention · layer 1 | Defines the purpose and level of study | `intention`, `learn` | Study a chapter as a beginner |
| 📚&nbsp;Learning source · layer 2 | Identifies the material to study | `source` | Supply the Kybalion PDF and identify the chapter |
| 📖&nbsp;Progressive explanations · layer 2 | Builds understanding in manageable steps | `explain`, `adapt` | Explain a concept, then check understanding |
| 🔎&nbsp;Socratic questions · layer 2 | Prompts the learner to reason through a concept | `ask`, `wait` | Ask one question and wait for the answer |
| ⚙️&nbsp;Study Mode · layer 3 | Requests the host interface and checks activation | `surface`, `open`, `assess` | Select Study in a supported Chat interface and confirm material access |
| 🧠&nbsp;Understanding · layer 1 | Checks sufficiency for the learning intention | `understand`, `assess` | Summarize what the learner can explain and what remains unclear |

#### Study Mode element examples

These are candidate conversational requests. Wait for the learner's answer and verify native activation separately. Entries follow the table order.

<details>
<summary>🃏 Analogies and flashcards</summary>

Use a recall prompt and check the analogy's limits.

```ruby
explain :router, using: :analogy
practice :route_parameters, as: :flashcards
```

</details>

<details>
<summary>📝 Feedback</summary>

Respond to a supplied answer and adapt the next question.

```ruby
observe :learner_answer
provide :feedback
adapt :difficulty
```

</details>

<details>
<summary>🎯 Learning intention</summary>

Define a bounded learning goal.

```ruby
intention "Explain Rails routing as a beginner"
```

</details>

<details>
<summary>📚 Learning source</summary>

Identify the material and check whether it was read.

```ruby
source :routing_guide,
  uri: "https://guides.rubyonrails.org/routing.html"

inquire :route_matching, from: :routing_guide
```

</details>

<details>
<summary>📖 Progressive explanations</summary>

Explain a concept, then check the learner's understanding.

```ruby
explain :route_matching, as: :text
assess :understanding, for: :sufficiency
```

</details>

<details>
<summary>🔎 Socratic questions</summary>

Ask one question and wait for the learner.

```ruby
ask "Which HTTP verb matches this route?"
wait :user_response
```

</details>

<details>
<summary>⚙️ Study Mode</summary>

Request the native surface only if supported and confirm activation.

```ruby
surface :study_mode, uri: "https://chatgpt.com/studymode"
open :study_mode
assess :study_mode, for: :activation
```

</details>

<details>
<summary>🧠 Understanding</summary>

Check demonstrated learning against the intention.

```ruby

understand :learner_explanation, from: :user_response

assess :understanding, for: :sufficiency
```

</details>

These expressions describe candidate notation. Learning strategies can also be requested in ordinary language. Only the host can confirm native activation and access to the source.

```ruby
intention "Study a chapter of The Kybalion"

surface :study_mode, uri: "https://chatgpt.com/studymode"
open :study_mode
assess :study_mode, for: :activation

learn :kybalion, from: :beginner, using: :study_mode,
  when: :activation_confirmed do
  ask :one_question_at_a_time
  wait :user_response
  provide :feedback
  adapt :difficulty
end
```

If activation or access is unconfirmed, ask the learner to select Study in a supported Chat interface and provide the material. See [Study Mode across the layers](#study-mode-across-the-layers) for the host limits and interactive help.

</details>

A declared tool grants no permission. An agent block does not instantiate an independent process. A memory declaration does not establish durable storage. A successful tool call establishes only what its result supports.

### Study Mode across the layers

### Study Mode and learning resources

ChatGPT Study Mode is a host surface (layer 3). Learning materials, Socratic questions, progressive explanations, analogies, flashcards and feedback are contextual learning resources and strategies (layer 2). The learning intention, inquiry, qualified understanding and sufficiency belong to core IOP (layer 1).

```ruby
intention "Study The Kybalion interactively"
source :kybalion, file: "The Kybalion - Hermes Trismegistus(2).pdf"

surface :study_mode, uri: "https://chatgpt.com/studymode"
open :study_mode
assess :study_mode, for: :activation

learn :kybalion, from: :beginner, using: :study_mode,
  when: :activation_confirmed do
  ask :one_question_at_a_time
  wait :user_response
  provide :feedback
  adapt :difficulty
end
```

This is candidate notation. Native activation and file access require host support and evidence. If activation is unavailable or unconfirmed, pause the native-mode lesson and offer manual selection. Do not silently substitute conversational tutoring. Use the current [OpenAI Study Mode instructions](https://help.openai.com/en/articles/11780217-using-study-mode-in-chatgpt) to check the supported interface and availability. A URL or code block alone does not activate the interface.

Try `help :study_mode`, `help :learning_resources` or `help :architecture, element: :study_mode` in a host that interprets the skill. Help is read-only. For a complete exercise, see the [interactive study laboratories](https://github.com/ezoatworks/zoat/blob/main/examples/interactive-study-labs.md). A lesson can use conversational tutoring when explicitly chosen; a native-mode request remains paused until activation is supported and confirmed.

### Follow one request across the layers

```ruby
intention "Review a Rails change for project ownership"

source :rails_guides,
  uri: "https://guides.rubyonrails.org/"

agent :reviewer do
  goal "Review ownership rules"
  knows :rails, :authorization
  produces :review_memo
end

invoke :reviewer,
  with: :rails_guides,
  question: "What should the ownership tests cover?"

assess :understanding, for: :sufficiency
explain :understanding, as: :report
```

1. Core IOP supplies the review purpose and sufficiency question.
2. The domain description identifies a reviewer, reference and expected memo.
3. The host determines whether it can read the source. Reviewing an actual change also requires the change and its requirements.
4. The answer should distinguish guidance from inspected evidence. Without the change and test results, its conclusions remain advisory.

The example is a candidate conversational representation. No repository review or test run is established by the expression.

### Cross-cutting perspectives

The [architecture study guide](https://github.com/ezoatworks/zoat/blob/main/docs/zoat-architecture-study-guide.md) describes semantic and epistemic perspectives. The semantic view asks what expressions and relationships mean. The epistemic view asks what supports a claim, what remains unknown and whether the understanding is sufficient. Both apply across the three layers.

### Construct contracts

The [shared construct reference](../modules/zoat/language/constructs.zoat) describes the purpose, inputs, scope, constraints and host boundaries of selected expressions. Core IOP, AI domain and Language Evolution contracts share this location. See the [Language Specification](zoat-language-specification.md) for ownership and maintenance rules.

Prefer explicit semantic constructs wherever possible. Keep free-text `guidance` when existing constructs cannot clearly preserve the intended meaning. Markdown remains available for explanations and examples.

To review a supplied expression, ask `:zoat_reviewer` to compare it with the relevant contracts. The LLM can review meaning in the conversation. Ruby syntax checks are optional and require an available parser.

### Language Evolution Module

![ZOAT architecture showing the three layers and the Language Evolution Module loop](../images/zoat-architecture.webp)

**Learning objective** · Recognize a genuine language limitation, investigate relevant language constructs and distinguish a candidate, trial and incorporated extension.

**Expected outcome** · A portable, versioned proposal with a concrete need, before/after examples, source references, compatibility checks and incorporation criteria.

ZOAT is an evolving language. Language Evolution is a cross-cutting architectural module of the ZOAT Lang IOP skill. It operates across the three layers, investigating new language constructs only when needed. The module is separate from the Intent Loop (sufficiency for the current intention) and HOLOFLUX (evolution of understanding). It does not introduce another execution layer, a formal reasoner or an autonomous self-modifying runtime.

| Responsibility | Purpose |
| --- | --- |
| Gap analysis | Identify a concrete expression or architectural need; prefer existing vocabulary when sufficient |
| Discovery | Compare relevant languages, paradigms, DSLs and primary specifications |
| Design | Formulate the smallest useful change and its semantic contract |
| Experimentation | Compare a bounded candidate against existing notation |
| Validation | Check syntax, meaning, necessity, behavior, compatibility, regressions and host boundaries |
| Incorporation | Review an exact revision, apply authorized changes, version and verify |

The investigation can encompass syntax, operators, semantics, types, composition, control flow, concurrency, events, error handling, modularity, execution models, policies, constraints and new paradigms. It is selective, not an attempt to copy every language. Ruby remains the preferred syntax shape; no external feature implies its original runtime guarantees in ZOAT.

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontSize":"13px"},"flowchart":{"minNodeWidth":0,"wrappingWidth":200,"padding":8,"nodeSpacing":36,"rankSpacing":44}}}%%
flowchart TD
  G(["❓ Material gap"]) -->|compare baseline| B(["🔎 Check existing vocabulary"])
  B -->|assess| C{"⚖️ Existing notation adequate?"}
  C -->|Yes| S(["▶️ Reuse it"])
  C -->|No| D(["🔎 Research alternatives"])
  D -->|shape candidate| P(["📌 Versioned proposal"])
  P -->|evaluate| T(["🧪 Trial and validation"])
  T -->|review evidence| A{"⚖️ Exact revision approved?"}
  A -->|No| R(["🔄 Revise / defer / reject"])
  R -.->|material gain| D
  A -->|Yes| W(["⚡ Authorized patch, version and verification"])
  W -->|verified write| I(["📦 Incorporated"])
  I -.->|new experience| G
  style B fill:#D6EAF8,stroke:#496F91,color:#3E342C
  style C fill:#E3D1F2,stroke:#8050A1,color:#3E342C
  style S fill:#CDEEE4,stroke:#317C6B,color:#3E342C
  style D fill:#D6EAF8,stroke:#496F91,color:#3E342C
  style A fill:#E3D1F2,stroke:#8050A1,color:#3E342C
  style R fill:#E6E9ED,stroke:#657180,color:#3E342C
  style W fill:#E3D1F2,stroke:#8050A1,color:#3E342C
  style G fill:#D6EAF8,stroke:#496F91,color:#3E342C
  style P fill:#FFE6A3,stroke:#936600,color:#3E342C
  style T fill:#E3D1F2,stroke:#8050A1,color:#3E342C
  style I fill:#CDEEE4,stroke:#317C6B,color:#3E342C
```

<details>
<summary>Implicit evolution — discover a gap during ordinary use</summary>

```ruby
intention "Compare evidence from two Rails investigations"
inquire :request_metrics, :query_traces

understand :latency_regression

assess :understanding, for: :sufficiency
explain :understanding
```

In a larger workflow, several explicit state handoffs might become cumbersome. The assistant checks whether existing named references and Ruby-style chaining already express the desired flow. If not, it can briefly surface a proposal, for example: a candidate pipeline that preserves intention, evidence, uncertainty and the assessment outcome across stages. The original investigation continues using the existing vocabulary where possible.

The assistant does not insert a new `pipe` expression into canonical notation or change repository files. A typo, missing permission or unresolved evidence is handled by the existing diagnostic or inquiry rules, not automatically by language evolution.

**Try this** · Ask for a provisional cause of a checkout failure. Does the existing `hypothesize` expression suffice? If it does, no extension is needed.

</details>

<details>
<summary>Explicit evolution — investigate pipes and composition</summary>

```ruby
evolve :zoat, explore: :pipes
```

An equivalent explicit request is:

```ruby
evolve :zoat, action: :propose, for: :pipes
```

Compare [Ruby methods and chaining](https://docs.ruby-lang.org/en/3.3/), [F# pipelines and function composition](https://learn.microsoft.com/en-us/dotnet/fsharp/language-reference/functions/), and [Clojure threading macros](https://clojure.org/guides/threading_macros). These are research references, not implementations of ZOAT. Discover more languages only as the need warrants.

An illustrative candidate might be:

```ruby
# Experimental proposal only; not current canonical ZOAT.
pipe :understanding do
  stage :inquiry
  stage :integration
  stage :assessment
end
```

A proposal must define what each stage receives, returns and preserves, whether it can halt, and how failures, evidence conflicts and the Intent Loop are handled. Compare the candidate with ordinary `inquire`, `understand`, and `assess` expressions. Ruby-shaped syntax by itself does not establish an implemented pipeline; `|>` is not ordinary Ruby syntax. A Ruby parser result, semantic assessment and runtime result are different observations.

**Try this** · Which part of a pipeline is genuinely new in ZOAT? Would method chaining with explicit references be enough?

</details>

<details>
<summary>Validate Ruby-shaped syntax inside ChatGPT</summary>

For semantic review, the LLM can compare the fragment with the construct contracts in the conversation. For a Ruby syntax check, use an authorized terminal or code-execution tool when available. First verify that Ruby is actually installed.

```bash
ruby --version
ruby -c candidate.zoat
```

Save the exact candidate as inert text in a temporary file before running the check. A successful exit and `Syntax OK` validate Ruby grammar only; they do not establish semantic correctness, execution, or incorporation. Record the actual parser version, exit status and diagnostic output. If Ruby is unavailable, check for a compatible authorized parser; otherwise mark syntax unverified. Do not assume the capabilities of one ChatGPT session apply to another.

**Try this** · Ask the reviewer to check an exact fragment without executing it. Compare its actual parser receipt with its separate semantic assessment.

</details>

<details>
<summary>Worked evolution example — walk through HOLOFLUX</summary>

#### Review guidance for visual walks

Treat `walk` as an experimental candidate until an exact revision is approved and incorporated through the [Language Evolution contract](../.skills/zoat-lang-iop/language-evolution.zoat). Reuse existing inquiry notation when it expresses the intention sufficiently.

When an output depends on sufficient understanding, assess the evidence against the intention before the final explanation. If evidence is insufficient, return to inquiry or report the remaining gap.

```ruby
intention "Explore the life of a tree through HOLOFLUX"

understand :life_of_a_tree, with: :holoflux

assess :understanding, for: :sufficiency
explain :understanding
```

For the experimental `walk` proposal, distinguish the requested modes.

| Mode | Requested behavior |
| --- | --- |
| `:interactive` | Pause for the reader's response before advancing. Preserve supported understanding and open questions in the available conversation context. |
| `:continuous` | Present the selected inquiries together, preserving their order and relationships. |
| `:infograph` | Request a visual presentation of the selected path, subject to available visual guidance and host capabilities. |

A separate `explicate` block specifies the visual result, such as a cover, its layout and the content to preserve. Verify the required visual skill and reference access before claiming visual realization. A requested infographic does not establish that each inquiry has been completed.

Names, descriptions, illustrations and emoticons are configurable presentation options. Apply the reader's preferences and available visual guidance. Omit options that conflict with those preferences. Do not assume automatic advancement, rendering or persistent state.


The [walking-through-nature case study](https://enogrob.github.io/artificial-intelligence/software-engineering/ruby/ai-native/2026/12/30/zoat-an-evolving-language.html#use-case--walking-through-nature) identifies a compact way to traverse an investigation. The experimental candidate `walk_001` is inspired by Clojure's structural traversal functions. A visual trial is reported in the article; the candidate is not yet canonical and its syntax and incorporation still require observed validation.

```ruby
# Experimental proposal only; syntax validation and incorporation pending.
intention "Discover the archetypes of nature through HOLOFLUX"
walk :holoflux,
  through: :life_of_a_tree,
  path: :complete,
  mode: :interactive,
  with: [:names, :description, :emoticons]
```

| Parameter | Purpose |
| --- | --- |
| `through:` | Experiential subject or context |
| `path:` | Existing inquiry path, not a new HOLOFLUX sequence |
| `mode:` | Interactive, continuous or visual presentation |
| `with:` | Optional presentation elements |

The proposed behavior preserves the active intention, evidence and open questions. In interactive mode, pause for the learner before the next inquiry. Suggest the candidate when a structured traversal would clarify the intention, but do not activate it automatically or redefine HOLOFLUX. Clojure's `prewalk` and `postwalk` remain research references, not additional ZOAT commands.

**Learning check** · Does a visual trial demonstrate the full interactive behavior or Ruby parser acceptance? No; those are independent checks.

</details>

<details>
<summary>Review, test and incorporate an exact proposal</summary>

The following ID and revision are illustrative. Use the identifiers returned by the current conversation or an accessible saved proposal.

| Expression | Purpose |
| --- | --- |
| `help :evolution` | Read-only guidance |
| `evolve :zoat, action: :list` | List accessible proposal records |
| `evolve :zoat, action: :review, proposal: :pipe_001` | Review candidate, checks and risks |
| `evolve :zoat, action: :trial, proposal: :pipe_001, revision: 1` | Try a candidate temporarily within an agreed scope |
| `evolve :zoat, action: :export, proposal: :pipe_001` | Return the portable record for handoff |
| `evolve :zoat, action: :incorporate, proposal: :pipe_001, revision: 1` | Request incorporation of an exact reviewed candidate |
| `evolve :zoat, action: :reject, proposal: :pipe_001, revision: 1` | Reject the identified candidate |

```ruby
evolve :zoat, action: :review, proposal: :pipe_001
evolve :zoat, action: :trial, proposal: :pipe_001, revision: 1
```

A trial is a labeled conversational experiment, not a permanent change. Review the proposed contract and validation outcomes. Only if satisfied, explicitly request incorporation of the exact revision:

```ruby
evolve :zoat, action: :incorporate, proposal: :pipe_001, revision: 1
```

**Incorporation checklist**

1. Resolve the proposal and repository base version; verify it is still current. Stop on conflicts or changes to the approved candidate.
2. Check documented vocabulary and alternatives; preserve intent, evidence, uncertainties and host authority. Validate positive, negative and regression examples. For new or changed Ruby-shaped syntax/examples, require an observed Ruby syntax check.
3. Prepare the minimal patch and migration or rollback. Synchronize the `.skills/zoat-lang-iop` skill and its companions, README, this guide, affected help/vocabulary, ontology, catalogs and examples.
4. Increment the current content patch version, recompute skill revision under the existing contract and preserve historical provenance. Review diff, links and distribution consistency.
5. Apply or commit only through an authorized host. Read back the files and commit or change receipt; mark the proposal incorporated only after a verified write.

If any required check or permission is missing, keep the proposal portable and report the blocker. Export with the command above and use the [proposal template](../modules/zoat/examples/proposal-template.md) to resume later. No stored record is assumed.

**Learning check** · What status should a proposal have if it has been approved but GitHub access is unavailable? It is approved but not incorporated.

</details>

The governing contract is [language-evolution.zoat](../.skills/zoat-lang-iop/language-evolution.zoat), with guidance in [ZOAT Lang IOP](../.skills/zoat-lang-iop/SKILL.md). See also the [Core IOP ontology](zoat-core-iop-ontology.md) for the original semantic commitments.

### Learning path

| Level | Learning outcome |
| --- | --- |
| 1 | Write and explain a first IOP conversation |
| 2 | Revise a claim using evidence |
| 3 | Identify sources and request specialized guidance |
| 4 | Describe AI assets and coordinate relevant roles |
| 5 | Identify authority, execution and verification boundaries |
| 6 | Evaluate fidelity, experiments and open questions |
| 7 | Apply the ideas to a project of your choice |

## How to practice

<details>
<summary>🎯 Choose a lesson</summary>

Select a lesson from the [learning map](#learning-map) and choose a relevant example.

</details>

<details>
<summary>📋 Copy an example</summary>

Copy the example into your conversation. Send one expression at a time for interactive practice.

</details>

<details>
<summary>📝 Answer the question</summary>

Answer the **Try this** question in your own words.

</details>

<details>
<summary>💬 Ask for feedback</summary>

Ask for feedback, then repeat the exercise or continue to the next lesson.

```text
Teach me the next ZOAT lesson. Ask one question, wait for my answer, then give feedback.
```

</details>

## Level 1 — First conversations

**Learning objective** · Write an intention and distinguish inquiry, understanding, assessment and explanation.

**Expected outcome** · A focused account of how a Rails request reaches a controller.

<details>
<summary>📖 Example of a useful response</summary>

> The route matches the HTTP method and path, then dispatches to a controller action. The application-specific route is still unknown.

This is an illustrative response. Actual answers depend on the supplied context and evidence.

**Learning check** · Ask the learner to change the purpose from learning routing to diagnosing a 404.

</details>

<details>
<summary>🎯 1.1 State a purpose</summary>

An intention describes what you want to understand or accomplish. Start with a specific purpose.

```ruby
intention "Understand how Rails routes an HTTP request"
```

**Try this** · Rewrite the intention for understanding how a database transaction works. What would count as a useful answer?

</details>

<details>
<summary>🔎 1.2 Focus the inquiry</summary>

Inquiry narrows the question to relationships worth investigating.

```ruby
inquire :routing, :controllers
```

```ruby

understand :request_lifecycle

```

**Check** · Can you explain how a route relates to a controller action? If you cannot, ask for a concrete request example.

</details>

<details>
<summary>⚖️ 1.3 Assess and explain</summary>

```ruby
assess :understanding, for: :sufficiency
```

```ruby
explain :understanding, as: :text
```

Sufficiency depends on the original purpose. An explanation of routing may be adequate for a beginner while leaving a production debugging question open.

**Try this** · Ask for `as: :mermaid` in a separate message. Which relationships remain the same?

</details>

<details>
<summary>🧠 1.4 Read the current understanding</summary>

The candidate `:understanding` reference points to the qualified understanding of the active intention. It requires an identifiable subject in the available conversation. A representation request does not itself revise that understanding.

```ruby
explain :understanding, as: :zoat
```

**Check** · Does the representation preserve the original intention, relationships and uncertainty? Report any material loss. Ask for new inquiry explicitly when you want to revise a claim.

</details>

[Learning map](#learning-map) · [Next level](#level-2--evidence-and-revision)

## Level 2 — Evidence and revision

**Learning objective** · Separate a reported observation, a hypothesis and supporting evidence; revise a claim when its source changes.

**Expected outcome** · A qualified diagnosis of a checkout latency report.

<details>
<summary>📖 Example of a useful response</summary>

> The report describes increased p95 latency. A query is a possible cause; query traces and comparable time windows are missing.

This is an illustrative response. Actual answers depend on the supplied context and evidence.

**Learning check** · Ask what evidence would challenge the proposed cause.

</details>

<details>
<summary>💭 2.1 Separate a hypothesis from an observation</summary>

```ruby
intention "Understand a checkout latency increase"

hypothesize "A new query contributed to the increase"
inquire :query_traces, :request_metrics
```

No metrics are provided here. The cause remains unknown. An observation records what a source reports; support for a causal claim requires more investigation.

```ruby
source :metrics, file: "metrics.csv"
```

**Try this** · If the file is unavailable, what can you still say? Ask which observations would challenge the hypothesis.

</details>

<details>
<summary>🔄 2.2 Correct a specific claim</summary>

Use this fictional report for practice.

```ruby
observe "Checkout p95 rose before deployment",
  id: :O1, source: :report_v1
```

```ruby
correct :O1,
  to: "Search p95 rose before deployment",
  reason: :endpoint_label_error,
  source: :report_v2
```

Retain the old assertion as superseded. The correction does not establish what happened to checkout latency.

**Try this** · Explain which claim is currently supported and which question remains open.

</details>

<details>
<summary>🔬 2.3 Compare claims in context</summary>

```ruby
distinguish :observed_fact, :interpretation
inquire :source_provenance, :time, :environment
```

Claims may concern different times, environments or perspectives. Compare their subject and scope before calling them contradictory. Preserve incompatible claims and their sources when the conflict remains unresolved.

</details>

<details>
<summary>❓ 2.4 End with an unknown when necessary</summary>

```ruby
assess :understanding, for: :sufficiency
explain :understanding, as: :report
```

**Check** · Can you report what a log says while leaving root cause unresolved? Ending a bounded inquiry does not establish the missing cause.

</details>

[Learning map](#learning-map) · [Next level](#level-3--sources-and-skills)

## Level 3 — Sources and skills

The [source ontology](zoat-source-ontology.md) separates source kind, format, location, role, access and provenance. A local ebook and a web document can contribute to the same understanding when their content is available. Compare claims within their source scopes and report missing access.

Use `sources` to browse the [source catalog](zoat-source-catalog.md), then `skills` to list cataloged candidates. Narrow the result with `sources :matt_pocock_skills` or `skills :domain_modeling`. These are read-only requests. Review the pinned source and its license before applying a skill.


<details>
<summary>📚 Compare two kinds of source</summary>

```ruby
intention "Understand Rails request architecture"

source :rails_guides,
  type: :documentation,
  uri: "https://guides.rubyonrails.org/routing.html"

source :architecture_book,
  type: :ebook,
  format: :epub,
  from: :local_library

inquire :request_lifecycle,
  from: [:rails_guides, :architecture_book]

understand :request_lifecycle

assess :understanding, for: :sufficiency
explain :understanding, as: :mermaid
```

The book is a placeholder. Provide the actual edition and file or an authorized library reference. If only the guide is accessible, state which claims it supports and leave the book unverified.

For a conversational diagram, request the [ZOAT Visual Mermaid](../.skills/zoat-visual-mermaid/SKILL.md) skill with `visual_profile: :conversational` and `with: :emoticons` and `font_size: 13` when available.

</details>

**Learning objective** · Declare a source, inspect access and request relevant guidance.

**Expected outcome** · A source-grounded explanation of Rails routing.

<details>
<summary>📖 Example of a useful response</summary>

> The Rails guide describes route matching. I can explain the general convention, but I have not inspected this application's routes.

This is an illustrative response. Actual answers depend on the supplied context and evidence.

**Learning check** · Ask which source was actually read and which application file is still needed. Then compare a guide with a supplied project document and identify the claims each can support.

</details>

<details>
<summary>📚 3.1 Declare and consult a source</summary>

```ruby
source :rails_guides,
  uri: "https://guides.rubyonrails.org/"

intention "Understand Rails routing"
inquire :routing, from: :rails_guides
```

A declaration identifies intended input. Check whether the host accessed the relevant material and which version it read. If it cannot read the source, provide the material or keep the answer qualified.

```ruby
sources
```

```ruby
recall :rails_guides
```

These candidate conventions refer to accessible conversation context. A source name does not guarantee cross-session retrieval. Mutable branches and web pages may need another check.

</details>

<details>
<summary>🧭 3.2 Apply specialized guidance</summary>

```ruby
source :project_zoat,
  uri: "https://github.com/enogrob/project-zoat",
  ref: "main", catalog: "catalogs/skills.zoat"

apply_skill :zoat_visual_mermaid,
  from: :project_zoat,
  visual_profile: :conversational,
  with: :emoticons,
  font_size: 13

explain :understanding, as: :mermaid
```

A skill supplies guidance for the current intention. The host needs access to read it. A request to apply it does not install a renderer or authorize tools.

**Try this** · Explain the difference between a source containing documentation and a skill providing specialized guidance.

</details>

<details>
<summary>🔎 3.3 Discover a skill when the choice is unknown</summary>

```ruby
intention "Explain a system with an editable diagram"

inquire :required_capabilities, :available_skills

understand :candidate_fit

assess :understanding, for: :sufficiency
```

After identifying an accessible candidate, request its guidance using its actual name and source. Record unavailable candidates and missing capabilities.

</details>

[Learning map](#learning-map) · [Next level](#level-4--ai-assets-and-collaboration)

## Level 4 — AI assets and collaboration

**Learning objective** · Describe roles, source scope and handoffs; justify specialist selection.

**Expected outcome** · A bounded Rails review with named responsibilities.

<details>
<summary>📖 Example of a useful response</summary>

> The reviewer checks ownership rules and the database specialist checks constraints. The specification is available; actual independent calls are unverified.

This is an illustrative response. Actual answers depend on the supplied context and evidence.

**Learning check** · Ask who owns the decision when a required contribution is missing.

</details>

<details>
<summary>🤖 4.1 Describe an agent</summary>

```ruby
agent :dhh do
  goal "Explain Ruby and Rails design decisions"
  knows :ruby, :rails

  source :rails_guides,
    uri: "https://guides.rubyonrails.org/"

  source :dhh_blog,
    uri: "https://world.hey.com/dhh"
end

invoke :dhh,
  question: "What is convention over configuration?"
```

This is a candidate conversational role description. A DHH-inspired response is an AI-generated interpretation. David Heinemeier Hansson has not participated. Check which references were actually consulted.

</details>

<details>
<summary>📚 4.2 Add task-specific context</summary>

```ruby
source :omarchy,
  uri: "https://omarchy.org/"

invoke :dhh,
  with: :omarchy,
  question: "What is Omarchy?"
```

In the proposed agent-source convention, sources inside the role block are defaults for relevant inquiries. `with:` adds task-specific context unless the source contract specifies otherwise. Identify conflicts and inaccessible references. A topic outside the role's expertise can be answered directly or referred to a more relevant role.

</details>

<details>
<summary>🧩 4.3 Represent asset relationships</summary>

| Asset | Candidate expression | Boundary |
| --- | --- | --- |
| 🤖 Agent | `agent`, `goal`, `knows`, `scope` | Role description and responsibility |
| 🧭 Skill | `apply_skill` | Requested guidance |
| 📚 Source | `source`, `recall` | Intended information |
| 🛠️ Tool | `uses`, `tools` | Capability requiring host access |
| 🛡️ Policy | `follows`, `require_approval` | Obligation requiring enforcement |
| 🗂️ Memory | `remembers` | Retention within a specified scope |
| 📦 Artifact | `produces`, `explain` | Expected deliverable or representation |
| 📅 Event | `on` | Trigger as defined by the source |
| 🔁 Workflow | `hands_off_to`, `execute` | Coordination and dependencies |
| 📄 Evidence | `observe`, `require_evidence` | Support and verification |

Do not assume universal constructors for every asset. Preserve source-defined contracts and distinguish an expected output from an observed one.

</details>

### RAG and MCP scopes

The [RAG catalog](zoat-rag-catalog.md) includes named collections. `:krishnamurti` resolves to `:krishnamurti_collection` and `:calibre` to `:calibre_drive`. Both declare Google Drive as their provider in the [source catalog](../catalogs/sources.zoat). The host resolves the private location and checks connector access.

```ruby
list :talks, rag: :krishnamurti

list :ebooks, rag: :calibre
```

When a location is missing, ask the user for the folder URL. Save it privately only with authorization and persistent storage support. Listing does not establish that the books have been read.

Use a named RAG scope for the retrieval and generation pattern. Use an MCP scope to describe a host connection and the capabilities it exposes. An agent can use both.

```ruby
intention "Review Rails architecture using documentation and repository evidence"

rag :rails_knowledge do
  knowledge :rails_guides, uri: "https://guides.rubyonrails.org/"
  retrieve :relevant_context, from: :rails_guides, for: :intention
  generate :grounded_answer, with: [:intention, :relevant_context]
end

mcp :rails_repository do
  server :repository_server
  expose :repository_reader
  policy :read_only
end

agent :rails_reviewer do
  goal "Identify architectural problems"
  knows :ruby, :rails
  uses :rails_knowledge, :rails_repository
  prohibit :file_modification
  produces :review_memo
end

invoke :rails_reviewer, as: :review
assess :review, for: :sufficiency
explain :review
```

These are candidate conversational scopes. RAG retrieves relevant source material for generation. MCP exposes server tools, resources and prompts through a protocol; it does not itself retrieve or generate an answer. The host must configure and authorize the connection, enforce read-only access and supply retrieval and generation. A declared URL or server name does not establish access. Inspect retrieved passages and repository results before claiming a grounded review.

**Try this** · If Rails Guides are available but the repository connection is denied, which part of the review can proceed? Explain what remains unknown.

**Interactive help** · Try `help :rag` or `help :mcp`. These requests explain the concepts without performing the operations.

<details>
<summary>🔎 4.4 Select specialists</summary>

```ruby
intention "Design a Rails API for projects and tasks"

source :agency,
  uri: "https://github.com/msitarzewski/agency-agents",
  ref: "main"

agent :software_architect do
  apply_skill :"Software Architect",
    from: :agency,
    path: "engineering/engineering-software-architect.md"

  agents do
    discover :required_specialties, from: :intention
    discover :roles, from: :agency
    define :roles, as: :candidate_agents
    select :candidate_agents, by: :required_specialties do
      justify :selected_roles
      identify :missing_specialties
    end
  end
end
```

**Check** · Which roles are relevant and why? Which specialty is missing? Selection does not activate a role. Inspect the source before claiming a role or skill exists at a path.

</details>

<details>
<summary>🔁 4.5 Coordinate contributions</summary>

```ruby
execute :selected_roles,
  order: [:designer, :developer],
  with: [:requirements, :prior_contributions],
  as: :contributions
```

This is a proposed coordination request. The order applies to selected roles only. Pass available contributions, preserve their origin and report missing inputs. A handoff transfers responsibility only when the source defines that relationship.

```ruby
agent :triage do
  produces :triage_summary

  hands_off_to :investigation,
               with: :triage_summary
end
```

**Try this** · Describe who owns the next action and what information travels with it. Actual independent calls require host receipts.

</details>

[Learning map](#learning-map) · [Next level](#level-5--host-realization-and-governance)

## Level 5 — Host realization and governance

**Learning objective** · Distinguish requested actions, authorization, executed checks and observed receipts.

**Expected outcome** · A release review that identifies its permission and evidence gaps.

<details>
<summary>📖 Example of a useful response</summary>

> The proposed tests cover cross-project access. No test run or release approval has been observed, so release remains unapproved.

This is an illustrative response. Actual answers depend on the supplied context and evidence.

**Learning check** · Ask what receipt would establish that the tests ran on the reviewed revision.

</details>

<details>
<summary>▶️ 5.1 Separate the request from the result</summary>

```ruby
explain :execution, as: :execution_report
save :execution_report, to: "explain.md"
```

An explanation may be returned in chat. Saving requires a bound report, an authorized write and a confirmed result.

| Expression | Requested realization |
| --- | --- |
| `generate` | Create an artifact from specified inputs |
| `save` | Persist a bound artifact |
| `build` | Build with a named tool and target |
| `validate`, `test` | Check specified criteria or behavior |
| `publish` | Publish to a stated destination and visibility |
| `observe` | Inspect an available result |

</details>

<details>
<summary>⚖️ 5.2 Define a quality gate</summary>

```ruby
intention "Review a Rails change before release"

validate :changes do
  assess :test_results, for: :acceptance_criteria
  require_evidence :security_review
end

require_approval :production_release
```

The gate needs criteria, observed evidence and a decision authority. Test success and release approval are separate. Match evidence and approval to the reviewed revision.

**Try this** · Tests pass, but release approval is absent. What remains blocked?

</details>

<details>
<summary>🛡️ 5.3 Preserve boundaries</summary>

```ruby
guardrails do
  preserve :original_intention
  require_evidence :test_results
  disclose :missing_inputs, :assumptions
  prohibit :unverified_execution_claims
end
```

A host must enforce access and policy. If a call fails or is unavailable, report the failure and decide whether an authorized retry is safe. Memory requires a specified scope and evidence of retention.

</details>

<details>
<summary>🔬 5.4 Keep outcomes traceable</summary>

```ruby
observe :production_metrics
feed_into :next_cycle, with: :production_metrics
```

**Check** · Did the observed outcome meet the original intention? A passing check covers its tested conditions. Improvement requires a relevant baseline and comparable measurements.

</details>

[Learning map](#learning-map) · [Next level](#level-6--advanced-inquiry-and-evaluation)

## Level 6 — Advanced inquiry and evaluation

**Learning objective** · Compare alternatives using matched inputs, criteria and traceable evidence.

**Expected outcome** · A bounded comparison with explicit limitations.

<details>
<summary>📖 Example of a useful response</summary>

> Both approaches cover the supplied requirements. The comparison lacks independent runs, so a general advantage remains unproven.

This is an illustrative response. Actual answers depend on the supplied context and evidence.

**Learning check** · Ask which variables must be held constant before repeating the comparison.

</details>

<details>
<summary>📄 6.1 Translate an AI asset faithfully</summary>

Supply an actual skill, workflow or agent definition. A path alone may be inaccessible. Extract purpose, triggers, inputs, outputs, constraints, tools, permissions, state, dependencies, errors and stopping conditions as stated.

```ruby
intention "Represent the supplied review skill faithfully"

source :asset, file: "SKILL.md"
inquire :instructions, :input_and_output_contract, from: :asset
assess :understanding, for: :sufficiency
explain :understanding, as: :zoat
```

Default to full fidelity when converting an asset. Map each material source unit to the representation and identify omissions. A short sketch is partial when it omits material obligations. Functional equivalence requires separate host testing.

</details>

<details>
<summary>🔄 6.2 Compare understanding checkpoints</summary>

```ruby
evaluate :understanding, with: :evolution,
  from: :previous, to: :current
```

Use traceable checkpoints when available. Missing prior state makes evolution indeterminate. Evaluate current claim support separately from the quality of the change.

</details>

<details>
<summary>🧪 6.3 Design a bounded experiment</summary>

```ruby
intention "Compare two approaches to reviewing a Rails change"

inquire :task_requirements, :acceptance_criteria
assess :acceptance_criteria, for: :sufficiency
```

```ruby
experiment :selected_approach
observe :results
assess :results, for: :accuracy, :usefulness
```

Use observed results. Record failures and decide whether to retry, change the approach or stop. Correct a claim only when the observations support a revision.

For a test design, a contextual harness can keep cases separate.

```ruby
harness do
  scenario :missing_resource do
    request :resource_lookup
    simulate :resource_absent
    expect :not_found
  end
end
```

This describes a fictional test case. Supply concrete inputs and a host test runner before claiming a result. Simulated timeout and an observed HTTP response are different outcomes.

</details>

<details>
<summary>⚖️ 6.4 Compare like with like</summary>

```ruby
intention "Compare natural-language and ZOAT-guided answers"

inquire :matched_inputs, :evaluation_criteria, :model_settings
assess :results, for: :coverage, :claim_support, :readability
```

Use equivalent information, record model settings and preserve unedited responses. Repeat across independent contexts where practical. One favorable example cannot establish a general advantage.

</details>

<details>
<summary>🧩 6.5 Compare implementations</summary>

```ruby
assess :candidate_implementations,
  for: :semantic_fidelity, :operational_fit
```

Preserve the same behavioral contract, business invariants and acceptance criteria across runtimes. Trace each claim to its tested revision and evidence. Identify blocking unknowns before selecting an implementation.

</details>

<details>
<summary>🔎 6.6 Explore perspectives and interpretation</summary>

```ruby
intention "Explore a source's account of conditioning"

inquire :source_passages
distinguish :observed_experience, :interpretation

understand :conditioning

assess :understanding, for: :sufficiency
```

Attribute philosophical claims to their source. A software analogy can clarify a relationship while distorting others. Do not infer subjective awareness or promise insight from a sequence of prompts.

</details>

<details>
<summary>🎯 6.7 Revisit purpose and consequences</summary>

```ruby
intention "Assess a proposed AI-assisted review process"

inquire :motivation, :actual_need
distinguish :capability, :value, :demand
identify :beneficiaries, :affected_parties, :costs
assess :understanding, for: :sufficiency
```

Keep motives and consequences provisional when evidence is missing. Revisit affected questions when new evidence changes a decision. Preserve prior reasoning and leave unrelated work intact.

</details>

[Learning map](#learning-map) · [Next level](#level-7--applied-projects)

## Level 7 — Applied projects

**Learning objective** · Combine intention, sources, roles, constraints and validation into a coherent project inquiry.

**Expected outcome** · A reviewable project plan with acceptance criteria and unresolved questions.

<details>
<summary>📖 Example of a useful response</summary>

> The plan covers project ownership and task access. The proposed checks remain unexecuted until the host supplies results.

This is an illustrative response. Actual answers depend on the supplied context and evidence.

**Learning check** · Ask the learner to identify one remaining unknown and the next authorized check.

</details>

<details>
<summary>🤖 7.1 Rails API team</summary>

Start with the [Rails Specialized Agents case study](https://github.com/enogrob/blog-source/blob/main/_posts/2026-12-23-zoat-rails-specialized-agents.md). Inspect its role selection, specification, contribution order and verification claims.

```ruby
intention "Design a Rails API for projects and tasks"

inquire :requirements, :ownership, :data_constraints
discover :required_specialties, from: :intention
select :candidate_agents, by: :required_specialties
justify :selected_roles

assess :understanding, for: :sufficiency
explain :understanding, as: :report
```

Supply the candidate roles and specification before selection. Ask which acceptance tests would verify ownership and project-task relationships.

</details>

<details>
<summary>🎮 7.2 Browser game</summary>

Read the [Game Specialized Agents case study](https://github.com/enogrob/blog-source/blob/main/_posts/2026-12-23-zoat-game-specialized-agents.md). Identify the intention, specialist contributions, generated code and checks.

```ruby
intention "Design a playable 3D island game"

inquire :game_requirements, :level_plan, :visual_plan
assess :understanding, for: :sufficiency
explain :understanding, as: :game_design
```

Define movement, collection, completion and restart criteria. Browser testing and publication require available tools and authorization. A design description cannot establish playability.

</details>

<details>
<summary>📖 7.3 Compose a learning experience</summary>

Read the [language companion](../.skills/zoat-lang-iop/iop-language-assistance.zoat) for AI asset guidance and the [learning path](#learning-path) for practice. Supply the source material for a study session.

```text
Study this supplied passage with me. Ask one question per turn.
Wait for my response, give feedback, and revisit gaps.
Keep a visible record of what I have demonstrated.
```

Distinguish learner assessment from the assistant's assessment of its own understanding. An ebook URL requires actual access to its content.

</details>

<details>
<summary>🎯 7.4 Capstone</summary>

Choose a real project. State the intention, identify sources, describe relevant assets and define success criteria. Separate requested actions from authorized execution. Include an evidence ledger and unresolved questions.

**Try this** · Present your ZOAT representation and ask for a review against the original material. Revise only the parts challenged by evidence.

</details>

[Learning map](#learning-map) · [Continuous case study](#continuous-case-study--projects-and-tasks)

## Explore examples and catalogs

Use `/zoat explore` to request practical examples of ZOAT elements and catalog entries. Explore is a conversational, read-only convention. It preserves the active intention and does not execute examples, activate skills or change catalogs.

| Request | Suggested view |
| --- | --- |
| `/zoat explore` | A short menu of relevant examples |
| `/zoat explore :elements` | Core expressions and their uses |
| `/zoat explore :catalogs` | Available catalog types and references |
| `/zoat explore :skills` | Skill entries with example use cases |
| `/zoat explore :agents` | Agent roles and example responsibilities |
| `/zoat explore :rags` | Retrieval profiles and source relationships |
| `/zoat explore :examples, for: :rails` | Examples tailored to Rails |
| `explore :examples, from: :project_zoat` | Examples scoped to the declared project source |

For each suggestion, show its purpose, a copyable example and relevant elements or catalog references. Identify examples taken from a catalog and examples generated for the request. Consult the catalog index and relevant entries when accessible. Report unavailable material and avoid claiming a catalog entry was read when it was not.

### Example — Rails request routing

```ruby
intention "Understand Rails request routing"

inquire :routes, :controllers

understand :request_lifecycle

assess :understanding, for: :sufficiency
explain :request_lifecycle, as: :text
```

When displaying ZOAT examples, place one blank line before and after each standalone `understand` expression, including its continued arguments. Keep related expressions grouped and preserve block indentation. An example is a request for interpretation and does not establish execution. Ask separately to run an authorized action or enter a guided study session.

## Interactive help and vocabulary

Help is read-only. It does not change the active intention, understanding, evidence or checkpoints, retrieve sources, invoke a reviewer or execute a tool. Topic names below are conversational conventions; availability depends on the guidance and host.

### Start with the menu

```ruby
help
```

The default view contains **Current Session**, **Commands & Expressions** and **Contextual Help**. Unknown session fields should remain unknown. `/zoat help` and `help :commands` request the same overview. A focused topic can be shorter.

### Explore the help topics

The index groups the documented help topics. Expand a group for copyable requests. Send them separately to explore one topic at a time.

<details>
<summary>🧭 Navigation and syntax</summary>

Find the command menu, syntax conventions and output forms.

`help :commands` · `help :syntax` · `help :examples` · `help :output` · `help :explain` · `help :explicate` · `help :zoat`

```ruby
help :commands
help :syntax
help :examples
```

</details>

<details>
<summary>🏗️ Architecture</summary>

Explore Core IOP, AI assets and host realization. Narrow an architecture query to a layer or element.

`help :architecture` · `help :layers` · `help :layer_1` · `help :layer_2` · `help :layer_3` · `help :responsibilities`

```ruby
help :architecture
help :architecture, layer: 2
help :architecture, layer: 3, element: :authorization
```

</details>

<details>
<summary>🎯 Intent and inquiry</summary>

Explore purpose, focus, assumptions, qualified understanding and adequacy.

`help :intention` · `help :inquiry` · `help :observation` · `help :attention` · `help :assumptions` · `help :understanding` · `help :sufficiency` · `help :reflection` · `help :judgment`

```ruby
help :intention
help :inquiry
help :understanding
help :sufficiency
```

</details>

<details>
<summary>🔬 Evidence and revision</summary>

Inspect support, competing claims, changes and time scope.

`help :evidence` · `help :claim_support` · `help :contradictions` · `help :correction` · `help :provenance` · `help :traceability` · `help :temporal_scope` · `help :correlation` · `help :reconstruction` · `help :open_to_revision`

```ruby
help :evidence
help :provenance
help :contradictions
help :correction
```

</details>

<details>
<summary>📖 Language and semantics</summary>

Explore meanings, visual identities and contextual vocabulary. Deep semantics is a candidate help option.

`help :evolution` · `help :semantics` · `help :vocabulary` · `help :visual_vocabulary` · `help :icons` · `help :interpretation` · `help :perspectives` · `help :philosophical_inquiry` · `help :knowledge_transmission`

```ruby
help :semantics, depth: :deep
help :vocabulary, topic: :technical
help :visual_vocabulary
```

</details>

<details>
<summary>📚 Sources and assets</summary>

Explore source context, skills, roles and scoped continuity. Help does not read a source or invoke a role.

`help :sources` · `help :skills` · `help :ai_domain` · `help :collaboration` · `help :memory` · `help :orders` · `help :carry`

```ruby
help :sources
help :skills
help :ai_domain
help :collaboration
```

</details>

<details>
<summary>🔌 Retrieval and capabilities</summary>

Separate retrieval patterns, protocol connections and available host capabilities.

`help :rag` · `help :mcp` · `help :generative_ai` · `help :capabilities` · `help :capability_selection` · `help :implementation_selection` · `help :compatibility`

```ruby
help :rag
help :mcp
help :capabilities
```

</details>

<details>
<summary>🛡️ Host and governance</summary>

Understand action boundaries, approval, invariants and evidence of results.

`help :realization` · `help :authority` · `help :guardrails` · `help :invariants` · `help :bounded_actions` · `help :outcomes` · `help :verification`

```ruby
help :realization
help :authority
help :guardrails
help :verification
```

</details>

<details>
<summary>🧪 Experiments and evaluation</summary>

Explore bounded comparisons, criteria and observed results.

`help :experiment` · `help :harness` · `help :benchmarks` · `help :correlation` · `help :claim_support`

```ruby
help :experiment
help :harness
help :benchmarks
```

</details>

<details>
<summary>💡 Purpose and consequences</summary>

Examine needs, beneficiaries and possible consequences.

`help :motivation` · `help :value` · `help :consequences` · `help :use_cases`

```ruby
help :motivation
help :value
help :consequences
```

</details>

<details>
<summary>🎓 Learning and readability</summary>

Explore guided practice and host-dependent Study Mode availability.

`help :practice` · `help :skill_development` · `help :study_mode` · `help :learning_resources` · `help :readability`

```ruby
help :practice
help :study_mode
help :learning_resources
```

</details>

<details>
<summary>🔄 Human direction and continuity</summary>

Explore revisiting work, changing direction and resuming from available context.

`help :cycles` · `help :revisit` · `help :interrupt` · `help :redirect` · `help :cancel` · `help :resume`

```ruby
help :interrupt
help :redirect
help :resume
```

</details>

<details>
<summary>🔍 Help isolation and review</summary>

Inspect help boundaries and optional review scope. Help never starts a review.

`help :isolation` · `help :help_isolation` · `help :reviewer`

```ruby
help :isolation
help :reviewer
```

</details>

### Scoped help examples

```ruby
help :architecture, element: :agent
help :architecture, layer: 3, element: :authorization
help :vocabulary, topic: :narrative
help :vocabulary, full: true
help :evolution
```

These requests explain a scope or display vocabulary. They do not activate a layer, load a skill or change the current understanding. Options such as `depth:` and `layer:` are interpreted help conventions.

### Interactive help — sources and reviewer

Help explains a topic without changing the active intention or starting a review. Use the reviewer only when you explicitly request a review.

<details>
<summary>📚 1. Discover available sources</summary>

```ruby
help :sources

sources
```

The source list can include declared references and host-exposed document or tab metadata. Ask which content was actually read. A visible URL or tab title does not establish access to its contents.

</details>

<details>
<summary>🌐 2. Refer to the current source</summary>

```ruby
help :sources

inquire :provenance, from: :current
```

`:current` refers to the unambiguous active contextual source. Use `:current_tab` only when the host exposes the selected tab. If several sources qualify, name the intended source. If none is available, provide the content or an explicit reference.

```ruby
source :review_target, text: "Only project owners may edit tasks."

inquire :ownership_rules, from: :review_target
```

</details>

<details>
<summary>🔍 3. Review an inferred target</summary>

```ruby
help :reviewer

sources
```

After identifying the intended source, request the review separately.

```ruby
invoke :zoat_reviewer

explain :review_report, as: :text
```

With no `with:`, the reviewer can resolve an unambiguous current source. It should report the resolved target and its origin. If the target is ambiguous or inaccessible, it should ask for the source. Listing sources alone does not start a review.

</details>

<details>
<summary>📌 4. Select an explicit target</summary>

```ruby
source :review_target, text: "Only project owners may edit tasks."

invoke :zoat_reviewer, with: :review_target

explain :review_report, as: :text
```

An explicit `with:` takes precedence over the current source. If that target cannot be read, report the limitation without silently substituting another source. Review findings are read-only. Syntax checks require an available parser and do not establish semantic correctness or execution.

</details>

<details>
<summary>Review a selected browser tab</summary>

```ruby
tabs
```

When the host exposes the current browser session, the response can include each tab's identifier, title and URL. Narrow the list if useful.

```ruby
tabs where: { domain: "github.com" }
```

Copy the identifier returned for the intended tab. Replace `TAB_ID` with that exact value.

```ruby
invoke :zoat_reviewer, tab: "TAB_ID"

explain :review_report, as: :text
```

The reviewer must resolve the selected tab and read accessible content before assessing it. If the host cannot enumerate tabs or read the target, provide a URL or paste the content. `sources` may show host-exposed context, but it does not guarantee a list of all tabs. Listing does not navigate or start a review.

</details>

**Try this** · Supply a short ZOAT example, request `help :reviewer`, then invoke the reviewer. Which source did it inspect? Which checks were actually run?

### Use help and its resources

<details>
<summary>📖 Open topic help</summary>

Send one request at a time. Start with the overview, then choose a topic.

```text
/zoat help
```

```ruby
help :intention
```

```ruby
help :semantics, depth: :deep
```

Topic help explains meanings, status, examples and limits. The deep semantics request is a candidate convention for exploring documented commitments, hypotheses and unresolved questions. Help does not revise the active understanding or invoke a tool or reviewer.

**Try this** · Ask for `help :sufficiency`, then explain how the answer depends on your intention.

</details>

<details>
<summary>📚 Inspect sources and recall context</summary>

Declare a source once with a stable name. A URL or path identifies intended material. Check whether the host actually read it.

```ruby
source :rails_guides,
  uri: "https://guides.rubyonrails.org/"
```

```ruby
help :sources
```

```ruby
sources
```

```ruby
recall :rails_guides
```

`help :sources` explains the convention. `sources` requests the available source inventory, distinguishing catalog entries, conversation references and host-exposed resources. Report which content was read. `recall` refers to previously identified context and does not guarantee a fresh fetch or durable memory.

```ruby
sources type: :documentation
```

```ruby
skills domain: :software_engineering
```

These filters apply when source kinds or skill domains are known. See the [source ontology](zoat-source-ontology.md) and [catalog](zoat-source-catalog.md) for scope and verification.

```ruby
intention "Understand Rails routing"

inquire :routing, from: :rails_guides
```

Ask which pages and revisions were read. If only a URL was declared, supply the relevant content or request authorized retrieval. A host may expose a current document or tab. The candidate `:current` refers to an unambiguous current source, while `:current_tab` requires an exposed selected tab. If several sources qualify, name the intended one.

**Try this** · Which is stronger evidence for a routing claim, a declared URL or a relevant passage actually read?

</details>

<details>
<summary>🔍 Use the optional ZOAT reviewer</summary>

First read the reviewer help. This explains the role without starting a review.

```ruby
help :reviewer
```

Provide the actual target. For example, declare a repository file and request its review.

```ruby
source :review_target,
  uri: "https://github.com/ezoatworks/zoat",
  ref: "main",
  path: "docs/zoat-lang-iop-guide.md"
```

```ruby
invoke :zoat_reviewer, with: :review_target
```

```ruby
explain :review_report, as: :text
```

The reviewer checks the supplied source for intention, semantic fidelity, vocabulary, collaboration and authority boundaries. It also examines formatting and, when a suitable parser is available, Ruby syntax without executing the examples. Inspect the report for source locations, evidence, limitations and suggested corrections.

When there is one unambiguous current source, the candidate form `invoke :zoat_reviewer` can resolve it from accessible context. An explicit `with:` takes precedence. If the target is ambiguous or inaccessible, provide the file or its contents. The reviewer does not automatically edit or publish it.

A review can be interpreted in the current conversation. Independent agent execution requires a supported, authorized host and evidence of invocation.

**Try this** · Ask the reviewer to distinguish syntax findings, semantic findings and unverified execution claims. Which checks actually ran?

</details>

### Help resources

- [Help and language overview](../.skills/zoat-lang-iop/iop-language-assistance.zoat) — topic routing, source context and read-only help.
- [Interactive mode](../.skills/zoat-lang-iop/iop-language-assistance.zoat) — see `interactive_entry` and `help_isolation`.
- [ZOAT reviewer guidance](../.skills/zoat-lang-iop/iop-language-assistance.zoat) — see `reviewer` for scope and checks.
- [Core IOP ontology](zoat-core-iop-ontology.md) — conceptual meanings and interpretation constraints.
- [Shared construct contracts](../modules/zoat/language/constructs.zoat) — structured reference across layers.
- [Language Specification](zoat-language-specification.md) — design principles and update rules.

## Continuous case study — Projects and tasks

Follow one fictional Rails API review across the three layers. The example is a teaching fixture. No repository, tests or production system have been accessed.

<details>
<summary>📋 Shared specification</summary>

- A project belongs to one user.
- A task belongs to one project.
- A user may read or modify only projects and tasks they own.
- A request for a task under another user's project must not disclose its contents.
- The review should identify missing tests and constraints. Production changes require separate authorization.

The specification leaves the response status for unauthorized requests open. Ask the product owner to decide the contract before asserting an exact status code.

</details>

<details>
<summary>🎯 Step 1 — Core IOP</summary>

```ruby
intention "Understand whether the Rails API design preserves project ownership"

inquire :ownership_rules, :task_access, :acceptance_criteria

understand :ownership_model

assess :understanding, for: :sufficiency

explain :understanding, as: :report
```

**Example response** · A task inherits access constraints from its project. The stated rule supports an ownership check for nested task requests. The exact denial response remains open.

**Try this** · Explain why checking only that a task exists would be insufficient.

</details>

<details>
<summary>🧩 Step 2 — AI assets</summary>

```ruby
source :api_spec, file: "project-task-spec.md"

agent :rails_reviewer do
  goal "Review ownership behavior against the specification"
  knows :rails, :authorization

  source :rails_guides,
    uri: "https://guides.rubyonrails.org/"

  produces :review_memo
end

invoke :rails_reviewer,
  with: :api_spec,
  question: "Which ownership tests should the review require?"
```

For practice, save the shared specification above as `project-task-spec.md` or paste it into the conversation. The file declaration alone does not create or read it. The role and invocation are candidate conversational expressions.

**Example response** · Check that an owner can access their own task and that another user cannot access its contents. Check the nested project-task relationship. The denial status needs a product decision. These are proposed tests.

**Try this** · Which source supplies the business rule, and which source could explain Rails conventions?

</details>

<details>
<summary>⚙️ Step 3 — Host realization</summary>

```ruby
intention "Review the ownership tests for the supplied revision"

require_evidence :test_results
require_approval :production_release

assess :validation, for: :sufficiency
explain :understanding, as: :report
```

A host needs the actual repository revision, test environment, permission to run tests and any required release approval. Ask for the test command, revision, results and coverage. The request itself does not run tests.

**Example response** · No test receipt or release approval was supplied. The proposed checks cover cross-user access, but implementation correctness and release readiness remain unverified.

**Try this** · If a test passes on an older revision, what must be checked before applying it to the current revision?

</details>

<details>
<summary>🔄 Step 4 — Review and revise</summary>

Suppose a fictional test report for revision A says the owner test passed. It contains no cross-user test. The report supports the owner case only. Request the missing test and retain the limitation in the review memo.

```ruby
observe "Owner access test passed on revision A",
  source: :sample_test_report

hypothesize "Cross-user access may be insufficiently restricted"

inquire :cross_user_test, :reviewed_revision

assess :understanding, for: :sufficiency
```

**Example response** · The sample report supports owner access on revision A. Cross-user denial remains untested in the supplied report. The hypothesis is unresolved.

**Learning check** · Write a short review separating the supported claim, the open question and the next authorized check.

</details>

[Learning map](#learning-map) · [Interactive help](#interactive-help-and-vocabulary)



## Visualizing a skill's complete architecture

Use this worked example to explore how ZOAT describes its own language skill. The request combines the language guidance with the Mermaid visualization skill and asks for a source-grounded architectural map.

```ruby
source :project_zoat,
  uri: "https://github.com/enogrob/project-zoat",
  ref: "main", catalog: "catalogs/skills.zoat"

apply_skill :zoat_lang_iop, from: :project_zoat

apply_skill :zoat_visual_mermaid,
  visual_profile: :conversational,
  with: :emoticons,
  font_size: 13

intention "Visualize the complete architecture of zoat_lang_iop"

inquire :skill, :companion, :catalogs, :documentation,
  from: :project_zoat

understand :architecture,
  including: [

    :layers, :vocabulary, :routing, :agents, :skills,
    :sources, :rags, :workflows, :constraints, :host_capabilities
  ]

assess :understanding,
  for: [:accuracy, :completeness, :consistency]

explain :understanding,
  as: :mermaid,
  view: :complete,
  visual_profile: :conversational
```

The host needs access to the referenced files. The `apply_skill` expression requests the visual skill with the conversational profile and functional symbols where supported. These expressions request interpretation in context. The `view: :complete` selector is a proposed conversational convention for the views below. Its interpretation depends on the available guidance. Catalog entries do not grant access or execute agents.

### Worked example — connected views

Each diagram requests a 13px font, 200px label wrapping width, 8px padding, 36px node spacing and 44px rank spacing. Nodes size naturally to their labels. Semantic colors follow the guide’s existing palette. Blue indicates context, teal guidance, green understanding, yellow governance, purple evidence and orange host capabilities. Renderer support may vary.

<details>
<summary>Architecture and skill structure</summary>

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontSize":"13px"},"flowchart":{"minNodeWidth":0,"wrappingWidth":200,"padding":8,"nodeSpacing":36,"rankSpacing":44}}}%%
flowchart TD
  A(["🎯 User intention"]) --> B(["🎯 Core IOP"])
  C(["🧩 AI assets"]) -->|Use concepts from| B
  B -.->|Request capabilities from| D(["⚙️ Host realization"])
  D -->|Supply observed results to| B
  B --> E(["🔎 Inquiry · 🧠 Understanding · ⚖️ Assessment · 📖 Explanation"])
  classDef context fill:#D6EAF8,stroke:#496F91,color:#3E342C
  classDef understanding fill:#DDEDC0,stroke:#607C2E,color:#3E342C
  classDef guidance fill:#CDEEE4,stroke:#317C6B,color:#3E342C
  classDef host fill:#D5D8F6,stroke:#6267A5,color:#3E342C
  class A context
  class B,E understanding
  class C guidance
  class D host
```

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontSize":"13px"},"flowchart":{"minNodeWidth":0,"wrappingWidth":200,"padding":8,"nodeSpacing":36,"rankSpacing":44}}}%%
flowchart TD
  C(["📚 Skill catalog"]) -->|Resolves alias lang_iop| S(["🧭 zoat_lang_iop"])
  S --> M(["📄 SKILL.md"])
  M -->|References| G(["📄 iop-language-assistance.zoat"])
  G --> R(["🧭 Topic routing and semantic guidance"])
  classDef context fill:#D6EAF8,stroke:#496F91,color:#3E342C
  classDef guidance fill:#CDEEE4,stroke:#317C6B,color:#3E342C
  classDef understanding fill:#DDEDC0,stroke:#607C2E,color:#3E342C
  class C,M context
  class S,G guidance
  class R understanding
```

</details>

<details>
<summary>Topic routing and catalog relationships</summary>

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontSize":"13px"},"flowchart":{"minNodeWidth":0,"wrappingWidth":200,"padding":8,"nodeSpacing":36,"rankSpacing":44}}}%%
flowchart TD
  R(["🎯 User request"]) --> T(["🧭 Identify topic"])
  T -->|Language| L(["🎯 Core IOP guidance"])
  T -->|Resources| S(["📚 Source catalog"])
  T -->|Roles| A(["🤖 Agent catalog"])
  T -->|Retrieval| G(["📚 RAG catalog"])
  T -->|Processes| W(["🔄 Workflows and sessions"])
  L --> O(["📖 Contextual response"])
  S --> O
  A --> O
  G --> O
  W --> O
  classDef context fill:#D6EAF8,stroke:#496F91,color:#3E342C
  classDef guidance fill:#CDEEE4,stroke:#317C6B,color:#3E342C
  classDef understanding fill:#DDEDC0,stroke:#607C2E,color:#3E342C
  classDef evidence fill:#E3D1F2,stroke:#8050A1,color:#3E342C
  class R,S context
  class T,A,W guidance
  class L,O understanding
  class G evidence
```

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontSize":"13px"},"flowchart":{"minNodeWidth":0,"wrappingWidth":200,"padding":8,"nodeSpacing":36,"rankSpacing":44}}}%%
flowchart TD
  I(["📚 Catalog index"]) --> S(["🧭 Skills"])
  I --> A(["🤖 Agents"])
  I --> G(["🤖 Agent groups"])
  I --> R(["📚 RAG profiles"])
  I --> C(["📚 Sources"])
  I --> W(["🔄 Workflows"])
  I --> T(["🔄 Sessions"])
  G -->|Groups| A
  W -->|May reference| S
  W -->|May use| R
  R -.->|Requires source binding| C
  T -->|May invite| A
  classDef context fill:#D6EAF8,stroke:#496F91,color:#3E342C
  classDef guidance fill:#CDEEE4,stroke:#317C6B,color:#3E342C
  classDef evidence fill:#E3D1F2,stroke:#8050A1,color:#3E342C
  class I,C context
  class S,A,G,W,T guidance
  class R evidence
```

</details>

<details>
<summary>Evidence, realization and interpretation boundaries</summary>

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontSize":"13px"},"flowchart":{"minNodeWidth":0,"wrappingWidth":200,"padding":8,"nodeSpacing":36,"rankSpacing":44}}}%%
flowchart TD
  I(["🎯 Intention"]) --> D(["🔎 Discover resources"])
  D --> C(["⚙️ Check access"])
  C -->|Accessible| Q(["🔎 Conduct inquiry"])
  C -->|Unavailable| L(["⚠️ Disclose limitations"])
  Q --> E(["🔬 Collect evidence"])
  E --> A(["⚖️ Assess sufficiency"])
  A -->|More needed| Q
  A -->|Sufficient| X(["📖 Explain or realize"])
  L --> X
  classDef context fill:#D6EAF8,stroke:#496F91,color:#3E342C
  classDef guidance fill:#CDEEE4,stroke:#317C6B,color:#3E342C
  classDef governance fill:#FFE6A3,stroke:#936600,color:#3E342C
  classDef evidence fill:#E3D1F2,stroke:#8050A1,color:#3E342C
  classDef understanding fill:#DDEDC0,stroke:#607C2E,color:#3E342C
  class I context
  class D,Q guidance
  class C,L,A governance
  class E evidence
  class X understanding
```

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontSize":"13px"},"flowchart":{"minNodeWidth":0,"wrappingWidth":200,"padding":8,"nodeSpacing":36,"rankSpacing":44}}}%%
flowchart TD
  N(["🟢 ZOAT notation"]) -->|Describes| I(["🎯 Intention"])
  N -->|Guides| S(["🔎 Resource selection"])
  N -->|Requests| A(["▶️ Actions"])
  S --> C(["📚 Catalog entries"])
  A --> H(["⚙️ Host capabilities"])
  H --> P(["⚖️ Permission checks"])
  P -->|When authorized| E(["▶️ Execution"])
  E --> O(["🔬 Observed results"])
  classDef context fill:#D6EAF8,stroke:#496F91,color:#3E342C
  classDef guidance fill:#CDEEE4,stroke:#317C6B,color:#3E342C
  classDef host fill:#D5D8F6,stroke:#6267A5,color:#3E342C
  classDef governance fill:#FFE6A3,stroke:#936600,color:#3E342C
  classDef evidence fill:#E3D1F2,stroke:#8050A1,color:#3E342C
  class N,I,C context
  class S,A guidance
  class H,E host
  class P governance
  class O evidence
```

</details>

### Reuse with another skill

Replace the source and skill identifier with the target skill. Keep the inquiry scoped to its instructions, companions and relevant dependencies. Ask the host to identify unread sources and distinguish declared capabilities from observed execution.

```ruby
intention "Visualize the architecture of the selected skill"

inquire :skill, :companions, :dependencies

understand :architecture

assess :understanding, for: [:accuracy, :completeness]

explain :understanding, as: :mermaid, view: :complete
```

## Memory and recall

ZOAT memory describes information to retain within a scope. The language can express what to remember and what to recall. A host or an explicit portable checkpoint provides the means to retain and retrieve it.

```ruby
agent :project_reviewer do
  remembers :architecture_decisions,
    scope: :project
end

inquire :available_decision_history
```

This declares a retention intention for project decisions. It does not prove that a database was written or that a later conversation can retrieve the decisions.

### Choose a scope

| Scope | Example | Continuity boundary |
| --- | --- | --- |
| Session | Current discovery findings | Available session context |
| Project | Architecture decisions | Authorized project storage |
| User | Explanation preferences | User-approved memory context |
| Agent | Reviewer findings | Authorized role or task history |

These are conceptual scopes. Actual support and access depend on the host and the chosen storage.

### Recall a checkpoint

```ruby
session :zoat_architecture, on: :start
```

The discovery template uses `recall :session_memory` to look for a checkpoint associated with the named session. When available, read it, check its scope and source versions, reassess assumptions, and resume from the recorded next steps. If no checkpoint is accessible, report the gap and request one or start fresh.

```ruby
session :zoat_architecture, on: :end
```

The end hook produces a portable checkpoint containing the intention, understanding, decisions, evidence, unknowns and next steps. Include known conversation metadata when appropriate. The hook should return an existing checkpoint on repeated end requests.

### Storage options

| Option | Use | Limitation |
| --- | --- | --- |
| Conversation context | Continue while context is available | Context can be truncated |
| Portable checkpoint | Copy into another chat | Requires supplying the checkpoint |
| GitHub file | Version project or private checkpoints | Requires authorized repository access and a write |
| Database | Store structured checkpoints and query them | Requires a connected host with read and write capabilities |

A database is optional. PostgreSQL can hold structured checkpoints and, with a suitable vector extension, support similarity search. The host must implement storage, access controls and retrieval. HOLOFLUX can help reassess retrieved understanding. A chat URL provides provenance and does not grant access to a private conversation.

For a durable save, verify the write result and subsequently read the intended checkpoint. Record its identity, version, source references and scope. Keep private checkpoints out of public repositories.

## Discovery sessions and memory

A discovery session can span several conversations. Give it a stable name, use the discovery template, and export a checkpoint when ending. The [session catalog](../catalogs/sessions.zoat) defines the template and its hooks. The [session guide](zoat-sessions.md) describes the lifecycle and [discovery guide](zoat-discovery-session.md) describes the research phases.

### Start and inspect

```ruby
session :zoat_architecture, from: :discovery do
  intention "Understand ZOAT architecture"
end

session :zoat_architecture, on: :start
```

The start hook looks for an accessible checkpoint associated with the session. When one is available, it checks scope, freshness and evidence before continuing. Without one, it starts from available context and reports the missing checkpoint.

```ruby
session :zoat_architecture, on: :status
```

Status reports the current state without changing it. The session name identifies the discovery and can be reused in another chat.

### Include conversation metadata

You can supply a title and URL when you know them.

```ruby
conversation do
  title "ZOAT Architecture Discovery"
  title_source :inferred
  uri "https://chatgpt.com/c/CHAT_ID"
end
```

Replace `CHAT_ID` with the actual conversation ID. An inferred title is a suggested label; use the actual title when supplied or exposed by the host. Omit unknown values or mark them unavailable. A private chat URL is a reference and does not grant access to the chat or its checkpoint.

### End and export

```ruby
session :zoat_architecture, on: :end
```

The end hook consolidates understanding, decisions and evidence, records unknowns and next steps, and produces a portable checkpoint before closing. It includes available conversation metadata. A representative checkpoint follows.

```ruby
checkpoint :zoat_architecture do
  version 1
  session :discovery
  status :ended

  intention "Understand ZOAT architecture"

  conversation do
    title "ZOAT Architecture Discovery"
    title_source :inferred
    uri :unavailable
  end

  understanding :core_iop, :ai_domain, :host_realization
  decision :preserve_session_context
  source :session_catalog,
    uri: "https://github.com/enogrob/project-zoat/blob/main/catalogs/sessions.zoat"
  unknown :automatic_retrieval
  next_step :explore_architecture
end
```

The checkpoint is an illustrative export. A real checkpoint should record the findings and evidence actually available. Generating it in chat does not save it to GitHub. External storage requires an authorized destination and a supported write.

### Resume in another chat

Copy the checkpoint into the new conversation, or provide an authorized accessible location containing it. Then request

```ruby
session :zoat_architecture, on: :start
```

The start hook can restore the supplied or retrieved checkpoint and reassess its evidence. A session name or chat URL alone does not guarantee cross-chat recall.

### Repeated end requests

The end hook should return an existing accessible checkpoint on repeated requests. If the session was marked ended without a checkpoint, attempt to generate one from accessible context and report any gaps. If generation fails, report the failure and keep an active session open unless the user explicitly requests closure without a checkpoint. Status remains read-only.

These expressions are experimental conversational guidance. Their behavior depends on the model and available host capabilities. They do not register commands or guarantee durable storage.

## Learning checkpoints

| Topic | Evidence to collect | Status |
| --- | --- | --- |
| 🎯 Intention | Learner writes a scoped intention | Not assessed |
| 🔎 Inquiry | Learner identifies a focused question | Not assessed |
| 📚 Evidence | Learner distinguishes a hypothesis from support | Not assessed |
| 🔗 Sources | Learner identifies access and provenance | Not assessed |
| 🤖 Agents | Learner explains scope and handoff | Not assessed |
| ⚙️ Host | Learner identifies a permission or result gap | Not assessed |
| 🏁 Capstone | Learner maps intention to evidence | Not assessed |

Update the table from actual learner responses. Ask for a hint, a review or a different topic at any point. When resuming, provide the checkpoint and recheck its source and scope. The transcript alone does not guarantee persistent memory.

## References

### Teaching authority

- [Agent Skills source catalog](zoat-source-catalog.md) — discovery, examples and verification.
- [Source ontology](zoat-source-ontology.md) — dimensions, mixed-source examples and validation scenarios.

- [Core IOP ontology](zoat-core-iop-ontology.md) — conceptual relationships and interpretation constraints.

- [Public ZOAT Lang IOP skill](https://github.com/enogrob/project-zoat/blob/main/.skills/zoat-lang-iop/SKILL.md) — concise entry point and interactive banner.
- [Public language guidance](https://github.com/enogrob/project-zoat/blob/main/.skills/zoat-lang-iop/iop-language-assistance.zoat) — detailed semantics, source verification, formatting and help.
- [Public Quick Start](https://github.com/enogrob/project-zoat#quick-start--start-zoat-interactive-mode) — current project-based invocation.



## Browsing source views

Use `sources as: :views` to discover the specialized browsing commands. The views `skills`, `books`, `docs`, `papers`, `specs`, `tools`, `plugins`, `agents` and `mcp_servers` share the [source catalog](zoat-source-catalog.md) and the unified source options.

```ruby
sources as: :views
```

```ruby
docs domain: :rails
```

```ruby
specs action: :inspect, source: :epub_specification
```

Listing is read-only. Discovery beyond the catalog, inspection and execution depend on available host capabilities and permissions. See the [source ontology](zoat-source-ontology.md#specialized-source-views) for category mappings.

### Browse host capabilities

```ruby
tools scope: :available

plugins scope: :available
```

These requests depend on host inventory support. Check the observed status before assuming a capability is connected or authorized. See the [source catalog](zoat-source-catalog.md#host-tools-and-plugins).

### Inspect one connected provider

To see the tools that the current host exposes for a provider, request a read-only inventory.

```ruby
tools :vidiq

tools :vidiq, as: :table, with: :capabilities

tools :vidiq, where: { capability: :transcript }
```

The provider name is a conversational selector. The host resolves it against its actual inventory. Show observed tool identifiers, descriptions and capabilities, plus cost and authorization status when known. If the host cannot enumerate tools, report that limitation and offer catalog references. Listing does not invoke vidIQ or consume execution credits.

To use a tool, request the task separately and check access and cost first. For example, `inquire :transcript, from: :video, using: :vidiq` requests a transcript when the host can resolve and authorize the provider.

---

Crafted (c) 2026 by Zoatworks - **Turning Complexity into Understanding**

Licensed under the [Apache License 2.0](../LICENSE), unless otherwise indicated.

## Ruby DSL and metaprogramming

For questions about Ruby-shaped syntax, consult the [Ruby DSL guide](zoat-ruby-dsl-guide.md). The language skill can use `:zoat_knowledge` and `:ruby_dsl_reference` when relevant. ZOAT remains conversational notation and does not require a Ruby runtime.
