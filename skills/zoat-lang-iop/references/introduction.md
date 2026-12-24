# Introduction to ZOAT Lang IOP

ZOAT is an experimental, LLM-oriented implementation of Intent-Oriented
Programming (IOP) through Ruby-shaped semantic notation. A model interprets
the expressions in context. They are not executable Ruby programs.

## From Ruby objects to intent

OOP and IOP are programming paradigms with different organizing concepts.

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontSize":"13px"},"flowchart":{"minNodeWidth":0,"wrappingWidth":200,"padding":8}}}%%
flowchart LR
  O["OOP · Object-Oriented Programming<br/>Data + behavior"]
  I["IOP · Intent-Oriented Programming<br/>Intention + understanding"]
  style O fill:#D6EAF8,stroke:#496F91,color:#3E342C
  style I fill:#FFE4A8,stroke:#936600,color:#3E342C
```

Objects organize data and behavior in OOP. Intention guides inquiry and
qualified understanding in IOP.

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

- **Core IOP** frames intention, inquiry, understanding, sufficiency and explanation.
- **AI domain** describes agents, skills, sources, tools and their relationships.
- **ZOAT Interactive** groups contextual help and optional, explicitly requested review. The reviewer requires separate availability and source content.
- **Use / Execute requests** describe requested capabilities or work. The external host determines whether it can act and supplies the help interface and context.
- **Host realization** determines available capabilities, permissions and actual actions.

The layers describe responsibilities, not mandatory runtime services or a fixed
execution sequence.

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
