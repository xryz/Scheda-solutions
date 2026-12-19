# fnv_checksum — provenance

- original C signature: n/a (written in ClearText for the core showcase)
- original C source: written from scratch for this catalogue (`examples/showcases/byte_checksum.ct` in cleartext-core)
- sha256 of that source: n/a
- lifted: 2026-12-19 by Jarvis[Main]
- semantics note: FNV-1a 32-bit over UTF-8 bytes; uses `bytes from text`, `byte value`,
  `bitwise xor`, and `wrap unsigned` with width 32 (so overflow wraps exactly). Python integer
  arithmetic is unbounded, and every step masks back to 32 bits before returning.
- verification: `verify.py` compiles this `.ct` with the ClearText core compiler and runs tests.json.
