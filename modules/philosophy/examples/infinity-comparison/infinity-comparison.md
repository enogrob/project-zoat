# Compare a talk and two books

Crafted (c) 2027 by Zoatworks - Turning Complexity into Understanding

## Files

[infinity-comparison.zoat](infinity-comparison.zoat) contains the example input.

## Example input

The copyable view below is synchronized from the ZOAT file.

<!-- zoat-example:start -->

```ruby
# Compare a video with two philosophical works.
# Crafted (c) 2027 by Zoatworks - Turning Complexity into Understanding

# Source: https://github.com/enogrob/blog-source/blob/main/_posts/2026-12-26-infinity-in-everyday-life.md (Comparison in practice)
# Example input; declarations are scoped to this example.
  source :video,
    uri: "https://www.youtube.com/watch?v=ksWOnYuPagU"

  source :ciencia_sagrada, binding: :authorized_reader_copy

  source :book_of_macrobiotics, binding: :authorized_reader_copy

  intention "Compare the talk with Yukteswar and Kushi"

  inquire :transcript, from: :video, using: :vidiq
  inquire :yukteswar, from: :ciencia_sagrada
  inquire :kushi, from: :book_of_macrobiotics

  understand :comparison

  assess :comparison, for: :evidence
  explain :comparison, as: :table, with: :references
```

<!-- zoat-example:end -->

## Prerequisites

Bind authorized copies of both books and provide access to the video transcript.

## Test in a ZOAT host

1. Load the [ZOAT language guidance](../../../../.skills/zoat-lang-iop/SKILL.md) and any required domain skills.
2. Provide the inputs above, then open or paste the example file into the host. Ask it to interpret the intention and report missing capabilities.
3. Check the result against the acceptance criterion below. Record actual evidence and any limitations.

## Acceptance criterion

The comparison references each consulted source and reports evidential gaps.

## Original example

[Blog post](https://github.com/enogrob/blog-source/blob/main/_posts/2026-12-26-infinity-in-everyday-life.md)

The ZOAT file is an experimental host input. Ruby syntax checking alone does not verify host execution.
