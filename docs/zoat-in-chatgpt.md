# ZOAT IN CHATGPT

## The AI-Native Language of Intent

![ZOAT in ChatGPT](../images/zoat-chatgpt-cover.png)

ZOAT is now available as a ChatGPT plugin for interactive exploration. The plugin brings the project's language guidance into a conversation, making it easier to experiment with Intent-Oriented Programming (IOP).

**[Open the ZOAT ChatGPT plugin](https://chatgpt.com/plugins/plugins_6b32b54c1b6481918228bb17287510ea)**

The inspected plugin release is version 0.3.0 and is currently private. Availability depends on your ChatGPT account's access.

## What is ZOAT?

ZOAT is an experimental AI-native semantic language for expressing intention, inquiry and evolving understanding through Ruby-shaped notation. IOP is the underlying paradigm. An LLM interprets the notation in context, while the host supplies available tools, permissions and persistence.

Ruby's expressive DSL tradition inspired the notation. A ZOAT expression does not itself run Ruby or install tools.

## Start in ChatGPT

1. Open the plugin link if your account has access.
2. Type `@ZOAT` in the message box and select the plugin from the suggestions.
3. Enter a request, such as “Enter ZOAT interactive mode.”
4. Ask a focused question or try the example below.

```ruby
intention "Understand Rails request routing"
inquire :routes, :controllers
understand :request_lifecycle
assess :understanding, for: :sufficiency
explain :understanding, as: :text
```

The [ZOAT Lang IOP Guide](https://github.com/enogrob/project-zoat/blob/main/docs/zoat-lang-iop-guide.md) offers a progressive learning path covering inquiry, evidence, sources, skills, collaboration and host governance.

## Three architectural layers

| Layer | Responsibility |
| --- | --- |
| Core IOP | Frames intention, inquiry, understanding and sufficiency. |
| AI Domain | Describes skills, sources, agents, RAG and related assets. |
| Host Realization | Supplies actual access, permissions, execution and storage where supported. |

These are conceptual responsibilities. A request for an action does not establish that the host performed it.

## HOLOFLUX and deep understanding

HOLOFLUX adds an experimental evidence-guided approach to inquiry. Deep understanding asks which unknowns matter, investigates accessible evidence, revises supported claims and retains unresolved gaps.

```ruby
intention "Understand how Rails routes an HTTP request"
deep_understand :request_routing
assess :understanding, for: :sufficiency
explain :understanding, as: :mermaid
```

The depth of inquiry depends on available evidence. A change of perspective alone does not prove an improvement in understanding.

## The announcement DSL

The following script expresses the editorial workflow used to prepare this post. RAG names describe collections; the host must resolve sources and permissions. The cover and context options are proposed editorial instructions interpreted by the host, not guaranteed native commands.

```ruby
source :project_zoat,
  uri: "https://github.com/enogrob/project-zoat",
  ref: "main",
  catalog: "catalogs/skills.zoat"

apply_skill :zoat_lang_iop, from: :project_zoat
apply_skill :zoat_holoflux, from: :project_zoat
apply_skill :zoat_visual_infograph, from: :project_zoat

intention "Create a complete post announcing the ZOAT
  ChatGPT plugin and introducing ZOAT through deep understanding."

rags :zoat_knowledge
rags :blog_history
rags :ruby_dsl_reference

inquire :intent_oriented_programming, rag: :zoat_knowledge
inquire :zoat_architecture, rag: :zoat_knowledge
inquire :zoat_lang_iop_guide, from: :zoat_project_docs
inquire :ruby_dsl, rag: :ruby_dsl_reference
inquire :previous_zoat_announcements, rag: :blog_history

source :zoat_chatgpt_plugin,
  uri: "https://chatgpt.com/plugins/plugins_6b32b54c1b6481918228bb17287510ea"
inquire :plugin_capabilities, from: :zoat_chatgpt_plugin

deep_understand :zoat_chatgpt_announcement
assess :understanding, for: :sufficiency

explicate :understanding, as: :article
explicate :understanding, as: :infograph, with: :cover
explicate :understanding,
  as: :infograph, with: :context, for: :conclusion

assess :understanding, for: :sufficiency
```

The [RAG catalog](https://github.com/enogrob/project-zoat/blob/main/catalogs/rags.zoat) defines these profiles. Retrieving blog history and Ruby documentation requires the host to access the corresponding sources. The guide, HOLOFLUX guidance and plugin metadata informed this article.

## Conclusion

ZOAT offers a way to make the purpose of an AI conversation explicit and to refine understanding through inquiry. HOLOFLUX supplies guidance for examining evidence and unknowns. The host remains responsible for actual capabilities and authorization.

![ZOAT in ChatGPT: architecture of Core IOP, AI Domain, Host Realization and ZOAT Interactive](../images/zoat-chatgpt-conclusion.png)

The illustration follows the [ZOAT architecture](https://github.com/enogrob/project-zoat#architecture). Agents may use skills, consult sources and use RAG profiles. RAG profiles reference logical sources. Core IOP and the AI domain request capabilities from the external host, which controls access. Interactive help and optional review support the representation. The connections are conceptual. The Intent Loop illustrates how an intention can guide understanding and assessment, with further inquiry when needed. Deep Understand requests the experimental HOLOFLUX profile to investigate consequential unknowns and revise supported claims. The diagram is a teaching view of these relationships.

Explore the [ZOAT repository](https://github.com/enogrob/project-zoat), the [Lang IOP Guide](https://github.com/enogrob/project-zoat/blob/main/docs/zoat-lang-iop-guide.md), and the [ChatGPT plugin](https://chatgpt.com/plugins/plugins_6b32b54c1b6481918228bb17287510ea).

*Crafted by Zoatworks — Turning Complexity into Understanding*

## Roberto Nogueira’s blog

<table>
  <tr>
    <td width="100">
      <a href="https://enogrob.github.io/about/"><img src="https://enogrob.github.io/assets/images/enogrob.png" width="90" alt="Roberto Nogueira"></a>
    </td>
    <td>
      <strong><a href="https://enogrob.github.io/">enogrob — Roberto Nogueira’s blog</a></strong><br>
      Software and Telecommunications Engineer<br>
      <a href="mailto:enogrob@gmail.com">enogrob@gmail.com</a>
    </td>
  </tr>
</table>
