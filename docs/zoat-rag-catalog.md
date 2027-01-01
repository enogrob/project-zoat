# ZOAT RAG Catalog

Crafted (c) 2027 by Zoatworks - Turning Complexity into Understanding

See the [catalog organization and resolution guide](zoat-catalogs.md).

A named RAG definition describes retrieval-augmented generation over a source collection. A source identifies material, an agent describes a specialized role, and a RAG definition describes retrieval for a collection. The host provides authentication, indexing and retrieval. These expressions are experimental semantic guidance.

## Browse

```ruby
rags

rags scope: :builtin

rags scope: :private

rags :html_collection
```

The [built-in catalog](../catalogs/rags.zoat) indexes RAG definitions. Follow each `definition:` path from the repository root to read the named declaration. Shared profiles live in [ZOAT RAG profiles](../modules/zoat/resources/rag_profiles.zoat), while domain collections live in their respective modules. Private bindings can be provided in `src/rags.zoat`, which is ignored by Git. Listing a profile does not create an index or establish access.

## Krishnamurti collection

The [RAG catalog](../catalogs/rags.zoat) points to [the Krishnamurti definition](../modules/philosophy/krishnamurti/krishnamurti.zoat), which defines `:krishnamurti` using the `:html_collection` profile and the source identifier `:krishnamurti_collection`.

```ruby
rags :krishnamurti

list :talks, rag: :krishnamurti

list :ebooks, rag: :krishnamurti
```

The logical source is declared in [the source catalog](../catalogs/sources.zoat) with `provider: :google_drive`. Its private location can be supplied in `src/sources.zoat` using the same identifier.

```ruby
source :krishnamurti_collection,
  provider: :google_drive,
  uri: "https://drive.google.com/drive/folders/FOLDER_ID",
  type: :book_catalog,
  format: :html
```

The host first resolves the RAG source identifier, then looks for its location in an explicitly provided private catalog or host binding. If missing, ask the user for the folder URL. Offer to save it privately only when the host supports writable persistent storage and the user authorizes saving. Otherwise use the location for the current session. Do not assume access across sessions or hosts.

Select the authorized Google Drive connector for `provider: :google_drive` and verify access to the bound folder. Report missing connectors, permissions or ambiguous bindings. Never store credentials in the catalog. The notation describes host behavior and does not install a runtime. A duplicate `src/rags.zoat` definition is unnecessary.

## Check a binding before listing

```ruby
sources action: :check,
  from: :krishnamurti_collection

list :talks,
  rag: :krishnamurti,
  where: { year: 1949 }
```

The host resolves the RAG to its logical source and checks the private location using the authorized connector. If the location is missing, request it with `sources action: :bind, from: :krishnamurti_collection`. Saving requires authorization and private persistent storage. A configured location alone does not verify access. See [source binding statuses](zoat-source-catalog.md#bind-and-check-sources).

## Define a collection

For additional collections, bind a reusable profile in `src/rags.zoat`.

```ruby
rag :my_html_collection do
  profile :html_collection
  source :my_private_source
  include :talks, :ebooks
  preserve :title, :date, :chapter, :source_uri
  require :authorized_access
end
```

## Select an agent and a RAG

Use `agent:` for a role and `rag:` for a named retrieval collection.

```ruby
intention "Explore Krishnamurti's discussion of attention"

inquire :attention,
  agent: :reader,
  rag: :krishnamurti

assess :understanding, for: :sufficiency

explain :understanding,
  as: :summary,
  with: :references
```

An agent can also work directly with a source.

```ruby
inquire :request_routing,
  agent: :reader,
  from: :rails_guides
```

A RAG can be selected without an agent.

```ruby
inquire :attention, rag: :krishnamurti

ask "What is attention?",
  rag: :krishnamurti,
  agent: :reader
```

`ask` is a concise request for an answer with references when available. `from:` selects a direct source. When both `rag:` and `from:` are supplied, check that the source belongs to the RAG binding and report conflicts. Existing `using:` expressions remain interpretable in their original context. Prefer the explicit selectors for new examples.

## List and maintain collection contents

```ruby
list :talks, rag: :krishnamurti

list :ebooks, rag: :krishnamurti

search :attention, rag: :krishnamurti

index :collection, rag: :krishnamurti

refresh :collection, rag: :krishnamurti
```

Listing and searching require an authorized host. Indexing and refreshing request changes to an index and require explicit authorization and a writable host. Report partial listings, unsupported formats and missing access. Preserve document identity, version, passage location and source links when available. Never infer a deletion from a partial listing.

## Host boundaries

The host resolves source bindings and supplies ingestion, parsing, embeddings, storage and retrieval as available. A definition supplies no credentials or execution engine. Return grounded passages with provenance when retrieved. Mark unavailable content and unsupported checks as unverified.

## Calibre library

The `:calibre_library` profile supports browsing and retrieving ebooks from a Calibre export or a Drive folder. The built-in `:calibre` collection references `:calibre_drive` in the source catalog. Bind its location privately in `src/sources.zoat`.

```ruby
source :calibre_drive,
  provider: :google_drive,
  uri: "https://drive.google.com/drive/folders/FOLDER_ID",
  type: :book_catalog,
  format: :mixed
```

The host resolves this private location using the same binding flow as Krishnamurti. If it is missing, ask for the folder URL and offer private storage when supported. The host needs authorized access to the files and any exported metadata. Keep the active Calibre `metadata.db` local and avoid concurrent syncing of a live library.

```ruby
rags :calibre

list :ebooks, rag: :calibre

search :rails, rag: :calibre

inquire :request_routing,
  agent: :reader,
  rag: :calibre

ask "Which books discuss Rails routing?", rag: :calibre
```

The host may filter by title, author, tag or series when metadata is available. Listing can use the catalog without an embedding index. Passage search requires an available retrieval index or another supported search capability. Report formats that cannot be parsed and preserve edition and passage references when available.

## Blog history

The `:blog_history` collection describes retrieval from `:blog_source`, including post metadata, headings, passages and references. Preserve file paths and commit identities. Search and selective reads can serve as the initial host implementation. See the [Blog Editor guide](zoat-blog-editor.md) for an editorial discovery example.

## ZOAT and Ruby knowledge

`:zoat_knowledge` retrieves core documentation from `:zoat_core_docs`. Consult `:zoat_project_docs` directly for project conventions. `:ruby_dsl_reference` uses the versioned `:ruby_api` documentation. Use `:rails_guides` for Rails-specific examples. See the [Ruby DSL guide](zoat-ruby-dsl-guide.md).

Authorized GitHub or documentation reads can provide session-based retrieval without a separate vector host. Preserve commit or documentation version and section. For books, use `:calibre` only when the library binding and access are available. A catalog entry alone does not grant access or create an index.

## Project Gutenberg

The `:gutenberg` collection uses `:project_gutenberg` for public ebook discovery and selective chapter retrieval.

```ruby
search :kybalion, rag: :gutenberg

inquire :seven_hermetic_principles,
  agent: :reader,
  rag: :gutenberg,
  ebook_id: 14209
```

Confirm the selected edition before reading. Preserve the ebook URL, chapter and section in references. Direct authorized reads can support retrieval in the current session without a vector index. Automated catalog work should use the [official catalogs](https://www.gutenberg.org/ebooks/offline_catalogs.html) and follow the [access policy](https://www.gutenberg.org/policy/robot_access.html).

## Philosophy, books and research

| Collection | Source | Purpose |
| --- | --- | --- |
| `:philosophy_knowledge` | `:stanford_encyclopedia` | Read philosophy entries with section and archive references |
| `:book_discovery` | `:open_library` | Find works and editions |
| `:research_papers` | `:arxiv` | Read accessible preprints and record versions |
| `:reference_metadata` | `:crossref` | Verify DOI and bibliographic records |

```ruby
inquire :correspondence, agent: :reader, rag: :philosophy_knowledge

search :hermetic_philosophy, rag: :book_discovery

inquire :retrieval_augmented_generation, rag: :research_papers

search :doi, rag: :reference_metadata
```

These are conversational requests. Resolve accessible records and report limits. Metadata discovery does not establish full-text access. Preserve citations and check source-specific terms. Selective document reads can serve retrieval in the current session without a persistent vector index.

## Public Krishnamurti collection

`:krishnamurti_public` references the official `:krishnamurti_foundation` source. It supports selective discovery and reading of accessible articles, talks and free booklets. The existing `:krishnamurti` collection continues to resolve to its private Drive binding.

```ruby
intention "Understand observation in Krishnamurti's teaching"

inquire :observation,
  rag: :krishnamurti_public,
  agent: :reader

apply_skill :zoat_study
```

For example, [Reading the Book of Oneself](https://kfoundation.org/wp-content/uploads/2024/11/Krishnamurti-%E2%80%93-Reading-the-Book-of-Oneself.pdf) is a Foundation booklet. Preserve title, source URL and page or section when available. Check publication rights before reuse. Selective reads can support the current session without a persistent vector index.

## YouTube discovery and transcripts

`:youtube_videos` describes discovery of video, channel and playlist metadata. `:youtube_transcripts` describes retrieval of accessible caption or transcript passages. Use `:discovery_researcher` to select relevant videos and `:transcript_researcher` to inspect available transcripts.

```ruby
session :discovery do
  invite :discovery_researcher
  search :krishnamurti_observation, rag: :youtube_videos
end

inquire :observation, agent: :transcript_researcher,
  rag: :youtube_transcripts,
  video_id: "VIDEO_ID"
```

Replace `VIDEO_ID` with a selected video ID before reading. Preserve timestamps, language and caption provenance when available. Report missing transcripts. These definitions require no persistent vector index; tool access and paid calls remain subject to authorization.
