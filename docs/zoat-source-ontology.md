# ZOAT Source Ontology

The source ontology describes how ZOAT identifies material for inquiry, records its provenance and relates it to evidence. It extends the [Core IOP ontology](zoat-core-iop-ontology.md) with source-specific concepts. The existing three layers remain in place.

This is an experimental conceptual model. The examples use Ruby-shaped semantic notation interpreted by an LLM. They do not define an executable API or promise access to the referenced material.

## Contents

- [Architecture](#architecture)
- [Source dimensions](#source-dimensions)
- [Unified sources interface](#unified-sources-interface)
- [Specialized source views](#specialized-source-views)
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

The three layers have distinct responsibilities. AI assets use Core IOP concepts. Host capabilities can be requested when retrieval or execution is needed.

```mermaid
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

## Unified sources interface

The `sources` command is the conversational entry point for listing, discovering and inspecting sources. An unqualified request lists catalog entries. Options select the action, scope, criteria and output.

| Option | Purpose | Examples |
| --- | --- | --- |
| ▶️ `action:` | Select an operation | `:list`, `:discover`, `:inspect`, `:assess`, `:refresh`, `:curate`, `:manage` |
| 📚 `type:` / `types:` | Filter resource kinds | `:ebook`, `:skill`, `:research_paper` |
| 🧭 `role:` / `roles:` | Filter by intended use | `:knowledge`, `:evidence`, `:validation` |
| 🌐 `scope:` | Bound the search | `:catalog`, `:available`, `:external` |
| 🎯 `for:` | Specify the topic or intention | `:ebook_publishing` |
| ⚖️ `assess:` | Select assessment criteria | `:relevance`, `:authority`, `:license`, `:freshness` |
| ⚡ `changes:` | Select the change request | `:propose` by default, `:apply` with authorization and host support |
| 📐 `as:` | Select the output form | `:table`, `:summary`, `:report` |

```ruby
sources action: :discover,
  for: :ebook_publishing,
  types: [:skill, :specification],
  as: :table
```

Discovery and inspection require available host resources. A proposed change does not establish persistence. Report what was cataloged, inspected or applied according to the observed result.

## Specialized source views

The unified `sources` interface supports specialized read-only views of the same catalog. List the views with `sources as: :views`. Each view defaults to listing matching entries and shares the action, scope and assessment options of `sources`.

| 📚 View | Matching kinds | Example |
| --- | --- | --- |
| ⚙️ `skills` | `:skill_repository`, `:legacy_skill_repository`, `:plugin_repository`, `:discovery_repository`, relevant specifications or directories | `skills` |
| 📖 `books` | `:book`, `:ebook`, `:book_catalog` | `books` |
| 📄 `docs` | `:documentation` | `docs` |
| 🔬 `papers` | `:research_paper`, `:research_catalog` | `papers` |
| 📐 `specs` | `:specification` | `specs` |
| ⚙️ `tools` | `:tool_repository` | `tools` |
| 🧩 `agents` | `:agent_repository` | `agents` |
| 🌐 `mcp_servers` | `:mcp_registry`, `:mcp_server` | `mcp_servers` |

For shared kinds, restrict matches to the relevant domain or identity. A catalog entry identifies a candidate and does not establish access to its contents or permission to run it.

```ruby
sources as: :views

agents action: :list, for: :rails
```

```ruby
papers action: :discover,
  for: :retrieval_augmented_generation,
  scope: :available
```

Discovery depends on available host resources. Applying a skill or changing the catalog requires separate authorization and host support.

## Relationships

```mermaid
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

A source declaration identifies a resource. An observation records what was actually seen or reported, with its scope. A particular passage or observation can support or challenge a claim. The diagrams follow the [ZOAT Visual Mermaid guidance](../skills/zoat-visual-mermaid/SKILL.md) with the conversational profile and shared symbols. Multiple inquiries can contribute to one evolving understanding for the active intention.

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
  uri: "https://github.com/enogrob/project-zoat/blob/main/sources/catalog.zoat",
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

## Unified sources interface

Use `sources` as the conversational entry point. An unqualified request lists the catalog. Options select the action, source dimensions and output. The interface is experimental and requires host support for retrieval or writes.

| Option | Values |
| --- | --- |
| `action:` | `:list`, `:discover`, `:inspect`, `:assess`, `:refresh`, `:curate`, `:manage` |
| `type:` / `types:` | `:ebook`, `:skill`, `:specification`, `:repository`, `:video` |
| `role:` / `roles:` | `:knowledge`, `:capability`, `:evidence`, `:validation` |
| `for:` | Topic or intention |
| `scope:` | `:catalog`, `:available`, `:external` |
| `assess:` | Criteria such as `:relevance`, `:authority`, `:license`, `:freshness` |
| `changes:` | `:propose` (default), `:apply` (requires write authorization) |
| `as:` | `:table`, `:summary`, `:report`, `:mermaid` |

```ruby
sources

sources :matt_pocock_skills

sources action: :discover,
  for: :ebook_publishing,
  types: [:skill, :specification],
  as: :table
```

```ruby
sources action: :manage,
  for: :ebook_publishing,
  scope: :available,
  assess: [:relevance, :authority, :license, :freshness],
  changes: :propose,
  as: :report
```

Management coordinates discovery, inspection, assessment and proposed curation. Report inaccessible sources and distinguish catalog metadata from inspected content. Applying changes requires explicit authorization and a writable host. Scheduling requires a separate host capability and authorization. The curated catalog includes agent skills and reference sources; further discovery depends on available resources.

## Specialized source views

The `sources as: :views` request lists the browsing views. Views share the source dimensions and unified actions; they do not create separate catalogs or grant host capabilities.

| View | Matching resource kinds |
| --- | --- |
| `skills` | `:skill_repository`, `:legacy_skill_repository`, `:plugin_repository`, `:discovery_repository` |
| `books` | `:book`, `:ebook`, `:book_catalog` |
| `docs` | `:documentation` |
| `papers` | `:research_paper`, `:research_catalog` |
| `specs` | `:specification` |
| `tools` | `:tool_repository` |
| `agents` | `:agent_repository` |
| `mcp_servers` | `:mcp_registry`, `:mcp_server` |

For shared kinds, restrict matches to the relevant domain or identity. For example, a generic registry is an MCP server resource only when identified as such. A catalog is a discovery resource and does not establish access to every item it indexes.

```ruby
sources as: :views
```

```ruby
papers action: :discover, for: :retrieval_augmented_generation, scope: :available
```

```ruby
mcp_servers action: :inspect, source: :mcp_registry
```

These are independent requests. Default to listing matching catalog entries. Discovery, inspection and assessment follow the unified interface and require appropriate access. External discovery and execution remain separate actions.

## 📚 Source coverage by ZOAT element

The catalog groups agent-skill entries and broader reference entries in one file. The roles and element mappings are suggestions for inquiry. A source can serve several roles.

| 🧩 Contribution | Examples | Useful elements |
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
- [Catalog entries](../sources/catalog.zoat) — agent skills and reference sources.
- [ZOAT Lang IOP guide](zoat-lang-iop-guide.md) — interactive learning examples.
