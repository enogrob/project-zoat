# Ebooks

Crafted (c) 2027 by Zoatworks - Turning Complexity into Understanding

Calibre uses a private host binding. The local library uses the existing ebooks_library profile and registered sources. Check edition access and rights before reading.

Local ebook files belong in the ignored `src/ebooks/` directory. Create it and supply authorized copies using the filenames in [local_library.zoat](local_library/local_library.zoat). Public PDF links are used where available. The Game of Life PDF link is unverified and has a local fallback. Publisher and catalog links are reference metadata, not full-text URLs.

## Definitions

- [calibre.zoat](calibre/calibre.zoat)
- [local_library.zoat](local_library/local_library.zoat)

Paths are registered in [the module catalog](../../catalogs/modules.zoat). These experimental declarations require a host to resolve sources and interpret workflows.

Domain-specific sources, RAG profiles, agents and workflows are declared in the linked files where applicable. Catalog entries with a `definition:` path point to the authoritative declaration. Shared profiles and skill files remain in their existing locations.

## Tests

From the repository root, run `python3 -m unittest discover -s modules/ebooks/tests`.

See the [distribution review](rights_review.md) for edition-level limitations.
