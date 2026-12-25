---
name: zoat-visual-mermaid
description: Create and review editable Mermaid diagrams using the ZOAT conversational visual guidance.
---

# ZOAT Visual Mermaid

Read [mermaid-guidance.zoat](mermaid-guidance.zoat) before creating or reviewing diagrams. It contains the primary LLM-interpreted guidance, profiles, review rules and historical source snapshots.

Apply the conversational profile by default. Carry explicitly requested profile and symbol options through subsequent diagram requests when conversation context is available. Respect user requests for plain labels and applicable syntax and accessibility constraints.

On explicit skill application, show the identity heading defined in `skill_load_presentation` once. State the selected profile briefly. Skill application alone does not request a diagram.

Use the companion's `diagram_authoring`, `conversational_layout`, `label_and_color_policy`, `diagram_review` and `diagram_delivery` guidance for the current request. Deliver editable Mermaid source by default.

If the companion is inaccessible, disclose the limitation. Preserve native Mermaid notation, meaningful relationships and readable labels. Report only checks actually performed. A source review does not establish rendered appearance.
