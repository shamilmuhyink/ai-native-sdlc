#!/usr/bin/env python3
"""Validate required AI-native SDLC workspace files and advisory file sizes."""
from __future__ import annotations
import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "AGENTS.md", "README.md", ".github/copilot-instructions.md",
    ".github/agents/planner.agent.md", ".github/agents/implementer.agent.md",
    ".github/agents/reviewer.agent.md", ".github/agents/security-reviewer.agent.md",
    ".github/skills/README.md", "docs/engineering/quality-gates.md",
]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--strict", action="store_true", help="fail on missing required files")
    args = parser.parse_args()
    missing = [name for name in REQUIRED if not (ROOT / name).is_file()]
    if missing:
        print("Missing required files:")
        for name in missing:
            print(f"  - {name}")
        return 1 if args.strict else 0
    warnings = []
    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        if any(part in {".git", "node_modules", ".venv", "venv"} for part in path.parts):
            continue
        try:
            lines = len(path.read_text(encoding="utf-8").splitlines())
        except (UnicodeDecodeError, OSError):
            continue
        if lines > 500:
            warnings.append((path.relative_to(ROOT), lines, "justify"))
        elif lines > 400:
            warnings.append((path.relative_to(ROOT), lines, "assess split"))
        elif lines > 300:
            warnings.append((path.relative_to(ROOT), lines, "review cohesion"))
    for path, count, advice in warnings:
        print(f"Advisory: {path} has {count} lines; {advice}.")
    print("Workspace structure validation passed. File-size checks are advisory.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
