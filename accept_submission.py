#!/usr/bin/env python3
"""Validate (and optionally accept) a user-submitted ClearText solution.

Usage:
    python3 accept_submission.py submissions/<slug> [--apply]

Checks:
  - directory contains <slug>.ct, PROVENANCE.md, tests.json
  - <slug>.ct compiles with the ClearText core compiler
  - compiled module exposes a function named <slug>
  - every tests.json row ([args..., expected] or {"args", "expect", "mutate"}) matches
  - PROVENANCE.md records where the solution came from

With --apply the folder moves to solutions/<slug>/ (refusing to overwrite an
existing solution) and showcase.py is re-run to rebuild site/index.html.
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from typing import NoReturn

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from verify import check_row, compile_ct  # noqa: E402

SOLUTIONS = os.path.join(HERE, "solutions")


def fail(msg: str) -> NoReturn:
    print(f"FAIL: {msg}")
    raise SystemExit(1)


def validate(folder: str) -> tuple[str, int]:
    if not os.path.isdir(folder):
        fail(f"not a directory: {folder}")
    slug = os.path.basename(os.path.normpath(folder))
    ct_path = os.path.join(folder, f"{slug}.ct")
    prov_path = os.path.join(folder, "PROVENANCE.md")
    tests_path = os.path.join(folder, "tests.json")
    for p in (ct_path, prov_path, tests_path):
        if not os.path.exists(p):
            fail(f"missing {os.path.basename(p)} in {folder}")
    prov = open(prov_path, encoding="utf-8").read().strip()
    if len(prov) < 40:
        fail("PROVENANCE.md is too short to record where the solution came from")
    try:
            rows = json.load(open(tests_path, encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        fail(f"tests.json is not valid JSON: {exc}")
    if not isinstance(rows, list) or not rows:
        fail("tests.json must be a non-empty list of [args..., expected] rows")
    py = compile_ct(ct_path)
    ns: dict = {}
    exec(compile(py, ct_path, "exec"), ns)  # noqa: S102
    entry_path = os.path.join(folder, "entry.txt")
    fn_name = open(entry_path, encoding="utf-8").read().strip() if os.path.exists(entry_path) else slug
    fn = ns.get(fn_name)
    if not callable(fn):
        fail(f"compiled module has no function named {fn_name!r} (functions: {sorted(k for k, v in ns.items() if callable(v) and not k.startswith('_'))})")
    passed = 0
    for row in rows:
        if isinstance(row, dict):
            if not isinstance(row.get("args", []), list):
                fail(f"bad test row: {row!r}")
        elif not isinstance(row, list) or len(row) < 1:
            fail(f"bad test row: {row!r}")
        ok, msg = check_row(fn, row)
        if not ok:
            args = row.get("args", []) if isinstance(row, dict) else row[:-1]
            fail(f"{slug}{tuple(args)}: {msg}")
        passed += 1
    return slug, passed


def apply(folder: str, slug: str) -> None:
    target = os.path.join(SOLUTIONS, slug)
    if os.path.exists(target):
        fail(f"solutions/{slug} already exists; choose another slug or update it via a PR")
    shutil.move(os.path.normpath(folder), target)
    print(f"moved {folder} -> solutions/{slug}")
    subprocess.run([sys.executable, os.path.join(HERE, "showcase.py")], check=True)


def main() -> int:
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        return 2
    folder = args[0]
    slug, passed = validate(folder)
    print(f"OK: {slug} — {passed}/{passed} test vectors pass")
    if "--apply" in args:
        apply(folder, slug)
    return 0


if __name__ == "__main__":
    sys.exit(main())
