# Mega-Sena — Experimental ZOAT Module

Crafted (c) 2027 by Zoatworks - Turning Complexity into Understanding

## Checkpoint — 2026-12-31

### Implemented

- Module: [mega_sena.zoat](mega_sena.zoat).
- Three explicit sources: official Caixa download, repository [MEGA_SENA.xlsx](sources/MEGA_SENA.xlsx), and conversation attachment MEGA_SENA.csv.
- RAG declares attachment preference and workbook fallback, freshness checks and validation before cache replacement.
- Three strategies: evidence, positive and negative; workflows and agent declarations.
- Source/RAG update: commit a7aa1986e805aacaeed251570d620f7c7be97aa7.

### Experimental session outputs

| Approach | Candidate |
|---|---|
| Evidence | 06 17 27 30 43 58 |
| Positive | 05 10 30 37 38 53 |
| Negative | 03 16 21 40 53 55 |

These are recorded conversation outputs, not independently verified statistical results. No predictive advantage has been established. The session reported a historical cutoff of 2026-12-15; this must be verified against the workbook.

### Next steps

- [ ] Verify workbook contents and CSV conversion, including provenance and latest contest.
- [ ] Test source resolution with and without an attachment, including inaccessible or invalid sources.
- [ ] Test official freshness endpoint and download; preserve validated cache on failure.
- [ ] Implement reproducible chronological backtesting without look-ahead, comparing frequency, delay and recurrence hypotheses against the random baseline of 0.6 matches per six-number ticket.
- [ ] Validate positive and negative criteria and reproduce candidate generation with recorded parameters.
- [ ] Exercise the full agent → workflow → strategy → RAG flow and record actual results.

Resume from this checkpoint. The module is experimental semantic notation; host execution and end-to-end validation remain pending.

## Tests

- Structural: `ruby modules/games/mega_sena/mega_sena_test.rb` from repository root.
- Semantic: [mega_sena_test.md](mega_sena_test.md), conversational scenarios.
