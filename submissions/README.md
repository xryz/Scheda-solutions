# Submissions

Drop your solution here as `submissions/<slug>/`:

```
submissions/<slug>/
  <slug>.ct        # ClearText source; the function must be named <slug>
  PROVENANCE.md    # where it came from (original source + hash) or "written from scratch" + what it does
  tests.json       # [[args..., expected], ...] or {"args","expect","mutate"} object rows for cell mutation
```

A copy-paste starting point lives in `submissions/template/`.

Validate it without changing anything:

```
python3 accept_submission.py submissions/<slug>
```

Then accept it into the catalogue and rebuild the showcase:

```
python3 accept_submission.py submissions/<slug> --apply
python3 verify.py
```

`accept_submission.py` compiles the `.ct` with the ClearText core compiler, runs every test
vector, and refuses to overwrite an existing solution. Nothing is merged until those checks pass.
