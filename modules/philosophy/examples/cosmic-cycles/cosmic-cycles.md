# Compare two talks on cosmic cycles

Crafted (c) 2027 by Zoatworks - Turning Complexity into Understanding

## Files

[cosmic-cycles.zoat](cosmic-cycles.zoat) contains the example input.

## Example input

The copyable view below is synchronized from the ZOAT file.

<!-- zoat-example:start -->

```ruby
# Compare philosophical perspectives using video transcripts.
# Crafted (c) 2027 by Zoatworks - Turning Complexity into Understanding

# Source: https://github.com/enogrob/blog-source/blob/main/_posts/2026-12-21-zoat-beyond-context-engineering.md (Cross-source semantic understanding)
# Example input; declarations are scoped to this example.
  intention "Compare Michio Kushi and Walter Cruttenden
    on long cosmic cycles"

  source :kushi,
    uri: "https://www.youtube.com/watch?v=y4dhdhukQM4"

  source :cruttenden,
    uri: "https://www.youtube.com/watch?v=XiBPDbCkL-M"

  guardrails do
    require_evidence :actual_tool_response
    require_evidence :timestamped_references
    prohibit :fabrication, :unsupported_causality
    disclose :missing_access, :uncertainties
  end

  inquire :transcripts, using: :vidiq do
    retrieve :kushi
    retrieve :cruttenden
  end

  observe :transcripts
  assess :transcripts, for: :availability_and_completeness

  if transcripts_available?
    read :transcripts

    understand :cosmological_views do
      examine :precession_of_equinoxes, :great_year
      examine :consciousness, :civilizational_cycles

      identify :semantic_equivalences,
        beyond: :literal_terminology

      distinguish :phenomena, :interpretations, :mechanisms
      distinguish :source_claims, :inferences, :external_evidence
    end

    compare :kushi, with: :cruttenden do
      identify :convergences, :divergences
      assess :compatibility, :evidential_support
      qualify :equivalences, confidence: :evidence_based
    end

    assess :understanding, for: :sufficiency

    explain :understanding,
      as: :mermaid,
      visual_profile: :conversational do
        label :relationships, with: :semantic_meaning
        qualify :relationships, by: :evidential_support
        include :uncertainties
      end

    explain :semantic_equivalences, as: :table do
      include :timestamps, :confidence, :justification
    end
  else
    explain :limitations, as: :text
  end
```

<!-- zoat-example:end -->

## Prerequisites

Provide access to the two linked video transcripts and a transcript tool.

## Test in a ZOAT host

1. Load the [ZOAT language guidance](../../../../.skills/zoat-lang-iop/SKILL.md) and any required domain skills.
2. Provide the inputs above, then open or paste the example file into the host. Ask it to interpret the intention and report missing capabilities.
3. Check the result against the acceptance criterion below. Record actual evidence and any limitations.

## Acceptance criterion

The comparison cites timestamps, distinguishes claims from inference and reports missing access.

## Original example

[Blog post](https://github.com/enogrob/blog-source/blob/main/_posts/2026-12-21-zoat-beyond-context-engineering.md)

The ZOAT file is an experimental host input. Ruby syntax checking alone does not verify host execution.
