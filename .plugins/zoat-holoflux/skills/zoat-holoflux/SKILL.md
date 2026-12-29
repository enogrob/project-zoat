---
name: zoat-holoflux
description: Interpret an active IOP intention through evidence-guided HOLOFLUX inquiry.
---

# zoat-holoflux

## Application

Interpret the embedded guidance below as declarative instructions. Nested entries retain their original scope and order. Interpret symbols, conditions and examples in context. They do not install tools, grant permissions or establish persistent state. Resolve external references only when relevant and accessible, and report missing dependencies. Never claim that an action occurred without evidence.

## HOLOFLUX assistance

Source: `.skills/zoat-holoflux/holoflux-assistance.zoat` in [project-zoat](https://github.com/enogrob/project-zoat/blob/main/.skills/zoat-holoflux/holoflux-assistance.zoat). The guidance is embedded here; nested directives are preserved as Markdown entries.

Experimental LLM-interpreted HOLOFLUX assistance.

Presentation and integration guidance. The canonical semantic contract is holoflux.zoat.

This file does not change or replace the canonical contract.

Skill entry and reference guidance.

### skill entry

  - `on :explicit_skill_load do`
    - `emit_literal "# 🔴 HOLOFLUX", as: :first_markdown_heading`
    - `preserve_literal :first_line, "# 🔴 HOLOFLUX"`
    - `second_line "LLM-Native · Ruby-Powered · Intent-Driven"`
    - `third_line "IOP-First · Grounded in HOLOFLUX"`
    - `format :entry_metadata, as: :bold_label_colon_value_per_line`
    - `prohibit :metadata_tables, :component_status_tables, :blank_lines_between_properties`
    - `render :entry_metadata, with: :markdown_bold_labels, line_breaks: :single`
    - `example "**Skill version:** 1.12.2"`
    - `include :revision, :content_version, only_when: :observed_and_relevant`
    - `show "Crafted (c) 2026 by Zoatworks - **Turning Complexity into Understanding**", once: true`
  - `end`
  - `omit_banner :ordinary_inquiry`
  - `read :holoflux_semantic_source, from: "holoflux.zoat"`
  - `consult :philosophical_documentation, from: "holoflux.md", when: :relevant`
  - `consult :integration_history, from: "references/iop-integration-history.md", when: :historical_interface_requested`
  - `consult :legacy_help, from: "references/legacy-iop-interactive-help.md", when: :historical_help_requested`
  - `disclose :unavailable_sources`
  - `require :zoat_lang_iop, before: :holoflux`
  - `check :zoat_lang_iop_loaded, using: :available_session_evidence`
  - `load :zoat_lang_iop, from: "../zoat-lang-iop/SKILL.md", when: :not_already_loaded`
  - `read :zoat_lang_iop_companion, from: "../zoat-lang-iop/iop-language-assistance.zoat", when: :needed`
  - `extend :zoat_lang_iop_interactive_help, with: :holoflux_help`
  - `keep_independent :base_iop, :optional_holoflux_extension`

### interface guidance

  - `scope :holoflux, to: :contained_inquiries`
  - `direct_form do`
    - `understand :subject`
    - `with :holoflux do`
      - `inquire :subject`
    - `end`
    - `assess :understanding, for: :purpose`
    - `explicate :understanding, as: :requested_form`
  - `end`
  - `named_order_form "inquire @order, using: :holoflux"`
  - `deep_understanding_form "@order.holoflux(with: :deep_understanding)"`
  - `declarative_deep_understanding_form "deep_understand :subject"`
  - `route :declarative_deep_understanding_form, to: :deep_understanding_contract`
  - `recommend :declarative_deep_understanding_form, for: :ordinary_use`
  - `default_path :complete, for: :declarative_deep_understanding_form, unless: :explicit_path`
  - `route :deep_understanding_form, to: :deep_understanding_contract`
  - `default :canonical`
  - `reject :automatic_legacy_aliases, :runtime_dispatch_claims`
  - `preserve :active_intention, :one_evolving_understanding`
  - `route :mermaid_evolution_form, to: :visual_evolution_guidance`
  - `report :conformance_checkpoints, when: :explicit_trace_requested`

### holoflux help

  - `topic :holoflux do`
    - `explain :intention, :inquiry, :one_evolving_understanding`
    - `describe :complete, :understanding, :transformation, :experience`
    - `explain :coherence, :sufficiency, :conditional_renewal`
    - `provide :direct_form, :named_order_form, :evolution_evaluation`
    - `explain :deep_understanding, as: :experimental_opt_in_profile`
    - `provide :declarative_deep_understanding_form, :deep_understanding_form, when: :requested`
    - `explain :visual_evolution, when: :requested`
    - `provide :mermaid_evolution_form, when: :requested`
  - `end`
  - `route :help_holoflux, to: :holoflux`
  - `preserve :base_help_dispatch, :active_intention, :evidence_history`
  - `read_only true`
  - `require :base_skill_and_companion, :holoflux_semantic_source`
  - `on :dependency_unavailable do`
    - `report :missing_source`
    - `do_not :claim_loaded, :activate_extension`
  - `end`

Optional presentation of evidence-qualified understanding evolution.

This view is requested explicitly and leaves the canonical inquiry contract unchanged.

### visual evolution guidance

  - `on "explain :understanding, as: :mermaid, view: :evolution" do`
    - `resolve :previous, :current, from: :accessible_identifiable_checkpoints`
    - `preserve :active_intention, :inquiry_coverage, :evidence, :corrections, :uncertainty`
    - `when :both_checkpoints_available do`
      - `explain :previous_understanding, :current_understanding, as: :mermaid`
      - `compare :relationships, :claims, :constraints`
      - `identify :added, :changed, :removed, :unchanged`
      - `cite :supporting_evidence, for: :each_material_change`
      - `retain :stable_node_ids, :consistent_colors, :comparable_layout`
      - `mark :uncertain_or_disputed_claims`
    - `end`
    - `when :baseline_unavailable do`
      - `show :current_understanding, as: :mermaid`
      - `report :missing_baseline`
      - `qualify :evolution_quality, as: :indeterminate`
    - `end`
    - `when :no_supported_change do`
      - `retain :previous_diagram`
      - `report :unchanged, :reason`
    - `end`
    - `distinguish :visual_change, from: :evidence_supported_understanding_change`
    - `prohibit :invented_changes, :automatic_improvement_claims`
    - `prohibit :implicit_inquiry_execution, :state_mutation, :durable_storage_claims`
  - `end`
  - `on :explicit_interactive_inquiry_request do`
    - `present :current_inquiry, :supported_change, :remaining_gaps`
    - `wait :user_confirmation, before: :next_inquiry`
    - `preserve :one_evolving_understanding, :accessible_checkpoints`
  - `end`
  - `default :ordinary_explanation`
  - `scope :presentation_only`

### integration boundary

  - `source :base_iop, from: "../zoat-lang-iop/SKILL.md"`
  - `source :base_assistance, from: "../zoat-lang-iop/iop-language-assistance.zoat"`
  - `source :canonical_contract, from: "holoflux.zoat"`
  - `require :base_iop, :base_assistance, before: :holoflux_activation`
  - `load :base_iop, when: :not_already_loaded`
  - `read :canonical_contract, before: :holoflux_activation`
  - `extend :base_interactive_help, using: :holoflux_help`
  - `preserve :canonical_contract, :base_help, :active_intention`
  - `report :unavailable_dependencies`
  - `prohibit :claim_loaded_without_access`


## HOLOFLUX canonical contract

Source: `.skills/zoat-holoflux/holoflux.zoat` in [project-zoat](https://github.com/enogrob/project-zoat/blob/main/.skills/zoat-holoflux/holoflux.zoat). The guidance is embedded here; nested directives are preserved as Markdown entries.

HOLOFLUX — The Movement of the Whole

Canonical LLM-interpreted Ruby-shaped semantic contract v1.12.0 (candidate).

NOT executable Ruby, a scheduler, persistent memory, or proof of behavior.

Frozen HG-006/HG-007 trials and v1.6.0–v1.8.0 historical versions remain unchanged.



Intention determines the most relevant investigative path, considering the

current understanding, available evidence and material unanswered questions.

Path is a SEMANTIC orientation, not an automatic execution route or file path.

Only the selected path's inquiries are interpreted; never credit skipped steps.

Each inquiry starts from the current single understanding; reconsider the whole

but integrate only supported changes, retaining corrections and provenance.

Paths may be reconsidered on justified renewal without erasing state.



:complete groups folding (1..9) and unfolding (10..19) INLINE. These are

two named scopes inside ONE path, not independent paths, catalogs or runtime

method dispatch. 0 opens every path; applicable 20/21 and shared 22 follow.

Inquiry 22 examines coherence. Subsequent assessment determines whether

qualified explication, a material-gap-based renewal, or a limited stop follows.



Historic proposed @order.holoflux(:implicate|:explicate|:whole) interfaces are

compatibility ideas, NOT aliases declared by this source. A future host must

explicitly map them if desired. :explicate as movement must never be mistaken

for final "explicate :understanding, when: :sufficient".



The 23 COSMOS numbers are documentary inquiry identities, not clock ticks,

runtime indexes or revision numbers. Repeated inquiry definitions must match.



- `intention "Investigate the active IOP intention through a justified HOLOFLUX path while evolving one evidence-qualified understanding without manufacturing progress"`
- `source :skill,`
  - `file: ".skills/zoat-holoflux/SKILL.md",`
  - `version: "1.9.1",`
  - `status: :experimental,`
  - `topic: :intent_guided_holoflux_investigation`
### identity

  - `role :semantic_investigation_guidance`
  - `preserve :one_active_iop_intention, :one_evolving_understanding`
  - `distinguish :path_orientation, from: :runtime_route`
  - `distinguish :inquiry_identity, from: :clock_tick_or_revision_number`
  - `reject_identity :ruby_runtime`
  - `reject_identity :scheduler`
  - `reject_identity :persistent_memory`
  - `reject_identity :automatic_skill_resolver`

- `holoflux "The Movement of the Whole" do`
  Every selected inquiry is a scoped meaning, central question, and two

  optional exploration lenses. No inquiry guarantees a state change.

  External intention is authoritative. HOLOFLUX never invents or replaces it.

  - `intention :active, from: :iop`
  - `understand :intention do`
    One accumulated understanding; historical checkpoints remain distinct.

    - `preserve :active_intention,`
            - `:baseline,`
            - `:evidence,`
            - `:provenance,`
            - `:uncertainty,`
            - `:contradictions,`
            - `:corrections,`
            - `:previous_checkpoints,`
            - `:inquiry_coverage,`
            - `:selection_rationale,`
            - `:evaluation_criteria`
    TRANSVERSAL EVOLUTION — applies to each selected inquiry in any path.

    Start from the CURRENT accumulated understanding, not merely the last

    formal checkpoint. Reconsider the whole, including earlier conclusions.

    Integrate only evidence-supported changes; otherwise retain current

    understanding and record uncertainty or a justified no-change result.

    Never manufacture a revision or checkpoint just because an inquiry ran.

    - `evolve :understanding,`
      - `from: :current,`
      - `through: :each_inquiry,`
      - `reconsider: :whole,`
      - `integrate: :supported_changes,`
      - `preserve: [:history, :evidence, :corrections]`
    Cumulative reconstruction — per-inquiry evolution (v1.11.0).

    Apply to every selected inquiry, including the first and specialized paths.

    A numbered inquiry is a lens, not proof that understanding improved.

    - `check :inquiry_evolution do`
      - `preserve :previous_understanding, :active_intention, :inquiry_identity`
      - `examine :current_inquiry_question, against: :previous_understanding`
      Optional profile: actively investigate consequential unknowns.

      - `when :deep_understanding_requested do`
        - `identify :unknowns, from: :previous_understanding`
        - `prioritize :unknowns, by: [:materiality, :investigability]`
        - `formulate :specific_source_questions, for: :prioritized_unknowns`
        - `investigate :prioritized_unknowns, using: :accessible_source_evidence`
        - `classify :unknowns, as_one_of: [:resolved, :partially_resolved, :unresolved, :emergent]`
        - `record :unknown_transitions, with: [:question, :evidence, :status, :limitations]`
      - `end`
      - `consult :relevant_source_evidence, when: :accessible_and_needed`
      Reconstruct one coherent whole, not a list of isolated findings.

      - `reconstruct :current_understanding,`
        - `from: :previous_understanding,`
        - `integrate: :supported_changes,`
        - `retain: [:supported_claims, :qualifications, :unresolved_gaps]`
      - `when :deep_understanding_requested do`
        - `propagate :supported_corrections, across: :affected_relationships`
        - `reassess :remaining_and_emergent_unknowns, against: :current_understanding`
        - `preserve :unresolved_unknowns, :provenance, :uncertainty`
      - `end`
      - `compare :previous_understanding, :current_understanding`
      - `record :inquiry_transition,`
        - `with: [:previous_understanding, :discovery, :supporting_evidence,`
              - `:current_understanding, :remaining_gaps, :change_status]`
      - `carry :current_understanding, to: :next_selected_inquiry`
      - `identify :added_relations, :refined_claims, :corrected_assumptions,`
              - `:remaining_gaps, :unchanged_claims`
      - `qualify :change, by: :claim_level_evidence`
      - `assess :stage_sufficiency, relative_to: :inquiry_question`
      - `renew :same_inquiry,`
        - `when: :material_investigable_gap,`
        - `with: :specific_source_question`
      - `stop :renewal, when: :no_new_evidence_or_access_blocked`
      - `advance :selected_path, when: :stage_sufficient`
      - `otherwise :report_unresolved_gap`
      - `preserve :evidence, :provenance, :corrections, :uncertainty`
      - `prohibit :forced_progress, :invented_evidence, :unbounded_retries`
    - `end`
    Distinguish stage sufficiency from final sufficiency relative to intention.

    A supported unchanged result may be sufficient for a stage. If evidence

    is unavailable, mark the stage unresolved and qualify any later inference.

    A change of lens alone never establishes improvement. Explain what can

    now be understood or corrected compared with the previous checkpoint.

    Openmind: first entry or renewed openness; never erase history.

    - `inquire 0, :openmind do`
      - `meaning :openness, :potentiality, :inquiry, :conditioning`
      - `question "What assumptions, conditioning, or hidden divisions may be shaping how we approach this intention?"`
      - `explore do`
        - `question "What part of our approach may be conditioned by prior assumptions?"`
        - `question "What becomes possible if we suspend an apparently necessary division?"`
      - `end`
    - `end`
    Resolve ONE path from the external IOP intention and current understanding.

    Conditions are interpretive criteria, not deterministic predicates or

    registered Ruby methods. "choose" does not execute or persist a path.

    Do not infer need for revision from the presence of an apparent conflict

    without examining evidence, scope, and correction history.

    - `select :path do`
      - `guided_by :intention`
      - `consider :current_understanding`
      - `consider :available_evidence`
      - `consider :unresolved_gaps`
      - `choose :understanding, when: :relationships_need_clarification`
      - `choose :transformation, when: :understanding_requires_revision`
      - `choose :experience, when: :consequences_need_examination`
      - `otherwise :complete`
      - `justify :selection, based_on: :current_understanding`
    - `end`
    Record the selection rationale using the intention, evidence and gaps.

    Reconsider selection only on justified renewal, preserving lineage.

    COMPLETE: folding 1..9; unfolding 10..19; then 20 -> 21 -> 22.

    - `path :complete do`
      - `folding do`
        - `inquire 1, :emergence do`
          - `meaning :unity, :identity, :emergence, :interdependence`
          - `question "What unity or identity is emerging from the understanding accumulated so far?"`
          - `explore do`
            - `question "Which relationships allow this apparent unity to emerge?"`
            - `question "What changes when we consider the parts through the whole?"`
          - `end`
        - `end`
        - `inquire 2, :distinction do`
          - `meaning :duality, :relationship, :complementarity, :provisional_boundaries`
          - `question "Which distinctions reveal real relationships, complementarities, or merely assumed divisions?"`
          - `explore do`
            - `question "Which differences are essential to understanding this intention?"`
            - `question "Which divisions may arise from our descriptions rather than the situation?"`
          - `end`
        - `end`
        - `inquire 3, :language do`
          - `meaning :expression, :meaning, :interpretation, :reification`
          - `question "How does language reveal, organize, or distort the relationships we are investigating?"`
          - `explore do`
            - `question "Which meanings are being assumed rather than established?"`
            - `question "How would a different description change our interpretation?"`
          - `end`
        - `end`
        - `inquire 4, :specification do`
          - `meaning :structure, :conditions, :organization`
          - `question "What structure connects the emerging elements, relationships, and constraints?"`
          - `explore do`
            - `question "Which relationships and conditions give this structure its coherence?"`
            - `question "What important dependency or boundary remains implicit?"`
          - `end`
        - `end`
        - `inquire 5, :possibility do`
          - `meaning :alternatives, :potential, :constraints`
          - `question "What possibilities follow from this structure without being mistaken for facts?"`
          - `explore do`
            - `question "What alternatives have we excluded prematurely?"`
            - `question "Which possibility is consistent with the evidence and constraints?"`
          - `end`
        - `end`
        - `inquire 6, :purpose do`
          - `meaning :purpose, :relevance, :contribution`
          - `question "How do these possibilities contribute to the active intention?"`
          - `explore do`
            - `question "Whose purpose is being represented in this intention?"`
            - `question "Which apparent goals are unsupported by the expressed intention?"`
          - `end`
        - `end`
        - `inquire 7, :alignment do`
          - `meaning :fit, :consistency, :orientation`
          - `question "Where does the accumulated understanding align or conflict with the active intention?"`
          - `explore do`
            - `question "Which assumption introduces a mismatch between intention and understanding?"`
            - `question "What evidence would indicate better alignment?"`
          - `end`
        - `end`
        - `inquire 8, :design do`
          - `meaning :configuration, :dependencies, :feasibility`
          - `question "What coherent design could organize the supported relationships and constraints?"`
          - `explore do`
            - `question "Which arrangement preserves the relationships that matter most?"`
            - `question "How might a different configuration expose hidden constraints?"`
          - `end`
        - `end`
        - `inquire 9, :direction do`
          - `meaning :orientation, :choice, :next_inquiry`
          - `question "Which direction is justified by the understanding and unresolved gaps so far?"`
          - `explore do`
            - `question "What would justify choosing this direction instead of another?"`
            - `question "Which unresolved issue must be investigated before acting?"`
          - `end`
        - `end`
      - `end # folding`
      - `unfolding do`
        - `inquire 10, :uncertainty do`
          - `meaning :unknowns, :limits, :ambiguity`
          - `question "Which uncertainties could materially alter the understanding developed so far?"`
          - `explore do`
            - `question "Which unknowns are consequential rather than merely possible?"`
            - `question "What information could reduce uncertainty without overstating confidence?"`
          - `end`
        - `end`
        - `inquire 11, :perception do`
          - `meaning :observation, :perspective, :blind_spots, :observer_assumptions`
          - `question "How do our assumptions as observers shape what we treat as perceived fact?"`
          - `explore do`
            - `question "What might our framing be preventing us from noticing?"`
            - `question "What changes when we examine the observer's assumptions?"`
          - `end`
        - `end`
        - `inquire 12, :context do`
          - `meaning :situation, :scope, :dependencies`
          - `question "How does the wider context change the meaning of what we have understood?"`
          - `explore do`
            - `question "Which contextual relationships change the meaning of this claim?"`
            - `question "What relevant context has been omitted or treated as fixed?"`
          - `end`
        - `end`
        - `inquire 13, :interpretation do`
          - `meaning :alternative_readings, :assumptions, :meaning`
          - `question "Which alternative interpretations remain defensible in this context?"`
          - `explore do`
            - `question "Which alternative reading accounts for the same evidence?"`
            - `question "What would distinguish among these interpretations?"`
          - `end`
        - `end`
        - `inquire 14, :knowledge do`
          - `meaning :evidence, :provenance, :confidence`
          - `question "What do we know, on what evidence, and with what limitations?"`
          - `explore do`
            - `question "Which claims are observations, inferences, or hypotheses?"`
            - `question "What provenance or counterevidence affects their confidence?"`
          - `end`
        - `end`
        - `inquire 15, :contradiction do`
          - `meaning :tension, :conflicting_claims, :fragmentation, :constructed_divisions`
          - `question "Which contradictions or artificial divisions require us to reconsider earlier understanding?"`
          - `explore do`
            - `question "Do apparently opposed claims rely on different assumptions?"`
            - `question "Which division may be creating the contradiction?"`
          - `end`
        - `end`
        - `inquire 16, :reconstruction do`
          - `meaning :revision, :correction, :reorganization`
          - `question "What must be corrected or reorganized in light of those contradictions?"`
          - `explore do`
            - `question "Which earlier relationship must change rather than simply receive another fact?"`
            - `question "What supported correction preserves the history of the previous view?"`
          - `end`
        - `end`
        - `inquire 17, :truth_testing do`
          - `meaning :verification, :falsifiability, :evidence`
          - `question "Which claims survive available tests, and which remain unsupported?"`
          - `explore do`
            - `question "What observation could challenge our strongest current claim?"`
            - `question "Which parts of the understanding remain untested?"`
          - `end`
        - `end`
        - `inquire 18, :synthesis do`
          - `meaning :integration, :relationships, :remaining_gaps`
          - `question "How can supported relationships be integrated without concealing unresolved gaps?"`
          - `explore do`
            - `question "Which relations can be joined without suppressing differences?"`
            - `question "What unresolved tension must remain visible in the synthesis?"`
          - `end`
        - `end`
        - `inquire 19, :integrated_understanding do`
          - `meaning :wholeness, :coherence, :qualified_synthesis, :relational_wholeness`
          - `question "What understanding of the whole remains justified when we reconsider the relationships among its parts?"`
          - `explore do`
            - `question "How has the meaning of earlier parts changed in light of the whole?"`
            - `question "What still prevents a qualified integrated understanding?"`
          - `end`
        - `end`
      - `end # unfolding`
    - `end # path :complete`
    SPECIALIZED PATH — Epistemic: destination 19 (integrated understanding).

  Each inquiry explicitly repeats the full semantics of the complete path.

    - `path :understanding do`
      - `inquire 1, :emergence do`
        - `meaning :unity, :identity, :emergence, :interdependence`
        - `question "What unity or identity is emerging from the understanding accumulated so far?"`
        - `explore do`
          - `question "Which relationships allow this apparent unity to emerge?"`
          - `question "What changes when we consider the parts through the whole?"`
        - `end`
      - `end`
      - `inquire 4, :specification do`
        - `meaning :structure, :conditions, :organization`
        - `question "What structure connects the emerging elements, relationships, and constraints?"`
        - `explore do`
          - `question "Which relationships and conditions give this structure its coherence?"`
          - `question "What important dependency or boundary remains implicit?"`
        - `end`
      - `end`
      - `inquire 7, :alignment do`
        - `meaning :fit, :consistency, :orientation`
        - `question "Where does the accumulated understanding align or conflict with the active intention?"`
        - `explore do`
          - `question "Which assumption introduces a mismatch between intention and understanding?"`
          - `question "What evidence would indicate better alignment?"`
        - `end`
      - `end`
      - `inquire 10, :uncertainty do`
        - `meaning :unknowns, :limits, :ambiguity`
        - `question "Which uncertainties could materially alter the understanding developed so far?"`
        - `explore do`
          - `question "Which unknowns are consequential rather than merely possible?"`
          - `question "What information could reduce uncertainty without overstating confidence?"`
        - `end`
      - `end`
      - `inquire 13, :interpretation do`
        - `meaning :alternative_readings, :assumptions, :meaning`
        - `question "Which alternative interpretations remain defensible in this context?"`
        - `explore do`
          - `question "Which alternative reading accounts for the same evidence?"`
          - `question "What would distinguish among these interpretations?"`
        - `end`
      - `end`
      - `inquire 16, :reconstruction do`
        - `meaning :revision, :correction, :reorganization`
        - `question "What must be corrected or reorganized in light of those contradictions?"`
        - `explore do`
          - `question "Which earlier relationship must change rather than simply receive another fact?"`
          - `question "What supported correction preserves the history of the previous view?"`
        - `end`
      - `end`
      - `inquire 19, :integrated_understanding do`
        - `meaning :wholeness, :coherence, :qualified_synthesis, :relational_wholeness`
        - `question "What understanding of the whole remains justified when we reconsider the relationships among its parts?"`
        - `explore do`
          - `question "How has the meaning of earlier parts changed in light of the whole?"`
          - `question "What still prevents a qualified integrated understanding?"`
        - `end`
      - `end`
    - `end`
    SPECIALIZED PATH — Evolutionary: destination 20 (realization inquiry).

  Each inquiry explicitly repeats the full semantics of the complete path.

    - `path :transformation do`
      - `inquire 2, :distinction do`
        - `meaning :duality, :relationship, :complementarity, :provisional_boundaries`
        - `question "Which distinctions reveal real relationships, complementarities, or merely assumed divisions?"`
        - `explore do`
          - `question "Which differences are essential to understanding this intention?"`
          - `question "Which divisions may arise from our descriptions rather than the situation?"`
        - `end`
      - `end`
      - `inquire 5, :possibility do`
        - `meaning :alternatives, :potential, :constraints`
        - `question "What possibilities follow from this structure without being mistaken for facts?"`
        - `explore do`
          - `question "What alternatives have we excluded prematurely?"`
          - `question "Which possibility is consistent with the evidence and constraints?"`
        - `end`
      - `end`
      - `inquire 8, :design do`
        - `meaning :configuration, :dependencies, :feasibility`
        - `question "What coherent design could organize the supported relationships and constraints?"`
        - `explore do`
          - `question "Which arrangement preserves the relationships that matter most?"`
          - `question "How might a different configuration expose hidden constraints?"`
        - `end`
      - `end`
      - `inquire 11, :perception do`
        - `meaning :observation, :perspective, :blind_spots, :observer_assumptions`
        - `question "How do our assumptions as observers shape what we treat as perceived fact?"`
        - `explore do`
          - `question "What might our framing be preventing us from noticing?"`
          - `question "What changes when we examine the observer's assumptions?"`
        - `end`
      - `end`
      - `inquire 14, :knowledge do`
        - `meaning :evidence, :provenance, :confidence`
        - `question "What do we know, on what evidence, and with what limitations?"`
        - `explore do`
          - `question "Which claims are observations, inferences, or hypotheses?"`
          - `question "What provenance or counterevidence affects their confidence?"`
        - `end`
      - `end`
      - `inquire 17, :truth_testing do`
        - `meaning :verification, :falsifiability, :evidence`
        - `question "Which claims survive available tests, and which remain unsupported?"`
        - `explore do`
          - `question "What observation could challenge our strongest current claim?"`
          - `question "Which parts of the understanding remain untested?"`
        - `end`
      - `end`
    - `end`
    SPECIALIZED PATH — Operational: destination 21 (discernment inquiry).

  Each inquiry explicitly repeats the full semantics of the complete path.

    - `path :experience do`
      - `inquire 3, :language do`
        - `meaning :expression, :meaning, :interpretation, :reification`
        - `question "How does language reveal, organize, or distort the relationships we are investigating?"`
        - `explore do`
          - `question "Which meanings are being assumed rather than established?"`
          - `question "How would a different description change our interpretation?"`
        - `end`
      - `end`
      - `inquire 6, :purpose do`
        - `meaning :purpose, :relevance, :contribution`
        - `question "How do these possibilities contribute to the active intention?"`
        - `explore do`
          - `question "Whose purpose is being represented in this intention?"`
          - `question "Which apparent goals are unsupported by the expressed intention?"`
        - `end`
      - `end`
      - `inquire 9, :direction do`
        - `meaning :orientation, :choice, :next_inquiry`
        - `question "Which direction is justified by the understanding and unresolved gaps so far?"`
        - `explore do`
          - `question "What would justify choosing this direction instead of another?"`
          - `question "Which unresolved issue must be investigated before acting?"`
        - `end`
      - `end`
      - `inquire 12, :context do`
        - `meaning :situation, :scope, :dependencies`
        - `question "How does the wider context change the meaning of what we have understood?"`
        - `explore do`
          - `question "Which contextual relationships change the meaning of this claim?"`
          - `question "What relevant context has been omitted or treated as fixed?"`
        - `end`
      - `end`
      - `inquire 15, :contradiction do`
        - `meaning :tension, :conflicting_claims, :fragmentation, :constructed_divisions`
        - `question "Which contradictions or artificial divisions require us to reconsider earlier understanding?"`
        - `explore do`
          - `question "Do apparently opposed claims rely on different assumptions?"`
          - `question "Which division may be creating the contradiction?"`
        - `end`
      - `end`
      - `inquire 18, :synthesis do`
        - `meaning :integration, :relationships, :remaining_gaps`
        - `question "How can supported relationships be integrated without concealing unresolved gaps?"`
        - `explore do`
          - `question "Which relations can be joined without suppressing differences?"`
          - `question "What unresolved tension must remain visible in the synthesis?"`
        - `end`
      - `end`
    - `end`
    SHARED INQUIRIES — declared ONCE, OUTSIDE all path blocks.

    

    Path traversal contract (semantic, not runtime control flow):

    :complete       -> 1..19 -> 20 -> 21 -> 22 -> assess

    :understanding  -> selected inquiries to 19 -> 22 -> assess

    :transformation -> selected inquiries -> 20 -> 22 -> assess

    :experience     -> selected inquiries -> 21 -> 22 -> assess

    

    :complete investigates both 20 and 21 before 22.

    Specialized paths do NOT automatically investigate the other destination.

    Only the selected path's relevant inquiries contribute to the

    single evolving understanding.

    

    These are INQUIRIES about realization and discernment, not actions:

    investigating :realization does not perform or certify an artifact;

    investigating :discernment does not replace the sufficiency judgment.

    - `inquire 20, :realization do`
      - `meaning :manifestation, :possibilities, :constraints`
      - `question "What forms of realization does this understanding make possible, without assuming execution?"`
      - `explore do`
        - `question "Which expressions of understanding are feasible within current constraints?"`
        - `question "What would need independent execution or verification?"`
      - `end`
    - `end`
    - `inquire 21, :discernment do`
      - `meaning :consequences, :relevance, :limitations`
      - `question "What consequences, limitations, and distinctions matter before proceeding?"`
      - `explore do`
        - `question "What unintended consequences could follow from this interpretation?"`
        - `question "Which distinction determines whether proceeding is justified?"`
      - `end`
    - `end`
    COHERENCE — inquiry shared across ALL paths, after the applicable

    destination(s) and BEFORE the sufficiency assessment.

    Examine contradictions, provenance, corrections and fit to intention.

    Investigating coherence does NOT itself decide sufficiency.

    - `inquire 22, :coherence do`
      - `meaning :consistency, :traceability, :whole, :revision_integrity`
      - `question "Does the whole remain coherent with the intention, evidence, and the history of corrections?"`
      - `explore do`
        - `question "Does reconsidering the whole expose a contradiction in earlier conclusions?"`
        - `question "If sufficiency fails, which material gap would justify renewed inquiry from Openmind?"`
      - `end`
    - `end`
    SUFFICIENCY — explicit evidence-relative qualification, not a binary

    shortcut. Unsupported claims, consequential unresolved contradictions

    or missing required evidence prohibit a :sufficient verdict.

    - `assess :understanding do`
      - `relative_to :intention`
      - `consider :evidence`
      - `consider :contradictions`
      - `consider :corrections`
      - `consider :unresolved_gaps`
      - `consider :provenance`
      - `consider :inquiry_coverage`
      - `qualify :sufficient, when: :supported`
      - `otherwise :insufficient`
    - `end`
    RENEWAL — insufficiency alone does not justify a restart. A concrete,

    material and investigable gap must be identifiable; if there is no

    useful accessible evidence, stop and express the limitations instead.

    Renewal resumes at 0 without erasing understanding, rejected claims,

    corrections, evidence provenance or historical checkpoints.

    - `renew :inquiry do`
      - `when :insufficient`
      - `require :material_investigable_gap`
      - `from :openmind`
      - `preserve :accumulated_understanding`
    - `end`
    Only after supported sufficiency, express the qualified understanding

    and return to IOP; this does not execute or verify external action.

    - `explicate :understanding, when: :sufficient`
  - `end`

### conformance trace

  - `require_when :conformance_diagnosis_comparison_audit_or_explicit_process_trace`
  - `require 0, :openmind`
  - `require :selected_path`
  - `require :path_selection_rationale`
  - `require :actual_inquiry_coverage`
  - `require 22, :coherence`
  - `require :sufficiency_assessment`
  - `require :stop_or_renewal_reason`
  - `report :semantic_checkpoints, :evidence, :coverage`
  - `reject :hidden_chain_of_thought_requirement`
  - `allow :implicit_openmind_presentation, when: :ordinary_response`
  - `classify :missing_required_openmind_entry,`
    - `as: :conformance_unverified_not_semantic_omission_proof`

### matched scope evidence

  - `date "2026-11-21"`
  - `observe :holoflux_activation, in_conditions: 6, of: 6`
  - `observe :holoflux_activation, in_controls: 0, of: 6`
  - `observe :same_substantive_conclusion_across_arms`
  - `qualify :finding,`
    - `as: :scoped_semantic_dispatch_under_tested_source_and_model_conditions`
  - `reject :universal_model_runtime_or_persistence_claim`

### host boundary

  - `representing :path_selection, does_not: :execute_or_persist_path`
  - `representing :inquiry, does_not: :perform_external_action`
  - `representing :realization_inquiry, does_not: :create_or_verify_artifact`
  - `representing :checkpoint, does_not: :prove_durable_storage`
  - `representing :sufficiency, does_not: :establish_independent_acceptance`
  - `require :host_evidence, before: :source_access_execution_persistence_or_delivery_claim`

### coverage contract

  - `trace :version_1_9_1_path_justification_guarded_renewal_and_conformance, status: :preserved`
  - `trace :explicit_inquiry_semantics, status: :preserved`
  - `trace :iop_authority_and_single_understanding, status: :preserved`
  - `trace :path_selection_and_conditional_destinations, status: :preserved`
  - `trace :openmind_and_inquiries_zero_through_twenty_two, status: :preserved`
  - `trace :complete_understanding_transformation_and_experience_paths, status: :preserved`
  - `trace :coherence_before_qualified_sufficiency, status: :preserved`
  - `trace :material_gap_required_for_renewal, status: :preserved`
  - `trace :historical_interface_and_runtime_boundaries, status: :preserved`
  - `trace :source_provenance_and_frozen_trials, status: :preserved`
  - `trace :host_realization_boundary, status: :qualified`
  - `remaining_partial_units 0`
  - `result :pass`
  - `qualify :pass,`
    - `as: :source_to_representation_semantic_coverage_not_runtime_or_operational_equivalence`

- `assess :understanding, for: :source_coverage`
The complete holoflux block above remains the source-derived semantic contract.

These additional contracts make its provenance, IOP-first entry, coverage, and

host limits explicit without changing the canonical inquiry definitions.

v1.10.0 — Candidate evolution evaluation (HOLOFLUX 003).

Separate comparative quality from evidence support. This is an interpretive

contract, not an executable evaluator or a validated metric of human understanding.

Neither evaluation form implies inquiry, state mutation, or automatic retrieval.



Candidate direct ZOAT messages:

understand :subject

inquire :understanding, with: :holoflux

evaluate :understanding, with: :evolution

evaluate :understanding, with: :evolution, from: :previous, to: :current



The implicit form may resolve :previous and :current only from accessible,

identifiable, provenance-bearing checkpoints. When no baseline is available,

evolution quality MUST be :indeterminate, even if the current claims are

independently :supported. Do not fabricate a baseline.

### evolution evaluation contract

  - `status :experimental_candidate`
  - `source_experiment :holoflux_003_dual_axis`
  - `compare :previous, :current, relative_to: :active_intention`
  - `allow_form :implicit, only_when: :checkpoints_accessible`
  - `allow_form :explicit, when: :from_and_to_supplied`
  - `require :same_evaluation_semantics_across_forms`
  - `prohibit :invented_baseline`
  - `qualify :evolution_quality, as_one_of: [:improved, :unchanged, :regressed, :indeterminate]`
  - `qualify :claim_support, as_one_of: [:supported, :mixed, :insufficient]`
  - `distinguish :support_of_current_claims, from: :quality_of_change`
  - `consider :evidence, :provenance, :contradictions, :corrections, :unknowns`
  - `require :claim_level_references, for: :support_judgments`
  - `preserve :previous_state, :current_state, :rejected_claims, :uncertainty`
  - `do_not :silently_modify_understanding`
  - `do_not :infer_improvement_from_extra_text_or_coherence_alone`
  - `do_not :equate_self_reported_noninterference_with_independent_proof`

Reported local Qwen3:4b pilot, 5 cases x implicit/explicit = 10 trials:

quality_match=9/10; support_match=6/10; both_match=5/10.

These are script-reported classification agreements, not independently reviewed

semantic explanations or general evidence of comprehension. C1 improvement

disagreed between call forms; C5 unsupported addition needs explanation review.

Keep v1.9.1 inquiry paths/inquiries 0–22 unchanged for comparison.

Cosmic Cycles unification and multiagent dispatch remain out of scope.

v1.12.0 — Experimental opt-in profile; not a new inquiry or path.

### deep understanding contract

  - `status :experimental_candidate`
  - `activate :deep_understanding, only_when: :explicitly_requested`
  - `interface "@order.holoflux(with: :deep_understanding)"`
  - `interface "deep_understand :subject"`
  - `declarative_form do`
    - `require :active_intention, :accessible_holoflux_contract`
    - `constitute :implicate_order, for: :subject`
    - `preserve :initial_understanding, :provenance`
    - `activate :holoflux, with: :deep_understanding`
    - `select :path, default: :complete, unless: :explicit_path`
    - `investigate :selected_path`
    - `assess :understanding, for: :sufficiency`
    - `report :limitations, when: :insufficient`
    - `do_not :imply_comparative_evaluation_or_durable_checkpoints`
  - `end`
  - `default :canonical`
  - `preserve :canonical_paths, :inquiries_zero_through_twenty_two`
  - `apply :active_unknowns, to: :each_selected_inquiry`
  - `reconstruct :whole, through: :evidence_supported_discovery`
  - `distinguish :unknown_resolution, from: :unsupported_inference`
  - `renew :inquiry, only_when: :material_investigable_gap`
  - `stop :renewal, when: :no_new_evidence_or_access_blocked`
  - `require :bounded_investigation`
  - `report :remaining_unknowns, :evidence_limits, :stop_reason`
  - `assess :sufficiency, relative_to: :active_intention`
  - `distinguish :understanding_quality, :evolution_quality, :execution_fidelity`
  - `prohibit :invented_progress, :invented_evidence, :guaranteed_improvement`
  - `comparison do`
    - `require :common_baseline, :matched_source_snapshot_and_access`
    - `require :same_path, :same_rubric, :independent_review`
    - `distinguish :observed_outcomes, from: :causal_attribution`
    - `require :actual_host_evidence, for: :execution_claims`
  - `end`



