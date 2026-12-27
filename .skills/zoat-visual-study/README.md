# ZOAT Study

Experimental domain skill v0.1.0. The canonical contract is [skill.zoat](skill.zoat);
[SKILL.md](SKILL.md) is the host adapter. See the [ZOAT proposal](https://github.com/ezoatworks/zoat/blob/main/docs/zoat-skill-definition.md).

## Installation

From a clone of project-skills, for a host configured to discover ~/.agents/skills:

```bash
mkdir -p ~/.agents/skills
cp -R skills/zoat-study ~/.agents/skills/
cp -R skills/zoat-lang-iop ~/.agents/skills/
```

Review existing installations before copying. Other hosts may require different
directories or explicit loading. No installation or native Study Mode activation
is implied by a DSL declaration.

## Usage

```ruby
intention "Understand Ruby metaprogramming"
apply_skill :zoat_study
study :ruby_metaprogramming
```

See [examples](examples/usage.zoat) and [acceptance scenarios](tests/acceptance.zoat).
The latter are manual behavioral specifications, not executable tests.

The assistant should explain one concept, ask one question and stop for input.
Progress is based on actual learner responses and available context, not inferred
mastery. The skill is provider-neutral in design, not independently validated
across providers.
