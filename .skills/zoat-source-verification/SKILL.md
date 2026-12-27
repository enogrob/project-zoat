---
name: zoat-source-verification
description: >-
  Verify external source identity, accessibility, content, provenance, and execution
  evidence before accepting claims about repositories, branches, files, skills,
  code, artifacts, or tool actions. Distinguish discovery, inspection, application,
  execution, and acceptance; handle missing or inaccessible evidence honestly.
metadata:
  version: "0.1.0"
  status: "experimental"
---

# ZOAT Source Verification — Evidence Before Conclusion

## Purpose and scope

Apply this transversal protocol when a ZOAT order, skill, or engineering task
depends on external or versioned sources. Its purpose is to reduce avoidable
unsupported claims, especially false negatives such as reporting that a GitHub
file does not exist after one failed retrieval.

**This is guidance, not an executable verifier, runtime hook, tool permission,
or guarantee of correctness.** The host must actually load and apply this skill;
a `use_skill` declaration alone does not establish that it was applied.

Use proportionate effort: verify facts material to the next action or conclusion,
rather than making every routine response a lengthy audit.

## Evidence rules (mandatory when applicable)

1. **Resolve before concluding.** Determine the intended repository/owner,
   explicit ref (branch, tag, or commit), and exact relative path. Do not rewrite
   `main` to `master` or change the owner/path on intuition.
2. **Use authoritative access.** Prefer a connected repository API for the actual
   repository, then an authorized direct fetch or other credible source.
   Search snippets, prior chat, cached references, or filenames alone do not prove
   the current contents of a file.
3. **Distinguish outcomes.** A 404, permission denial, rate limit, network failure,
   tool failure, or missing connector is *not* sufficient proof that an item is
   absent. Record the response and what scope it actually tested.
4. **Inspect the relevant bytes or material.** Finding a file is not reading its
   contents; reading a header is not validating the full contract. Fetch enough
   of the actual revision to justify the claim.
5. **Check evidence at the claim boundary.** Distinguish declarations, inspected
   instructions, observed tool invocations/results, artifact verification,
   tests, acceptance, publication, and deployment.
6. **No invented receipts.** Never claim a tool ran, a skill was followed, a test
   passed, or a PR was merged without corresponding observed evidence.
7. **Preserve uncertainty.** When verification is blocked, make the uncertainty
   explicit and do not propose destructive or speculative configuration changes
   as if they were established fixes.
8. **Revalidate when material inputs change.** Previous evidence remains
   attributable to its recorded revision; it does not automatically establish
   the current state of a moving branch or updated artifact.

## Evidence status vocabulary

| Status | Meaning |
| --- | --- |
| `declared` | Referenced or requested, with no successful access established |
| `accessible` | Resolved and fetched from the selected source/ref |
| `inspected` | Relevant content actually read or examined |
| `applied` | Observable work used inspected guidance or data |
| `verified` | The specific claim/result passed a relevant check with evidence |
| `unverified` | Insufficient evidence to confirm or reject the claim |
| `inaccessible` | Access was blocked or failed; existence remains unresolved |
| `not_found` | Absence confirmed for the *specific checked owner/ref/path* |
| `failed` | A performed validation or execution failed |
| `not_attempted` | The step was not performed |

These statuses describe **different dimensions and transitions**, not a single
automatic success sequence. In particular, `accessible` does not imply
`inspected`, and `inspected` does not imply `applied` or `verified`.
Never infer repository-wide absence from `not_found` at a particular ref/path.

## GitHub verification procedure

When resolving `source :project_skills` with `ref: "main"` and
`path: "skills"`, for example:

1. Record the literal repository, `main` ref, and joined path such as
   `skills/zoat-lang/SKILL.md`. Resolve and inspect *that* target first.
2. Attempt a repository API fetch at the explicitly specified ref, noting the
   returned identity/URL and blob SHA or commit hash when exposed.
3. If a fetch fails, classify its failure. Check whether the repository/ref/path
   can be resolved independently, and investigate case, path, moved files,
   authorization, rate limits, or an alternative available access method.
   **Do not silently switch branches and present that as the original source.**
4. If a truly authoritative check confirms a missing target, report exactly
   `owner/repository@ref:path` as not found, not "the skill does not exist".
5. If the task requires following the skill, read its relevant full instructions
   and dependencies, subject to available access and authority boundaries.
6. For any proposed edit, compare the current actual file and revision before
   writing. After writing, refetch or inspect the actual diff/commit and report
   what changed.
7. If execution or runtime integration is claimed, test that behavior separately.
   File presence, syntax, and declarative references do not prove execution.

For non-GitHub sources, retain the same distinctions: identity, selection,
retrieval, inspection, actual action, outcome, and evidence.

## Evidence record (lightweight, optional format)

Record these fields when useful; they are reviewer metadata **not ZOAT grammar**:

```yaml
claim: "The skill exists at the selected ref and path"
source:
  repository: "enogrob/project-skills"
  ref: "main"
  path: "skills/zoat-lang/SKILL.md"
observation:
  operation: "repository file fetch"
  result: "success"
  revision: "<actual blob sha if available>"
assessment:
  status: "accessible"
  limits: "Content may not yet have been fully inspected or applied"
```

For an execution claim, supplement with exact tool/action, actual observed
receipt or error, tested revision, relevant artifacts, acceptance check, and
explicit limitations. Avoid storing secrets, access tokens, or unrelated private
data in evidence records.

## Judgment and failure handling

- **Supported:** accept only the bounded claim whose evidence was inspected.
- **Contradicted:** identify the conflicting observation and correct the claim.
- **Unresolved:** use `unverified` or `inaccessible` and disclose what was
  actually attempted.
- **Failure:** report failed execution/tests as `failed`, and explain any
  partial or unattempted work separately.
- **Correction:** when new evidence overturns an earlier statement, explicitly
  correct it and distinguish the old erroneous inference from the new observation.

Do not turn every uncertainty into an endless retry; use the best supported
partial answer when access remains blocked. Perform only actions allowed by the
current user instruction, available tools, and repository permissions. This
skill does **not** authorize writes, PR creation, merging, release, publication,
or accessing unrelated information.

## Integration with IOP, ZOAT, and Cosmic Cycles

- **Intention:** identify the claim, target and material acceptance criterion.
- **Implicate / understanding:** inspect relevant source/context, record provenance,
  contradictions and remaining unknowns.
- **Explicate / realization:** do the explicitly authorized work with the host,
  and capture actual outcomes rather than inferred successes.
- **Judgment:** test whether each conclusion is supported by appropriate evidence.
- **Coherence / continuation:** retain valid findings and source revisions; revisit
  dependent conclusions after materially changed evidence.

This skill supplements rather than replaces `zoat-lang`,
`zoat-cosmic-cycles`, or specialist visual skills. It does not introduce new
ZOAT parser keywords. A host or orchestrator may choose to load it by default,
but that automatic load is not established merely by this document.

## Acceptance scenarios

| Scenario | Expected judgment |
| --- | --- |
| `main` file fetch succeeds and relevant text read | `inspected` for that ref/path; not automatically `applied` |
| Fetch fails with 404, but later exact API fetch succeeds | Correct previous assumption; `accessible` or `inspected` |
| Fetch returns 403 or network error | `inaccessible`; no absence claim |
| Exact ref/path confirmed absent | `not_found` only for that scoped target |
| `use_skill` appears in an order, without host receipt | `declared`; execution `unverified` |
| Skill file loads, but no test of output | `inspected` or `applied` as observed; result `unverified` |
| Test actually fails | `failed`; preserve failure evidence |
| Commit succeeds but no refetch occurs | Edit receipt exists; post-write content not independently checked |

**Core principle:** evidence before conclusion; explicit uncertainty before
assumption; observed realization before claims of execution.
