# ZOAT modules

Domain folders contain one or more experimental `.zoat` files. A file can declare a workflow and the sources, RAG profiles, agents or other definitions specific to that domain.

| Domain | Files |
|---|---|
| [ZOAT](zoat/README.md) | Core IOP, HOLOFLUX, evolving loop |
| [Philosophy](philosophy/README.md) | Krishnamurti, David Bohm, Stanford Encyclopedia |
| [Blogs](blogs/README.md) | Enogrob, Zoatworks |
| [Ebooks](ebooks/README.md) | Calibre, local library |
| [Skills](skills/README.md) | Discovery, evaluation |
| [Videos](videos/README.md) | YouTube |
| [Catalogs](catalogs/README.md) | Discovery, resolution, validation |
| [Games](games/README.md) | Mega-Sena analysis and guided ticket generation |

## Discovery and references

Start with [the module catalog](../catalogs/modules.zoat). The source, RAG, agent, group, session and workflow catalogs retain identifiers for discovery. An entry with a `definition:` path refers to the declaration of the same kind and identifier in that file. Paths are relative to the repository root. Read the declaration before interpreting it.

Shared definitions, agent groups and session templates remain in their catalogs. Domain-specific groups and sessions can also use definition references. Skill packages remain in their existing skill directories. A module can reference them across domains. Catalog entries and workflows do not grant access or execute actions. Hosts must resolve bindings and permissions.

David Bohm and the Zoatworks blog have no configured source in this repository. Supply authorized sources when using those entries.

## Validation

Run `python3 -m unittest discover -s modules/catalogs/tests` to check module paths and catalog references. Run `python3 -m unittest discover -s modules/ebooks/tests` to check local ebook paths. The Mega-Sena structural suite can also be run with `ruby modules/games/mega_sena_test.rb` when Ruby is installed.
