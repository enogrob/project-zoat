# ZOAT Source Ontology

The source ontology describes how ZOAT identifies material for inquiry, records its provenance and relates it to evidence. It extends the [Core IOP ontology](zoat-core-iop-ontology.md) with source-specific concepts. The existing three layers remain in place.

This is an experimental conceptual model. The examples use Ruby-shaped semantic notation interpreted by an LLM. They do not define an executable API or promise access to the referenced material.

## Contents

- [Architecture](#architecture)
- [Source dimensions](#source-dimensions)
- [Relationships](#relationships)
- [Interpretation rules](#interpretation-rules)
- [Examples](#examples)
- [Validation scenarios](#validation-scenarios)
- [References](#references)

## Architecture

| Layer | Responsibility |
| --- | --- |
| Layer 1 · Core IOP | Defines source, inquiry, evidence and understanding relationships |
| Layer 2 · AI assets | Describes catalogs, documents, skills and other knowledge resources |
| Layer 3 · Host realization | Supplies retrieval, parsing, authentication and permissions when available |

```mermaid
flowchart LR
  C(["🎯 Core IOP"]) -->|guides inquiry into| S(["📚 Sources"])
  S -->|may provide evidence for| U(["🧠 Understanding"])
  S -.->|access via| H(["⚙️ Host"])
  style C fill:#FFF1BF,stroke:#C8A84E,color:#3E342C
  style S fill:#D9EAF7,stroke:#7AA6C2,color:#3E342C
  style U fill:#DCEFD6,stroke:#86A878,color:#3E342C
  style H fill:#ECEBE8,stroke:#9C9992,color:#3E342C
```

## Source dimensions

Describe each source using the dimensions relevant to the inquiry. A source can have several roles and formats.

| Dimension | Examples | Meaning |
| --- | --- | --- |
| Kind | `:ebook`, `:documentation`, `:video`, `:repository`, `:dataset`, `:research_paper` | What kind of resource it is |
| Format | `:pdf`, `:epub`, `:markdown`, `:html`, `:csv` | How its content is encoded |
| Location | `uri:`, `from: :local_library`, repository path | Where a host might obtain it |
| Role | `:reference`, `:evidence`, `:skill`, `:specification` | How the resource is used for this intention |
| Access | `:unverified`, `:available`, `:restricted`, `:inaccessible` | Observed access in the current host and scope |
| Provenance | Author, edition, commit, retrieval date, section, license | Origin, version and terms of the material |

Kinds are examples, not a closed vocabulary. A research paper can be a PDF at a web URL and serve as evidence for one claim. An API is usually an access interface to a resource. A skill repository may contain both instructions and supporting documentation.

## Relationships

```mermaid
flowchart TD
  I(["🎯 Intention"]) -->|guides| Q(["🔎 Inquiry"])
  Q -->|consults when accessible| S(["📚 Source"])
  S -->|may provide| E(["🔬 Evidence"])
  E -->|supports or challenges| C(["💬 Claim"])
  C -->|contributes to| U(["🧠 Understanding"])
  Q -->|informs| U
  style I fill:#FFF1BF,stroke:#C8A84E,color:#3E342C
  style Q fill:#D9EAF7,stroke:#7AA6C2,color:#3E342C
  style S fill:#D9EAF7,stroke:#7AA6C2,color:#3E342C
  style E fill:#E8DDF5,stroke:#A68BC4,color:#3E342C
  style C fill:#FFF1BF,stroke:#C8A84E,color:#3E342C
  style U fill:#DCEFD6,stroke:#86A878,color:#3E342C
```

A source declaration identifies a resource. A particular passage or observation can support or challenge a claim. The diagrams follow the [ZOAT Visual Mermaid guidance](../skills/zoat-visual-mermaid/SKILL.md) with the conversational profile and shared symbols. Multiple inquiries can contribute to one evolving understanding for the active intention.

## Interpretation rules

1. Preserve source identity and scope. Record the edition, commit, date or passage location when available. A chapter and a whole book have different scopes.
2. Distinguish a declared source from retrieved content. Report access failures and missing material. An available file may still be unread.
3. Evaluate evidence against specific claims. When sources disagree, retain the disagreement, dates and scope, then assess which evidence addresses the question.
4. Treat role as contextual. A skill may be consulted as a reference. Applying its instructions or running scripts requires an explicit request and appropriate host permissions.
5. Check access and license separately. Access does not grant redistribution rights. Record unknown terms and avoid copying protected material.
6. Reassess affected claims when a source changes or evidence is withdrawn. Preserve other supported claims and the reason for revision.
7. Keep retrieval and parsing host-dependent. Do not claim that a URL, library identifier or source declaration has been read without an observed result.

## Examples

### Combine documentation and a local book

```ruby
intention "Understand Rails request architecture"

source :rails_guides,
  type: :documentation,
  uri: "https://guides.rubyonrails.org/routing.html",
  format: :html

source :architecture_book,
  type: :ebook,
  from: :local_library,
  format: :epub

inquire :request_lifecycle,
  from: [:rails_guides, :architecture_book]

understand :rails_architecture

assess :understanding, for: :sufficiency
explain :understanding, as: :mermaid
```

The book is a placeholder. A host must identify and access the actual edition. If the book is unavailable, report that limitation and assess whether the guide alone is sufficient.

### Compare conflicting claims

```ruby
intention "Understand the reported behavior of a Rails endpoint"

source :request_log, from: :user_document
source :design_spec, from: :user_document

inquire :endpoint_behavior,
  from: [:request_log, :design_spec]

understand :observed_and_expected_behavior

assess :understanding, for: :sufficiency
explain :understanding, as: :comparison
```

In this hypothetical exercise, the specification may describe intended behavior while the log reports an observed response. Compare their scope and revision before treating them as contradictory. Neither document is supplied by the example.

### Video and transcript

```ruby
source :ontology_video,
  type: :video,
  uri: "https://www.youtube.com/watch?v=DIRcJBbRRUo"

intention "Compare ontology and taxonomy"

inquire :transcript, from: :ontology_video
understand :ontology_and_taxonomy

assess :understanding, for: :sufficiency
explain :understanding, as: :summary
```

Request captions through an authorized host when available. Preserve timestamps and language when citing a transcript. A video URL alone does not establish transcript access.

## Validation scenarios

| Scenario | Expected interpretation |
| --- | --- |
| Local EPUB unavailable | Report missing access; do not invent a chapter |
| Repository source changes | Recheck the selected commit and dependent claims |
| Video captions missing | Report the limitation and leave transcript claims unverified |
| Specification and log differ | Compare intended and observed behavior within their scopes |
| Skill listed but unread | Mark it cataloged; do not claim application |

These scenarios are proposed checks. They have not been run as model conformance tests.

## References

- [Core IOP ontology](zoat-core-iop-ontology.md) — intention, evidence and understanding.
- [Agent Skills source catalog](zoat-source-catalog.md) — curated discovery and verification guidance.
- [Catalog entries](../sources/catalog.zoat) — current agent-skill sources.
- [ZOAT Lang IOP guide](zoat-lang-iop-guide.md) — interactive learning examples.
