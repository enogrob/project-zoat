# Rails Associations

Crafted (c) 2027 by Zoatworks - Turning Complexity into Understanding

[Workflow definition](associations.zoat)

The workflow explores association resolution using the association name, type, class name and foreign key. Supply model definitions when available. The inquiry identifies missing details when understanding is insufficient. The checkpoint records the understanding and its uncertainties.

## Workflow

```ruby
workflow :rails_associations do
  intention "Understand Rails association resolution"

  inquire :association_name, :association_type,
    :class_name, :foreign_key

  understand :association_resolution

  assess :understanding, for: :sufficiency

  inquire :missing_details, when: :insufficient

  explain :understanding, as: :checkpoint
end
```

The expressions describe a conversational inquiry. Inspect the actual model definitions before asserting how a particular association resolves.
