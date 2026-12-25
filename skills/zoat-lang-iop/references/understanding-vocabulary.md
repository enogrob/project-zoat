# IOP Understanding Vocabulary — open semantic authoring guide

**Status:** Experimental LLM-facing **lexicon**, not a grammar, method registry, mandatory closed vocabulary, parser, runtime, or source of epistemic authority. IOP defines the semantic responsibilities; ZOAT offers readable Ruby-shaped manifestations. This guide is selected by `help :vocabulary` and may guide `explicate :understanding, as: :zoat` when the skill is actually accessible.

## Dynamic reference to the current understanding

**`:understanding` is an IOP semantic reference to the *current understanding* in the active intention/inquiry context.** It is resolved at interpretation time, not a frozen checkpoint or a new understanding declaration. The expression `explicate :understanding, as: :zoat` requests a faithful representation of that current understanding. `as: :zoat` specifies the output form and is not itself an act of investigation, evidence acquisition, correction or qualified state mutation. If there is no identifiable current understanding, be transparent and request a subject/context.

Do not conflate `:understanding` with `@understanding`: the latter denotes an explicitly named Implicated Order **only if constituted**; it is not silently created by referring to current understanding. Neither notation asserts durable storage.

**Context is not understanding:** interpreting or displaying an expression adds conversation context. New issues discovered while rendering may inform a future inquiry, but they do not automatically upgrade U1 to U2. The LLM should preserve the current understanding's supported facts, distinctions, corrections, unknowns and sufficiency limits; if a narrative lens omits a technical distinction, call out that representational loss instead of claiming semantic equivalence.

```ruby
explicate :understanding, as: :zoat  # represent current understanding
# @understanding would name a different, explicitly constituted Implicated Order
```

## Principles

- **Understanding determines vocabulary, not the reverse.** First identify intention, relevant context, evidence-backed claims, relations, alternatives, unknowns, corrections and sufficiency limits. Then choose verbs that best express the **actually supported** meaning. Do not manufacture observations just to fill a table.
- **Open vocabulary:** these are helpful prototypes; invent a clearer domain verb when a relationship demands it, define its intended meaning in context, and keep it consistent. No automatic command execution or parser support is implied.
- **State versus action:** `concept`, `relation`, `uncertainty` can express current qualified state; `inquire`, `challenge`, `revise` may describe an inquiry's history or propose a next investigation. Do not silently run new inquiries when merely *showing* current understanding.
- **Traceability:** distinguish observed evidence from `hypothesis`, source pointer from source verification, time order from causality, and interpretation from recorded fact. Keep prior corrections and meaningful unknowns visible.
- **Scope:** `explicate :understanding, as: :zoat` means a faithful proposed *representation*. It neither asserts sufficiency, stores state nor authorizes external action. `as: :narrative` or `as: :technical` may be separate manifestation requests; `topic: :narrative` on **help** is an editorial vocabulary lens, not a new DSL operator.
- **Short by default:** use only as many concepts and relationships as actually needed. Never force every word or category into one output.

## Semantic vocabulary families

| Family | Candidate words | Intended representational use / caution |
| --- | --- | --- |
| Identity and scope | `intention`, `context`, `scope`, `concept`, `define`, `describe` | Name the meaningful subject and its boundaries; definition is not independent verification |
| Inquiry | `inquire`, `question`, `explore`, `examine`, `focus` | Express questions investigated or proposed; avoid presenting planned inquiry as completed |
| Distinctions | `identify`, `recognize`, `distinguish`, `compare`, `contrast` | Express supported differences, not arbitrary taxonomy |
| Relationships | `relate`, `connect`, `associate`, `depend_on`, `influence`, `derive` | State links with appropriate support; `influence` is stronger than temporal association |
| Grounding | `observe`, `source`, `evidence`, `support`, `verify`, `qualify` | Evidence must actually be available; `verify` requires real verification |
| Epistemic limits | `hypothesis`, `assumption`, `uncertainty`, `unknown`, `contradiction` | Preserve unresolved or unsupported meaning without guessing |
| Evolution | `refine`, `revise`, `correct`, `integrate`, `reconstruct`, `evolve` | Record meaningful deltas, rejected claims and lineage; unchanged is valid |
| Reflection | `reflect`, `reconsider`, `challenge`, `synthesize` | Make limitations and alternatives inspectable |
| Qualification and output | `assess`, `sufficient`, `insufficient`, `explicate`, `express` | Adequacy is intention-relative; output is not automatic realization |

### Contextual topics

Use `help :vocabulary, topic: :narrative` for biographies, histories, developments and explanations across time. Use `help :vocabulary, topic: :technical` for software, systems, debugging, dependencies and mechanisms. Also support `:relations`, `:evidence`, `:evolution` as focused views of the above families. A missing topic is not a failure: explain a contextually useful candidate set and label it as a proposal.

## Narrative lens

| Word | Meaning | Integrity check |
| --- | --- | --- |
| `narrate` | Organize a meaningful sequence | Narrative coherence alone is not historical truth |
| `introduce` | Present subject or situation | Avoid unsupported attributes |
| `situate` | Place events in historical/social context | Do not erase context-dependent uncertainty |
| `describe` | Express supported attributes | Distinguish testimony from established facts |
| `trace` | Follow development through time | Chronology does not imply causation |
| `relate` | Connect events, concepts, people | Name whether the relation is observed or interpreted |
| `influence` | Suggest a directional contribution | Requires evidence; do not infer from sequence |
| `transition` | Mark a change of state/period | Make the transition criteria explicit |
| `turning_point` | Identify consequential change | Justify significance relative to intention |
| `contrast` | Show meaningful difference/tension | Compare like with like |
| `interpret` | Offer a qualified reading | Explicitly label provisional interpretation |
| `reflect` | Consider meaning and limitations | Does not retroactively change observed facts |
| `synthesize` | Integrate supported relations | Retain material unknowns |
| `conclude` | Express qualified narrative closure | Never imply absolute sufficiency |

### Narrative example — illustrative, not a verified biography

```ruby
understanding :jiddu_krishnamurti_biography do
  narrative :life_and_teachings do
    introduce :jiddu_krishnamurti, born: 1895
    situate :early_life, context: :colonial_india
    trace :theosophical_period
    turning_point :dissolution_of_order_of_the_star, year: 1929
    relate :rejection_of_spiritual_authority, to: :later_teachings,
      status: :interpretation
    question :how_biography_influenced_philosophy
    recognize :uncertainty, about: :personal_motivations
    synthesize :supported_life_events
  end
end
```

The sample is a **candidate ZOAT rendering**, not proof that the LLM inspected biographical sources. `turning_point` and `relate` encode interpretive choices requiring appropriate sources.

## Technical lens — same contract, different words

```ruby
understanding :ruby_method_lookup do
  concept :ancestor_chain
  concept :method_resolution
  relate :method_resolution, to: :ancestor_chain
  distinguish :include, from: :prepend
  hypothesis :dynamic_dispatch_affects_introspection
  question :respond_to_missing_consistency
  recognize :uncertainty, about: :unverified_edge_cases
end
```

This representation is **not** a runtime test. The vocabulary should adapt to the domain without changing the underlying intention or epistemic qualifications.

## Help response contract

- `help :vocabulary`: concise category table, core rule and one Ruby-fenced example.
- `help :vocabulary, full: true`: all families, definitions, safeguards and sample examples.
- `help :vocabulary, topic: :narrative`: narrative word list, meaning, cautions and a biography/history `ruby` example.
- `help :vocabulary, topic: :technical`: technical relational word list and a grounded-system example.
- `help :vocabulary, topic: :relations|:evidence|:evolution`: focus on respective family, with use/avoid distinctions.
- `help :vocabulary, examples: true`: contrasting examples of narrative/technical expressions.
- `help :vocabulary, depth: :deep`: analyze how word choice may distort meaning, with counterexamples, ambiguity and alternatives.
- `help :explicate, as: :zoat`: describe how to select words **after** understanding is qualified; output Markdown with `ruby` fences.

All forms are **conversational help conventions**, not native parsed command signatures. Do not modify a current order simply by showing vocabulary help.

## Review checklist for `explicate :understanding, as: :zoat`

1. Identify active intention and what has actually been understood.
2. Separate source-supported concepts, hypotheses, and unknowns.
3. Choose minimal verbs expressing real distinctions and relations.
4. Represent change only if there was an evidenced semantic delta.
5. Choose a contextual lens (narrative, technical, or neither) without suppressing relevant information.
6. Preserve provenance and qualification; avoid asserting causal influence from chronology alone.
7. Present as an LLM-interpreted ZOAT proposal, not executable Ruby or persisted state.
