# Philosophy inquiry

Crafted (c) 2027 by Zoatworks - Turning Complexity into Understanding

[Shared philosophy definitions](philosophy.zoat) provide reusable perspectives for Socrates, Plato and Aristotle. These profiles guide a conversational interpretation of accessible texts. They do not simulate historical testimony or launch independent agents.

## Sources

| Profile | Source | Scope |
| --- | --- | --- |
| `:socrates` | [Plato, Apology](https://classics.mit.edu/Plato/apology.html) | Socrates as portrayed by Plato |
| `:plato` | [Plato, The Republic](https://classics.mit.edu/Plato/republic.html) | Concepts and arguments in the dialogue |
| `:aristotle` | [Aristotle, Metaphysics](https://classics.mit.edu/Aristotle/metaphysics.html) | Being, causes and principles |

These are Internet Classics Archive editions. Identify the consulted passage and edition when available. Distinguish a dialogue character's claims from the author's position. Report inaccessible passages and label any inference.

## Invoke perspectives

Resolve the [agent catalog](../../catalogs/agents.zoat) and [source catalog](../../catalogs/sources.zoat), then read the definitions and relevant passages when accessible.

```ruby
intention "Explore the nature of reality"

invoke :socrates, ask: "What can we know about reality?"
invoke :plato, ask: "What is the relationship between appearance and reality?"
invoke :aristotle, ask: "What does it mean for something to exist?"

compare :selected_perspectives, on: :reality

understand :reality

assess :understanding, for: :sufficiency
explain :understanding
```

Compare the available evidence and preserve differences. Generated dialogue is an interpretation. Do not attribute invented quotations to a philosopher. Source declarations do not establish access.

## Discover philosophers in Sophie’s World

The experimental `:sophies_world_philosophers` workflow resolves the `:calibre_library` profile through the `:calibre` collection and its authorized source binding. It identifies the book, then discovers philosophers in the available text. Select an edition if the match is ambiguous.

```ruby
intention "Explore all philosophers in Sophie's World"

follow :sophies_world_philosophers, catalog: "catalogs/workflows.zoat"
```

The workflow uses complete-book discovery when the entire text is accessible. With partial access it reports coverage and limits discovery to available passages. Collective invocation is experimental conversational notation. Each perspective must distinguish the book's portrayal from any additional interpretation and preserve chapter references. No independent agent execution or full-text access is implied.

### Test the expanded workflow

Paste the following into ZOAT Interactive with access to the bound Calibre collection. It describes the same workflow as the definition.

```ruby
workflow :sophies_world_philosophers do
  intention "Discover and explore the philosophers in Sophie's World"

  require :source_binding, :authorized_access
  resolve :calibre_library, from: :calibre
  inquire :sophies_world, rag: :calibre
  request :book_selection, from: :user, on: :ambiguous_match
  inquire :full_text, from: :sophies_world, when: :book_identified

  discover :philosophers, from: :sophies_world,
    scope: :complete_book, when: :complete_text_available
  discover :philosophers, from: :sophies_world,
    scope: :accessible_passages, when: :partial_text_available

  invoke :philosophers, from: :sophies_world,
    ask: "What is your understanding of reality?",
    when: :philosophers_discovered

  compare :philosophical_perspectives, when: :multiple_perspectives
  understand :reality, when: :philosophers_discovered
  assess :understanding, for: :sufficiency, when: :philosophers_discovered
  explain :understanding, when: :philosophers_discovered

  preserve :source_uri, :edition, :chapter, :passage_reference
  report :coverage, :unavailable_chapters, :unresolved_perspectives
  prohibit :invented_quotations, :unsupported_attribution, :unverified_completeness
end
```

Check the reported edition, chapter coverage and passage references. If access is partial, the result should identify missing coverage and avoid claiming every philosopher was found. If the book cannot be identified or accessed, report the limitation and request the needed selection or binding.
