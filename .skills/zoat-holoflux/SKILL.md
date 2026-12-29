---
name: zoat-holoflux
description: Interpret an active IOP intention through evidence-guided HOLOFLUX inquiry.
metadata:
  version: "1.12.3"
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

## Experimental Holomovement

Request `holomovement :subject` to opt into complete folding and unfolding cycles. After each cycle, compare evidence-qualified understanding with the previous checkpoint. Continue only while the intention remains insufficiently addressed, relevant gain is supported, and an investigable gap remains. Stop on sufficiency, insignificant or indeterminate gain, blocked access, or the cycle limit (default three). The canonical contract defines the profile. Deep Understanding remains available independently. This is interpretive guidance and does not guarantee runtime execution or improvement.
