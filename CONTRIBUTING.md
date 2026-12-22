# Contributing a solution

1. Copy `submissions/template/` to `submissions/<slug>/` and rename the `.ct` to `<slug>.ct`.
2. The ClearText function must be named the same as the folder (`To <slug>:`), or put its name in
   `entry.txt` when the slug must differ (for example to avoid a name collision).
3. Fill in `PROVENANCE.md` and `tests.json`. Rows are `[args..., expected]`, or objects
   `{"args": [...], "expect": ..., "mutate": [[index, expected_arg], ...]}` when a pointer/cell
   argument is mutated in place.
4. Run `python3 accept_submission.py submissions/<slug>` — fix anything it reports.
5. Run `python3 accept_submission.py submissions/<slug> --apply` and `python3 verify.py`.
6. Rebuild and preview the showcase with `python3 showcase.py` (writes `site/index.html`).
7. Open a pull request containing the new `solutions/<slug>/` folder and the rebuilt
   `site/index.html`.

Rules: no hand-edited generated code without saying so in PROVENANCE; no external network or
tracking in the showcase; user creations keep the contributor's own credit line.


## Licence and sign-off

This repository is licensed under the Apache License, Version 2.0 (see `LICENSE`). By submitting a
pull request you agree your contribution is licensed under those terms; sign off each commit with
`git commit -s` (Developer Certificate of Origin, https://developercertificate.org).
