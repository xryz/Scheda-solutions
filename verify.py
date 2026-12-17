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


def check_dir(d: str) -> tuple[int, int]:
    name = os.path.basename(d)
    ct_path = os.path.join(d, f"{name}.ct")
    py = compile_ct(ct_path)
    ns: dict = {}
    exec(compile(py, ct_path, "exec"), ns)
    fn = ns[name]
    with open(os.path.join(d, "tests.json")) as fh:
        rows = json.load(fh)
    passed = failed = 0
    for row in rows:
        args, expected = row[:-1], row[-1]
        got = fn(*args)
        if got == expected:
            passed += 1
        else:
            failed += 1
            print(f"  FAIL {name}{tuple(args)}: expected {expected!r}, got {got!r}")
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
