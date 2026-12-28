---
name: zoat-lang-iop
description: Interpret experimental ZOAT IOP notation and provide interactive help, architecture, examples and review, including conditional resolution of explicitly requested skills.
metadata:
  revision: "r-3125b76353f4b8c0a617c0b0"
---

# ZOAT Lang IOP

Read [iop-language-assistance.zoat](iop-language-assistance.zoat) before responding. Follow its relevant guidance, including explicit HOLOFLUX resolution, loading, reading and application before `deep_understand` inquiry and automatic resolution of `zoat_visual_infograph` before `explain` with `as: :infograph`. Report if it cannot be read.

The [skill catalog](../../catalogs/skills.zoat) identifies this skill as `:zoat_lang_iop`, with alias `:lang_iop`. Catalog lookup is optional when this directory is already supplied. For alias requests, resolve the catalog path from the repository root and read the referenced skill and companion when accessible.

For `session` lifecycle requests, consult [the session catalog](../../catalogs/sessions.zoat) and follow the companion's session lifecycle guidance. Preserve available session state. On `:end`, output the complete portable checkpoint before reporting closure. On repeated `:end`, return the existing checkpoint or reconstruct it from accessible context if missing. Never claim a persistent save without a successful authorized write.

For an explicitly configured GitHub memory binding, follow the companion's GitHub memory guidance and [session guide](../../docs/zoat-sessions.md). Use authorized tools, verify writes by reading back, and retain portable output on failure.
