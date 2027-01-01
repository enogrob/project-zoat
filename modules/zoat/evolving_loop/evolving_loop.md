# ZOAT Evolving Loop

Crafted (c) 2027 by Zoatworks - Turning Complexity into Understanding

The Evolving Loop is an experimental workflow for proposing, reviewing and validating changes to ZOAT. Its declaration is interpreted in context by a host. It does not install an executor, grant permissions or establish that a workflow has run.

## Contents

- [Architecture](#architecture)
- [Workflow](#workflow)
- [Responsibilities](#responsibilities)
- [Tracking evolution](#tracking-evolution)
- [References](#references)
- [Status](#status)

## Architecture

Core IOP expresses intent and inquiry. The workflow consults ZOAT knowledge through the RAG catalog and requests external research when evidence is insufficient. The host supplies access, editing and testing tools. The maintainer coordinates changes across areas. One agent may perform multiple roles.

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontSize":"13px"},"flowchart":{"nodeSpacing":36,"rankSpacing":44,"padding":8,"minNodeWidth":0,"wrappingWidth":200}}}%%
flowchart TD
  A(["🔎 Discover sources and knowledge gaps"]) -->|evidence| B(["💬 Propose a change and review compatibility"])
  B --> C{"⚖️ Revision approved?"}
  C -->|No or absent| S(["⛔ Stop without writing"])
  C -->|Yes| D(["⚙️ Apply changes within the authorized scope"])
  D --> E(["🔬 Validate tests, references and documentation"])
  E --> F{"❓ Checks pass?"}
  F -->|No| R(["⚠️ Record failure and review the proposal"])
  R -->|Revised proposal| B
  F -->|Yes| G(["📄 Record results and report pending items"])
  style A fill:#D9EAF7,stroke:#7AA6C2,color:#3E342C
  style B fill:#FFF1BF,stroke:#C8A84E,color:#3E342C
  style C fill:#FFF1BF,stroke:#C8A84E,color:#3E342C
  style S fill:#F4CFC8,stroke:#B96B5D,color:#3E342C
  style D fill:#DDE3F4,stroke:#8998C8,color:#3E342C
  style E fill:#E8DDF5,stroke:#A68BC4,color:#3E342C
  style F fill:#F6D6DD,stroke:#BF7C89,color:#3E342C
  style R fill:#F4CFC8,stroke:#B96B5D,color:#3E342C
  style G fill:#DCEFD6,stroke:#86A878,color:#3E342C
```

## Workflow

1. Discover relevant sources, affected components and gaps. Preserve source locations and revisions. Report inaccessible sources.
2. Propose Ruby-shaped notation, rationale, affected files and acceptance criteria. Ask for approval of the specific revision.
3. With approval and host authorization, update affected definitions, examples and documentation. Consult the relevant visual skills for documentation changes. Ask again if the scope expands.
4. Validate tests, references and documentation consistency. Record failures and return to review when a repair is within scope. Stop if approval or required validation is unavailable.
5. Record the proposal revision, approval, changed files and test results. Refresh the knowledge index when authorized and validated. Report pending items. Publishing requires separate author approval.

> **Context** — This diagram describes a proposed workflow. The arrows represent decisions and progression, and do not prove execution.

## Responsibilities

The researcher gathers evidence. The reviewer assesses compatibility. The executor applies authorized changes. The validator checks results. The maintainer coordinates affected areas and collects their reports. These are proposed responsibilities, not installed agents.

| Role | Responsibility | Output |
| --- | --- | --- |
| Researcher | Gather relevant evidence | Sources and revisions |
| Reviewer | Assess compatibility and scope | Review findings |
| Executor | Apply approved changes | Diff |
| Validator | Check tests and documentation | Results and gaps |
| Maintainer | Coordinate affected areas | Consolidated report |

## Tracking evolution

Keep the authoritative record in the repository and index it for retrieval. Record each resource's proposal revision, scope, approval, changed files, validation results and current status. Distinguish experimental, approved, implemented and validated. A passing check alone does not establish stable incorporation.

For example, a proposed `walk` change remains experimental until the corresponding changes and checks are recorded. If approval is declined, stop before writing. If tests fail, record the failure and leave the resource unvalidated. This example does not assert that `walk` has been incorporated.

> **Warning** — A passing check does not establish stable incorporation. Record the observed results and any unverified checks.

## References

- [Workflow declaration](evolving_loop.zoat)
- [ZOAT workflow catalog](https://github.com/enogrob/project-zoat/blob/main/catalogs/workflows.zoat)
- [ZOAT RAG catalog](https://github.com/enogrob/project-zoat/blob/main/catalogs/rags.zoat)
- [ZOAT Lang IOP guide](https://github.com/enogrob/project-zoat/blob/main/docs/zoat-lang-iop-guide.md)
- [ZOAT Visual Mermaid](https://github.com/enogrob/project-zoat/blob/main/.skills/zoat-visual-mermaid/SKILL.md)

## Status

Experimental proposal. Catalog integration, host execution and rendered Mermaid output remain unverified. The catalogs are unchanged by this proposal.

---

Crafted (c) 2026 by Zoatworks - **Turning Complexity into Understanding**
