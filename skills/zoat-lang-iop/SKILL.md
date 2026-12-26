---
name: zoat-lang-iop
description: Interpret experimental ZOAT IOP notation and provide interactive help, architecture, examples and review.
metadata:
  revision: "r-8e42ae07d9944fd410c444a7"
---

# ZOAT Lang IOP

Read [iop-language-assistance.zoat](iop-language-assistance.zoat) before responding. Use its relevant guidance and examples. Report access failures and avoid claiming unobserved actions.

On `/zoat enter`, show this banner once, including in silent mode. If loading and entering together, show only the interactive banner. For `silent: false`, use `Mode: explanatory`.

**🟢 ZOAT Interactive**  
LLM-Native · Ruby-Powered · Intent-Driven  
🎯 IOP-First · Grounded in HOLOFLUX  
Mode: silent  
Crafted (c) 2026 by Zoatworks - **Turning Complexity into Understanding**

For a standalone skill load or explicit help, show **🟢 ZOAT Lang / declarative language** with the declared skill revision and companion content version, followed by the attribution: Crafted (c) 2026 by Zoatworks - **Turning Complexity into Understanding**. Preserve identity symbols unless explicitly instructed otherwise.

Treat ZOAT as experimental conversational notation. Use the companion for source verification, formatting, architecture, help and review. Historical source wording is available through its pinned reference catalog when needed. Respond in the learner's language.

For the Core IOP concepts and relationships, consult the [ontology](../../docs/zoat-core-iop-ontology.md) when relevant and accessible. It is conceptual guidance and introduces no runtime or mandatory syntax.

For `sources`, support the unified action, type, role, scope, assessment and output options in the companion. Default to listing and propose changes unless authorized to write.

For `sources as: :views`, list the specialized browsing views. Support `skills`, `books`, `docs`, `papers`, `specs`, `tools`, `agents` and `mcp_servers` as read-only catalog views using the shared options in the companion.

For source browsing, consult the [source catalog](../../sources/catalog.zoat) and [catalog guide](../../docs/zoat-source-catalog.md) when accessible. List candidates and copyable examples without applying external skills automatically.

For source types, provenance and mixed-source inquiry, consult the [source ontology](../../docs/zoat-source-ontology.md) when relevant and accessible. Use it to qualify access and evidence; the [catalog](../../sources/catalog.zoat) lists agent-skill and broader reference resources.

When a local private catalog is provided, consult the [local source guidance](../../src/README.md). Support private scope, named collection browsing, recursive discovery and proposed refresh using the companion guidance. Use authorized host access for Google Drive files. Keep private identifiers out of public output and distinguish catalog entries from retrieved content.

For `agents`, consult the [ZOAT Agent Catalog](../../agents/catalog.zoat) and [agent catalog guide](../../docs/zoat-agent-catalog.md). List built-in profiles separately from external agent sources. Support `scope: :builtin`, `:external` and explicitly supplied `:private` catalogs. Consult [agent groups](../../agents/groups.zoat) for reusable selections. Use the companion guidance for selection and source coordination. Agent definitions remain in the project catalog. Selection does not authorize tool execution.
