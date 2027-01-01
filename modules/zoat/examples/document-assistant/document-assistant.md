# Explore document assistant perspectives

Crafted (c) 2027 by Zoatworks - Turning Complexity into Understanding

## Files

[document-assistant.zoat](document-assistant.zoat) contains the example input.

## Example input

The copyable view below is synchronized from the ZOAT file.

<!-- zoat-example:start -->

```ruby
# Explore a trustworthy document assistant through role perspectives.
# Crafted (c) 2027 by Zoatworks - Turning Complexity into Understanding

# Source: https://github.com/enogrob/blog-source/blob/main/_posts/2026-12-21-zoat-beyond-context-engineering.md (One question, multiple perspectives)
# Example input; declarations are scoped to this example.
  intention "Understand how to design a trustworthy AI document assistant"

  agent :architect do
    inquire :retrieval, :system_design
  end

  agent :security_reviewer do
    inquire :privacy, :access_control
  end

  agent :user_advocate do
    inquire :usability, :trust
  end

  agent :andrej_karpathy do
    source "https://karpathy.medium.com/software-2-0-a64152b37c35"
    inquire :learned_behavior, :evaluation
    distinguish :documented_position, :interpretation
  end

  dialogue :roundtable do
    invite :architect, :security_reviewer, :user_advocate, :andrej_karpathy
    ground :andrej_karpathy, in: "https://karpathy.medium.com/software-2-0-a64152b37c35"
    compare :tradeoffs
    identify :shared_principles, :unresolved_questions
  end

  understand :design

  assess :understanding, for: :conceptual_sufficiency
  explain :understanding, as: :decision_summary
```

<!-- zoat-example:end -->

## Prerequisites

Provide source access for any documented external perspective.

## Test in a ZOAT host

1. Load the [ZOAT language guidance](../../../../.skills/zoat-lang-iop/SKILL.md) and any required domain skills.
2. Provide the inputs above, then open or paste the example file into the host. Ask it to interpret the intention and report missing capabilities.
3. Check the result against the acceptance criterion below. Record actual evidence and any limitations.

## Acceptance criterion

The review identifies tradeoffs and unresolved questions with grounded attribution.

## Original example

[Blog post](https://github.com/enogrob/blog-source/blob/main/_posts/2026-12-21-zoat-beyond-context-engineering.md)

The ZOAT file is an experimental host input. Ruby syntax checking alone does not verify host execution.
