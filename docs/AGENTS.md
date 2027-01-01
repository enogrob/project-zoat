# Documentation instructions

Write documentation in English. Preserve code identifiers, quotations, URLs and
proper names in their original form. Review changed prose and diagrams for
clarity, accuracy and consistent terminology.

For every documentation update, read the relevant visual guidance under
`.skills/` and apply it to the content being changed.

- Use `:zoat_visual_mermaid` for relationships, processes and states with
  `visual_profile: :conversational, with: :emoticons, font_size: 13`.
  Use meaningful concept symbols and preserve exact identifiers. Set
  `themeVariables.fontSize` to `13px` in each Mermaid block when supported.
- Use `:zoat_visual_text` for concise definitions, evidence, uncertainty,
  warnings and takeaways where they improve the reading flow.
- Use `:zoat_visual_rich` for accessible comparison tables, cards or alternate
  views where they clarify the content. Keep a readable Markdown fallback.
- Preserve source attribution and distinguish observed evidence from claims.
  Avoid unnecessary visual decoration. Report rendering checks that could not
  be performed.
- Check catalog references against the declarations under `modules/`.
  Catalogs index definitions. Private bindings and execution require host access.

See [the documentation guide](README.md) and run
`python3 modules/catalogs/tests/run_all.py` after changes.
