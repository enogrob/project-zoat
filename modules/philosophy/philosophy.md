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

## Make philosophers from Sophie’s World available

The experimental `:sophies_world_philosophers` workflow resolves `:calibre_library` through the `:calibre` collection and its authorized binding. It discovers philosophers and makes source-grounded perspectives available for later requests in the current conversation. It does not invoke them automatically.

```ruby
intention "Make philosophers from Sophie's World available"

follow :sophies_world_philosophers, catalog: "catalogs/workflows.zoat"
```

Check the reported edition, coverage and passage references. With partial access, only perspectives supported by accessible passages are available. Missing chapters or unresolved sources remain visible. Session perspectives do not become permanent catalog entries.

### Invoke a discovered perspective later

After discovery, request a philosopher by name when needed. This is experimental conversational notation.

```ruby
invoke :socrates, from: :sophies_world,
  ask: "What is your understanding of reality?"
```

Use a name actually reported by discovery. Distinguish the book's portrayal from other interpretations, and preserve chapter references.

### Test the discovery workflow

Paste the definition below into ZOAT Interactive with access to the bound Calibre collection. Request the workflow above to begin discovery. The expected result is a list of available perspectives and coverage, with no philosopher invoked yet.

```ruby
workflow :sophies_world_philosophers do
  intention "Make philosophers from Sophie's World available for later invocation"

  require :source_binding, :authorized_access
  resolve :calibre_library, from: :calibre
  inquire :sophies_world, rag: :calibre
  request :book_selection, from: :user, on: :ambiguous_match
  inquire :full_text, from: :sophies_world, when: :book_identified

  discover :philosophers, from: :sophies_world,
    scope: :complete_book, when: :complete_text_available
  discover :philosophers, from: :sophies_world,
    scope: :accessible_passages, when: :partial_text_available

  define :discovered_philosophers,
    as: :simulated_perspectives, for: :current_session,
    when: :philosophers_discovered

  retain :discovered_philosophers, for: :later_dialogue,
    when: :philosophers_discovered

  preserve :source_uri, :edition, :chapter, :passage_reference
  report :available_philosophers, :coverage, :unavailable_chapters,
    :unresolved_perspectives
  prohibit :automatic_invocation, :invented_quotations,
    :unsupported_attribution, :unverified_completeness
end
```

The host must provide authorized access to the ebook. Retention is limited to accessible conversation context unless a separate authorized persistence mechanism is available.
