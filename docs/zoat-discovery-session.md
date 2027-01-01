# ZOAT discovery sessions

Crafted (c) 2027 by Zoatworks - Turning Complexity into Understanding

A discovery session interprets an intention and invites `:discovery_researcher` to find relevant assets and sources. The [agent catalog](../catalogs/agents.zoat) indexes the role and the [session catalog](../catalogs/sessions.zoat) indexes the session. Definitions are in the [catalog discovery module](../modules/catalogs/workflows/discovery.zoat). The [workflow catalog](../catalogs/workflows.zoat) retains `:discovery_session` as a compatibility reference.

## Start a session

```ruby
intention "Find resources to study observation"

session :discovery do
  invite :discovery_researcher
  explore :skills, :agents, :rags, :sources, :workflows, :modules
  discover :external_sources, when: :needed_and_authorized
  recommend :resources, :next_steps
end
```

This is conversational ZOAT notation. The invitation selects a role for the session. It does not start a separate agent process, install a skill or grant tool access.

## How discovery works

1. Read the [catalog index](../catalogs/index.zoat) and resolve relevant entries and aliases. Use available CLI lookup for exact matches when supported.
2. Search across relevant catalogs, including the [module catalog](../catalogs/modules.zoat). For catalog-specific tasks, use the [catalog workflows](../modules/catalogs/README.md). Follow external sources when requested or useful and authorized.
3. Compare relevance, authority and observed accessibility. Record source links, versions and missing evidence.
4. Recommend a short list and explain how the assets fit the intention. Wait for the user to select what to activate.

A catalog match does not establish access to its content. Report ambiguous matches and unverified access. Use the current LLM session and available tools; no dedicated search server or vector database is required.

## Example results

For a study of observation, candidates might include `:zoat_study`, `:krishnamurti_public` and `:philosophy_knowledge`. Their relevance depends on the question and accessible sources. A recommendation does not automatically apply these assets.

See [ZOAT sessions](zoat-sessions.md) for the session catalog and compatibility guidance.


## Session continuity

The discovery session uses the `discovery` lifecycle template in [the session catalog](../catalogs/sessions.zoat). Start recalls and assesses accessible session memory. End consolidates understanding and produces a portable checkpoint, saving it only to an authorized destination when storage is available. See [session lifecycle examples](zoat-sessions.md#discovery-lifecycle-template) for named sessions and resuming in another chat.

When ending discovery, the checkpoint can also retain the chat title and URL if known. These references are optional and do not enable automatic chat retrieval. See [conversation metadata](zoat-sessions.md#conversation-metadata).

Repeated end requests return an existing accessible checkpoint. If the session ended without one, the hook should attempt to create it from available context and report gaps. See [end behavior](zoat-sessions.md#ending-a-session-repeatedly).
