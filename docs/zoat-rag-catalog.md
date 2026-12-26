# ZOAT RAG Catalog

A named RAG definition describes retrieval-augmented generation over a source collection. A source identifies material, an agent describes a specialized role, and a RAG definition describes retrieval for a collection. The host provides authentication, indexing and retrieval. These expressions are experimental semantic guidance.

## Browse

```ruby
rags

rags scope: :builtin

rags scope: :private

rags :html_collection
```

The [built-in catalog](../rags/catalog.zoat) contains reusable profiles. Private bindings can be provided in `src/rags.zoat`, which is ignored by Git. Listing a profile does not create an index or establish access.

## Krishnamurti collection

The [built-in catalog](../rags/catalog.zoat) defines `:krishnamurti` using the `:html_collection` profile and the source identifier `:krishnamurti_collection`.

```ruby
rags :krishnamurti

list :talks, rag: :krishnamurti

list :ebooks, rag: :krishnamurti
```

Provide `:krishnamurti_collection` in the private `src/sources.zoat` catalog, pointing to the authorized Google Drive folder. The public catalog contains no private folder URL. A duplicate `src/rags.zoat` definition is unnecessary. The host must resolve the source and supply retrieval access.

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

The `:calibre_library` profile supports browsing and retrieving ebooks from a Calibre export or a Drive folder. Bind the collection privately in `src/rags.zoat`.

```ruby
rag :calibre do
  profile :calibre_library
  source :calibre_drive
end
```

The local source catalog must define `:calibre_drive`. The host needs authorized access to the files and any exported metadata. Keep the active Calibre `metadata.db` local and avoid concurrent syncing of a live library.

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
