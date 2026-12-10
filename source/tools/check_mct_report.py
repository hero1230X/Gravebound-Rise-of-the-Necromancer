#!/usr/bin/env python3
"""Summarize and strictly baseline Mojang Minecraft Creator Tools validation output."""
from __future__ import annotations
import collections
import json
from pathlib import Path
import sys


def _key(item: dict) -> tuple:
    return (
        item.get("generatorId"),
        item.get("path", ""),
        item.get("message", ""),
        json.dumps(item.get("data"), sort_keys=True),
    )


def warning_is_approved(item: dict, allowlist: dict) -> bool:
    return item.get("generatorId") == "JSONF" and item.get("message", "") in allowlist.get("approved_warnings", {}).get(item.get("path", ""), [])


def approved_recommendation_keys(allowlist: dict) -> collections.Counter:
    approved = collections.Counter()
    baseline = allowlist.get("approved_recommendations", {})
    for generator, value in baseline.items():
        groups = value if isinstance(value, list) else [value]
        for group in groups:
            if "paths" in group:
                for path in group["paths"]:
                    approved[(generator, path, group.get("message", ""), json.dumps(group.get("data"), sort_keys=True))] += 1
            elif "path" in group:
                approved[(generator, group["path"], group.get("message", ""), json.dumps(group.get("data"), sort_keys=True))] += 1
    return approved


def inspect_report(path: Path, allowlist_path: Path | None = None) -> dict:
    try:
        report = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        raise ValueError(f"Creator Tools report is missing or invalid JSON: {exc}") from exc
    if report.get("schemaVersion") != "1.0.0" or report.get("command") != "validate":
        raise ValueError("Creator Tools report schema or command is unsupported")
    projects = report.get("projects")
    if not isinstance(projects, list) or not projects:
        raise ValueError("Creator Tools validation did not validate any projects")
    allowlist_path = allowlist_path or Path(__file__).with_name("mct_warning_allowlist.json")
    try:
        allowlist = json.loads(allowlist_path.read_text(encoding="utf-8"))
    except Exception as exc:
        raise ValueError(f"Creator Tools warning allowlist is missing or invalid: {exc}") from exc
    items = [item for project in projects for item in project.get("items", [])]
    errors = int(report.get("errors", 0))
    warnings = [item for item in items if item.get("type") == "warning"]
    recommendations = [item for item in items if item.get("type") == "recommendation"]
    if not any(item.get("type") == "testPass" for item in items):
        raise ValueError("Creator Tools report contains no completed validation tests")
    if int(report.get("warnings", len(warnings))) != len(warnings):
        raise ValueError("Creator Tools warning summary does not match its detailed report")
    if int(report.get("recommendations", len(recommendations))) != len(recommendations):
        raise ValueError("Creator Tools recommendation summary does not match its detailed report")
    failed = [item for item in items if item.get("type") in {"error", "testFail"}]
    unexpected_warnings = [item for item in warnings if not warning_is_approved(item, allowlist)]
    approved_recs = approved_recommendation_keys(allowlist)
    actual_recs = collections.Counter(_key(item) for item in recommendations)
    unexpected_recs = actual_recs - approved_recs
    print(f"MOJANG CREATOR TOOLS: projects={len(projects)} errors={errors} warnings={len(warnings)} recommendations={len(recommendations)}")
    if failed:
        seen = set()
        for item in failed:
            key = (item.get("generatorId"), item.get("path"), item.get("message"))
            if key in seen:
                continue
            seen.add(key)
            print(f"CREATOR TOOLS ERROR [{key[0]}] {key[1] or ''}: {key[2]}")
    for item in unexpected_warnings:
        print(f"UNAPPROVED CREATOR TOOLS WARNING [{item.get('generatorId')}] {item.get('path') or ''}: {item.get('message')}", file=sys.stderr)
    for key, count in unexpected_recs.items():
        print(f"UNAPPROVED CREATOR TOOLS RECOMMENDATION [{key[0]}] {key[1] or ''}: {key[2]} (count={count})", file=sys.stderr)
    if errors or failed or unexpected_warnings or unexpected_recs:
        raise ValueError(f"Creator Tools found {errors or len(failed)} error(s), {len(unexpected_warnings)} unapproved warning(s), and {sum(unexpected_recs.values())} unapproved recommendation(s)")
    warning_groups = collections.Counter(item.get("generatorId", "unknown") for item in warnings)
    if warning_groups:
        print("APPROVED WARNING BASELINE: " + ", ".join(f"{name}={count}" for name, count in sorted(warning_groups.items())))
    recommendation_groups = collections.Counter(item.get("generatorId", "unknown") for item in recommendations)
    if recommendation_groups:
        print("APPROVED RECOMMENDATION BASELINE: " + ", ".join(f"{name}={count}" for name, count in sorted(recommendation_groups.items())))
    return report


def main() -> int:
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("report", type=Path)
    parser.add_argument("--allowlist", type=Path, default=None)
    args = parser.parse_args()
    try:
        inspect_report(args.report, args.allowlist)
    except ValueError as exc:
        print(f"CREATOR TOOLS GATE FAILED: {exc}", file=sys.stderr)
        return 1
    print("CREATOR TOOLS GATE PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
