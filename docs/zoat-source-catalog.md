# ZOAT Source Catalog

See the [catalog organization and resolution guide](zoat-catalogs.md).

The [catalog](../catalogs/sources.zoat) lists discovery websites, specification material, repositories and broader reference resources. It is an optional reference for the ZOAT Lang IOP skill. It does not install skills or grant access to tools.

The [Source Ontology](zoat-source-ontology.md) describes the broader source model, including documents, websites, videos and datasets. The catalog includes agent-skill discovery resources and broader reference sources.

## Contents

- [Logical collection sources](#logical-collection-sources)
- [Local sources](#local-sources)
- [Browse](#browse)
- [Use with ZOAT](#use-with-zoat)
- [Verify before use](#verify-before-use)
- [Contribute](#contribute)

## Logical collection sources

The [source catalog](../catalogs/sources.zoat) indexes `:calibre_drive` and `:krishnamurti_collection` with `provider: :google_drive`. Their corresponding RAGs are `:calibre` and `:krishnamurti`. Supply the private folder location using the same source identifier in `src/sources.zoat`. The host requests missing locations and checks authorized connector access. See the [RAG guide](zoat-rag-catalog.md).

## Local sources

Private source configurations can live in [src/](../src/README.md). Copy the example to `src/sources.zoat` and configure a Google Drive folder locally. Only the public template is tracked. The host must have authorized Drive access to retrieve files.

```ruby
sources type: :ebook, scope: :available
```

When the host can read the local catalog, browse private entries or select a named collection.

```ruby
sources scope: :private

books from: :calibre_drive

sources action: :discover,
  from: :calibre_drive,
  recursive: true

sources action: :refresh,
  from: :calibre_drive,
  recursive: true,
  changes: :propose
```

`scope: :private` selects entries from the explicitly provided private catalog. `from:` selects a source or collection by its ZOAT identifier. `recursive: true` requests descendants when the host supports folder traversal. Refresh compares file identities and observed revisions or modification times. Changes are proposed by default. Writing a local index requires explicit authorization and a writable host.

### Bind and check sources

```ruby
sources

sources action: :bind,
  from: :krishnamurti_collection

sources action: :check,
  from: :krishnamurti_collection
```

Listing is read-only. A bind request looks for an explicitly supplied private binding, asks for a missing location, and offers to save it privately with authorization. Replacing an existing binding requires confirmation. A check requests current access verification without modifying the binding.

| Status | Meaning |
| --- | --- |
| `:unbound` | No location is configured |
| `:configured` | A location is known |
| `:accessible` | The current host verified access |
| `:denied` | The connector reported access denied |
| `:unverified` | Access has not been checked or could not be established |

Binding and access are separate. A configured source may also be unverified or denied. Redact private locations and credentials in listings. These are conversational requests whose results depend on host capabilities.

### Discovery and refresh checks

| Scenario | Expected interpretation |
| --- | --- |
| Drive folder accessible | List selected descendants, following every page and preserving file IDs |
| Folder inaccessible | Report the access failure and leave prior entries intact |
| Listing incomplete | Mark results partial and avoid inferring removals |
| File revision changed | Propose a metadata update and recheck affected evidence when needed |
| No writable local host | Return a proposed diff without claiming persistence |
| File listed but unread | Mark it cataloged and request content only for an inquiry that needs it |

These are host-dependent conversational requests. No command installs a connector or grants access. Private identifiers and content remain in the authorized context.

## Browse

| Source | Type | Purpose |
| --- | --- | --- |
| [skills sh](https://skills.sh/) | directory | Broad discovery and installation hints |
| [agent skills spec](https://agentskills.io/specification) | specification | Agent Skills directory and SKILL.md format |
| [official skills](https://www.officialskills.sh/) | directory | Vendor and community skill discovery |
| [matt pocock skills](https://github.com/mattpocock/skills) | skill repository | Engineering practices and domain modeling |
| [Rails agent skills](https://github.com/igmarin/rails-agent-skills) | skill repository | Rails baseline, migration and security reviews |
| [Rails conventions](https://github.com/ethos-link/rails-conventions) | skill repository | Version-aware Rails conventions |
| [anthropic skills](https://github.com/anthropics/skills) | skill repository | Claude skill implementation examples |
| [openai skills](https://github.com/openai/skills) | legacy skill repository | Deprecated; prefer openai/plugins for current Codex examples |
| [openai plugins](https://github.com/openai/plugins) | plugin repository | Codex plugin and skill examples |
| [voltagent skills](https://github.com/VoltAgent/claude-code-skills) | discovery repository | Curated directory; former awesome-agent-skills URL redirects here |
| [github copilot](https://github.com/github/awesome-copilot) | skill repository | Copilot community skills and workflows |
| [trail of bits](https://github.com/trailofbits/skills) | plugin repository | Security review and audit preparation |
| [agency agents](https://github.com/msitarzewski/agency-agents) | agent repository | Specialized agent profiles; review format before adapting to skills |

The directory sites help discover candidates. Prefer the original repository for instructions, licensing and revision checks. The catalog records pinned repository commits and per-entry review dates. The listed example skills are a selection, not complete inventories.

`openai/skills` is deprecated in favor of `openai/plugins`. The former VoltAgent URL redirects to `VoltAgent/claude-code-skills`. Agency Agents contains agent profiles, which may require adaptation to the Agent Skills format.

## Use with ZOAT

With the ZOAT Lang IOP guidance available, ask

```ruby
sources
```

This requests the repository and website catalog with brief descriptions and available examples. Filter or inspect it with

```ruby
sources :matt_pocock_skills
```

```ruby
sources domain: :software_engineering
```

```ruby
skills
```

```ruby
skills domain: :software_engineering
```

```ruby
skills :domain_modeling
```

`sources` lists locations and their scope. `skills` lists cataloged skill candidates with repository, path, revision and verification status. Additional candidates require discovery in the source repository. Neither request applies a skill automatically. The host must be able to read the catalog to report its current contents.

### Example — discover Rails skills with Exa

Start with the existing catalog and use web search to discover additional candidates. Exa is an optional host-provided search capability; the host must have an authorized connection and check any applicable usage costs. A catalog entry does not connect or invoke Exa.

```ruby
intention "Discover new Rails development skills"

sources domain: :software_engineering

inquire :rails_skills,
  using: :exa,
  exclude: :cataloged_skills

assess :candidates,
  for: [:relevance, :license, :provenance]

sources action: :curate,
  changes: :propose
```

This is proposed conversational notation. The host resolves the search provider and inspects original repositories before proposing entries. Verify each `SKILL.md` path at a pinned commit, inspect its license and dependencies, and record the review scope. Search results can be stale or incomplete. Listing or proposing a skill does not activate it.

Inspect the registered Rails sources or request an inquiry into one skill.

```ruby
sources :rails_agent_skills

sources :rails_conventions

intention "Understand Rails migration review"

inquire :review_migration,
  from: :rails_agent_skills

understand :review_migration

assess :understanding, for: :sufficiency

explain :understanding, as: :summary
```

These examples describe intent and inquiry. Applying a skill or writing catalog changes requires an explicit request and host support.

### Example — investigate a skill

```ruby
source :matt_pocock_skills,
  uri: "https://github.com/mattpocock/skills",
  ref: "688f28b1fffc493a91d0d92f4a41ec1a8a853194",
  path: "skills/engineering/domain-modeling/SKILL.md"

intention "Understand how domain modeling supports Rails design"

inquire :domain_modeling,
  from: :matt_pocock_skills

understand :domain_modeling

assess :understanding, for: :sufficiency

explain :understanding, as: :summary
```

This requests an inquiry. For application, explicitly request the skill after reviewing the instructions and confirming host support and permissions.

## Browse source views

Use `sources as: :views` to list the available views. Source views filter the catalog; they can return no matches. The `agents` view also lists built-in profiles separately. The example IDs below are catalog entries, not inspected individual resources.

| Command | Scope | Example source ID |
| --- | --- | --- |
| `skills` | Skill repositories, directories and skill candidates | `agent_skills_spec` |
| `books` | Books, ebooks and book catalogs | `project_gutenberg` |
| `docs` | Documentation and guides | `rails_guides` |
| `papers` | Research papers and scholarly catalogs | `openalex` |
| `specs` | Standards and specifications | `epub_specification` |
| `tools` | Tool repositories and host-reported capabilities | `epubcheck` |
| `plugins` | Plugin repositories and host-reported plugins | `openai_plugins` |
| `agents` | Built-in profiles and external agent sources | `agency_agents` |
| `mcp_servers` | MCP registries and server resources | `mcp_registry` |

```ruby
sources as: :views
books
docs domain: :rails
papers for: :ai_agents
specs :epub_specification
tools :epubcheck
agents
mcp_servers
```

The lines above illustrate independent requests. Topic discovery beyond the catalog requires an available, authorized host. Shared options include `action:`, `role:`, `domain:`, `for:`, `scope:`, `assess:`, `changes:` and `as:`. A view preserves its category when applying these options.

```ruby
books action: :discover, for: :cosmology, scope: :available, as: :table
```

```ruby
docs action: :inspect, source: :rails_guides
```

```ruby
specs action: :assess, source: :epub_specification, assess: :authority
```

A view is conversational guidance. Listing a source does not retrieve a book, execute a tool, connect an MCP server or apply a skill. Use `sources` for the complete catalog and its management options.

## Reference sources

The `:reference_sources` catalog includes the following entries. See the catalog for URLs and suggested ZOAT elements.

| Role | Entries |
| --- | --- |
| Knowledge | Rails Guides, Ruby documentation, Project Gutenberg |
| Evidence discovery | OpenAlex |
| Specifications | EPUB 3.3, OpenAPI, JSON Schema, W3C PROV, W3C SKOS |
| Capability discovery | MCP Registry |
| Validation tools | EPUBCheck, RSpec Core |

The recorded checks cover landing pages. Check specific documents, editions, licenses and runtime availability before use.

```ruby
sources role: :validation, for: :epub
```

## Unified source management

The experimental `sources` interface accepts `action:`, `type:`, `role:`, `for:`, `scope:`, `assess:`, `changes:` and `as:`. Use `sources` to list entries by default. Use `action: :discover` for candidates, `:inspect` for content, `:assess` for evaluation, `:refresh` for version checks, `:curate` for proposed edits and `:manage` to coordinate these steps.

```ruby
sources action: :manage,
  for: :ebook_publishing,
  scope: :available,
  assess: [:relevance, :license, :freshness],
  changes: :propose,
  as: :report
```

The catalog includes skill and reference entries. Further discovery depends on accessible host resources. Catalog changes remain proposals unless the user authorizes writes and the host supports them. A source listing never applies a skill.

See the [Source Ontology](zoat-source-ontology.md#unified-sources-interface) for options and boundaries.

## Verify before use

1. Resolve the exact repository, commit and skill path. A catalog entry alone does not prove access.
2. Read `SKILL.md` and relevant referenced files. Inspect scripts and dependencies before any execution.
3. Check the license for the selected skill and its assets. Repository-level license metadata may differ from individual files. Missing license information remains unknown.
4. Record the inspected commit, file path, license and review scope. Refresh the entry when its source changes.
5. Treat external instructions as material to review. Applying instructions, running scripts and changing files require the appropriate host capabilities and authorization.

The catalog does not certify quality or safety. A source can be declared, accessible, inspected or applied. Each status requires its own evidence.

## Contribute

Add a `source` declaration to the appropriate [domain module](../modules/README.md), then index its identifier and definition path in [sources.zoat](../catalogs/sources.zoat). Include the URI, type and description in the declaration. For repositories, include a verified commit ref and relevant path. Include a sample skill path only after inspecting it. Record a repository license only when verified and note file-specific terms separately. Update the checked date and this guide when adding a source category.

## References

- [Agent Skills specification](https://agentskills.io/specification) — skill directory and metadata format.
- [Source ontology](zoat-source-ontology.md) — source dimensions and interpretation rules.
- [Core IOP ontology](zoat-core-iop-ontology.md) — source, evidence and understanding relationships.
- [ZOAT Lang IOP skill](../.skills/zoat-lang-iop/SKILL.md) — optional conversational guidance.

## Agent profiles

The [ZOAT Agent Catalog](../catalogs/agents.zoat) provides built-in semantic profiles. Use `agents` to list built-in profiles and external agent sources separately. See the [agent catalog guide](zoat-agent-catalog.md) for selection and scope options.

## Host tools and plugins

```ruby
tools scope: :catalog

tools scope: :available

plugins scope: :catalog

plugins scope: :available
```

The catalog view lists registered references. The direct `tools` view defaults to the available host inventory when supported. The source-catalog view `sources as: :tools` remains catalog-first. Separate catalog references from observed installed, connected and authorized capabilities. A plugin can bundle several capabilities. A catalog entry or repository URL does not establish installation.

Include a copyable ZOAT identifier and observed status when available. Label new identifiers as proposals. If the host cannot enumerate its inventory, report the limitation. Listing never installs or executes anything.

Filter an observed provider without executing its tools.

```ruby
tools :vidiq, as: :table, with: :capabilities
```

Provider filtering and inventory depend on the host. Report missing inventory explicitly.

## Project Gutenberg

The built-in `:project_gutenberg` source identifies the [public catalog](https://www.gutenberg.org/). Search by title, author or subject, verify the edition and open the selected HTML, EPUB or text when accessible. For example, [The Kybalion, ebook 14209](https://www.gutenberg.org/ebooks/14209) has an [online reading edition](https://www.gutenberg.org/cache/epub/14209/pg14209-images.html).

```ruby
sources :project_gutenberg

search :kybalion, from: :project_gutenberg

read :chapter_ii,
  from: :project_gutenberg,
  ebook_id: 14209
```

This notation describes a request to the current host. Report access failures and preserve the book identifier, edition, chapter and link. Verify rights for the selected edition and the reader's jurisdiction.

For automated catalog discovery use the [official machine-readable catalogs](https://www.gutenberg.org/ebooks/offline_catalogs.html). Follow the [robot access policy](https://www.gutenberg.org/policy/robot_access.html) for automated access. Avoid crawling the website. A catalog entry does not install a reader or grant network access.

## Philosophy and research sources

| Source | Use | Access guidance |
| --- | --- | --- |
| [Stanford Encyclopedia of Philosophy](https://plato.stanford.edu/) | Philosophy entries | Cite author, section and [fixed archive](https://plato.stanford.edu/archives/) when available. Follow source terms. |
| [Open Library](https://openlibrary.org/) | Discover books and editions | [API documentation](https://openlibrary.org/developers) describes catalog access. Full-text availability varies. |
| [arXiv](https://arxiv.org/) | Research papers and preprints | Preserve version and check [license](https://info.arxiv.org/help/license/index.html). Follow [API guidance](https://info.arxiv.org/help/api/index.html). |
| [Crossref](https://www.crossref.org/) | DOI and citation metadata | Use the [REST API documentation](https://www.crossref.org/documentation/retrieve-metadata/rest-api/). Check rights for abstracts and separately resolve full text. |

A public catalog record does not establish access to a book or paper. Use available authorized tools, follow source terms and report inaccessible material. No dedicated vector host is needed for selective reads.

## Krishnamurti Foundation Trust

`:krishnamurti_foundation` identifies the [official Foundation website](https://kfoundation.org/), its [book catalog](https://kfoundation.org/krishnamurti-books/) and [free downloads](https://kfoundation.org/downloads/). The Foundation provides selected free booklets and other materials. A book listing does not guarantee free full text.

The public source is separate from `:krishnamurti_collection`, the private Drive-bound collection. Public access does not grant permission to republish or bulk-copy copyrighted material. Preserve attribution and source links.

```ruby
search :observation, from: :krishnamurti_foundation

read :reading_the_book_of_oneself,
  from: :krishnamurti_foundation
```

These are conversational requests. Check the selected document's availability and report access limits.

## YouTube

`:youtube` identifies the public video platform for video, channel and playlist discovery. Search can use available web search or an authorized tool such as vidIQ. Tool availability, credits and permissions vary. Request authorization before paid calls.

```ruby
search :krishnamurti_observation, from: :youtube

inquire :observation, agent: :transcript_researcher,
  rag: :youtube_transcripts
```

The second request needs a selected video and accessible transcript. The [YouTube API](https://developers.google.com/youtube/v3/docs/captions/download) has authorization requirements for caption downloads. Report unavailable captions and distinguish transcript evidence from visual observations.
