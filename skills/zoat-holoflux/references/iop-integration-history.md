# ZOAT HOLOFLUX — IOP integration and experimental interface history

> Moved from `zoat-lang-iop/SKILL.md` on 2026-11-25 to keep the core IOP skill independent. These are experimental LLM-interpreted contracts, not implemented Ruby methods or runtime guarantees. The canonical `../holoflux.zoat` and current `../SKILL.md` take priority.

## Experimental HOLOFLUX evolution evaluation (2026-11-22)

When explaining ZOAT examples, show the proposed forms below as **candidate semantic messages**; they do not install a command, create a runtime, or change an order:

```ruby
understand :subject
inquire :understanding, with: :holoflux
evaluate :understanding, with: :evolution
evaluate :understanding, with: :evolution, from: :previous, to: :current
```

`evolution_quality` compares accessible prior/current understanding (`:improved`, `:unchanged`, `:regressed`, `:indeterminate`); `claim_support` separately judges evidence (`:supported`, `:mixed`, `:insufficient`). The implicit form must not invent a baseline; a missing one makes evolution indeterminate even when present claims are supported. Both forms should agree on identical supplied checkpoints and evidence. Preserve source-level support and unknowns, avoid mistaking more fluent text for progress, and do not attribute actual state mutation or verification to the expression.

The 2026-11-22 local HOLOFLUX 003 dual-axis report found 9/10 quality agreement, 6/10 support agreement, 5/10 joint agreement (Qwen3:4b, 10 calls); independent explanation review remains pending. Refer to [zoat-holoflux v1.10.0](../zoat-holoflux/SKILL.md) and its canonical `holoflux.zoat`. No Cosmic Cycles replacement or new agent interface is implied.



**Status:** Optional experimental guidance, not a ZOAT runtime, parser, native slash-command registration, mandatory skill, executable workflow, agent engine, or certification of a converted asset.



## Context and named-order HOLOFLUX inquiry — synchronized candidate contract (2026-11-21)

This section aligns the ZOAT language interface with `zoat-holoflux/holoflux.zoat` v1.9.1. It is a **proposed LLM-interpreted conversational contract**, not registered Ruby methods, a parser, a state store or a scheduler. Resolve the actual HOLOFLUX skill and its canonical `holoflux.zoat` before claiming that its meanings are loaded.

### Direct context evolution — no Implicated Order

Use `understand :subject` to establish or continue the active qualified context. Use `with :holoflux do ... end` to apply HOLOFLUX to that context without creating an Implicated Order:

```ruby
understand :ruby

with :holoflux do
  inquire :ruby
end
```

This is the normal form. HOLOFLUX selects and justifies **one** v1.9 path from the active intention, current understanding, available evidence and unresolved material gaps: `:understanding`, `:transformation`, `:experience`, or fallback `:complete`. Preserve supported meaning, provenance, unknowns, contradictions and corrections across interactions. A repeated call may produce a justified semantic delta or a justified no-change result; repetition alone is not evidence of evolution.

The scope applies HOLOFLUX semantics only to the contained `inquire` expressions. Keep the active intention and current qualified understanding available to the block, but keep `understand`, the post-inquiry `assess`, and any qualified `explicate` outside it. The scope does not globally rebind ZOAT, load a skill, access a source, execute Ruby, guarantee persistence or create `@ruby`. Without a contained `inquire`, it performs no investigation.

Every selected path begins semantically at inquiry `0 — Openmind`; renewed inquiry also returns to Openmind without erasing history. Ordinary answers need not expose a procedural trace. When the user requests conformance, diagnosis, comparison, audit or an explicit process trace, make Openmind and the rest of the actual coverage observable:

```ruby
conformance_trace do
  require 0, :openmind
  require :selected_path
  require :path_selection_rationale
  require :actual_inquiry_coverage
  require 22, :coherence
  require :sufficiency_assessment
  require :stop_or_renewal_reason
end
```

This is candidate reporting vocabulary, not a request for hidden chain-of-thought. Report semantic checkpoints, evidence and coverage only. An omitted Openmind entry in a required trace makes conformance **unverified**; it does not by itself prove that the semantic inquiry was omitted.

### Single-inquiry shorthand — tested experimental adapter

For exactly one direct-context inquiry, prefer the compact language adapter:

```ruby
inquire :ruby, with: :holoflux
```

Its meaning is limited to the one-inquiry block:

```ruby
with :holoflux do
  inquire :ruby
end
```

A 2026-11-22 matched conversational pilot observed the same HOLOFLUX activation, `:understanding` path, Openmind and Coherence checkpoints, inquiry coverage, semantic result, sufficiency and scope boundary in both forms. Keep the preceding `understand` and following `assess` and qualified `explicate` outside the shorthand. Retain the block for several inquiries or when explicit grouping improves diagnosis and teaching.

This is preliminary evidence from one matched pair, one fixed eBook sample and one active model context. It does not validate a parser, Ruby runtime, persistence, deterministic dispatch or cross-model repeatability. Do not treat direct-context `with: :holoflux` as a universal alias for named-order `using: :holoflux`.

### Explicit folding and unfolding — diagnostic override

Folding and unfolding are scopes inside `path: :complete`, not synonyms for `implicate` and `explicate`. Use an explicit scope only when the user requests a movement, experiment, diagnostic or teaching example:

```ruby
with :holoflux do
  inquire :ruby, path: :complete, scope: :folding
end

with :holoflux do
  inquire :ruby, path: :complete, scope: :unfolding
end
```

- `scope: :folding` gathers, differentiates and relates meaning around the active intention.
- `scope: :unfolding` exposes, develops and challenges qualified relations through evidence and interpretation.
- Record the explicit path/scope override and its rationale. Do not describe it as automatic path selection.
- A partial scope does not complete `path: :complete`, establish sufficiency or credit skipped inquiries. Preserve the accumulated context so a later interaction can continue from the supported state.
- When no explicit scope is requested, omit `path:` and `scope:` and let HOLOFLUX choose the justified path and movements.

### Named Implicated Order — optional continuity

Create a named order only when a stable address is needed for later inspection, comparison or continuation:

```ruby
understand :ruby
implicate :ruby                   # Constitute @ruby; do not run HOLOFLUX.

inquire @ruby, using: :holoflux  # Apply HOLOFLUX explicitly to the named order.

@ruby.show                        # Read-only qualified order snapshot.
```

The named-order form is explicit and does not use the direct-context block. A diagnostic override is `inquire @ruby, using: :holoflux, path: :complete, scope: :folding`. Order creation remains separate from HOLOFLUX inquiry.

### Read-only and focused adapters

```ruby
@ruby.holoflux                    # Inspect associated source/version; no inquiry.
@ruby.steps                       # Inspect the canonical 0..22 inquiry identities.
@ruby.step(:emergence)            # One source-derived inquiry on @ruby.
```

These are ZOAT Lang adapters derived from the available canonical source, not methods declared by `holoflux.zoat`. If the source is unavailable or its version is unknown, report that limit rather than reconstructing the catalog.

### Historical movement selectors

The former `@order.holoflux(:implicate)`, `@order.holoflux(:explicate)`, `@order.holoflux(:whole)` and `@order.holoflux(:complete)` forms are **historical compatibility proposals**. Do not present them as the current interface or silently execute them. Direct new work to `with :holoflux`; use `path: :complete, scope: :folding|:unfolding` only for an explicit diagnostic override.

**Authority and validation:** inquiry IDs, names, descriptions, path memberships, destination rules and renewal conditions come only from `zoat-holoflux/holoflux.zoat`. A 2026-11-21 matched interpretation experiment observed HOLOFLUX activation in 6/6 `with :holoflux` conditions and 0/6 controls, with the same substantive conclusion across arms. This supports scoped semantic dispatch under the tested source/model conditions; it is not proof of universal model compliance, persistence or runtime behavior. See the [experiment record](https://github.com/ezoatworks/zoat/blob/main/docs/iop/experiments/with-holoflux-scope-conformance-2026-11-21.md).

The one-line adapter evidence is recorded separately in the [2026-11-22 matched shorthand pilot](https://github.com/ezoatworks/zoat/blob/main/docs/iop/experiments/holoflux-one-line-shorthand-conformance-2026-11-22.md).

## Bounded sufficiency-driven repetition — candidate contract (2026-11-21)

Attach `until: :sufficient` to the inquiry inside the HOLOFLUX scope:

```ruby
with :holoflux do
  inquire :ebook, until: :sufficient
end
```

For an optional named order:

```ruby
inquire @ruby, using: :holoflux, until: :sufficient
```

This is an intention-relative semantic instruction, not a Ruby control loop or a promise of eventual sufficiency.

- Each pass starts from the current accumulated understanding, runs one justified v1.9 path, reaches coherence inquiry 22 and then performs a separate intention-relative assessment.
- If sufficient, stop. Final `explicate` is allowed only when an output is requested and the assessment supports it.
- If insufficient **and** a specific material investigable gap exists, preserve all evidence, corrections, rejections and checkpoints, renew from `:openmind`, and reconsider path selection.
- If no material progress, accessible evidence or authorized capability remains—or a safety, resource or user-review boundary is reached—stop insufficient with precise limits.
- Record pass count, selected path, inquiry coverage, evidence, per-pass deltas and termination reason. An unchanged understanding need not receive a new revision.
- Consolidation and durable saving remain separate, explicit and host-dependent.


