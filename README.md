# cleartext-solutions

Central repository of reusable ClearText (`.ct`, Standard dialect) solutions lifted from
reverse-engineered C by **cleartext-re**.

## Layout

- `solutions/<name>/<name>.ct` — the ClearText source (emitted from the IR, no hand edits)
- `solutions/<name>/PROVENANCE.md` — original C signature and source hash, lift date, semantics notes
- `solutions/<name>/tests.json` — `[args..., expected]` vectors from the gcc oracle
- `CATALOGUE.md` — the index of every solution
- `verify.py` — compiles every `.ct` with the ClearText core compiler and runs its vectors

## Verify

```
python3 verify.py        # CORE_SRC=/opt/cleartext-core/src by default
```

## Rules

- A solution is a `.ct` file that the ClearText core compiler accepts and that passes its vectors.
- Provenance is mandatory: a `.ct` without the C it came from is unverifiable.
- Constructs ClearText cannot express (widths, bitwise, loops other than Repeat-for-each, pointers)
  are refused by the emitter, not approximated — a solution exists only for the expressible subset.
