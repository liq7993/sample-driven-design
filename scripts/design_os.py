#!/usr/bin/env python3
"""Query and validate the local preinput layer for Sample-Driven Design OS."""

from __future__ import annotations

import argparse
import difflib
import json
import re
import sys
from pathlib import Path
from typing import Any, Iterable


ROOT = Path(__file__).resolve().parents[1]
PREINPUT = ROOT / "assets" / "preinput"
FILES = {
    "seeds": PREINPUT / "seed-samples.v1.json",
    "readmes": PREINPUT / "readme-samples.v1.json",
    "registry": PREINPUT / "official-sites.v1.json",
    "styles": PREINPUT / "style-grammar.v1.json",
    "negatives": PREINPUT / "negative-samples.v1.json",
    "taste": PREINPUT / "taste-memory.v1.json",
}

REQUIRED_AXES = {
    "structure",
    "density",
    "typography",
    "material",
    "imagery",
    "motion",
    "tone",
    "evidence",
    "chrome",
    "commerce",
}

ALLOWED_SEED_STATUSES = {
    "seed_verified",
    "seed_verified_pointer",
    "seed_verified_secondary",
    "seed_partial_dynamic",
    "seed_reverify_before_use",
}

ALLOWED_README_ARCHETYPES = {
    "repository-router",
    "concept-and-adoption",
    "quickstart-product",
    "source-build-guide",
    "sdk-handbook",
    "product-repository-boundary",
    "community-mission",
    "bilingual-ecosystem",
    "readme-as-catalog",
}

REQUIRED_SURFACE_PURITY_NEGATIVES = {
    "developer-surface-leak",
    "raw-fallback-leak",
    "explanation-echo",
    "code-shaped-garbage",
    "encoding-salvage-as-ui",
    "internal-error-copy",
    "placeholder-residue",
}

REQUIRED_SEMANTIC_HEADLINE_NEGATIVES = {
    "accidental-display-wrap",
    "semantic-offset-without-cause",
    "faded-keyword-disappears",
    "hue-only-semantic-accent",
    "negation-scope-emphasis",
    "detached-cjk-punctuation",
}

QUERY_EXPANSIONS = {
    "中文": ["chinese", "cjk", "中文", "汉字"],
    "旗舰": ["flagship", "single-focus", "premium", "旗舰"],
    "产品": ["product", "commerce", "产品"],
    "叙事": ["story", "editorial", "chapter", "叙事"],
    "对话": ["conversation", "chat", "tool", "对话"],
    "工具": ["tool", "workflow", "productivity", "工具"],
    "商城": ["commerce", "catalog", "ecommerce", "marketplace", "商城"],
    "电商": ["commerce", "catalog", "ecommerce", "marketplace", "电商"],
    "文化": ["culture", "museum", "heritage", "literary", "文化"],
    "博物馆": ["museum", "archive", "exhibition", "博物馆"],
    "简约": ["minimal", "quiet", "airy", "简约"],
    "密集": ["dense", "information-rich", "catalog", "密集"],
    "技术": ["technical", "technology", "spec", "developer", "技术"],
    "诗意": ["literary", "poetic", "kai", "editorial", "诗意"],
    "摄影": ["photography", "documentary", "cinematic", "摄影"],
    "社区": ["community", "social", "feed", "support", "mission", "社区"],
    "公共": ["public-service", "institutional", "accessibility", "公共"],
    "高端": ["premium", "luxury", "quiet-confident", "高端"],
    "品牌": ["brand", "campaign", "editorial", "品牌"],
    "游戏": ["gaming", "worldbuilding", "playful", "游戏"],
    "说明": ["readme", "documentation", "guide", "说明"],
    "仓库": ["repository", "source", "project", "仓库"],
    "开源": ["open-source", "license", "community", "开源"],
    "安装": ["install", "quickstart", "first-success", "安装"],
    "文档": ["documentation", "reference", "router", "文档"],
    "贡献": ["contributing", "community", "issues", "贡献"],
    "许可": ["license", "boundary", "许可"],
    "目录": ["catalog", "index", "taxonomy", "目录"],
    "简洁": ["concise", "router", "minimal", "简洁"],
    "双语": ["bilingual", "translation", "chinese", "双语"],
}


class ValidationError(Exception):
    pass


def load_json(path: Path) -> dict[str, Any]:
    try:
        with path.open(encoding="utf-8") as handle:
            value = json.load(handle)
    except FileNotFoundError as exc:
        raise ValidationError(f"missing file: {path}") from exc
    except json.JSONDecodeError as exc:
        raise ValidationError(f"invalid JSON in {path}: {exc}") from exc
    if not isinstance(value, dict):
        raise ValidationError(f"top level must be an object: {path}")
    return value


def load_all() -> dict[str, dict[str, Any]]:
    return {name: load_json(path) for name, path in FILES.items()}


def print_json(value: Any) -> None:
    print(json.dumps(value, ensure_ascii=False, indent=2))


def require(condition: bool, message: str, errors: list[str]) -> None:
    if not condition:
        errors.append(message)


def unique_ids(items: list[dict[str, Any]], label: str, errors: list[str]) -> None:
    ids = [item.get("id") for item in items]
    require(all(isinstance(value, str) and value for value in ids), f"{label}: every item needs a non-empty id", errors)
    duplicates = sorted({value for value in ids if ids.count(value) > 1})
    require(not duplicates, f"{label}: duplicate ids {duplicates}", errors)


def validate_data(data: dict[str, dict[str, Any]]) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []

    seeds = data["seeds"].get("samples")
    require(isinstance(seeds, list), "seeds.samples must be a list", errors)
    seeds = seeds if isinstance(seeds, list) else []
    require(len(seeds) == 25, f"expected exactly 25 seed samples, found {len(seeds)}", errors)
    unique_ids(seeds, "seeds", errors)
    required_seed_fields = {
        "id",
        "name",
        "source",
        "problem_signature",
        "context",
        "observed_relations",
        "causal_hypotheses",
        "operators",
        "style_axes",
        "chinese_transfer",
        "contraindications",
        "negative_tests",
    }
    for sample in seeds:
        sid = sample.get("id", "?")
        missing = sorted(required_seed_fields - set(sample))
        require(not missing, f"seed {sid}: missing fields {missing}", errors)
        source = sample.get("source", {})
        require(bool(source.get("official_urls")), f"seed {sid}: source.official_urls is empty", errors)
        require(bool(source.get("observed_at")), f"seed {sid}: source.observed_at is empty", errors)
        require(source.get("verification_status") in ALLOWED_SEED_STATUSES, f"seed {sid}: unknown verification status {source.get('verification_status')}", errors)
        axes = sample.get("style_axes", {})
        require(isinstance(axes, dict), f"seed {sid}: style_axes must be an object", errors)
        if isinstance(axes, dict):
            missing_axes = sorted(REQUIRED_AXES - set(axes))
            require(not missing_axes, f"seed {sid}: missing style axes {missing_axes}", errors)
        require(bool(sample.get("operators")), f"seed {sid}: needs at least one operator", errors)
        require(bool(sample.get("negative_tests")), f"seed {sid}: needs at least one negative test", errors)

    readmes = data["readmes"].get("samples")
    require(isinstance(readmes, list), "readmes.samples must be a list", errors)
    readmes = readmes if isinstance(readmes, list) else []
    require(len(readmes) == 25, f"expected exactly 25 README samples, found {len(readmes)}", errors)
    unique_ids(readmes, "README samples", errors)
    required_readme_fields = {
        "id",
        "repository",
        "source",
        "archetype",
        "snapshot",
        "problem_signature",
        "observed_relations",
        "causal_hypotheses",
        "operators",
        "chinese_transfer",
        "contraindications",
        "negative_tests",
    }
    for sample in readmes:
        rid = sample.get("id", "?")
        missing = sorted(required_readme_fields - set(sample))
        require(not missing, f"README sample {rid}: missing fields {missing}", errors)
        repository = sample.get("repository")
        require(
            isinstance(repository, str) and bool(re.fullmatch(r"[^/\s]+/[^/\s]+", repository)),
            f"README sample {rid}: repository must be owner/name",
            errors,
        )
        source_value = sample.get("source", {})
        require(isinstance(source_value, dict), f"README sample {rid}: source must be an object", errors)
        source = source_value if isinstance(source_value, dict) else {}
        source_url = source.get("url")
        require(
            isinstance(source_url, str) and source_url.startswith("https://github.com/"),
            f"README sample {rid}: source.url must be an official GitHub URL",
            errors,
        )
        require(bool(source.get("observed_at")), f"README sample {rid}: source.observed_at is empty", errors)
        require(
            source.get("verification_status") == "snapshot_reverify_before_use",
            f"README sample {rid}: must remain snapshot_reverify_before_use",
            errors,
        )
        require(
            sample.get("archetype") in ALLOWED_README_ARCHETYPES,
            f"README sample {rid}: unknown archetype {sample.get('archetype')}",
            errors,
        )
        snapshot_value = sample.get("snapshot", {})
        require(isinstance(snapshot_value, dict), f"README sample {rid}: snapshot must be an object", errors)
        snapshot = snapshot_value if isinstance(snapshot_value, dict) else {}
        for field in ("lines", "images", "badges", "code_blocks", "table_lines"):
            require(
                isinstance(snapshot.get(field), int) and snapshot.get(field) >= 0,
                f"README sample {rid}: snapshot.{field} must be a non-negative integer",
                errors,
            )
        require(bool(sample.get("observed_relations")), f"README sample {rid}: needs observed relations", errors)
        require(bool(sample.get("operators")), f"README sample {rid}: needs at least one operator", errors)
        require(bool(sample.get("negative_tests")), f"README sample {rid}: needs at least one negative test", errors)
        hypotheses = sample.get("causal_hypotheses", [])
        require(isinstance(hypotheses, list) and bool(hypotheses), f"README sample {rid}: needs a causal hypothesis", errors)
        if isinstance(hypotheses, list):
            for index, hypothesis_value in enumerate(hypotheses):
                require(
                    isinstance(hypothesis_value, dict),
                    f"README sample {rid}: hypothesis {index} must be an object",
                    errors,
                )
                hypothesis = hypothesis_value if isinstance(hypothesis_value, dict) else {}
                for field in ("claim", "evidence", "confidence", "counterexample"):
                    require(
                        bool(hypothesis.get(field)) or hypothesis.get(field) == 0,
                        f"README sample {rid}: hypothesis {index} missing {field}",
                        errors,
                    )
                confidence = hypothesis.get("confidence")
                require(
                    isinstance(confidence, (int, float)) and 0 <= confidence <= 1,
                    f"README sample {rid}: hypothesis {index} confidence must be between 0 and 1",
                    errors,
                )

    sites = data["registry"].get("sites")
    require(isinstance(sites, list), "registry.sites must be a list", errors)
    sites = sites if isinstance(sites, list) else []
    unique_ids(sites, "registry", errors)
    seed_ids = {sample.get("id") for sample in seeds}
    overlap = sorted(seed_ids & {site.get("id") for site in sites})
    require(not overlap, f"registry-only pointers overlap retained seeds: {overlap}", errors)
    for site in sites:
        sid = site.get("id", "?")
        urls = site.get("official_urls")
        require(isinstance(urls, list) and bool(urls), f"registry {sid}: official_urls must be non-empty", errors)
        if isinstance(urls, list):
            bad_urls = [url for url in urls if not isinstance(url, str) or not re.match(r"^https?://", url)]
            require(not bad_urls, f"registry {sid}: invalid URLs {bad_urls}", errors)
        require(site.get("verification_status") == "verify_before_use", f"registry {sid}: must remain verify_before_use", errors)

    axes = data["styles"].get("axes")
    presets = data["styles"].get("presets")
    require(isinstance(axes, dict), "styles.axes must be an object", errors)
    require(isinstance(presets, list), "styles.presets must be a list", errors)
    axes = axes if isinstance(axes, dict) else {}
    presets = presets if isinstance(presets, list) else []
    require(set(axes) == REQUIRED_AXES, f"style axes mismatch: expected {sorted(REQUIRED_AXES)}, found {sorted(axes)}", errors)
    unique_ids(presets, "style presets", errors)
    for preset in presets:
        pid = preset.get("id", "?")
        recipe = preset.get("recipe")
        require(isinstance(recipe, dict), f"style {pid}: recipe must be an object", errors)
        if isinstance(recipe, dict):
            require(set(recipe) == REQUIRED_AXES, f"style {pid}: incomplete recipe", errors)
            for axis, value in recipe.items():
                require(value in axes.get(axis, []), f"style {pid}: unknown {axis} value {value}", errors)
        for field in ("applies_when", "counterforce", "reject_when"):
            require(bool(preset.get(field)), f"style {pid}: missing {field}", errors)

    negatives = data["negatives"].get("specimens")
    require(isinstance(negatives, list), "negatives.specimens must be a list", errors)
    negatives = negatives if isinstance(negatives, list) else []
    unique_ids(negatives, "negative specimens", errors)
    negative_ids = {specimen.get("id") for specimen in negatives}
    missing_surface_negatives = sorted(REQUIRED_SURFACE_PURITY_NEGATIVES - negative_ids)
    require(not missing_surface_negatives, f"missing surface-purity negatives: {missing_surface_negatives}", errors)
    missing_headline_negatives = sorted(REQUIRED_SEMANTIC_HEADLINE_NEGATIVES - negative_ids)
    require(not missing_headline_negatives, f"missing semantic-headline negatives: {missing_headline_negatives}", errors)
    for specimen in negatives:
        nid = specimen.get("id", "?")
        for field in ("symptom", "root_cause", "detection", "repair_service", "repair"):
            require(bool(specimen.get(field)), f"negative specimen {nid}: missing {field}", errors)

    taste_entries = data["taste"].get("entries")
    require(isinstance(taste_entries, list), "taste.entries must be a list", errors)
    taste_entries = taste_entries if isinstance(taste_entries, list) else []
    unique_ids(taste_entries, "taste memory", errors)
    require(data["taste"].get("scope") == "opt_in_creator_taste", "taste memory must remain opt-in", errors)
    require(bool(data["taste"].get("policy")), "taste memory needs an isolation policy", errors)
    for entry in taste_entries:
        tid = entry.get("id", "?")
        for field in ("status", "observed_at", "provenance", "hypothesis", "evidence", "confidence", "operator", "counterexamples", "transfer_limits", "required_tests"):
            require(bool(entry.get(field)) or entry.get(field) == 0, f"taste entry {tid}: missing {field}", errors)
        confidence = entry.get("confidence")
        require(isinstance(confidence, (int, float)) and 0 <= confidence <= 1, f"taste entry {tid}: confidence must be between 0 and 1", errors)

    if len(sites) < 50:
        warnings.append(f"registry is intentionally broad but currently has only {len(sites)} pointers")
    if len(negatives) < 12:
        warnings.append(f"negative corpus is thin: {len(negatives)} specimens")

    report = {
        "ok": not errors,
        "counts": {
            "seed_samples": len(seeds),
            "readme_samples": len(readmes),
            "registry_only_sites": len(sites),
            "style_presets": len(presets),
            "negative_specimens": len(negatives),
            "taste_entries": len(taste_entries),
        },
        "errors": errors,
        "warnings": warnings,
    }
    if errors:
        raise ValidationError(json.dumps(report, ensure_ascii=False, indent=2))
    return report


def flatten_text(value: Any) -> str:
    if isinstance(value, dict):
        return " ".join(f"{key} {flatten_text(item)}" for key, item in value.items())
    if isinstance(value, list):
        return " ".join(flatten_text(item) for item in value)
    return str(value)


def query_terms(query: str) -> list[str]:
    raw = [token.lower() for token in re.findall(r"[A-Za-z0-9_-]+|[\u3400-\u9fff]+", query)]
    terms: list[str] = []
    for token in raw:
        terms.append(token)
        terms.extend(QUERY_EXPANSIONS.get(token, []))
    return list(dict.fromkeys(term.lower() for term in terms if term))


def score_item(item: dict[str, Any], terms: Iterable[str]) -> tuple[float, list[str]]:
    signature = flatten_text(item.get("problem_signature", [])).lower()
    context = flatten_text(item.get("context", {})).lower()
    axes = flatten_text(item.get("style_axes", {})).lower()
    archetype = flatten_text(item.get("archetype", "")).lower()
    full = flatten_text(item).lower()
    score = 0.0
    matched: list[str] = []
    for term in terms:
        term_score = 0.0
        if term in signature:
            term_score = max(term_score, 5.0)
        if term in context:
            term_score = max(term_score, 3.0)
        if term in axes:
            term_score = max(term_score, 2.5)
        if term in archetype:
            term_score = max(term_score, 4.0)
        if term in full:
            term_score = max(term_score, 1.0)
        if term_score:
            score += term_score
            matched.append(term)
    return score, matched


def list_seeds(data: dict[str, dict[str, Any]]) -> None:
    rows = []
    for sample in data["seeds"]["samples"]:
        rows.append({
            "id": sample["id"],
            "name": sample["name"],
            "problem_signature": sample["problem_signature"],
        })
    print_json({"kind": "retained_seed_index", "count": len(rows), "samples": rows})


def match_seeds(data: dict[str, dict[str, Any]], query: str, limit: int) -> list[dict[str, Any]]:
    terms = query_terms(query)
    scored = []
    for sample in data["seeds"]["samples"]:
        score, matched = score_item(sample, terms)
        if score:
            scored.append((score, sample, matched))
    scored.sort(key=lambda row: (-row[0], row[1]["id"]))
    results = [
        {
            "id": sample["id"],
            "name": sample["name"],
            "score": score,
            "matched_terms": matched,
            "problem_signature": sample["problem_signature"],
            "contraindications": sample["contraindications"],
        }
        for score, sample, matched in scored[:limit]
    ]
    print_json({
        "kind": "seed_match",
        "query": query,
        "expanded_terms": terms,
        "results": results,
        "instruction": "Select one structural anchor and at most two counterforces; inspect contraindications before mounting.",
    })
    return results


def list_readme_samples(data: dict[str, dict[str, Any]]) -> None:
    rows = [
        {
            "id": sample["id"],
            "repository": sample["repository"],
            "archetype": sample["archetype"],
            "problem_signature": sample["problem_signature"],
        }
        for sample in data["readmes"]["samples"]
    ]
    print_json({
        "kind": "retained_github_readme_index",
        "count": len(rows),
        "samples": rows,
        "instruction": "Match the repository job before length, popularity, or visual decoration.",
    })


def rank_readme_samples(
    data: dict[str, dict[str, Any]], query: str, limit: int
) -> tuple[list[str], list[tuple[float, dict[str, Any], list[str]]]]:
    terms = query_terms(query)
    scored: list[tuple[float, dict[str, Any], list[str]]] = []
    for sample in data["readmes"]["samples"]:
        score, matched = score_item(sample, terms)
        if score:
            scored.append((score, sample, matched))
    scored.sort(key=lambda row: (-row[0], row[1]["id"]))
    return terms, scored[:limit]


def match_readme_samples(data: dict[str, dict[str, Any]], query: str, limit: int) -> list[dict[str, Any]]:
    terms, scored = rank_readme_samples(data, query, limit)
    results = [
        {
            "id": sample["id"],
            "repository": sample["repository"],
            "score": score,
            "matched_terms": matched,
            "archetype": sample["archetype"],
            "problem_signature": sample["problem_signature"],
            "contraindications": sample["contraindications"],
        }
        for score, sample, matched in scored
    ]
    print_json({
        "kind": "github_readme_match",
        "query": query,
        "expanded_terms": terms,
        "results": results,
        "instruction": "Select one archetype-compatible anchor and at most two counterforces; length is evidence, not a quality target.",
    })
    return results


def resolve_readme_sample(data: dict[str, dict[str, Any]], identifier: str) -> dict[str, Any]:
    key = identifier.strip().lower()
    samples = data["readmes"]["samples"]
    by_id = {sample["id"].lower(): sample for sample in samples}
    by_repo = {sample["repository"].lower(): sample for sample in samples}
    if key in by_id or key in by_repo:
        sample = by_id.get(key) or by_repo[key]
        result = {
            "kind": "retained_github_readme_sample",
            "persistence": "dated_structural_analysis",
            "sample": sample,
            "mount_instruction": "Transfer the operator and negative tests, not source prose, section order, badges, or visual assets.",
            "current_source_policy": "Open the source URL again before claiming the current README still has this structure.",
        }
        print_json(result)
        return result
    choices = list(by_id) + list(by_repo)
    suggestions = difflib.get_close_matches(key, choices, n=5, cutoff=0.4)
    raise ValidationError(f"unknown README sample: {identifier!r}; suggestions: {suggestions}")


def resolve(data: dict[str, dict[str, Any]], identifier: str) -> dict[str, Any]:
    key = identifier.strip().lower()
    seeds = {sample["id"].lower(): sample for sample in data["seeds"]["samples"]}
    sites = {site["id"].lower(): site for site in data["registry"]["sites"]}
    by_seed_name = {sample["name"].lower(): sample for sample in data["seeds"]["samples"]}
    by_site_name = {site["name"].lower(): site for site in data["registry"]["sites"]}
    if key in seeds or key in by_seed_name:
        sample = seeds.get(key) or by_seed_name[key]
        status = sample["source"]["verification_status"]
        current_source_policy = (
            "Retained reasoning is mountable, but fetch current primary pages before making current-site or fidelity claims."
            if status != "seed_verified"
            else "Retained reasoning is mountable; fetch again whenever current-site fidelity or changed facts matter."
        )
        result = {
            "kind": "seed",
            "persistence": "retained_worked_example",
            "sample": sample,
            "mount_instruction": "Use its operators and limits as a worked example; do not copy brand assets or treat its style axes as a theme.",
            "current_source_policy": current_source_policy,
        }
        print_json(result)
        return result
    if key in sites or key in by_site_name:
        site = sites.get(key) or by_site_name[key]
        result = {
            "kind": "live_pointer",
            "persistence": "registry_only",
            "pointer": site,
            "required_next_step": {
                "action": "fetch_current_official_pages",
                "page_scope": site["preferred_pages"],
                "compile_as": "ephemeral_sample",
                "record": [
                    "retrieved_at",
                    "page_urls",
                    "observed_relations",
                    "causal_hypotheses_with_confidence",
                    "operators_and_limits",
                    "contradictions",
                    "negative_tests",
                ],
                "retention": "discard_after_task_unless_user_explicitly_requests_promotion",
            },
        }
        print_json(result)
        return result
    choices = list(seeds) + list(sites) + list(by_seed_name) + list(by_site_name)
    suggestions = difflib.get_close_matches(key, choices, n=5, cutoff=0.45)
    raise ValidationError(f"unknown sample or site: {identifier!r}; suggestions: {suggestions}")


def list_styles(data: dict[str, dict[str, Any]]) -> None:
    rows = [
        {
            "id": preset["id"],
            "label": preset["label"],
            "applies_when": preset["applies_when"],
            "reject_when": preset["reject_when"],
        }
        for preset in data["styles"]["presets"]
    ]
    print_json({"kind": "conditional_style_index", "count": len(rows), "styles": rows})


def show_taste_memory(data: dict[str, dict[str, Any]]) -> None:
    memory = data["taste"]
    print_json({
        "kind": "opt_in_taste_memory",
        "scope": memory["scope"],
        "policy": memory["policy"],
        "count": len(memory["entries"]),
        "entries": memory["entries"],
        "mount_instruction": "Apply only for the documented creator, the same continuing project, or an explicit opt-in; preserve transfer limits and contradictions.",
    })


def show_style(data: dict[str, dict[str, Any]], identifier: str) -> dict[str, Any]:
    key = identifier.strip().lower()
    for preset in data["styles"]["presets"]:
        if key in {preset["id"].lower(), preset["label"].lower()}:
            result = {"kind": "conditional_style_recipe", "style": preset}
            print_json(result)
            return result
    choices = [preset["id"] for preset in data["styles"]["presets"]]
    raise ValidationError(f"unknown style: {identifier!r}; available: {choices}")


def self_test(data: dict[str, dict[str, Any]]) -> dict[str, Any]:
    validation = validate_data(data)
    seed_ids = {sample["id"] for sample in data["seeds"]["samples"]}
    readme_ids = {sample["id"] for sample in data["readmes"]["samples"]}
    site_ids = {site["id"] for site in data["registry"]["sites"]}
    checks = {
        "apple_is_retained_seed": "apple" in seed_ids,
        "samsung_is_not_retained_seed": "samsung" not in seed_ids,
        "samsung_is_registry_only": "samsung" in site_ids,
        "style_recipes_exist": len(data["styles"]["presets"]) >= 10,
        "negative_specimens_exist": len(data["negatives"]["specimens"]) >= 12,
        "surface_purity_contract_is_mounted": (ROOT / "references" / "surface-purity.md").is_file(),
        "surface_purity_negatives_exist": REQUIRED_SURFACE_PURITY_NEGATIVES.issubset(
            {item["id"] for item in data["negatives"]["specimens"]}
        ),
        "taste_memory_is_opt_in": data["taste"].get("scope") == "opt_in_creator_taste",
        "semantic_emphasis_feedback_is_retained": any(
            item.get("id") == "semantic-emphasis-over-arbitrary-offset"
            for item in data["taste"].get("entries", [])
        ),
        "semantic_headline_negatives_exist": REQUIRED_SEMANTIC_HEADLINE_NEGATIVES.issubset(
            {item["id"] for item in data["negatives"]["specimens"]}
        ),
        "readme_sample_count_is_25": len(readme_ids) == 25,
        "readme_reference_is_mounted": (ROOT / "references" / "readme-design.md").is_file(),
        "readme_router_and_handbook_contrast_exists": {
            "shadcn-ui-readme",
            "openai-python-readme",
        }.issubset(readme_ids),
        "readme_length_is_not_a_quality_gate": (
            min(sample["snapshot"]["lines"] for sample in data["readmes"]["samples"]) < 25
            and max(sample["snapshot"]["lines"] for sample in data["readmes"]["samples"]) > 2000
        ),
    }
    terms = query_terms("中文 旗舰 产品 叙事")
    ranked = sorted(
        ((score_item(sample, terms)[0], sample["id"]) for sample in data["seeds"]["samples"]),
        reverse=True,
    )
    checks["bilingual_seed_match_works"] = bool(ranked and ranked[0][0] > 0)
    _, readme_ranked = rank_readme_samples(data, "中文 简洁 安装 开源 仓库", 5)
    checks["readme_sample_match_works"] = bool(readme_ranked and readme_ranked[0][0] > 0)
    if not all(checks.values()):
        raise ValidationError(f"self-test failed: {checks}")
    return {
        "ok": True,
        "validation": validation["counts"],
        "checks": checks,
        "top_match_probe": ranked[:5],
        "top_readme_match_probe": [
            (score, sample["id"]) for score, sample, _ in readme_ranked
        ],
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--list-seeds", action="store_true", help="List the 25 retained worked examples.")
    group.add_argument("--match", metavar="QUERY", help="Rank retained seeds against a problem signature.")
    group.add_argument("--resolve", metavar="ID", help="Resolve an id/name as retained seed or registry-only live pointer.")
    group.add_argument("--readme-samples", action="store_true", help="List the 25 retained GitHub README examples.")
    group.add_argument("--match-readme", metavar="QUERY", help="Rank retained README examples against a repository job.")
    group.add_argument("--resolve-readme", metavar="ID", help="Resolve a retained README id or owner/name.")
    group.add_argument("--styles", action="store_true", help="List conditional style recipes.")
    group.add_argument("--style", metavar="ID", help="Show one conditional style recipe.")
    group.add_argument("--taste-memory", action="store_true", help="Show opt-in explicit creator taste with transfer limits.")
    group.add_argument("--validate", action="store_true", help="Validate all preinput data.")
    group.add_argument("--self-test", action="store_true", help="Run behavioral invariants for the preinput layer.")
    parser.add_argument("--limit", type=int, default=5, help="Maximum match results (default: 5).")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    try:
        data = load_all()
        if args.list_seeds:
            list_seeds(data)
        elif args.match is not None:
            match_seeds(data, args.match, max(1, args.limit))
        elif args.resolve is not None:
            resolve(data, args.resolve)
        elif args.readme_samples:
            list_readme_samples(data)
        elif args.match_readme is not None:
            match_readme_samples(data, args.match_readme, max(1, args.limit))
        elif args.resolve_readme is not None:
            resolve_readme_sample(data, args.resolve_readme)
        elif args.styles:
            list_styles(data)
        elif args.style is not None:
            show_style(data, args.style)
        elif args.taste_memory:
            show_taste_memory(data)
        elif args.validate:
            print_json(validate_data(data))
        elif args.self_test:
            print_json(self_test(data))
    except ValidationError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
