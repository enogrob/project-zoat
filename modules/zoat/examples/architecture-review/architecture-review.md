# Represent an architecture review prompt

Crafted (c) 2027 by Zoatworks - Turning Complexity into Understanding

## Files

[architecture-review.zoat](architecture-review.zoat) contains the example input.

## Example input

The copyable view below is synchronized from the ZOAT file.

<!-- zoat-example:start -->

```ruby
# Translate an architecture review prompt into ZOAT.
# Crafted (c) 2027 by Zoatworks - Turning Complexity into Understanding

# Source: https://github.com/enogrob/blog-source/blob/main/_posts/2026-12-21-zoat-beyond-context-engineering.md (Represent AI assets)
# Example input; declarations are scoped to this example.
  intention "Represent this architecture-review prompt as ZOAT without losing its constraints"

  source :prompt, text: <<~PROMPT
    Act as a senior software architect.
    Review the proposed architecture for scalability,
    security and reliability risks.
    Distinguish facts from assumptions.
    Recommend improvements but do not invent requirements.
  PROMPT

  understand :prompt

  inquire :intention
  inquire :responsibilities
  inquire :constraints
  inquire :outputs

  assess :understanding, for: :semantic_fidelity
  explain :understanding, as: :zoat
```

<!-- zoat-example:end -->

## Prerequisites

Provide the prompt embedded in the example.

## Test in a ZOAT host

1. Load the [ZOAT language guidance](../../../../.skills/zoat-lang-iop/SKILL.md) and any required domain skills.
2. Provide the inputs above, then open or paste the example file into the host. Ask it to interpret the intention and report missing capabilities.
3. Check the result against the acceptance criterion below. Record actual evidence and any limitations.

## Acceptance criterion

The output preserves risks, constraints and the distinction between facts and assumptions.

## Original example

[Blog post](https://github.com/enogrob/blog-source/blob/main/_posts/2026-12-21-zoat-beyond-context-engineering.md)

The ZOAT file is an experimental host input. Ruby syntax checking alone does not verify host execution.
