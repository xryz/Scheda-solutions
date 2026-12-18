#!/usr/bin/env python3
"""Verify every solution in this repository.

For each solutions/<name>/:
  - compile <name>.ct with the ClearText core compiler (`cleartext compile --stdout` -> Python)
  - run every [args..., expected] row in tests.json against the compiled function
  - report pass/fail per solution and exit non-zero on any failure

CORE_SRC defaults to /opt/cleartext-core/src (the ClearText core checkout).
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
CORE_SRC = os.environ.get("CLEARTEXT_CORE_SRC", "/opt/cleartext-core/src")


def compile_ct(ct_path: str) -> str:
    env = dict(os.environ, PYTHONPATH=CORE_SRC)
    r = subprocess.run([sys.executable, "-m", "cleartext.cli", "compile", ct_path, "--stdout"],
                       capture_output=True, text=True, env=env)
    if r.returncode != 0:
        raise RuntimeError(f"cleartext compile failed: {r.stdout}{r.stderr}")
    return r.stdout


def check_row(fn, row) -> tuple[bool, str]:
    """Run one test row.

    List row:      [args..., expected]
    Object row:    {"args": [...], "expect": expected, "mutate": [[index, value], ...]}
    The object form lets pointer/cell solutions assert a mutated argument as well as the
    return value (expect may be omitted when only mutation matters).
    """
    if isinstance(row, dict):
        args = list(row.get("args", []))
        got = fn(*args)
        if "expect" in row and got != row["expect"]:
            return False, f"expected {row['expect']!r}, got {got!r}"
        for idx, value in row.get("mutate", []):
            if args[idx] != value:
                return False, f"argument {idx}: expected {value!r}, got {args[idx]!r}"
        return True, ""
    args, expected = row[:-1], row[-1]
    got = fn(*args)
    if got != expected:
        return False, f"expected {expected!r}, got {got!r}"
    return True, ""


def check_dir(d: str) -> tuple[int, int]:
    name = os.path.basename(d)
    ct_path = os.path.join(d, f"{name}.ct")
    py = compile_ct(ct_path)
    ns: dict = {}
    exec(compile(py, ct_path, "exec"), ns)
    entry_path = os.path.join(d, "entry.txt")
    fn_name = open(entry_path, encoding="utf-8").read().strip() if os.path.exists(entry_path) else name
    fn = ns[fn_name]
    with open(os.path.join(d, "tests.json")) as fh:
        rows = json.load(fh)
    passed = failed = 0
    for row in rows:
        ok, msg = check_row(fn, row)
        if ok:
            passed += 1
        else:
            failed += 1
            args = row.get("args", []) if isinstance(row, dict) else row[:-1]
            print(f"  FAIL {name}{tuple(args)}: {msg}")
    return passed, failed


def main() -> int:
    root = os.path.join(HERE, "solutions")
    total_fail = 0
    names = sorted(n for n in os.listdir(root) if os.path.isdir(os.path.join(root, n)))
    for name in names:
        p, f = check_dir(os.path.join(root, name))
        total_fail += f
        print(f"{name}: {p}/{p + f} tests pass")
    return 1 if total_fail else 0


if __name__ == "__main__":
    sys.exit(main())
