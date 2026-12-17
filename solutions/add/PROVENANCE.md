# add — provenance

- original C signature: `int add(int a, int b)`
- original C source: `int add(int a, int b) {
    return a + b;
}
` (cleartext-re examples)
- sha256 of that source: `4bab8cefa856176fb195c60ad4a3fff09a5f9e55d729b15f1acbaccc7689a2e0`
- lifted: 2026-12-17 by Jarvis[Main], cleartext-re @ ee0720e (`emit_ct.py`)
- semantics note: C `int` is 32-bit wrapping; ClearText `integer` is unbounded. Exact for sums within int32.
- verification: `verify.py` compiles this `.ct` with the ClearText core compiler and runs tests.json; differential against the gcc-built original in cleartext-re `diff_harness_ct.py`.
