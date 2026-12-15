#!/usr/bin/env python3
"""Summarize and enforce Mojang Minecraft Creator Tools JSON validation output."""
from __future__ import annotations
import argparse
import collections
import json
from pathlib import Path
import re
import sys


def warning_is_approved(item: dict, allowlist: dict) -> bool:
    generator = item.get("generatorId")
    message = item.get("message", "")
    path = item.get("path", "")
    if generator == "UNLINK":
        return path in set(allowlist.get("unlinked_textures", [])) and message == "Texture does not have any items in this pack that are using this."
    if generator == "JSONF":
        match = re.search(r"minecraft:attack\.damage, value ([0-9.]+) is above maximum value 50", message)
        if not match:
            return False
        basename = Path(path).name
        allowed_values = allowlist.get("intentional_boss_damage_over_50", {}).get(basename, [])
        return float(match.group(1)).is_integer() and int(float(match.group(1))) in allowed_values
    if generator == "TEXTUREIMAGE":
        match = re.search(r"tier (\d+)", message)
        return bool(match and int(match.group(1)) in allowlist.get("texture_memory_tiers", [])
                    and isinstance(item.get("data"), int)
                    and item["data"] <= allowlist.get("texture_memory_max_bytes", 0))
    return False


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
    recommendations = int(report.get("recommendations", 0))
    if not any(item.get("type") == "testPass" for item in items):
        raise ValueError("Creator Tools report contains no completed validation tests")
    if int(report.get("warnings", len(warnings))) != len(warnings):
        raise ValueError("Creator Tools warning summary does not match its detailed report")
    failed = [item for item in items if item.get("type") in {"error", "testFail"}]
    unexpected_warnings = [item for item in warnings if not warning_is_approved(item, allowlist)]
    recommendation_limit = int(allowlist.get("recommendations_max", 0))
    recommendation_growth = recommendations > recommendation_limit
    print(f"MOJANG CREATOR TOOLS: projects={len(projects)} errors={errors} warnings={len(warnings)} recommendations={recommendations}")
    if failed:
        seen = set()
        for item in failed:
            key = (item.get("generatorId"), item.get("path"), item.get("message"))
            if key in seen:
                continue
            seen.add(key)
            print(f"CREATOR TOOLS ERROR [{key[0]}] {key[1] or ''}: {key[2]}")
    if unexpected_warnings:
        for item in unexpected_warnings:
            print(f"UNAPPROVED CREATOR TOOLS WARNING [{item.get('generatorId')}] {item.get('path') or ''}: {item.get('message')}", file=sys.stderr)
    if recommendation_growth:
        print(f"UNAPPROVED CREATOR TOOLS RECOMMENDATION GROWTH: {recommendations} > {recommendation_limit}", file=sys.stderr)
    if errors or failed or unexpected_warnings or recommendation_growth:
        raise ValueError(f"Creator Tools found {errors or len(failed)} error(s), {len(unexpected_warnings)} unapproved warning(s), and recommendation_growth={recommendation_growth}")
    warning_groups = collections.Counter(item.get("generatorId", "unknown") for item in warnings)
    if warning_groups:
        print("APPROVED WARNING BASELINE: " + ", ".join(f"{name}={count}" for name, count in sorted(warning_groups.items())))
    return report


def main() -> int:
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
