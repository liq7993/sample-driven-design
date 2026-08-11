# Style grammar

Treat style as a conditional composition, not a label.

## Axes

- `structure`: `single-stage`, `chapter-scroll`, `editorial-stream`, `tool-shell`, `catalog-grid`, `split-field`, `spatial-canvas`.
- `density`: `ceremonial-low`, `airy`, `balanced`, `information-rich`, `operational-dense`.
- `typography`: `neo-grotesk`, `humanist-sans`, `song-editorial`, `kai-literary`, `xingkai-accent`, `mono-technical`, `display-hybrid`.
- `material`: `flat-paper`, `ink-paper`, `soft-glass`, `polished-metal`, `fabric-warm`, `high-contrast-screen`, `raw-utility`.
- `imagery`: `product-evidence`, `artifact-led`, `documentary`, `editorial-art`, `illustration-system`, `data-first`, `type-led`, `mixed-media`.
- `motion`: `none`, `micro-state`, `continuity`, `chapter-reveal`, `spatial`, `cinematic-controlled`.
- `tone`: `quiet-confident`, `warm-human`, `precise-technical`, `literary`, `playful`, `institutional`, `urgent-commercial`.
- `evidence`: `spec-led`, `demo-led`, `case-led`, `artifact-led`, `process-led`, `editorial-led`, `trust-led`.
- `chrome`: `invisible`, `minimal`, `editorial`, `tool-like`, `commerce-forward`.
- `commerce`: `none`, `soft-conversion`, `balanced`, `direct-response`, `catalog-first`.

The seed corpus preserves compact source descriptors such as `full-bleed`, `sparse`, or `product-sculpture`. Treat them as observed source vocabulary. The style resolver must map them into the current grammar, record the mapping, and may reject them; never copy them directly into the output recipe.

## Resolved representation

```text
base_recipe: exactly one registered value for each of the ten axes
project_expression: concrete layout, font roles, materials, imagery, and behavior
counterforces[]: job, proposed_override, trigger, conflict, rejection_rule
mapping_trace[]: source_descriptor, target_axis, mapped_value, reason
```

`song-editorial + humanist-sans` is not a valid axis value. Use `display-hybrid` as the base value and assign Song and sans families to roles in `project_expression.typography`. Likewise, `process-led` belongs to the evidence axis, not imagery. The purpose of the strict base recipe is comparison and orchestration; the project expression carries visual specificity.

## Preset contract

A preset specifies axis values, page archetypes, asset requirements, applicability, contraindications, Chinese mutations, and tests. It never mandates a brand color, proprietary font, logo, or exact component.

## Resolution

1. Choose page archetype before preset.
2. Reject presets incompatible with user job or available assets.
3. Select one structural recipe.
4. Add at most two counterforces with distinct roles.
5. Resolve all counterforces back to one legal value per axis; never serialize a list or joined value into `base_recipe`.
6. Mutate recognizable references across at least two of palette, typography, geometry, sequence, imagery, or interaction unless in explicit reconstruction mode.
7. Re-run language and typography after style composition.

## External DESIGN.md

Parse an external design reference into atmosphere, roles, axes, component relations, responsive behavior, brand tokens, and imitation rules. Keep relations and conditional advice. Quarantine exact brand tokens and non-negotiable imitation instructions outside reconstruction mode.
