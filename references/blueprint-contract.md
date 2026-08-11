# JSON textual blueprint contract

## Purpose

The blueprint is both a machine-readable implementation plan and a human-readable website, screen, comic, or artwork in words. It must describe a specific project. Empty generic advice such as “use good spacing” fails the contract.

## Top-level model

```json
{
  "meta": {},
  "self_input": {},
  "intent": {},
  "reference_derivations": [],
  "public_memory_lineage": null,
  "taste_model": {},
  "aesthetic_kernel": {},
  "language_contract": {},
  "typography": {},
  "layout": {},
  "motion_media": {},
  "creative_collisions": [],
  "textual_render": [],
  "graph_trace": [],
  "evaluation": {},
  "implementation_contract": {}
}
```

This shape is a minimum, not a ceiling. Add project-specific fields rather than flattening useful detail.

## Required semantics

### `meta`

Include project name, medium, scope, detail level (`full` or `compact`), status (`final` or `provisional`), iteration count, generation language, target viewport(s), assumptions, and explicit unknowns.

`full` is the default for websites, apps, conversation systems, comics, and multi-scene work. `compact` is for a single title, signature, watermark, or narrow overlay. Compact mode keeps every top-level object and every semantic check, but may summarize repeated evidence, shared utility-copy rules, and uneventful graph visits.

### `self_input`

Compile this object before the design graph runs. Include `version`, `raw_input_digest`, `statements`, `outcome`, `deliverable`, `semantic_nuclei`, `design_problems`, `branch_plan`, `hard_constraints`, `inferred_constraints`, `prohibitions`, `assumptions`, `evaluation_prompts`, `precedence`, and `change_log`.

Each statement needs a stable ID, text or faithful digest, kind, provenance, and affected nodes. The object records decisions and constraints, not hidden chain-of-thought. On feedback, append a change-log entry and list invalidated nodes before repair.

### `intent`

Include audience, task, desired emotion, content roles, principles, non-goals, and `no_copy` constraints.

### `reference_derivations`

Each item needs `source`, `observed_principle`, `extracted_operator`, `mutation`, and `rejected_resemblance`. A source name without an operator is not enough.

### `public_memory_lineage`

Use `null` when no public corpus entry contributed to the design. Otherwise include dataset version, selected site IDs, selected operators, source reverification date, first-person prompt results, parity and Chinese-advantage deltas, and `taste_model_updated`. Public selection alone must leave `taste_model_updated` false.

### `taste_model`

Include preference hypotheses with evidence, counterexamples, confidence, generalization targets, and `does_not_imply` boundaries. Also include anti-preferences, contradictions, cross-medium transfer rules, and an update policy. This object is the portable learning artifact: feed it back into later invocations and revise it with new evidence.

### `aesthetic_kernel`

Include tension axes, structural anchor, counterforces, variable properties, invariant constraints, palette logic, material/texture logic, and originality statement.

### `language_contract`

Set `required` to `true`. Include source register, available modes, terminology constraints, coverage rules, shared utility-copy rules, and at least one translation object with:

```text
id, source, semantic_nucleus, role, length_budget,
candidates, selected, plain_back_translation,
semantic_loss, semantic_gain, ambiguity, placement, rationale
```

Each candidate should declare mode, text, cadence/imagery mechanism, and risk. Placement identifies both `scene_id` and `slot_id`.

Every visible string must either have a translation object or reference a shared rule by stable ID. This keeps the contract mandatory without repeating the same analysis for every `复制`, `取消`, or status label.

### `typography`

Include role-based voices, proposed font stacks, pairings, per-block controls, licensing/glyph verification, and stress-test results. A voice is not only a family name; explain register and length limits. Verification must include actual font-loaded status or explicitly remain provisional, plus collision results for every multi-line display block.

### `layout`

Include viewport and aspect ratio, grid constraints, semantic regions, scenes, and responsive states. Every scene needs:

```text
id, purpose, reading_order, geometry, whitespace,
layers, text_slots, image_placeholder, transition, failure_behavior
```

`text_slots` must reference language items. Geometry should use grid lines, min/max values, anchors, or formulas when possible.

### `motion_media`

Include media progression, triggers, stable anchors, text motion, loading state, reduced-motion behavior, and a reason for every major movement.

### `creative_collisions`

Provide at least three candidates for `full` output and at least two for `compact` output. Each item includes ingredients, tension, synthesis rule, expected effect, collision risk, resolution, and verdict. Mark which candidate was selected.

### `textual_render`

Use one entry per scene in reading order. Each entry includes an `ascii_stage` or similarly explicit spatial narration, exact visible copy, image placeholders, layers, interaction, and handoff. JSON escaped newlines may represent space:

```json
{
  "scene_id": "hero",
  "ascii_stage": "[LEFT: 01 / 引子]\n\n        未 至\n  尚未抵达的中文设计现场\n\n[IMAGE: translucent amber form, slow reveal]",
  "visible_copy": ["未至", "尚未抵达的中文设计现场"],
  "handoff": "the amber form remains while the title yields to scene 02"
}
```

The render must be understandable even when images are unavailable.

### `graph_trace`

Record node, iteration, input summary, decision, rejected alternatives, evidence, and `loopback`. Include language, critic, and finalize visits. For a loop, state the target node and changed fields.

### `evaluation`

Include threshold, category scores, evidence, repairs, unresolved conflicts, final verdict, and `aesthetic_gates`. The gate object covers language naturalness, headline collision, actual font loading, hierarchy, media credibility, target viewports, and public-reference benchmarks. Never raise a score merely because the loop budget ended.

### `implementation_contract`

Include assets and placeholders, semantic component/layer tree, design tokens with allowed ranges, responsive behavior, motion timing intent, text data model, copy/edit serialization, accessibility, font delivery, licensing checks, and verification cases.

Use these canonical keys: `assets`, `structure`, `tokens`, `responsive_behavior`, `motion`, `text_model`, `copy_edit_serialization`, `accessibility`, `fonts_and_licenses`, and `verification_cases`.

For `motion_media`, use: `progressions`, `triggers`, `stable_anchors`, `text_motion`, `loading_state`, `reduced_motion`, and `reasons`.

## JSON discipline

- Output one object with double-quoted keys and string values.
- Do not use comments, trailing commas, `NaN`, or Markdown fences.
- Use arrays for ordered scenes, alternatives, and reading sequences.
- Use stable IDs so strings, slots, scenes, motion, and implementation components can reference one another.
- Write unresolved values as explicit `null` plus an explanation in `meta.unknowns`; do not invent source facts.
- Values may be poetic; keys and relationships must remain operational.

## Avoid template collapse

The schema checks the presence of decisions, not predetermined aesthetics. It intentionally allows project-specific properties. A blueprint fails if multiple unrelated prompts would receive the same palette, ratios, font stacks, scene count, or translation candidates.
