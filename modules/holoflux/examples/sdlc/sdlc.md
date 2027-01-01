# Model software delivery phases

Crafted (c) 2027 by Zoatworks - Turning Complexity into Understanding

## Files

[sdlc.zoat](sdlc.zoat) contains the example input.

## Example input

The copyable view below is synchronized from the ZOAT file.

<!-- zoat-example:start -->

```ruby
# Model software delivery phases and relationships.
# Crafted (c) 2027 by Zoatworks - Turning Complexity into Understanding

# Source: https://github.com/enogrob/blog-source/blob/main/_posts/2026-12-19-holoflux-a-semantic-and-visual-language.md (Beyond one domain)
# Example input; declarations are scoped to this example.
  holoflux :sdlc do
    concept :planning, kind: :phase
    concept :development, kind: :phase
    concept :testing, kind: :phase
    concept :deployment, kind: :phase
    concept :production, kind: :environment

    relation :planning, :leads_to, :development
    relation :development, :is_validated_by, :testing
    relation :testing, :enables, :deployment
    relation :deployment, :changes, :production
  end
```

<!-- zoat-example:end -->

## Prerequisites

Use the declared phase relationships as input.

## Test in a ZOAT host

1. Load the [ZOAT language guidance](../../../../.skills/zoat-lang-iop/SKILL.md) and any required domain skills.
2. Provide the inputs above, then open or paste the example file into the host. Ask it to interpret the intention and report missing capabilities.
3. Check the result against the acceptance criterion below. Record actual evidence and any limitations.

## Acceptance criterion

The host can explain the progression from planning to production.

## Original example

[Blog post](https://github.com/enogrob/blog-source/blob/main/_posts/2026-12-19-holoflux-a-semantic-and-visual-language.md)

The ZOAT file is an experimental host input. Ruby syntax checking alone does not verify host execution.
