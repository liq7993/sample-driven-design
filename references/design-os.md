# Design OS protocol

## State namespaces

Keep these independent:

- `preinput`: site seed index, GitHub README corpus, URL registry, style grammar, Chinese rules, negative specimens.
- `self_input`: current request compiled into a problem signature and constraints.
- `project_state`: content, assets, implementation facts, unknowns, and test results.
- `surface_projection`: allowlisted user-visible units plus semantic ownership and consistency targets.
- `diagnostic_state`: raw provider, parser, trace, exception, and debugging evidence that must not enter the finished surface.
- `public_samples`: curated or ephemeral observations about public artifacts.
- `taste_memory`: explicit user reactions with confidence and transfer limits.
- `evidence_ledger`: sources, screenshots, measurements, failures, and provisional claims.

## Graph

```text
preinput_mount
  → self_input_compile
  → task_router
  → sample_resolver
  → relation_compiler
  → style_resolver
  → aesthetic_kernel
  → language
  → typography
  → composition
  → media_motion
  → implementation_or_render
  → surface_projector
  → verifier
      ├─ pass → output_adapter
      └─ repair_packet → responsible service → verifier
```

## Service contracts

### `preinput_mount`

Load indexes first. Load full seed, style, Chinese, or negative records only after routing. Record dataset versions.

### `self_input_compile`

Preserve user statements, compile the problem signature, classify assumptions, declare output and evaluation questions, and freeze prohibitions.

### `sample_resolver`

Return one anchor and zero to two counterforces. Include compatibility evidence, conflicts, fidelity mode, and rejected candidates. A registry-only result produces a live-fetch plan, not invented sample knowledge.

### `relation_compiler`

Separate `observed_fact`, `declared_value`, `output_evidence`, and `causal_hypothesis`. A hypothesis includes confidence and counterexample. Convert only supported relations into operators.

### `style_resolver`

Compile style axes and page archetype. Reject preset traits that conflict with content, assets, language, or task density.

### Design branches

Language, typography, composition, media, motion, and components share state. Each declares decisions, evidence, unknowns, and invalidation dependencies.

### `surface_projector`

Classify candidate content as product, operational, diagnostic, or untrusted raw; validate and normalize it; deduplicate semantic units; and emit an allowlisted public projection. Screen, copy, export, print, and accessibility must consume this projection rather than domain, transport, AI, graph, or tool objects. On failure, preserve diagnostics outside the finished surface and return to the responsible producer when projection alone cannot repair the content.

### `verifier`

Use independent evidence. A failure names its responsible service and the smallest rerun scope. Never raise a status because loop budget ended.

### `output_adapter`

Serialize only what the chosen artifact needs. Keep the full state internal unless machine orchestration or audit is requested.

## Feedback and memory

Apply user feedback to `self_input` first. Update `taste_memory` only for explicit likes, rejections, or modifications. Preserve contradictions. An ephemeral public sample is promoted only through a separate curation action.
