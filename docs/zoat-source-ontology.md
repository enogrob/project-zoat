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
- [Provider and location resolution](#provider-and-location-resolution)
- [Browser tabs as sources](#browser-tabs-as-sources)

## Architecture

| Layer | Responsibility |
| --- | --- |
| Layer 1 · Core IOP | Defines source, inquiry, evidence and understanding relationships |
| Layer 2 · AI assets | Describes catalogs, documents, skills and other knowledge resources |
| Layer 3 · Host realization | Supplies retrieval, parsing, authentication and permissions when available |

The three layers have distinct responsibilities. AI assets use Core IOP concepts. Host capabilities can be requested when retrieval or execution is needed.

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontSize":"13px"},"flowchart":{"nodeSpacing":36,"rankSpacing":44,"padding":8}}}%%
flowchart LR
  D(["🧩 Layer 2 · AI assets"]) -->|use| C(["🎯 Layer 1 · Core IOP"])
  C -.->|request capability| H(["⚙️ Layer 3 · Host realization"])
  D -.->|request capability| H
  style C fill:#FFF1BF,stroke:#C8A84E,color:#3E342C
  style D fill:#DDF3E8,stroke:#78AA91,color:#3E342C
  style H fill:#D9EAF7,stroke:#7AA6C2,color:#3E342C
```

Solid arrows indicate conceptual use. Dashed arrows indicate conditional capability requests. Source catalogs and documents are AI assets; access depends on the host.

## Source dimensions

Describe each source using the dimensions relevant to the inquiry. A source can have several roles and formats.

| Dimension | Examples | Meaning |
| --- | --- | --- |
| 📚 Kind | `:ebook`, `:documentation`, `:video`, `:repository`, `:dataset`, `:research_paper` | What kind of resource it is |
| 📄 Format | `:pdf`, `:epub`, `:markdown`, `:html`, `:csv` | How its content is encoded |
| 🌐 Location | `uri:`, `from: :local_library`, repository path | Where a host might obtain it |
| 🧭 Role | `:reference`, `:evidence`, `:skill`, `:specification` | How the resource is used for this intention |
| ⚙️ Access | `:unverified`, `:available`, `:restricted`, `:inaccessible` | Observed access in the current host and scope |
| 🔖 Provenance | Author, edition, commit, retrieval date, section, license | Origin, version and terms of the material |

Kinds are examples, not a closed vocabulary. A research paper can be a PDF at a web URL and serve as evidence for one claim. An API is usually an access interface to a resource. A skill repository may contain both instructions and supporting documentation.

## Relationships

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "13px"}, "flowchart": {"nodeSpacing": 36, "rankSpacing": 44, "padding": 8}}}%%
flowchart TD
  I(["🎯 Intention"]) -->|guides| Q(["🔎 Inquiry"])
  Q -->|consults when accessible| S(["📚 Source"])
  S -->|may yield| O(["👁️ Observation"])
  O -->|may provide| E(["🔬 Evidence"])
  E -->|supports or challenges| C(["💬 Claim"])
  C -->|contributes to| U(["🧠 Understanding"])
  Q -->|informs| U
  style I fill:#FFF1BF,stroke:#C8A84E,color:#3E342C
  style Q fill:#D9EAF7,stroke:#7AA6C2,color:#3E342C
  style S fill:#D9EAF7,stroke:#7AA6C2,color:#3E342C
  style O fill:#DDF3E8,stroke:#78AA91,color:#3E342C
  style E fill:#E8DDF5,stroke:#A68BC4,color:#3E342C
  style C fill:#FFF1BF,stroke:#C8A84E,color:#3E342C
  style U fill:#DCEFD6,stroke:#86A878,color:#3E342C
```

A source declaration identifies a resource. An observation records what was actually seen or reported, with its scope. A particular passage or observation can support or challenge a claim. The diagrams follow the [ZOAT Visual Mermaid guidance](../.skills/zoat-visual-mermaid/SKILL.md) with the conversational profile and shared symbols. Multiple inquiries can contribute to one evolving understanding for the active intention.

## Local private collections

A private collection may be declared in a local catalog under `src/` and point to a Google Drive folder. The folder is a location; individual ebooks remain distinct sources with their own provenance and access status. See [local sources](../src/README.md) for the setup. A declaration does not authenticate the host or establish that a file has been read.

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

### Discover ebook skills from a catalog

A catalog is a discovery source. Its entries describe candidates and their locations. Reading a candidate's instructions is a separate step.

```ruby
intention "Discover skills for ebook creation and publishing"

source :skill_catalog,
  type: :catalog,
  uri: "https://github.com/enogrob/project-zoat/blob/main/catalogs/sources.zoat",
  format: :zoat

inquire :skills, from: :skill_catalog do
  explore :epub_creation, :ebook_conversion
  explore :book_layout, :publishing
end

assess :skills, for: :relevance
explain :skills, as: :table
```

The catalog may yield no dedicated publishing skill. If discovery expands to linked directories or a broader search, record that expansion and distinguish newly found candidates from catalog entries. Listing a candidate does not apply it.

### Compare publishing workflows

```ruby
intention "Compare ebook publishing workflow candidates"

source :ebook_publishing,
  type: :skill,
  uri: "https://github.com/arturseo-geo/ebook-publishing-skill/blob/main/SKILL.md",
  blob_sha: "a629b394a4f7d5f812722cf5a37b310693f04592"

source :kindlepub,
  type: :skill,
  uri: "https://github.com/jessl2juice/kindlepub/blob/main/SKILL.md",
  blob_sha: "82c88d079003ba9c54a6df5d88d0ed054d5ee629"

inquire :publishing_coverage,
  from: [:ebook_publishing, :kindlepub]

understand :platforms, :validation, :submission_boundaries

assess :understanding, for: :sufficiency
explain :understanding, as: :comparison
```

These inspected instructions describe broad multi-platform guidance and an Amazon KDP workflow respectively. Their descriptions provide evidence of declared scope. They do not establish successful EPUB validation or publication. The blob hashes identify the inspected files; the branch links may change. Neither candidate is implied to be part of the curated catalog.

| Dimension | Ebook Publishing | KindlePub |
| --- | --- | --- |
| Kind and format | Skill, Markdown | Skill, Markdown |
| Role | Reference for workflow coverage | Reference for KDP workflow coverage |
| Access observed | Skill instructions retrieved | Skill instructions retrieved |
| Execution evidence | Not tested | Not tested |

### Separate publication guidance from host action

```ruby
intention "Prepare an EPUB for publication"

source :manuscript, from: :user_document

inquire :publication_requirements, from: :selected_platform
understand :format_requirements, :submission_steps

assess :manuscript, for: :publication_readiness
explain :understanding, as: :checklist
```

This example requests preparation guidance. A host would need the actual manuscript, current platform requirements and a validation result to report readiness. Uploading or publishing also requires the relevant account access and user authorization. Preserve the distinction between a proposed submission and a confirmed platform receipt.

## Source coverage by ZOAT element

The catalog groups agent-skill entries and broader reference entries in one file. The roles and element mappings are suggestions for inquiry. A source can serve several roles.

| Contribution | Examples | Useful elements |
| --- | --- | --- |
| 🧠 Knowledge | Rails Guides, Ruby documentation | `inquire`, `understand`, `explain` |
| 📖 Books | Project Gutenberg | `inquire`, `study`, `implicate` |
| 🔬 Evidence discovery | OpenAlex | `inquire`, `compare`, `assess` |
| 📐 Requirements | EPUB, OpenAPI, JSON Schema | `inquire`, `assess`, `review` |
| ⚙️ Capabilities | MCP Registry, EPUBCheck | `inquire`, `select`, `assess` |
| 🔖 Provenance and concepts | W3C PROV, SKOS | `inquire`, `relate`, `evaluate` |

The recorded access status refers to landing pages. A paper, book, server or executable requires separate inspection and access checks. Catalog entries do not establish evidence for a specific claim.

```ruby
sources role: :validation,
  for: :epub,
  as: :table
```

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
- [Source catalog guide](zoat-source-catalog.md) — curated discovery and verification guidance.
- [Catalog entries](../catalogs/sources.zoat) — agent skills and reference sources.
- [ZOAT Lang IOP guide](zoat-lang-iop-guide.md) — interactive learning examples.

### Private collection discovery and refresh

A collection identifier can select a local catalog entry that points to a Drive folder. Recursive discovery can yield individual file identities and formats. Refresh compares observed versions or modification times to a previous snapshot. A partial listing cannot establish deletion. See the [catalog guide](zoat-source-catalog.md#local-sources) for the command forms and access checks.

### Agent and source relationships

The [ZOAT Agent Catalog](../catalogs/agents.zoat) describes reusable roles and relevant source kinds. A selected profile can guide an inquiry over an authorized source. Its capabilities describe intended work and do not grant host permissions. See the [agent catalog guide](zoat-agent-catalog.md).

### Retrieval bindings

A RAG definition binds a source collection to a retrieval profile. The source retains its identity and provenance. An agent can contribute a role to an inquiry using that RAG. Host capabilities determine access and retrieval. See the [RAG catalog guide](zoat-rag-catalog.md).

## Provider and location resolution

A logical source names the provider and expected content. A private binding supplies the location. The host checks its connector and access before listing or retrieving content.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "13px"}, "flowchart": {"nodeSpacing": 36, "rankSpacing": 44, "padding": 8}}}%%
flowchart TD
  R(["🧩 Named RAG"]) -->|references| S(["📚 Logical source"])
  S -->|resolves location via| B(["📌 Private location binding"])
  B -.->|requests access through| H(["⚙️ Authorized host connector"])
  H -.->|checks access to| D(["🌐 Drive folder"])
  style R fill:#FFF1BF,stroke:#C8A84E,color:#3E342C
  style S fill:#D9EAF7,stroke:#7AA6C2,color:#3E342C
  style B fill:#ECEBE8,stroke:#9C9992,color:#3E342C
  style H fill:#D9EAF7,stroke:#7AA6C2,color:#3E342C
  style D fill:#DDF3E8,stroke:#78AA91,color:#3E342C
```

| RAG | Logical source | Provider |
| --- | --- | --- |
| `:krishnamurti` | `:krishnamurti_collection` | `:google_drive` |
| `:calibre` | `:calibre_drive` | `:google_drive` |

If a binding is missing, ask the user for the location. Save it only with authorization and private writable persistent storage. Otherwise retain it for the current session when possible. A binding conveys no credentials or access rights. See the [RAG guide](zoat-rag-catalog.md).

## Tool and plugin availability

A tool repository describes a capability resource. A plugin repository can describe a package of skills, tools or other integrations. Catalog membership establishes neither installation nor authorization. Host inventory is a separate observation scoped to the current session.

Use `tools scope: :available` or `plugins scope: :available` to request host-reported capabilities when supported. Preserve the distinction between cataloged, installed, connected and authorized. See the [source catalog](zoat-source-catalog.md#host-tools-and-plugins).

### Inspect a connected provider

The direct `tools` view requests the current host inventory when supported. A provider filter narrows the observed inventory without invoking its tools.

```ruby
tools :vidiq
tools :vidiq, as: :table, with: :capabilities
tools :vidiq, where: { capability: :transcript }
```

Report the actual tool identifier and description when exposed. Keep the proposed ZOAT provider name separate from the host's exact identifier. Include cost or permission information only when the host reports it. If enumeration is unavailable, say so and offer catalog references. Listing never calls a tool or consumes its execution credits.

The `sources as: :tools` view remains a catalog view by default. A connected provider need not have a catalog entry. Connection alone does not establish permission to execute.

## Browser tabs as sources

The source list can include the selected tab or other context exposed by the host. It does not establish a complete browser inventory. Request `tabs` to list metadata from the authorized browser session when the host supports enumeration.

```ruby
tabs

tabs where: { domain: "github.com" }
```

Use the identifier actually returned by the host to select a review target. Replace `TAB_ID` below with that identifier, preserving it as an opaque value.

```ruby
invoke :zoat_reviewer, tab: "TAB_ID"
```

The reviewer resolves and reads the selected tab only when access is available. A title or URL alone does not establish that page content was read. If enumeration or access is unavailable, report the limitation and ask for a URL or the relevant content. Listing tabs does not start a review or navigate the browser.
