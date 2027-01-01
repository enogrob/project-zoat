# ZOAT Blog Editor

Crafted (c) 2027 by Zoatworks - Turning Complexity into Understanding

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

For the current workflow, use the GitHub connector in the existing LLM session to search, list and read files. No separate server, embedding model or vector database is required. Search can miss passages, so inspect the repository tree and read candidate files when needed. Preserve the branch or commit and report incomplete access. A future semantic index would need separate configuration and synchronization.

For ZOAT topics, consult `:zoat_knowledge` and the project documentation as needed. For Ruby DSL topics, consult `:ruby_dsl_reference` and relevant Rails guides. Use `:calibre` for relevant books when its private binding is accessible. Distinguish core behavior, project conventions and Ruby behavior, and retain source versions and section links. See the [Ruby DSL guide](zoat-ruby-dsl-guide.md).

## Workflow catalog

The [workflow catalog](../catalogs/workflows.zoat) indexes `:blog_post_creation` in the [blog module](../modules/blogs/enogrob/enogrob.zoat). It coordinates the `:blog_editorial` group, `:blog_history` RAG and visual skills through discovery, planning, drafting, visuals, review and publication. The host supplies actual execution. Pause for author decisions and obtain approval before publishing.

```ruby
intention "Create a post about ZOAT and AI agents"

workflow :blog_post_creation

understand :editorial_direction

explain :editorial_direction, as: :outline, with: :references
```

## Realization and GitHub access

The workflow's `realization` block requests GitHub access, image generation when requested and available, and a Jekyll build when authorized tools are available. The host must confirm which capabilities are available. The declarations do not install a runtime, grant permissions or perform actions.

Read access supports discovery. Remote writes require authorization, and publication requires explicit author approval. If GitHub is unavailable, use posts supplied by the author or report the missing access. A draft-only request can stop before any remote write. When image generation or a Jekyll build is unavailable, provide the image brief or mark the build unverified. Report actual tool results and deployment status separately.

## Editorial workflow

1. Discover relevant history and primary sources. Separate observed patterns from inferred preferences.
2. Propose a central insight, audience, outline, links and image briefs. Ask for direction when the author needs to decide.
3. Draft Markdown with front matter, Contents, sections and References. Link relevant earlier posts and verify material claims.
4. Use `:zoat_visual_infograph` for distinct cover and context briefs. A cover represents the whole post. Context images explain their surrounding section. Inspect generated images when tools are available and disclose brief-only output.
5. Use `:zoat_visual_mermaid` with `visual_profile: :conversational, with: :emoticons, font_size: 13`. Use `:zoat_visual_text` and `:zoat_visual_rich` where they clarify meaning. Apply `:zoat_visual_blog` for Jekyll Mermaid packaging.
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

## Animated context illustrations

When movement clarifies a process or relationship, propose an animated context illustration using the [infographic motion guide](../.skills/zoat-visual-infograph/references/motion.md). Preserve the visual language, provide a static alternative and text description, and inspect playback when a renderer is available. A storyboard is a useful deliverable when rendering is unavailable. Publishing still requires author approval.

## Invite the discovery researcher

During blog discovery, invite `:discovery_researcher` using the [discovery session](zoat-discovery-session.md) to find relevant skills, agents, RAGs, sources and workflows. The blog researcher continues to examine the author's post history and editorial context. Assess external sources when relevant and authorized, and preserve references and access limitations. Recommendations await the author's selection before asset activation.
