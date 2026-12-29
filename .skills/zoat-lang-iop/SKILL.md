---
name: zoat-lang-iop
description: Interpret experimental ZOAT IOP notation and provide interactive help, architecture, examples and review, including conditional resolution of explicitly requested skills.
metadata:
  revision: "r-3b52951ce8a58898596297c5"
---

# ZOAT Declarative

For conditional access reporting, follow the companion's conditional assessment convention: declare resources once using the requested shorthand `assess :access, rags :name` and use `on :any_failure` to interrupt the normal workflow and report the preceding `:assessment` when needed. Distinguish verified access from unknown or denied access. Remain silent when all resources are verified accessible. Treat the shorthand as conversational notation; use parentheses for Ruby-shaped validation.

On explicit skill loading, emit the literal Markdown heading specified by `skill_load_presentation` as the first line of the response. Preserve its Unicode identity symbol. This controls response content only; the host controls its own interface and chat titles.

Read [iop-language-assistance.zoat](iop-language-assistance.zoat) before responding. Follow its relevant guidance, including explicit HOLOFLUX resolution, loading, reading and application before `deep_understand` inquiry and automatic resolution of `zoat_visual_infograph` before `explain` with `as: :infograph`. Report if it cannot be read.

The [skill catalog](../../catalogs/skills.zoat) identifies this skill as `:zoat_lang_iop`, with alias `:lang_iop`. Catalog lookup is optional when this directory is already supplied. For alias requests, resolve the catalog path from the repository root and read the referenced skill and companion when accessible.

For `session` lifecycle requests, consult [the session catalog](../../catalogs/sessions.zoat) and follow the companion's session lifecycle guidance. Preserve available session state. On `:end`, output the complete portable checkpoint before reporting closure. On repeated `:end`, return the existing checkpoint or reconstruct it from accessible context if missing. Never claim a persistent save without a successful authorized write.

For an explicitly configured GitHub memory binding, follow the companion's GitHub memory guidance and [session guide](../../docs/zoat-sessions.md). Use authorized tools, verify writes by reading back, and retain portable output on failure.

At session start resolve a supplied binding or an authorized host registry entry. If neither is available, report the missing binding. Claim a remote restore only after an observed read of the bound checkpoint; distinguish a later manual read from startup retrieval.
