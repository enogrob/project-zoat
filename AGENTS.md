# Repository instructions

When editing documentation anywhere in this repository, follow
[docs/AGENTS.md](docs/AGENTS.md). Write prose in English and apply the relevant
ZOAT visual guidance. Use the canonical Mermaid defaults, including the
conversational profile, semantic symbols and 13px font. Use visual text and
rich components where they clarify meaning.

Run `python3 modules/catalogs/tests/run_all.py` after documentation or catalog
changes. If catalog definitions change, refresh the generated visual inventory
with `python3 modules/catalogs/update_visual_inventory.py`. Report any checks
that could not be performed.
