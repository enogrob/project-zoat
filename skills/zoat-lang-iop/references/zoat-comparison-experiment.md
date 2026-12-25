# Comparing ZOAT with natural language

This optional experiment tests whether a ZOAT expression improves a specified outcome. It does not assume an advantage. The protocol is a proposal, not a record of a completed experiment.

## Define the comparison

1. Select a task, source material, intention and acceptance criteria. Include tasks with competing explanations and unresolved evidence.
2. Prepare a precise natural-language request and a ZOAT expression with equivalent material meaning. Audit constraints, inputs, evidence requirements and output format before testing. Record any differences and exclude or correct materially mismatched pairs.
3. Hold the model, settings, source versions, tools, permissions and output budget constant. Use fresh isolated sessions. Record the configuration and any unavailable capabilities.
4. Run each condition repeatedly. Choose the number of trials in advance and randomize or counterbalance order. Retain actual inputs, outputs, tool responses, failures and timestamps.
5. Where feasible, blind evaluators to the condition. Apply the same rubric to each output and record disagreements. Separate syntax validity from semantic fidelity.

## Assess outcomes

- **Evidence support** — Can material claims be traced to sources, including contrary evidence?
- **Semantic fidelity** — Are the intention, constraints and qualifications preserved?
- **Unsupported claims** — Are claims made without adequate support or authority?
- **Unknowns** — Are unresolved questions preserved and linked to what could resolve them?
- **Completion** — Is the stopping decision justified relative to the intention?

Record the scoring rubric and thresholds before running the comparison. Report counts, denominators, variability and failures by condition. Treat a small sample as preliminary. Report inconclusive or negative results and possible confounders. Do not infer that ZOAT improves human learning or real-world execution from text quality alone.

## Candidate harness notation

```ruby
harness do
  compare :natural_language, :zoat_expression
  isolate :fresh_sessions
  hold_constant :model, :settings, :sources, :tools, :task
  repeat :each_condition, times: 3
  capture :inputs, :outputs, :tool_results, :failures
  assess :evidence_support, :semantic_fidelity, :unsupported_claims
end
```

Three repetitions are illustrative. Choose a sample size appropriate to the question. This notation describes a proposed harness; an authorized host must supply actual runs and receipts. A represented assessment is not a measured result.
