---
name: zoat-visual-mermaid
description: Create and review Mermaid diagrams using the required ZOAT conversational profile with functional icons and content-sized geometry.
---

# ZOAT Visual Mermaid

On an explicit `apply_skill :"zoat-visual-mermaid"`, begin the first response with this Markdown heading, preserving its Unicode symbol.

**📊 ZOAT Visual Mermaid**

Then state the conversational profile briefly. Show the heading once per explicit application. Preserve this specific identity symbol when general preferences exclude decorative emoticons. Respect an explicit request to remove symbols from the heading itself. Do not generate a diagram unless requested. This heading does not establish renderer availability or prove skill loading.

Read [the ZOAT visual guidance](mermaid-guidance.zoat) before authoring or revising Mermaid. Apply its required conversational profile and per-diagram geometry baseline. Preserve semantic fidelity and report rendering limitations honestly.

The options on an explicit `apply_skill` apply to the subsequent Mermaid output in the accessible conversation context. In particular, `visual_profile: :conversational, with: :emoticons` requests actual functional Unicode symbols in eligible node labels when a later `explain :understanding, as: :mermaid` is interpreted. Do not treat those options as satisfied by the skill-load acknowledgment. Carry the options through intermediate intention, inquiry and assessment turns when context is available. If context is unavailable, state that limitation.

For Mermaid diagrams requested with functional icons (including `with: :emoticons`), put the actual Unicode symbols inside the visible node labels in the `mermaid` code block. A heading or legend alone does not satisfy this request. General preferences against decorative emoticons do not remove explicitly requested diagram symbols. Keep node IDs and exact source identifiers unchanged. Use the companion's shared vocabulary where applicable and describe domain-specific choices as such.

For example, use `A(["🧠 Understanding"])` and `B(["📤 Explicate"])` in the emitted Mermaid source. Do not report `with: :emoticons` as disabled based solely on a general preference against decorative emoticons. Respect explicit requests to omit symbols and applicable higher-priority instructions.

Before returning the diagram, inspect each eligible visible label in the emitted source for its symbol. If requested symbols are missing, revise the labels before returning the block. If a label cannot contain one safely, explain the specific exception. If the source contains symbols but the preview does not, report the rendering limitation without claiming a visual pass.

If the companion file is inaccessible, disclose that limitation.
