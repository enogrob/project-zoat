# Investigate Rails association lookup

Crafted (c) 2027 by Zoatworks - Turning Complexity into Understanding

## Files

[association-inquiry.zoat](association-inquiry.zoat) contains the example input.

## Example input

The copyable view below is synchronized from the ZOAT file.

<!-- zoat-example:start -->

```ruby
# Explore Rails association lookup and renew insufficient inquiry.
# Crafted (c) 2027 by Zoatworks - Turning Complexity into Understanding

# Source: https://github.com/enogrob/blog-source/blob/main/_posts/2026-12-21-zoat-beyond-context-engineering.md (Rails association lookup)
# Example input; declarations are scoped to this example.
  intention "Understand how Rails resolves Book#writer"

  source :rails_associations,
    uri: "https://guides.rubyonrails.org/association_basics.html"

  inquire :default_association_conventions
  understand :writer_lookup
  assess :understanding, for: :sufficiency

  explain :understanding, as: :checkpoint do
    include :sufficiency_status, :reason, :missing_evidence
  end

  source :book_model, text: <<~RUBY
    class Book < ApplicationRecord
      belongs_to :writer,
        class_name: "Author",
        foreign_key: "author_id"
    end
  RUBY

  renew :inquiry, when: :insufficient do
    inquire :explicit_association_options
    understand :writer_lookup
  end

  assess :understanding, for: :sufficiency

  explain :understanding, as: :checkpoint do
    include :sufficiency_status, :reason, :next_action
  end

  evaluate :understanding, with: :evolution,
    from: :previous, to: :current
```

<!-- zoat-example:end -->

## Prerequisites

Provide the Rails association guide and the example model in the script.

## Test in a ZOAT host

1. Load the [ZOAT language guidance](../../../../.skills/zoat-lang-iop/SKILL.md) and any required domain skills.
2. Provide the inputs above, then open or paste the example file into the host. Ask it to interpret the intention and report missing capabilities.
3. Check the result against the acceptance criterion below. Record actual evidence and any limitations.

## Acceptance criterion

The host checks explicit association options and reports the next action if evidence is insufficient.

## Original example

[Blog post](https://github.com/enogrob/blog-source/blob/main/_posts/2026-12-21-zoat-beyond-context-engineering.md)

The ZOAT file is an experimental host input. Ruby syntax checking alone does not verify host execution.
