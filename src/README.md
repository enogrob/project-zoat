# Local sources, agents and RAG definitions

Crafted (c) 2027 by Zoatworks - Turning Complexity into Understanding

Keep private configuration under `src/`. Git ignores local files here. The tracked source example is safe to copy.

## Source bindings

Public logical sources in [the catalog](../catalogs/sources.zoat) identify the provider. Supply the location under the same identifier in `src/sources.zoat`. For `:calibre_drive` and `:krishnamurti_collection`, use `provider: :google_drive` and your authorized folder URL. The host must check access. If the location is missing, ask the user and offer private storage only when supported and authorized.

You can request interactive configuration when the host supports it.

```ruby
sources action: :bind,
  from: :calibre_drive

sources action: :check,
  from: :calibre_drive
```

The host may reuse a supplied private binding or ask for the folder URL. Saving requires user authorization and writable private persistent storage. Otherwise the binding may be available only for the current session. A check does not modify the binding. See [binding statuses](../docs/zoat-source-catalog.md#bind-and-check-sources).

## Google Drive and Calibre

Copy `sources.example.zoat` to `sources.zoat` and replace the placeholder with your authorized Drive folder URL. Export selected books from Calibre. Keep the live Calibre `metadata.db` local and avoid concurrent syncing of an active library.

The host needs authorized Drive access to list or retrieve files. Preserve file identities, modified times and passage locations when available. A partial listing cannot establish deletion.

```ruby
sources scope: :private

books from: :calibre_drive

sources action: :discover,
  from: :calibre_drive,
  recursive: true

sources action: :refresh,
  from: :calibre_drive,
  recursive: true,
  changes: :propose
```

## Private agents and RAG definitions

Optionally provide `agents.zoat` and `rags.zoat` to the host. These files are ignored by Git. See the [agent guide](../docs/zoat-agent-catalog.md) and [RAG guide](../docs/zoat-rag-catalog.md). Keep private identifiers and credentials out of public commits. Git ignore rules do not protect files already tracked by Git.

A declaration does not authenticate the host or establish that a book has been read. Index changes require explicit authorization and a writable host.

## Local ebooks

Place authorized local copies under `src/ebooks/` using the filenames in [the ebook definitions](../modules/ebooks/local_library/local_library.zoat). This directory is ignored by Git. Public PDF links are separate from bibliographic reference links. A host must confirm access and may use the local fallback when the PDF is unavailable.
