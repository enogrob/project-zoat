# Interactive help

Help explains the notation without changing the active intention or
understanding. Slash commands and Ruby-shaped help expressions are
conversational conventions, not registered commands.

## Start

```text
/zoat help
```

Offer a short topic menu. Accept ordinary language too.

| Request | Explain |
| --- | --- |
| `help :intention` | Purpose and scope |
| `help :inquiry` | Focused questions and evidence |
| `help :understanding` | Qualified synthesis and uncertainty |
| `help :sufficiency` | Whether understanding meets the intention |
| `help :architecture` | The three teaching layers |
| `help :ai_domain` | Agents, skills, sources and tools |
| `help :realization` | Host capabilities and permissions |
| `help :sources` | Declared sources versus inspected evidence |
| `help :reviewer` | Optional reviewer scope and limitations |
| `help :practice` | One learning exercise at a time |

For each topic give a short definition, one existing example and a limit.
Do not silently invoke tools or revise understanding while showing help.

## Optional reviewer

`help :reviewer` describes review without starting one. If the reviewer is
available and the user explicitly requests review, identify the source and use
`invoke :zoat_reviewer, with: :review_target`. Report inaccessible source content.
A review is separate from lesson feedback and does not authorize edits.

## Learning mode

```ruby
learn :zoat, from: :beginner
```

Introduce intention using the example below. Ask which part states the goal,
then wait. Give feedback based on the answer before advancing.

```ruby
intention "Understand database transactions"
```

`resume :learning` can refer to the current conversation or a supplied
checkpoint. If neither is available, ask where to resume. Never claim
that progress was saved without host evidence.

The tutor explains existing examples and supports practice. Arbitrary
prompt or IOP conversion, reverse conversion and skill generation are
outside this package's scope.
