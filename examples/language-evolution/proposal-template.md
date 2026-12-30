# ZOAT Language Evolution — proposal template

Use one record per material language gap. Copy this template, fill it with observed evidence, and preserve previous revisions. Unknown values must be explicitly marked unknown. This template conveys no persistence, approval or execution authority.

| Field | Value |
| --- | --- |
| ID | `<stable_id>` |
| Proposal revision | `1` |
| Base repository / branch / commit | |
| Base content version | |
| Status | draft |
| Affected layers | Core IOP / AI Domain / Host Realization |
| Trigger | implicit gap / explicit request |
| Decision and approval scope | pending |
| Incorporation receipt | not incorporated |

## Need and evidence

- Concrete use case and measurable gap:
- Why current ZOAT vocabulary or native Ruby-shaped notation does not suffice:
- Sources (URI, version/date, construct, findings and limits):
- Alternatives, including no change:

## Proposed change

- New or changed construct and syntax:
- Intended meaning and relationship to existing vocabulary:
- Input / output / state / scope:
- Failure, uncertainty and stopping behavior:
- Before example:
- After example (clearly experimental):
- Backwards compatibility and migration:
- Expected gain and costs:

## Acceptance checks

| Check | Criterion | Observed result / evidence |
| --- | --- | --- |
| Necessity | Existing notation cannot adequately meet the use case | not run |
| Ruby syntax | Parser accepts new/changed Ruby-shaped examples without execution | not run |
| Semantic fidelity | Original intention, evidence and uncertainty preserved | not run |
| Positive cases | Candidate fulfills stated use case | not run |
| Negative cases | Ambiguous input, failed stage or unsupported host reported | not run |
| Regression | Existing vocabulary and semantics unchanged unless approved | not run |
| Host boundaries | No new permissions or unsupported runtime guarantees | not run |
| Distribution | Both skills and affected docs/examples are consistent | not run |

## Incorporation plan

- Files to update (both distributions, companions, README, guide, and affected catalogs/ontology/help/examples):
- Proposed content version and revision calculation:
- Minimal patch or diff:
- Rollback / migration:
- Open questions and blockers:
- Explicit approval of exact revision and scope:
- Current base rechecked:
- Verified commit / read-back evidence:
- Final decision and reason:

## Conversational handoff

After filling and reviewing this record, use the actual proposal ID and revision:

```ruby
evolve :zoat, action: :review, proposal: :example_001
evolve :zoat, action: :trial, proposal: :example_001, revision: 1
evolve :zoat, action: :export, proposal: :example_001
```

Only after review and approval, request incorporation:

```ruby
evolve :zoat, action: :incorporate, proposal: :example_001, revision: 1
```

If validation, authorization or repository access is missing, return this record and the proposed patch instead of claiming incorporation. Record a successful commit and read-back before changing status to incorporated.
