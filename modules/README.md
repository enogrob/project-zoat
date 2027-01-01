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
| [Research](research/README.md) | Research papers and bibliographic metadata |
| [Games](games/README.md) | Mega-Sena analysis and guided ticket generation |

## Discovery and references

Start with [the module catalog](../catalogs/modules.zoat). The source, RAG, agent, group, session and workflow catalogs retain identifiers for discovery. An entry with a `definition:` path refers to the declaration of the same kind and identifier in that file. Paths are relative to the repository root. Read the declaration before interpreting it.

Catalogs index definitions in domain files, including agent groups and session templates. Skill packages remain in their existing skill directories. A module can reference them across domains. Catalog entries and workflows do not grant access or execute actions. Hosts must resolve bindings and permissions.

David Bohm and the Zoatworks blog have no configured source in this repository. Supply authorized sources when using those entries.

## Validation

From the repository root, run `python3 modules/catalogs/tests/run_all.py` to run the Python structural suites and Ruby module tests. Ruby must be installed for the full run. Use `python3 modules/catalogs/tests/run_all.py --python-only` to explicitly skip Ruby.

Tests remain in their domain folders. The runner discovers Python suites under `modules/*/tests/` and Ruby files matching `*_test.rb` under `modules/`. These checks cover structure and references. Host execution and semantic scenarios require separate validation.

See the [live acceptance tests](catalogs/tests/live_acceptance.md), [recorded results](catalogs/tests/live_results.md), and [regression guide](catalogs/tests/README.md) for the local hook and limitations.
