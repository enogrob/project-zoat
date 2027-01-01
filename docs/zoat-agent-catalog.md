# ZOAT Agent Catalog

See the [catalog organization and resolution guide](zoat-catalogs.md).

The [built-in catalog](../catalogs/agents.zoat) indexes reusable semantic profiles for working with ZOAT sources. Definitions use `do ... end` blocks and multiple symbol arguments. They describe intended contributions. The host supplies tools and enforces permissions.

## Profiles

| Agent | Purpose | Relevant sources |
| --- | --- | --- |
| `:researcher` | Discover and filter candidates | Catalogs, directories, repositories |
| `:reader` | Read and summarize selected material | Books, ebooks, documentation, papers |
| `:documentation_guide` | Explain versioned technical guidance | Documentation, specifications |
| `:paper_analyst` | Assess methods and findings | Papers, research catalogs |
| `:specification_reviewer` | Interpret requirements | Specifications, documentation |
| `:skill_reviewer` | Inspect skill instructions and dependencies | Skill and plugin repositories |
| `:tool_evaluator` | Evaluate advertised and available capabilities | Tool repositories, MCP registries |
| `:agent_reviewer` | Compare external agent profiles | Agent and skill repositories |
| `:analyst` | Synthesize qualified findings | Books, papers, documentation, specifications |
| `:source_reviewer` | Check provenance and claim support | Referenced source material |
| `:transcript_researcher` | Retrieve and inspect video transcripts | Videos, transcripts |
| `:visualizer` | Explain understanding visually | Understanding and evidence |
| `:zoat_reviewer` | Review ZOAT semantics and syntax where tools are available | Supplied ZOAT artifacts |

## Browse and select

```ruby
agents

agents scope: :builtin

agents :reader, scope: :builtin

agents scope: :external

agents scope: :private
```

`agents` lists built-in profiles and cataloged external agent sources in separate groups. `scope: :builtin` limits the list to this catalog. `scope: :external` lists external agent repositories. `scope: :private` reads explicitly provided private profiles when accessible. External source discovery and inspection remain available through the shared source options.

```ruby
agents action: :inspect, source: :agency_agents
```

## Use with sources

```ruby
intention "Understand Rails request routing"

agent :reader, from: :zoat_agents

inquire :request_routing,
  from: :rails_guides,
  using: :reader

assess :understanding, for: :sufficiency
```

Selecting a profile supplies guidance for the inquiry. It does not start an autonomous agent, grant access or prove that a source was read.

```ruby
agents :zoat_reviewer, scope: :builtin
```

The ZOAT reviewer follows the existing `help :zoat_reviewer` guidance. It requires actual target content, reports available parser results separately from semantic findings, and makes no unrequested edits.

## Private profiles

A local `src/agents.zoat` may provide additional profiles using the same declaration shape. Keep it ignored by Git and explicitly provide it to the host. Report name collisions and require an explicit catalog selection when ambiguous. Private definitions and identifiers stay in the authorized context.

## Review checks

- Listing labels built-in profiles and external source repositories separately.
- Missing private catalogs are reported without inventing profiles.
- Selecting a profile does not execute scripts or grant tool permissions.
- Unavailable content and syntax checks remain unverified.

## Project structure

```text
project-zoat/
├── catalogs/
│   ├── index.zoat
│   ├── agents.zoat
│   ├── agent_groups.zoat
│   └── sources.zoat
├── .skills/
│   └── zoat-lang-iop/
├── docs/
└── src/
    ├── agents.zoat       (optional private profiles)
    └── sources.zoat      (optional private sources)
```

## Agent groups

[agent_groups.zoat](../catalogs/agent_groups.zoat) indexes `:source_research`, `:technical_learning`, `:research_review`, `:visual_learning`, `:zoat_review`, `:capability_review` and `:video_research`. Members refer to profiles in the built-in catalog.

```ruby
agents as: :groups

agent_group :visual_learning, from: :zoat_agents

inquire :number_archetypes,
  from: :calibre_drive,
  using: :reader

explain :understanding,
  as: :infograph,
  using: :visualizer
```

Group selection supplies guidance for the requested intention. It does not start agents automatically. The named source must be available in the authorized host context.

## Agent and RAG selectors

Prefer `agent:` to select a role and `rag:` to select a retrieval collection. They can be used together in an inquiry. See the [RAG guide](zoat-rag-catalog.md).

```ruby
inquire :attention,
  agent: :reader,
  rag: :krishnamurti
```

## Transcript researcher

The `:transcript_researcher` profile requests an authorized transcript capability. It prefers vidIQ when the host exposes a suitable capability. Check the actual tool response for availability, language, timestamps and completeness. Report missing captions and request authorization before any paid call.

```ruby
intention "Summarize the main ideas in a video transcript"

source :video,
  uri: "https://www.youtube.com/watch?v=M6mYodf0dJM"

inquire :transcript,
  from: :video,
  agent: :transcript_researcher

assess :transcript, for: :completeness

explain :transcript,
  as: :summary,
  with: :timestamped_references
```

This is a candidate request. The example does not establish that vidIQ can retrieve this video's transcript. If the host lacks a suitable integration, report the limitation and request a supplied transcript or authorized alternative. Do not invent timestamps or speakers.

```ruby
agents :transcript_researcher, scope: :builtin

agents as: :groups

agent_group :video_research, from: :zoat_agents
```

## Blog editorial group

The `:blog_editorial` group selects `:blog_researcher`, `:blog_editor` and `:blog_reviewer`. Their guidance uses `:blog_history` where the host can retrieve the source. See the [Blog Editor guide](zoat-blog-editor.md) for provenance, visual skills and approval boundaries.

## Discovery researcher

The `:discovery_researcher` role searches relevant catalogs, resolves aliases, assesses candidates and recommends assets with references. Invite it in a [discovery session](zoat-discovery-session.md). External discovery depends on available authorized tools. Recommendations do not activate assets.

## ZOAT reviewer references

The `:zoat_reviewer` uses `:zoat_knowledge` as its default reference for the core language and semantic contract. Consult `:zoat_project_docs` separately when project conventions matter. The `:zoat_lang_iop` reference supplies reviewer guidance.

The actual target remains required. Report inaccessible documentation, distinguish semantic findings from observed parser checks, and suggest corrections without modifying the target unless requested.

## Documentation maintenance

The `:zoat_documentation_maintainer` compares actual documentation against `:zoat_knowledge` and relevant `:zoat_project_docs`. It follows `:zoat_lang_iop` and `:zoat_source_verification`. Use `:zoat_visual_mermaid` with `visual_profile: :conversational, with: :emoticons, font_size: 13` for diagrams, `:zoat_visual_text` for explanatory text components, and `:zoat_visual_rich` for portable visual components when appropriate to the medium.

The [documentation update workflow](../catalogs/workflows.zoat) invites the discovery researcher and ZOAT reviewer. It preserves Core IOP semantics, requires authorization for writes and author approval before merging. Report unverified rendering or source access.
