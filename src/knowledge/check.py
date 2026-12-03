"""Small, deterministic rule-checking adapter for the draft shared contract.

This module only flags matching rules. It does not decide whether a treatment is
safe, and it does not modify recommendation candidates.
"""

from __future__ import annotations

from typing import Any, Iterable


def _code_key(value: Any) -> tuple[str, str] | None:
    if not isinstance(value, dict):
        return None
    system, code = value.get("system"), value.get("code")
    if not isinstance(system, str) or not system or not isinstance(code, str) or not code:
        return None
    return system, code


def _candidate_codes(recommendation: dict[str, Any]) -> set[tuple[str, str]]:
    result: set[tuple[str, str]] = set()
    for candidate in recommendation.get("candidates") or []:
        key = _code_key(candidate.get("drug")) if isinstance(candidate, dict) else None
        if key:
            result.add(key)
    return result


def _field_value(case: dict[str, Any], field: str) -> Any:
    """Resolve dotted paths without treating missing/null as a negative fact."""
    current: Any = case.get("context")
    for part in field.split("."):
        if not isinstance(current, dict) or part not in current:
            return None
        current = current[part]
    return current


def check(
    case: dict[str, Any],
    recommendation: dict[str, Any],
    rules: Iterable[dict[str, Any]],
) -> dict[str, Any]:
    """Return a CheckReport-shaped result for draft/fixture rule records.

    Supported rule condition fields are ``drug`` (system/code), ``field``
    (dotted path under Case.context), and ``equals``. Real rules are excluded
    unless ``review_status`` is ``reviewed``; synthetic fixtures must explicitly
    use ``data_kind: synthetic`` and may be draft.
    """
    contract = case.get("contract_version")
    kind = case.get("data_kind")
    case_id = case.get("case_id")
    if any(case.get(k) != recommendation.get(k) for k in ("contract_version", "data_kind", "case_id")):
        return {
            "contract_version": contract, "data_kind": kind, "case_id": case_id,
            "execution": "synthetic_fixture" if kind == "synthetic" else "rule_check",
            "status": "not_checked", "applied_rules": [], "findings": [],
            "missing_fields": [], "unchecked_reasons": ["case_recommendation_mismatch"],
            "coverage": {"checked": 0, "unchecked": 0, "scope": "no rules executed"},
        }

    candidates = _candidate_codes(recommendation)
    findings: list[dict[str, Any]] = []
    missing: list[dict[str, Any]] = []
    applied: list[dict[str, str]] = []
    unchecked: list[str] = []
    pending = 0
    checked_count = 0

    for rule in rules:
        if not isinstance(rule, dict):
            unchecked.append("invalid_rule_record")
            continue
        fixture = rule.get("data_kind") == "synthetic"
        if not fixture and rule.get("review_status") != "reviewed":
            unchecked.append(f"{rule.get('rule_id', 'unknown')}:not_reviewed")
            continue
        if fixture and kind != "synthetic":
            unchecked.append(f"{rule.get('rule_id', 'unknown')}:fixture_case_required")
            continue
        mapping = rule.get("code_mapping") or {}
        drug = _code_key(mapping.get("drug"))
        if drug is None:
            unchecked.append(f"{rule.get('rule_id', 'unknown')}:drug_mapping_missing")
            continue
        if drug not in candidates:
            continue

        pending += 1
        fields = rule.get("required_fields") or []
        cond = rule.get("condition") or {}
        field = cond.get("field")
        if not field or field not in fields:
            unchecked.append(f"{rule.get('rule_id', 'unknown')}:condition_not_declared")
            continue
        value = _field_value(case, field)
        if value is None:
            missing.append({"field": field, "rule_id": rule.get("rule_id"), "reason": "unknown_or_missing"})
            continue
        checked_count += 1
        applied.append({"rule_id": str(rule.get("rule_id", "unknown")), "version": str(rule.get("version", "unknown"))})
        if value == cond.get("equals"):
            findings.append({
                "rule_id": rule.get("rule_id"), "drug": mapping["drug"],
                "matched_facts": [{"field": field, "value": value}],
                "source": rule.get("source"), "action": rule.get("action", "flag"),
            })

    if findings:
        status = "issues_found"
    elif missing:
        status = "insufficient_information"
    elif checked_count:
        status = "checked"
    else:
        status = "not_checked"
    if not candidates:
        unchecked.append("no_mapped_candidates")
    if pending == 0 and not unchecked:
        unchecked.append("no_applicable_loaded_rules")
    return {
        "contract_version": contract,
        "data_kind": kind,
        "case_id": case_id,
        "execution": "synthetic_fixture" if kind == "synthetic" else "rule_check",
        "status": status,
        "applied_rules": applied,
        "findings": findings,
        "missing_fields": missing,
        "unchecked_reasons": sorted(set(unchecked)),
        "coverage": {
            "checked": checked_count,
            "unchecked": len(missing) + len(unchecked),
            "scope": "only candidate codes matched by loaded rules; not a safety determination",
        },
    }
