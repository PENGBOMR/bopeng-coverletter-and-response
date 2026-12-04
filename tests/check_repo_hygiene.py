#!/usr/bin/env python3
"""Cross-platform repository privacy, bytecode, and syntax hygiene scanner for CI."""

from __future__ import annotations

import ast
from pathlib import Path
import re
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

REPO_ROOT = Path(__file__).resolve().parent.parent

FORBIDDEN_PATTERNS = [
    re.compile(r"C:\\Users\\(?!ExampleUser\\)", re.I),
    re.compile(r"S:\\OneDrive", re.I),
    re.compile(r"MarkPENN", re.I),
    re.compile(r"BoPeng制造数据集"),
    re.compile(r"彭博批量进行的md"),
    re.compile(r"FORECO-D-26-02447|STOTEN-D-23-19789|RECYCL-D-25-03602"),
    re.compile(
        r"Nianpeng He|Zhiyong Zhou|Li Xu|Yujie Han|Shan Yin|RuihaoJin|"
        r"henp@|yinshan@|yujie_han@|editage\.cn|Gangyan|Xianghua|1009×541|841×748",
        re.I,
    ),
]

PY_FILES = [
    "scripts/build_correspondence_docx.py",
    "scripts/audit_correspondence.py",
    "scripts/map_manuscript_lines.py",
    "tests/test_correspondence_skill.py",
    "tests/check_repo_hygiene.py",
]


def main() -> int:
    errors: list[str] = []

    # 1. In-memory syntax check (writes zero .pyc files)
    for rel in PY_FILES:
        p = REPO_ROOT / rel
        if not p.exists():
            errors.append(f"MISSING_PY: {rel}")
            continue
        try:
            src = p.read_text(encoding="utf-8")
            compile(ast.parse(src, filename=rel), rel, "exec")
        except SyntaxError as exc:
            errors.append(f"SYNTAX_ERROR in {rel}: {exc}")

    # 2. Scan every file in repo for stray .pyc or private/corpus strings
    for p in sorted(REPO_ROOT.rglob("*")):
        if not p.is_file() or ".git" in p.parts:
            continue
        rel = p.relative_to(REPO_ROOT).as_posix()
        if rel == "tests/check_repo_hygiene.py":
            continue
        if p.suffix == ".pyc":
            errors.append(f"PYC_FOUND: {rel}")
            continue
        txt = p.read_text(encoding="utf-8", errors="ignore")
        for rx in FORBIDDEN_PATTERNS:
            if rx.search(txt):
                errors.append(f"PRIVACY_HIT in {rel}: pattern={rx.pattern}")

    if errors:
        for e in errors:
            print(f"FAIL: {e}", file=sys.stderr)
        return 1

    print(f"HYGIENE_OK: {len(PY_FILES)} Python files syntax-verified; 0 .pyc files; 0 privacy hits.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
