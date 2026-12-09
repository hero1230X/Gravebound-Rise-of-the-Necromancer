#!/usr/bin/env python3
"""Summarize and enforce Mojang Minecraft Creator Tools JSON validation output."""
from __future__ import annotations
import argparse
import collections
import json
from pathlib import Path
import sys


def inspect_report(path: Path) -> dict:
    try:
        report = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        raise ValueError(f"Creator Tools report is missing or invalid JSON: {exc}") from exc
    if report.get("command") != "validate":
        raise ValueError("Creator Tools report is not from the validate command")
    projects = report.get("projects")
    if not isinstance(projects, list) or not projects:
        raise ValueError("Creator Tools validation did not validate any projects")
    items = [item for project in projects for item in project.get("items", [])]
    errors = int(report.get("errors", 0))
    warnings = int(report.get("warnings", 0))
    recommendations = int(report.get("recommendations", 0))
    failed = [item for item in items if item.get("type") in {"error", "testFail"}]
    print(f"MOJANG CREATOR TOOLS: projects={len(projects)} errors={errors} warnings={warnings} recommendations={recommendations}")
    if failed:
        seen = set()
        for item in failed:
            key = (item.get("generatorId"), item.get("path"), item.get("message"))
            if key in seen:
                continue
            seen.add(key)
            print(f"CREATOR TOOLS ERROR [{key[0]}] {key[1] or ''}: {key[2]}")
    if errors or failed:
        raise ValueError(f"Creator Tools found {errors or len(failed)} blocking error(s)")
    warning_groups = collections.Counter(item.get("generatorId", "unknown") for item in items if item.get("type") == "warning")
    if warning_groups:
        print("WARNING GROUPS: " + ", ".join(f"{name}={count}" for name, count in sorted(warning_groups.items())))
    return report


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("report", type=Path)
    args = parser.parse_args()
    try:
        inspect_report(args.report)
    except ValueError as exc:
        print(f"CREATOR TOOLS GATE FAILED: {exc}", file=sys.stderr)
        return 1
    print("CREATOR TOOLS GATE PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
