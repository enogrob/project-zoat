# Ebooks

Calibre uses a private host binding. The local library uses the existing ebooks_library profile and registered sources. Check edition access and rights before reading.

Local ebook files are stored in [sources/](sources/). Paths in the local library definition are relative to the repository root.

## Definitions

- [calibre.zoat](calibre.zoat)
- [local_library.zoat](local_library.zoat)

Paths are registered in [the module catalog](../../catalogs/modules.zoat). These experimental declarations require a host to resolve sources and interpret workflows.

Domain-specific sources, RAG profiles, agents and workflows are declared in the linked files where applicable. Catalog entries with a `definition:` path point to the authoritative declaration. Shared profiles and skill files remain in their existing locations.

## Tests

From the repository root, run `python3 -m unittest discover -s modules/ebooks/tests`.
