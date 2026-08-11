# Chinese-first design pack

## Language

Treat Simplified Chinese as source content. For high-impact text record source, semantic nucleus, role, length budget, candidates, selected line, plain back-translation, semantic loss, gain, ambiguity, evidence claim, and placement.

Use precise modern Chinese for controls, status, errors, prices, permissions, legal text, destructive actions, and technical requirements. Literary compression is allowed only when nearby context restores omitted facts. Reject forced four-character symmetry, empty superlatives, slogan chains, and translation-shaped syntax.

## Typography

Choose voices before files. Define role, register, content length, glyph coverage, actual weight, fallback, punctuation, optical size, line height, tracking, measure, alignment, and writing mode.

Default safety for Chinese display text:

- Use real CJK fonts and available weights.
- Start near neutral tracking; values below `-0.03em` require rendered evidence.
- Start multi-line leading around `1.00–1.12`; values below `0.96` require rendered evidence.
- Do not use text stroke, synthetic bold, or synthetic slant as quality substitutes.
- Wrap deliberate lines separately and inspect visual ink, not only DOM boxes.

## Composition

Chinese changes line count, density, punctuation, rhythm, and image balance. Re-solve layout after rewriting. Test short and long titles, dense punctuation, quotations, numbers, units, dates, URLs, code, emoji, and rare glyph fallback.

## Semantic emphasis in display text

Treat alignment, line breaks, luminance, opacity, hue, weight, and motion as semantic operators. Do not introduce an offset merely to make a title look less ordinary.

For every paired or manually broken Chinese headline:

1. Store each intended line as a separate selectable wrapper. Record the exact line count and syntactic relationship.
2. Preserve a common alignment edge when the lines form a parallel statement, contrast, question/answer, or cause/result. An offset needs a named reading-order or narrative job.
3. Prevent emergency wrapping with measured font size, measure, and responsive rules. `white-space: nowrap` is acceptable only when the container and fallback font are proven to fit; clipping is never a repair.
4. Map emphasis to meaning. A faded word must remain readable; a colored word must belong to the project palette and keep sufficient luminance contrast over every image crop.
5. Do not encode meaning through hue alone. Verify grayscale, common color-vision conditions, and a no-image or forced-colors equivalent.
6. Preserve negation scope. Styling only `空` inside `并不空` can make a fast scan read the opposite claim; test the emphasized unit, nearby context, and plain back-translation. Style `不空` as a unit when needed.
7. Keep punctuation visually attached. A separately dimmed full stop must not resemble a floating icon, orbit node, or accidental residue.
8. Verify the actual loaded CJK face and at least one forced fallback at wide, middle, and narrow viewports. Compare exact line count, ink collision, crop, contrast, and reading order.

Prefer this repair order: restore intended line wrappers → restore syntactic alignment → resize or widen the measure → assign semantic luminance/color → verify negation and punctuation → add motion only if it reveals the same relation.

## Copy and editing

Visible text remains selectable. Preserve semantic headings, list markers, quotation structure, code fences, manual breaks, and link targets when copying. Visual-only markers need an accessible and clipboard-safe equivalent.
