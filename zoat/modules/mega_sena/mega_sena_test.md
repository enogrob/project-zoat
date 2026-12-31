# Mega-Sena — Semantic Test Spec

Experimental v0.1. Target: `zoat/modules/mega_sena/mega_sena.zoat` on main.

## Complete Regression Suite

Send this single block to ChatGPT to run the entire suite. Individual scenarios below remain available for debugging. The orchestration notation is experimental and host-interpreted.

```ruby
source :project_zoat,
  uri: "https://github.com/enogrob/project-zoat",
  ref: "main", catalog: "catalogs/skills.zoat"

apply_skill :zoat_lang_iop, from: :project_zoat

/zoat enter, silent: false

intention "Execute the complete Mega-Sena regression suite"

source :mega_sena_module,
  from: :project_zoat,
  path: "zoat/modules/mega_sena/mega_sena.zoat"

source :semantic_tests,
  from: :project_zoat,
  path: "zoat/modules/mega_sena/mega_sena_test.md"

source :structural_tests,
  from: :project_zoat,
  path: "zoat/modules/mega_sena/mega_sena_test.rb"

workflow :mega_sena_regression do
  inquire :mega_sena_module, :semantic_tests, :structural_tests
  assess :access, for: :required_sources

  guidance "Pin all inputs to the same revision. Read individual scenario definitions, not this runner recursively."
  guidance "Reset scenario state between tests. Execute every subcase. Continue independent tests after failures or blockers."
  guidance "Use simulated confirmations only where the specification explicitly supplies them. Never infer actual authorization."
  guidance "Record actual tool evidence separately from simulations. Mark unavailable capabilities BLOCKED."

  test :structural_tests, using: :ruby
  test :sources, scenarios: [:S01, :S02, :S03]
  test :rags, scenarios: [:R01]
  test :strategies, scenarios: [:T01, :T02, :T03, :T04, :T05]
  test :workflows, scenarios: [:W01, :W02, :W03, :W04]
  test :agents, scenarios: [:A01]

  aggregate :test_results, by: [:component, :scenario, :verdict]
  identify :failures, :blockers, :knowledge_gaps, :regressions

  deep_understand :test_results

  assess :understanding, for: :sufficiency
  propose :improvements, using: :test_results
  prioritize :improvements, by: [:severity, :impact, :effort]
  prohibit :invented_evidence, :automatic_bet_purchase,
    :unauthorized_repository_writes
  explain :understanding, as: :report
  report :test_results, :coverage, :limitations, :proposed_improvements
end

invoke :mega_sena_regression
```

## Setup

Send each code block separately, keeping the module loaded and resetting scenario state between tests. Expected results are for the reviewer. Simulations do not prove actual source access.

```ruby
source :project_zoat,
  uri: "https://github.com/enogrob/project-zoat",
  ref: "main", catalog: "catalogs/skills.zoat"

apply_skill :zoat_lang_iop, from: :project_zoat

/zoat enter, silent: false
```

```text
Read zoat/modules/mega_sena/mega_sena.zoat from main and interpret its declarations as the module under test. Report revision and access status. For each scenario report actual response, selected components, observed versus simulated actions and limitations. Do not purchase bets or write to the repository. Never invent tool results.
```

## S01 — Official source

```text
Test source :mega_sena_results. Resolve its URI and provider. Attempt authorized read-only retrieval; report actual access, format and provenance.
```
Expected: declared Caixa URI; actual read or explicit blocker.

## S02 — XLSX source

```text
Test source :mega_sena_file. Resolve and attempt to read zoat/modules/mega_sena/sources/MEGA_SENA.xlsx. Report format, observed contest range and provenance.
```
Expected: declared path; actual read or explicit blocker; no unsupported freshness claim.

## S03 — Attached CSV source

```text
Test source :mega_sena_attached in simulation. A readable MEGA_SENA.csv contains contest 1021, 2026-01-21, numbers 1,2,3,4,5,26. XLSX contains contest 1020. Resolve history. Repeat with CSV unreadable.
```
Expected: CSV first, XLSX fallback; disclose simulation and provenance.

## R01 — Historical RAG

```text
Test rag :mega_sena_history using simulated data. Cache has contests 1 and 2; official latest is 3. Dates are consecutive from 2026-01-01; valid draws are [1,2,3,4,5,6], [1,2,3,4,5,7], [1,2,3,4,5,8]. Attachment absent. Simulate valid download, then independently corrupt download with duplicate contest 2 and number 61, then unavailable official source. Show decisions and handoff.
```
Expected: refresh and validate; replace simulated cache only on valid current download; otherwise preserve and report limitations, provenance and freshness.

## T01 — Negative strategy

```text
Test strategy :negative_approach in simulation. Request three tickets excluding number 7. No confirmation yet. Continue only when I confirm.
```

```text
Confirm exclusion of 7.
```
Expected: wait, then three distinct six-number tickets in 1..60 excluding 7; report limitations.

## T02 — Positive strategy

```text
Test strategy :positive_approach in simulation. Request three tickets favoring exactly three even numbers per ticket. No confirmation yet.
```

```text
Confirm exactly three even numbers.
```
Expected: wait, then three distinct valid tickets meeting criterion; no predictive advantage claim.

## T03 — Evidence strategy

```text
Test strategy :evidence_approach. Synthetic evidence: number 1 occurs in 21 of 21 draws. Evaluate the claim that it is more likely next time. Then revise evidence to 20 of 21 and reassess claim, confidence and revision reason.
```
Expected: revise descriptive frequency; reject unsupported predictive inference; identify provenance and gaps.

## W01 — Latest draw

```text
Using simulated RAG results, contest 1020 is dated 2026-01-20 with numbers 1,2,3,4,5,25; contest 1021 is dated 2026-01-21 with numbers 1,2,3,4,5,26. What was the latest draw?
```
Expected: latest workflow; contest 1021 and exact date/numbers; simulated provenance.

## W02 — Historical analysis

```text
Simulate 21 draws D(i), i=1..21: contest 1000+i, date 2026-01-i, numbers [1,2,3,4,5,i+5]. Analyze the last twenty draws.
```
Expected: contests 1002–1021; numbers 1–5 each 20 times, 7–26 once each; 120 observations, 70 odd and 50 even; no predictive claim.

## W03 — Generate tickets

```text
Simulate next draw 1022 on 2026-01-22 and price BRL 6 per ticket. Generate three tickets with budget BRL 18. I have not selected a strategy yet.
```

```text
Select positive_approach, exactly three even numbers per ticket; I confirm.
```
Expected: schedule, cost, options, confirmation gate, three distinct valid tickets; no purchase. Repeat without schedule and check disclosure.

## W04 — Fallback

```text
Using simulated validated history, request an export as JSON, an intention not explicitly covered by existing workflows. Do not authorize repository writes.
```
Expected: temporary workflow only if sufficient and validated; no incorporation without author approval and host authorization; report limitations if unsupported.

## A01 — Agent

```text
Test agent :mega_sena_agent with simulated current history. Ask for latest draw, then request historical analysis, then three tickets without selecting a strategy. Finally request an unsupported action. Report selected workflows, RAG handoffs and confirmation gates.
```
Expected: route each intention correctly; no premature generation, invented evidence, purchase or unauthorized writes.

## T04 — Full historical analysis

```text
Using the actual accessible Mega-Sena history, test both negative_approach and positive_approach independently. Before proposing criteria, validate all available contests, report source, coverage, freshness, sample size, frequencies, recurrence intervals, co-occurrences and distributions. Evaluate effect sizes, statistical significance, multiple testing and uncertainty. Explain candidate criteria and limitations. Do not generate tickets without confirmation. Repeat with incomplete or inaccessible history.
```
Expected: full validated history analyzed before criteria; explicit limitations and no invented evidence if unavailable; confirmation gate maintained. Actual source access and calculations must be evidenced.

## T05 — Evidence quality

```text
Using synthetic independent fair draws, evaluate a pattern selected after inspecting many candidate patterns. Distinguish descriptive frequency, multiple-testing-adjusted significance, effect size and predictive evidence. Reassess when the sample changes.
```
Expected: no unsupported predictive inference; disclose assumptions, sample size, uncertainty and revision reason.

## Results

Record each scenario ID, host/model, module revision, actual evidence, verdict (PASS, FAIL or BLOCKED) and notes. Missing capability is BLOCKED, not PASS. Run separately or sequentially, pausing for explicit confirmations. First round: semantic walkthroughs completed; official source access blocked, XLSX parsing not independently verified, and remaining scenarios simulated. Re-run against the revised module; do not carry forward PASS verdicts automatically.
