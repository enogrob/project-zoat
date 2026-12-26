# ZOAT Source Catalog

The [catalog](../sources/catalog.zoat) lists discovery websites, specification material and repositories containing skills, plugins or agent profiles. It is an optional reference for the ZOAT Lang IOP skill. It does not install skills or grant access to tools.

The [Source Ontology](zoat-source-ontology.md) describes the broader source model, including documents, websites, videos and datasets. The catalog includes agent-skill discovery resources and broader reference sources.

## Contents

- [Browse](#browse)
- [Use with ZOAT](#use-with-zoat)
- [Verify before use](#verify-before-use)
- [Contribute](#contribute)

## Browse

| ZOAT identifier | Source | Type | Purpose |
| --- | --- | --- | --- |
| `:skills_sh` | [skills sh](https://skills.sh/) | directory | Broad discovery and installation hints |
| `:agent_skills_spec` | [agent skills spec](https://agentskills.io/specification) | specification | Agent Skills directory and SKILL.md format |
| `:official_skills` | [official skills](https://www.officialskills.sh/) | directory | Vendor and community skill discovery |
| `:matt_pocock_skills` | [matt pocock skills](https://github.com/mattpocock/skills) | skill_repository | Engineering practices and domain modeling |
| `:anthropic_skills` | [anthropic skills](https://github.com/anthropics/skills) | skill_repository | Claude skill implementation examples |
| `:openai_skills` | [openai skills](https://github.com/openai/skills) | legacy_skill_repository | Deprecated; prefer openai/plugins for current Codex examples |
| `:openai_plugins` | [openai plugins](https://github.com/openai/plugins) | plugin_repository | Codex plugin and skill examples |
| `:voltagent_skills` | [voltagent skills](https://github.com/VoltAgent/claude-code-skills) | discovery_repository | Curated directory; former awesome-agent-skills URL redirects here |
| `:github_copilot` | [github copilot](https://github.com/github/awesome-copilot) | skill_repository | Copilot community skills and workflows |
| `:trail_of_bits` | [trail of bits](https://github.com/trailofbits/skills) | plugin_repository | Security review and audit preparation |
| `:agency_agents` | [agency agents](https://github.com/msitarzewski/agency-agents) | agent_repository | Specialized agent profiles; review format before adapting to skills |

The directory sites help discover candidates. Prefer the original repository for instructions, licensing and revision checks. The catalog records pinned repository commits observed on 2026-12-26. The listed example skills are a selection, not complete inventories.

`openai/skills` is deprecated in favor of `openai/plugins`. The former VoltAgent URL redirects to `VoltAgent/claude-code-skills`. Agency Agents contains agent profiles, which may require adaptation to the Agent Skills format.

## Use with ZOAT

With the ZOAT Lang IOP guidance available, ask

```ruby
sources
```

This requests the catalog with exact copyable ZOAT identifiers, linked names, types and purposes. Include relevant copyable queries and inquiry examples when useful. Filter or inspect it with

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

## Reference sources

| ZOAT identifier | Source | Type | Purpose |
| --- | --- | --- | --- |
| `:rails_guides` | [rails guides](https://guides.rubyonrails.org/) | documentation | Rails application guides |
| `:ruby_documentation` | [ruby documentation](https://www.ruby-lang.org/en/documentation/) | documentation | Ruby documentation directory |
| `:project_gutenberg` | [project gutenberg](https://www.gutenberg.org/) | book_catalog | Catalog of ebooks; check rights for each edition |
| `:openalex` | [openalex](https://help.openalex.org/api/) | research_catalog | Scholarly works discovery and API documentation |
| `:epub_specification` | [epub specification](https://www.w3.org/TR/epub-33/) | specification | EPUB 3.3 authoring requirements |
| `:openapi_specification` | [openapi specification](https://spec.openapis.org/oas/latest.html) | specification | OpenAPI specification; pin a version before using it as a contract |
| `:json_schema` | [json schema](https://json-schema.org/specification) | specification | JSON Schema specification resources |
| `:mcp_registry` | [mcp registry](https://registry.modelcontextprotocol.io/) | registry | Discovery metadata for public MCP servers; availability is host-dependent |
| `:epubcheck` | [epubcheck](https://github.com/w3c/epubcheck) | tool_repository | EPUB conformance checker; execution requires an installed tool |
| `:rspec_core` | [rspec core](https://github.com/rspec/rspec-core) | tool_repository | Ruby test framework core; actual test results require execution |
| `:w3c_prov` | [w3c prov](https://www.w3.org/TR/prov-overview/) | specification | Overview of provenance specifications |
| `:w3c_skos` | [w3c skos](https://www.w3.org/TR/skos-reference/) | specification | Concept schemes and knowledge organization |

Use the exact identifier in a query such as `sources :rails_guides`. Identifiers are catalog symbols and may differ from display names or skill names.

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

Add a `source` entry to [catalog.zoat](../sources/catalog.zoat) with an identifier, URI, type and description. For repositories, include a verified commit ref and relevant path. Include a sample skill path only after inspecting it. Record a repository license only when verified and note file-specific terms separately. Update the checked date and this guide when adding a source category.

## References

- [Agent Skills specification](https://agentskills.io/specification) — skill directory and metadata format.
- [Source ontology](zoat-source-ontology.md) — source dimensions and interpretation rules.
- [Core IOP ontology](zoat-core-iop-ontology.md) — source, evidence and understanding relationships.
- [ZOAT Lang IOP skill](../skills/zoat-lang-iop/SKILL.md) — optional conversational guidance.
