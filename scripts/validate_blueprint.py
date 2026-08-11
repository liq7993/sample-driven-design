#!/usr/bin/env python3
"""Validate the structural invariants of a Chinese visual blueprint."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any


REQUIRED_TOP_LEVEL = (
    "meta",
    "self_input",
    "intent",
    "reference_derivations",
    "public_memory_lineage",
    "taste_model",
    "aesthetic_kernel",
    "language_contract",
    "typography",
    "layout",
    "motion_media",
    "creative_collisions",
    "textual_render",
    "graph_trace",
    "evaluation",
    "implementation_contract",
)

REQUIRED_TRANSLATION = (
    "id",
    "source",
    "semantic_nucleus",
    "role",
    "length_budget",
    "candidates",
    "selected",
    "plain_back_translation",
    "semantic_loss",
    "semantic_gain",
    "ambiguity",
    "placement",
    "rationale",
)


def missing_fields(value: Any, fields: tuple[str, ...]) -> list[str]:
    if not isinstance(value, dict):
        return list(fields)
    return [field for field in fields if field not in value]


def validate(data: Any) -> list[str]:
    errors: list[str] = []
    if not isinstance(data, dict):
        return ["root must be a JSON object"]

    for key in REQUIRED_TOP_LEVEL:
        if key not in data:
            errors.append(f"missing top-level key: {key}")

    meta_missing = missing_fields(
        data.get("meta"),
        ("project", "medium", "scope", "detail_level", "status", "iterations", "assumptions", "unknowns"),
    )
    if meta_missing:
        errors.append("meta missing: " + ", ".join(meta_missing))

    self_input_missing = missing_fields(
        data.get("self_input"),
        (
            "version",
            "raw_input_digest",
            "statements",
            "outcome",
            "deliverable",
            "semantic_nuclei",
            "design_problems",
            "branch_plan",
            "hard_constraints",
            "inferred_constraints",
            "prohibitions",
            "assumptions",
            "evaluation_prompts",
            "precedence",
            "change_log",
        ),
    )
    if self_input_missing:
        errors.append("self_input missing: " + ", ".join(self_input_missing))
    elif not data["self_input"]["statements"]:
        errors.append("self_input.statements must not be empty")
    else:
        for index, statement in enumerate(data["self_input"]["statements"]):
            missing = missing_fields(
                statement,
                ("id", "text", "kind", "provenance", "affects"),
            )
            if missing:
                errors.append(
                    f"self_input.statements[{index}] missing: {', '.join(missing)}"
                )

    references = data.get("reference_derivations")
    if not isinstance(references, list) or not references:
        errors.append("reference_derivations must not be empty")
    else:
        for index, reference in enumerate(references):
            missing = missing_fields(
                reference,
                (
                    "source",
                    "observed_principle",
                    "extracted_operator",
                    "mutation",
                    "rejected_resemblance",
                ),
            )
            if missing:
                errors.append(
                    f"reference_derivations[{index}] missing: {', '.join(missing)}"
                )

    taste_missing = missing_fields(
        data.get("taste_model"),
        ("hypotheses", "anti_preferences", "contradictions", "transfer_rules", "update_policy"),
    )
    if taste_missing:
        errors.append("taste_model missing: " + ", ".join(taste_missing))
    elif not data["taste_model"]["hypotheses"]:
        errors.append("taste_model.hypotheses must not be empty")

    language = data.get("language_contract")
    if not isinstance(language, dict):
        errors.append("language_contract must be an object")
    else:
        if language.get("required") is not True:
            errors.append("language_contract.required must be true")
        if "coverage" not in language:
            errors.append("language_contract.coverage is required")
        if "shared_rules" not in language:
            errors.append("language_contract.shared_rules is required")
        modes = language.get("modes")
        if not isinstance(modes, list) or len(modes) < 2:
            errors.append("language_contract.modes must contain at least two modes")
        translations = language.get("translations")
        if not isinstance(translations, list) or not translations:
            errors.append("language_contract.translations must not be empty")
        else:
            for index, translation in enumerate(translations):
                missing = missing_fields(translation, REQUIRED_TRANSLATION)
                if missing:
                    errors.append(
                        f"language_contract.translations[{index}] missing: "
                        + ", ".join(missing)
                    )
                candidates = (
                    translation.get("candidates")
                    if isinstance(translation, dict)
                    else None
                )
                if not isinstance(candidates, list) or len(candidates) < 2:
                    errors.append(
                        f"language_contract.translations[{index}].candidates "
                        "must contain at least two candidates"
                    )

    typography_missing = missing_fields(
        data.get("typography"),
        ("voices", "pairings", "block_controls", "verification"),
    )
    if typography_missing:
        errors.append("typography missing: " + ", ".join(typography_missing))

    layout = data.get("layout")
    if not isinstance(layout, dict):
        errors.append("layout must be an object")
    else:
        scenes = layout.get("scenes")
        if not isinstance(scenes, list) or not scenes:
            errors.append("layout.scenes must not be empty")
        else:
            for index, scene in enumerate(scenes):
                missing = missing_fields(
                    scene,
                    (
                        "id",
                        "purpose",
                        "reading_order",
                        "geometry",
                        "whitespace",
                        "layers",
                        "text_slots",
                        "image_placeholder",
                        "transition",
                        "failure_behavior",
                    ),
                )
                if missing:
                    errors.append(f"layout.scenes[{index}] missing: {', '.join(missing)}")
        states = layout.get("responsive_states")
        if not isinstance(states, list) or len(states) < 2:
            errors.append("layout.responsive_states must contain at least two states")

    motion_missing = missing_fields(
        data.get("motion_media"),
        (
            "progressions",
            "triggers",
            "stable_anchors",
            "text_motion",
            "loading_state",
            "reduced_motion",
            "reasons",
        ),
    )
    if motion_missing:
        errors.append("motion_media missing: " + ", ".join(motion_missing))

    collisions = data.get("creative_collisions")
    meta = data.get("meta") if isinstance(data.get("meta"), dict) else {}
    collision_minimum = 3 if meta.get("detail_level") == "full" else 2
    if not isinstance(collisions, list) or len(collisions) < collision_minimum:
        errors.append(
            f"creative_collisions must contain at least {collision_minimum} directions"
        )
    else:
        for index, collision in enumerate(collisions):
            missing = missing_fields(
                collision,
                (
                    "ingredients",
                    "tension",
                    "synthesis_rule",
                    "expected_effect",
                    "collision_risk",
                    "resolution",
                    "verdict",
                    "selected",
                ),
            )
            if missing:
                errors.append(
                    f"creative_collisions[{index}] missing: {', '.join(missing)}"
                )

    render = data.get("textual_render")
    if not isinstance(render, list) or not render:
        errors.append("textual_render must not be empty")

    evaluation_missing = missing_fields(
        data.get("evaluation"),
        ("threshold", "scores", "aesthetic_gates", "repairs", "unresolved", "verdict"),
    )
    if evaluation_missing:
        errors.append("evaluation missing: " + ", ".join(evaluation_missing))

    trace = data.get("graph_trace")
    if not isinstance(trace, list):
        errors.append("graph_trace must be an array")
    else:
        for index, entry in enumerate(trace):
            missing = missing_fields(
                entry,
                (
                    "node",
                    "iteration",
                    "input_summary",
                    "decision",
                    "rejected_alternatives",
                    "evidence",
                    "loopback",
                ),
            )
            if missing:
                errors.append(f"graph_trace[{index}] missing: {', '.join(missing)}")
        nodes = {entry.get("node") for entry in trace if isinstance(entry, dict)}
        for node in (
            "self_input_compile",
            "taste_model",
            "language_contract",
            "critic",
            "finalize",
        ):
            if node not in nodes:
                errors.append(f"graph_trace must include node: {node}")

    return errors


def load(path: str) -> Any:
    if path == "-":
        return json.load(sys.stdin)
    with Path(path).open("r", encoding="utf-8") as handle:
        return json.load(handle)


def self_test() -> int:
    translation = {key: "test" for key in REQUIRED_TRANSLATION}
    translation["candidates"] = [
        {"mode": "precise_modern", "text": "甲", "mechanism": "test", "risk": "test"},
        {"mode": "concise_literary", "text": "乙", "mechanism": "test", "risk": "test"},
    ]
    translation["placement"] = {"scene_id": "hero", "slot_id": "title"}
    scene = {
        key: "test"
        for key in (
            "id",
            "purpose",
            "reading_order",
            "geometry",
            "whitespace",
            "layers",
            "text_slots",
            "image_placeholder",
            "transition",
            "failure_behavior",
        )
    }
    trace_entry = {
        "iteration": 1,
        "input_summary": "test",
        "decision": "test",
        "rejected_alternatives": [],
        "evidence": [],
        "loopback": None,
    }
    collision = {
        key: "test"
        for key in (
            "ingredients",
            "tension",
            "synthesis_rule",
            "expected_effect",
            "collision_risk",
            "resolution",
            "verdict",
            "selected",
        )
    }
    fixture = {key: {} for key in REQUIRED_TOP_LEVEL}
    fixture.update(
        {
            "meta": {
                "project": "test",
                "medium": "website",
                "scope": "multi-scene",
                "detail_level": "full",
                "status": "final",
                "iterations": 1,
                "assumptions": [],
                "unknowns": [],
            },
            "self_input": {
                "version": "1.0",
                "raw_input_digest": "test request",
                "statements": [
                    {
                        "id": "u1",
                        "text": "test",
                        "kind": "request",
                        "provenance": "explicit_current_user",
                        "affects": ["layout"],
                    }
                ],
                "outcome": "test",
                "deliverable": "website",
                "semantic_nuclei": ["test"],
                "design_problems": ["test"],
                "branch_plan": ["language"],
                "hard_constraints": ["test"],
                "inferred_constraints": [],
                "prohibitions": [],
                "assumptions": [],
                "evaluation_prompts": ["Does it pass?"],
                "precedence": ["explicit_current_user"],
                "change_log": [],
            },
            "reference_derivations": [
                {
                    "source": "test",
                    "observed_principle": "test",
                    "extracted_operator": "test",
                    "mutation": "test",
                    "rejected_resemblance": [],
                }
            ],
            "public_memory_lineage": None,
            "intent": {
                "audience": "test",
                "task": "test",
                "desired_emotion": [],
                "content_roles": [],
                "principles": [],
                "non_goals": [],
                "no_copy": [],
            },
            "taste_model": {
                "hypotheses": [
                    {
                        "hypothesis": "test",
                        "evidence": [],
                        "counterexamples": [],
                        "confidence": 0.5,
                        "generalizes_to": [],
                        "does_not_imply": [],
                    }
                ],
                "anti_preferences": [],
                "contradictions": [],
                "transfer_rules": [],
                "update_policy": "merge evidence",
            },
            "aesthetic_kernel": {
                "tension_axes": [],
                "structural_anchor": "test",
                "counterforces": [],
                "variable_properties": [],
                "invariant_constraints": [],
                "palette_logic": {},
                "originality_statement": "test",
            },
            "language_contract": {
                "required": True,
                "modes": ["precise_modern", "concise_literary"],
                "coverage": "all visible strings",
                "shared_rules": [],
                "translations": [translation],
            },
            "typography": {
                "voices": [],
                "pairings": [],
                "block_controls": {},
                "verification": {},
            },
            "layout": {
                "viewport": {},
                "grid": {},
                "regions": [],
                "scenes": [scene],
                "responsive_states": [{}, {}],
            },
            "motion_media": {
                "progressions": [],
                "triggers": [],
                "stable_anchors": [],
                "text_motion": {},
                "loading_state": {},
                "reduced_motion": {},
                "reasons": [],
            },
            "creative_collisions": [collision, collision, collision],
            "textual_render": [
                {
                    "scene_id": "hero",
                    "ascii_stage": "test",
                    "visible_copy": [],
                    "image_placeholders": [],
                    "layers": [],
                    "interaction": "test",
                    "handoff": "test",
                }
            ],
            "graph_trace": [
                {"node": node, **trace_entry}
                for node in (
                    "self_input_compile",
                    "taste_model",
                    "language_contract",
                    "critic",
                    "finalize",
                )
            ],
            "evaluation": {
                "threshold": 80,
                "scores": {},
                "aesthetic_gates": {},
                "repairs": [],
                "unresolved": [],
                "verdict": "test",
            },
            "implementation_contract": {
                "assets": [],
                "structure": [],
                "tokens": {},
                "responsive_behavior": {},
                "motion": {},
                "text_model": {},
                "copy_edit_serialization": {},
                "accessibility": [],
                "fonts_and_licenses": {},
                "verification_cases": [],
            },
        }
    )
    errors = validate(fixture)
    if errors:
        print("self-test failed: " + "; ".join(errors), file=sys.stderr)
        return 1
    try:
        import jsonschema
    except ImportError:
        pass
    else:
        schema_path = Path(__file__).resolve().parents[1] / "assets" / "blueprint.schema.json"
        with schema_path.open("r", encoding="utf-8") as handle:
            jsonschema.Draft202012Validator(json.load(handle)).validate(fixture)
    print("self-test passed")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("blueprint", nargs="?", help="JSON file path, or - for stdin")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()

    if args.self_test:
        return self_test()
    if not args.blueprint:
        parser.error("provide a blueprint file or use --self-test")

    try:
        data = load(args.blueprint)
    except (OSError, json.JSONDecodeError) as exc:
        print(f"invalid JSON input: {exc}", file=sys.stderr)
        return 2

    errors = validate(data)
    if errors:
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1
    print("blueprint structure passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
