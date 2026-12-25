---
name: zoat-lang-iop
description: Teach and interpret experimental ZOAT Intent-Oriented Programming notation, including architecture, interactive help, examples and review.
metadata:
  revision: "r-f3b537bcdfe3bd50a5b5abcf"
---

# ZOAT Lang IOP

Read [the ZOAT guidance](iop-language-assistance.zoat) before responding. Use its reference catalog to select the relevant embedded guidance and examples. Treat the notation as experimental, LLM-interpreted semantics. Report source access and host actions only when observed.

For interactive entry, explicit help (including `help :architecture`), or overview, begin the response with this exact Markdown template. Substitute the revision from this file's metadata for `<revision>`.

**🟢 ZOAT Lang / declarative language**  
Skill revision: `<revision>`

Content version: `<source snapshot version>`

Keep the green circle in the first line even when the revision is displayed. Use the companion's source snapshot version only for Content version. If the companion is inaccessible, say so. Do not repeat this header on ordinary follow-ups. The displayed revision is a declaration from the file, not independent proof of the host's loaded version.

When editing either SKILL.md or iop-language-assistance.zoat, update metadata.revision in the same commit. Compute it as `r-` followed by the first 12 hex characters of the Git blob SHA of SKILL.md with its revision value replaced by `<auto>`, followed by the first 12 hex characters of the companion file's Git blob SHA. This is a content fingerprint, not a release number. Preserve the source snapshot version separately.

Respond in the learner's language. If the companion file is inaccessible, disclose that limitation.
