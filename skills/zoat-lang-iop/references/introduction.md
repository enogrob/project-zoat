# Introduction to ZOAT Lang IOP

ZOAT is an experimental, LLM-oriented notation for Intent-Oriented Programming
(IOP). It expresses a purpose, focused inquiry, qualified understanding and
a requested explanation using Ruby-shaped expressions. A model interprets
these expressions in context. They are not executable Ruby programs.

## Three architectural layers

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontSize":"13px"},"flowchart":{"minNodeWidth":0,"wrappingWidth":200,"padding":8}}}%%
flowchart TD
  subgraph Z["ZOAT Lang"]
    C(["🎯 Core IOP"])
    D(["🧩 AI domain"])
    subgraph I["ZOAT Interactive"]
      Q(["📖 Interactive help"])
      R(["🔍 ZOAT Reviewer · optional"])
    end
    D -->|uses core concepts| C
  end
  H(["⚙️ Host realization"])
  H -->|interprets requests| C
  H -->|provides capabilities| D
  Q -->|explains| C
  Q -->|explains| D
  R -->|reviews supplied representation| D
  style Z fill:#FFF8DC,stroke:#D6BD72,color:#3E342C
  style I fill:#F5F5F2,stroke:#B8BAB4,color:#3E342C
  style C fill:#FFE4A8,stroke:#936600,color:#3E342C
  style D fill:#CDEEE4,stroke:#317C6B,color:#3E342C
  style Q fill:#DDEDC0,stroke:#607C2E,color:#3E342C
  style R fill:#E3D1F2,stroke:#8050A1,color:#3E342C
  style H fill:#D6EAF8,stroke:#496F91,color:#3E342C
```

- **Core IOP** frames intention, inquiry, understanding, sufficiency and explanation.
- **AI domain** describes agents, skills, sources, tools and their relationships.
- **ZOAT Interactive** groups contextual help and optional, explicitly requested review. The reviewer requires separate availability and source content.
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
