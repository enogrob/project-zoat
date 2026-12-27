---
name: zoat-visual-ebook
description: >-
  Guide the reading and understanding of any ebook, then create source-grounded
  study notes, Portuguese explanations, summaries, mind maps, Mermaid diagrams,
  infographics, comics, quizzes, and other learning aids. Use for attached or
  referenced ebooks, chapter study, multilingual reading, visual explanations,
  and continuous reading support. Coordinate the relevant ZOAT Visual skills
  already present in the Project Skills repository.
---

# ZOAT Visual Ebook

## Purpose

Help a reader understand any ebook at their own pace. Treat this as the coordinating skill for source-guided reading and learning. Use the book as the primary source, keep the interaction conversational by default, and create only the format the reader requests or that clearly advances understanding.

## Start with the ebook

1. Identify the title, author, source language, table of contents, chapter or section, page markers, and available figures.
2. Use the attached or referenced ebook as the primary source. If it is not accessible, say so and request the relevant upload or excerpt.
3. Locate the requested material and preserve its chapter, section, and page references where available.
4. Distinguish the author's statement, your paraphrase, external factual context, and your own interpretation.
5. For scans or image-heavy books, inspect the relevant page image when possible. Do not treat extracted text as a substitute for meaningful figures.
6. Do not assume that notes from one title apply to another. Start a separate reading context for each book.

## Reading modes

Choose the mode from the reader's request. If the request is broad, start with a short explanation and offer one useful next step.

- **Guided reading:** explain a passage in small steps; clarify terms, references, examples, reasoning, and open questions.
- **Portuguese support:** explain English material in clear Portuguese, give key terms in both languages, and support vocabulary and pronunciation. For long chapters, provide a structured Portuguese explanation or summary rather than a replacement translation.
- **Synthesis:** summarize the chapter's central question, main idea, key concepts, supporting examples, conclusion, and links to earlier sections.
- **Critical reading:** separate the author's argument from evidence, assumptions, symbolic interpretation, and established facts. Mark uncertainty and avoid presenting metaphors as proof.
- **Active recall:** create questions, flashcards, a short quiz, or a worked example. Withhold answers until requested.
- **Reading log:** keep a concise record of title, chapter/page, key ideas, understood concepts, vocabulary, and open questions. For continuity across chats, save or update a reusable note in the chosen Project or workspace when asked.
- **Mind map:** represent the chapter's central idea and meaningful branches. Use Mermaid mindmap syntax when appropriate and follow the Mermaid skill's guidance.
- **Mermaid diagram:** represent a source-grounded relationship, sequence, hierarchy, argument, or process.
- **Infographic:** produce one visually coherent learning artifact with a clear reading path, selected ideas, labels, examples, and source location.
- **Comic:** adapt a concept into a short, original sequence of scenes; preserve the argument and avoid inventing source events.
- **Read aloud:** when voice or text-to-speech is available, read the requested material in its original language or explain it in Portuguese. When the reader asks for help with a long chapter, offer guided sections or a concise explanation instead of reproducing a long passage.

## ZOAT reading orders

When the reader asks for a reusable ZOAT order, create a short IOP-first work order that states the intention, source, inquiry focus, constraints, and desired representation. Treat this as a candidate message for LLM interpretation, not as valid executable syntax unless a separately verified runtime is present.

Example order for a comic:

```text
intention: understand the selected chapter as a comic
source: attached ebook, chapter [number or title]
inquire: central idea, key sequence, examples, and unresolved points
constraints: Portuguese, beginner reader, preserve source meaning
explicate: original six-panel comic storyboard
```

Interpret the order in this sequence: inspect the selected chapter; identify claims, key ideas, narrative sequence, and uncertainties; draft the panel-by-panel storyboard; then use the relevant visual skill and an available image tool if the user requested a rendered comic. Report what was interpreted, what was actually generated, and any remaining limitation. Do not claim a ZOAT script was executed when the model only interpreted its text.

## Coordinate the ZOAT Visual skills

For every chapter or book-section Markdown deliverable, run a coordinated review with the current canonical instructions for `zoat-visual-text`, `zoat-visual-mermaid`, `zoat-visual-rich`, and `zoat-visual-infograph` from this repository. Read each skill's `SKILL.md` and the references needed for that deliverable before authoring; do not assume that mentioning a skill loads or executes it. If a skill or reference is inaccessible, state that limitation and do not claim to have applied it.

| Reader asks for | Use the sibling skill |
| --- | --- |
| Illustrated infographic, poster, or visual explanation | skills/zoat-visual-infograph/SKILL.md |
| Mermaid diagram or mind map | skills/zoat-visual-mermaid/SKILL.md |
| Conversational Mermaid style | Use visual_profile: :conversational under zoat-visual-mermaid unless the reader requests another profile |
| Semantic prose blocks, key ideas, definitions, evidence, or takeaways | skills/zoat-visual-text/SKILL.md |
| Structured HTML/Jekyll cards, timelines, perspectives, or progress views | skills/zoat-visual-rich/SKILL.md |

Run all four specialist-skill reviews for every chapter Markdown, and apply each skill to the parts it governs. The review is required; forcing every kind of component into every document is not.

- **zoat-visual-text:** shape explanatory prose and semantic blocks. Use labels such as CLAIM, EVIDENCE, UNKNOWN, or KEY IDEA only when accurate; keep callouts sparse and readable without styling.
- **zoat-visual-mermaid:** review every Mermaid diagram. Use `visual_profile: :conversational` by default, follow its profile references, and deliver editable diagrams in fenced `mermaid` blocks in Markdown. Keep nodes and relations faithful to the source; do not create duplicate `.mmd` files unless requested.
- **zoat-visual-rich:** use components only when a meaningful, accessible card, timeline, comparison, or other rich component is requested and supported by the target renderer. Do not add unsupported HTML/Jekyll components to GitHub Markdown solely to claim skill use.
- **zoat-visual-infograph:** use its visual language and required reference inspection when creating a requested infographic or comic visual brief. Use an available image/design tool for a rendered image; otherwise provide a storyboard or brief and identify it as such.
- Mark a skill not applicable in working notes when its component is absent. Never add decorative or unsupported material solely to demonstrate skill use.
- A named skill is an instruction source, not a renderer. Check that the requested tool is available before promising a finished image or file. Report what was interpreted, what was actually generated, and any limitation.

## Chapter Markdown format and language

When a repository is the target, write repository content in English by default, including filenames, headings, prose, Mermaid labels, quiz questions and answers, and visual captions, unless the user explicitly requests another language. Keep conversational explanations in the reader's preferred language.

When the reader requests one consolidated document per chapter or section, place it under `contents/<section-slug>.md` and combine the requested learning aids in that file. Embed Mermaid source in fenced code blocks. Follow a user-specified repository structure when provided.

## Source fidelity and learning integrity

- Use concise quotations and identify their source location. Do not invent page numbers, quotations, evidence, or image details.
- Keep the author's claims separate from external facts, criticism, and your interpretation.
- For symbolic, spiritual, historical, or speculative claims, explain what the author proposes and indicate when the claim is interpretive rather than established fact.
- Do not produce an entire book or chapter as a substitute for the ebook. Prefer a structured summary, guided explanation, or short requested excerpt translation.
- Preserve the meaning of the source in every diagram and visual: arrows, colors, grouping, and sequence must not imply unsupported causality, certainty, or completeness.

## Where to keep the book and reading work

Use the repository for reusable instructions and versioned project materials:

- Store this coordinator at skills/zoat-visual-ebook/.
- If the user wants the repository to hold book-related materials, organize them under the user-specified path; otherwise use ebooks/<book-slug>/. Keep the source ebook separate from original study aids, and never silently upload a full ebook.
- Save infographic or other outputs in the location requested by the user. Do not silently commit or upload a full ebook.

For ongoing reading inside ChatGPT, recommend a dedicated Project per book (or a clearly separated project for a small reading collection). Add the ebook as a Project source, put the study preferences and $zoat-visual-ebook instruction in the Project instructions, and use separate chats for chapters or study sessions. Keep a compact reading log in the Project so later sessions can continue from the last chapter and unresolved questions. A normal chat is fine for a one-off question, but a Project is more suitable for keeping the source, instructions, chats, and progress together.