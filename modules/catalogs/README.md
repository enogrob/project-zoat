# Catalogs

Crafted (c) 2027 by Zoatworks - Turning Complexity into Understanding

This module describes discovery, resolution and validation of ZOAT catalogs. The central [catalog registry](../../catalogs/index.zoat) and the catalogs it lists remain under `catalogs/`.

## Definitions

- [Discovery](workflows/discovery.zoat) finds relevant entries and waits for selection.
- [Resolution](workflows/resolution.zoat) follows identifiers, aliases and repository-relative definition paths.
- [Validation](workflows/validation.zoat) checks references and reports unverified checks.

These are experimental, host-interpreted workflows. Reading a catalog does not activate a skill, execute an agent or grant access. The [discovery session](../../catalogs/sessions.zoat) provides the broader conversational context.

## Tests

From the repository root, run `python3 -m unittest discover -s modules/catalogs/tests`.

To run all discovered domain suites, including Ruby tests, use `python3 modules/catalogs/tests/run_all.py` from the repository root. Use `--python-only` to skip Ruby explicitly.

- [Discovery session and role](workflows/discovery.zoat)
- [Review session](workflows/validation.zoat)

## Example Markdown views

Edit the domain example’s ZOAT file, then run `python3 modules/catalogs/update_example_views.py` from the repository root. Use `--check` to verify the copyable Markdown views without writing files. Each example folder contains a matching ZOAT and Markdown file. Additional skill or runtime files stay alongside the example.
