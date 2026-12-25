# Introduction to ZOAT Lang IOP

ZOAT is an experimental, LLM-oriented implementation of Intent-Oriented
Programming (IOP) through Ruby-shaped semantic notation. A model interprets
the expressions in context. They are not executable Ruby programs.

## From Ruby objects to intent

Object-Oriented Programming (OOP) and Intent-Oriented Programming (IOP) are programming paradigms.

![OOP = Data + behavior; IOP = Intention + understanding](../../../images/oop-iop-paradigms.svg)

Ruby's DSL tradition makes domain concepts readable through declarations.
ZOAT implements the IOP paradigm as experimental Ruby-shaped semantic notation.
An LLM interprets the expressions in context. The host supplies actual
capabilities and permissions.

## Three architectural layers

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

- **Core IOP** frames intention, inquiry, understanding, sufficiency and explanation.
- **AI domain** describes agents, skills, sources, tools, RAG and their relationships.
- **ZOAT Interactive** groups contextual help and optional, explicitly requested review. The reviewer requires separate availability and source content.
- **Use / Execute requests** describe requested capabilities or work. The external host determines whether it can act and supplies the help interface and context.
- **Host realization** determines available capabilities, permissions and actual actions, including MCP connections.

The layers describe responsibilities, not mandatory runtime services or a fixed
execution sequence.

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

## RAG and MCP scopes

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

Try `help :rag` or `help :mcp` for a focused explanation.

## First example

```ruby
intention "Understand how Rails routes an HTTP request"
inquire :routing, :controllers
understand :request_lifecycle
assess :understanding, for: :sufficiency
explain :understanding, as: :study_guide
```

The intention sets the purpose. Inquiry focuses on routing and controllers.
Understanding summarizes the relationships. Assessment checks whether the
answer is sufficient. Explanation requests a study guide.

## Another representation

```ruby
explain :understanding, as: :mermaid
```

This requests a diagram of the current understanding. Rendering depends on
the host. A request to consult a source does not establish that it was read.

## Further study

The [ZOAT Lang IOP Guide](https://github.com/ezoatworks/zoat/blob/main/docs/zoat-lang-iop-guide.md)
contains the full learning path, architecture diagrams and worked examples.
