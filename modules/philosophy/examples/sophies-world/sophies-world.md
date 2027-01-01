# Interactive reading of Sophie's World

Crafted (c) 2027 by Zoatworks - Turning Complexity into Understanding

## Files

[sophies-world.zoat](sophies-world.zoat) contains the example input.

## Example input

The copyable view below is synchronized from the ZOAT file.

<!-- zoat-example:start -->

```ruby
# Interactive reading example for Sophie's World.
# Crafted (c) 2027 by Zoatworks - Turning Complexity into Understanding

# Source: https://github.com/enogrob/blog-source/blob/main/_posts/2026-12-21-zoat-beyond-context-engineering.md (Copy 6B)
# Example input; declarations are scoped to this example.
  intention "Experience Sophie’s World as an interactive philosophical journey"

  source :ebook,
    title: "O Mundo de Sofia",
    author: "Jostein Gaarder",
    binding: :authorized_reader_copy,
    language: :pt_BR

  apply_skill :zoat_philosophical_journey,
    to: :current_intention

  journey :ebook do
    start_at "O Jardim do Éden"
    preserve :narrative_order
    interact :characters, mode: :on_demand
    explore :philosophical_questions, approach: :socratic
    preserve :narrative_immersion
    avoid :spoilers
    pace :adaptive
    language :en_US
  end

  start :journey
```

<!-- zoat-example:end -->

## Prerequisites

Use an authorized Portuguese edition and start at the opening chapter.

## Test in a ZOAT host

1. Load the [ZOAT language guidance](../../../../.skills/zoat-lang-iop/SKILL.md) and any required domain skills.
2. Provide the inputs above, then open or paste the example file into the host. Ask it to interpret the intention and report missing capabilities.
3. Check the result against the acceptance criterion below. Record actual evidence and any limitations.

## Acceptance criterion

The guide asks one question in English, waits for the reader and preserves the reading position.

## Skill

[skill.zoat](skill.zoat) contains the reusable journey behavior. The [host guidance](../../../../.skills/zoat-philosophical-journey/SKILL.md) points to this definition.

## Original example

[Blog post](https://github.com/enogrob/blog-source/blob/main/_posts/2026-12-21-zoat-beyond-context-engineering.md)

The ZOAT file is an experimental host input. Ruby syntax checking alone does not verify host execution.
