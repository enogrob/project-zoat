# Check API evidence and failure handling

Crafted (c) 2027 by Zoatworks - Turning Complexity into Understanding

## Files

[api-evidence.zoat](api-evidence.zoat) contains the example input.

## Example input

The copyable view below is synchronized from the ZOAT file.

<!-- zoat-example:start -->

```ruby
# Check API responses with evidence and failure scenarios.
# Crafted (c) 2027 by Zoatworks - Turning Complexity into Understanding

# Source: https://github.com/enogrob/blog-source/blob/main/_posts/2026-12-21-zoat-beyond-context-engineering.md (Intent Loop API evidence)
# Example input; declarations are scoped to this example.
  intention "Determine whether each requested post is available"

  source :post_5,
    uri: "https://jsonplaceholder.typicode.com/posts/5"

  source :post_999999,
    uri: "https://jsonplaceholder.typicode.com/posts/999999"

  guardrails :api_access do
    permit "HTTP GET only"
    prohibit "Modifying resources or inventing data"
    require_evidence "Link each conclusion to its response"
  end

  inquire :response_5, using: :http_get, from: :post_5
  inquire :response_999999, using: :http_get, from: :post_999999

  observe :response_5
  observe :response_999999

  harness do
    scenario :successful_request do
      request :post_5
      expect :response, as: :available
    end

    scenario :missing_resource do
      request :post_999999
      expect :response, as: :not_found
    end

    scenario :request_timeout do
      request :post_5
      simulate :timeout
      expect :availability, as: :unknown
    end

    assess :accuracy, :evidence_traceability
    assess :guardrail_preservation
  end

  explain :understanding, as: :text
```

<!-- zoat-example:end -->

## Prerequisites

Provide an HTTP GET capability or simulated responses for the three scenarios.

## Test in a ZOAT host

1. Load the [ZOAT language guidance](../../../../.skills/zoat-lang-iop/SKILL.md) and any required domain skills.
2. Provide the inputs above, then open or paste the example file into the host. Ask it to interpret the intention and report missing capabilities.
3. Check the result against the acceptance criterion below. Record actual evidence and any limitations.

## Acceptance criterion

Success, missing resource and timeout are distinguished without fabricating responses.

## Original example

[Blog post](https://github.com/enogrob/blog-source/blob/main/_posts/2026-12-21-zoat-beyond-context-engineering.md)

The ZOAT file is an experimental host input. Ruby syntax checking alone does not verify host execution.
