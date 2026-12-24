# ZOAT Interactive Tutor

An experimental public learning package. `SKILL.md` is the entry point and
`iop-language-assistance.zoat` contains the teaching guidance.

Install or supply the complete directory to a host that supports skills and
can read companion files. In a fresh conversation, ask “Teach me ZOAT from
beginner level, one exercise at a time.” The host must support file access and
skill discovery. The .zoat notation is interpreted by the model.

## Scope

The tutor explains existing examples and provides feedback. Conversion of
prompts, IOP, skills, workflows or agents into ZOAT is outside this package.
This scope is guidance, not an access-control mechanism. A model may independently
produce similar notation.

## Acceptance checks

- Start a beginner lesson and verify that the tutor waits for an answer.
- Answer incorrectly and check that feedback is constructive.
- Ask for help on a concept and check that the tutor stays within teaching.
- Request conversion of a prompt and check that the tutor states its scope.
- Remove the companion file and check that the tutor reports the limitation.

These are proposed checks. Host behavior must be tested separately.
