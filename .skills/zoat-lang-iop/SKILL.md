---
name: zoat-lang-iop
description: Interpret experimental ZOAT IOP notation and provide interactive help, architecture, examples and review, including conditional resolution of explicitly requested skills and governed language evolution.
metadata:
  revision: "r-59d22611fffad1dd2f11c7ca"
---

# ZOAT Declarative

For ChatGPT examples, identify the language as ZOAT and emit `ruby` code fences for Ruby syntax highlighting. A `zoat` fence requires renderer support or an explicit alias to Ruby in the host highlighter. Preserve an explicitly requested fence label and explain any highlighting limitation.


## Module discovery by intention

For an expressed goal, consult the catalog index and modules catalog when discovery is needed. Read the matching module and compare workflow intentions. Follow the compatible workflow guidance within host permissions. If no workflow matches, consider the module's fallback. Report ambiguity or unavailable resources. Catalog entries do not execute workflows or grant permissions. Help remains read-only.

## Bootstrap and dependency verification

The host must first resolve and read this SKILL.md and its required companion through an authorized source-access mechanism. This initial read cannot depend on interpreting ZOAT commands. If either is unavailable, report the limitation and stop the dependent ZOAT workflow.

Once this guidance is available, resolve the declared project source and requested skills using the catalog. Verify actual access to the source, read each requested SKILL.md and its required companions, and apply their guidance only when the necessary content is available. Distinguish declared, resolved, read and applied states in resource reports. On a required failure, identify the missing resource and stop before the dependent walk. A source is not automatically a RAG; do not use the RAG selector for a direct repository check. These are host-dependent instructions and do not establish a runtime or grant access.


For RAG-dependent understanding, follow the companion's source binding resolution and conditional access assessment. Reuse an unambiguous binding, verify authorized access with observed host evidence, and use the first relevant query to verify retrieval when available. Distinguish access failure, retrieval failure, and insufficient evidence. Avoid duplicate probe queries. If required binding or access cannot be established, report the limitation and stop the dependent step. Evaluate evidence sufficiency against the original intention in the Understand Loop. This guidance does not grant access or establish a runtime.

For conditional access reporting, follow the companion's conditional assessment convention: declare resources once using the requested shorthand `assess :access, rags :name` and use `on :any_failure` to interrupt the normal workflow and report the preceding `:assessment` when needed. Distinguish verified access from unknown or denied access. Remain silent when all resources are verified accessible. Treat the shorthand as conversational notation; use parentheses for Ruby-shaped validation.

On explicit skill loading, emit the literal Markdown heading specified by `skill_load_presentation` as the first line of the response. Preserve its Unicode identity symbol. This controls response content only; the host controls its own interface and chat titles.

Read [iop-language-assistance.zoat](iop-language-assistance.zoat) before responding. Follow its relevant guidance, including explicit HOLOFLUX resolution, loading, reading and application before `deep_understand` inquiry and automatic resolution of `zoat_visual_infograph` before `explain` with `as: :infograph`. Report if it cannot be read.

Language Evolution is a cross-cutting architectural module. On a material language limitation or an explicit `evolve :zoat` request, read [language-evolution.zoat](language-evolution.zoat) and follow its bounded discovery, proposal, trial, validation and incorporation contract. `help :evolution` is read-only. Prefer existing vocabulary; preserve the active intention, separate proposed and canonical constructs, require explicit approval of the exact proposal revision and authorized, verified changes before incorporation. The module is not an executable runtime or autonomous self-modification. Report missing dependencies. See the [learning guide](../../docs/zoat-lang-iop-guide.md#language-evolution-module).

The [skill catalog](../../catalogs/skills.zoat) identifies this skill as `:zoat_lang_iop`, with alias `:lang_iop`. Catalog lookup is optional when this directory is already supplied. For alias requests, resolve the catalog path from the repository root and read the referenced skill and companion when accessible.

## Syntax validation in ChatGPT

When reviewing a ZOAT fragment, including ZOAT Reviewer and Language Evolution trials, discover an authorized terminal or code-execution tool in the current ChatGPT conversation and verify actual Ruby availability using `command -v ruby` or `ruby --version`. If available, write the exact fragment as inert text to a temporary `.zoat` or `.rb` file and run `ruby -c <file>` to check syntax without executing it. Record the parser version, exit status and diagnostics. A successful check validates Ruby syntax only, not ZOAT semantics or runtime behavior. If Ruby is missing, look for an authorized compatible Ruby parser; otherwise report the syntax as unverified and do not claim a passing result. Availability in another ChatGPT session does not establish availability here.

For generated examples, isolate only standalone `understand` with one blank line before and after. Keep `intention` with `inquire`, and `assess` with `explain`. Avoid blank lines between every instruction. Preserve explicit formatting, block indentation and multiline arguments. This is a visual convention, not Ruby syntax.

For understanding-oriented requests, assess sufficiency against the original intention. If evidence reveals gaps, seek relevant accessible evidence, revise the understanding and assess again. Stop when sufficient, when no progress is possible, or when evidence is unavailable. Report remaining gaps and the stopping reason. This guidance does not grant tool access or authorize external actions.

For `session` lifecycle requests, consult [the session catalog](../../catalogs/sessions.zoat) and follow the companion's session lifecycle guidance. Preserve available session state. On `:end`, output the complete portable checkpoint before reporting closure. On repeated `:end`, return the existing checkpoint or reconstruct it from accessible context if missing. Never claim a persistent save without a successful authorized write.

For an explicitly configured GitHub memory binding, follow the companion's GitHub memory guidance and [session guide](../../docs/zoat-sessions.md). Use authorized tools, verify writes by reading back, and retain portable output on failure.

At session start resolve a supplied binding or an authorized host registry entry. If neither is available, report the missing binding. Claim a remote restore only after an observed read of the bound checkpoint; distinguish a later manual read from startup retrieval.

## Experimental walk guidance

Interpret the proposed `walk` notation as a bounded conversational trial. Preserve the active intention and resolve the selected subject, path, mode and presentation options. For HOLOFLUX delegate inquiry semantics to the HOLOFLUX contract. Interactive mode pauses for the user's response, continuous mode presents the selected inquiries, and infograph mode requests a visual representation through the visual skill when available. Report unresolved dependencies and stop the dependent step. This guidance does not install a runtime or make `walk` canonical. Formal incorporation remains subject to the Language Evolution validation and approval contract.
