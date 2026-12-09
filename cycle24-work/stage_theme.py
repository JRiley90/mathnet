#!/usr/bin/env python3
"""Cycle 24 Theme Increment stage (disk only).

Theme is paint-only: the model and the layout cache must be
byte-identical to the Increment 4 base. This stage asserts
both invariants (model SHA vs base-model-cycle24inc4.json;
layout projection SHA + verify_geometry hard == 0 on both
layouts, reusing the audited cache — no solver re-run),
asserts the Observatory markers are present in the sources,
then runs build_prototype.py to emit v28 (the generator
runs the full generated-HTML suite on its temp output and
ships only on PASS). No chain regeneration: no model
record changes, so the revision chain is untouched.
"""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "model"))
import graph_layout as gl  # noqa: E402


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def main():
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import writer_lock  # RSI-15 mechanical single-writer lock
    writer_lock.acquire("stage_theme.py")
    model_path = ROOT / "model" / "mathnet-model-v1.json"
    base_path = ROOT / "cycle24-work" / "base-model-cycle24inc4.json"
    assert sha(model_path) == sha(base_path), (
        "model changed during Theme Increment — paint-only "
        "contract broken")
    print(f"model unchanged: {sha(model_path)[:12]}…")
    m = json.loads(model_path.read_text(encoding="utf-8"))
    cache = json.loads(
        (ROOT / "model" / "layout-cache.json").read_text(
            encoding="utf-8"))
    proj = {
        "theorems": [[t["id"], t.get("legacy_id"),
                      t["title"], t["field"]]
                     for t in m["theorems"]],
        "concepts": [[c["id"], c["label"], c["sub"]]
                     for c in m["concepts"]],
        "dependencies": [[d["id"], d["from_id"], d["to_id"],
                          d["from_kind"], d["to_kind"]]
                         for d in m["dependencies"]],
    }
    proj_sha = hashlib.sha256(json.dumps(
        proj, sort_keys=True,
        ensure_ascii=False).encode()).hexdigest()
    assert cache.get("model_sha256") == proj_sha, (
        "layout projection changed — cache reuse unsafe")
    labels = gl.resolve_labels(m, None)
    for which in ("desktop", "narrow"):
        rep = gl.verify_geometry(cache["layout"][which], labels)
        assert rep["hard"] == 0, (which, rep)
        print(f"layout cache reuse ({which}): hard=0 {rep['counts']}")
    markers = {
        "model/cycle20.css": ["#030807", "#38E8F0",
                              "prefers-reduced-motion:reduce",
                              ".ev-pip.lean", ".wow-chip",
                              ".graph-stage.graph-moving",
                              "scroll-margin-top:104px"],
        "model/graph_v2.js": ["CANVAS_THEME", "RAIN_SYMBOLS",
                              "evidenceArcSegments",
                              "atmoShouldRun", "paintStep0",
                              "getHaloStamp", "scrollIntent",
                              "setMoveMode"],
        "model/prefs_v28.js": ["mathnet_prefs_v1",
                               "sanitizePrefs"],
        "model/detail_v20.js": ["evPipsHTML", "math-statement"],
        "model/boot_v28.js": ["MATHNET_BOOT", "boot-banner",
                              "MATHNET_BOOT.register(\"data\""],
        "model/build_prototype.py": ["THEME-WOW-STRIP",
                                     "C24-LAYER-META-EARLY",
                                     "C24F2-ANCHOR-ROUTER",
                                     "C24F2-SHOWVIEW-KICK",
                                     "generated-prototype-v28.html"],
    }
    for rel, frags in markers.items():
        text = (ROOT / rel).read_text(encoding="utf-8")
        for frag in frags:
            assert frag in text, f"{rel}: marker {frag!r} absent"
    print("theme markers present in all sources")
    proc = subprocess.run(
        [sys.executable, str(ROOT / "model" / "build_prototype.py")],
        cwd=str(ROOT))
    assert proc.returncode == 0, "build_prototype failed"
    out = ROOT / "model" / "generated-prototype-v28.html"
    print(f"v28: {out.stat().st_size} bytes SHA-256 {sha(out)}")


if __name__ == "__main__":
    main()
