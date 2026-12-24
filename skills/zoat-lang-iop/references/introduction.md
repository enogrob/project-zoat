# Introduction to ZOAT Lang IOP

ZOAT is an experimental, LLM-oriented notation for Intent-Oriented Programming
(IOP). It expresses a purpose, focused inquiry, qualified understanding and
a requested explanation using Ruby-shaped expressions. A model interprets
these expressions in context. They are not executable Ruby programs.

## Three architectural layers

```mermaid
flowchart TD
  C(["🎯 Core IOP"])
  D(["🧩 AI domain"])
  H(["⚙️ Host realization"])
  D -->|uses core concepts| C
  H -->|interprets requests| C
  H -->|provides capabilities| D
  style C fill:#FFE4A8,stroke:#936600,color:#3E342C
  style D fill:#CDEEE4,stroke:#317C6B,color:#3E342C
  style H fill:#D6EAF8,stroke:#496F91,color:#3E342C
```

- **Core IOP** frames intention, inquiry, understanding, sufficiency and explanation.
- **AI domain** describes agents, skills, sources, tools and their relationships.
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
