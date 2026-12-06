#!/usr/bin/env python3
"""Build the Cycle 22 live-fix evidence pack (slim format:
diffs + SHA pins for changed files, full text for new files,
suite outputs verbatim, break-proofs, END OF PACK tail)."""
import hashlib
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LF = ROOT / "cycle22-work" / "livefix"
BASE = LF / "baseline"
OUT = ROOT / "cycle-22-livefix-pack.md"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def read(p):
    return Path(p).read_text(encoding="utf-8")


def diff(rel):
    r = subprocess.run(
        ["diff", "-u", str(BASE / Path(rel).name), str(ROOT / rel)],
        capture_output=True, text=True)
    return r.stdout


CHANGED = [
    "model/graph_v2.js",
    "model/graph_wiring.js",
    "model/build_prototype.py",
    "model/detail_v20.js",
    "model/test_prototype.py",
    "model/test_model.py",
    "run_all_checks.py",
    "backlog.md",
]

parts = []
parts.append("""# MATHNET — Cycle 22 Live-Fix Evidence Pack

Cycle 22 live-fix, 6 Dec 2026 (evening). DISK-ONLY: no
GitHub push, no artifact build/share, no deploy, no writes
to the shared coordination Doc. Jake's blanket approval
(6 Dec 2026 ~3:47pm) stands. Model JSON untouched (no
record changes, no chain regeneration).

## §0 Summary

The v22 live interaction test returned 6 PASS / 4 FAIL.
Three FAILs were real defects; one was a test-brief error.

1. **Counter "Showing 0 of 26 theorems" on fresh load —
   REAL BUG.** Root cause confirmed: graph_wiring.js runs
   applyFilters() at script-eval time, before graph_v2.js
   init (deferred to DOMContentLoaded); the pre-init
   clusterSummary() over an empty `pos` derived 0 drawn
   theorems and nothing refreshed the counter after init.
2. **Cluster chips not found live — REAL DEFECT.** The
   same pre-init applyFilters() created #graph-clusters
   while `stage` was undefined and cached the detached
   element; all later chips were built into an element
   never inserted into the document.
3. **Lean core docs link 404 — REAL BUG, wider than
   reported.** _docs_url built dot-form paths for ALL
   declarations; verified live that dot-form 404s for
   Init and Mathlib modules alike, slash-form serves.
4. **Guided Path B 6 steps — NOT A BUG** (Step 1 is the
   Induction concept by design; see §6).

Fixes: one consistent refresh path (cb.clusterChange()
after layout load / visibility change / cluster toggle /
auto-expand; pre-init counter fallback via null summary;
chips container re-attach when disconnected), slash-form
docs URLs for both declaration homes with honest
"(online)" labelling, plus Gemini's three Cycle 23
catches folded in: (a) immediate counter refresh on
cluster toggle (same refresh path), (b) T18b keeps
_prev_thm across concept steps + validates concept links,
(c) R2 bare-8 lookahead tightened to (?!\\.\\d|\\d).

New guards: R27 (init-order refresh contract + Node
harness evaluating the shipped graph block verbatim in
browser eval order), R22 extended (slash-form docs URL
per declaration_home, strict sweep, dot-form banned),
R2/R17 tightened with 5-case self-test, T18b
strengthened. PRE-FLIGHT OK 7/7 vs the Cycle 21 base;
8 Node suites pass; break-proofs in §6.

Rebuilt prototype: model/generated-prototype-v22.html
""")

html = ROOT / "model" / "generated-prototype-v22.html"
parts.append(
    f"- bytes: {html.stat().st_size}\n"
    f"- SHA-256: {sha(html)}\n"
    f"- was: 1055660 bytes, SHA-256 "
    f"c2ba876fac7e2f7f651d366ea7c297c6ce8d8e586e958ca31787b06436179006\n"
    f"- model SHA-256 (unchanged): "
    f"{sha(ROOT / 'model' / 'mathnet-model-v1.json')}\n"
    f"- anchor SHA-256 (unchanged): "
    f"{sha(ROOT / 'model' / 'chain-anchor.json')}\n")

parts.append("""
## §1 Live docs-URL verification (6 Dec 2026 ~9:03pm GMT)

Opened live via browser fetch:

- `https://leanprover-community.github.io/mathlib4_docs/Init.Data.Nat.Div.Basic.html#Nat.div_add_mod`
  → HTTP 400/404 "Page not found" (the shipped v22 URL).
- `https://leanprover-community.github.io/mathlib4_docs/Init/Data/Nat/Div/Basic.html#Nat.div_add_mod`
  → 200, page title "Init.Data.Nat.Div.Basic".
- `https://leanprover-community.github.io/mathlib4_docs/Init/Prelude.html#Nat.mod_lt`
  → 200, page title "Init.Prelude" (5827 lines).
- `https://leanprover-community.github.io/mathlib4_docs/Mathlib.Data.Nat.Factors.html#Nat.primeFactorsList_unique`
  → HTTP 400/404 (the shipped Mathlib form — equally broken).
- `https://leanprover-community.github.io/mathlib4_docs/Mathlib/Data/Nat/Factors.html#Nat.primeFactorsList_unique`
  → 200, page title "Mathlib.Data.Nat.Factors", FTA content.
- `https://lean-lang.org/doc/api/Init/Data/Nat/Div/Basic.html#Nat.div_add_mod`
  → 404 (not a usable alternative).

Conclusion: doc-gen4 serves slash paths for both homes on
mathlib4_docs; the fix emits slash paths for both. The
docs site is unpinned (tracks latest toolchain) — labelled
"(online)" in the UI; the pinned GitHub permalinks remain
the version-exact references. Declaration fragments use
doc-gen4's standard `#<declaration name>` anchors.

## §2 Changed-file SHA pins

| file | before (baseline) | after |
|---|---|---|
""")
for rel in CHANGED:
    parts.append(f"| {rel} | {sha(BASE / Path(rel).name)} | "
                 f"{sha(ROOT / rel)} |\n")
parts.append(f"| cycle-22-log.md | {sha(BASE / 'cycle-22-log.md')} "
             f"| {sha(ROOT / 'cycle-22-log.md')} |\n")
parts.append(f"| model/generated-prototype-v22.html | "
             f"{sha(BASE / 'generated-prototype-v22.html')} | "
             f"{sha(html)} |\n")
parts.append(f"| model/mathnet-model-v1.json | "
             f"{sha(BASE / 'mathnet-model-v1.json')} | "
             f"{sha(ROOT / 'model' / 'mathnet-model-v1.json')} "
             f"(unchanged) |\n")
parts.append(f"| model/chain-anchor.json | "
             f"{sha(BASE / 'chain-anchor.json')} | "
             f"{sha(ROOT / 'model' / 'chain-anchor.json')} "
             f"(unchanged) |\n")

parts.append("\n## §3 Diffs (diff -u vs pre-fix baseline)\n")
for rel in CHANGED:
    parts.append(f"\n### {rel}\n\n```diff\n{diff(rel)}```\n")
parts.append(f"\n### cycle-22-log.md (appended §10)\n\n```diff\n"
             f"{diff('cycle-22-log.md')}```\n")

parts.append("\n## §4 New files in full\n")
parts.append("\n### cycle22-work/livefix/test_init_order.js\n\n"
             "```js\n" + read(LF / "test_init_order.js") + "```\n")
parts.append("\n### cycle22-work/livefix/breakproofs_livefix.py\n\n"
             "```python\n" + read(LF / "breakproofs_livefix.py")
             + "```\n")

parts.append("\n## §5 Suite outputs (verbatim)\n")
parts.append("\n### PRE-FLIGHT (run_all_checks.py vs Cycle 21 "
             "base)\n\n```\n"
             + read(LF / "outputs" / "preflight.txt") + "```\n")
for name in ("test_query_engine", "test_widgets", "test_graph_v2",
             "test_partA_query", "test_partA_graph",
             "test_polish22_query", "test_clusters",
             "test_init_order"):
    parts.append(f"\n### Node suite: {name}.js\n\n```\n"
                 + read(LF / "outputs" / f"{name}.txt") + "```\n")
parts.append("\n### Init-order harness vs PRE-FIX baseline HTML "
             "(defect reproduction)\n\n```\n"
             + read(LF / "outputs" / "harness-prefix.txt")
             + "```\n")

parts.append("\n## §6 Break-proofs (verbatim)\n\n```\n"
             + read(LF / "outputs" / "breakproofs.txt") + "```\n")

log = read(ROOT / "cycle-22-log.md")
sec10 = log[log.index("## 10. Cycle 22 live-fix"):]
parts.append("\n## §7 Log §10 (verbatim)\n\n" + sec10)

parts.append("""
## §8 Honest limits + parent re-test checklist

- The init-order harness proves DOM-state consistency
  (counter text, chip presence/connection/counts, mirror
  membership, callback firing) evaluating the shipped
  graph block verbatim in browser eval order. It cannot
  prove pixel rendering, real canvas painting, real
  layout sizes, or canvas pointer hit-testing (the mirror
  pill button exercises the same toggleField path; canvas
  pill hit maths is pure-tested in the cluster suite).
- Docs links are unpinned (mathlib4_docs tracks the
  latest toolchain); pinned GitHub permalinks are the
  version-exact references and are labelled as such.
- L4 independent re-verification 0/26 (MN-BL-11)
  unchanged; no evidence claims touched.
- Parent live re-test must check: (1) counter on fresh
  load reads "Showing 26 of 26 theorems" with no
  interaction; (2) 6 field-cluster chips visible below
  the stage, collapse/expand works, Number theory
  collapse shows "(9 in collapsed clusters)" immediately;
  (3) search from a collapsed cluster auto-expands it;
  (4) Lean core docs link lands on Nat.div_add_mod and a
  Mathlib docs link lands (e.g. FTA); (5) cluster-toggle
  counter refresh with no filter interaction; (6) Guided
  Path B shows 6 steps, Step 1 = Induction concept.

--- END OF PACK ---
""")

OUT.write_text("".join(parts), encoding="utf-8")
print(f"pack written: {OUT} ({OUT.stat().st_size} bytes, "
      f"SHA {sha(OUT)})")
