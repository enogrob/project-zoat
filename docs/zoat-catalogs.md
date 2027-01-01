# ZOAT Catalogs

The [public catalog index](../catalogs/index.zoat) lists the catalogs distributed with the project. The index and entries are experimental ZOAT notation interpreted in context. They do not install skills, execute agents, or grant access.

For the visual overview, full inventory and relationship examples, see the [Catalog Visual Map](zoat-catalog-visual-map.md).

## Catalogs

| Catalog | Contents |
| --- | --- |
| [Modules](../catalogs/modules.zoat) | Domain folders and their definition files |
| [Sources](../catalogs/sources.zoat) | Resource identities, locations and provenance |
| [Agents](../catalogs/agents.zoat) | Reusable agent role profiles |
| [Agent groups](../catalogs/agent_groups.zoat) | Named selections of agent profiles |
| [RAGs](../catalogs/rags.zoat) | Retrieval profiles and collection definitions |
| [Skills](../catalogs/skills.zoat) | Skill identifiers, aliases and entry paths |
| [Sessions](../catalogs/sessions.zoat) | Conversational contexts, invited roles and boundaries |
| [Workflows](../catalogs/workflows.zoat) | Coordinated phases, roles and approval boundaries |

Domain-specific catalog entries may contain a `definition:` path. Resolve that path from the repository root and read the declaration matching the entry kind and identifier. Domain definitions live in module files. Skill index entries retain their source, alias and SKILL.md path metadata for direct lookup. The module catalog remains the index of module files. See [domain modules](../modules/README.md).

Private bindings remain under [src/](../src/README.md). They are supplied separately by the authorized host.

## Resolve a skill

```ruby
source :project_zoat,
  uri: "https://github.com/enogrob/project-zoat",
  ref: "main", catalog: "catalogs/skills.zoat"

apply_skill :lang_iop, from: :project_zoat
```

1. Read the catalog at the selected repository revision.
2. Match the identifier or alias to one skill entry. Report missing or ambiguous matches.
3. Resolve its `path` relative to the repository root at the same revision.
4. Read `SKILL.md` and the companion files it references. Report inaccessible files.
5. Apply the guidance only when requested and permitted by the host.

Use a commit SHA for `ref` when reproducibility matters. An alias supplies a location and does not authorize scripts or tools. Hosts without catalog-aware interpretation can open the entry path directly and provide the full skill directory.

## Project skill sources

The [source catalog](../catalogs/sources.zoat) declares `:project_zoat` for the public repository. The [skill catalog](../catalogs/skills.zoat) maps these identifiers to their entry files.

| Identifier | Purpose |
| --- | --- |
| `:zoat_lang_iop` | ZOAT language assistance |
| `:zoat_holoflux` | Evidence-guided HOLOFLUX inquiry |
| `:zoat_visual_mermaid` | Mermaid diagrams |
| `:zoat_source_verification` | Source and execution evidence |
| `:zoat_visual_blog` | Jekyll Mermaid publishing |
| `:zoat_visual_ebook` | Guided ebook reading |
| `:zoat_visual_infograph` | Organic visual language |
| `:zoat_visual_technical` | Technical field guides with monochrome or pastel illustrations |
| `:zoat_visual_rich` | Portable rich visual components and decks |
| `:zoat_blog_editor` | Blog discovery, drafting and review |
| `:zoat_study` | Interactive adaptive study |
| `:zoat_visual_text` | Semantic text components |

Each skill entry points to a local ZOAT companion. Where a detailed reference is retained, read it alongside the companion for exact examples, mappings, and constraints. Asset and reference files remain in the skill directory.

## Technical documents

```ruby
apply_skill :zoat_visual_technical,
  from: :project_zoat,
  visual_profile: :color

create :technical_document, topic: :rails_request_lifecycle, format: :pdf
```

The default profile is `:monochrome`. The `:color` profile uses pastel fills
for illustrations while retaining dark text and fine rules. See the
[layout guide](../.skills/zoat-visual-technical/layout-guide.md).

See the [Blog Editor guide](zoat-blog-editor.md) for the editorial skill, agent group and blog-history RAG.

## ZOAT Lang IOP

The canonical identifier is `:zoat_lang_iop`. Its shorter alias is `:lang_iop`. Both resolve to `.skills/zoat-lang-iop/SKILL.md`.

```ruby
apply_skill :zoat_lang_iop, from: :project_zoat

/zoat enter, silent: false
```

This is conversational notation. The host must read the entry and its companion. The hidden folder does not provide automatic skill discovery in every host.

## Migration

Earlier examples used `path: "skills"` and an explicit skill path. For the consolidated layout, select `catalog: "catalogs/skills.zoat"` and use the identifier or alias. Older pinned revisions retain their original paths. The included ZIP archives are historical snapshots and retain their original contents.

For domain-specific usage see the [source guide](zoat-source-catalog.md), [agent guide](zoat-agent-catalog.md), and [RAG guide](zoat-rag-catalog.md).

## Discovery sessions

Use the [discovery session](zoat-discovery-session.md) to search across catalogs by intention. The session can invite `:discovery_researcher` to compare candidates and report references. Exact alias lookup remains available through catalog reads or supported CLI tools.

See the [session guide](zoat-sessions.md) for reusable conversational contexts and their relationship to skills and workflows.

## Catalog relationships

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "13px"}, "flowchart": {"nodeSpacing": 36, "rankSpacing": 44, "padding": 8}}}%%
flowchart TD
    I(["🧩 Catalog index"])
    I --> A(["🧠 Agents"])
    I --> S(["🛠️ Skills"])
    I --> R(["🔎 RAGs"])
    I --> K(["📚 Sources"])
    I --> E(["💬 Sessions"])
    I --> W(["⚙️ Workflows"])
    I --> G(["🧩 Agent groups"])
    A -->|may consult| R
    R -->|references| K
    E -->|may invite| A
    W -->|may use| E
    W -->|may request| S
    G -->|groups| A
    classDef core fill:#FFF1BF,stroke:#C8A84E,color:#3E342C
    classDef asset fill:#DCEFD6,stroke:#86A878,color:#3E342C
    class I core
    class A,S,R,K,E,W,G asset
```

Index arrows identify catalog entries. Other arrows show possible relationships between descriptions. The [session guide](zoat-sessions.md) explains how sessions select roles and guidance. Host access and execution remain separate.
