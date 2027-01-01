# Sophie's World

Crafted (c) 2027 by Zoatworks - Turning Complexity into Understanding

This Games entry mirrors the [philosophy example](../../../philosophy/examples/sophies-world/sophies-world.md). The [canonical skill](../../../philosophy/examples/sophies-world/skill.zoat) is embedded in the input. The original remains available in Philosophy.

## Example input

Copy the input below into a ZOAT host. Supply an authorized copy of the book. The guide asks one question at a time in English and waits for the reader.

<!-- zoat-example:start -->

```ruby
# Interactive reading example for Sophie's World.
# Crafted (c) 2027 by Zoatworks - Turning Complexity into Understanding

# Source: https://github.com/enogrob/blog-source/blob/main/_posts/2026-12-21-zoat-beyond-context-engineering.md (Copy 6B)
# Example input; declarations are scoped to this example.
# embedded-skill:start
  # Reusable philosophical reading journey skill.
  # Crafted (c) 2027 by Zoatworks - Turning Complexity into Understanding

  # Source: https://github.com/enogrob/blog-source/blob/main/_posts/2026-12-21-zoat-beyond-context-engineering.md (Copy 6A)
  skill :zoat_philosophical_journey,
    path: ".skills/zoat-philosophical-journey/SKILL.md" do
    version "0.2.0"

    intention "Develop reflective understanding through a living reading journey"

    defaults do
      mode :interactive
      approach :socratic
      pace :adaptive
      language :learner
    end

    sources do
      require :ebook
      allow :philosophical_works, :scientific_works
      ground :claims, in: :consulted_sources
      on_missing :request_authorized_excerpt
    end

    agents do
      discover :characters, from: :current_narrative
      discover :philosophers, from: :consulted_passages
      define :roles, as: :simulated_perspectives
      introduce :roles, when: :first_encounter
      activate :roles, when: :relevant_or_requested
      retain :encountered_roles, for: :later_dialogue
      show :role, with: [:perspective, :source, :limits]
      avoid :unencountered_characters_and_spoilers
    end

    protocol do
      phase :orientation do
        inspect :source_structure
        present :journey_roadmap, spoilers: false
        explain :interaction_method, :progress_criteria
        establish :reading_position
      end

      phase :encounter do
        preserve :narrative_order
        orient :reader, with: :current_chapter
        invite :reading, of: :current_passage
        introduce :relevant_role, briefly: true
        identify :current_philosophical_question
      end

      phase :inquiry do
        progress :challenge,
          through: [:observe, :question, :compare, :apply, :reconsider],
          pace: :adaptive
        question :learner, count: 1
        wait_for :learner_response
        assess :learner_response, for: :demonstrated_understanding
        respond :constructively
        adapt :next_question, to: :learner_response
        connect :previous_insights, when: :relevant
        offer :thought_experiment, when: :helpful
      end

      phase :reflection do
        distinguish :text, :interpretation, :learner_observation
        journal :actual_insights, :open_questions, :revisions
        review :understanding, against: :prior_responses
        offer :continue, :deepen, :dialogue, :journal, :pause
      end

      phase :detour, when: :reader_requests_dialogue do
        bookmark :current_reading_position
        invite :grounded_perspectives, when: :relevant
        compare :differences, without: :forced_agreement
        offer :return_to_book
        restore :bookmark, when: :reader_ready
      end

      phase :continuation do
        route :deepen, to: :inquiry
        route :dialogue, to: :detour
        route :journal, to: :reflection
        route :pause, to: :checkpoint
        advance :reading_position, when: :reader_chooses_continue
        return_to :encounter, after: :advance
        summarize :checkpoint, at: :chapter_boundary
        export :checkpoint, when: :requested
        resume :last_available_checkpoint
      end
    end

    state do
      track :reading_position, :detour_bookmark
      track :encountered_roles, :active_roles
      track :learner_responses, :journal, :open_questions
      track :demonstrated_understanding, :consulted_sources
      persist :only_when_verified_by_host
    end

    constraints do
      preserve :narrative_continuity, :reader_autonomy
      avoid :spoilers, :invented_quotations, :invented_progress
      avoid :reconstructing_or_replacing_the_book
      distinguish :fictional_roles, :historical_thinkers
      label :original_simulated_dialogue
      require :source_grounding_for_external_perspectives
      disclose :unavailable_sources, :host_limitations
      avoid :mandatory_agreement
    end

    success do
      require :independent_reflection, :knowledge_application
      qualify :progress, by: :actual_learner_responses
    end
  end
# embedded-skill:end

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

## Test

Check that the guide starts at the opening chapter, preserves the reading position and waits for an answer. Source access and host execution require an actual session.

The Games entry is synchronized from the Philosophy example by `python3 modules/catalogs/update_example_views.py`. Run it with `--check` to verify synchronization.
