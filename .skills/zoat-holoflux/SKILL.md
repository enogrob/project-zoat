---
name: zoat-holoflux
description: Interpret an active IOP intention through evidence-guided HOLOFLUX inquiry.
metadata:
  version: "1.12.0"
  status: "experimental"
---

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
