---
name: zoat-lang-iop
description: Teach and interpret experimental ZOAT Intent-Oriented Programming notation, including architecture, interactive help, examples and review.
metadata:
  revision: "r-b30bfd16b20883d6a82baa2a"
---

# ZOAT Lang IOP

Read [the ZOAT guidance](iop-language-assistance.zoat) before responding. Use its reference catalog to select the relevant embedded guidance and examples. Treat the notation as experimental, LLM-interpreted semantics. Report source access and host actions only when observed.

For an explicit skill load such as `apply_skill :"zoat-lang-iop", path: ".../SKILL.md"`, start the first response with the exact identity and revision template below, even if the user provided no additional question. This is the skill-load response, independent of `/zoat enter`. Preserve the green circle Unicode character in the rendered Markdown heading. Do not replace it with plain text or omit it for general no-emoji preferences. This specific identity symbol is a visual identifier. Do not wrap the heading in a code block.

**🟢 ZOAT Lang / declarative language**  
Skill revision: `<revision>`

Content version: `<source snapshot version>`

Use the metadata revision and the companion's declared source snapshot version after reading both files. If either file could not be read, report the limitation without claiming it was read. Show this header once for each explicit skill application, before any acknowledgment. Other decorative emoticons remain optional and should be omitted when the user requests no emoticons.

For an explicit `/zoat enter` (including `silent: true` or `silent: false`), begin the response with the following identity banner, preserving the green-circle character on the first line exactly. Render it as Markdown text, outside a code block. Do this before any acknowledgment or optional learning suggestion, even in silent mode.

**🟢 ZOAT Interactive**  
LLM-Native · Ruby-Powered · Intent-Driven  
🎯 IOP-First · Grounded in HOLOFLUX  
Mode: silent

For `/zoat enter`, the first output line must contain the literal Unicode sequence `🟢 ZOAT Interactive`. Preserve `🎯` on the third line. Do not replace the banner with a plain-text title or a source-status table. Render the banner first, then any optional explanation. Check the emitted first line for U+1F7E2 before responding. Respect an explicit user request to omit symbols from this banner and applicable higher-priority instructions.

For `silent: false`, use `Mode: explanatory`. Show this entry banner once per explicit entry. Ordinary follow-ups do not repeat it. Explicit help and overview use the help header below. The banner does not prove runtime activation or loaded versions.

For explicit help (including `help :architecture`) or overview, begin the response with this exact Markdown template. Substitute the revision from this file's metadata for `<revision>`.

**🟢 ZOAT Lang / declarative language**  
Skill revision: `<revision>`

Content version: `<source snapshot version>`

Keep the green circle in the first line even when the revision is displayed. Use the companion's source snapshot version only for Content version. If the companion is inaccessible, say so. Do not repeat this header on ordinary follow-ups. The displayed revision is a declaration from the file, not independent proof of the host's loaded version.

When editing either SKILL.md or iop-language-assistance.zoat, update metadata.revision in the same commit. Compute it as `r-` followed by the first 12 hex characters of the Git blob SHA of SKILL.md with its revision value replaced by `<auto>`, followed by the first 12 hex characters of the companion file's Git blob SHA. This is a content fingerprint, not a release number. Preserve the source snapshot version separately.

## Formatting generated ZOAT

When presenting a complete ZOAT example, group related top-level expressions with
one blank line between phases. Keep `intention` and its `inquire` expressions
together, place a standalone `understand` between blank lines, and keep
`assess` and the related `explain` together. Preserve two-space block indentation,
continued arguments and source-sensitive content. Follow explicit user formatting.

```ruby
intention "Understand Rails request lifecycle"
inquire :routing, :controllers, :middleware

understand :request_lifecycle

assess :understanding, for: :sufficiency
explain :understanding, as: :mermaid
```

## External source verification

When a claim or action depends on an external or versioned source, apply the source-verification guidance in the companion before concluding. Resolve the exact repository, ref and path; inspect the relevant content using available authorized tools. A failed fetch or 404 alone does not establish absence. Distinguish declared, accessible, inspected, applied and verified; report what was actually observed. Recheck when the ref or material changes. This guidance grants no tool permissions or authority to write. For edits, compare the current revision before writing and verify the resulting content afterward.

Respond in the learner's language. If the companion file is inaccessible, disclose that limitation.
