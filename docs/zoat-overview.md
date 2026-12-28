# ZOAT — Overview

ZOAT is an experimental semantic notation for Intent-Oriented Programming (IOP). It uses Ruby-shaped expressions to describe intentions, inquiry, evolving understanding and coherent realization in conversations with large language models (LLMs). The notation does not require a Ruby runtime for conversational interpretation.

## Background

Created by Roberto Nogueira under Zoatworks, ZOAT explores how the readability of Ruby domain-specific languages can be applied to expressing intent in AI-assisted work. The project treats understanding as something that can be refined through inquiry, evidence and revision.

## Design

ZOAT describes three architectural layers.

| Layer | Responsibility |
| --- | --- |
| Core IOP | Intention, inquiry, understanding, sufficiency and explanation |
| AI domain | Descriptions of agents, skills, sources, retrieval-augmented generation (RAG) and related assets |
| Host realization | Capabilities, permissions, tool access and any actual execution or persistence |

These layers describe responsibilities. Their interpretation depends on the host and available context.

The [catalog index](../catalogs/index.zoat) organizes the project's AI assets. Catalog entries describe resources and relationships. They do not establish access or execution.

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontSize":"13px"},"flowchart":{"nodeSpacing":36,"rankSpacing":44,"padding":8,"wrappingWidth":200}}}%%
flowchart TD
    C(["🎯 Core IOP"])
    D(["🧩 AI domain"])
    K(["📚 Project catalogs"])
    H(["⚙️ Host capabilities"])
    D -->|uses concepts from| C
    K -->|organize descriptions of| D
    C -.->|may request| H
    D -.->|may request| H

    classDef core fill:#DCEFD6,stroke:#86A878,color:#253B20
    classDef domain fill:#D9EAF7,stroke:#7AA6C2,color:#233746
    classDef catalog fill:#ECEBE8,stroke:#9C9992,color:#343434
    classDef host fill:#DDE3F4,stroke:#8998C8,color:#28314E

    class C core
    class D domain
    class K catalog
    class H host
```

## Example

A conversational request might be expressed as follows.

```ruby
intention "Understand Rails request routing"
inquire :routing, :controllers

understand :request_lifecycle

assess :understanding, for: :sufficiency
explain :understanding, as: :mermaid
```

The expressions describe a desired inquiry and explanation. They do not by themselves execute a Ruby program or establish that any external resource was accessed.

## Related work within the project

The optional HOLOFLUX guidance explores relational inquiry and the evaluation of changes in understanding. The project also maintains source catalogs, interactive learning material and examples of describing agent collaboration.

## Scope and limitations

ZOAT remains experimental. Access to files, tools, memory and other resources depends on the host and its permissions. The notation alone does not establish execution, accuracy or reproducibility. Evaluation and comparisons remain areas for further investigation.

## Further reading

- [Project README](../README.md)
- [ZOAT Lang IOP Guide](zoat-lang-iop-guide.md)
- [Core IOP ontology](zoat-core-iop-ontology.md)
- [Source ontology](zoat-source-ontology.md)
- [HOLOFLUX guidance](../.skills/zoat-holoflux/README.md)
- [ZOAT (programming language) — Wikipedia draft](https://en.wikipedia.org/wiki/Draft:ZOAT_(programming_language)) (submitted for review)

## Sources

This overview describes the project as presented in its own documentation. It does not establish independent recognition or encyclopedic notability.

- [ZOAT project README](../README.md)
- [ZOAT Lang IOP Guide](zoat-lang-iop-guide.md)
