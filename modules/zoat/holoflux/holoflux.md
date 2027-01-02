# HOLOFLUX Inquiry

Crafted (c) 2027 by Zoatworks - Turning Complexity into Understanding

[Workflow definition](holoflux.zoat)

The workflow selects the [HOLOFLUX skill](../../../.skills/zoat-holoflux/SKILL.md) for the user's topic. The skill defines the inquiry path and evidence-guided revision behavior. Assess sufficiency against the original intention and explain the available understanding.

## Workflow

```ruby
workflow :zoat_holoflux do
  intention "Explore a topic through HOLOFLUX inquiry"

  use_skill :zoat_holoflux, catalog: "catalogs/skills.zoat"
  inquire :user_topic
  deep_understand :user_topic
  assess :understanding, for: :sufficiency
  explain :understanding
end
```

Deep Understanding is interpreted conversationally. Report unavailable skill dependencies and unresolved evidence.
