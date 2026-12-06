#!/usr/bin/env python3
"""Cycle 22 break-proofs: mutate one thing at a time, prove the
named guard fails, restore byte-identical state.

Run AFTER the final v22 build + pre-flight:
  python3 cycle22-work/breakproofs/run_breakproofs.py

Every mutation is restored in a finally block and the restore is
SHA-verified. Exit 0 only if every break-proof behaves (guard
fails on the mutation, passes again after restore is covered by
the pre-flight run, not re-run here for speed except T18b).
"""
import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MODEL = ROOT / "model" / "mathnet-model-v1.json"
HTML = ROOT / "model" / "generated-prototype-v22.html"
QUERY = ROOT / "model" / "query_engine.js"
WIRING = ROOT / "model" / "graph_wiring.js"
GRAPH = ROOT / "model" / "graph_v2.js"

results = []


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def run(cmd):
    r = subprocess.run(cmd, cwd=str(ROOT), capture_output=True,
                       text=True)
    return r.returncode, r.stdout + r.stderr


def record(name, ok, detail):
    results.append((name, ok, detail))
    print(("PASS " if ok else "FAIL ") + name + " — " + detail)


def mutated_file(path, fn):
    """Context: apply fn(bytes)->bytes to path, restore after."""
    class Ctx:
        def __enter__(self):
            self.before = path.read_bytes()
            self.before_sha = hashlib.sha256(self.before).hexdigest()
            path.write_bytes(fn(self.before))
            return path
        def __exit__(self, *exc):
            path.write_bytes(self.before)
            assert sha(path) == self.before_sha, \
                f"restore failed for {path}"
            return False
    return Ctx()


def temp_html(mutator):
    text = HTML.read_text(encoding="utf-8")
    mutated = mutator(text)
    assert mutated != text, "html mutation did not apply"
    td = tempfile.TemporaryDirectory()
    p = Path(td.name) / "mutated.html"
    p.write_text(mutated, encoding="utf-8")
    return td, p


def proto_expect_fail(name, mutator, needle):
    td, p = temp_html(mutator)
    try:
        code, out = run([sys.executable, "model/test_prototype.py",
                         str(p), str(MODEL)])
        ok = code != 0 and needle in out
        record(name, ok,
               f"exit={code}, needle {needle!r} "
               f"{'found' if needle in out else 'MISSING'}")
    finally:
        td.cleanup()


def main():
    # 1. T18b: drop the motivates marker on Path C's Completeness
    # step -> adjacent sqrt2 -> Completeness has no edge/marker.
    def drop_motivates(raw):
        m = json.loads(raw.decode("utf-8"))
        for g in m["guided_paths"]:
            if g["id"] == "MN-GP-000003":
                for s in g["steps"]:
                    if s.get("node") == "MN-THM-000024":
                        s.pop("link", None)
        return json.dumps(m, ensure_ascii=False,
                          indent=1).encode("utf-8")
    with mutated_file(MODEL, drop_motivates):
        code, out = run([sys.executable, "model/test_model.py"])
        record("T18b motivates removal", code != 0
               and "FAIL T18b" in out, f"exit={code}")

    # 2. R22: point the core div_add_mod permalink at mathlib4.
    proto_expect_fail(
        "R22 core permalink home",
        lambda t: t.replace(
            "https://github.com/leanprover/lean4/blob/"
            "611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9/src/"
            "Init/Data/Nat/Div/Basic.lean#L241",
            "https://github.com/leanprover-community/mathlib4/"
            "blob/fc4f59e577feb1a4956671bc04ac18aaaf8cd842/"
            "Init/Data/Nat/Div/Basic.lean#L241"),
        "FAIL R22")

    # 3. R26 companion: flip one companion flag.
    proto_expect_fail(
        "R26 companion flag",
        lambda t: t.replace('"companion": true',
                            '"companion": false', 1),
        "FAIL R26")

    # 4. R26 stepper: break the end clamp.
    proto_expect_fail(
        "R26 stepper clamp",
        lambda t: t.replace(
            "if (next > count - 1) return count - 1;",
            "if (next > count - 1) return count;", 1),
        "FAIL R26")

    # 5. R26 cluster fragment: rename expandFieldsFor in HTML.
    proto_expect_fail(
        "R26 cluster expand hook",
        lambda t: t.replace("expandFieldsFor", "expandFieldsQ"),
        "FAIL R26")

    # 5b. R2 quarantine: inject the banned 8.7 reference.
    proto_expect_fail(
        "R2 quarantine Theorem 8.7",
        lambda t: t.replace("Guided paths", "Theorem 8.7", 1),
        "FAIL R2")

    # 5c. R13 paint order: rename the edge-labels-last marker.
    proto_expect_fail(
        "R13 paint order marker",
        lambda t: t.replace("/* 4. edge labels LAST",
                            "/* 4. edge labels", 1),
        "FAIL R13")

    # 6. Query plural: singular-only verb -> WS-D suite fails.
    def singular_only(raw):
        return raw.replace(b"depend(?:s)?", b"depends", 1)
    with mutated_file(QUERY, singular_only):
        code, out = run(["node",
                         "cycle22-work/ws-d/test_polish22_query.js"])
        record("WS-D plural dependents", code != 0,
               f"exit={code}")

    # 7. Enter visible: focus hits[0] blindly -> WS-D suite fails.
    def blind_enter(raw):
        return raw.replace(
            b"firstVisibleHit(hits, currentVisibleIds())",
            b"hits[0]", 1)
    with mutated_file(WIRING, blind_enter):
        code, out = run(["node",
                         "cycle22-work/ws-d/test_polish22_query.js"])
        record("WS-D Enter visible-only", code != 0,
               f"exit={code}")

    # 8. Defer spin: make drawDeferAction schedule a frame ->
    # WS-C cluster/defer suite fails.
    def defer_schedules(raw):
        return raw.replace(b"schedule: false", b"schedule: true",
                           1)
    with mutated_file(GRAPH, defer_schedules):
        code, out = run(["node",
                         "cycle22-work/ws-c/test_clusters.js"])
        record("WS-C defer no-schedule", code != 0,
               f"exit={code}")

    failed = [r for r in results if not r[1]]
    print()
    if failed:
        print(f"BREAK-PROOFS FAILED: {[r[0] for r in failed]}")
        return 1
    print(f"BREAK-PROOFS OK: {len(results)}/{len(results)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
