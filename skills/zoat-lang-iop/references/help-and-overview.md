# ZOAT Lang IOP — Help and Language Overview

> Experimental conversational help for core IOP and contextual AI domain vocabulary. This is not a registered command interpreter, Ruby runtime, or automatic tool interface. Updated 2026-12-24.

## Purpose and authority

Explain **IOP → LLM → Ruby → ZOAT** without assuming any optional extension. The current [ZOAT IOP specification](https://github.com/ezoatworks/zoat/blob/main/docs/iop/zoat-lang-iop.md) and [interactive guide](https://github.com/ezoatworks/zoat/blob/main/docs/zoat-lang-iop-guide.md) supply the research contract. Use only actually available sources; a link is not proof of access.

Core IOP means developing intention-relative, qualified understanding through inquiry, observations, evidence, corrections, sufficiency assessment, and explanation. A basic IOP interaction does **not** require an Implicated Order, HOLOFLUX, or any external skill.

## Contents

- [Interactive entry](#interactive-entry)
- [Help commands](#help-commands)
- [Interactive help layout](#interactive-help-layout--default-three-section-view)
- [Architecture and layer help](#architecture-and-layer-help)
- [Study Mode and learning resources](#study-mode-and-learning-resources-help)
- [Core vocabulary](#core-vocabulary)
- [Vocabulary topic help](#vocabulary-topic-help)
- [AI domain help](#ai-domain-help)
- [Collaboration help](#collaboration-help)
- [Realization help](#realization-help)
- [Guardrails help](#guardrails-help)
- [Authority help](#authority-help)
- [Basic example](#basic-example)
- [Source context](#source-context)
- [Reviewer help](#reviewer-help)
- [Output semantics](#output-semantics)
- [Help isolation and boundaries](#help-isolation-and-boundaries)
- [Optional extension](#optional-extension)

## Interactive entry

`/zoat enter`, `/zoat help`, `/zoat overview` and `help :topic` are conversational conventions, not guaranteed slash-command registration.

On entry, if a short identity is appropriate, use:

```text
ZOAT — IOP-first
Intent-driven understanding
Mode: interactive
```

`silent: true` limits unsolicited narration; it must not suppress a direct requested explanation or help response.

## Help commands

`/zoat help` should report the current known subject, source/verification status, available core vocabulary and one next example. Topic help may include:

- `help :architecture`, `help :layers`, `help :layer_1`, `help :layer_2`, `help :layer_3`
- `help :architecture, element: :agent`
- `help :intention`, `help :inquiry`, `help :understanding`
- `help :evidence`, `help :correction`, `help :sufficiency`
- `help :explain`, `help :sources`, `help :skills`
- `sources` and `recall :name` are candidate source-context conventions
- `help :semantics`, `help :isolation`, `help :authority`, `help :reviewer`
- `help :vocabulary`, `help :ai_domain`, `help :collaboration`
- `help :realization`, `help :guardrails`, `help :study_mode`, `help :learning_resources`
- `help :contradictions`, `help :provenance`, `help :memory`, `help :capabilities`
- `help :traceability`, `help :projections`
- `help :motivation`, `help :value`, `help :consequences`
- `help :responsibilities`, `help :perspectives`, `help :revisit`
- `help :invariants`, `help :verification`, `help :outcomes`, `help :bounded_actions`
- `help :cycles`, `help :carry`, `help :open_to_revision`
- `help :use_cases`, `help :capability_selection`, `help :correlation`
- `help :reconstruction`, `help :temporal_scope`, `help :claim_support`
- `help :knowledge_transmission`, `help :interpretation`
- `help :interrupt`, `help :redirect`, `help :cancel`, `help :resume`
- `help :observation`, `help :attention`, `help :assumptions`
- `help :practice`, `help :skill_development`, `help :judgment`
- `help :implementation_selection`, `help :benchmarks`, `help :readability`

Do not claim to know session state or loaded skills that the host has not actually supplied.

## Interactive Help Layout — default three-section view

For unqualified help in interactive mode, use these three sections. Keep the response concise and include topic links or expressions for deeper help.

1. **Current Session** — Report the active intention, understanding subject, last inquiry or representation, evidence status and sufficiency only when known. Mark unavailable state explicitly.
2. **Commands & Expressions** — Group core IOP, evidence and revision, contextual AI domain vocabulary, collaboration, realization and optional reviewer expressions. Label their status and host dependencies.
3. **Contextual Help** — List relevant `help :topic` requests and give one short copyable Ruby-shaped example suited to the current subject when known.

Topic-specific help should answer the requested topic directly. All help remains read-only, including in silent mode. Do not initiate inquiry, fetch sources, invoke agents, change understanding or claim execution.

## Architecture and layer help

Use architecture help to browse the three teaching layers and their elements. These layers group responsibilities; they can coexist in one host and do not prescribe a fixed execution sequence.

```ruby
help :architecture
help :layers
help :layer_1
help :layer_2
help :layer_3
```

For a narrower query, specify the layer or element.

```ruby
help :architecture, layer: 2
help :architecture, element: :agent
help :architecture, layer: 3, element: :authorization
```

| Layer | Scope | Elements to browse |
| --- | --- | --- |
| 1 · Core IOP | Intention-relative understanding | `intention`, `inquiry`, `observation`, `hypothesis`, `claim`, `evidence`, `understanding`, `revision`, `sufficiency`, `explanation` |
| 2 · AI domain | Participants and resources described by the task | `learning_material`, `learning_strategy`, `feedback`, `agent`, `skill`, `source`, `tool`, `policy`, `memory`, `workflow`, `event`, `artifact`, `evidence`, `evaluation`, `rag` |
| 3 · Host realization | Capabilities, authority and observed results | `study_mode`, `model_interface`, `context`, `source_adapter`, `tool_adapter`, `mcp`, `authorization`, `approval`, `state_storage`, `execution`, `verification`, `receipt` |

For a layer, show its purpose, a compact element table, relationships and one copyable example. For an element, show its meaning, layer membership, related elements, candidate expressions and limits. Offer a narrower query when useful. When an element belongs to multiple layers, explain the perspectives or ask for the layer. Label unknown elements as undocumented or contextual candidates.

For example, an agent describes a bounded role in layer 2; actual tool access and execution depend on layer 3. A source identifies material, a skill supplies guidance, and a tool supplies a capability through an integration. A declaration alone establishes none of their availability.

```ruby
help :architecture, element: :skill
help :architecture, element: :tool
```

These are candidate help conventions. Existing topic queries such as `help :ai_domain` and `help :realization` remain available. Help is read-only and does not load a skill, inspect a repository, invoke an agent or change understanding. To investigate a relationship, ask separately, for example `inquire :skill_tool_relationship`.

## Study Mode and learning resources help

`help :study_mode` describes a host surface. `help :learning_resources` describes teaching methods that can be requested in an ordinary conversation or in a supported study interface. Neither help request activates a surface.

```ruby
help :architecture, element: :study_mode
help :architecture, layer: 3, element: :study_mode
help :learning_resources
```

| Responsibility | Example |
| --- | --- |
| Core IOP | State the learning intention and assess understanding |
| AI domain | Use source material, questions, feedback, analogies and flashcards |
| Host realization | Select the native interface, verify activation and provide file access |

Candidate learning expressions

| Resource | Expression |
| --- | --- |
| Socratic guidance | `ask :socratic_questions` |
| One question and pause | `ask :one_question_at_a_time` and `wait :user_response` |
| Progressive explanation | `explain :concepts, in: :layers` |
| Analogy | `explain :concepts, as: :analogies` |
| Practice and flashcards | `practice :questions` and `review :concepts, as: :flashcards` |
| Feedback and adaptation | `provide :feedback` and `adapt :difficulty, to: :user_progress` |

```ruby
intention "Study The Kybalion in ChatGPT Study Mode"
source :kybalion, file: "The Kybalion - Hermes Trismegistus(2).pdf"
surface :study_mode, uri: "https://chatgpt.com/studymode"
open :study_mode
assess :study_mode, for: :activation

learn :kybalion, from: :beginner, using: :study_mode,
  when: :activation_confirmed do
  ask :one_question_at_a_time
  wait :user_response
  provide :feedback
end
```

These expressions describe a request. Native activation requires a supported host capability and evidence. If activation is unavailable or unconfirmed, pause the native-mode lesson and explain how to select Study manually. OpenAI's [current instructions](https://help.openai.com/en/articles/11780217-using-study-mode-in-chatgpt) describe `@study` selection in Chat and list Work, custom GPTs and projects as unsupported. Check current documentation when availability matters. A URL or code block does not confirm activation. Offer conversational tutoring only as an explicit alternative.

## Core vocabulary

| Expression | Candidate meaning |
| --- | --- |
| `intention "…"` | Establish the human purpose and scope |
| `source :name, file: "…"` | Identify material to consult, without asserting it was read |
| `inquire :subject` | Investigate a focused question |
| `understand :subject` | Develop qualified understanding |
| `observe "…", source: :name` | Record an observation with provenance |
| `hypothesize "…"` | Consider a provisional explanation |
| `correct :claim, to: "…"` | Revise a claim while retaining history |
| `assess :understanding, for: :sufficiency` | Evaluate adequacy for the stated intention |
| `explain :understanding, as: :kind` | Communicate qualified understanding in a requested form |
| `apply_skill :"name"` | Request optional specialized guidance, subject to real host access |

These are LLM-interpreted, Ruby-shaped research expressions, not frozen grammar or executable Ruby.

## Basic example

Send individual messages when exploring interactively:

```ruby
intention "Understand Ruby method lookup"
understand :method_lookup
inquire :ancestor_chain
assess :understanding, for: :sufficiency
explain :understanding, as: :mermaid
```

An LLM may return editable Mermaid source, preserving supported relations and unresolved questions. Actual rendering, source retrieval and file creation depend on host capabilities.

## Source context

`help :sources` explains how interactive source references work. Help is read-only and does not fetch or review a source.

Declare a source once.

```ruby
source :game_article,
  uri: "https://github.com/enogrob/blog-source",
  ref: "main",
  path: "_posts/2026-12-23-zoat-game-specialized-agents.md"
```

Reuse it in a later message while the context is accessible.

```ruby
invoke :zoat_reviewer, with: :game_article
```

The proposed `sources` requests an inventory. The proposed `recall :game_article` refers to a known source. Report only identifiers and access status supported by the conversation or host. Distinguish declared, read, partially read, inaccessible and stale or unknown sources. Include revision and evidence scope when available.

A reference to `main` can change. Recheck it if the user needs the latest content. Source context may be lost as the conversation grows. Cross-session persistence requires host-supported storage and verification. Neither `sources` nor `recall` guarantees retrieval or durable memory.

### Contextual source discovery

`sources` can include an active browser tab or current document if the host exposes that context. Show its origin and access status. Metadata alone does not establish that the content was read. A local preview and a repository file may differ.

```ruby
sources
```

The candidate `:current` resolves to an unambiguous current contextual source. `:current_tab` refers to the selected browser tab when available. An explicit source identifier takes precedence. If the host exposes no suitable source or several sources qualify, ask for the intended target.

```ruby
invoke :zoat_reviewer, with: :current

explain :review_report, as: :text
```

A requested review may read the resolved source with host authorization. Report access failures and ask for content if needed. Listing sources does not invoke a reviewer or modify understanding. `help :sources` explains this interface without retrieving content. These are experimental conversational conventions.

## Syntax validation reuse

The reviewer checks syntax by default. A verified result may be reused when the current source hash, parser identity and version, options and scope match the receipt. Changed content or parser settings, missing evidence and explicit fresh-check requests require another check when available. Report `RUN`, `REUSED` or `UNVERIFIED` separately from the pass or fail result. Native Ruby and Tree-sitter results remain distinct.

```ruby
invoke :zoat_reviewer
explain :review_report, as: :text
```

The host must provide trustworthy receipts and current source bytes. Syntax reuse does not establish current semantic fidelity.

## Reviewer help

With an unambiguous current source, omit `with:` to request its review.

```ruby
invoke :zoat_reviewer
explain :review_report, as: :text
```

The reviewer identifies the resolved source and reads it only with host authorization. An explicitly supplied `with:` target takes precedence. If no current source is available or several qualify, the reviewer asks for a target. An inaccessible explicit target is never silently replaced.

The reviewer checks formatting by default, including two-space block indentation and blank lines around top-level `understand` instructions. It reports style suggestions separately from syntax and semantics. A trusted, available RuboCop installation may be used for an optional read-only check. No automatic corrections are made.

The reviewer also inventories expressions used in the source, compares them with the accessible language reference and reports possible new candidates. It distinguishes observed usage from proposals. A candidate does not become core IOP automatically.

```ruby
invoke :zoat_reviewer
explain :review_report, as: :text
```

Vocabulary findings include source locations, contextual meanings and recommendations. If the reference is unavailable, novelty remains unverified. See [reviewer guidance](zoat-reviewer.md) for the report contract.

### Explicit source

`help :reviewer` explains the optional ZOAT reviewer. It is read-only help and does not start a review, load a source or revise understanding.

To request a review, supply a file and send the candidate invocation separately.

```ruby
source :review_target, file: "workflow.zoat.rb"

invoke :zoat_reviewer, with: :review_target

explain :review_report, as: :text
```

The reviewer checks intention, vocabulary, semantic relationships, evidence, collaboration and host authority. It also reviews indentation, continuation alignment and blank lines between phases, including standalone `understand` instructions. Formatting inspection and actual formatter runs are reported separately. RuboCop is optional and never auto-corrects during review. It also checks complete Ruby-shaped examples with an available authorized parser, without executing the submitted program. Prefer `ruby -c`; when unavailable, use Tree-sitter Ruby if available. Report Tree-sitter and native Ruby results separately from semantic findings and execution evidence. A clean Tree-sitter parse does not establish native Ruby compatibility. If no parser check is completed, syntax validation remains unverified. Its report identifies source locations, statuses, reasons, references and suggested corrections. If the source cannot be read, request the content. The default review is read-only.

`invoke` and `with:` are conversational conventions defined by the [reviewer guidance](zoat-reviewer.md). Actual independent agent execution requires host support and authorization.

## Vocabulary topic help

For `help :vocabulary`, present a contextual index of core IOP, AI domain, collaboration, realization and guardrail terms. Separate documented IOP semantics from candidate domain expressions and host-dependent actions. Show status and limits. For an active representation, identify only terms actually present; help does not revise it.

```ruby
intention "Understand a support workflow"
inquire :handoff_conditions
explain :understanding, as: :text
```

## AI domain help

For `help :ai_domain`, explain these contextual concepts. The expressions are examples, not mandatory IOP primitives.

| Concept | Candidate expressions | Meaning |
| --- | --- | --- |
| Agent | `agent`, `goal`, `scope` | Participant and responsibility |
| Skill | `apply_skill`, `skills` | Specialized guidance |
| Tool | `uses`, `tools` | Integrated capability |
| Knowledge | `knows`, `knowledge` | Relevant domain information |
| Memory | `remembers` | Context retained within a stated scope |
| Policy | `follows`, `policy` | Rules and boundaries |
| Artifact | `produces`, `produce` | Expected output |
| Event | `on` | Trigger for a response |
| Flow | `hands_off_to`, `parallel`, `converge_at` | Coordination of work |
| RAG | `rag`, `knowledge`, `retrieve`, `generate` | Retrieval-augmented generation pattern |
| MCP | `mcp`, `server`, `expose` | Model Context Protocol integration at the host boundary |
| Surface | `surface` | Entry point for interaction |
| Runtime | `runtime`, `execute` | Environment and machinery for execution |
| Orchestration | `orchestrate`, `hands_off_to` | Coordination of work and dependencies |
| Evidence | `observe`, `require_evidence` | Results supporting or challenging a claim |
| Quality gate | `assess`, `require_evidence` | Acceptance condition and supporting evidence |
| Feedback | `feed_into` | Results informing a later cycle |

```ruby
agent :triage do
  produces :triage_summary
  hands_off_to :investigation, with: :triage_summary
end
```

The handoff transfers responsibility when the source defines it that way. Declaring knowledge, memory or tools does not establish access or persistence. Distinguish surfaces, runtimes, protocols and SDKs by their role. A quality gate needs criteria and observed evidence; enforcement depends on the host. Feedback informs a later cycle, with improvement assessed against a baseline. These terms are contextual concepts, not a fixed method registry.

## Experiment help

For `help :experiment`, explain bounded experimentation as a contextual use of IOP. Define acceptance criteria before the attempt, observe actual results, preserve failures and uncertainty, and decide whether another attempt is worthwhile. Revising an approach and correcting an understanding are separate decisions.

```ruby
intention "Improve a bounded work task"
assess :acceptance_criteria, for: :sufficiency
experiment :selected_approach
observe :results
assess :results, for: :accuracy, :usefulness
```

This candidate expression does not run an experiment. Help remains read-only.

## Generative AI help

For `help :generative_ai`, distinguish model mechanisms and capabilities from application integrations and governance. Explain context windows versus host memory, tool access versus execution, and fine-tuning versus retrieval. Qualify emergence by the evaluation method. Specify multimodal inputs and outputs separately.

```ruby
intention "Assess an AI-assisted answer"
inquire :supporting_sources
assess :claims, for: :evidence_support
explain :understanding, as: :report
```

These are contextual concepts and candidate expressions. Help does not run a tool, verify a claim or change the active understanding.

## Philosophical inquiry help

For `help :philosophical_inquiry`, explain how an inquiry separates observations, interpretations and source-attributed philosophical claims. Terms such as `conditioning`, `the_known`, `observer`, `choiceless_awareness`, `psychological_time` and `insight` are contextual concepts, not mandatory IOP methods. A diagram may show relationships without promising a causal path to insight.

```ruby
intention "Explore a reaction"
observe :bodily_sensation
distinguish :observed_fact, :interpretation
assess :understanding, for: :sufficiency
```

This candidate expression guides inquiry. It does not create awareness or establish a philosophical claim. Help remains read-only.

## Collaboration help

For `help :collaboration`, explain `discover`, `select`, `justify`, `activate`, `execute`, `define` and `hands_off_to`. Preserve selection separately from dependency order and disclose missing contributions.

```ruby
execute :selected_roles,
  order: [:designer, :developer],
  with: :requirements,
  as: :contributions
```

The order applies to selected roles only. Execution requires an authorized host and evidence of actual calls.

## RAG and MCP help

For `help :rag`, explain retrieval-augmented generation as a pattern connecting knowledge retrieval to generation. For `help :mcp`, explain the Model Context Protocol as an integration protocol for tools, resources and prompts. Both scope forms below are candidate notation.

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

Help does not perform retrieval, invoke an agent or connect to an MCP server.

## Realization help

For `help :realization`, explain `generate`, `save`, `build`, `validate`, `test`, `publish` and `observe`. These request or describe host-dependent actions.

```ruby
explain :execution, as: :execution_report
save :execution_report, to: "explain.md"
```

The host must bind and save the report. Validation sufficiency and publication authorization are separate checks.

## Guardrails help

For `help :guardrails`, explain `guardrails`, `preserve`, `prohibit`, `require_evidence` and `disclose` in their source-defined scope.

```ruby
guardrails do
  preserve :original_intention
  require_evidence :test_results
  disclose :missing_inputs
  prohibit :unverified_execution_claims
end
```

A represented guardrail requires actual enforcement and evidence where relevant.

## Contradictions, provenance, memory and capabilities help

- `help :contradictions` compares claim subjects, predicates, time, environment, perspective and scope. Preserve incompatible claims and their sources when the conflict remains unresolved.
- `help :provenance` distinguishes a source reporting a claim from independent evidence for that claim. Assess support or challenge at claim level.
- `help :memory` distinguishes retained material, currently accessible information and qualified understanding. Recheck source, time and scope on resumption; durable recall requires host evidence.
- `help :capabilities` distinguishes a declared need from a host-resolved, authorized implementation and its observed result. Missing access remains explicit.

These topics provide read-only guidance. They do not revise understanding, authorize actions or execute tools. Expressions are contextual candidates.

```ruby
compare :claim_a, :claim_b
distinguish :time, :context, :perspective
assess :claim, for: :evidence_support
```

## Traceability and projections help

`help :traceability` explains how intent, decisions, implementation and evidence can be connected. Preserve source, revision, scope and status for each material relationship. A declared verification link does not establish a passing test run. Runtime observations need freshness and coverage checks, and incident links may remain hypotheses.

`help :projections` explains how different views can preserve the same material source relationships and constraints. Compare each view with its source and disclose losses. A generated diagram or agent profile does not prove execution or understanding.

```ruby
verification :sla_request_specs do
  verifies :sla_escalation
end

inquire :test_run_evidence
distinguish :declared_verification, :observed_result
```

These are contextual candidate expressions. Help remains read-only and does not run tests or resolve host permissions.

## Motivation, value and consequences help

`help :motivation` distinguishes a stated intention from its possible reasons. Explore needs and assumptions when relevant. Avoid attributing unverified motives to the requester.

`help :value` distinguishes capability, benefit to a beneficiary and evidence of demand. A demonstrated need does not guarantee adoption or purchasing power.

`help :consequences` identifies affected parties, benefits and costs. Preserve different perspectives and distinguish hypothetical consequences from observed effects.

```ruby
intention "Assess a proposed AI product"

inquire :motivation, :actual_need
distinguish :capability, :value, :demand
identify :beneficiaries, :affected_parties, :costs

assess :understanding, for: :sufficiency
```

These are optional contextual inquiry expressions. Help does not change the active understanding or establish a motive, market or outcome.

## Responsibilities, perspectives and revisitation help

`help :responsibilities` distinguishes persistent inquiry obligations from the participants serving them and the evolving inquiry state. A task can use a subset of the symbolic ten movements.

`help :perspectives` explains the semantic, epistemic and operational views of the same inquiry. They address meaning, evidence and authorized action respectively.

`help :revisit` describes reopening affected questions when evidence changes. Preserve prior interpretations and provenance, check dependent decisions and leave unrelated work intact.

```ruby
observe :new_evidence
challenge :previous_interpretation

revisit :affected_questions
preserve :previous_interpretation, :source_provenance

assess :understanding, for: :sufficiency
```

These are contextual candidates. Help remains read-only. A revisit expression does not persist a change or authorize a tool action.

## Engineering invariants and outcome help

`help :invariants` explains conditions that must remain true through a change, including their enforcement boundary and relevant failure paths.

`help :verification` links claims to executed checks, tested revisions and coverage limits. `help :outcomes` asks whether observed effects meet the original intention. A completed action or passing test alone does not establish a business outcome.

`help :bounded_actions` explains scope, permitted actions and prohibitions. The host enforces permissions and provides receipts. A candidate reviewer definition grants no access.

```ruby
intention "Prevent duplicate payment effects"

invariant :single_business_effect_per_event

distinguish :execution, :verification, :outcome
inquire :concurrency, :failure_windows

assess :understanding, for: :sufficiency
```

These expressions are contextual candidates. Help does not execute checks or change permissions.

## Renewed inquiry help

`help :cycles` describes a return to an earlier question with a potentially changed understanding. A cycle may be an editorial or semantic relationship without implying a running loop.

`help :carry` explains which evidence, limits and open questions should accompany renewed inquiry. Persistence requires host support. `help :open_to_revision` explains how to preserve prior accounts while reconsidering them in light of evidence.

```ruby
cycle from: :current_understanding do
  carry :evidence, :limitations
  revisit :open_questions
  renew :inquiry
end
```

These are contextual candidates. Help does not restart the inquiry or change its state.

## Use cases and responsibility boundaries help

`help :use_cases` connects an actor's goal to observable system behavior and alternative paths. Derive responsibilities and acceptance criteria before choosing an internal workflow.

`help :capability_selection` explains how context and scope guide selection among skills, retrieval, tools, workflows and agents. Host authorization remains separate.

`help :correlation` explains how identifiers link distributed observations, decisions and actions. Preserve provenance and receipts. A shared identifier alone proves neither causality nor execution.

```ruby
use_case :incident_investigation do
  actor :authorized_engineer
  responsibility :collect_evidence
  responsibility :report_findings
  prohibit :unauthorized_production_changes
  assess :report, for: :evidence_sufficiency
end
```

These are contextual candidates. Help does not select or invoke tools, authorize actions or run a workflow.

## Reconstruction and temporal scope help

`help :reconstruction` distinguishes original intention, surviving evidence and current interpretation. Reconstruct only what available sources support and preserve missing context.

`help :temporal_scope` distinguishes the period a claim describes from the date of a source or observation. `help :claim_support` explains why one observation may support a structural claim while leaving function or meaning unresolved.

```ruby
observe :surviving_features

inquire :original_function, :historical_context
distinguish :reconstruction, :original_meaning
preserve :missing_context, :provenance

assess :understanding, for: :sufficiency
```

These are contextual candidates. Help does not retrieve missing records or establish historical intent.

## Knowledge transmission and interpretation help

`help :knowledge_transmission` distinguishes retained information, understanding and practical experience. Carry sources and limits into a new inquiry. A handoff alone does not establish learning.

`help :interpretation` distinguishes observations from proposed meanings, including symbolic correspondences. Preserve the perspective and provenance. A correspondence does not establish causality.

```ruby
inquire :shared_knowledge

distinguish :recorded_information, :understanding, :practical_experience
carry :evidence, :limitations

inquire :new_observations
assess :understanding, for: :sufficiency
```

These are contextual candidates. Help does not transmit a record or verify a learner's understanding.

## Human steering and interruption help

`help :interrupt` explains pausing or stopping active work through a supported host control. Verify pending and completed effects.

`help :redirect` explains revising intention and reassessing scope and authorization. An incomplete voice request grants no new permission.

`help :cancel` distinguishes stopping pending work from reversing completed effects. Reversal may require a separately authorized action.

`help :resume` describes checking a valid checkpoint, current evidence, permissions and pending effects. Missing state remains unknown.

```ruby
intention "Investigate the failing tests"

observe :current_findings

revise :intention, with: :human_feedback
preserve :prior_intention, :observed_results

assess :next_action, for: :authorization
```

These are contextual candidates. Help does not interrupt a running tool, restore a checkpoint or authorize an action.

## Observation and attention help

`help :observation` distinguishes recorded features from interpretations. Preserve conditions and revisit an explanation when new evidence challenges it.

`help :attention` distinguishes computational weighting from human attention in philosophical inquiry. A shared term does not establish equivalence.

`help :assumptions` identifies what an explanation takes for granted and what evidence might challenge it.

```ruby
observe :visible_features

preserve :initial_observations
identify :assumptions
inquire :possible_meanings

assess :understanding, for: :sufficiency
```

These are contextual candidates. Help does not perform observation or revise the current understanding.

## Practice and professional judgment help

`help :practice` describes opportunities for people to exercise a skill and receive feedback. An AI-completed task alone does not demonstrate learning.

`help :skill_development` separates productivity from changes in a person's ability. Compare observed outcomes with the learning objective and preserve unknowns.

`help :judgment` explores how experience, feedback and correction inform decisions. When delegating work, identify which opportunities for human judgment remain.

```ruby
intention "Improve claims processing"

distinguish :task_completion, :skill_development, :professional_judgment
identify :learning_opportunities

assess :productivity_gain
assess :human_skill_development
```

These are contextual candidates. Help does not run training or verify a person's skill.

## Implementation selection and benchmark help

`help :implementation_selection` explains how to compare implementations against the same intention, invariants and constraints.

`help :benchmarks` describes matched workloads, versions, measurement conditions and repeated observations. Results apply to the measured scope.

`help :readability` explains how human inspection complements tests and evidence of behavior. Acceptance and release require appropriate authorization.

```ruby
intention "Process concurrent payment events"

preserve :business_invariants

consider :ruby, :elixir, :java
assess :candidate_implementations, for: :semantic_fidelity
assess :candidate_implementations, for: :operational_fit
```

These are contextual candidates. Help does not run benchmarks or authorize deployment.

## Authority help

For `help :authority`, distinguish requested actions from host permissions, execution and receipts. Source declarations do not establish retrieval; a proposed agent or report does not establish invocation or persistence.

```ruby
assess :validation, for: :sufficiency
publish :browser_game, visibility: :public,
  when: :validation_sufficient_and_authorized
```

Publication requires both sufficient validation and authorization for the destination and visibility. Understanding alone grants no permission. The host enforces authorization and supplies execution receipts. Help itself never performs the action.

## Output semantics

`explain` is the proposed **core IOP** presentation verb, not an automatic proof of sufficient understanding:

```ruby
explain :understanding, as: :text
explain :understanding, as: :mermaid
explain :understanding, as: :infograph
```

The last form may require accessible visualization guidance and actual rendering tools. Source evidence, qualifications and corrections must be preserved. If the requested output is unsupported or the underlying understanding is insufficient, disclose those limits. Asking for a representation does not authorize external side effects.

## Help isolation and boundaries

Help is read-only in the semantic sense. A help request must not silently initiate inquiry, revise evidence, mutate current understanding, save files, run code or claim host action. Differentiate documented semantics, experimental vocabulary, legacy forms and unavailable capabilities. `help :semantics` invites inquiry into meaning but does not itself commit a new language rule.

## Optional extension

HOLOFLUX is **not** automatically present in core IOP help. When the user expressly wants Implicated Orders, `implicate`, specialized `explicate`, semantic folding/unfolding or the HOLOFLUX inquiry paths, consult and actually load the separate [zoat-holoflux skill](../../zoat-holoflux/SKILL.md), if available. Do not make HOLOFLUX a prerequisite for `explain`. Historical combined help is preserved [separately](../../zoat-holoflux/references/legacy-iop-interactive-help.md).

## Harness help

`help :harness` explains how a candidate harness organizes cases and assessment criteria. It does not run a test or change understanding.

```ruby
harness do
  scenario :request_timeout do
    request :post_5
    simulate :timeout
    expect :availability, as: :unknown
  end

  assess :accuracy
end
```

`harness` describes the evaluation design. `evaluate` requests assessment of a subject, such as `evaluate :understanding, with: :evolution`. These expressions are interpreted contextually. Execution and evidence require a host. Preserve the source's meaning when translating existing `evaluation` blocks.

### Harness vocabulary status

| Term | Role | Status |
| --- | --- | --- |
| `harness` | Organizes test design | Contextual candidate |
| `scenario` | Scopes a test case | Contextual candidate |
| `request` | Identifies the operation under test | Contextual in this example |
| `evaluate` | Requests assessment of a subject | Existing IOP expression |
| `assess` | Checks specified criteria | Existing IOP expression |

The language reference consulted in the December 2026 review did not document `harness` or `scenario`. This skill describes their proposed use. Check the current language reference for changes before asserting canonical status.
