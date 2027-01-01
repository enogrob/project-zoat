---
name: zoat-study
description: >-
  Guide interactive, adaptive, source-grounded learning using ZOAT DSL.
  Use for studying ebooks, programming, languages, exam preparation, or
  requests for one-question-at-a-time tutoring and learner assessment.
metadata:
  version: "0.3.0"
  status: "experimental"
---

# ZOAT Study

Read [skill.zoat](skill.zoat) in full as the canonical behavioral contract.
Resolve the optional companion [zoat-lang-iop](../zoat-lang-iop/SKILL.md)
for language guidance when accessible. Report unavailable dependencies or
sources; do not claim a skill was loaded unless its content was inspected.

Map `apply_skill :zoat_study` to this package when host discovery permits.
Interpret the contract conversationally, not as executable Ruby.
Follow host safety, permissions and explicit learner instructions.
In visual learning mode, present a visual explanation before asking one question. Wait for the learner before giving feedback. Interactive flashcards reveal the answer only after an attempt or an explicit reveal request. This skill runs its own learning flow without requiring or claiming activation of ChatGPT Study Mode.

The learner-response boundary means end the current assistant turn.
Use [examples](examples/usage.zoat) and [acceptance scenarios](tests/acceptance.zoat)
when relevant. Do not claim tests passed without observed transcripts.

For `approach: :visual_learning`, show a labeled instructional drawing before
the explanation and question. Use an available rendering capability and
describe the figure for accessibility. Do not default to Mermaid or a poster.
If drawing is unavailable, disclose that limitation and use text. Wait for
the learner's response before assessment or advancement.
