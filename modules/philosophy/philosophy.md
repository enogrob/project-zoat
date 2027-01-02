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

The workflow uses the `:calibre_library` profile through the `:calibre` collection. It discovers philosophers in the accessible book and retains source-grounded perspectives for the current conversation. It leaves invocation to a later request.

```ruby
follow :sophies_world_philosophers, catalog: "catalogs/workflows.zoat"
```

The result should list available philosophers, their chapter and passage references, and coverage limitations. If the book is inaccessible or ambiguous, request the missing binding or selection. Session perspectives are experimental and do not become permanent catalog entries.

### Invoke later

After discovery, use a name from the reported list.

```ruby
invoke :socrates, from: :sophies_world,
  ask: "What is your understanding of reality?"
```

### Test the definition

```ruby
workflow :sophies_world_philosophers do
  intention "Make philosophers from Sophie's World available for later invocation"

  require :source_binding, :authorized_access
  inquire :sophies_world, rag: :calibre

  discover :philosophers, from: :sophies_world
  define :discovered_philosophers,
    as: :simulated_perspectives, for: :current_session

  preserve :ideas, :source_uri, :chapter,
    :passage_reference, :interpretation_limits

  report :available_philosophers, :coverage, :unavailable_chapters
end
```
