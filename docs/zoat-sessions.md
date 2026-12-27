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
