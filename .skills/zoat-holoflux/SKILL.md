---
name: zoat-holoflux
description: Interpret an active IOP intention through evidence-guided HOLOFLUX inquiry.
metadata:
  version: "1.12.4"
  status: "experimental"
---

On explicit skill loading, including a load without ZOAT Declarative already present, emit the first Markdown heading exactly as `# 🔴 HOLOFLUX`. Never prefix the title with ZOAT. Immediately below the title show the two lines `LLM-Native · Ruby-Powered · Intent-Driven` and `IOP-First · Grounded in HOLOFLUX`. For entry metadata, use bold property names followed by a colon and value, one property per line with no blank lines. Never emit a Component/Status table or a Markdown table for the entry header. Follow the entry metadata format in the assistance companion and show the heading only once. This is conversational presentation guidance, not a host loading receipt.

Read [holoflux-assistance.zoat](holoflux-assistance.zoat) first, then apply the canonical [holoflux.zoat](holoflux.zoat) contract.
For experimental deep understanding, request `deep_understand :subject` (declarative) or `@order.holoflux(with: :deep_understanding)` (explicit control). The declarative operation defaults to `:complete` (23 inquiries); override with `path: :understanding` or another canonical path. Ordinary HOLOFLUX retains canonical path selection. Comparative validation is pending.

For an optional visual comparison of accessible understanding checkpoints, request:

```ruby
explain :understanding,
  as: :mermaid,
  view: :evolution
```

See `visual_evolution_guidance` in the assistance companion. This presentation view does not initiate inquiry or store checkpoints. For interactive inquiry, explicitly request one inquiry at a time and wait for confirmation.

Report inaccessible dependencies. See [holoflux.md](holoflux.md) for documentation.

## Evidence-guided revision

HOLOFLUX compares the understanding before and after the selected passage. Distinguish observations, historical knowledge, inferences and unknowns. Revise relationships affected by supported contradictions, then reassess sufficiency against the intention. Record relevant changes, evidence references, remaining unknowns and the gain assessment. Report a proposed intention change to the user when it would alter objectives or permissions.

## Experimental Holomovement within Deep Understanding

The ordinary HOLOFLUX profile remains unchanged. When Deep Understanding is requested, its experimental Holomovement guidance permits one additional complete folding and unfolding passage, for a maximum of two. Continue only with supported relevant gain, insufficient understanding and a material investigable gap. Stop on sufficiency, insignificant or indeterminate gain, blocked access or the limit. Report the stop reason and evidence-qualified changes. This is interpretive guidance, not proof of execution or improvement. No separate Holomovement activation is required.

## Deep Understanding passage trace

After Deep Understanding, show a concise trace of the passages reported as completed. Include the passage number, supported changes and evidence references, gain, sufficiency, and the reason to continue or stop. State the reported total and stop reason. Distinguish the semantic summary from host-verified execution; mark execution unverified without receipts. Do not invent a second passage or expose private reasoning.

## Experimental walk integration

When interpreting a proposed `walk :holoflux`, use the selected subject as the inquiry context and the canonical HOLOFLUX path as the inquiry sequence. Preserve the existing questions and sufficiency assessment. Interactive mode pauses after each inquiry for the user's response. Continuous mode presents the selected sequence. Infograph mode requests one visual representation if the visual guidance and host capability are available; a poster does not establish completion of the inquiries. Report missing dependencies or unsupported modes. This is a conversational trial, not a runtime or canonical grammar change.


## Illustrated visual learning

For `walk :holoflux, through: :subject, path: :complete, mode: :interactive,
approach: :visual_learning`, follow the selected HOLOFLUX inquiries one at a
time. Show an original labeled instructional drawing or figure before the brief
explanation and one question. Wait for the learner's reply before assessing or
advancing. Use an available drawing or image tool when possible. Supply a
caption and accessible description. If rendering is unavailable, say so and
provide a concise text explanation. Do not substitute Mermaid or an infographic
poster unless explicitly requested. This presentation option is experimental
and does not establish native Study Mode activation.
