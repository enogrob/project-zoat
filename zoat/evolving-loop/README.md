# ZOAT Evolving Loop

Experimental specification for evolving ZOAT through research, review, approval and validation. The .zoat file declares a workflow for a host to interpret. It does not install an executor or establish that the workflow has run.

## Architecture

The workflow uses Core IOP and the language conventions to express intent. It may retrieve knowledge from the ZOAT catalog and request external research when evidence is insufficient. The host supplies tools, access and permissions. Roles may be fulfilled by one agent or several.

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontSize":"13px"}}}%%
flowchart TD
  A([Discover sources]) --> B([Propose and review])
  B --> C{Author approves revision?}
  C -->|Yes| D([Apply authorized changes])
  C -->|No| B
  D --> E([Validate tests and documentation])
  E --> F{Checks pass?}
  F -->|No| B
  F -->|Yes| G([Record results and report])
```

## Workflow

1. Retrieve relevant knowledge and record source revisions. Research externally if evidence is insufficient.
2. Propose Ruby-shaped notation, affected files and acceptance criteria. Request approval of the specific revision.
3. With host authorization, update affected definitions, examples and documentation. Consult the relevant ZOAT visual skills for documentation changes.
4. Validate tests, references and documentation consistency. Record failures and return to review when necessary.
5. Record the approval, changes and results. Refresh the knowledge index when authorized and report outstanding work.

## Responsibilities and records

The researcher gathers evidence, the reviewer assesses compatibility, the executor applies approved changes and the validator checks results. The maintainer coordinates affected areas. Publishing requires separate author approval. Store the authoritative change record in the repository and use the RAG to retrieve it.

## References

- [Workflow declaration](evolving-loop.zoat)
- [ZOAT workflow catalog](https://github.com/enogrob/project-zoat/blob/main/catalogs/workflows.zoat)
- [ZOAT RAG catalog](https://github.com/enogrob/project-zoat/blob/main/catalogs/rags.zoat)
- [ZOAT Lang IOP guide](https://github.com/enogrob/project-zoat/blob/main/docs/zoat-lang-iop-guide.md)
- [ZOAT Visual Mermaid](https://github.com/enogrob/project-zoat/blob/main/.skills/zoat-visual-mermaid/SKILL.md)

## Status

Experimental proposal. Host execution, catalog integration, test results and rendered Mermaid output remain unverified.
