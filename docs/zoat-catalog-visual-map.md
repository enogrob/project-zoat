# ZOAT Catalog Visual Map

This map originated with the seven-catalog snapshot at [`e1f17c9`](https://github.com/enogrob/project-zoat/commit/e1f17c926e36afd6115989b663d0f40e903c8c23). The current [catalog index](../catalogs/index.zoat) also registers modules. The overview includes that navigation path. Catalog declarations describe resources and relationships. Access, permissions and execution depend on the host.

## Catalog overview

```mermaid
flowchart LR
  I(["🎯 Intention"]) --> D(["🔎 Discovery"])
  D --> C(["🧩 Catalog index"])
  C --> sources(["📚 sources"])
  C --> agents(["🧠 agents"])
  C --> agent_groups(["🧩 agent_groups"])
  C --> rags(["🔎 rags"])
  C --> skills(["🛠️ skills"])
  C --> sessions(["💬 sessions"])
  C --> workflows(["⚙️ workflows"])
  C --> modules["modules"]
  classDef core fill:#FFF1BF,stroke:#C8A84E,color:#263238
  classDef asset fill:#DCEFD6,stroke:#86A878,color:#263238
  class I,D core
  class C,sources,agents,agent_groups,rags,skills,sessions,workflows,modules asset
```

Arrows in this overview indicate navigation from the index. Discovery is a conversational activity, and the index does not launch it.

## Reading the relationships

The diagrams show declared references, not running agents. A catalog entry can contain instructions for host-dependent actions. Refer to the inventories below for the full list.

### Agent groups

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "13px"}, "flowchart": {"nodeSpacing": 36, "rankSpacing": 44, "padding": 8}}}%%
flowchart LR
  G(["🧩 visual_learning"]) -->|includes| R(["🧠 reader"])
  G -->|includes| A(["🧠 analyst"])
  G -->|includes| V(["🧠 visualizer"])
  G -->|includes| S(["🧠 source_reviewer"])
  classDef group fill:#FFF1BF,stroke:#C8A84E,color:#263238
  classDef agent fill:#DCEFD6,stroke:#86A878,color:#263238
  class G group
  class R,A,V,S agent
```

Each group and its members are listed under agent groups.

### RAG and sources

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "13px"}, "flowchart": {"nodeSpacing": 36, "rankSpacing": 44, "padding": 8}}}%%
flowchart LR
  R(["🔎 krishnamurti"]) -->|uses profile| P(["🔎 html_collection"])
  R -->|references| S(["📚 krishnamurti_collection"])
  R2(["🔎 gutenberg"]) -->|uses profile| P2(["🔎 document_collection"])
  R2 -->|references| S2(["📚 project_gutenberg"])
  classDef rag fill:#DCEFD6,stroke:#86A878,color:#263238
  classDef source fill:#D9EAF7,stroke:#7AA6C2,color:#263238
  class R,P,R2,P2 rag
  class S,S2 source
```

A source declaration identifies a resource. Private collections require a host binding and authorized access. The RAG catalog distinguishes reusable profiles from collections.

### Sessions and workflows

```mermaid
flowchart LR
  W(["⚙️ zoat_documentation_update"]) -->|uses session| S(["💬 discovery"])
  S -->|invites| A(["🧠 discovery_researcher"])
  W -->|names maintainer| M(["🧠 zoat_documentation_maintainer"])
  W -->|requests for diagrams| V(["🛠️ zoat_visual_mermaid"])
  classDef flow fill:#FFF1BF,stroke:#C8A84E,color:#263238
  classDef asset fill:#DCEFD6,stroke:#86A878,color:#263238
  class W flow
  class S,A,M,V asset
```

The workflow also specifies review and publication boundaries. The host supplies capabilities and permissions.

## Inventory

| Catalog | Definitions | Contents |
|---|---:|---|
| 📚 [sources](../catalogs/sources.zoat) | 37 | Source declarations |
| 🧠 [agents](../catalogs/agents.zoat) | 18 | Agent profiles |
| 🧩 [agent_groups](../catalogs/agent_groups.zoat) | 8 | Agent selections |
| 🔎 [rags](../catalogs/rags.zoat) | 17 | Profiles and collections |
| 🛠️ [skills](../catalogs/skills.zoat) | 11 | Skill references |
| 💬 [sessions](../catalogs/sessions.zoat) | 4 | Conversational sessions |
| ⚙️ [workflows](../catalogs/workflows.zoat) | 3 | Workflow definitions |

## 📚 sources

Source · [sources](../catalogs/sources.zoat)

| Source | Type | Location |
|---|---|---|
| `:skills_sh` | `:unspecified` | [Open](https://skills.sh/) |
| `:agent_skills_spec` | `:unspecified` | [Open](https://agentskills.io/specification) |
| `:official_skills` | `:unspecified` | [Open](https://www.officialskills.sh/) |
| `:matt_pocock_skills` | `:unspecified` | [Open](https://github.com/mattpocock/skills) |
| `:anthropic_skills` | `:unspecified` | [Open](https://github.com/anthropics/skills) |
| `:openai_skills` | `:unspecified` | [Open](https://github.com/openai/skills) |
| `:openai_plugins` | `:unspecified` | [Open](https://github.com/openai/plugins) |
| `:voltagent_skills` | `:unspecified` | [Open](https://github.com/VoltAgent/claude-code-skills) |
| `:github_copilot` | `:unspecified` | [Open](https://github.com/github/awesome-copilot) |
| `:trail_of_bits` | `:unspecified` | [Open](https://github.com/trailofbits/skills) |
| `:agency_agents` | `:unspecified` | [Open](https://github.com/msitarzewski/agency-agents) |
| `:rails_guides` | `:unspecified` | [Open](https://guides.rubyonrails.org/) |
| `:ruby_documentation` | `:unspecified` | [Open](https://www.ruby-lang.org/en/documentation/) |
| `:project_gutenberg` | `:unspecified` | [Open](https://www.gutenberg.org/) |
| `:openalex` | `:unspecified` | [Open](https://help.openalex.org/api/) |
| `:epub_specification` | `:unspecified` | [Open](https://www.w3.org/TR/epub-33/) |
| `:openapi_specification` | `:unspecified` | [Open](https://spec.openapis.org/oas/latest.html) |
| `:json_schema` | `:unspecified` | [Open](https://json-schema.org/specification) |
| `:mcp_registry` | `:unspecified` | [Open](https://registry.modelcontextprotocol.io/) |
| `:epubcheck` | `:unspecified` | [Open](https://github.com/w3c/epubcheck) |
| `:rspec_core` | `:unspecified` | [Open](https://github.com/rspec/rspec-core) |
| `:w3c_prov` | `:unspecified` | [Open](https://www.w3.org/TR/prov-overview/) |
| `:w3c_skos` | `:unspecified` | [Open](https://www.w3.org/TR/skos-reference/) |
| `:calibre_drive` | `:unspecified` | `:google_drive` (binding required) |
| `:krishnamurti_collection` | `:unspecified` | `:google_drive` (binding required) |
| `:project_zoat` | `:unspecified` | [Open](https://github.com/enogrob/project-zoat) |
| `:blog_source` | `:unspecified` | [Open](https://github.com/enogrob/blog-source) |
| `:agency_editorial_roles` | `:unspecified` | [Open](https://github.com/msitarzewski/agency-agents) |
| `:zoat_core_docs` | `:unspecified` | [Open](https://github.com/ezoatworks/zoat) |
| `:zoat_project_docs` | `:unspecified` | [Open](https://github.com/enogrob/project-zoat) |
| `:ruby_api` | `:unspecified` | [Open](https://docs.ruby-lang.org/en/3.4/) |
| `:stanford_encyclopedia` | `:unspecified` | [Open](https://plato.stanford.edu/) |
| `:open_library` | `:unspecified` | [Open](https://openlibrary.org/) |
| `:arxiv` | `:unspecified` | [Open](https://arxiv.org/) |
| `:crossref` | `:unspecified` | [Open](https://www.crossref.org/) |
| `:krishnamurti_foundation` | `:unspecified` | [Open](https://kfoundation.org/) |
| `:youtube` | `:unspecified` | [Open](https://www.youtube.com/) |

## 🧠 agents

Source · [agents](../catalogs/agents.zoat)

| Agent | Role | Intention |
|---|---|---|
| `:researcher` | `:research` | Discover relevant sources for an intention |
| `:reader` | `:reading` | Read selected books and documents |
| `:documentation_guide` | `:documentation` | Explain technical documentation |
| `:paper_analyst` | `:research_analysis` | Evaluate research methods and findings |
| `:specification_reviewer` | `:specification_review` | Interpret standards and requirements |
| `:skill_reviewer` | `:skill_review` | Review agent skill instructions |
| `:tool_evaluator` | `:tool_evaluation` | Assess tools and MCP resources |
| `:agent_reviewer` | `:agent_review` | Compare external agent profiles |
| `:analyst` | `:analysis` | Synthesize findings across sources |
| `:source_reviewer` | `:source_verification` | Check source provenance and evidence |
| `:transcript_researcher` | `:transcript_research` | Retrieve and inspect transcripts from authorized video sources |
| `:visualizer` | `:visual_explanation` | Explain qualified understanding visually |
| `:zoat_reviewer` | `:zoat_review` | Review supplied ZOAT expressions and artifacts |
| `:blog_researcher` | `:editorial_research` | Discover relevant blog history, evidence and opportunities for an original post |
| `:blog_editor` | `:technical_editor` | Develop original technical posts in Roberto Nogueira's evidenced writing voice |
| `:blog_reviewer` | `:editorial_review` | Review blog drafts for accuracy, continuity, voice and publication readiness |
| `:discovery_researcher` | `:discovery` | Discover and recommend relevant ZOAT assets and knowledge |
| `:zoat_documentation_maintainer` | `:documentation_maintenance` | Keep ZOAT documentation consistent with its evolving catalogs and guidance |

## 🧩 agent_groups

Source · [agent_groups](../catalogs/agent_groups.zoat)

| Group | Members |
|---|---|
| `:source_research` | `:researcher`, `:reader`, `:analyst`, `:source_reviewer` |
| `:technical_learning` | `:documentation_guide`, `:specification_reviewer`, `:reader` |
| `:research_review` | `:paper_analyst`, `:analyst`, `:source_reviewer` |
| `:video_research` | `:transcript_researcher`, `:analyst`, `:source_reviewer` |
| `:visual_learning` | `:reader`, `:analyst`, `:visualizer`, `:source_reviewer` |
| `:zoat_review` | `:zoat_reviewer`, `:source_reviewer` |
| `:capability_review` | `:skill_reviewer`, `:agent_reviewer`, `:tool_evaluator` |
| `:blog_editorial` | `:blog_researcher`, `:blog_editor`, `:blog_reviewer` |

## 🔎 rags

Source · [rags](../catalogs/rags.zoat)

| Definition | Kind | Profile | Source |
|---|---|---|---|
| `:html_collection` | `:profile` | — | — |
| `:document_collection` | `:profile` | — | — |
| `:technical_documentation` | `:profile` | — | — |
| `:calibre_library` | `:profile` | — | — |
| `:calibre` | `:collection` | `:calibre_library` | `:calibre_drive` |
| `:krishnamurti` | `:collection` | `:html_collection` | `:krishnamurti_collection` |
| `:blog_history` | `:collection` | — | `:blog_source` |
| `:zoat_knowledge` | `:collection` | `:technical_documentation` | `:zoat_core_docs` |
| `:ruby_dsl_reference` | `:collection` | `:technical_documentation` | `:ruby_api` |
| `:gutenberg` | `:collection` | `:document_collection` | `:project_gutenberg` |
| `:philosophy_knowledge` | `:collection` | `:technical_documentation` | `:stanford_encyclopedia` |
| `:book_discovery` | `:collection` | — | `:open_library` |
| `:research_papers` | `:collection` | `:document_collection` | `:arxiv` |
| `:reference_metadata` | `:collection` | — | `:crossref` |
| `:krishnamurti_public` | `:collection` | — | `:krishnamurti_foundation` |
| `:youtube_videos` | `:collection` | — | `:youtube` |
| `:youtube_transcripts` | `:collection` | `:document_collection` | `:youtube` |

## 🛠️ skills

Source · [skills](../catalogs/skills.zoat)

| Skill | Alias | Path |
|---|---|---|
| `:zoat_lang_iop` | :lang_iop | `.skills/zoat-lang-iop/SKILL.md` |
| `:zoat_holoflux` | :holoflux | `.skills/zoat-holoflux/SKILL.md` |
| `:zoat_visual_mermaid` | :visual_mermaid | `.skills/zoat-visual-mermaid/SKILL.md` |
| `:zoat_source_verification` | :source_verification | `.skills/zoat-source-verification/SKILL.md` |
| `:zoat_visual_blog` | :visual_blog | `.skills/zoat-visual-blog/SKILL.md` |
| `:zoat_visual_ebook` | :visual_ebook | `.skills/zoat-visual-ebook/SKILL.md` |
| `:zoat_visual_infograph` | :visual_infograph | `.skills/zoat-visual-infograph/SKILL.md` |
| `:zoat_visual_rich` | :visual_rich | `.skills/zoat-visual-rich/SKILL.md` |
| `:zoat_study` | :study | `.skills/zoat-visual-study/SKILL.md` |
| `:zoat_visual_text` | :visual_text | `.skills/zoat-visual-text/SKILL.md` |
| `:zoat_blog_editor` | :blog_editor | `.skills/zoat-blog-editor/SKILL.md` |

## 💬 sessions

Source · [sessions](../catalogs/sessions.zoat)

| Definition | Intention |
|---|---|
| `:discovery` | Find and recommend assets and sources for a user intention |
| `:study` | Develop demonstrated learner understanding |
| `:editorial` | Develop and review source-grounded editorial material |
| `:review` | Review a supplied asset or its evidence |

## ⚙️ workflows

Source · [workflows](../catalogs/workflows.zoat)

| Definition | Intention |
|---|---|
| `:blog_post_creation` | Create an original, coherent and source-grounded blog post |
| `:discovery_session` | Find and recommend assets and sources for a user intention |
| `:zoat_documentation_update` | Update ZOAT documentation and diagrams consistently |

