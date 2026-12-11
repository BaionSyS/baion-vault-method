#!/usr/bin/env python3
"""Scan a tree for public-boundary leaks.

Built-in checks are generic: absolute home or mount paths, private-key
blocks, and credential assignments. Extra literal terms can be supplied
at runtime so they are not stored in this file:

  python scripts/check_public_boundary.py . --term "private-name"
  BVM_BOUNDARY_TERMS="one,two" python scripts/check_public_boundary.py .
"""
from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path

TEXT_SUFFIXES = {".md", ".py", ".toml", ".json", ".yml", ".yaml", ".cff", ".txt", ".sh"}
BUILTIN_FORBIDDEN = {
    "runtime mount path": re.compile(r"/(?:mnt|home|Users)/"),
    "private-key material": re.compile(r"BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY"),
    "credential assignment": re.compile(
        r"(?i)(?:api[_-]?key|password|secret|token)\s*[:=]\s*['\"][^'\"]+"
    ),
}


def extra_terms(cli_terms: list[str]) -> list[tuple[str, re.Pattern[str]]]:
    raw: list[str] = []
    env = os.environ.get("BVM_BOUNDARY_TERMS", "")
    if env:
        raw.extend(re.split(r"[\n,]", env))
    raw.extend(cli_terms)
    patterns: list[tuple[str, re.Pattern[str]]] = []
    seen: set[str] = set()
    for term in raw:
        term = term.strip()
        if not term or term in seen:
            continue
        seen.add(term)
        patterns.append((f"extra term: {term}", re.compile(re.escape(term), re.IGNORECASE)))
    return patterns


def scan(root: Path, forbidden: list[tuple[str, re.Pattern[str]]]) -> list[str]:
    failures: list[str] = []
    for path in sorted(root.rglob("*")):
        if not path.is_file() or ".git" in path.parts:
            continue
        if path.suffix and path.suffix not in TEXT_SUFFIXES:
            continue
        rel = path.relative_to(root).as_posix()
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for label, pattern in forbidden:
            match = pattern.search(text)
            if match:
                line = text.count("\n", 0, match.start()) + 1
                failures.append(f"{rel}:{line}: {label}")
    return failures


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check a tree for public-boundary leaks.")
    parser.add_argument("root", nargs="?", default=".", help="directory to scan (default: .)")
    parser.add_argument(
        "--term",
        action="append",
        default=[],
        help="extra literal forbidden term; repeatable. Also read from BVM_BOUNDARY_TERMS.",
    )
    args = parser.parse_args(argv)
    root = Path(args.root).resolve()
    forbidden = list(BUILTIN_FORBIDDEN.items()) + extra_terms(args.term)
    failures = scan(root, forbidden)
    if failures:
        print("PUBLICATION BOUNDARY CHECK FAIL")
        for failure in failures:
            print(f"- {failure}")
        return 1
    print("PUBLICATION BOUNDARY CHECK PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
