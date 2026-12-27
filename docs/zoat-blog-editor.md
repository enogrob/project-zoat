# ZOAT Blog Editor

The [blog-source](https://github.com/enogrob/blog-source) repository contains Roberto Nogueira's Jekyll posts. This experimental workflow uses the published writing to inform editorial decisions and the ZOAT visual skills to prepare posts.

## Roles and sources

| Profile | Responsibility |
| --- | --- |
| `:blog_researcher` | Retrieve relevant posts, compare ideas and identify gaps |
| `:blog_editor` | Develop the central insight, outline and source-grounded draft in the author's voice |
| `:blog_reviewer` | Review claims, continuity, references, visual treatment and Jekyll readiness |

The [agent group](../catalogs/agent_groups.zoat) is `:blog_editorial`. The [blog history RAG](../catalogs/rags.zoat) references `:blog_source` in the [source catalog](../catalogs/sources.zoat). These declarations describe responsibilities and retrieval needs. A host must supply authorized access and any actual index or agent execution.

The profiles draw on the Agency Agents Research Synthesist, Technical Writer and Content Creator as listed in `:agency_editorial_roles`. The SEO Specialist is an optional reference for discoverability. Inspect the selected revision before adapting a role. The [Notion research skill](https://github.com/openai/skills/tree/main/skills/.curated/notion-research-documentation) offers a useful research workflow example, with Notion-specific operations that do not apply to GitHub by default.

## Discovery

Search `_posts` by title, tags, headings and passages. Read relevant posts and references. Preserve file paths, sections and commit identities. Compare prior conclusions, terminology, unresolved questions and linked posts. Use Git history when the evolution of a particular article matters. Exclude unpublished content when identifying published precedent.

A host can begin with GitHub search and selective reads. A semantic index can support broader discovery across passages. Refresh it against observed revisions and report incomplete access. A RAG definition does not create or refresh an index.

## Workflow catalog

The [workflow catalog](../catalogs/workflows.zoat) defines `:blog_post_creation`. It coordinates the `:blog_editorial` group, `:blog_history` RAG and visual skills through discovery, planning, drafting, visuals, review and publication. The host supplies actual execution. Pause for author decisions and obtain approval before publishing.

```ruby
intention "Create a post about ZOAT and AI agents"

workflow :blog_post_creation

understand :editorial_direction

explain :editorial_direction, as: :outline, with: :references
```

## Editorial workflow

1. Discover relevant history and primary sources. Separate observed patterns from inferred preferences.
2. Propose a central insight, audience, outline, links and image briefs. Ask for direction when the author needs to decide.
3. Draft Markdown with front matter, Contents, sections and References. Link relevant earlier posts and verify material claims.
4. Use `:zoat_visual_infograph` for distinct cover and context briefs. A cover represents the whole post. Context images explain their surrounding section. Inspect generated images when tools are available and disclose brief-only output.
5. Use `:zoat_visual_mermaid` with `visual_profile: :conversational, with: :emoticons`. Use `:zoat_visual_text` and `:zoat_visual_rich` where they clarify meaning. Apply `:zoat_visual_blog` for Jekyll Mermaid packaging.
6. Review source fidelity, voice, accessibility, links and structure. Validate the Jekyll build when authorized tools are available.
7. Obtain explicit author approval before publication. Report actual writes, build results and deployment status separately.

## Example request

```ruby
source :project_zoat,
  uri: "https://github.com/enogrob/project-zoat",
  ref: "main", catalog: "catalogs/skills.zoat"

apply_skill :zoat_blog_editor, from: :project_zoat

intention "Explore how ZOAT agents relate to Ruby DSLs in a new post"

inquire :editorial_context,
  agent: :blog_researcher,
  rag: :blog_history

understand :editorial_direction

explain :editorial_direction,
  as: :outline,
  with: :references
```

This is a candidate conversational order. The host must read the skill and its companion and report any missing sources or capabilities. The author retains control of publication.
