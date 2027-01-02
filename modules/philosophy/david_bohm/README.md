# David Bohm

Crafted (c) 2027 by Zoatworks - Turning Complexity into Understanding

[Domain definition](david_bohm.zoat)

The workflow requests authorized source material from the user. No David Bohm collection is registered.

Run the structural contracts from the repository root with `python3 -m unittest discover -s modules/philosophy/tests`. Source access and workflow execution require a capable host.

## Workflow

The workflow requests authorized source material from the user, examines relevant passages and distinguishes interpretation from uncertainty. Preserve the source title, URI, page reference and section when available. No private source binding is assumed.

```ruby
workflow :philosophy_david_bohm do
  intention "Explore David Bohm's ideas"

  request :authorized_bohm_sources,
    from: :user, on: :sources_unavailable

  require :authorized_bohm_sources

  inquire :relevant_passages, from: :authorized_bohm_sources

  understand :ideas, :relationships

  assess :understanding, for: :sufficiency
  explain :understanding

  preserve :source_uri, :title, :page_reference, :section
  report :interpretations, :uncertainty
end
```
