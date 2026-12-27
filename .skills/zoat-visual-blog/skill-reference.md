---
name: zoat-visual-blog
description: >
  Jekyll publishing adapter for Mermaid diagrams. Keeps standard `mermaid`
  fences during local authoring and VS Code preview, converts them to
  `mermaid!` only for Jekyll publication, and NEVER redesigns diagrams.
---

# Jekyll Mermaid Publishing

## Default publishing behavior

This is a **Jekyll destination adapter**, not a Mermaid appearance profile. Use only when the requested destination is Jekyll; do not apply Jekyll fences in normal ChatGPT, GitHub or VS Code Markdown outputs. In a Jekyll post containing Mermaid, preserve the authored diagram body verbatim, add `mermaid: true` to valid YAML front matter, and change only opening `mermaid` fences to `mermaid!` in the publication output. Mermaid appearance defaults to `:semantic` in `zoat-visual-mermaid`, with `:conversational` as an explicit profile.

## Critical separation

This skill does **not** visually refactor Mermaid.

If the user asks to:

- improve Mermaid appearance;
- normalize Mermaid;
- apply Mermaid visual standards;
- make diagrams consistent;

first apply:

```text
zoat-visual-mermaid
```

Then use this skill only for Jekyll packaging.

## Purpose

Author locally with:

````markdown
```mermaid
...
```
````

Publish to Jekyll with:

````markdown
```mermaid!
...
```
````

Only the opening fence changes.

## Front matter

If Mermaid blocks exist, require:

```yaml
mermaid: true
```

## Conversion contract

At publication time:

1. find plain ` ```mermaid ` opening fences;
2. convert them to ` ```mermaid! `;
3. preserve Mermaid body exactly;
4. preserve closing fence exactly;
5. preserve wrappers;
6. preserve colors;
7. preserve emoji;
8. preserve graph topology;
9. preserve natural height;
10. preserve node labels and classes.

## References

In a Jekyll post References section:

- use explicit Markdown links;
- make URLs clickable;
- keep source title and author readable.

Example:

```markdown
- Viktor S. Grebennikov, *My World*, Chapter 5:
  [English translation PDF](https://example.org/source.pdf)
```

## Publication validation

Check:

- `mermaid: true` exists;
- no plain `mermaid` fence remains in publication output;
- Mermaid body was not modified;
- wrappers remain intact;
- reference URLs are clickable.

## Do not

- redesign diagrams;
- add or remove colors;
- add or remove emoji;
- change direction;
- normalize height;
- change node shapes;
- change edge semantics.
