#!/usr/bin/env python3
"""Build cycle-21-evidence-pack.md (full slim-pack standard)."""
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
    base = (ROOT / "cycle21-work/c20b-baseline" /
            (base_name or Path(rel).name)).read_text(
                encoding="utf-8").splitlines(True)
    d = "".join(difflib.unified_diff(
        base, cur, fromfile=f"a/{rel} (Cycle 20b)",
        tofile=f"b/{rel} (Cycle 21)"))
    return d or "(no diff)"


add("# MATHNET — Cycle 21 Evidence Pack")
add()
add("Cycle 21: Part A live-test fix bundle (9 fixes) + Wave 3 "
    "admissions (21 theorems). Disk-only build; nothing uploaded "
    "or deployed yet. This pack is the full evidence for the "
    "Gemini verdict turn.")
add()
add("## §0 Pins and six-layer table")
add()
for p in ("model/generated-prototype-v21.html",
          "model/mathnet-model-v1.json", "model/chain-anchor.json",
          "lean-test/leantest/Leantest/VerifyClassics.lean",
          "lean-test/runs/run-20261206T192103696706Z.json",
          "model/run_comp_checks.py", "model/comp-checks-run.json",
          "cycle-21-log.md"):
    add(f"- `{p}` — {(ROOT / p).stat().st_size} bytes, "
        f"SHA-256 `{sha(p)}`")
add(f"- Chain: 178 → {anchor['chain_length']} entries; "
    f"cumulative `{anchor['chain_cumulative_sha256']}`; "
    f"tip record `{anchor['chain_tip_record_id']}`.")
add("- Counts: 21 theorems / 38 proofs / 23 formal / 24 runs / "
    "38 dependencies (12 theorem→theorem) / 58 sources / 22 "
    "contributors / 7 concepts / 4 pathways / 1 guided path.")
add("- Pre-flight: PRE-FLIGHT OK 7/7 vs Cycle 20b base "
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
add(f"Established {stats['established']}/21; mean depth "
    f"{stats['mean_depth']:.4f} → displayed 5.0 of 6; mean "
    f"strength {stats['mean_strength']}/100. L4 absent 21/21 "
    "(MN-BL-11).")
add()

add("## §1 Cycle log (in full)")
add()
fence("markdown", (ROOT / "cycle-21-log.md").read_text(encoding="utf-8"))

add("## §2 New/changed model records (exact JSON) + chain anchor")
add()


def records(coll, ids):
    by = {r["id"]: r for r in model[coll]}
    return [by[i] for i in ids]


add("### Theorems MN-THM-000017..21")
fence("json", json.dumps(records(
    "theorems", [f"MN-THM-0000{i}" for i in range(17, 22)]),
    ensure_ascii=False, indent=1))
add("### Proofs MN-PRF-000029..38")
fence("json", json.dumps(records(
    "proofs", [f"MN-PRF-0000{i}" for i in range(29, 39)]),
    ensure_ascii=False, indent=1))
add("### Formal proofs MN-FML-000018..23")
fence("json", json.dumps(records(
    "formal_proofs", [f"MN-FML-0000{i}" for i in range(18, 24)]),
    ensure_ascii=False, indent=1))
add("### Verification runs MN-VRF-000019..24 (mints)")
fence("json", json.dumps(records(
    "verification_runs", [f"MN-VRF-0000{i}" for i in range(19, 25)]),
    ensure_ascii=False, indent=1))
add("### Sources MN-SRC-000047..58")
fence("json", json.dumps(records(
    "sources", [f"MN-SRC-0000{i}" for i in range(47, 59)]),
    ensure_ascii=False, indent=1))
add("### Contributors MN-CON-000017..22")
fence("json", json.dumps(records(
    "contributors", [f"MN-CON-0000{i}" for i in range(17, 23)]),
    ensure_ascii=False, indent=1))
add("### Dependencies MN-DEP-000026..38")
fence("json", json.dumps(records(
    "dependencies", [f"MN-DEP-0000{i}" for i in range(26, 39)]),
    ensure_ascii=False, indent=1))
add("### Concept c-inner + pathways MN-PTH-000003/4 (updated)")
fence("json", json.dumps(records("concepts", ["c-inner"]) +
                         records("pathways",
                                 ["MN-PTH-000003", "MN-PTH-000004"]),
                         ensure_ascii=False, indent=1))
add("### Changed existing records (dependents / supports / pins)")
changed = []
for tid in ("MN-THM-000006", "MN-THM-000007", "MN-THM-000008"):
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
add("### VerifyClassics.lean diff vs Cycle 20b")
fence("diff", diff("lean-test/leantest/Leantest/VerifyClassics.lean"))
add("### Pipeline run JSON (in full)")
fence("json", (ROOT / "lean-test/runs/"
               "run-20261206T192103696706Z.json").read_text(
                   encoding="utf-8"))
add("### verify_pipeline.py diff (EXPECTED_DECLS + VERIFY_MAX_AXIOMS)")
fence("diff", diff("lean-test/verify_pipeline.py"))
add("### test_verify_pipeline.py diff (tight-bound + creep tests)")
fence("diff", diff("lean-test/test_verify_pipeline.py"))
add("### Pipeline stdout + direct Lean run")
fence("text", (ROOT / "cycle21-work/ws-b/pipeline-run-stdout.txt")
      .read_text(encoding="utf-8"))
fence("text", (ROOT / "cycle21-work/ws-b/direct-lean-run.txt")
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
fence("text", (ROOT / "cycle21-work/ws-b/comp-check-stdout.txt")
      .read_text(encoding="utf-8"))

add("## §5 Code diffs vs Cycle 20b baselines")
add()
for rel in ("model/build_prototype.py", "model/test_prototype.py",
            "model/test_model.py", "model/check_committed_html.py",
            "model/evidence_layers.py", "model/graph_v2.js",
            "model/graph_wiring.js", "model/detail_v20.js",
            "model/query_engine.js", "model/cycle20.css",
            "model/target-queue.json", "run_all_checks.py"):
    add(f"### diff {rel}")
    fence("diff", diff(rel))

add("## §6 Levels 0–2 for the five new theorems")
add()
for t in model["theorems"][-5:]:
    add(f"### {t['id']} {t['title']}")
    fence("json", json.dumps(t["levels"], ensure_ascii=False,
                             indent=1))

add("## §7 Fresh verbatim outputs + break scripts")
add()
for name, rel in (
        ("run_all_checks (PRE-FLIGHT)", "cycle21-work/pack-outputs21/run_all_checks.txt"),
        ("test_model", "cycle21-work/pack-outputs21/test_model.txt"),
        ("test_prototype", "cycle21-work/pack-outputs21/test_prototype.txt"),
        ("pipeline unit suite", "cycle21-work/pack-outputs21/pipeline_unit.txt"),
        ("Node suites", "cycle21-work/pack-outputs21/node_suites.txt"),
        ("Part A break-proofs output", "cycle21-work/pack-outputs21/break_partA.txt"),
        ("Coordinator break-proofs output", "cycle21-work/pack-outputs21/break_coordinator21.txt"),
        ("WS-B bundle validation", "cycle21-work/ws-b/validate-output.txt")):
    add(f"### {name}")
    fence("text", (ROOT / rel).read_text(encoding="utf-8"))
for rel in ("cycle21-work/ws-a/break_partA.py",
            "cycle21-work/break_coordinator21.py",
            "cycle21-work/ws-a/test_partA_query.js",
            "cycle21-work/ws-a/test_partA_graph.js",
            "cycle21-work/ws-b/stage_model21.py",
            "cycle21-work/ws-b/validate_bundle.py"):
    add(f"### {rel} (in full)")
    fence("python" if rel.endswith(".py") else "javascript",
          (ROOT / rel).read_text(encoding="utf-8"))
add("### Admissions notes (source evidence, in full)")
fence("markdown", (ROOT / "cycle21-work/ws-b/admissions-notes.md")
      .read_text(encoding="utf-8"))

add("--- END OF PACK ---")
text = "\n".join(out) + "\n"
(ROOT / "cycle-21-evidence-pack.md").write_text(text, encoding="utf-8")
print(f"pack {len(text.encode('utf-8'))} bytes, "
      f"SHA {hashlib.sha256(text.encode('utf-8')).hexdigest()}")
