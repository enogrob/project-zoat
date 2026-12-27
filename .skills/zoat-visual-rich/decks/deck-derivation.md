# Deck derivation by semantic analogy — experimental

A selected **source deck** (e.g. the canonical 23-card AI COSMOS, `deck-cosmic-cycles`) gives structural slots and optional relation/path patterns. A selected **subject** supplies the actual meaning. Neither source guarantees a one-to-one fit; compare and challenge mappings, leave slots unresolved where unsupported, and preserve provenance and limits.

- `implicate`: understand the subject **before** mapping it to arcana; assess candidate correspondences and mismatches, contradictions and uncertainty.
- `explicate`: explain and optionally illustrate a new named deck with an editorial mapping rationale for each unit, without falsely attributing the mapping to the subject's author.
- In `deck-cosmic-cycles` / AI COSMOS, **22 is an actual Coherence card**, with symbolic return 22→0. `deck-egyptian` also has an actual card 22 but with distinct content. The Krishnamurti and Bohm proposals instead use 0–21 plus a separate symbolic return event 22.
- Support selective `focus` on one unit; a 7-unit subject such as the hermetic principles need not become 22 cards.
- `zoat-visual-rich` registers source and derived semantic decks, stable IDs and card asset status. `zoat-visual-infograph` produces original compositions. Check individual asset existence and quality independently.

## Output format versus artifact kind

Prefer `as: :zoat, kind: :deck` for generating a new reusable `.zoat` deck. `as: :infograph` requests a visual output and needs `zoat-visual-infograph`; `as: :markdown` requests prose. These properties are **proposed authoring conventions**, not yet validated ZOAT parser clauses. An order requesting only a semantic deck does not need the infographic skill.

The newly registered [consciousness deck](deck-consciousness/deck.zoat) illustrates actual `0..22` mapping to AI COSMOS with explicit subject limits and return `22→0`. Its namespaced manifest is [here](deck-consciousness/manifest.json). That semantic mapping has been created and registered but not reviewed against a primary consciousness corpus, and no cards have been generated as images.

## Illustrative ZOAT order (not adopted grammar)

```ruby
workspace :derived_deck_inquiry do
  use_skill :"zoat-cosmic-cycles"
  use_skill :"zoat-visual-rich"

  scope "understand-subject-through-an-archetypal-map" do
    source :template, deck: :"deck-cosmic-cycles"
    source :subject, kind: :chosen_article_or_book, status: :selected

    intention do
      purpose "Examine a subject against an archetypal model; produce a defensible new deck."
    end

    implicate do
      understand :subject
      understand :template_relationships
      examine :candidate_correspondences, :mismatches
      preserve :sources, :mapping_rationale, :limits, :unknowns
    end

    explicate do
      explain :understanding,
        as: :zoat,
        kind: :deck,
        based_on: :"deck-cosmic-cycles",
        correspondence: :editorial_analogy,
        output: "decks/derived-subject/deck.zoat"
    end
  end
end
```

This declaration is not a parser/runtime or a promise of automatically successful mapping. Its output path is an *illustrative target*, not an existing file.
