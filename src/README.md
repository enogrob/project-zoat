# Local sources

Use this directory for private ZOAT source configuration. The public example is safe to copy. All other files under `src/` are ignored by Git.

## Google Drive and Calibre

1. Export the desired books from Calibre to a folder in your private Google Drive. Check that you have permission to store and use them there.
2. Copy `sources.example.zoat` to `sources.zoat` in this directory.
3. Replace the placeholder with the Drive folder ID or URL. Keep this configuration local.
4. Connect an authorized Google Drive host integration and request the source by name. The host must list or retrieve the selected files and parse their content when supported.
5. Record the file ID, edition, revision or modified time, and passage location when available. Report inaccessible files and unsupported formats.

Keep the active Calibre `metadata.db` local. Export a catalog or selected books for Drive access. Avoid concurrent syncing of a live Calibre library.

## Privacy and access

The example declares a resource. It does not grant access or prove that any book was read. Use the host's existing authorization flow. Never commit credentials, private folder IDs, book files or private reading notes to the public repository. Git ignore rules do not protect files already tracked by Git. Check `git status --ignored` before committing.

The `src/` directory is local to each checkout. The tracked files here document the convention; no private collection is included.
