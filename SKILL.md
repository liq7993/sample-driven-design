---
name: sample-driven-design
description: Use a sample-driven design OS to turn short or underspecified requests into original websites, apps, conversation UIs, comics, artwork lettering or watermarks, repository READMEs, visual briefs, DESIGN.md files, validated textual JSON blueprints, or implementation plans. Use when Codex should learn a problem-solving pattern from curated site or GitHub README samples; temporarily inspect a named official website without permanently storing it; design or rewrite a pure Chinese or English open-source README; reconstruct, transfer, or fuse recognizable visual qualities; choose a style from composable axes; improve Chinese copy, fonts, semantic emphasis, line breaking, layout, and copyability; preserve explicit user taste without universalizing it; prevent developer metadata, raw AI output, meaningless code, mojibake, placeholder residue, or repeated explanations from leaking into a finished interface; or verify and repair a design through evidence-backed feedback loops.
---

# Sample-Driven Design OS

Solve each design problem again from evidence. Do not train a model, fill a universal template, or treat a brand name as a theme token. Use 25 curated site cases and a separate 25-case GitHub README corpus as worked examples of how to observe, hypothesize, transfer, reject, implement, and verify. Use the official-site registry as an open bibliography: fetch named or relevant sites only when the current task needs them, compile a temporary sample, and discard it unless the user explicitly asks to promote it.

## Core model

```text
preinput_mount
  ├─ 25 seed cases
  ├─ 25 GitHub README cases
  ├─ official-site registry
  ├─ style grammar
  ├─ Chinese design rules
  ├─ opt-in taste memory
  └─ negative specimens
        ↓
raw_user_input → self_input_compile → Design OS ⇄ verifier → output_adapter
                                      ↑          │
                                      └─ repair ─┘
```

Keep public samples, project facts, user taste, and temporary observations in separate namespaces. A public site becomes personal preference evidence only after the user explicitly likes, rejects, or modifies a transferable operator.

## Mount only what the task needs

Read [references/design-os.md](references/design-os.md) for the state graph. Always read [references/self-input.md](references/self-input.md). Then route selectively:

- Seed selection or a named website: read [references/sample-contract.md](references/sample-contract.md) and query `scripts/design_os.py`.
- GitHub repository README creation or revision: read [references/readme-design.md](references/readme-design.md) and query the retained README corpus.
- Style selection, reconstruction, transfer, or fusion: read [references/style-grammar.md](references/style-grammar.md).
- Any Simplified Chinese output or mixed CJK/Latin interface: read [references/chinese-design.md](references/chinese-design.md).
- Any user-facing frontend, AI-generated interface, renderer, copy/export surface, or implementation: read [references/surface-purity.md](references/surface-purity.md).
- Comic or webtoon lettering and balloons: read [references/comics.md](references/comics.md).
- Illustration titles, signatures, attribution, or protective watermarks: read [references/illustration-marks.md](references/illustration-marks.md).
- Chinese typography implementation or signoff: use the difficult cases in [references/specimen-corpus.md](references/specimen-corpus.md).
- Machine JSON or a textual website blueprint: read [references/blueprint-contract.md](references/blueprint-contract.md) and validate with `scripts/validate_blueprint.py`.
- Implementation, comparison, or final signoff: read [references/verification.md](references/verification.md).
- Format selection: read [references/output-adapters.md](references/output-adapters.md).

Do not load every seed or every URL. Normally mount one structural anchor and one or two counterforces.

## Compile SelfInput first

Convert the user's words into an auditable task object before retrieving samples. Preserve exact statements and provenance; distinguish explicit constraints, project facts, prior taste, and safe inferences. Produce a problem signature that includes medium, page archetype, user job, content density, real text roles, assets, viewport, interaction, desired tensions, prohibited resemblance, output form, and evaluation questions. For every user-facing artifact, compile a `surface_contract` that declares allowed visible roles, operational states, forbidden internal material, raw-output policy, code policy, encoding policy, redundancy budget, and the destination for diagnostics.

SelfInput is not hidden chain-of-thought. It is a concise contract downstream nodes can inspect. On feedback, patch SelfInput, invalidate affected state, and rerun only responsible branches.

## Resolve samples

Run one of:

```bash
# Run from this skill directory.
python3 scripts/design_os.py --list-seeds
python3 scripts/design_os.py --match "中文 旗舰 产品 叙事"
python3 scripts/design_os.py --resolve apple
python3 scripts/design_os.py --resolve samsung
python3 scripts/design_os.py --readme-samples
python3 scripts/design_os.py --match-readme "中文 简洁 安装 开源 仓库"
python3 scripts/design_os.py --resolve-readme shadcn-ui-readme
python3 scripts/design_os.py --styles
python3 scripts/design_os.py --taste-memory
```

Resolution order:

1. Use a named seed when the user explicitly requests it.
2. Otherwise match the problem signature, not superficial color or popularity.
3. If a named or useful site is registry-only, browse its current official pages and compile an ephemeral sample.
4. If no pointer exists, search current primary sources, then compile the same ephemeral contract.
5. Record rejected samples and why they are incompatible.

For a recognizable reference, select a fidelity mode:

- `reconstruction`: preserve capability, hierarchy, pacing, and atmosphere for study; replace trademarks, proprietary assets, copy, fonts, and source code.
- `transfer`: keep operators and suitability conditions; re-solve palette, type, geometry, sequence, media, and language.
- `fusion`: use one structural anchor and at most two counterforces with role separation.
- `original`: use samples only as critique and counterexample surfaces.

Never promote an ephemeral sample automatically. Promotion requires an explicit user request plus completed provenance, counterexamples, transfer limits, and tests.

## Preserve explicit feedback without making it universal

Query `python3 scripts/design_os.py --taste-memory` only when the current user or project explicitly opts into the bundled creator taste, or when continuing the same documented project. Treat every entry as evidence with provenance, confidence, counterexamples, transfer limits, and required tests—not as a global theme. A later contradiction lowers confidence or narrows scope; it does not silently overwrite the earlier record.

For paired Chinese display lines, distinguish semantic emphasis from positional novelty. Preserve syntactic alignment by default; use luminance, opacity, weight, or project-semantic color only when the mapping remains readable in grayscale, keeps punctuation attached, respects negation scope, and survives actual-font plus fallback measurements. Any offset must explain a reading-order or narrative job and pass wide, narrow, and forced-fallback screenshots.

## Run the OS

The OS is a protocol, not one giant prompt. Execute and record these services:

1. `task_router`: choose page archetype and output adapter.
2. `sample_resolver`: mount seed or ephemeral cases.
3. `relation_compiler`: separate observation, declared value, product evidence, causal hypothesis, operator, and rejected resemblance.
4. `style_resolver`: compose style axes and reject incompatible presets.
5. `aesthetic_kernel`: choose one structural anchor, one dominant tension, and one or two counterforces.
6. `language`: rewrite Simplified Chinese from its semantic nucleus and placement budget.
7. `typography`: choose real font voices, spacing, line breaks, fallbacks, and copy behavior.
8. `composition`: solve hierarchy, geometry, density, responsive states, media roles, and components.
9. `motion`: assign only motions that reveal state, hierarchy, continuity, or meaning.
10. `surface_projector`: transform domain, transport, AI, and diagnostic state into an allowlisted public projection shared by screen, copy, export, and accessibility surfaces.
11. `critic`: identify the most embarrassing remaining defect and emit a repair packet.

Allow reverse edges. A Chinese rewrite may change geometry; a missing product asset may reject a cinematic style; a font failure may force new line breaks; a verifier failure must return to the responsible service.

## Use style as grammar

Do not answer with a flat label such as `minimal`, `Apple-like`, or `glassmorphism`. Compose values for structure, density, typography, material, imagery, motion, tone, evidence, chrome, and commerce. A preset is a conditional recipe, not an immutable theme.

Keep the resolved recipe machine-stable: select exactly one legal value per axis from `assets/preinput/style-grammar.v1.json`. Put concrete project expressions, role-specific font stacks, secondary materials, and source descriptors in a separate `project_expression` map. A counterforce may propose an axis override only with its job, trigger, conflict, and rejection rule; after resolution, the axis still has one value. Never join enums with `+`, `/`, or an invented synonym. For a `DESIGN.md`, show both the legal base recipe and its concrete project expression when style lineage matters.

When an external DESIGN.md collection is present, treat it as a raw style source. Split transferable relations from brand tokens and non-negotiable imitation rules. Do not copy a source file into a project unchanged unless the user explicitly requests a study artifact.

## Make Chinese structural

Design Simplified Chinese before final layout. Run intralingual rewriting even when input is already Chinese. Keep controls, prices, errors, permissions, legal text, and irreversible actions direct. For expressive text, record source, semantic nucleus, candidates, selection, plain back-translation, loss, gain, ambiguity, length budget, and placement.

Use actual loaded CJK fonts and real weights. Do not fake quality with text stroke, synthetic bold/slant, or extreme negative tracking. Deliberate headline lines need separate wrappers, measured boxes, actual-font checks, target-viewport screenshots, and visual ink-collision inspection. Preserve selectable text, manual breaks, list markers, quotations, and code when copied.

## Keep the finished surface pure

Treat API contracts, model names, provider state, backend status, skill ids, traces, request ids, raw JSON, stack messages, environment keys, parser residue, and hidden reasoning as non-public by default. Never render an entire domain or transport object and never use unparsed model text as a visual fallback. Map recoverable failures into user-actionable product language; keep diagnostics in logs or a separately authorized developer surface.

Assign every visible unit one user job and one primary location. A summary, formula block, explanation, tooltip, export, or status line may repeat information only when the second placement serves a distinct task. Reject `undefined`, `[object Object]`, unintended code fences, raw braces/keys, replacement characters, mojibake, broken escapes, placeholder copy, and duplicated conclusions before render. See [references/surface-purity.md](references/surface-purity.md) for the binding contract and adversarial checks.

For a repository README, route by reader job before drafting. A router, quickstart, source-build guide, SDK handbook, community surface, and catalog require different densities. Select one README anchor and at most two counterforces; transfer their operators and tests, not their prose, badge rows, images, or section order. Keep generation process, sample rankings, OS terminology, local paths, secrets, and validation internals out of the public README.

## Verify and repair

Do not use self-assigned scores as evidence. For implementations, prefer rendered screenshots, computed typography, task completion, responsive and accessibility checks, loading/failure states, public-projection inspection, malformed-response tests, and copy/export serialization. For plans, provide falsifiable user prompts and mark unrun gates provisional.

Every failure returns a repair packet:

```text
criterion → evidence → responsible_service → preserved_state → required_change → rerun_scope
```

Finish only when required gates pass or the result is honestly marked provisional with unresolved risks.

## Choose the output adapter

Follow the user's requested artifact. If unspecified:

- For a request to build or change a project, implement and verify it; do not dump internal state.
- For a reusable project design language, output `DESIGN.md`.
- For a repository-facing introduction or open-source handoff, output a rendered and link-checked `README.md` using [references/readme-design.md](references/readme-design.md).
- For a planning request, output a concise design direction plus textual spatial render.
- For machine orchestration, output a validated JSON design state.
- For a narrow visual choice, output the decision, evidence, and rejection rationale.

The OS state is not automatically the user-facing result.

## Boundaries

- Store human-authored observations, operators, tests, and official URLs; do not redistribute site or README screenshots, source prose, badge rows, logos, proprietary fonts, or source code.
- Use living artists only for high-level traits; do not imitate a signature identity or claim authorship.
- Do not claim a temporary fetch, planned test, or unavailable font passed.
- Do not let public references silently update personal taste memory.
- Do not preserve temporary fetch artifacts in the skill repository.

Before shipping changes to this skill, run:

```bash
python3 scripts/design_os.py --validate
python3 scripts/design_os.py --self-test
python3 scripts/validate_blueprint.py --self-test
python3 /path/to/skill-creator/scripts/quick_validate.py .
```
