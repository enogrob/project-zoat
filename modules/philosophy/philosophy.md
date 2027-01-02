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

## Make philosophers from Sophie’s World

The [source catalog](../../catalogs/sources.zoat) resolves `:sophies_world` to the [local ebook definition](../ebooks/local_library/local_library.zoat). The [philosophy module](philosophy.zoat) uses that source for discovery. Its local PDF requires an authorized binding. For the Calibre route, resolve the `:calibre` collection using the host's configured access. The publisher link identifies the book and does not provide the full text.

## Discover and invoke interactively

```ruby
understand :sophies_world

inquire :philosophers

explain :understanding, as: :agents_philosophers
```

The proposed `explain` collection binding names the source-grounded perspectives for the current conversation. Preserve the ideas, source URI, chapter, passage reference and interpretation limits for each perspective. Report incomplete coverage. The binding is experimental and depends on the host's interpretation.

```ruby
invoke :agents_philosophers, ask: "What is reality?"
```

Invoke only when requested. Label responses as interpretations and avoid invented quotations. A conversational collection does not launch independent agents or guarantee persistence across chats.

## Reusable workflow

```ruby
run :sophies_world_philosophers
```

The workflow requests the same discovery using `:calibre`. If the source cannot be read or identified unambiguously, request an authorized binding. Report available perspectives and coverage before invocation.

```ruby
agents
```

This lists the current conversation's available perspectives when the host supports the collection binding. The reusable definition is indexed in the [workflow catalog](../../catalogs/workflows.zoat). The earlier `follow` spelling may be used by hosts that support it.
