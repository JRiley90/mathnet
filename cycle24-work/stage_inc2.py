#!/usr/bin/env python3
"""Cycle 24 Increment 2 staging: RH deepening model edits.

Stages from the Cycle 23 base model (chain 422). Content edits only;
model/regenerate_chain.py performs the single regeneration afterwards.
Edits:
  - 2 contributors (Lowell Schoenfeld; kimihiro64)
  - 3 sources (Schoenfeld 1976; Robin1984; schoenfeld-rh-lean)
  - RH theorem: status_sources += 3, note extended; Level 1 steps 2-3
    precision edits (exact attribution of the Nov 2026 machine checks)
  - FML-000041 certification: arithmetic_consequences + 2 source URLs
Every added claim was verified against primary sources on 7 Dec 2026
(Sutherland grh/shortgrh pages, Lean FRO/Mathlib joint statement,
Robin1984 + schoenfeld-rh-lean repos opened live, Schoenfeld 1976
bibliographic record, sigma arithmetic recomputed).
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import writer_lock  # RSI-15 mechanical single-writer lock
writer_lock.acquire("stage_inc2.py")
MODEL = HERE.parent / "model" / "mathnet-model-v1.json"
m = json.loads(MODEL.read_text(encoding="utf-8"))

DATE = "2026-12-07"
REASON = ("Cycle 24 Increment 2: RH deepening — arithmetic-"
          "consequence sources (Schoenfeld 1976; Robin1984 and "
          "schoenfeld-rh-lean compositions in the Nov 2026 "
          "verification record).")


def v1():
    return [{"version": 1, "date": DATE, "by": "MN-AGT-000001",
             "reason": REASON, "changes": "Created."}]


# --- contributors -------------------------------------------------
con_ids = {c["id"] for c in m["contributors"]}
assert "MN-CON-000045" not in con_ids and "MN-CON-000046" not in con_ids
m["contributors"].append({
    "id": "MN-CON-000045",
    "name": "Lowell Schoenfeld",
    "role": ["author"],
    "affiliation": ("Analytic number theory (1920-2002); explicit "
                    "prime-counting bounds under the Riemann "
                    "hypothesis (1976)"),
    "source_url": "https://doi.org/10.2307/2005976",
    "revision_history": v1(),
})
m["contributors"].append({
    "id": "MN-CON-000046",
    "name": "kimihiro64",
    "role": ["formaliser"],
    "affiliation": ("Author of the Robin1984 Lean formalisation "
                    "(GitHub handle kimihiro64; real name not "
                    "stated in the repository)"),
    "source_url": "https://github.com/kimihiro64/Robin1984",
    "revision_history": v1(),
})

# --- sources ------------------------------------------------------
src_ids = {s["id"] for s in m["sources"]}
for n in (99, 100, 101):
    assert f"MN-SRC-000{n}" not in src_ids

m["sources"].append({
    "id": "MN-SRC-000099",
    "type": "paper",
    "title": ("Schoenfeld — Sharper bounds for the Chebyshev "
              "functions theta(x) and psi(x). II"),
    "authors": ["MN-CON-000045"],
    "publication_reference": ("L. Schoenfeld, 'Sharper bounds for "
                              "the Chebyshev functions theta(x) and "
                              "psi(x). II', Mathematics of "
                              "Computation 30 (1976), 337-360; "
                              "doi:10.2307/2005976. Theorem 10: under "
                              "RH, |psi(x) - x| < sqrt(x) log^2 x / "
                              "(8 pi) for x >= 73.2; Corollary 1: "
                              "under RH, |pi(x) - li(x)| < sqrt(x) "
                              "log x / (8 pi) for x >= 2657."),
    "source_url": "https://doi.org/10.2307/2005976",
    "date": "1976",
    "peer_reviewed": "yes",
    "source_party": "Lowell Schoenfeld (Mathematics of Computation)",
    "verified_live": ("2026-12-07 (bibliographic record + both "
                      "bounds confirmed via the schoenfeld-rh-lean "
                      "README citation of Theorem 10 (6.2), "
                      "Sutherland's shortgrh page, and the "
                      "Ramanujan Journal citation of Corollary 1)"),
    "supports_theorems": ["MN-THM-000032"],
    "source_type": "peer_reviewed_journal",
    "revision_history": v1(),
    "note": ("Classical conditional bounds: Schoenfeld proved RH "
             "implies both bounds; with RH proved (Nov 2026) they "
             "hold unconditionally. The psi-form equivalence and "
             "bound were Lean-checked in Nov 2026 "
             "(MN-SRC-000101 + MN-SRC-000083); the pi-form was "
             "not separately Lean-checked in that record."),
})
m["sources"].append({
    "id": "MN-SRC-000100",
    "type": "other",
    "title": ("Robin1984 — Lean formalisation of Robin's and "
              "Lagarias's RH equivalences (kimihiro64)"),
    "authors": ["MN-CON-000046"],
    "publication_reference": ("kimihiro64, 'Robin1984', "
                              "github.com/kimihiro64/Robin1984 "
                              "(Apache-2.0) — Lean 4 formalisation "
                              "of Robin's 1984 equivalence (RH iff "
                              "sigma(n) < e^gamma n log log n for "
                              "n > 5040), Lagarias's criterion, and "
                              "corrected ideal-Robin criteria. "
                              "Commit 5ce18bf3 (23 Nov 2026) is the "
                              "version Sutherland composed with "
                              "Alpoge's proof."),
    "source_url": "https://github.com/kimihiro64/Robin1984",
    "date": "2026-11-23",
    "peer_reviewed": "no",
    "source_party": "kimihiro64 (Robin1984 formalisation)",
    "verified_live": ("2026-12-07 (repository opened live: "
                      "headline equivalences Robin + Lagarias "
                      "confirmed in README; Sutherland's grh page "
                      "records the composition checks at commit "
                      "5ce18bf3 — builds, con-leche/con-ron "
                      "--compare, Comparator, standard axioms "
                      "only)"),
    "supports_theorems": ["MN-THM-000032"],
    "source_type": "repo",
    "revision_history": v1(),
    "note": ("Independent formalisation of the equivalences (not "
             "of RH itself). Composed with riemannHypothesis it "
             "yields robin_inequality and lagarias_inequality "
             "with no mention of zeta zeros — a zeta-free "
             "cross-check of the formal statement. The "
             "repository has since advanced past 5ce18bf3; the "
             "recorded checks concern that commit."),
})
m["sources"].append({
    "id": "MN-SRC-000101",
    "type": "other",
    "title": ("schoenfeld-rh-lean — Lean equivalence of RH with "
              "Schoenfeld's psi bound (Sutherland)"),
    "authors": ["MN-CON-000031"],
    "publication_reference": ("Andrew V. Sutherland, "
                              "'schoenfeld-rh-lean', "
                              "github.com/AndrewVSutherland/"
                              "schoenfeld-rh-lean @0e52d7b1 "
                              "(26 Nov 2026, Apache-2.0) — proves "
                              "schoenfeld_strict_bound_iff_"
                              "riemannHypothesis: (forall x >= 73.2, "
                              "|psi(x) - x| < sqrt(x) log^2 x / "
                              "(8 pi)) iff RiemannHypothesis "
                              "(Mathlib's statement). Proves the "
                              "equivalence only — neither RH nor "
                              "the bound alone."),
    "source_url": "https://github.com/AndrewVSutherland/schoenfeld-rh-lean",
    "date": "2026-11-26",
    "peer_reviewed": "no",
    "source_party": "Andrew Sutherland (schoenfeld-rh-lean)",
    "verified_live": ("2026-12-07 (repository opened live at "
                      "commit 0e52d7b1: Challenge.lean statement, "
                      "Theorem 10 (6.2) citation, standard axioms "
                      "only; Sutherland's shortgrh page records "
                      "lake comparator --paranoid PASS for the "
                      "equivalence and for the bound derived from "
                      "Sernau's compact edition)"),
    "supports_theorems": ["MN-THM-000032"],
    "source_type": "repo",
    "revision_history": v1(),
    "note": ("Written by AI agents at Sutherland's request; the "
             "repository states none of the Lean code has been "
             "reviewed line by line by a human — machine-checked "
             "only, like the RH proof itself. Vendors "
             "PrimeNumberTheoremAnd modules (Apache-2.0)."),
})

# --- RH theorem ---------------------------------------------------
t = [x for x in m["theorems"] if x["id"] == "MN-THM-000032"][0]
for sid in ("MN-SRC-000099", "MN-SRC-000100", "MN-SRC-000101"):
    assert sid not in t["status_sources"]
    t["status_sources"].append(sid)
t["status_sources_note"] += (
    " Arithmetic consequences cross-check the statement from "
    "outside the zeta definition: composing the proved "
    "riemannHypothesis with the independent Robin1984 "
    "formalisation (MN-SRC-000100) yields robin_inequality and "
    "lagarias_inequality, and Schoenfeld's psi bound "
    "(MN-SRC-000099) was Lean-checked as an equivalence "
    "(MN-SRC-000101) and derived from Sernau's compact edition "
    "in Nov 2026 (MN-SRC-000083).")

lv1 = t["levels"]["1"]["steps"]
assert lv1[1]["title"] == "The prime-counting face"
lv1[1]["body"] = (
    "RH is equivalent to square-root control of "
    "ψ(x) = Σ_{n≤x} Λ(n) (Λ weights prime powers by log p): "
    "Schoenfeld's explicit form (1976, Theorem 10) is "
    "|ψ(x) − x| < √x·log²x/(8π) for all x ≥ 73.2. In Nov 2026 "
    "the equivalence was proved in Lean "
    "(schoenfeld_strict_bound_iff_riemannHypothesis) and the "
    "bound itself derived from the compact edition of the RH "
    "proof — both accepted by lake comparator --paranoid "
    "(standard axioms only). Schoenfeld also proved the "
    "prime-counting form |π(x) − li(x)| < √x·log x/(8π) for "
    "x ≥ 2657 under RH; that form was not separately "
    "Lean-checked in the Nov 2026 record.")
assert lv1[2]["title"] == "Robin's inequality: a checkable face"
lv1[2]["body"] += (
    " In Nov 2026 robin_inequality was also derived in Lean: "
    "the proved riemannHypothesis composed with the "
    "independent Robin1984 formalisation of Robin's "
    "equivalence, checked with standard axioms only.")

# --- FML-000041 certification ------------------------------------
f = [x for x in m["formal_proofs"] if x["id"] == "MN-FML-000041"][0]
cert = f["certification"]
cert["arithmetic_consequences"] = [
    ("robin_inequality (forall n > 5040, sigma(n) < "
     "e^gamma n log log n) and lagarias_inequality "
     "(forall n >= 1, sigma(n) <= H_n + e^{H_n} log H_n): "
     "derived by composing riemannHypothesis with the "
     "independent Robin1984 formalisation (commit 5ce18bf3); "
     "statements mention no zeta or L-function zeros; "
     "con-leche/con-ron --compare and nanoda accept; standard "
     "axioms only (Sutherland grh page, 24 Nov 2026). The "
     "composition still relies on Mathlib's arithmetic "
     "definitions (sigma, eulerMascheroniConstant, exp, log)."),
    ("cyclotomic_corrected_ideal_robin: derived from "
     "LFunction_eq_zero_re (GRH for Dirichlet L-functions) "
     "through Robin1984's dirichletGRH_iff_"
     "cyclotomicCorrectedIdealRobin (Sutherland grh page)."),
    ("schoenfeld_strict_bound (forall x >= 73.2, "
     "|psi(x) - x| < sqrt(x) log^2 x / (8 pi)): equivalence "
     "schoenfeld_strict_bound_iff_riemannHypothesis proved "
     "in schoenfeld-rh-lean (@0e52d7b1); bound derived from "
     "Sernau's compact edition; lake comparator --paranoid "
     "PASS for both (Sutherland shortgrh page, 26 Nov 2026)."),
]
for u in ("https://github.com/kimihiro64/Robin1984",
          "https://github.com/AndrewVSutherland/schoenfeld-rh-lean"):
    assert u not in cert["source_urls"]
    cert["source_urls"].append(u)

MODEL.write_text(json.dumps(m, indent=1, ensure_ascii=False) + "\n",
                 encoding="utf-8")
print("staged: +2 contributors, +3 sources, RH status_sources "
      f"now {len(t['status_sources'])}, FML cert consequences "
      f"{len(cert['arithmetic_consequences'])}")
