# Coordinate a Space Invaders browser game team

Crafted (c) 2027 by Zoatworks - Turning Complexity into Understanding

## Files

[specialized_agents.zoat](space_invaders.zoat) contains the example input.

## Example input

This example reuses the specialized agents workflow with a Space Invaders game plan. The copyable view below is synchronized from the ZOAT file.

<!-- zoat-example:start -->

```ruby
# Coordinate specialized roles for a browser game.
# Crafted (c) 2027 by Zoatworks - Turning Complexity into Understanding

# Source: https://github.com/enogrob/blog-source/blob/main/_posts/2026-12-23-zoat-game-specialized-agents.md
# Example input; declarations are scoped to this example.
  intention "Create a playable Space Invaders game for the browser.
    Move the player ship, fire at invading aliens,
    defend against enemy waves, and support restart."

  source :agency,
    uri: "https://github.com/msitarzewski/agency-agents",
    ref: "main"

  source :game_studio,
    uri: "https://github.com/openai/plugins",
    ref: "main"

  guardrails do
    preserve :original_intention, :selected_roles
    require_evidence :role_source_access, :actual_agent_handoffs
    require_evidence :test_results, :deployment_status
    disclose :missing_inputs, :assumptions, :conflicts
    disclose :unavailable_tools, :simulated_execution
    prohibit :invented_contributions, :unverified_execution_claims
    prohibit :overwriting_existing_sites, :publishing_unvalidated_games
  end

  agent :game_director do
    inquire :game_requirements

    agents do
      discover :roles, from: :agency,
        path: "game-development"

      select :roles, by: :game_requirements do
        justify :selected_roles
      end

      activate :selected_roles, when: :relevant
    end
  end

  agent :game_designer do
    apply_skill :"game-designer", from: :agency,
      path: "game-development/game-designer.md"

    inquire :game_requirements
    inquire :player_goals, :core_loop
    define :game_rules, from: :game_requirements
    produce :game_rules
    explain :game_rules, as: :mechanics_summary
  end

  agent :level_designer do
    apply_skill :"level-designer", from: :agency,
      path: "game-development/level-designer.md"

    inquire :game_requirements
    inquire :game_rules, when: :available
    inquire :level_constraints, :navigation
    define :level_plan, from: [:game_requirements, :prior_contributions]
    disclose :missing_inputs, :assumptions
    produce :level_plan
    explain :level_plan, as: :layout_summary
  end

  agent :technical_artist do
    apply_skill :"technical-artist", from: :agency,
      path: "game-development/technical-artist.md"

    inquire :game_requirements
    inquire :game_rules, :level_plan, when: :available
    inquire :visual_constraints, :browser_performance
    define :visual_plan, from: [:game_requirements, :prior_contributions]
    disclose :missing_inputs, :assumptions
    produce :visual_plan
    explain :visual_plan, as: :visual_summary
  end

  execute :selected_roles,
    order: [:game_designer, :level_designer, :technical_artist],
    with: [:game_requirements, :prior_contributions],
    as: :contributions

  agent :web_game_developer do
    apply_skill :"three-webgl-game", from: :game_studio,
      path: "plugins/game-studio/skills/three-webgl-game/SKILL.md"

    inquire :game_requirements
    inquire :game_rules, :level_plan, :visual_plan, when: :available
    generate :game_code, from: [:game_requirements, :contributions]
    disclose :missing_inputs, :assumptions, :conflicts
    explain :implementation, as: :code_summary
  end

  save :game_code, to: "game.js"
  validate :game_code, using: [:syntax_check, :bundle]

  build :game_code,
    as: :browser_game,
    using: :chatgpt_sites,
    target: :new_site

  validate :browser_game do
    test :ship_movement, :player_fire
    test :enemy_waves, :collision_detection
    test :score, :game_over, :restart
  end

  assess :validation, for: :sufficiency

  publish :browser_game,
    using: :chatgpt_sites,
    visibility: :public,
    when: :validation_sufficient_and_authorized

  observe :deployment

  explain :execution, as: :agent_handoff_report
  explain :deployment, as: :playable_url
  explain :execution, as: :execution_report
  save :execution_report, to: "explain.md"
```

<!-- zoat-example:end -->

## Prerequisites

Provide authorized role profiles and a host with generation and validation capabilities.

## Test in a ZOAT host

1. Load the [ZOAT language guidance](../../../.skills/zoat-lang-iop/SKILL.md) and any required domain skills.
2. Provide the inputs above, then open or paste the example file into the host. Ask it to interpret the intention and report missing capabilities.
3. Check the result against the acceptance criterion below. Record actual evidence and any limitations.

## Acceptance criterion

The report records actual handoffs, missing inputs and validation evidence before any authorized publication.

## Original example

[Blog post](https://github.com/enogrob/blog-source/blob/main/_posts/2026-12-23-zoat-game-specialized-agents.md)

The ZOAT file is an experimental host input. Ruby syntax checking alone does not verify host execution.
