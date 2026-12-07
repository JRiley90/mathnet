#!/usr/bin/env python3
"""Cycle 23 evidence pack builder (coordinator).

Builds cycle-23-evidence-pack.md in the slim format (Cycle
17+): full text for new/heavily-rewritten files, diff -u +
SHA-256 pins for small edits, suite outputs verbatim, break
scripts in full, record-level model diff summary. Tail must
end "--- END OF PACK ---".

Usage: python3 cycle23-work/coordinator/build_pack23.py
Run AFTER v23 build + PRE-FLIGHT + break-proofs. Suite
outputs are captured fresh by this script.
"""
import difflib
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
OUT = ROOT / "cycle-23-evidence-pack.md"
BASE_MODEL = ROOT / "cycle23-work/base-model-cycle22.json"
MODEL = ROOT / "model/mathnet-model-v1.json"
HTML = ROOT / "model/generated-prototype-v23.html"

# (path, baseline or None, mode) mode: full|diff|sha
FILES = [
    ("model/build_prototype.py",
     "cycle23-work/coordinator/baseline/build_prototype.py.cycle22",
     "diff"),
    ("model/test_prototype.py",
     "cycle23-work/coordinator/baseline/test_prototype.py.cycle22",
     "diff"),
    ("model/test_model.py",
     "cycle23-work/coordinator/baseline/test_model.py.cycle22",
     "diff"),
    ("model/graph_v2.js",
     "cycle23-work/ws-c/baseline/graph_v2.js", "diff"),
    ("model/graph_wiring.js",
     "cycle23-work/ws-c/baseline/graph_wiring.js", "diff"),
    ("model/detail_v20.js",
     "cycle23-work/ws-d/baseline/detail_v20.js.cycle22",
     "diff"),
    ("model/cycle20.css",
     "cycle23-work/ws-c/baseline/cycle20.css", "diff"),
    ("model/evidence_layers.py",
     "cycle23-work/ws-f/baseline/evidence_layers.py", "diff"),
    ("model/learn_guide.py", None, "full"),
    ("model/graph_layout.py", None, "sha"),
    ("model/narrow_layout.py", None, "sha"),
    ("model/layout-cache.json", None, "sha"),
    ("model/check_committed_html.py", None, "sha"),
    ("model/run_comp_checks.py",
     "cycle23-work/ws-b/baseline/run_comp_checks.py", "diff"),
    ("model/comp-checks-run.json", None, "sha"),
    ("lean-test/leantest/Leantest/VerifyClassics.lean",
     "cycle23-work/ws-b/baseline/VerifyClassics.lean", "diff"),
    ("lean-test/verify_pipeline.py",
     "cycle23-work/ws-b/baseline/verify_pipeline.py", "diff"),
    ("lean-test/test_verify_pipeline.py",
     "cycle23-work/ws-b/baseline/test_verify_pipeline.py",
     "diff"),
    ("scripts/independent_verify.sh", None, "full"),
    ("model/attestations/README.md", None, "full"),
    ("model/attestations/ATT-EXAMPLE.json", None, "full"),
    ("model/target-queue.json",
     "cycle23-work/coordinator/baseline/target-queue.json.cycle22",
     "diff"),
    ("run_all_checks.py", None, "sha"),
    ("cycle22-work/livefix/test_init_order.js", None, "sha"),
    ("model/generated-prototype-v23.html", None, "sha"),
    ("model/mathnet-model-v1.json", None, "sha"),
    ("model/chain-anchor.json", None, "sha"),
    ("backlog.md", None, "sha"),
    ("cycle-23-log.md", None, "full"),
]

SCRIPTS_FULL = [
    "cycle23-work/coordinator/stage_model23.py",
    "cycle23-work/coordinator/breakproofs23.py",
    "cycle23-work/coordinator/test_r28a.js",
    "cycle23-work/ws-a/build_bundle23.py",
    "cycle23-work/ws-a/validate_bundle23.py",
    "cycle23-work/ws-b/mint_vrf23.py",
    "cycle23-work/ws-c/gen_expected.py",
    "cycle23-work/ws-c/test_knockout.js",
    "cycle23-work/ws-c/smoke_knockout_dom.js",
    "cycle23-work/ws-d/test_route_compare.js",
    "cycle23-work/ws-d/check_routes_contract.py",
    "cycle23-work/ws-d/data-contract.md",
    "cycle23-work/ws-e/test_learn_guide.py",
    "cycle23-work/ws-f/break_l4.py",
    "cycle23-work/ws-f/test-run-log.md",
    "cycle23-work/ws-g/candidate-queue.md",
    "cycle23-work/ws-h/lab-recheck-report.md",
    "cycle23-work/ws-i/rh-dossier.md",
    "cycle23-work/ws-i/grh-robin-dossier.md",
    "cycle23-work/ws-j/landmark-dossiers.md",
    "cycle23-work/coordinator/narrow_fix34.py",
]

SUITES = [
    ("PRE-FLIGHT (run_all_checks)",
     [sys.executable, "run_all_checks.py",
      "--base-model",
      "cycle23-work/base-model-cycle22.json",
      "--base-anchor",
      "cycle23-work/base-anchor-cycle22.json"]),
    ("Break-proofs Cycle 23 fix round (breakproofs23.py "
     "incl. new T6a-1; full script in §4)",
     ["cat",
      "cycle23-work/fixfix/breakproofs-fixfix.log"]),
    ("WS-C knockout Node tests",
     ["node", "cycle23-work/ws-c/test_knockout.js"]),
    ("WS-C knockout DOM smoke",
     ["node", "cycle23-work/ws-c/smoke_knockout_dom.js"]),
    ("WS-D route comparator Node tests",
     ["node", "cycle23-work/ws-d/test_route_compare.js"]),
    ("WS-D routes contract checker",
     [sys.executable,
      "cycle23-work/ws-d/check_routes_contract.py",
      "--html", "model/generated-prototype-v23.html",
      "--model", "model/mathnet-model-v1.json"]),
    ("WS-E learn guide tests",
     [sys.executable, "cycle23-work/ws-e/test_learn_guide.py"]),
    ("WS-F L4 break-tests",
     [sys.executable, "cycle23-work/ws-f/break_l4.py"]),
    ("R27 init-order harness",
     ["node", "cycle22-work/livefix/test_init_order.js",
      "model/generated-prototype-v23.html"]),
    ("Cycle 22 cluster suite (regression)",
     ["node", "cycle22-work/ws-c/test_clusters.js"]),
]


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def fence(text, lang=""):
    return f"```{lang}\n{text}\n```\n"


def model_diff():
    base = json.loads(BASE_MODEL.read_text(encoding="utf-8"))
    new = json.loads(MODEL.read_text(encoding="utf-8"))
    out = []
    colls = ["theorems", "proofs", "formal_proofs",
             "verification_runs", "dependencies", "sources",
             "contributors", "concepts", "pathways",
             "guided_paths"]
    for coll in colls:
        b = {r["id"]: r for r in base[coll]}
        n = {r["id"]: r for r in new[coll]}
        added = sorted(set(n) - set(b))
        removed = sorted(set(b) - set(n))
        changed = []
        for rid in sorted(set(b) & set(n)):
            bb = dict(b[rid]); nn = dict(n[rid])
            bb.pop("revision_history", None)
            nn.pop("revision_history", None)
            if bb != nn:
                keys = sorted(k for k in set(bb) | set(nn)
                              if bb.get(k) != nn.get(k))
                changed.append(f"{rid} ({', '.join(keys)})")
        out.append(f"### {coll}: {len(base[coll])} -> "
                   f"{len(new[coll])}")
        out.append(f"- added: {', '.join(added) or 'none'}")
        out.append(f"- removed: {', '.join(removed) or 'none'}")
        out.append("- changed (excl. revision_history): "
                   + ("; ".join(changed) or "none"))
    out.append(f"### revision chain: "
               f"{len(base['revision_chain'])} -> "
               f"{len(new['revision_chain'])} entries; "
               f"tip {new['revision_chain'][-1]['record_sha256'][:16]}…; "
               f"anchor cumulative "
               f"{json.loads((ROOT / 'model/chain-anchor.json').read_text(encoding='utf-8'))['chain_cumulative_sha256'][:16]}…")
    out.append(f"### environment verify pin: "
               f"{base['environment']['verify_file_sha256'][:16]}… -> "
               f"{new['environment']['verify_file_sha256'][:16]}…")
    return "\n".join(out)


def main():
    parts = []
    m = json.loads(MODEL.read_text(encoding="utf-8"))
    html_bytes = HTML.read_bytes()
    parts.append("# MATHNET Cycle 23 — Evidence Pack\n")
    parts.append(
        "## 0. Fix round — what Gemini is asked to verify\n"
        "Gemini's Cycle 23 verdict (7 Dec 2026 ~8:35am GMT) "
        "was PASS WITH CHANGES: two blocking fixes (C1 RH "
        "evidence_ref + T6a binding; F9 Learn guide parity + "
        "test TypeError) plus hardening F2, scoping check "
        "F1, and minors C3/C2. This regenerated pack records "
        "the fixes applied on disk, re-staged from the Cycle "
        "22 base, re-chained once, rebuilt and re-verified. "
        "§0.5 gives every fix as a diff against the pre-fix "
        "file. Verdict wanted: fixes correct and complete; "
        "Cycle 23 CLEARED FOR UPLOAD confirmed. "
        "Cycle 23 build (disk only, NOT uploaded): admissions "
        "#27–#31 (√p + Wave 4 analysis), three landmarks on "
        "community-certified formal proofs (#32 Riemann "
        "Hypothesis — Alpöge Nov 2026, Lean FRO/Mathlib "
        "certified; #33 Fermat's Last Theorem — Wiles, "
        "Anthropic formalisation, Buzzard-checked; #34 "
        "Poincaré 3D — Perelman, two independent "
        "formalisations), dependency knockout simulator, "
        "proof route comparator, turnkey independent "
        "replay + L4 attestation rule, "
        "collapse-all/expand-all, Beginner's Guide Learn "
        "section, Cycle 24+ candidate queue (41 entries "
        "with verification_status), Research Lab "
        "completeness re-check (COMPLETE-WITH-EXCLUSIONS). "
        "Verdict wanted: (a) admissions checklist per "
        "theorem incl. the three landmarks' L2/L3/L4 "
        "representations; (b) knockout blast-radius "
        "correctness + caveat honesty; (c) comparator "
        "badge honesty; (d) L4 rule cannot self-certify "
        "and the three L4-present notes distinguish "
        "machine re-verification from human comprehension; "
        "(e) Learn guide accuracy (symbols, examples, "
        "exercises); (f) candidate queue + Lab re-check "
        "honesty; (g) cleared for upload or fixes "
        "required. WORKING-SPLIT (Jake, 7 Dec 2026): for "
        "every flag, write the FULL FIX (complete "
        "replacement code/text) in the shared Doc — not "
        "just a description. Muse applies + re-verifies. "
        "§0.5 lists the coordinator's own flagged "
        "questionable points with file + current code so "
        "fixes can be written directly against them.\n")
    parts.append(
        "## 0.5 FIXES APPLIED (Gemini verdict C1/F9/F2/F1/C3/C2)\n"
        "Every fix below was verified on disk before "
        "applying. Diffs are pre-fix file -> fixed file.\n\n"
        "C1 (BLOCKING, applied): stage_model23.py RH + "
        "landmark VRF renumbering loops now rewrite proof "
        "dim3 evidence_ref and ai_verification "
        "evidence_ref; test_model.py T6a now requires the "
        "run's formal_proof_id to be one of the proof's own "
        "formalisations. Result: MN-PRF-000059 dim3 "
        "evidence_ref = MN-VRF-000042 (formal_proof_id "
        "MN-FML-000041). Pre-fix, the tightened T6a fails "
        "exactly MN-PRF-000059 and nothing else; new "
        "break-proof T6a-1 points MN-PRF-000049 at "
        "MN-VRF-000042 and T6a fails it by name.\n\n"
        "F9 (BLOCKING, applied): learn_guide.py "
        "_fill_tokens replaced in full (partial-L4 branch "
        "names RH + FLT + Poincaré, count derived from "
        "l4_present); EVIDENCE_GUIDE L5 row names Cantor + "
        "RH + Poincaré (renormalise-over-90 verified "
        "against evidence_layers.py:629); glossary deriv "
        "and IsMaxOn entries now model-occurring (examples "
        "'∃ c ∈ Set.Ioo a b, f' c = 0' verbatim in "
        "MN-THM-000028 formal_statement; 'IsMaxOn f "
        "(Set.Icc a b) x' verbatim in MN-THM-000031 "
        "formal_statement — both grep-verified, no "
        "deviation needed); PART1_GRAPH Node colours gains "
        "'Limits & convergence' (c-limit label). "
        "test_learn_guide.py _flatten_strings replacement "
        "applied; exits 0.\n\n"
        "F2 (hardening, applied): _t8_community_ok now "
        "word-boundary regex + non-empty source_url; T8 "
        "still passes (RH: party 'Levent Alpöge "
        "(Anthropic)', URL present).\n\n"
        "F1 (scoping, verified already correct — no "
        "change): evidence_layers.py derive_layers scopes "
        "the 'no complete human-readable proof exists yet' "
        "L2 note to legacy_id == 'riemann-hypothesis' "
        "alone; FLT/Poincaré receive the distinct "
        "literature-route note. Gemini's scoped version "
        "was therefore not applied (equivalent scoping "
        "already present; recorded per fix-agent brief).\n\n"
        "C3 (minor, applied): duplicate _fml_by_id28 line "
        "deleted; R28d PASS summary now reports L4 present "
        "only for the community-certified landmarks.\n\n"
        "C2 (minor, applied): staging normalises duplicate "
        "T3 party labels (FrenzyMath variants -> "
        "FrenzyMath; Wikipedia community variants -> "
        "Wikipedia community). MN-THM-000034 T3 parties: "
        "8 -> 6 (still >= 2); MN-THM-000033: 5 parties.\n\n"
        "Rebuild: re-staged from Cycle 22 base with the "
        "fixed stage_model23.py; chain anchor restored to "
        "the Cycle 22 base anchor before the single "
        "regeneration (an initial re-regeneration against "
        "the Cycle 23 anchor broke prev_environment "
        "continuity and was redone correctly — anchor "
        "history now OK); ONE regeneration 296 -> 422; "
        "prototype rebuilt; PRE-FLIGHT OK 7/7; "
        "break-proofs re-run incl. T6a-1. Lean pipeline "
        "run files unchanged (C1 is a staging-script fix; "
        "latest.json PASS + VerifyClassics SHA re-validated "
        "by staging).\n")
    _fix_diffs = [
        ("C1 stage_model23.py",
         "cycle23-work/fixfix/prefix/stage_model23.py",
         "cycle23-work/coordinator/stage_model23.py"),
        ("C1+F2 test_model.py",
         "cycle23-work/fixfix/prefix/test_model.py",
         "model/test_model.py"),
        ("F9 learn_guide.py",
         "cycle23-work/fixfix/prefix/learn_guide.py",
         "model/learn_guide.py"),
        ("F9 test_learn_guide.py",
         "cycle23-work/fixfix/prefix/test_learn_guide.py",
         "cycle23-work/ws-e/test_learn_guide.py"),
        ("C3 test_prototype.py",
         "cycle23-work/fixfix/prefix/test_prototype.py",
         "model/test_prototype.py"),
    ]
    for _label, _old, _new in _fix_diffs:
        _o = (ROOT / _old).read_text(
            encoding="utf-8").splitlines(keepends=True)
        _n = (ROOT / _new).read_text(
            encoding="utf-8").splitlines(keepends=True)
        _d = "".join(difflib.unified_diff(
            _o, _n, fromfile=_old, tofile=_new))
        parts.append(f"### Fix diff: {_label}\n"
                     + fence(_d, "diff"))
    parts.append(
        "## 1. Build summary\n"
        f"- Theorems: {len(m['theorems'])}; proofs: "
        f"{len(m['proofs'])}; formal proofs: "
        f"{len(m['formal_proofs'])}; verification runs: "
        f"{len(m['verification_runs'])}; dependencies: "
        f"{len(m['dependencies'])}; sources: "
        f"{len(m['sources'])}; contributors: "
        f"{len(m['contributors'])}; concepts: "
        f"{len(m['concepts'])}; pathways: "
        f"{len(m['pathways'])}; guided paths: "
        f"{len(m['guided_paths'])}.\n"
        f"- Model SHA-256: {sha(MODEL)}\n"
        f"- Prototype v23: {len(html_bytes)} bytes, "
        f"SHA-256 {hashlib.sha256(html_bytes).hexdigest()}\n"
        f"- VerifyClassics.lean SHA-256: "
        f"{sha(ROOT / 'lean-test/leantest/Leantest/VerifyClassics.lean')}\n"
        f"- comp-checks-run.json SHA-256: "
        f"{sha(ROOT / 'model/comp-checks-run.json')}\n")
    parts.append("## 2. Model record-level diff "
                 "(Cycle 22 base -> Cycle 23)\n"
                 + model_diff() + "\n")
    parts.append("## 3. Changed files (slim format)\n")
    for path, baseline, mode in FILES:
        p = ROOT / path
        if not p.exists():
            parts.append(f"### {path}\nMISSING AT PACK TIME\n")
            continue
        parts.append(f"### {path}\nSHA-256: {sha(p)} · "
                     f"{p.stat().st_size} bytes\n")
        if mode == "full":
            parts.append(fence(p.read_text(encoding="utf-8")))
        elif mode == "diff" and baseline and \
                (ROOT / baseline).exists():
            old = (ROOT / baseline).read_text(
                encoding="utf-8").splitlines(keepends=True)
            new = p.read_text(encoding="utf-8").splitlines(
                keepends=True)
            diff = "".join(difflib.unified_diff(
                old, new, fromfile=baseline, tofile=path))
            if len(diff) > 120000:
                parts.append(
                    f"(diff {len(diff)} chars — full new "
                    "file follows)\n"
                    + fence(p.read_text(encoding="utf-8")))
            else:
                parts.append(fence(diff, "diff"))
        else:
            parts.append("(SHA-pinned; regenerable / "
                         "verified by suites below)\n")
    parts.append("## 4. Workstream scripts + reports "
                 "(in full)\n")
    for path in SCRIPTS_FULL:
        p = ROOT / path
        parts.append(f"### {path}\n")
        if p.exists():
            parts.append(f"SHA-256: {sha(p)}\n"
                         + fence(p.read_text(
                             encoding="utf-8")))
        else:
            parts.append("MISSING AT PACK TIME\n")
    parts.append("## 5. Suite outputs (verbatim, fresh)\n")
    for label, cmd in SUITES:
        r = subprocess.run(cmd, cwd=ROOT, capture_output=True,
                           text=True)
        parts.append(f"### {label}\nCommand: "
                     f"`{' '.join(cmd)}` · exit "
                     f"{r.returncode}\n"
                     + fence(r.stdout + r.stderr))
    parts.append("## 6. Coordinator notes\n"
                 "See cycle-23-log.md (included in full "
                 "above) for evidence-labelled findings, "
                 "every correction to Gemini's drafts, and "
                 "honest limits.\n")
    parts.append("--- END OF PACK ---\n")
    OUT.write_text("\n".join(parts), encoding="utf-8")
    print(f"WROTE {OUT} ({OUT.stat().st_size} bytes, "
          f"SHA {sha(OUT)[:16]}…)")


if __name__ == "__main__":
    main()
