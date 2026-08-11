# Verification and repair

## Evidence order

1. Rendered artifact at target viewport.
2. Browser measurements, computed styles, loaded fonts, interaction, accessibility, and copy tests.
3. User-task completion and first-person benchmark prompts.
4. Current primary-source comparison.
5. Rationale and provisional hypothesis.

Self-scores are summaries, not evidence.

## Required gates

- `request_fidelity`: every explicit need and prohibition is represented.
- `sample_compatibility`: selected sample solves a matching problem and contraindications are addressed.
- `originality`: brand assets, copy, tokens, and choreography are not silently copied.
- `chinese_language`: semantic fidelity, naturalness, specificity, and claim safety pass.
- `font_loading`: actual family, weight, license, glyph coverage, and fallback are known.
- `headline_collision`: boxes and visual ink do not touch or crop.
- `headline_line_intent`: every deliberate line remains one line at wide, middle, narrow, zoom, actual-font, and forced-fallback states; no emergency wrap or clipping changes the sentence structure.
- `semantic_emphasis`: alignment, luminance, opacity, hue, weight, and motion match the intended semantic relation; faded text remains readable, hue is not the only carrier, punctuation stays attached, and negation scope is not reversed during a fast scan.
- `hierarchy`: thumbnail, grayscale, and dense-state reading order remain clear.
- `responsive`: wide, narrow, zoom, long-content, and failure states work.
- `media`: asset quality, crop, alt, loading, and missing-media fallback are credible.
- `interaction`: keyboard, touch, reduced motion, loading, empty, error, and recovery states work where relevant.
- `copy_edit`: serialized text preserves structure.
- `surface_purity`: default UI contains only product content and user-actionable operational states; developer diagnostics and untrusted raw values remain isolated.
- `projection_firewall`: render, clipboard, export, print, and accessibility consume the same allowlisted public projection.
- `encoding_integrity`: replacement characters, mojibake, broken escapes, invalid Unicode, and unsupported markup do not reach the finished surface.
- `semantic_nonredundancy`: each result, derivation, evidence item, caveat, and next action has one primary location; every repeat has a distinct user job.
- `repository_readme`: when the artifact is a README, repository identity, primary reader action, commands, links, support and issue boundaries, security route when needed, license, and product/source distinctions are correct; generation process and sample analysis remain absent from the public document.

## Repair packet

```text
criterion
evidence
responsible_service
preserved_state
required_change
invalidated_fields
rerun_scope
new_result
```

Repair the smallest responsible scope, then rerun all dependent gates. Keep unresolved items explicit and mark the artifact provisional.

## Regression suite

Test at least:

1. High-fidelity product-story reconstruction without proprietary assets.
2. Transfer of the same operators to a Chinese brand with different content and typography.
3. Fusion of one structural anchor and two counterforces.
4. A dense tool or conversation UI that correctly rejects a sparse cinematic landing-page seed.
5. A registry-only named site that triggers live ephemeral compilation rather than invented stored knowledge.
6. An AI-backed tool receiving fenced JSON, malformed markup, duplicate explanations, internal errors, and corrupted characters without leaking them into screen, copy, or export.
7. A Chinese GitHub README routed once as a concise repository gateway and once as a long catalog, proving that required density follows the reader job rather than a fixed line target.
