# clamp — provenance

- original C signature: `int clamp(int a)`
- original C source: `int clamp(int a) {
    if (a < 0) {
        return 0;
    } else {
        if (a > 100) {
            return 100;
        }
        return a;
    }
}
` (cleartext-re examples)
- sha256 of that source: `debbf1296781a5c84e28b9f7779a1c735a322d0d6af239639cb49d92facb083e`
- lifted: 2026-12-17 by Jarvis[Main], cleartext-re @ ee0720e (`emit_ct.py`)
- semantics note: C `int` is 32-bit; ClearText `integer` is unbounded. Exact for arguments within int32.
- verification: `verify.py` compiles this `.ct` with the ClearText core compiler and runs tests.json; differential against the gcc-built original in cleartext-re `diff_harness_ct.py`.
