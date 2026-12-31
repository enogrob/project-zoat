# ZOAT Evolving Loop

The Evolving Loop is an experimental workflow for proposing, reviewing and validating changes to ZOAT. Its declaration is interpreted in context by a host. It does not install an executor, grant permissions or establish that a workflow has run.

## Architecture

Core IOP expresses intent and inquiry. The workflow consults ZOAT knowledge through the RAG catalog and requests external research when evidence is insufficient. The host supplies access, editing and testing tools. The maintainer coordinates changes across areas. One agent may perform multiple roles.

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontSize":"13px"},"flowchart":{"nodeSpacing":36,"rankSpacing":44,"padding":8}}}%%
flowchart TD
  A([Discover sources]) --> B([Propose and review])
  B --> C{Revision approved?}
  C -->|No or absent| S([Stop without writing])
  C -->|Yes| D([Apply within authorized scope])
  D --> E([Validate tests and documentation])
  E --> F{Checks pass?}
  F -->|No| R([Record failure and review])
  R -->|Revised proposal| B
  F -->|Yes| G([Record results and report])
```

## Workflow

1. Discover relevant sources, affected components and gaps. Preserve source locations and revisions. Report inaccessible sources.
2. Propose Ruby-shaped notation, rationale, affected files and acceptance criteria. Ask for approval of the specific revision.
3. With approval and host authorization, update affected definitions, examples and documentation. Consult the relevant visual skills for documentation changes. Ask again if the scope expands.
4. Validate tests, references and documentation consistency. Record failures and return to review when a repair is within scope. Stop if approval or required validation is unavailable.
5. Record the proposal revision, approval, changed files and test results. Refresh the knowledge index when authorized and validated. Report pending items. Publishing requires separate author approval.

## Responsibilities

The researcher gathers evidence. The reviewer assesses compatibility. The executor applies authorized changes. The validator checks results. The maintainer coordinates affected areas and collects their reports. These are proposed responsibilities, not installed agents.

## Tracking evolution

Keep the authoritative record in the repository and index it for retrieval. Record each resource's proposal revision, scope, approval, changed files, validation results and current status. Distinguish experimental, approved, implemented and validated. A passing check alone does not establish stable incorporation.

For example, a proposed `walk` change remains experimental until the corresponding changes and checks are recorded. If approval is declined, stop before writing. If tests fail, record the failure and leave the resource unvalidated. This example does not assert that `walk` has been incorporated.

## References

- [Workflow declaration](evolving-loop.zoat)
- [ZOAT workflow catalog](https://github.com/enogrob/project-zoat/blob/main/catalogs/workflows.zoat)
- [ZOAT RAG catalog](https://github.com/enogrob/project-zoat/blob/main/catalogs/rags.zoat)
- [ZOAT Lang IOP guide](https://github.com/enogrob/project-zoat/blob/main/docs/zoat-lang-iop-guide.md)
- [ZOAT Visual Mermaid](https://github.com/enogrob/project-zoat/blob/main/.skills/zoat-visual-mermaid/SKILL.md)

## Status

Experimental proposal. Catalog integration, host execution and rendered Mermaid output remain unverified. The catalogs are unchanged by this proposal.
