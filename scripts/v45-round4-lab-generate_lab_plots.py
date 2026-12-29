#!/usr/bin/env python3
"""MATHNET v45 Round4: surgical repair of the Round3 exact-value Lab plots
RL-106..RL-123 (Theorems 3.102..3.119), per Gemini Round3 blockers.

Fixes vs Round3: (1) RL-112 Fig.117 rescaled (ymax 3.4 -> 6.6) so every
polyline vertex lies inside the plot area (Round3 had 10 vertices above
PY0=56, min y=-20.32, outside the viewBox); (2) astral-plane glyphs in
RL-123 statement (U+1D49F/U+1D54F/U+1D4AB, mojibake as eth+C1 under
cp1252) replaced by D/X/P; (3) _meta sanitised (no document ID, internal
filenames or hashes) and svg_encoding refreshed to the ASCII exact-plot
truth; (4) marker/reference labels carry a white paint-order halo so
curves no longer strike through label text at 390px phone width
(rendered-pixel audit, renders/). Every curve/point is computed from the
formula/bound stated in the theorem (see SPECS; formula text is drawn
in-plot). ASCII-only SVG (no numeric character references), XML-valid,
340x200 viewBox. Non-figure fields of the Round3 file are preserved
byte-identical except _meta and the RL-123 glyph replacements (validator
masked-serialisation proof).

Deterministic: no randomness, no timestamps; rerunning reproduces byte-identical
outputs (validator checks this).
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "..", "v45-round3", "lab",
                   "lab-3102-3119-round3.json")
OUT_JSON = os.path.join(HERE, "lab-3102-3119-round4.json")

# Astral-plane glyphs that mojibake (eth + C1 controls) under cp1252.
GLYPH_FIX = {"\U0001d49f": "D", "\U0001d54f": "X", "\U0001d4ab": "P"}
GLYPH_COUNTS = {"\U0001d49f": 2, "\U0001d54f": 13, "\U0001d4ab": 6}

META_FIX = {
    "source_snapshot": (
        "Author's paper 'From Grokking to Geometry', sections 3.102-3.119, "
        "Figures 111-128, snapshot 25 Dec 2026. Theorem 3.120 is not "
        "included; RL-124 is reserved, not drafted."),
    "exclusions": (
        "Theorems with proof only; no measured-only sections, no "
        "quarantined material. Independent exact-file audit owed before "
        "live admission."),
    "svg_encoding": (
        "ASCII-only exact-value SVG plots, 340x200 viewBox, no numeric "
        "character references; every curve computed from the stated "
        "formula/bound, caption 'Exact plot; not measured data'."),
}
SVG_DIR = os.path.join(HERE, "svg")

# Plot geometry (340 wide): axes box, title/formula above, labels below.
PX0, PX1, PY0, PY1 = 46.0, 324.0, 56.0, 146.0  # left, right, top, bottom


def fmt(v):
    """Exact-value label format: 4dp, trailing zeros trimmed (0.05, 1.5708)."""
    s = f"{v:.4f}"
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def h2(p):
    """Binary entropy in bits."""
    if p <= 0.0 or p >= 1.0:
        return 0.0
    return -p * math.log2(p) - (1 - p) * math.log2(1 - p)


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


# ---------------------------------------------------------------------------
# SPECS: one per theorem. Series functions are the stated formula/bound.
# markers: (series_name, x, label_template, dx_px, dy_px, anchor)
#   label_template may use {x} and {y} (fmt of the computed values).
# hlines/vlines: (value, label, label_pos) drawn dashed.
# ---------------------------------------------------------------------------
SPECS = [
 dict(id="RL-106", fig=111, thm="3.102", title="Noise amplification floor",
      formula="err = kappa*delta/||A||, delta/||A|| = 0.01",
      xlabel="kappa = sigma_max/sigma_min", ylabel="err",
      xmin=1, xmax=10, ymin=0, ymax=0.11,
      xticks=[1, 2, 5, 10], yticks=[0, 0.05, 0.10],
      series=[("err", lambda k: 0.01 * k, "solid")],
      markers=[("err", 1, "kappa=1, err={y}", 4, -6, "start"),
               ("err", 5, "kappa=5, err={y}", 0, -7, "middle"),
               ("err", 10, "kappa=10, err={y}", -2, -7, "end")],
      alt="Exact plot of minimax error kappa times 0.01 for kappa 1 to 10; "
          "labelled err 0.01 at kappa 1, 0.05 at kappa 5, 0.1 at kappa 10."),
 dict(id="RL-107", fig=112, thm="3.103", title="Aliases give identical samples",
      formula="x(t)=cos(2 pi f t), dt=0.5, f=0.5 and alias f=2.5",
      xlabel="t", ylabel="x(t)",
      xmin=0, xmax=2, ymin=-1.15, ymax=1.3,
      xticks=[0, 0.5, 1, 1.5, 2], yticks=[-1, 0, 1],
      series=[("base", lambda t: math.cos(2 * math.pi * 0.5 * t), "solid"),
              ("alias", lambda t: math.cos(2 * math.pi * 2.5 * t), "dash")],
      markers=[("base", 0, "samples 1,0,-1,0,1 both", 6, -8, "start"),
               ("base", 1, "(1,-1)", -6, -6, "end"),
               ("base", 2, "(2,1)", -2, -8, "end")],
      note="detector error floor = 1/2",
      alt="Exact plot of cos(pi t) and its alias cos(5 pi t) with sampling interval 0.5; "
          "both sample 1, 0, -1, 0, 1 at t 0, 0.5, 1, 1.5, 2; detector error floor 1/2."),
 dict(id="RL-108", fig=113, thm="3.104", title="Forecast floor, log horizon",
      formula="err = rho^T*delta, rho=1.5, delta=0.01, tol eps=0.1",
      xlabel="horizon T", ylabel="err",
      xmin=0, xmax=10, ymin=0, ymax=0.62,
      xticks=[0, 2, 4, 6, 8, 10], yticks=[0, 0.1, 0.3, 0.6],
      series=[("err", lambda T: 0.01 * 1.5 ** T, "solid")],
      hlines=[(0.1, "eps=0.1", "left")],
      markers=[("err", 0, "T=0, err={y}", 5, -6, "start"),
               ("err", 5, "T=5, err={y}", -4, -8, "end"),
               ("err", 6, "T=6, err={y}", 5, 4, "start")],
      note="T_max = floor(ln(eps/delta)/ln rho) = 5",
      alt="Exact plot of forecast error 0.01 times 1.5 to the T against horizon T, "
          "crossing tolerance 0.1 between T 5 (err 0.0759) and T 6 (err 0.1139); "
          "logarithmic horizon floor is 5."),
 dict(id="RL-109", fig=114, thm="3.105", title="Correlation caps sample size",
      formula="v_N/sigma^2 = rho + (1-rho)/N",
      xlabel="N", ylabel="v_N/sigma^2",
      xmin=1, xmax=20, ymin=0, ymax=1.05,
      xticks=[1, 5, 10, 15, 20], yticks=[0, 0.5, 1],
      series=[("rho0", lambda N: 0.0 + 1.0 / N, "solid"),
              ("rho01", lambda N: 0.1 + 0.9 / N, "dash"),
              ("rho05", lambda N: 0.5 + 0.5 / N, "dot")],
      int_x=True,
      markers=[("rho05", 10, "rho=0.5,N=10: {y}", 4, -6, "start"),
               ("rho01", 10, "rho=0.1,N=10: {y}", 4, -7, "start"),
               ("rho0", 20, "rho=0,N=20: {y}", -2, -7, "end")],
      note="floors rho = 0, 0.1, 0.5 as N grows",
      alt="Exact plot of variance floor rho plus (1-rho)/N for rho 0, 0.1 and 0.5, "
          "N 1 to 20; at N 10 values 0.1, 0.19 and 0.55, saturating at rho."),
 dict(id="RL-110", fig=115, thm="3.106", title="Time-frequency frontier",
      formula="gamma <= min(1,sqrt(s)); leak floor (1-sqrt(s))/2",
      xlabel="s = |T||Omega|/N", ylabel="bound",
      xmin=0, xmax=1.2, ymin=0, ymax=1.08,
      xticks=[0, 0.25, 0.5, 0.75, 1], yticks=[0, 0.5, 1],
      series=[("gamma", lambda s: min(1.0, math.sqrt(s)), "solid"),
              ("leak", lambda s: max(0.0, (1 - math.sqrt(s)) / 2), "dash")],
      markers=[("gamma", 0.25, "s=0.25, sqrt(s)={y}", 5, -6, "start"),
               ("leak", 0.25, "leak floor={y}", 5, 12, "start"),
               ("gamma", 1, "s=1, bound={y}", -3, -7, "end")],
      alt="Exact plot of concentration bound min(1, sqrt(s)) and leakage floor "
          "(1-sqrt(s))/2 against support product ratio s; at s 0.25 bound 0.5 and "
          "leakage floor 0.25, at s 1 bound 1."),
 dict(id="RL-111", fig=116, thm="3.107", title="Discrimination floors",
      formula="Helstrom (1-sqrt(1-c^2))/2, unambiguous c (equal priors)",
      xlabel="overlap c", ylabel="P floor",
      xmin=0, xmax=1, ymin=0, ymax=1.05,
      xticks=[0, 0.25, 0.5, 0.75, 1], yticks=[0, 0.5, 1],
      series=[("helstrom", lambda c: (1 - math.sqrt(1 - c * c)) / 2, "solid"),
              ("unamb", lambda c: c, "dash")],
      markers=[("helstrom", 0.6, "c=0.6, Helstrom={y}", 5, 12, "start"),
               ("unamb", 0.6, "c=0.6, unamb={y}", 5, -6, "start"),
               ("helstrom", 1, "c=1, Helstrom={y}", -3, 13, "end")],
      alt="Exact plot of Helstrom minimum-error floor (1-sqrt(1-c^2))/2 and unambiguous "
          "floor c against overlap c; at c 0.6 values 0.1 and 0.6, at c 1 Helstrom 0.5."),
 dict(id="RL-112", fig=117, thm="3.108", title="Unified quantum speed limit",
      formula="wbar*T_perp >= max(pi/(2r), pi/2), r = Delta_w/wbar",
      xlabel="r = Delta_w/wbar", ylabel="wbar*T floor",
      xmin=0.25, xmax=3, ymin=0, ymax=6.6,
      xticks=[0.25, 0.5, 1, 2, 3], yticks=[0, 1.5708, 3.1416, 6.2832],
      series=[("qsl", lambda r: max(math.pi / (2 * r), math.pi / 2), "solid")],
      markers=[("qsl", 0.5, "r=0.5, floor={y} (MT)", 5, -6, "start"),
               ("qsl", 1, "r=1 crossover, {y}", 5, -8, "start"),
               ("qsl", 2.6, "ML floor pi/2={y}", 0, 15, "middle")],
      alt="Exact plot of unified speed-limit floor max(pi/(2r), pi/2) against dispersion "
          "ratio r from 0.25 (floor 2pi = 6.2832); Mandelstam-Tamm branch pi at "
          "r 0.5, crossover at r 1, Margolus-Levitin floor pi/2 = 1.5708 beyond."),
 dict(id="RL-113", fig=118, thm="3.109", title="CHSH ceilings 2 and 2 sqrt 2",
      formula="max|S| = max(2, 2 sqrt2 v eta^2 + 2(1-eta)^2)",
      xlabel="visibility v", ylabel="max |S|",
      xmin=0, xmax=1, ymin=1.8, ymax=3.0,
      xticks=[0, 0.25, 0.5, 0.7071, 1], yticks=[2, 2.5, 2.8284],
      series=[("eta1", lambda v: max(2.0, 2 * math.sqrt(2) * v), "solid"),
              ("eta085", lambda v: max(2.0, 2 * math.sqrt(2) * v * 0.85 ** 2 + 2 * 0.15 ** 2), "dash")],
      markers=[("eta1", 1 / math.sqrt(2), "v=1/sqrt2={x}, |S|={y}", -4, -9, "end"),
               ("eta1", 1, "v=1, |S|=2sqrt2={y}", -3, -7, "end"),
               ("eta085", 1, "eta=0.85, v=1: {y}", -3, 14, "end")],
      note="local ceiling 2; eta=1 solid, eta=0.85 dashed",
      alt="Exact plot of Werner CHSH maximum max(2, 2 sqrt2 v) at unit detection "
          "efficiency and the eta 0.85 curve; local ceiling 2 until v 1/sqrt2 = 0.7071, "
          "quantum ceiling 2 sqrt2 = 2.8284 at v 1."),
 dict(id="RL-114", fig=119, thm="3.110", title="Landauer floor, finite bath",
      formula="beta dQ >= dS (Landauer); >= dS + dS^2 (qubit bath d_B=2)",
      xlabel="erased entropy dS (nats)", ylabel="beta dQ floor",
      xmin=0, xmax=0.72, ymin=0, ymax=1.3,
      xticks=[0, 0.3466, 0.6931], yticks=[0, 0.6931, 1.1736],
      series=[("landauer", lambda s: s, "dash"),
              ("finite", lambda s: s + s * s, "solid")],
      markers=[("landauer", math.log(2), "Landauer={y}", -3, 14, "end"),
               ("finite", math.log(2), "finite bath={y}", -3, -7, "end"),
               ("finite", 0.3466, "dS=0.3466: {y}", 5, 14, "start")],
      alt="Exact plot of Landauer floor beta dQ = dS and finite qubit-bath floor "
          "dS + dS^2 against erased entropy; at one bit dS = ln2 = 0.6931 the floors "
          "are 0.6931 and 1.1736."),
 dict(id="RL-115", fig=120, thm="3.111", title="Quantum Cramer-Rao hierarchy",
      formula="F_ub/N, Delta h=1: SQL 1, HL N, dephased eta=0.9 curve",
      xlabel="probe count N", ylabel="F_ub/N",
      xmin=1, xmax=20, ymin=0, ymax=21,
      xticks=[1, 5, 10, 15, 20], yticks=[0, 10, 20],
      series=[("hl", lambda N: float(N), "solid"),
              ("deph", lambda N: N * 0.81 / (N * 0.19 + 0.81), "dash"),
              ("sql", lambda N: 1.0, "dot")],
      markers=[("deph", 10, "eta=0.9,N=10: {y}", -5, -7, "end"),
               ("deph", 20, "N=20: {y}", -3, -8, "end"),
               ("hl", 20, "HL N=20: {y}", -3, -7, "end")],
      note="dephased asymptote 0.81/0.19 = 4.2632; SQL = 1",
      alt="Exact plot of Fisher-information bound per probe: Heisenberg N, standard "
          "quantum limit 1, and dephased eta 0.9 curve N*0.81/(0.19N+0.81) reaching "
          "2.989 at N 10 and 3.514 at N 20 toward asymptote 4.2632."),
 dict(id="RL-116", fig=121, thm="3.112", title="Cloning ceiling",
      formula="avg cloning fidelity <= (2M+K-1)/(M(K+1)), K=2",
      xlabel="copies M", ylabel="fidelity ceiling",
      xmin=1, xmax=10, ymin=0.6, ymax=1.04,
      xticks=[1, 2, 4, 6, 8, 10], yticks=[0.6667, 0.8333, 1],
      series=[("clone", lambda M: (2 * M + 1) / (3 * M), "solid")],
      int_x=True,
      hlines=[(5 / 6, "erasure ceil 5/6=0.8333 (K=2)", "right"),
              (2 / 3, "asymptote 2/3=0.6667", "right")],
      markers=[("clone", 1, "M=1: {y}", 5, -6, "start"),
               ("clone", 2, "M=2: {y}", 5, -7, "start"),
               ("clone", 10, "M=10: {y}", -3, -8, "end")],
      note="erasure threshold p = 1/2 (hard cutoff)",
      alt="Exact plot of average cloning fidelity ceiling (2M+1)/(3M) for K 2 against "
          "copies M; 1 at M 1, 0.8333 at M 2, 0.7 at M 10 toward asymptote 2/3, with "
          "erasure ceiling 5/6 and hard erasure threshold p 1/2."),
 dict(id="RL-117", fig=122, thm="3.113", title="Fluctuation theorems exact",
      formula="P(W <= dF-eps) <= exp(-beta eps); quench /(1+exp(-2))",
      xlabel="x = beta eps", ylabel="probability ceiling",
      xmin=0, xmax=4, ymin=0, ymax=1.08,
      xticks=[0, 1, 2, 3, 4], yticks=[0, 0.3679, 1],
      series=[("ceil", lambda x: math.exp(-x), "solid"),
              ("quench", lambda x: math.exp(-x) / (1 + math.exp(-2)), "dash")],
      markers=[("ceil", 1, "x=1, exp(-1)={y}", 5, -6, "start"),
               ("quench", 0, "quench x=0: {y}", 5, 13, "start"),
               ("ceil", 2, "x=2: {y}", 5, -6, "start")],
      alt="Exact plot of Second-Law violation ceiling exp(-x) and sharp two-level quench "
          "exp(-x)/(1+exp(-2)) against x = beta eps; at x 1 ceiling exp(-1) = 0.3679, "
          "quench starts at 0.8808."),
 dict(id="RL-118", fig=123, thm="3.114", title="Lieb-Robinson light cone",
      formula="|[A(t),B]| <= min(2,(v_LR t/r)^r), r=5, J=1, v_LR=4e=10.8731",
      xlabel="t (J=1)", ylabel="commutator bound",
      xmin=0, xmax=0.65, ymin=0, ymax=2.15,
      xticks=[0, 0.25, 0.4598, 0.65], yticks=[0, 1, 2],
      series=[("lr", lambda t: min(2.0, (4 * math.e * t / 5) ** 5), "solid")],
      vlines=[(5 / (4 * math.e), "cone t=r/v_LR=0.4598", "left")],
      markers=[("lr", 0.25, "t=0.25: {y}", 5, -7, "start"),
               ("lr", 5 / (4 * math.e), "t=0.4598: {y}", 5, 13, "start"),
               ("lr", 0.65, "cap 2", -3, -7, "end")],
      note="1D chain zeta=2, |dE(X)|=1; v_XX=2J inside cone",
      alt="Exact plot of Lieb-Robinson commutator bound min(2, (4e t/5)^5) at distance "
          "r 5, J 1; bound 0.0475 at t 0.25, reaching 1 at cone time t 0.4598, capped at 2."),
 dict(id="RL-119", fig=124, thm="3.115", title="Holevo ceiling, accessible gap",
      formula="v=1: chi=h2((1+cos th)/2), I_acc=1-h2((1+sin th)/2)",
      xlabel="theta (deg)", ylabel="bits",
      xmin=0, xmax=90, ymin=0, ymax=1.08,
      xticks=[0, 30, 45, 60, 90], yticks=[0, 0.5, 1],
      series=[("chi", lambda d: h2((1 + math.cos(math.radians(d))) / 2), "solid"),
              ("iacc", lambda d: 1 - h2((1 + math.sin(math.radians(d))) / 2), "dash"),
              ("gap", lambda d: h2((1 + math.cos(math.radians(d))) / 2)
               - (1 - h2((1 + math.sin(math.radians(d))) / 2)), "dot")],
      markers=[("chi", 45, "45deg chi={y}", 5, -7, "start"),
               ("iacc", 45, "I_acc={y}", 5, 13, "start"),
               ("gap", 45, "gap={y}", -4, 13, "end")],
      alt="Exact plot of Holevo chi, accessible information and their gap in bits for "
          "the v 1 qubit ensemble against theta; at 45 degrees chi 0.6009, accessible "
          "0.3991, gap 0.2018."),
 dict(id="RL-120", fig=125, thm="3.116", title="Majorisation governs LOCC",
      formula="P_max = min(1, 2(1-alpha^n)) Bell distillation",
      xlabel="copies n", ylabel="P_max",
      xmin=1, xmax=10, ymin=0, ymax=1.08,
      xticks=[1, 2, 4, 6, 8, 10], yticks=[0, 0.5, 1],
      series=[("a08", lambda n: min(1.0, 2 * (1 - 0.8 ** n)), "solid"),
              ("a06", lambda n: min(1.0, 2 * (1 - 0.6 ** n)), "dash")],
      int_x=True,
      markers=[("a08", 1, "alpha=0.8,n=1: {y}", 5, 12, "start"),
               ("a08", 3, "n=3: {y}", 5, -7, "start"),
               ("a06", 1, "alpha=0.6,n=1: {y}", 5, -7, "start")],
      note="deterministic iff alpha <= 2^(-1/n)",
      alt="Exact plot of Vidal Bell-distillation probability min(1, 2(1-alpha^n)) for "
          "alpha 0.8 and 0.6 against copies n; alpha 0.8 gives 0.4 at n 1 and 0.976 at "
          "n 3, reaching 1 at n 4."),
 dict(id="RL-121", fig=126, thm="3.117", title="Monogamy frontier, GHZ vs W",
      formula="C_AB^2 + C_AC^2 <= 1 - tau, frontier tau=0",
      xlabel="C_AB", ylabel="C_AC",
      xmin=0, xmax=1, ymin=0, ymax=1.08,
      xticks=[0, 0.5, 0.6667, 1], yticks=[0, 0.5, 0.6667, 1],
      series=[("frontier", lambda c: math.sqrt(max(0.0, 1 - c * c)), "solid")],
      points=[(0.0, 0.0, "GHZ (0,0), tau=1", 6, -6, "start"),
              (2 / 3, 2 / 3, "W (0.6667,0.6667), tau=0", -4, -9, "end"),
              (1.0, 0.0, "(1,0)", -3, -7, "end")],
      alt="Exact plot of monogamy frontier C_AC = sqrt(1-C_AB^2); GHZ point at (0,0) "
          "with 3-tangle 1 inside, symmetric W point (0.6667, 0.6667) with tau 0, "
          "frontier endpoints (1,0) and (0,1)."),
 dict(id="RL-122", fig=127, thm="3.118", title="Teleportation threshold",
      formula="F* = max(2/(d+1), (1+(d-1)p)/d), d=2 solid, d=3 dashed",
      xlabel="isotropic visibility p", ylabel="F* fidelity",
      xmin=0, xmax=1, ymin=0.4, ymax=1.05,
      xticks=[0, 0.25, 0.3333, 0.5, 1], yticks=[0.5, 0.6667, 1],
      series=[("d2", lambda p: max(2 / 3, (1 + p) / 2), "solid"),
              ("d3", lambda p: max(0.5, (1 + 2 * p) / 3), "dash")],
      markers=[("d2", 1 / 3, "d=2 p*=1/3, F={y}", 5, -8, "start"),
               ("d3", 0.25, "d=3 p*=1/4, F={y}", 5, 13, "start"),
               ("d2", 1, "p=1, F={y}", -3, -7, "end")],
      note="classical ceilings 2/3 (d=2), 1/2 (d=3)",
      alt="Exact plot of optimal teleportation fidelity max(2/(d+1), (1+(d-1)p)/d) for "
          "d 2 and d 3 against visibility p; thresholds p 1/3 at fidelity 0.6667 and "
          "p 1/4 at fidelity 0.5, reaching 1 at p 1."),
 dict(id="RL-123", fig=128, thm="3.119", title="Secrecy ceilings",
      formula="BB84 max(0,1-2h2(Q)); six-state max(0,1-S_iso(Q))",
      xlabel="error rate Q", ylabel="key rate r",
      xmin=0, xmax=0.25, ymin=0, ymax=1.08,
      xticks=[0, 0.05, 0.1, 0.15, 0.2, 0.25], yticks=[0, 0.5, 1],
      series=[("bb84", lambda Q: max(0.0, 1 - 2 * h2(Q)), "solid"),
              ("six", lambda Q: max(0.0, 1 - (h2(1 - 1.5 * Q)
                                              + 1.5 * Q * math.log2(3))), "dash")],
      markers=[("bb84", 0.05, "Q=0.05 BB84={y}", 5, -7, "start"),
               ("six", 0.05, "six-state={y}", 5, 13, "start"),
               ("bb84", 0.110028, "Q*=0.110028", -3, -8, "end")],
      note="thresholds Q* BB84 0.110028, six-state 0.126193",
      alt="Exact plot of BB84 key rate max(0, 1-2h2(Q)) and six-state rate "
          "max(0, 1-S_iso(Q)) against error rate Q; at Q 0.05 rates 0.4272 and 0.4968, "
          "thresholds Q 0.110028 and 0.126193."),
]

DASH = {"solid": "", "dash": ' stroke-dasharray="5 3"', "dot": ' stroke-dasharray="2 2"'}
# White halo behind in-plot labels: curves must not strike through text
# at 390px phone width (Round4 rendered-pixel audit).
HALO = 'stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke"'


def build_svg(spec):
    xmin, xmax, ymin, ymax = spec["xmin"], spec["xmax"], spec["ymin"], spec["ymax"]

    def X(v):
        return PX0 + (v - xmin) / (xmax - xmin) * (PX1 - PX0)

    def Y(v):
        return PY1 - (v - ymin) / (ymax - ymin) * (PY1 - PY0)

    fns = {name: fn for name, fn, _ in spec["series"]}
    marker_meta = []
    parts = []
    parts.append(
        f'<svg viewBox="0 0 340 200" width="340" role="img" '
        f'aria-label="Figure {spec["fig"]}" xmlns="http://www.w3.org/2000/svg" '
        f'data-xmin="{xmin}" data-xmax="{xmax}" data-ymin="{ymin}" data-ymax="{ymax}" '
        f'data-px0="{PX0}" data-px1="{PX1}" data-py0="{PY0}" data-py1="{PY1}">')
    parts.append(f'<desc>{esc(spec["formula"])}; exact plot, not measured data</desc>')
    parts.append('<g font-family="Georgia,serif" fill="currentColor">')
    parts.append(f'<text x="170" y="13" text-anchor="middle" font-size="11.5">'
                 f'Figure {spec["fig"]} - Theorem {spec["thm"]}</text>')
    parts.append(f'<text x="170" y="26" text-anchor="middle" font-size="10.5">'
                 f'{esc(spec["title"])}</text>')
    parts.append(f'<text x="170" y="39" text-anchor="middle" font-size="9.5">'
                 f'{esc(spec["formula"])}</text>')
    # axes
    parts.append(f'<path d="M{PX0:.0f} {PY0:.0f} L{PX0:.0f} {PY1:.0f} L{PX1:.0f} {PY1:.0f}" '
                 f'fill="none" stroke="currentColor" stroke-width="1"/>')
    for tv in spec["yticks"]:
        parts.append(f'<text x="{PX0-4:.0f}" y="{Y(tv)+3:.1f}" text-anchor="end" '
                     f'font-size="9">{fmt(tv)}</text>')
        parts.append(f'<path d="M{PX0-3:.0f} {Y(tv):.1f} L{PX0:.0f} {Y(tv):.1f}" '
                     f'stroke="currentColor" stroke-width="0.7"/>')
    for tv in spec["xticks"]:
        anchor = "start" if tv == xmin else ("end" if tv == xmax else "middle")
        parts.append(f'<text x="{X(tv):.1f}" y="{PY1+12:.0f}" text-anchor="{anchor}" '
                     f'font-size="9">{fmt(tv)}</text>')
    parts.append(f'<text x="170" y="{PY1+23:.0f}" text-anchor="middle" font-size="10">'
                 f'{esc(spec["xlabel"])}</text>')
    parts.append(f'<text x="12" y="{(PY0+PY1)/2:.0f}" text-anchor="middle" font-size="10" '
                 f'transform="rotate(-90 12 {(PY0+PY1)/2:.0f})">{esc(spec["ylabel"])}</text>')
    # reference lines
    for val, label, pos in spec.get("hlines", []):
        parts.append(f'<path data-hline="{val:.10g}" d="M{PX0:.0f} {Y(val):.2f} '
                     f'L{PX1:.0f} {Y(val):.2f}" fill="none" stroke="currentColor" '
                     f'stroke-width="0.8" stroke-dasharray="4 3" opacity="0.65"/>')
        lx, anchor = (PX1 - 2, "end") if pos == "right" else (PX0 + 3, "start")
        parts.append(f'<text x="{lx:.0f}" y="{Y(val)-3:.1f}" text-anchor="{anchor}" '
                     f'font-size="9" {HALO}>{esc(label)}</text>')
    for val, label, pos in spec.get("vlines", []):
        parts.append(f'<path data-vline="{val:.10g}" d="M{X(val):.2f} {PY0:.0f} '
                     f'L{X(val):.2f} {PY1:.0f}" fill="none" stroke="currentColor" '
                     f'stroke-width="0.8" stroke-dasharray="4 3" opacity="0.65"/>')
        lx, anchor = (X(val) - 3, "end") if pos == "left" else (X(val) + 3, "start")
        parts.append(f'<text x="{lx:.1f}" y="{PY0+10:.0f}" text-anchor="{anchor}" '
                     f'font-size="9" {HALO}>{esc(label)}</text>')
    # series polylines: computed points only
    for name, fn, style in spec["series"]:
        if spec.get("int_x"):
            xs = [float(v) for v in range(int(math.ceil(xmin)), int(math.floor(xmax)) + 1)]
        else:
            n = 121
            xs = [xmin + (xmax - xmin) * i / (n - 1) for i in range(n)]
        coords = [(X(x), Y(fn(x))) for x in xs]
        for px, py in coords:  # bbox gate: no vertex outside the plot area
            assert PX0 - 0.01 <= px <= PX1 + 0.01 and PY0 - 0.01 <= py <= PY1 + 0.01, \
                (spec["id"], name, px, py)
        pts = " ".join(f"{px:.2f},{py:.2f}" for px, py in coords)
        parts.append(f'<polyline data-series="{name}" points="{pts}" fill="none" '
                     f'stroke="currentColor" stroke-width="1.6"{DASH[style]}/>')
    # labelled exact markers on curves
    for name, x, template, dx, dy, anchor in spec.get("markers", []):
        y = fns[name](x)
        label = template.format(x=fmt(x), y=fmt(y))
        marker_meta.append(f"{name}@{x:.10g}")
        parts.append(f'<circle data-marker="{name}" data-x="{x:.10g}" cx="{X(x):.2f}" '
                     f'cy="{Y(y):.2f}" r="3" fill="currentColor"/>')
        parts.append(f'<text x="{X(x)+dx:.1f}" y="{Y(y)+dy:.1f}" text-anchor="{anchor}" '
                     f'font-size="9.5" {HALO}>{esc(label)}</text>')
    # free exact points (e.g. GHZ/W)
    for x, y, label, dx, dy, anchor in spec.get("points", []):
        marker_meta.append(f"point@{x:.10g},{y:.10g}")
        parts.append(f'<circle data-marker="point" data-x="{x:.10g}" data-y="{y:.10g}" '
                     f'cx="{X(x):.2f}" cy="{Y(y):.2f}" r="3.2" fill="none" '
                     f'stroke="currentColor" stroke-width="1.4"/>')
        parts.append(f'<text x="{X(x)+dx:.1f}" y="{Y(y)+dy:.1f}" text-anchor="{anchor}" '
                     f'font-size="9.5" {HALO}>{esc(label)}</text>')
    if spec.get("note"):
        parts.append(f'<text x="170" y="{PY1+34:.0f}" text-anchor="middle" font-size="9.5">'
                     f'{esc(spec["note"])}</text>')
    parts.append('<text x="170" y="197" text-anchor="middle" font-size="9">'
                 'Exact plot; not measured data</text>')
    parts.append("</g></svg>")
    svg = "".join(parts)
    assert all(ord(c) < 128 for c in svg), spec["id"]
    assert "&#" not in svg, spec["id"]
    return svg


def main():
    with open(SRC, encoding="utf-8") as fh:
        raw = fh.read()
    data = json.loads(raw)
    # Round-trip identity is what makes non-figure preservation byte-exact.
    assert json.dumps(data, indent=1, ensure_ascii=False) + "\n" == raw, \
        "source does not round-trip; refusing to regenerate"
    assert len(data["items"]) == len(SPECS) == 18
    # (2) Astral glyph fix, counted exactly; applied to every string.
    def fix_glyphs(obj):
        if isinstance(obj, str):
            for bad, good in GLYPH_FIX.items():
                obj = obj.replace(bad, good)
            return obj
        if isinstance(obj, list):
            return [fix_glyphs(v) for v in obj]
        if isinstance(obj, dict):
            return {k: fix_glyphs(v) for k, v in obj.items()}
        return obj
    for bad, want in GLYPH_COUNTS.items():
        assert raw.count(bad) == want, (hex(ord(bad)), raw.count(bad), want)
    data = fix_glyphs(data)
    # (3) Sanitised _meta + refreshed svg_encoding.
    for key, value in META_FIX.items():
        assert key in data["_meta"], key
        data["_meta"][key] = value
    os.makedirs(SVG_DIR, exist_ok=True)
    for item, spec in zip(data["items"], SPECS):
        assert item["id"] == spec["id"], (item["id"], spec["id"])
        svg = build_svg(spec)
        fig = item["figure"]
        assert "Exact plot; not measured data." in fig["caption"]
        fig["alt_text"] = f'Figure {spec["fig"]}. {spec["title"]}. {spec["alt"]}'
        fig["svg"] = svg
        assert "plotted values recomputed by check_lab_plots.py" in fig["verified_by"]
        fig["verified_by"] = fig["verified_by"].replace(
            "plotted values recomputed by check_lab_plots.py; ASCII-only, "
            "checked for legibility and no clipping",
            "plotted values independently recomputed; ASCII-only, "
            "rendered-pixel legibility and clipping checked at 390px width")
        with open(os.path.join(SVG_DIR, f'{spec["id"]}-fig{spec["fig"]}.svg'),
                  "w", encoding="ascii", newline="\n") as fh:
            fh.write(svg + "\n")
        print(f'{spec["id"]} fig{spec["fig"]} svg_bytes={len(svg)}')
    out = json.dumps(data, indent=1, ensure_ascii=False) + "\n"
    assert not any(ord(c) > 0xFFFF or 0x80 <= ord(c) <= 0x9F for c in out)
    assert "NQE" not in out and "Theorem 8.7" not in out
    with open(OUT_JSON, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(out)
    print(f"wrote {OUT_JSON} bytes={len(out.encode('utf-8'))} items=18")
    return 0


if __name__ == "__main__":
    sys.exit(main())
