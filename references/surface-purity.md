# Finished-surface purity contract

Apply this contract to every user-facing page, app, conversation surface, generated artifact, copy action, and export. Purity means that the finished surface contains only product content that serves the user's task. It does not mean hiding necessary limitations or errors.

## Classify before rendering

Classify every candidate value into exactly one channel:

- `product_content`: requested result, evidence, controls, navigation, and labels required for the user job.
- `product_operation`: loading, empty, success, limitation, error, and recovery states expressed in user vocabulary.
- `developer_diagnostic`: provider, model, backend, API, contract, schema, skill id, trace, request id, stack, environment, parser, and internal status.
- `untrusted_raw`: model text before validation, arbitrary JSON, tool output, HTML, Markdown fences, source code, OCR residue, and third-party error bodies.

Only the first two channels may enter the default finished surface. A developer surface must be separately authorized, clearly labeled, off by default, and isolated from screenshots, copy, exports, and ordinary navigation.

## SelfInput extension

For a user-facing deliverable, require:

```text
surface_contract:
  audience_surface
  visible_user_jobs[]
  allowed_content_roles[]
  operational_state_map[]: state, user_meaning, visible_copy, recovery
  forbidden_leaks[]
  raw_output_policy
  code_and_markup_policy
  encoding_policy
  redundancy_budget[]: semantic_unit, primary_location, allowed_secondary_job
  diagnostic_destination
  public_projection_owner
  consistency_surfaces[]: screen, clipboard, export, accessibility
```

If the deliverable has no user-visible surface, set `surface_contract: not_applicable` with a reason. Do not silently omit it.

## Projection firewall

Use this boundary:

```text
domain / network / AI / tools / diagnostics
  → parse
  → schema validate
  → normalize language and encoding
  → classify channel
  → deduplicate semantic units
  → build allowlisted public projection
  → render / copy / export / accessibility
```

- Render discriminated public view models, not full API, domain, graph, or tool objects.
- Keep raw values for diagnostics only. A parse failure produces a safe product state, never `steps=[raw]`, `answer=raw`, or `JSON.stringify(object)` in the interface.
- Use the same public projection for screen, clipboard, export, print, notifications, and accessible names. A clean screen with a dirty export still fails.
- Do not pass hidden fields through a public view model merely because the current component does not render them.

## Visible-content rules

### Developer leakage

Default UI must not expose provider/model names, backend connectivity, internal skill or route names, schema/contract versions, traces, request ids, source paths, environment keys, HTTP status text, stacks, prompt text, reasoning fields, token counts, or parser failures. Translate only the consequence and next action the user needs.

### Raw and code-shaped leakage

Show code, JSON, Markdown, LaTeX source, logs, or formulas only when the product task requires that representation and it has an intentional renderer. Otherwise reject or normalize:

- `undefined`, `null` used as copy, `NaN`, `[object Object]`;
- unintended `{ "key": ... }`, arrays, code fences, language tags, or serialized objects;
- HTML tags, prompt prefaces, “here is the JSON”, chain-of-thought, or tool transcripts;
- unmatched delimiters, broken escapes, literal control characters, or unsupported markup commands.

Never improve appearance by hiding malformed raw text with clipping, blur, `overflow: hidden`, or a code font.

### Encoding integrity

Reject replacement characters, known mojibake clusters, invalid Unicode, control-character corruption, and damaged escape sequences before projection. Recovery may normalize a known reversible transport error, but the normalized value must then pass semantic and renderer validation. If confidence is low, show a safe retry state and keep the corrupt source diagnostic-only.

### No second explanation

Define semantic units such as `problem`, `result`, `derivation`, `evidence`, `caveat`, and `next_action`. Give each unit one primary location.

- Do not repeat the same result in message, last step, answer card, summary, tooltip, and footer.
- Do not extract every formula from already visible steps into another always-open formula block.
- A second placement is allowed only for a distinct job, such as a compact answer pinned while derivation scrolls, or a self-check that tests rather than paraphrases.
- If a supplemental block adds no new decision, evidence, perspective, or action, delete it.
- Prefer integrating explanation into the responsible step over appending a generic “二次讲解” section.

## Error and fallback contract

Map each failure to `user meaning → safe copy → available recovery`. Examples:

- Provider timeout → “暂时未能生成结果” → retry.
- Unsupported input → explain the supported boundary → edit input or choose another path.
- Malformed model response → “结果格式异常，未展示不可靠内容” → regenerate.
- Missing media → stable placeholder with task meaning → upload or continue without it.

Log the technical cause separately. Never concatenate third-party error bodies or internal exception messages into product copy.

## Verification gates

Inspect the built artifact, not just source strings:

1. Enumerate visible text, accessible names, notifications, clipboard output, print, and export.
2. Search rendered and serialized output for internal identifiers and code-shaped residue.
3. Inject malformed AI responses: fenced JSON, explanatory prefaces, empty content, duplicate fields, invalid escapes, replacement characters, HTML, and stack-like text.
4. Exercise offline, timeout, unsupported, empty, partial, and recovery states with developer mode off.
5. Compare semantic units across regions; justify every repeated unit by a distinct user job.
6. Verify screenshots at target viewports and copy/export artifacts contain the same public projection.
7. Confirm diagnostics remain available to developers without entering the finished surface.

Forbidden fingerprints are contextual, not a blind global blacklist. A code editor may legitimately show code; a provider settings screen may show provider names. The `surface_contract` must explicitly authorize that user job and location.

## Worked specimen: solver interface

| Candidate content | Classification | Finished-surface treatment |
|---|---|---|
| subject and problem type | product content only if they help find or understand work | natural user labels; omit if merely pipeline metadata |
| backend, model, internal skill, contract | developer diagnostic | logs or explicit diagnostics surface |
| malformed model text | untrusted raw | never reuse as both steps and answer; show safe retry state |
| formula already inside a derivation step | product content | do not repeat in an open formula dump; offer an intentional compact reference if useful |
| summary that paraphrases the final answer | duplicate semantic unit | delete or replace with a distinct intuition/checking job |
| broken LaTeX or mojibake | invalid content | normalize only when reversible and revalidated; otherwise reject before render |

When this gate fails, return to `surface_projector`; return to the producing service as well if the public projection cannot be repaired without inventing content.
