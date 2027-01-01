# Scope a task lookup to its owner

Crafted (c) 2027 by Zoatworks - Turning Complexity into Understanding

## Files

[ownership-query.zoat](ownership-query.zoat) contains the example input.

## Example input

The copyable view below is synchronized from the ZOAT file.

<!-- zoat-example:start -->

```ruby
# Review an owner-scoped Rails task lookup.
# Crafted (c) 2027 by Zoatworks - Turning Complexity into Understanding

# Source: https://github.com/enogrob/blog-source/blob/main/_posts/2026-12-23-zoat-rails-specialized-agents.md
  intention "Review task ownership before returning a Rails response"
  source :ownership_query, path: "modules/rails/examples/ownership-query/ownership_query.rb"
  inquire :authorization, from: :ownership_query
  assess :understanding, for: :sufficiency
  explain :understanding, as: :review_report
```

<!-- zoat-example:end -->

## Prerequisites

Use a Rails test application with Task, Project and an authenticated current_user.

## Test in a ZOAT host

1. Load the [ZOAT language guidance](../../../../.skills/zoat-lang-iop/SKILL.md) and any required domain skills.
2. Provide the inputs above, then open or paste the example file into the host. Ask it to interpret the intention and report missing capabilities.
3. Check the result against the acceptance criterion below. Record actual evidence and any limitations.

## Acceptance criterion

An owned task is returned and a task belonging to another user is rejected.

## Rails companion

[ownership_query.rb](ownership_query.rb) is the query used by the review. Run authorization tests in a Rails application with owned and unowned tasks.

## Original example

[Blog post](https://github.com/enogrob/blog-source/blob/main/_posts/2026-12-23-zoat-rails-specialized-agents.md)

The ZOAT file is an experimental host input. Ruby syntax checking alone does not verify host execution.
