# Local sources, agents and RAG definitions

Keep private configuration under `src/`. Git ignores local files here. The tracked source example is safe to copy.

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
