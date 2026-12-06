#!/usr/bin/env python3
"""MATHNET Cycle 22 WS-C: 30-theorem synthetic geometry benchmark
(MN-BL-19).

Builds a synthetic 30-theorem model by deep-copying the real
model and adding synthetic clone theorems (distinct legacy_ids,
titles and fields spread across the existing FIELD_ORDER fields,
plus synthetic dependency edges), then runs the real layout
engine (model/graph_layout.py compute_layout + verify_geometry —
metrics are reused, never reimplemented) on desktop + narrow.

Base shape: if the Cycle 22 model with 26 theorems is present,
the benchmark is 26 real + 4 synthetic; otherwise it is the
current real count + enough synthetics to reach 30 (21 + 9 at
first run) and says so plainly. The unmodified real model is
benchmarked too, as the baseline.

Asserts hard violations (a)-(e) == 0 on both layouts for the
synthetic 30 (and reports the real baseline the same way).
Crossings (f) are recorded honestly with no assert.

Outputs bench30-output.txt (verbatim numbers) and
synth30-model.json (the exact synthetic model benchmarked).
Run: python3 cycle22-work/ws-c/bench30.py
"""
import copy
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "model"))
import graph_layout as gl  # noqa: E402

MODEL_PATH = os.path.join(ROOT, "model", "mathnet-model-v1.json")
OUT_PATH = os.path.join(HERE, "bench30-output.txt")
SYNTH_PATH = os.path.join(HERE, "synth30-model.json")
TARGET = 30

# Synthetic candidates in pick order. Titles are plausible
# theorem names (several are the Cycle 22 Path B/C admissions);
# any whose legacy_id or title already exists in the real model
# is skipped, so a landed 26-theorem model still gets 4 fresh
# synthetics. prereq entries are legacy_ids (real or synthetic);
# a prereq naming a synthetic that was not picked is dropped.
CATALOGUE = [
    {"legacy_id": "division-algorithm", "title": "Division Algorithm",
     "field": "Number theory", "prereq": ["bezout"],
     "concepts": ["c-div"]},
    {"legacy_id": "well-ordering", "title": "Well-Ordering Principle",
     "field": "Set theory & logic", "prereq": [],
     "concepts": ["c-induct", "c-contra"]},
    {"legacy_id": "peano", "title": "Peano Axioms",
     "field": "Set theory & logic", "prereq": ["well-ordering"],
     "concepts": ["c-induct"]},
    {"legacy_id": "completeness-reals",
     "title": "Completeness of the Reals", "field": "Analysis",
     "prereq": [], "concepts": ["c-cont"]},
    {"legacy_id": "archimedean", "title": "Archimedean Property",
     "field": "Analysis", "prereq": ["completeness-reals"],
     "concepts": ["c-cont"]},
    {"legacy_id": "bolzano-weierstrass",
     "title": "Bolzano–Weierstrass Theorem", "field": "Analysis",
     "prereq": ["ivt", "completeness-reals", "archimedean"],
     "concepts": ["c-cont"]},
    {"legacy_id": "rank-nullity", "title": "Rank–Nullity Theorem",
     "field": "Algebra & series", "prereq": [],
     "concepts": ["c-inner"]},
    {"legacy_id": "ramsey", "title": "Ramsey's Theorem (Finite)",
     "field": "Combinatorics", "prereq": ["pigeonhole"],
     "concepts": ["c-contra"]},
    {"legacy_id": "ptolemy", "title": "Ptolemy's Theorem",
     "field": "Geometry", "prereq": ["pythagoras"],
     "concepts": ["c-right"]},
    {"legacy_id": "fundamental-algebra",
     "title": "Fundamental Theorem of Algebra",
     "field": "Algebra & series", "prereq": ["rational-root"],
     "concepts": ["c-cont"]},
    {"legacy_id": "dirichlet-approx",
     "title": "Dirichlet Approximation Theorem",
     "field": "Number theory", "prereq": ["pigeonhole"],
     "concepts": ["c-div"]},
    {"legacy_id": "stone-weierstrass",
     "title": "Stone–Weierstrass Approximation Theorem",
     "field": "Analysis", "prereq": ["bolzano-weierstrass"],
     "concepts": ["c-cont", "c-inner"]},
]


def next_seq(ids, prefix):
    n = 0
    for i in ids:
        if i.startswith(prefix):
            try:
                n = max(n, int(i[len(prefix):]))
            except ValueError:
                pass
    return n + 1


def build_synthetic(real):
    """Return (model30, picked_catalogue_entries, base_count)."""
    model = copy.deepcopy(real)
    base = len(model["theorems"])
    needed = TARGET - base
    if needed <= 0:
        return model, [], base
    real_legacies = {t["legacy_id"] for t in model["theorems"]}
    real_titles = {t["title"].split(" — ")[0].strip().lower()
                   for t in model["theorems"]}
    picked = []
    for cand in CATALOGUE:
        if len(picked) >= needed:
            break
        if cand["legacy_id"] in real_legacies:
            continue
        if cand["title"].strip().lower() in real_titles:
            continue
        picked.append(cand)
    if len(picked) < needed:
        raise SystemExit(
            f"catalogue exhausted: need {needed} synthetics, "
            f"only {len(picked)} non-colliding candidates")
    legacy_to_mn = {t["legacy_id"]: t["id"] for t in model["theorems"]}
    thm_seq = next_seq([t["id"] for t in model["theorems"]], "MN-THM-")
    dep_seq = next_seq([d["id"] for d in model["dependencies"]],
                       "MN-DEP-")
    picked_legacies = {c["legacy_id"] for c in picked}
    for cand in picked:
        legacy_to_mn[cand["legacy_id"]] = f"MN-THM-{thm_seq:06d}"
        thm_seq += 1
    template_thm = model["theorems"][0]
    template_dep = model["dependencies"][0]
    concept_ids = {c["id"] for c in model["concepts"]}
    new_theorems = []
    for cand in picked:
        t = copy.deepcopy(template_thm)
        t["id"] = legacy_to_mn[cand["legacy_id"]]
        t["legacy_id"] = cand["legacy_id"]
        t["title"] = cand["title"]
        t["field"] = cand["field"]
        prereqs = []
        for p in cand["prereq"]:
            if p in legacy_to_mn and (
                    p in real_legacies or p in picked_legacies):
                prereqs.append(legacy_to_mn[p])
        t["prerequisites"] = prereqs
        t["dependents"] = []
        t["revision_history"] = [{
            "version": 1, "date": "2026-12-06", "by": "WS-C bench30",
            "reason": "Synthetic benchmark clone (Cycle 22 WS-C "
                      "bench30) — NOT a model admission.",
            "changes": "Created for geometry benchmark only."}]
        new_theorems.append(t)
        for p in prereqs:
            d = copy.deepcopy(template_dep)
            d["id"] = f"MN-DEP-{dep_seq:06d}"; dep_seq += 1
            d["from_id"] = t["id"]; d["from_kind"] = "theorem"
            d["to_id"] = p; d["to_kind"] = "theorem"
            d["relationship"] = "depends_on"
            d["notes"] = ("Synthetic benchmark edge (Cycle 22 WS-C "
                          "bench30) — not a model admission.")
            model["dependencies"].append(d)
        for c in cand["concepts"]:
            if c not in concept_ids:
                continue
            d = copy.deepcopy(template_dep)
            d["id"] = f"MN-DEP-{dep_seq:06d}"; dep_seq += 1
            d["from_id"] = t["id"]; d["from_kind"] = "theorem"
            d["to_id"] = c; d["to_kind"] = "concept"
            d["relationship"] = "uses_definition"
            d["notes"] = ("Synthetic benchmark edge (Cycle 22 WS-C "
                          "bench30) — not a model admission.")
            model["dependencies"].append(d)
    model["theorems"].extend(new_theorems)
    # Keep dependents lists consistent with prerequisites.
    by_id = {t["id"]: t for t in model["theorems"]}
    for t in new_theorems:
        for p in t["prerequisites"]:
            if p in by_id and t["id"] not in by_id[p]["dependents"]:
                by_id[p]["dependents"].append(t["id"])
    return model, picked, base


def title_px(layout, which):
    """Rendered title size. Desktop: at the real ~804px stage
    width (graph_layout header). Narrow: at a 390px viewport,
    where the stage display width is 348px (header: narrow
    titles render 18*348/560 at a 390px viewport)."""
    font = layout["fonts"]["title"]
    if which == "desktop":
        return font * 804.0 / layout["w"], "804px stage"
    return font * 348.0 / layout["w"], "348px stage at 390px viewport"


def run_bench(model, label, lines):
    labels = gl.resolve_labels(model, None)
    depths = gl.compute_depths(model)
    t0 = time.time()
    layout = gl.compute_layout(model)
    secs = time.time() - t0
    lines.append(f"--- {label} ---")
    lines.append(f"theorems={len(model['theorems'])} "
                 f"concepts={len(model['concepts'])} "
                 f"dependencies={len(model['dependencies'])} "
                 f"layout_seconds={secs:.2f}")
    ok = True
    for which in ("desktop", "narrow"):
        lay = layout[which]
        rep = gl.verify_geometry(lay, labels)
        counts = rep["counts"]
        ae = (counts["a_outside"] + counts["b_overlap"] +
              counts["c_core"] + counts["d_edge_label"] +
              counts["e_edge_overlap"])
        px, basis = title_px(lay, which)
        lines.append(
            f"{which}: stage={lay['w']}x{lay['h']} "
            f"nodes={len(lay['nodes'])} edges={len(lay['edges'])} "
            f"fonts={lay['fonts']}")
        lines.append(
            f"{which}: (a) outside={counts['a_outside']} "
            f"(b) overlap={counts['b_overlap']} "
            f"(c) core={counts['c_core']} "
            f"(d) edge_label={counts['d_edge_label']} "
            f"(e) edge_overlap={counts['e_edge_overlap']} "
            f"(f) curve_crossings={counts['f_curve_crossings']}")
        lines.append(
            f"{which}: hard_total={rep['hard']} "
            f"hard_a_to_e={ae} soft={rep['soft']}")
        lines.append(
            f"{which}: title_px={px:.2f} ({basis}, "
            f"font {lay['fonts']['title']} * display / {lay['w']})")
        if ae != 0:
            ok = False
            lines.append(f"{which}: ASSERT FAIL (a)-(e) != 0; worst:")
            for k, v in rep["worst"].items():
                if v:
                    lines.append(f"  {k}: {v}")
        else:
            lines.append(f"{which}: ASSERT PASS (a)-(e) == 0; "
                         f"(f) recorded = "
                         f"{counts['f_curve_crossings']}")
    return ok, layout, depths


def main():
    with open(MODEL_PATH, encoding="utf-8") as fh:
        real = json.load(fh)
    lines = []
    lines.append("MATHNET Cycle 22 WS-C bench30 — 30-theorem "
                 "synthetic geometry benchmark (MN-BL-19)")
    lines.append(f"model: {MODEL_PATH}")
    lines.append(f"real theorems at run time: {len(real['theorems'])}")
    synth, picked, base = build_synthetic(real)
    if base == 26:
        lines.append("base shape: 26 real (Cycle 22 model present) "
                     "+ 4 synthetic")
    else:
        lines.append(f"base shape: {base} real + {len(picked)} "
                     f"synthetic (Cycle 22 26-theorem model NOT "
                     f"present at run time)")
    lines.append("synthetic theorems added:")
    for c in picked:
        lines.append(f"  {c['legacy_id']}: {c['title']!r} "
                     f"field={c['field']!r} prereq={c['prereq']} "
                     f"concepts={c['concepts']}")
    fields = {}
    for t in synth["theorems"]:
        fields[t["field"]] = fields.get(t["field"], 0) + 1
    lines.append(f"synthetic-30 field distribution: {fields}")
    with open(SYNTH_PATH, "w", encoding="utf-8") as fh:
        json.dump(synth, fh, ensure_ascii=False, indent=1)
    lines.append(f"synthetic model written: {SYNTH_PATH}")

    ok_real, _, _ = run_bench(real, f"REAL baseline "
                              f"({len(real['theorems'])} theorems)",
                              lines)
    ok_synth, layout30, depths30 = run_bench(
        synth, f"SYNTHETIC {TARGET} ({base} real + {len(picked)} "
               f"synthetic)", lines)
    lines.append("synthetic-30 foundational depths (synthetics):")
    for c in picked:
        lines.append(f"  {c['legacy_id']}: depth="
                     f"{depths30.get(c['legacy_id'])}")
    lines.append(f"RESULT: real_a_to_e_pass={ok_real} "
                 f"synthetic30_a_to_e_pass={ok_synth}")
    text = "\n".join(lines) + "\n"
    with open(OUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(text)
    sys.stdout.write(text)
    return 0 if (ok_synth and ok_real) else 1


if __name__ == "__main__":
    raise SystemExit(main())
