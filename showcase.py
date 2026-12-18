#!/usr/bin/env python3
"""Build the static showcase site for cleartext-solutions.

Reads every solutions/<name>/ and writes site/index.html (self-contained, no
external assets, no private host names). Run from anywhere:

    python3 showcase.py
"""
from __future__ import annotations

import html
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
SOLUTIONS = os.path.join(HERE, "solutions")
OUT = os.path.join(HERE, "site", "index.html")


def parse_signature(provenance: str) -> str:
    m = re.search(r"original C signature:\s*`([^`]+)`", provenance)
    return m.group(1) if m else ""


def parse_sha(provenance: str) -> str:
    m = re.search(r"sha256 of that source:\s*`([0-9a-f]{12})", provenance)
    return m.group(1) if m else ""


def parse_lifted(provenance: str) -> str:
    m = re.search(r"lifted:\s*([0-9-]+)", provenance)
    return m.group(1) if m else ""


def load_solutions():
    items = []
    for name in sorted(os.listdir(SOLUTIONS)):
        d = os.path.join(SOLUTIONS, name)
        if not os.path.isdir(d):
            continue
        ct_path = os.path.join(d, f"{name}.ct")
        if not os.path.exists(ct_path):
            continue
        ct = open(ct_path, encoding="utf-8").read()
        prov_path = os.path.join(d, "PROVENANCE.md")
        prov = open(prov_path, encoding="utf-8").read() if os.path.exists(prov_path) else ""
        tests_path = os.path.join(d, "tests.json")
        tests = json.load(open(tests_path, encoding="utf-8")) if os.path.exists(tests_path) else []
        items.append({
            "name": name,
            "ct": ct.strip(),
            "signature": parse_signature(prov),
            "sha": parse_sha(prov),
            "lifted": parse_lifted(prov),
            "tests": len(tests),
            "test_sample": tests[:3],
        })
    return items


STYLE = """
:root { --bg:#0f1115; --panel:#171a21; --ink:#e8e6e3; --muted:#9aa3ae;
        --accent:#7ee0c3; --accent2:#f0c674; --line:#262b35; }
* { box-sizing:border-box; }
body { margin:0; font:16px/1.55 system-ui,-apple-system,Segoe UI,Roboto,sans-serif;
       background:radial-gradient(1200px 600px at 20% -10%,#1b2a2a 0,var(--bg) 55%);
       color:var(--ink); }
main { max-width:1040px; margin:0 auto; padding:48px 24px 80px; }
header.hero { padding:28px 0 34px; border-bottom:1px solid var(--line); }
.kicker { color:var(--accent); letter-spacing:.14em; text-transform:uppercase; font-size:12px; font-weight:700; }
h1 { font-size:clamp(30px,5vw,52px); line-height:1.05; margin:14px 0 12px; letter-spacing:-.02em; }
.lede { color:var(--muted); font-size:19px; max-width:70ch; }
.stats { display:flex; gap:14px; flex-wrap:wrap; margin:26px 0 8px; }
.stat { background:var(--panel); border:1px solid var(--line); border-radius:12px; padding:12px 16px; min-width:140px; }
.stat b { display:block; font-size:26px; color:var(--accent); }
.stat span { color:var(--muted); font-size:13px; }
h2 { font-size:24px; margin:44px 0 8px; }
.sub { color:var(--muted); margin:0 0 18px; }
.grid { display:grid; gap:18px; }
.card { background:var(--panel); border:1px solid var(--line); border-radius:16px; padding:18px 20px; }
.card h3 { margin:0 0 4px; font-size:20px; }
.meta { color:var(--muted); font-size:13px; margin-bottom:12px; }
.sig { color:var(--accent2); font-family:ui-monospace,SFMono-Regular,Menlo,monospace; font-size:13px; }
pre { background:#0b0d11; border:1px solid var(--line); border-radius:10px; padding:14px; overflow:auto;
      font:13px/1.5 ui-monospace,SFMono-Regular,Menlo,monospace; margin:10px 0 0; }
code { font-family:ui-monospace,SFMono-Regular,Menlo,monospace; color:var(--accent); }
.steps { counter-reset:step; display:grid; gap:12px; margin:16px 0 0; padding:0; list-style:none; }
.steps li { background:var(--panel); border:1px solid var(--line); border-radius:12px; padding:14px 16px 14px 54px; position:relative; }
.steps li:before { counter-increment:step; content:counter(step); position:absolute; left:16px; top:13px;
      width:26px; height:26px; border-radius:50%; background:var(--accent); color:#0b0d11; font-weight:800;
      display:flex; align-items:center; justify-content:center; font-size:14px; }
footer { margin-top:56px; padding-top:18px; border-top:1px solid var(--line); color:var(--muted); font-size:13px; }
.badge { display:inline-block; background:#12312b; color:var(--accent); border:1px solid #1f5a4e;
         border-radius:999px; padding:2px 10px; font-size:12px; margin-right:6px; }
"""


def build() -> str:
    items = load_solutions()
    total_tests = sum(i["tests"] for i in items)
    cards = []
    for it in items:
        sample = html.escape(json.dumps(it["test_sample"]))
        sha = f"sha256 {it['sha']}…" if it["sha"] else ""
        cards.append(f"""
      <article class="card" id="{html.escape(it['name'])}">
        <h3>{html.escape(it['name'])}</h3>
        <div class="meta"><span class="sig">{html.escape(it['signature'])}</span>
          &nbsp;·&nbsp; {it['tests']} test vector{'' if it['tests'] == 1 else 's'}
          &nbsp;·&nbsp; {html.escape(it['lifted'] or 'n/a')} {('· ' + sha) if sha else ''}</div>
        <pre>{html.escape(it['ct'])}</pre>
        <div class="meta" style="margin-top:10px">sample vectors <code>{sample}</code></div>
      </article>""")
    sol_section = "\n".join(cards)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ClearText Solutions — readable programs with provenance</title>
<style>{STYLE}</style>
</head>
<body>
<main>
<header class="hero">
  <div class="kicker">Showcase</div>
  <h1>Readable programs,<br>checked against where they came from.</h1>
  <p class="lede">A small catalogue of reusable ClearText (`.ct`) solutions. Every entry compiles
  with the ClearText core compiler, carries the original source hash it was lifted from, and
  passes a set of test vectors. Add yours with a pull request.</p>
  <div class="stats">
    <div class="stat"><b>{len(items)}</b><span>solutions</span></div>
    <div class="stat"><b>{total_tests}</b><span>verified test vectors</span></div>
    <div class="stat"><b>0</b><span>hand edits after lift</span></div>
  </div>
</header>

<h2>Solutions</h2>
<p class="sub">Each card is generated directly from <code>solutions/&lt;name&gt;/</code> — the
<code>.ct</code> file, its provenance and its tests.</p>
<div class="grid">{sol_section}
</div>

<h2>Share your creation</h2>
<p class="sub">User programs are first-class here: a solution is just a folder with source,
provenance and tests.</p>
<ol class="steps">
  <li>Copy <code>submissions/template/</code> to <code>submissions/&lt;your-slug&gt;/</code> and fill in
      <code>&lt;your-slug&gt;.ct</code>, <code>PROVENANCE.md</code> (what it came from), and
      <code>tests.json</code> (<code>[args..., expected]</code> rows).</li>
  <li>Run <code>python3 accept_submission.py submissions/&lt;your-slug&gt; --apply</code> — it compiles
      the <code>.ct</code> and checks every vector before anything moves into <code>solutions/</code>.</li>
  <li>Run <code>python3 verify.py</code> to confirm the whole catalogue is still green, then open a
      pull request. The showcase page is rebuilt from the folder: no separate website to maintain.</li>
</ol>

<h2>Part of the ClearText family</h2>
<ul>
  <li><b>ClearText core</b> — deterministic controlled-English language that compiles to readable Python.</li>
  <li><b>cleartext-re</b> — lifts C (and a Python subset) through an IR to <code>.ct</code>, Python, C and Zig.</li>
  <li><b>Enhanced-CT</b> — a readable dialect with light punctuation (commas, inline If/Otherwise).</li>
  <li><b>translation-ct</b> — language-pair adapters over the same IR.</li>
</ul>

<footer>Generated by <code>showcase.py</code> from the repository's own solution folders.
No tracking, no external assets.</footer>
</main>
</body>
</html>
"""


def main() -> None:
    html_text = build()
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(html_text)
    print(f"wrote {OUT} ({len(html_text)} bytes)")


if __name__ == "__main__":
    main()
