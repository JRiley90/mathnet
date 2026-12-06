#!/usr/bin/env python3
"""Build cycle-22-evidence-pack.md (full pack standard, Cycle 20 lesson)."""
import difflib
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "model"))
import evidence_layers as el  # noqa: E402

model = json.loads((ROOT / "model/mathnet-model-v1.json")
                   .read_text(encoding="utf-8"))
anchor = json.loads((ROOT / "model/chain-anchor.json")
                    .read_text(encoding="utf-8"))
comp = json.loads((ROOT / "model/comp-checks-run.json")
                  .read_text(encoding="utf-8"))
latest = json.loads((ROOT / "lean-test/runs/latest.json")
                    .read_text(encoding="utf-8"))
run_file = latest["run_file"]
out = []


def sha(p):
    return hashlib.sha256((ROOT / p).read_bytes()).hexdigest()


def add(s=""):
    out.append(s)


def fence(lang, text):
    add(f"```{lang}")
    add(text.rstrip("\n"))
    add("```")
    add()


def diff(rel, base_name=None):
    cur = (ROOT / rel).read_text(encoding="utf-8").splitlines(True)
    base = (ROOT / "cycle22-work/c21-baseline" /
            (base_name or Path(rel).name)).read_text(
                encoding="utf-8").splitlines(True)
    d = "".join(difflib.unified_diff(
        base, cur, fromfile=f"a/{rel} (Cycle 21)",
        tofile=f"b/{rel} (Cycle 22)"))
    return d or "(no diff)"


def records(coll, ids):
    by = {r["id"]: r for r in model[coll]}
    return [by[i] for i in ids]


add("# MATHNET — Cycle 22 Evidence Pack")
add()
add("Cycle 22: Path B + Path C admissions (26 theorems), guided "
    "paths B/C with stepping, MN-BL-19 field-cluster graph scaling "
    "+ synthetic-30 benchmark, and Gemini's 3 polish catches + "
    "companion-label cosmetic. Disk-only build; nothing uploaded "
    "or deployed yet. This pack is the full evidence for the "
    "Gemini verdict turn.")
add()
add("## §0 Pins and six-layer table")
add()
for p in ("model/generated-prototype-v22.html",
          "model/mathnet-model-v1.json", "model/chain-anchor.json",
          "lean-test/leantest/Leantest/VerifyClassics.lean",
          f"lean-test/runs/{run_file}",
          "model/run_comp_checks.py", "model/comp-checks-run.json",
          "cycle-22-log.md"):
    add(f"- `{p}` — {(ROOT / p).stat().st_size} bytes, "
        f"SHA-256 `{sha(p)}`")
add(f"- Chain: 237 → {anchor['chain_length']} entries; "
    f"cumulative `{anchor['chain_cumulative_sha256']}`; "
    f"tip record `{anchor['chain_tip_record_id']}`.")
tt = sum(1 for d in model["dependencies"]
         if d["from_kind"] == "theorem" and d["to_kind"] == "theorem")
add(f"- Counts: {len(model['theorems'])} theorems / "
    f"{len(model['proofs'])} proofs / "
    f"{len(model['formal_proofs'])} formal / "
    f"{len(model['verification_runs'])} runs / "
    f"{len(model['dependencies'])} dependencies ({tt} "
    f"theorem→theorem) / {len(model['sources'])} sources / "
    f"{len(model['contributors'])} contributors / "
    f"{len(model['concepts'])} concepts / "
    f"{len(model['pathways'])} pathways / "
    f"{len(model['guided_paths'])} guided paths.")
add("- Pre-flight: PRE-FLIGHT OK 7/7 vs Cycle 21 base "
    "(verbatim in §7).")
add()
add("| Theorem | L1 | L2 | L3 | L4 | L5 | L6 | Strength | Depth | Gate |")
add("|---|---|---|---|---|---|---|---|---|---|")
for t in model["theorems"]:
    L = el.derive_layers(model, t, comp)
    cells = [L[k]["status"] for k in ("L1", "L2", "L3", "L4", "L5", "L6")]
    add(f"| {t['id']} {t['legacy_id']} | " + " | ".join(cells) +
        f" | {el.evidence_strength(L)} | {el.layer_depth(L)}/6 | "
        f"{el.established_gate(L)[0]} |")
stats = el.collection_stats(model, comp)
add()
add(f"Established {stats['established']}/{len(model['theorems'])}; "
    f"mean depth {stats['mean_depth']:.4f}; mean strength "
    f"{stats['mean_strength']}/100. L4 absent "
    f"{len(model['theorems'])}/{len(model['theorems'])} (MN-BL-11).")
add()

add("## §1 Cycle log (in full)")
add()
fence("markdown", (ROOT / "cycle-22-log.md").read_text(encoding="utf-8"))

add("## §2 New/changed model records (exact JSON) + chain anchor")
add()
add("### Theorems MN-THM-000022..26")
fence("json", json.dumps(records(
    "theorems", [f"MN-THM-0000{i}" for i in range(22, 27)]),
    ensure_ascii=False, indent=1))
add("### Proofs MN-PRF-000039..48")
fence("json", json.dumps(records(
    "proofs", [f"MN-PRF-0000{i}" for i in range(39, 49)]),
    ensure_ascii=False, indent=1))
add("### Formal proofs MN-FML-000024..30")
fence("json", json.dumps(records(
    "formal_proofs", [f"MN-FML-0000{i}" for i in range(24, 31)]),
    ensure_ascii=False, indent=1))
add("### Verification runs MN-VRF-000025..31 (mints)")
fence("json", json.dumps(records(
    "verification_runs", [f"MN-VRF-0000{i}" for i in range(25, 32)]),
    ensure_ascii=False, indent=1))
add("### Sources MN-SRC-000059..68")
fence("json", json.dumps(records(
    "sources", [f"MN-SRC-0000{i}" for i in range(59, 69)]),
    ensure_ascii=False, indent=1))
add("### Contributors MN-CON-000023..26")
fence("json", json.dumps(records(
    "contributors", [f"MN-CON-0000{i}" for i in range(23, 27)]),
    ensure_ascii=False, indent=1))
add("### Dependencies MN-DEP-000039..52")
fence("json", json.dumps(records(
    "dependencies", [f"MN-DEP-0000{i}" for i in range(39, 53)]),
    ensure_ascii=False, indent=1))
add("### Guided paths MN-GP-000002/3 + pathways MN-PTH-000002/4")
fence("json", json.dumps(
    records("guided_paths", ["MN-GP-000002", "MN-GP-000003"]) +
    records("pathways", ["MN-PTH-000002", "MN-PTH-000004"]),
    ensure_ascii=False, indent=1))
add("### Changed existing records (prerequisites / supports / pins)")
changed = []
for tid in ("MN-THM-000007", "MN-THM-000016"):
    t = next(x for x in model["theorems"] if x["id"] == tid)
    changed.append({"id": tid, "dependents": t["dependents"],
                    "prerequisites": t["prerequisites"]})
src8 = next(s for s in model["sources"] if s["id"] == "MN-SRC-000008")
changed.append({"id": "MN-SRC-000008",
                "supports_theorems": src8["supports_theorems"]})
changed.append({"environment_verify_file_sha256":
                model["environment"]["verify_file_sha256"],
                "scope_note": model["scope_note"]})
fence("json", json.dumps(changed, ensure_ascii=False, indent=1))
add("### chain-anchor.json (in full)")
fence("json", json.dumps(anchor, ensure_ascii=False, indent=1))

add("## §3 Lean evidence")
add()
add("### VerifyClassics.lean diff vs Cycle 21")
fence("diff", diff("lean-test/leantest/Leantest/VerifyClassics.lean"))
add("### Pipeline run JSON (in full)")
fence("json", (ROOT / "lean-test/runs" / run_file).read_text(
    encoding="utf-8"))
add("### verify_pipeline.py diff (EXPECTED_DECLS + VERIFY_MAX_AXIOMS)")
fence("diff", diff("lean-test/verify_pipeline.py"))
add("### test_verify_pipeline.py diff")
fence("diff", diff("lean-test/test_verify_pipeline.py"))
add("### Pipeline stdout + direct Lean run + observed axioms")
fence("text", (ROOT / "cycle22-work/ws-b/pipeline-run-stdout.txt")
      .read_text(encoding="utf-8"))
fence("text", (ROOT / "cycle22-work/ws-b/direct-lean-run.txt")
      .read_text(encoding="utf-8"))
fence("json", (ROOT / "cycle22-work/ws-b/axioms-observed.json")
      .read_text(encoding="utf-8"))

add("## §4 Computational checks (L5)")
add()
add("### run_comp_checks.py (in full)")
fence("python", (ROOT / "model/run_comp_checks.py")
      .read_text(encoding="utf-8"))
add("### comp-checks-run.json (in full)")
fence("json", (ROOT / "model/comp-checks-run.json")
      .read_text(encoding="utf-8"))
add("### Comp-check stdout")
fence("text", (ROOT / "cycle22-work/ws-b/comp-check-stdout.txt")
      .read_text(encoding="utf-8"))

add("## §5 Code diffs vs Cycle 21 baselines")
add()
for rel in ("model/build_prototype.py", "model/test_prototype.py",
            "model/test_model.py", "model/check_committed_html.py",
            "model/evidence_layers.py", "model/graph_v2.js",
            "model/graph_wiring.js", "model/detail_v20.js",
            "model/query_engine.js", "model/cycle20.css",
            "run_all_checks.py"):
    add(f"### diff {rel}")
    fence("diff", diff(rel))
add("### model/target-queue.json (in full; no baseline file)")
fence("json", (ROOT / "model/target-queue.json")
      .read_text(encoding="utf-8"))

add("## §6 Levels 0–2 for the five new theorems")
add()
for t in model["theorems"][-5:]:
    add(f"### {t['id']} {t['title']}")
    fence("json", json.dumps(t["levels"], ensure_ascii=False,
                             indent=1))

add("## §7 Fresh verbatim outputs + break scripts + Node tests")
add()
for name, rel in (
        ("run_all_checks (PRE-FLIGHT)", "cycle22-work/pack-outputs22/run_all_checks.txt"),
        ("test_model", "cycle22-work/pack-outputs22/test_model.txt"),
        ("test_prototype", "cycle22-work/pack-outputs22/test_prototype.txt"),
        ("pipeline unit suite", "cycle22-work/pack-outputs22/pipeline_unit.txt"),
        ("Node suites", "cycle22-work/pack-outputs22/node_suites.txt"),
        ("Break-proofs output", "cycle22-work/pack-outputs22/breakproofs.txt"),
        ("WS-A bundle validation", "cycle22-work/pack-outputs22/validate_bundle.txt"),
        ("Synthetic-30 benchmark", "cycle22-work/ws-c/bench30-output.txt")):
    add(f"### {name}")
    fence("text", (ROOT / rel).read_text(encoding="utf-8"))
for rel in ("cycle22-work/breakproofs/run_breakproofs.py",
            "cycle22-work/ws-a/stage_model22.py",
            "cycle22-work/ws-a/validate_bundle.py",
            "cycle22-work/ws-b/mint_vrf22.py",
            "cycle22-work/ws-c/test_clusters.js",
            "cycle22-work/ws-c/bench30.py",
            "cycle22-work/ws-d/test_polish22_query.js"):
    add(f"### {rel} (in full)")
    fence("python" if rel.endswith(".py") else "javascript",
          (ROOT / rel).read_text(encoding="utf-8"))
add("### Admissions notes (source evidence, in full)")
fence("markdown", (ROOT / "cycle22-work/ws-a/admissions-notes.md")
      .read_text(encoding="utf-8"))
add("### Coordinator notes")
fence("markdown", (ROOT / "cycle22-work/coordinator-notes.md")
      .read_text(encoding="utf-8"))

add("--- END OF PACK ---")
text = "\n".join(out) + "\n"
(ROOT / "cycle-22-evidence-pack.md").write_text(text, encoding="utf-8")
print(f"pack {len(text.encode('utf-8'))} bytes, "
      f"SHA {hashlib.sha256(text.encode('utf-8')).hexdigest()}")
