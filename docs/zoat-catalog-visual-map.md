# ZOAT Catalog Visual Map

Crafted (c) 2027 by Zoatworks - Turning Complexity into Understanding

This map originated with the seven-catalog snapshot at [`e1f17c9`](https://github.com/enogrob/project-zoat/commit/e1f17c926e36afd6115989b663d0f40e903c8c23). The current [catalog index](../catalogs/index.zoat) also registers modules. The overview includes that navigation path. Catalog declarations describe resources and relationships. Access, permissions and execution depend on the host.

## Catalog overview

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontSize":"13px"},"flowchart":{"nodeSpacing":36,"rankSpacing":44,"padding":8}}}%%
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
%%{init: {"theme":"base","themeVariables":{"fontSize":"13px"},"flowchart":{"nodeSpacing":36,"rankSpacing":44,"padding":8}}}%%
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

Counts and definitions below are generated from the current catalog indexes.

| Catalog | Entries |
| --- | ---: |
| [sources](../catalogs/sources.zoat) | 49 |
| [agents](../catalogs/agents.zoat) | 21 |
| [agent_groups](../catalogs/agent_groups.zoat) | 8 |
| [rags](../catalogs/rags.zoat) | 18 |
| [skills](../catalogs/skills.zoat) | 13 |
| [sessions](../catalogs/sessions.zoat) | 5 |
| [workflows](../catalogs/workflows.zoat) | 7 |
| [modules](../catalogs/modules.zoat) | 27 |

## Sources

| Identifier | Kind | Definition | Details |
| --- | --- | --- | --- |
| `:skills_sh` | `:source` | [File](../modules/skills/discovery/discovery.zoat) | `:directory` |
| `:agent_skills_spec` | `:source` | [File](../modules/skills/discovery/discovery.zoat) | `:specification` |
| `:official_skills` | `:source` | [File](../modules/skills/discovery/discovery.zoat) | `:directory` |
| `:matt_pocock_skills` | `:source` | [File](../modules/skills/discovery/discovery.zoat) | `:skill_repository` |
| `:rails_agent_skills` | `:source` | [File](../modules/skills/discovery/discovery.zoat) | `:skill_repository` |
| `:rails_conventions` | `:source` | [File](../modules/skills/discovery/discovery.zoat) | `:skill_repository` |
| `:anthropic_skills` | `:source` | [File](../modules/skills/discovery/discovery.zoat) | `:skill_repository` |
| `:openai_skills` | `:source` | [File](../modules/skills/discovery/discovery.zoat) | `:legacy_skill_repository` |
| `:openai_plugins` | `:source` | [File](../modules/skills/discovery/discovery.zoat) | `:plugin_repository` |
| `:voltagent_skills` | `:source` | [File](../modules/skills/discovery/discovery.zoat) | `:discovery_repository` |
| `:github_copilot` | `:source` | [File](../modules/skills/discovery/discovery.zoat) | `:skill_repository` |
| `:trail_of_bits` | `:source` | [File](../modules/skills/discovery/discovery.zoat) | `:plugin_repository` |
| `:agency_agents` | `:source` | [File](../modules/skills/discovery/discovery.zoat) | `:agent_repository` |
| `:plato_apology` | `:source` | [File](../modules/philosophy/philosophy.zoat) | `:book` |
| `:plato_republic` | `:source` | [File](../modules/philosophy/philosophy.zoat) | `:book` |
| `:aristotle_metaphysics` | `:source` | [File](../modules/philosophy/philosophy.zoat) | `:book` |
| `:rails_guides` | `:source` | [File](../modules/zoat/resources/technical_sources.zoat) | `:documentation` |
| `:ruby_documentation` | `:source` | [File](../modules/zoat/resources/technical_sources.zoat) | `:documentation` |
| `:project_gutenberg` | `:source` | [File](../modules/ebooks/local_library/local_library.zoat) | `:book_catalog` |
| `:openalex` | `:source` | [File](../modules/research/papers/papers.zoat) | `:research_catalog` |
| `:epub_specification` | `:source` | [File](../modules/ebooks/local_library/local_library.zoat) | `:specification` |
| `:openapi_specification` | `:source` | [File](../modules/zoat/resources/technical_sources.zoat) | `:specification` |
| `:json_schema` | `:source` | [File](../modules/zoat/resources/technical_sources.zoat) | `:specification` |
| `:mcp_registry` | `:source` | [File](../modules/zoat/resources/technical_sources.zoat) | `:registry` |
| `:epubcheck` | `:source` | [File](../modules/ebooks/local_library/local_library.zoat) | `:tool_repository` |
| `:rspec_core` | `:source` | [File](../modules/zoat/resources/technical_sources.zoat) | `:tool_repository` |
| `:w3c_prov` | `:source` | [File](../modules/zoat/resources/technical_sources.zoat) | `:specification` |
| `:w3c_skos` | `:source` | [File](../modules/zoat/resources/technical_sources.zoat) | `:specification` |
| `:calibre_drive` | `:source` | [File](../modules/ebooks/calibre/calibre.zoat) | `:book_catalog` / Google Drive binding |
| `:krishnamurti_collection` | `:source` | [File](../modules/philosophy/krishnamurti/krishnamurti.zoat) | `:book_catalog` / Google Drive binding |
| `:project_zoat` | `:source` | [File](../modules/zoat/core_iop/core_iop.zoat) | `:skill_repository` |
| `:blog_source` | `:source` | [File](../modules/blogs/enogrob/enogrob.zoat) | `:repository` |
| `:agency_editorial_roles` | `:source` | [File](../modules/blogs/enogrob/enogrob.zoat) | `:agent_repository` |
| `:zoat_core_docs` | `:source` | [File](../modules/zoat/core_iop/core_iop.zoat) | `:documentation` |
| `:zoat_project_docs` | `:source` | [File](../modules/zoat/core_iop/core_iop.zoat) | `:documentation` |
| `:ruby_api` | `:source` | [File](../modules/zoat/core_iop/core_iop.zoat) | `:documentation` |
| `:stanford_encyclopedia` | `:source` | [File](../modules/philosophy/stanford_encyclopedia/stanford_encyclopedia.zoat) | `:reference_encyclopedia` |
| `:open_library` | `:source` | [File](../modules/ebooks/local_library/local_library.zoat) | `:book_catalog` |
| `:arxiv` | `:source` | [File](../modules/research/papers/papers.zoat) | `:research_repository` |
| `:crossref` | `:source` | [File](../modules/research/papers/papers.zoat) | `:research_metadata` |
| `:krishnamurti_foundation` | `:source` | [File](../modules/philosophy/krishnamurti/krishnamurti.zoat) | `:foundation_archive` |
| `:youtube` | `:source` | [File](../modules/videos/youtube/youtube.zoat) | `:video_platform` |
| `:sophies_world` | `:source` | [File](../modules/ebooks/local_library/local_library.zoat) | `:ebook` |
| `:awakening_of_intelligence` | `:source` | [File](../modules/ebooks/local_library/local_library.zoat) | `:ebook` |
| `:the_kybalion` | `:source` | [File](../modules/ebooks/local_library/local_library.zoat) | `:ebook` |
| `:constructing_the_universe` | `:source` | [File](../modules/ebooks/local_library/local_library.zoat) | `:ebook` |
| `:the_book_of_macrobiotics` | `:source` | [File](../modules/ebooks/local_library/local_library.zoat) | `:ebook` |
| `:game_of_life` | `:source` | [File](../modules/ebooks/local_library/local_library.zoat) | `:ebook` |
| `:book_of_wisdom` | `:source` | [File](../modules/ebooks/local_library/local_library.zoat) | `:ebook` |

## Agents

| Identifier | Kind | Definition | Details |
| --- | --- | --- | --- |
| `:researcher` | `:agent` | [File](../modules/research/agents/agents.zoat) | `:research` |
| `:reader` | `:agent` | [File](../modules/research/agents/agents.zoat) | `:reading` |
| `:documentation_guide` | `:agent` | [File](../modules/zoat/resources/agents.zoat) | `:documentation` |
| `:paper_analyst` | `:agent` | [File](../modules/research/agents/agents.zoat) | `:research_analysis` |
| `:specification_reviewer` | `:agent` | [File](../modules/zoat/resources/agents.zoat) | `:specification_review` |
| `:skill_reviewer` | `:agent` | [File](../modules/skills/evaluation/evaluation.zoat) | `:skill_review` |
| `:tool_evaluator` | `:agent` | [File](../modules/skills/evaluation/evaluation.zoat) | `:tool_evaluation` |
| `:agent_reviewer` | `:agent` | [File](../modules/skills/evaluation/evaluation.zoat) | `:agent_review` |
| `:analyst` | `:agent` | [File](../modules/research/agents/agents.zoat) | `:analysis` |
| `:source_reviewer` | `:agent` | [File](../modules/research/agents/agents.zoat) | `:source_verification` |
| `:transcript_researcher` | `:agent` | [File](../modules/videos/youtube/youtube.zoat) | `:transcript_research` |
| `:visualizer` | `:agent` | [File](../modules/zoat/resources/agents.zoat) | `:visual_explanation` |
| `:zoat_reviewer` | `:agent` | [File](../modules/zoat/core_iop/core_iop.zoat) | `:zoat_review` |
| `:blog_researcher` | `:agent` | [File](../modules/blogs/enogrob/enogrob.zoat) | `:editorial_research` |
| `:blog_editor` | `:agent` | [File](../modules/blogs/enogrob/enogrob.zoat) | `:technical_editor` |
| `:blog_reviewer` | `:agent` | [File](../modules/blogs/enogrob/enogrob.zoat) | `:editorial_review` |
| `:discovery_researcher` | `:agent` | [File](../modules/catalogs/workflows/discovery.zoat) | `:discovery` |
| `:zoat_documentation_maintainer` | `:agent` | [File](../modules/zoat/core_iop/core_iop.zoat) | `:documentation_maintenance` |
| `:socrates` | `:agent` | [File](../modules/philosophy/philosophy.zoat) | `:philosophical_perspective` |
| `:plato` | `:agent` | [File](../modules/philosophy/philosophy.zoat) | `:philosophical_perspective` |
| `:aristotle` | `:agent` | [File](../modules/philosophy/philosophy.zoat) | `:philosophical_perspective` |

## Agent Groups

| Identifier | Kind | Definition | Details |
| --- | --- | --- | --- |
| `:source_research` | `:agent_group` | [File](../modules/research/agents/agents.zoat) | `:researcher`, `:reader`, `:analyst`, `:source_reviewer` |
| `:technical_learning` | `:agent_group` | [File](../modules/zoat/resources/agents.zoat) | `:documentation_guide`, `:specification_reviewer`, `:reader` |
| `:research_review` | `:agent_group` | [File](../modules/research/agents/agents.zoat) | `:paper_analyst`, `:analyst`, `:source_reviewer` |
| `:video_research` | `:agent_group` | [File](../modules/videos/youtube/youtube.zoat) | `:transcript_researcher`, `:analyst`, `:source_reviewer` |
| `:visual_learning` | `:agent_group` | [File](../modules/zoat/resources/agents.zoat) | `:reader`, `:analyst`, `:visualizer`, `:source_reviewer` |
| `:zoat_review` | `:agent_group` | [File](../modules/zoat/resources/agents.zoat) | `:zoat_reviewer`, `:source_reviewer` |
| `:capability_review` | `:agent_group` | [File](../modules/skills/evaluation/evaluation.zoat) | `:skill_reviewer`, `:agent_reviewer`, `:tool_evaluator` |
| `:blog_editorial` | `:agent_group` | [File](../modules/blogs/enogrob/enogrob.zoat) | `:blog_researcher`, `:blog_editor`, `:blog_reviewer` |

## Rags

| Identifier | Kind | Definition | Details |
| --- | --- | --- | --- |
| `:html_collection` | `:rag` | [File](../modules/zoat/resources/rag_profiles.zoat) | `:profile` / — |
| `:document_collection` | `:rag` | [File](../modules/zoat/resources/rag_profiles.zoat) | `:profile` / — |
| `:technical_documentation` | `:rag` | [File](../modules/zoat/resources/rag_profiles.zoat) | `:profile` / — |
| `:calibre_library` | `:rag` | [File](../modules/ebooks/calibre/calibre.zoat) | `:profile` / — |
| `:calibre` | `:rag` | [File](../modules/ebooks/calibre/calibre.zoat) | `:collection` / `:calibre_library` |
| `:krishnamurti` | `:rag` | [File](../modules/philosophy/krishnamurti/krishnamurti.zoat) | `:collection` / `:html_collection` |
| `:blog_history` | `:rag` | [File](../modules/blogs/enogrob/enogrob.zoat) | `:collection` / — |
| `:zoat_knowledge` | `:rag` | [File](../modules/zoat/core_iop/core_iop.zoat) | `:collection` / `:technical_documentation` |
| `:ruby_dsl_reference` | `:rag` | [File](../modules/zoat/core_iop/core_iop.zoat) | `:collection` / `:technical_documentation` |
| `:gutenberg` | `:rag` | [File](../modules/ebooks/local_library/local_library.zoat) | `:collection` / `:document_collection` |
| `:philosophy_knowledge` | `:rag` | [File](../modules/philosophy/stanford_encyclopedia/stanford_encyclopedia.zoat) | `:collection` / `:technical_documentation` |
| `:book_discovery` | `:rag` | [File](../modules/ebooks/local_library/local_library.zoat) | `:collection` / — |
| `:research_papers` | `:rag` | [File](../modules/research/papers/papers.zoat) | `:collection` / `:document_collection` |
| `:reference_metadata` | `:rag` | [File](../modules/research/papers/papers.zoat) | `:collection` / — |
| `:krishnamurti_public` | `:rag` | [File](../modules/philosophy/krishnamurti/krishnamurti.zoat) | `:collection` / — |
| `:youtube_videos` | `:rag` | [File](../modules/videos/youtube/youtube.zoat) | `:collection` / — |
| `:youtube_transcripts` | `:rag` | [File](../modules/videos/youtube/youtube.zoat) | `:collection` / `:document_collection` |
| `:ebooks_library` | `:rag` | [File](../modules/ebooks/local_library/local_library.zoat) | `:collection` / `:document_collection` |

## Skills

| Identifier | Kind | Definition | Details |
| --- | --- | --- | --- |
| `:zoat_lang_iop` | `:skill` | [File](../modules/skills/registry/registry.zoat) | :lang_iop |
| `:zoat_holoflux` | `:skill` | [File](../modules/skills/registry/registry.zoat) | :holoflux |
| `:zoat_visual_mermaid` | `:skill` | [File](../modules/skills/registry/registry.zoat) | :visual_mermaid |
| `:zoat_source_verification` | `:skill` | [File](../modules/skills/registry/registry.zoat) | :source_verification |
| `:zoat_visual_blog` | `:skill` | [File](../modules/skills/registry/registry.zoat) | :visual_blog |
| `:zoat_visual_ebook` | `:skill` | [File](../modules/skills/registry/registry.zoat) | :visual_ebook |
| `:zoat_visual_infograph` | `:skill` | [File](../modules/skills/registry/registry.zoat) | :visual_infograph |
| `:zoat_visual_rich` | `:skill` | [File](../modules/skills/registry/registry.zoat) | :visual_rich |
| `:zoat_study` | `:skill` | [File](../modules/skills/registry/registry.zoat) | :study |
| `:zoat_visual_technical` | `:skill` | [File](../modules/skills/registry/registry.zoat) | :visual_technical |
| `:zoat_visual_text` | `:skill` | [File](../modules/skills/registry/registry.zoat) | :visual_text |
| `:zoat_blog_editor` | `:skill` | [File](../modules/skills/registry/registry.zoat) | :blog_editor |
| `:zoat_philosophical_journey` | `:skill` | [File](../modules/philosophy/examples/sophies_world/skill.zoat) | — |

## Sessions

| Identifier | Kind | Definition | Details |
| --- | --- | --- | --- |
| `:discovery` | `:session_template` | [File](../modules/catalogs/workflows/discovery.zoat) | — |
| `:discovery` | `:session` | [File](../modules/catalogs/workflows/discovery.zoat) | Find and recommend assets and sources for a user intention |
| `:study` | `:session` | [File](../modules/zoat/learning/learning.zoat) | Develop demonstrated learner understanding |
| `:editorial` | `:session` | [File](../modules/blogs/enogrob/enogrob.zoat) | Develop and review source-grounded editorial material |
| `:review` | `:session` | [File](../modules/catalogs/workflows/validation.zoat) | Review a supplied asset or its evidence |

## Workflows

| Identifier | Kind | Definition | Details |
| --- | --- | --- | --- |
| `:blog_post_creation` | `:workflow` | [File](../modules/blogs/enogrob/enogrob.zoat) | Create an original, coherent and source-grounded blog post |
| `:discovery_session` | `:workflow` | [File](../modules/catalogs/workflows/discovery.zoat) | Find and recommend assets and sources for a user intention |
| `:zoat_documentation_update` | `:workflow` | [File](../modules/zoat/core_iop/core_iop.zoat) | Update ZOAT documentation and diagrams consistently |
| `:catalog_discovery` | `:workflow` | [File](../modules/catalogs/workflows/discovery.zoat) | Discover catalog entries relevant to a user intention |
| `:catalog_resolution` | `:workflow` | [File](../modules/catalogs/workflows/resolution.zoat) | Resolve a catalog identifier or alias to its definition |
| `:catalog_validation` | `:workflow` | [File](../modules/catalogs/workflows/validation.zoat) | Check catalog paths and definition references for consistency |
| `:sophies_world_philosophers` | `:workflow` | [File](../modules/philosophy/philosophy.zoat) | Make philosophers from Sophie's World available for later invocation |

## Modules

| Identifier | Kind | Definition | Details |
| --- | --- | --- | --- |
| `:mega_sena` | `:module` | [File](../modules/games/mega_sena/mega_sena.zoat) | `:games` |
| `:evolving_loop` | `:module` | [File](../modules/zoat/evolving_loop/evolving_loop.zoat) | `:zoat` |
| `:zoat_core_iop` | `:module` | [File](../modules/zoat/core_iop/core_iop.zoat) | `:zoat` |
| `:zoat_holoflux` | `:module` | [File](../modules/zoat/holoflux/holoflux.zoat) | `:zoat` |
| `:philosophy_krishnamurti` | `:module` | [File](../modules/philosophy/krishnamurti/krishnamurti.zoat) | `:philosophy` |
| `:philosophy_david_bohm` | `:module` | [File](../modules/philosophy/david_bohm/david_bohm.zoat) | `:philosophy` |
| `:blogs_enogrob` | `:module` | [File](../modules/blogs/enogrob/enogrob.zoat) | `:blogs` |
| `:blogs_zoatworks` | `:module` | [File](../modules/blogs/zoatworks/zoatworks.zoat) | `:blogs` |
| `:ebooks_calibre` | `:module` | [File](../modules/ebooks/calibre/calibre.zoat) | `:ebooks` |
| `:ebooks_local_library` | `:module` | [File](../modules/ebooks/local_library/local_library.zoat) | `:ebooks` |
| `:skills_discovery` | `:module` | [File](../modules/skills/discovery/discovery.zoat) | `:skills` |
| `:skills_evaluation` | `:module` | [File](../modules/skills/evaluation/evaluation.zoat) | `:skills` |
| `:videos_youtube` | `:module` | [File](../modules/videos/youtube/youtube.zoat) | `:videos` |
| `:philosophy_stanford_encyclopedia` | `:module` | [File](../modules/philosophy/stanford_encyclopedia/stanford_encyclopedia.zoat) | `:philosophy` |
| `:catalog_discovery` | `:module` | [File](../modules/catalogs/workflows/discovery.zoat) | `:catalogs` |
| `:catalog_resolution` | `:module` | [File](../modules/catalogs/workflows/resolution.zoat) | `:catalogs` |
| `:catalog_validation` | `:module` | [File](../modules/catalogs/workflows/validation.zoat) | `:catalogs` |
| `:zoat_rag_profiles` | `:module` | [File](../modules/zoat/resources/rag_profiles.zoat) | `:zoat` |
| `:research_papers` | `:module` | [File](../modules/research/papers/papers.zoat) | `:research` |
| `:zoat_technical_sources` | `:module` | [File](../modules/zoat/resources/technical_sources.zoat) | `:zoat` |
| `:research_agents` | `:module` | [File](../modules/research/agents/agents.zoat) | `:research` |
| `:zoat_agents` | `:module` | [File](../modules/zoat/resources/agents.zoat) | `:zoat` |
| `:zoat_learning` | `:module` | [File](../modules/zoat/learning/learning.zoat) | `:zoat` |
| `:skills_registry` | `:module` | [File](../modules/skills/registry/registry.zoat) | `:skills` |
| `:holoflux_traversal` | `:module` | [File](../modules/holoflux/traversal/traversal.zoat) | `:holoflux` |
| `:rails_associations` | `:module` | [File](../modules/rails/associations/associations.zoat) | `:rails` |
| `:philosophy` | `:module` | [File](../modules/philosophy/philosophy.zoat) | `:philosophy` |

<!-- end catalog inventory -->
