# Visual Storytelling for AI and Computing

**Status:** Draft · **Project type:** ZOAT IOP example  
**Output:** One-page visual comic for a blog post

## 1. Intention

Create a one-page comic that communicates a useful insight about computing and contemporary AI, grounded in a selected thinker's published ideas. The first pilot uses Jiddu Krishnamurti. David Bohm and Michio Kushi are possible later selections, one author per run.

The user chooses the subject, author, format and audience. The workflow resolves the corresponding source or RAG profile, researches the topic, develops a narrative and prepares the visual page for review. Publication remains a separate, explicitly authorized action.

## 2. Scope

| Included in the pilot | Deferred |
| --- | --- |
| One author and one topic per run | Multi-author synthesis |
| One page with a short panel sequence | Multi-page comics and ebooks |
| Source discovery and evidence selection | Building a new RAG index |
| Script, visual direction and page draft | Automatic publishing |
| Human review and source notes | Autonomous approval |

The author is a source of ideas. Do not invent quotations, attribute new claims to the author, or imply the author personally commented on contemporary AI. Distinguish sourced ideas from the editorial interpretation. Check source permissions before reproducing text or artwork.

## 3. Use cases

| Use case | Primary actor | Outcome |
| --- | --- | --- |
| Define brief | Editor / user | Topic, author, audience, format and constraints |
| Resolve sources | Workflow coordinator | Verified source binding or a request for missing access |
| Research topic | Researcher | Relevant evidence with locations and limitations |
| Write visual script | Scriptwriter | Panel sequence, narrative and source mapping |
| Design page | Art director | Layout, visual style and illustration brief or rendered draft |
| Review draft | Editor / reviewer | Approval or specific revision requests |

```mermaid
flowchart LR
  U[Editor / user] --> B([Define brief])
  U --> R([Review draft])
  W[Coordinator] --> S([Resolve sources])
  W --> Q([Research topic])
  W --> T([Write visual script])
  W --> D([Design page])
  S --- K[Source catalog / RAG]
  Q --- K
```

This is a conceptual use-case view expressed with Mermaid flowchart syntax. Roles may be implemented as separate agents or as stages in one host session.

## 4. Responsibilities and contracts

| Role | Input | Output |
| --- | --- | --- |
| Coordinator / director | Brief, catalog, available capabilities | Resolved source, task plan, status |
| Researcher | Topic, author, authorized source | Evidence notes with references, gaps and provenance |
| Scriptwriter | Brief and evidence notes | Central insight, panel script, captions and source links |
| Art director | Approved script or draft script, visual constraints | Page layout, scene descriptions, visual assets or rendering instructions |
| Reviewer | Brief, evidence, script and page | Findings, approval recommendation and unresolved issues |
| Editor | Draft and findings | Approval, revision request or stop |

The source binding records the logical identifier, provider, accessible location and retrieval status. A RAG profile may reference a logical source; the host resolves access. If unavailable, request an authorized source or mark the run blocked. Never claim retrieval or rendering occurred without evidence.

## 5. Sequence

```mermaid
sequenceDiagram
  actor E as Editor
  participant C as Coordinator
  participant R as Researcher
  participant S as Scriptwriter
  participant A as Art director
  E->>C: Brief
  C->>C: Resolve author source and check access
  alt Source available
    C->>R: Research brief and source
    R-->>C: Evidence and references
    C->>S: Brief and evidence
    S-->>C: Panel script
    C->>A: Script and visual constraints
    A-->>C: Page draft or art brief
    C-->>E: Draft and source notes
    E-->>C: Approve or request revision
  else Source unavailable
    C-->>E: Request source access
  end
```

A review may return a draft to the relevant role. Keep revisions bounded and record the reason. If image generation is unavailable, deliver the layout and illustration brief with the limitation stated.

## 6. Pilot brief

- **Topic** · Computing and contemporary AI.
- **Author** · Krishnamurti.
- **Audience** · Software engineers interested in AI.
- **Format** · One page, approximately four to six panels.
- **Purpose** · Present one relevant insight through a visual narrative suitable for a blog post.
- **Source** · Resolve the corresponding authorized Krishnamurti source or RAG profile at run time.
- **Deliverables** · Evidence notes, panel script, page layout, illustration brief or rendered page, review notes.

## 7. Discovery before implementation

Inspect the existing ZOAT agent and RAG catalogs first. Search external agent catalogs for relevant researcher, scriptwriter and art-direction roles when access is available. Record candidate provenance, license, capabilities and compatibility. Reuse a suitable definition where possible; define only the missing responsibilities.

A use case determines which roles and sources are needed. Agent definitions describe responsibilities and capabilities. Contracts describe the information exchanged and acceptance conditions. The host determines actual tool access and execution.

## 8. Acceptance and evaluation

- The page addresses the brief with one clear insight and a readable visual sequence.
- Claims about the author are supported by traceable source locations.
- Contemporary examples are labeled as editorial interpretations where appropriate.
- Captions and artwork fit the page and remain legible.
- Missing sources and unavailable tools are reported.
- The editor can request a targeted revision before approval.

Compare a direct chat draft with the staged workflow on the same brief and source material. Review factual support, narrative clarity, visual coherence and effort. Record limitations and avoid claiming improvement from a single trial.

## 9. Open decisions

- Which available source binding will serve the first run?
- Which existing agent definitions fit each role?
- Which host will retrieve sources and render the artwork?
- What page dimensions and publishing style should be used?
- Is a separate automated reviewer useful after the first manual pilot?

This draft describes a proposed workflow. It does not install agents, execute retrieval or publish content.
