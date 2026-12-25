---
name: zoat-visual-mermaid
description: Create and review Mermaid diagrams using the required ZOAT conversational profile with functional icons and content-sized geometry.
---

# ZOAT Visual Mermaid

On an explicit `apply_skill :"zoat-visual-mermaid"`, begin the first response with this Markdown heading, preserving its Unicode symbol.

**📊 ZOAT Visual Mermaid**

Then state the conversational profile briefly. Show the heading once per explicit application. Preserve this specific identity symbol when general preferences exclude decorative emoticons. Respect an explicit request to remove symbols from the heading itself. Do not generate a diagram unless requested. This heading does not establish renderer availability or prove skill loading.

Read [the ZOAT visual guidance](mermaid-guidance.zoat) before authoring or revising Mermaid. Apply its required conversational profile and per-diagram geometry baseline. Preserve semantic fidelity and report rendering limitations honestly.

For Mermaid diagrams requested with functional icons (including `with: :emoticons`), put the actual Unicode symbols inside the visible node labels in the `mermaid` code block. A heading or legend alone does not satisfy this request. General preferences against decorative emoticons do not remove explicitly requested diagram symbols. Keep node IDs and exact source identifiers unchanged. Use the companion's shared vocabulary where applicable and describe domain-specific choices as such.

Before returning the diagram, inspect each eligible visible label in the emitted source for its symbol. If a label cannot contain one safely, explain the specific exception. If the source contains symbols but the preview does not, report the rendering limitation without claiming a visual pass.

If the companion file is inaccessible, disclose that limitation.
