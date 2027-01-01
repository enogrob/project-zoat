# ZOAT sessions

The [session catalog](../catalogs/sessions.zoat) describes reusable conversational contexts. Sessions select guidance and roles for the current conversation. They do not create a runtime, start separate agents or grant permissions.

## Available sessions

| Session | Purpose | Guidance |
| --- | --- | --- |
| `:discovery` | Find and assess assets and sources | Invite `:discovery_researcher`; wait for user selection |
| `:study` | Develop understanding interactively | Follow `:zoat_study`; wait for each learner response |
| `:editorial` | Develop source-grounded posts | Use `:zoat_blog_editor` and `:blog_post_creation` when relevant |
| `:review` | Review an asset or its evidence | Select the relevant reviewer and report findings |

## Use a session

```ruby
intention "Find resources for a post about observation"

session :discovery do
  invite :discovery_researcher
end
```

A workflow can refer to a session with `use_session :discovery, catalog: "catalogs/sessions.zoat"`. The blog workflow retains its own editorial history and author approval boundaries. Earlier references to `:discovery_session` resolve through a compatibility entry in the workflow catalog.

Session declarations describe behavior in the current conversation. Consult the referenced skill or workflow for its detailed protocol. Ask for a target when review or study lacks one. Access to sources, tools and persistent state depends on the host and authorization.

## Discovery and workflow boundaries

```mermaid
%%{init: {"theme":"base","themeVariables":{"fontSize":"13px"},"flowchart":{"nodeSpacing":36,"rankSpacing":44,"padding":8}}}%%
flowchart TD
    I(["🎯 User intention"]) --> D(["💬 Discovery session"])
    D -->|invites| R(["🧠 Discovery researcher"])
    R -->|consults| C[Project catalogs]
    R -.->|when useful and authorized| X[External sources]
    C --> A[Assess candidates]
    X --> A
    A --> P[Recommendations]
    P --> U[User selection]
    U -.->|may inform| W[Workflow]
```

The session can recommend assets for a workflow such as blog creation. Selecting an asset does not establish tool access, execution or publication approval.


## Discovery lifecycle template

The catalog declares `session_template :discovery` with start and end hooks. The existing `session :discovery` uses it. The template describes conversational behavior and does not install a runtime.

A named session can use the template in the following proposed conversational form.

```ruby
session :zoat_architecture, from: :discovery do
  intention "Understand ZOAT architecture"
end

session :zoat_architecture, on: :start
```

At start, `recall :session_memory` looks for a checkpoint bound to the named session in accessible context or an explicitly authorized storage location. Assess its scope, evidence and freshness before continuing. If none is accessible, report that and start fresh or request the checkpoint. A private chat URL is a reference and does not grant access to its contents.

```ruby
session :zoat_architecture, on: :end
```

The end hook consolidates understanding, decisions and evidence, records unknowns and next steps, and produces a portable checkpoint. Save it only when the user has authorized the destination and a suitable storage capability is available. Report whether it was saved or only produced in the conversation. Keep private session data out of the public project.

A checkpoint should include the session identity, intention, consolidated understanding, decisions, evidence references, unknowns and next steps. Record its version and location when available. To resume in a new chat, supply the checkpoint or an authorized accessible location and request the named session start. The session name alone does not guarantee cross-chat retrieval.

The template and lifecycle expressions are experimental conversational conventions. They do not establish automatic persistence, registered commands or a verified cross-chat integration.


## Conversation metadata

A checkpoint may include the originating chat title and URL as optional provenance. These are separate from the ZOAT session identifier. Capture them only when supplied by the user or reliably exposed by the host. Omit unavailable fields; never invent a title or chat ID. A URL does not grant access to the conversation or store its checkpoint.

```ruby
checkpoint :zoat_architecture do
  version 1
  session :discovery

  conversation do
    title "ZOAT Architecture Discovery"
    uri "https://chatgpt.com/c/CHAT_ID"
  end
end
```

The values above are placeholders. Replace them with the actual title and URL if available. When a session spans chats, retain each known conversation reference with its checkpoint version. Keep this metadata private when appropriate. Restoring the checkpoint still requires the checkpoint content or an authorized storage location.


## Ending a session repeatedly

The discovery end hook should be idempotent. Generate a portable checkpoint before closing an active session. If an ended session already has an accessible checkpoint, return it without creating or saving another copy. If it has no checkpoint, attempt to reconstruct one from available context and report missing evidence. If generation fails, report the failure and leave an active session open unless the user explicitly requests closure without a checkpoint.

`:status` remains read-only. A checkpoint generated in chat is not a confirmed external save. Saving requires an authorized destination and an available storage capability. The catalog expresses conversational guidance and cannot enforce these guarantees as a runtime.


## Optional GitHub-backed memory

A private GitHub repository can hold session checkpoints. Configure a binding in private storage and provide it to each conversation, or make it available through an authorized host. A session name alone cannot discover a private binding.

```ruby
memory_binding :zoat_architecture do
  provider :github
  repository "OWNER/PRIVATE_REPOSITORY"
  branch "main"
  path "sessions/zoat_architecture.zoat"
end
```

Replace the placeholders with an existing repository you authorize for checkpoint reads and writes. Keep the binding private. The notation is a request for the host to use its GitHub tools, and does not install a connector or grant access.

At `:start`, resolve the binding, read the exact path and branch, and restore the checkpoint after checking its identity and evidence. If the file is absent or inaccessible, report the distinction and use a supplied checkpoint or start fresh. Never assume a failed read means the file is absent.

At `:end`, output the complete portable checkpoint. If the binding authorizes writing, read the current file revision, then create the file if confirmed absent or update it using its current SHA. On a conflict, report it and reread before deciding how to proceed. Verify the resulting content with a read and report the saved revision. If writing or verification fails, preserve the portable output and report the failure. Repeated ends return the existing checkpoint and do not write again unless state changed and a new save is authorized.

Use Git history for versions of the checkpoint file. Keep secrets out of checkpoint contents. Test by ending a session, confirming the write and read-back, and starting a new chat with the same binding. A successful read in the new chat establishes retrieval for that test.


## Binding resolution and cross-chat verification

A checkpoint in GitHub and the information needed to locate it are separate. A new chat may have neither the binding nor access to the prior conversation. The session name alone cannot identify a private repository.

At start, prefer an explicitly supplied binding. Otherwise consult an authorized host registry if one is actually available. A registry is an optional host capability, not a service installed by ZOAT. Do not publish private mappings in the public project. If resolution fails, report `binding_unavailable` and request the binding or a portable checkpoint. Do not report a GitHub restore based on conversation context alone.

For a resolved binding, read the exact repository, branch and path. Validate the checkpoint identity and report the observed version and file revision before restoring its contents. Distinguish access failure from an absent file. Report whether the read happened during start or was a later explicit request.

To test, save and verify a checkpoint, then start a new chat with the binding or with an authorized registry available. Request session start without supplying checkpoint content. Pass only if the start response is backed by an actual GitHub read and restores the saved intention and decisions. A successful later manual read confirms access and content, and leaves automatic startup unverified.
