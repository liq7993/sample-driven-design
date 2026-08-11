# SelfInput contract

SelfInput is an auditable second-stage brief, not private chain-of-thought.

## Required fields

```text
version
raw_input_digest
statements[]: id, exact_text, kind, provenance, affects
outcome
deliverable
problem_signature
semantic_nuclei[]
user_jobs[]
content_roles[]
asset_facts[]
design_problems[]
hard_constraints[]
inferred_constraints[]
prohibitions[]
assumptions[]
sample_questions[]
evaluation_prompts[]
surface_contract
precedence[]
change_log[]
```

`problem_signature` covers medium, page archetype, audience, task, content density, text lengths, Chinese roles, available media, viewport, interaction, desired tensions, evidence level, fidelity mode, and output adapter.

For every user-facing deliverable, `surface_contract` must contain visible user jobs, allowed content roles, operational-state language, forbidden developer/raw channels, code and encoding policies, semantic redundancy budgets, diagnostic destination, public projection owner, and consistency surfaces. Read [surface-purity.md](surface-purity.md). For a non-visible artifact, use `not_applicable` with a reason rather than omitting the field.

## Provenance order

```text
explicit current user
> latest artifact critique
> prior explicit taste
> current project fact
> public sample observation
> safe default
```

Never present an inference as explicit preference. Short prompts may expand consequences, not invent content, assets, brand values, or taste.

## Change handling

On feedback:

1. Append the exact statement.
2. Patch affected constraints or evaluation questions.
3. Mark invalidated OS services.
4. Preserve unaffected verified state.
5. Record the repair result in `change_log`.

Feedback about developer residue, nonsense code, raw model text, corruption, placeholders, or repeated explanations patches `surface_contract` first. Invalidate `surface_projector` and dependent verification; preserve layout and style state unless evidence shows they caused the leakage.
