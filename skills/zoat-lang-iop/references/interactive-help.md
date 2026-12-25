# Interactive help

Help explains the notation without changing the active intention or
understanding. Slash commands and Ruby-shaped help expressions are
conversational conventions, not registered commands.

## Start

```text
/zoat help
```

Offer a short topic menu. Accept ordinary language too.

| Request | Explain |
| --- | --- |
| `help :intention` | Purpose and scope |
| `help :inquiry` | Focused questions and evidence |
| `help :understanding` | Qualified synthesis and uncertainty |
| `help :sufficiency` | Whether understanding meets the intention |
| `help :architecture` | The three teaching layers |
| `help :ai_domain` | Agents, skills, sources and tools |
| `help :rag` | Retrieval and generation using relevant knowledge |
| `help :mcp` | Protocol connections to external capabilities |
| `help :realization` | Host capabilities and permissions |
| `help :sources` | Declared sources versus inspected evidence |
| `help :reviewer` | Optional reviewer scope and limitations |
| `help :practice` | One learning exercise at a time |

For each topic give a short definition, one existing example and a limit.
Do not silently invoke tools or revise understanding while showing help.

## RAG and MCP help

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

For `help :rag`, explain the source, retrieval and generation steps. For
`help :mcp`, explain the server, exposed capability and permission boundary.
Help does not retrieve documents or connect to a server.

## Optional reviewer

`help :reviewer` describes review without starting one. If the reviewer is
available and the user explicitly requests review, identify the source and use
`invoke :zoat_reviewer, with: :review_target`. Report inaccessible source content.
A review is separate from lesson feedback and does not authorize edits.

## Learning mode

```ruby
learn :zoat, from: :beginner
```

Introduce intention using the example below. Ask which part states the goal,
then wait. Give feedback based on the answer before advancing.

```ruby
intention "Understand database transactions"
```

`resume :learning` can refer to the current conversation or a supplied
checkpoint. If neither is available, ask where to resume. Never claim
that progress was saved without host evidence.

The tutor explains existing examples and supports practice. Arbitrary
prompt or IOP conversion, reverse conversion and skill generation are
outside this package's scope.

## Study Mode help

Use `help :study_mode`, `help :learning_resources` or `help :architecture, element: :study_mode` for read-only guidance. Help never activates a surface or starts a lesson.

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

This is candidate notation. Native activation and file access require host support and evidence. If activation is unavailable or unconfirmed, pause the native-mode lesson and offer manual selection. Do not silently substitute conversational tutoring. In Chat, OpenAI documents selecting Study from `@study` suggestions or the plus menu; its documentation lists Work, custom GPTs and projects as unsupported. Check current [OpenAI instructions](https://help.openai.com/en/articles/11780217-using-study-mode-in-chatgpt) for availability. A URL or code block alone does not activate the interface.

