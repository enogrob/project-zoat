# ZOAT documentation

Write documentation in English and follow the [documentation instructions](AGENTS.md)
when editing. The visual guidance uses the canonical skill identifiers
`:zoat_visual_mermaid`, `:zoat_visual_text` and `:zoat_visual_rich`.

## Language specification

Use the [ZOAT Language Specification](zoat-language-specification.md) to locate the owning definitions and maintenance rules for Core IOP, the AI domain and host realization. Update it when layer responsibilities or construct contracts change.

## Visual conventions

Use Mermaid for relationships and processes. The default request is

```ruby
apply_skill :zoat_visual_mermaid,
  visual_profile: :conversational,
  with: :emoticons,
  font_size: 13
```

The Mermaid skill also describes the font as `font: 13`. Set the actual
Mermaid initialization to `13px` when the renderer supports it. Use meaningful
symbols with readable text labels. Rendering depends on the host.

Use `:zoat_visual_text` for definitions, evidence and uncertainty. Use
`:zoat_visual_rich` for comparisons and alternate views when useful. Prefer
ordinary Markdown tables and headings as the accessible fallback.

## Maintenance

Check [the module catalog](../catalogs/modules.zoat) and the linked definition
files when updating descriptions. Run the [regression suite](../modules/catalogs/tests/README.md).
English prose and visual meaning also require editorial review.

Refresh the generated catalog inventory after changing an index or its
definitions with `python3 modules/catalogs/update_visual_inventory.py`.
Use `--check` to verify it without modifying files. The regression suite
checks the generated inventory and Mermaid font settings.
