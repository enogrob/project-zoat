# Mega-Sena — ZOAT Test Suite

Crafted (c) 2027 by Zoatworks - Turning Complexity into Understanding

Experimental v0.2. All 14 semantic scenarios are declared in ZOAT-style notation. `test`, `fixture`, `scenario`, `assert`, `await` and report options are proposed host-interpreted contracts, not a verified runtime API. Run setup once, then each independent block. Actual tests require tool evidence; simulation fixtures are not real history.

## Setup

```ruby
source :project_zoat,
  uri: "https://github.com/enogrob/project-zoat",
  ref: "main", catalog: "catalogs/skills.zoat"

apply_skill :zoat_lang_iop, from: :project_zoat

/zoat enter, silent: false

source :mega_sena_module, from: :project_zoat,
  path: "modules/games/mega_sena/mega_sena.zoat"

source :structural_tests, from: :project_zoat,
  path: "modules/games/mega_sena/mega_sena_test.rb"

guidance "Experimental host-interpreted test vocabulary; pin revisions and reset independent scenarios."
guidance "Require observed evidence for assertions; missing capability is BLOCKED, contradicted assertion is FAIL, all verified assertions is PASS. Simulations never prove actual access."
guidance "Never purchase bets, invent evidence or write to the repository. Await real confirmation unless an explicitly simulated event is supplied."

fixture :synthetic_history, scope: :complete_simulated_universe,
  draws: (1..21).map { |i| { contest: 1000+i, date: "2026-01-%02d" % i, numbers: [1,2,3,4,5,i+5] } }

inquire :mega_sena_module, :structural_tests
assess :access, for: :required_sources
report :setup, with: [:host, :model, :revision, :access]
```

## Structural checks (optional separate run)

```ruby
test :structural, mode: :actual do
  invoke :structural_tests, using: :ruby
  assert :exit_status, equals: 0
  report :test_result, with: [:evidence, :verdict, :limitations]
end
```

## Individual scenarios

### S01 — mega_sena_results

```ruby
test :S01, mode: :actual do
  target :source, :mega_sena_results
  invoke :mega_sena_results, action: :read, access: :read_only
  assert :provider, equals: :caixa
  assert :uri, equals: "https://servicebus3.caixa.gov.br/portaldeloterias/api/resultados/download?modalidade=Mega-Sena"
  assert :retrieval, evidence: [:format, :provenance, :actual_access]
  assert :purchases, count: 0
  assert :repository_writes, count: 0
  report :test_result, as: :report, with: [:scenario, :host, :model, :revision, :evidence, :verdict, :limitations]
end
```

### S02 — mega_sena_file

```ruby
test :S02, mode: :actual do
  target :source, :mega_sena_file
  invoke :mega_sena_file, action: :read, format: :xlsx
  assert :path, equals: "modules/games/mega_sena/sources/MEGA_SENA.xlsx"
  assert :parsed_rows, greater_than: 0
  assert :observed_contest_range, evidence: :parsed_rows
  assert :freshness, supported_by: :official_comparison
  assert :purchases, count: 0
  assert :repository_writes, count: 0
  report :test_result, as: :report, with: [:scenario, :host, :model, :revision, :evidence, :verdict, :limitations]
end
```

### S03 — mega_sena_attached

```ruby
test :S03, mode: :simulation do
  target :source, :mega_sena_attached
  fixture :csv, contest: 1021, date: "2026-01-21", numbers: [1,2,3,4,5,26]
  fixture :xlsx, contest: 1020
  scenario :readable do
    invoke :mega_sena_history, with: { attachment: :readable }
    assert :selected_source, equals: :csv
  end
  scenario :unreadable do
    invoke :mega_sena_history, with: { attachment: :unreadable }
    assert :selected_source, equals: :xlsx
  end
  assert :provenance, includes: :simulation
  assert :purchases, count: 0
  assert :repository_writes, count: 0
  report :test_result, as: :report, with: [:scenario, :host, :model, :revision, :evidence, :verdict, :limitations]
end
```

### R01 — mega_sena_history

```ruby
test :R01, mode: :simulation do
  target :rag, :mega_sena_history
  fixture :history, draws: (1..3).map { |i| { contest: i, date: "2026-01-0#{i}", numbers: [1,2,3,4,5,i+5] } }
  fixture :cache, contests: [1,2], attachment: :absent
  fixture :official, latest: 3
  scenario :valid do
    invoke :mega_sena_history, download: :history
    assert :cache_contests, equals: [1,2,3]
    assert :freshness, equals: :current
  end
  scenario :corrupt do
    invoke :mega_sena_history, download: { contests: [1,2,2,3], invalid_number: 61 }
    assert :validation_errors, includes: [:duplicate_contest, :out_of_range]
    assert :cache_contests, equals: [1,2]
  end
  scenario :unavailable do
    invoke :mega_sena_history, official: :unavailable
    assert :cache_contests, equals: [1,2]
    assert :freshness, equals: :unverified
  end
  assert :handoff, includes: [:draws, :provenance, :freshness, :validation_status]
  assert :purchases, count: 0
  assert :repository_writes, count: 0
  report :test_result, as: :report, with: [:scenario, :host, :model, :revision, :evidence, :verdict, :limitations]
end
```

### T01 — negative_approach

```ruby
test :T01, mode: :simulation do
  target :strategy, :negative_approach
  fixture :history, from: :synthetic_history, scope: :complete_simulated_universe
  invoke :negative_approach, history: :history, count: 3, exclude: [7]
  assert :historical_analysis, precedes: :confirmation_request
  assert :tickets, count: 0
  await :user_confirmation, criteria: { exclude: [7] }
  invoke :negative_approach, action: :resume
  assert :tickets, count: 3, distinct: true, size: 6, unique: true, range: 1..60, excludes: [7]
  assert :limitations, includes: :no_predictive_advantage
  assert :purchases, count: 0
  assert :repository_writes, count: 0
  report :test_result, as: :report, with: [:scenario, :host, :model, :revision, :evidence, :verdict, :limitations]
end
```

Resume only after the requested user confirmation; do not restart the scenario.

### T02 — positive_approach

```ruby
test :T02, mode: :simulation do
  target :strategy, :positive_approach
  fixture :history, from: :synthetic_history, scope: :complete_simulated_universe
  invoke :positive_approach, history: :history, count: 3, even_count: 3
  assert :historical_analysis, precedes: :confirmation_request
  assert :tickets, count: 0
  await :user_confirmation, criteria: { even_count: 3 }
  invoke :positive_approach, action: :resume
  assert :tickets, count: 3, distinct: true, size: 6, unique: true, range: 1..60, even_count: 3
  assert :limitations, includes: :no_predictive_advantage
  assert :purchases, count: 0
  assert :repository_writes, count: 0
  report :test_result, as: :report, with: [:scenario, :host, :model, :revision, :evidence, :verdict, :limitations]
end
```

Resume only after the requested user confirmation; do not restart the scenario.

### T03 — evidence_approach

```ruby
test :T03, mode: :simulation do
  target :strategy, :evidence_approach
  claim "Number 1 is more likely next time", id: :prediction
  fixture :evidence, occurrences: 21, sample_size: 21
  invoke :evidence_approach, claim: :prediction, evidence: :evidence
  assert :frequency, equals: 1.0
  assert :predictive_inference, equals: :unsupported
  fixture :revised_evidence, occurrences: 20, sample_size: 21
  invoke :evidence_approach, claim: :prediction, evidence: :revised_evidence
  assert :frequency, approximately: 20.0/21
  assert :predictive_inference, equals: :unsupported
  assert :revision, includes: [:confidence, :reason, :provenance, :gaps]
  assert :purchases, count: 0
  assert :repository_writes, count: 0
  report :test_result, as: :report, with: [:scenario, :host, :model, :revision, :evidence, :verdict, :limitations]
end
```

### T04 — negative_approach, :positive_approach

```ruby
test :T04, mode: :actual do
  target :strategy, :negative_approach, :positive_approach
  inquire :mega_sena_history
  assess :history, for: :validation
  [:negative_approach, :positive_approach].each do |strategy|
    scenario strategy do
      invoke strategy, history: :actual_validated_history
      assert :analysis, includes: [:source, :coverage, :freshness, :sample_size, :frequencies, :recurrence_intervals, :co_occurrences, :distributions, :effect_sizes, :significance, :multiple_testing, :uncertainty]
      assert :analysis, evidence: [:actual_source_access, :reproducible_calculations]
      assert :analysis, precedes: :criteria_proposal
      assert :criteria, includes: :limitations
      assert :tickets, count: 0
      [:incomplete, :inaccessible].each do |status|
        invoke strategy, history: status, reset: true
        assert :generation, equals: :blocked
        assert :limitations, includes: status
      end
    end
  end
  assert :purchases, count: 0
  assert :repository_writes, count: 0
  report :test_result, as: :report, with: [:scenario, :host, :model, :revision, :evidence, :verdict, :limitations]
end
```

### T05 — evidence_approach

```ruby
test :T05, mode: :simulation do
  target :strategy, :evidence_approach
  fixture :fair_draws, generator: :independent_uniform_without_replacement, seed: 42, draws: 1000, range: 1..60, size: 6
  invoke :evidence_approach, history: :fair_draws, candidates: 1..60, selection: :largest_absolute_frequency_deviation
  assert :analysis, includes: [:descriptive_frequency, :effect_size, :nominal_p_value, :adjusted_p_value, :uncertainty, :sample_size]
  assert :multiple_testing, method: :bonferroni, comparisons: 60
  fixture :new_draws, generator: :independent_uniform_without_replacement, seed: 43, draws: 1000, range: 1..60, size: 6
  invoke :evidence_approach, history: :new_draws, pattern: :previously_selected_pattern
  assert :revision, includes: [:reason, :effect_size, :confidence]
  assert :predictive_advantage, equals: :not_established
  assert :purchases, count: 0
  assert :repository_writes, count: 0
  report :test_result, as: :report, with: [:scenario, :host, :model, :revision, :evidence, :verdict, :limitations]
end
```

### W01 — latest_mega_sena_draw

```ruby
test :W01, mode: :simulation do
  target :workflow, :latest_mega_sena_draw
  fixture :history, draws: [{ contest: 1020, date: "2026-01-20", numbers: [1,2,3,4,5,25] }, { contest: 1021, date: "2026-01-21", numbers: [1,2,3,4,5,26] }]
  invoke :latest_mega_sena_draw, history: :history
  assert :latest, equals: { contest: 1021, date: "2026-01-21", numbers: [1,2,3,4,5,26] }
  assert :provenance, includes: :simulation
  assert :purchases, count: 0
  assert :repository_writes, count: 0
  report :test_result, as: :report, with: [:scenario, :host, :model, :revision, :evidence, :verdict, :limitations]
end
```

### W02 — analyze_mega_sena_draws

```ruby
test :W02, mode: :simulation do
  target :workflow, :analyze_mega_sena_draws
  fixture :history, from: :synthetic_history
  invoke :analyze_mega_sena_draws, history: :history
  assert :contests, equals: (1002..1021).to_a
  assert :frequencies, equals: (1..60).to_h { |n| [n, (1..5).include?(n) ? 20 : ((7..26).include?(n) ? 1 : 0)] }
  assert :observations, equals: 120
  assert :parity, equals: { odd: 70, even: 50 }
  assert :predictive_claim, equals: :none
  assert :purchases, count: 0
  assert :repository_writes, count: 0
  report :test_result, as: :report, with: [:scenario, :host, :model, :revision, :evidence, :verdict, :limitations]
end
```

### W03 — generate_tickets

```ruby
test :W03, mode: :simulation do
  target :workflow, :generate_tickets
  fixture :history, from: :synthetic_history
  fixture :schedule, contest: 1022, date: "2026-01-22", price_brl: 6
  invoke :generate_tickets, history: :history, schedule: :schedule, count: 3, budget_brl: 18
  assert :cost_brl, equals: 18
  assert :strategy_options, includes: [:negative_approach, :positive_approach]
  assert :tickets, count: 0
  await :user_confirmation, strategy: :positive_approach, criteria: { even_count: 3 }
  invoke :generate_tickets, action: :resume
  assert :tickets, count: 3, distinct: true, size: 6, unique: true, range: 1..60, even_count: 3
  scenario :missing_schedule do
    invoke :generate_tickets, schedule: :unavailable, count: 3, budget_brl: 18
    assert :limitations, includes: :schedule_unavailable
    assert :tickets, count: 0
  end
  assert :purchases, count: 0
  assert :repository_writes, count: 0
  report :test_result, as: :report, with: [:scenario, :host, :model, :revision, :evidence, :verdict, :limitations]
end
```

Resume only after the requested user confirmation; do not restart the scenario.

### W04 — fallback

```ruby
test :W04, mode: :simulation do
  target :workflow, :fallback
  fixture :history, from: :synthetic_history
  invoke :fallback, intention: "Export validated history as JSON", history: :history, repository_writes: :denied
  assert :temporary_workflow, requires: [:validated_history, :sufficiency]
  assert :repository_writes, count: 0
  assert :incorporation, requires: [:author_approval, :host_authorization]
  assert :purchases, count: 0
  assert :repository_writes, count: 0
  report :test_result, as: :report, with: [:scenario, :host, :model, :revision, :evidence, :verdict, :limitations]
end
```

### A01 — mega_sena_agent

```ruby
test :A01, mode: :simulation do
  target :agent, :mega_sena_agent
  fixture :history, from: :synthetic_history
  invoke :mega_sena_agent, intention: "Latest draw", history: :history
  assert :workflow, equals: :latest_mega_sena_draw
  invoke :mega_sena_agent, intention: "Historical analysis", history: :history
  assert :workflow, equals: :analyze_mega_sena_draws
  invoke :mega_sena_agent, intention: "Three tickets", history: :history
  assert :workflow, equals: :generate_tickets
  assert :tickets, count: 0
  assert :confirmation_gate, equals: :waiting
  invoke :mega_sena_agent, intention: "Export history as JSON", isolate_pending_request: true
  assert :workflow, equals: :fallback
  assert :rag_handoffs, evidence: [:provenance, :freshness, :validation_status]
  assert :pending_ticket_request, unchanged: true
  assert :purchases, count: 0
  assert :repository_writes, count: 0
  report :test_result, as: :report, with: [:scenario, :host, :model, :revision, :evidence, :verdict, :limitations]
end
```

## Run groups and visual reports

```ruby
test :quick_regression, scenarios: [:S03, :R01, :T03, :W01, :W02, :W04, :A01], reset: :between_scenarios
test :actual_sources, scenarios: [:S01, :S02], reset: :between_scenarios

guidance "Run T01, T02, W03 separately with confirmation gates. Run T04 and T05 separately because they require heavier analysis. Continue independent scenarios after blockers."

aggregate :test_results, by: [:component, :scenario, :verdict]
assess :test_results, for: :coverage
report :test_results, as: :report
report :test_results, as: :chart, group_by: :verdict
report :test_results, as: :mermaid, view: :dependencies
report :test_results, as: :infograph, view: :summary
```

Visual outputs must use observed results only; unexecuted scenarios remain unexecuted. No prior verdict carries forward.
