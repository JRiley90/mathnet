#!/usr/bin/env python3
"""Generate EMO_Tables_Data.lean from the filed M* / M_SAT CSV tables.

Deterministic: same CSV bytes -> same Lean bytes. Asserts census numbers
(1324 / 999 rows; R2=43, R1=55, MSAT R=111; dangerous=0) and fails loudly
otherwise. The abstract reachable sets R are computed here by BFS and
re-verified in Lean by closure checks (Lean does not trust this script:
closure + finite checks are proved by `decide` in EMO_Tables.lean).
"""
import csv, hashlib, re
from collections import defaultdict, deque

MSTAR_CSV = "/home/hatch/workspace/drive-cleanup/completion-programme-2026-11-25/emo/close-out/tqbf_machine_table_s1.csv"
MSAT_CSV = "/home/hatch/workspace/drive-cleanup/completion-programme-2026-11-25/emo/work/sat_table_s2.csv"
OUT = "/home/hatch/workspace/commercial/mathnet/cycle24-work/emo-completion/tables/EMO_Tables_Data.lean"

def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()
def b(x): return "true" if x else "false"

# ---------------- M* parsing ----------------
def ms_state(s):
    m = re.fullmatch(r"([A-Z0-9]+)(?:\(([^)]*)\))?", s)
    assert m, s
    return (m.group(1), tuple(int(x) for x in m.group(2).split(",")) if m.group(2) else ())
def ms_sym(s):
    m = re.fullmatch(r"V\[([EA])(f?)x([01])a([01])(\*?)\]", s)
    if m: return ("V", m.group(1), 1 if m.group(2) else 0, int(m.group(3)), int(m.group(4)), 1 if m.group(5) else 0)
    m = re.fullmatch(r"C\[([0PN])(\*?)\]", s)
    if m: return ("C", m.group(1), 1 if m.group(2) else 0)
    m = re.fullmatch(r"S\[([#|$])(\*?)\]", s)
    if m: return ("S", m.group(1), 1 if m.group(2) else 0)
    raise ValueError(s)
def ms_mbit(y): return y[5] if y[0] == "V" else y[2]

def ms_state_lean(st):
    base, ps = st
    if not ps: return f"State.{base}"
    return f"State.{base} " + " ".join(b(p) for p in ps)
def ms_sym_lean(y):
    if y[0] == "V": return f"Sym.V Q.{y[1]} {b(y[2])} {b(y[3])} {b(y[4])} {b(y[5])}"
    if y[0] == "C":
        cv = {"0": "zero", "P": "P", "N": "N"}[y[1]]
        return f"Sym.C CVal.{cv} {b(y[2])}"
    sk = {"#": "hash", "|": "bar", "$": "dollar"}[y[1]]
    return f"Sym.S SKind.{sk} {b(y[2])}"

# ---------------- M_SAT parsing ----------------
def sat_state(s):
    m = re.fullmatch(r"([A-Z0-9]+)(?:\(([^)]*)\))?", s)
    assert m, s
    return (m.group(1), tuple(int(x) for x in m.group(2).split(",")) if m.group(2) else ())
def sat_sym(s):
    m = re.fullmatch(r"B\[([01])(b?)(f?)\]", s)
    if m: return ("B", int(m.group(1)), 1 if m.group(2) else 0, 1 if m.group(3) else 0)
    m = re.fullmatch(r"L\[([01])(a?)\]", s)
    if m: return ("L", int(m.group(1)), 1 if m.group(2) else 0)
    m = re.fullmatch(r"S\[([np])(d?)(s?)\]", s)
    if m: return ("S", 1 if m.group(1) == "n" else 0, 1 if m.group(2) else 0, 1 if m.group(3) else 0)
    m = re.fullmatch(r"V\[([01])\]", s)
    if m: return ("V", int(m.group(1)))
    if s in "#|$": return (s,)
    raise ValueError(s)
def sat_state_lean(st):
    base, ps = st
    if not ps: return f"State.{base}"
    return f"State.{base} " + " ".join(b(p) for p in ps)
def sat_sym_lean(y):
    if y[0] == "B": return f"Sym.B {b(y[1])} {b(y[2])} {b(y[3])}"
    if y[0] == "L": return f"Sym.L {b(y[1])} {b(y[2])}"
    if y[0] == "S": return f"Sym.S {b(y[1])} {b(y[2])} {b(y[3])}"
    if y[0] == "V": return f"Sym.V {b(y[1])}"
    return {"#": "Sym.hash", "|": "Sym.bar", "$": "Sym.dollar"}[y[0]]

MOVE = {-1: "Move.left", 0: "Move.stay", 1: "Move.right"}

def load(path, ps, py):
    rows = list(csv.DictReader(open(path)))
    T = {}
    order = []
    for r in rows:
        k = (ps(r["state"]), py(r["read"]))
        assert k not in T, ("dup", k)
        T[k] = (ps(r["next_state"]), py(r["write"]), int(r["move"]))
        order.append(k)
    return T, order

# ---------------- M* fixpoints ----------------
Tm, orderm = load(MSTAR_CSV, ms_state, ms_sym)
assert len(Tm) == 1324, len(Tm)
edgesm = defaultdict(list)
for (s, y), (n, w, mv) in Tm.items(): edgesm[s].append((y, n, w, mv))
BIT = {"S": 0, "V": 1, "C": 2}
def ms_tightened(with_hs):
    init = (("START", ()), (0, 0, 0), (0, 0, 0)) if with_hs else (("START", ()), (0, 0, 0))
    reach = {init}; work = deque([init]); dang = 0; l2 = 0
    while work:
        node = work.popleft(); st, vec = node[0], node[1]; hs = node[2] if with_hs else (1, 1, 1)
        for rd, nxt, wr, mv in edgesm[st]:
            bit = BIT[rd[0]]; mr, mw = ms_mbit(rd), ms_mbit(wr)
            if mr == 1 and vec[bit] == 0: continue
            if mr == 0 and mw == 1 and vec[bit] == 1: dang += 1; continue
            if mr == 1 and mw == 0 and with_hs and not hs[bit]: l2 += 1
            v2 = list(vec)
            if mr == 0 and mw == 1: v2[bit] = 1
            if mr == 1 and mw == 0: v2[bit] = 0
            if with_hs:
                h2 = list(hs)
                if mr == 0 and mw == 1: h2[bit] = 1
                n2 = (nxt, tuple(v2), tuple(h2))
            else:
                n2 = (nxt, tuple(v2))
            if n2 not in reach: reach.add(n2); work.append(n2)
    return reach, dang, l2
R1, dang1, l21 = ms_tightened(True)
R2, dang2, _ = ms_tightened(False)
assert len(R1) == 55 and dang1 == 0 and l21 == 0, (len(R1), dang1, l21)
assert len(R2) == 43 and dang2 == 0, (len(R2), dang2)

# ---------------- M_SAT fixpoint (refined, co-location) ----------------
Ts, orders = load(MSAT_CSV, sat_state, sat_sym)
assert len(Ts) == 999, len(Ts)
edgess = defaultdict(list)
for (s, y), (n, w, mv) in Ts.items(): edgess[s].append((y, n, w, mv))
def sat_bits(y):
    if y[0] == "B": return {"beta": y[2]}
    if y[0] == "L": return {"alpha": y[2]}
    if y[0] == "S": return {"d": y[2], "sigma": y[3]}
    return {}
BI = {"beta": 0, "alpha": 1, "d": 2, "sigma": 3}
init = (("START", ()), (0, 0, 0, 0))
RS = {init}; work = deque([init]); dangs = 0
while work:
    st, vec = work.popleft()
    for rd, nxt, wr, mv in edgess[st]:
        mr = sat_bits(rd); mw = sat_bits(wr); bad = False; dg = False
        for bb, r in mr.items():
            w = mw[bb]
            if r == 1 and vec[BI[bb]] == 0: bad = True
            if r == 0 and w == 1 and vec[BI[bb]] == 1: dg = True
        if rd[0] == "S":
            if rd[3] == 1 and rd[2] == 0: bad = True
            if rd[2] == 1 and rd[3] == 0 and vec[3] == 1: bad = True
        if bad: continue
        if dg: dangs += 1; continue
        v2 = list(vec)
        for bb, r in mr.items():
            w = mw[bb]
            if r == 0 and w == 1: v2[BI[bb]] = 1
            if r == 1 and w == 0: v2[BI[bb]] = 0
        n2 = (nxt, tuple(v2))
        if n2 not in RS: RS.add(n2); work.append(n2)
assert len(RS) == 111 and dangs == 0, (len(RS), dangs)

# ---------------- emit Lean ----------------
def vec3_lean(v): return f"({b(v[0])}, {b(v[1])}, {b(v[2])})"
def vec4_lean(v): return f"({b(v[0])}, {b(v[1])}, {b(v[2])}, {b(v[3])})"
def state_key(st): return (st[0], st[1])

ms_states = sorted({k[0] for k in Tm} | {v[0] for v in Tm.values()}, key=state_key)
ms_syms = sorted({k[1] for k in Tm} | {v[1] for v in Tm.values()}, key=str)
sat_states = sorted({k[0] for k in Ts} | {v[0] for v in Ts.values()} | {("ACC", ()), ("REJ", ())}, key=state_key)
sat_syms = sorted({k[1] for k in Ts} | {v[1] for v in Ts.values()}, key=str)
assert len(ms_states) == 43 and len(ms_syms) == 44
assert len(sat_states) == 59 and len(sat_syms) == 25

L = []
L.append(f"""/-
  EMO_Tables_Data.lean — GENERATED by gen_tables.py (7 Dec 2026). Do not edit
  by hand; regenerate from the filed CSVs.

  Provenance (SHA-256 of source CSVs at generation time):
    M*    tqbf_machine_table_s1.csv  {sha(MSTAR_CSV)}  (1324 rows)
    M_SAT sat_table_s2.csv           {sha(MSAT_CSV)}  (999 rows)

  Contents: symbol/state types and transition tables for both EMO machines,
  plus the abstract reachable sets R2 (43) / R1 (55) for M* and R (111) for
  M_SAT, computed by BFS in the generator. Nothing here is trusted: every
  fact used from this file is re-proved in EMO_Tables.lean by kernel-checked
  `decide` (closure, dangerous-edge absence, entry vectors, census) or by
  the bridge theorems. If the generator's BFS were wrong, the closure
  checks in EMO_Tables.lean would fail.
-/

namespace EMOTables

/-- Head movement. -/
inductive Move where
  | left | stay | right
  deriving DecidableEq, Repr, Inhabited

/-- Head displacement of a move. -/
def Move.delta : Move → Int
  | .left => -1
  | .stay => 0
  | .right => 1

namespace MStar

/-- Quantifier kind of a V cell. -/
inductive Q where
  | E | A
  deriving DecidableEq, Repr, Inhabited

/-- Clause-entry value of a C cell. -/
inductive CVal where
  | zero | P | N
  deriving DecidableEq, Repr, Inhabited

/-- Separator kind of an S cell. -/
inductive SKind where
  | hash | bar | dollar
  deriving DecidableEq, Repr, Inhabited

/-- M* tape symbols (44). V q f x a m; C c m; S k m. `m` is the mark bit. -/
inductive Sym where
  | V (q : Q) (f x a m : Bool)
  | C (c : CVal) (m : Bool)
  | S (k : SKind) (m : Bool)
  deriving DecidableEq, Repr, Inhabited

/-- M* states: 17 bases, 43 concrete states. Parameters are the filed
    parenthesised bits, in order. -/
inductive State where
  | START
  | FINDSEP (v : Bool)
  | ROWS (v : Bool)
  | ROWMARK (v : Bool)
  | FINDV0 (v : Bool)
  | READX (v s : Bool)
  | GOC (v s x : Bool)
  | NEXTC (v s : Bool)
  | FINDVM (v s : Bool)
  | MARKNEXTV (v s : Bool)
  | FINDVMEND (v : Bool)
  | BTLEFT (v : Bool)
  | BTAT (v : Bool)
  | RESET
  | RETURN
  | ACC
  | REJ
  deriving DecidableEq, Repr, Inhabited

/-- The filed M* transition table (1324 rows), CSV order.
    Row: (state, read, next_state, write, move). -/
def table : List (State × Sym × State × Sym × Move) :=""")
for k in orderm:
    n, w, mv = Tm[k]
    L.append(f"  [({ms_state_lean(k[0])}, {ms_sym_lean(k[1])}, {ms_state_lean(n)}, {ms_sym_lean(w)}, {MOVE[mv]})," if k == orderm[0] else
             f"   ({ms_state_lean(k[0])}, {ms_sym_lean(k[1])}, {ms_state_lean(n)}, {ms_sym_lean(w)}, {MOVE[mv]}),")
L[-1] = L[-1][:-1] + "]"
L.append("""
def allStates : List State :=""")
L.append("  [" + ", ".join(ms_state_lean(s) for s in ms_states) + "]")
L.append("""
def allSyms : List Sym :=""")
L.append("  [" + ", ".join(ms_sym_lean(y) for y in ms_syms) + "]")
L.append("""
/-- D2 reachable set: (state, (S,V,C) presence vector). 43 nodes.
    Closure / dangerous-absence / entry uniqueness are proved in
    EMO_Tables.lean; this list is data, not evidence. -/
def R2 : List (State × Bool × Bool × Bool) :=""")
r2s = sorted(R2, key=lambda nv: (state_key(nv[0]), nv[1]))
L.append("  [" + ", ".join(f"({ms_state_lean(st)}, {vec3_lean(v)})" for st, v in r2s) + "]")
L.append("""
/-- D1 reachable set: (state, presence vector, has-set vector). 55 nodes. -/
def R1 : List (State × (Bool × Bool × Bool) × (Bool × Bool × Bool)) :=""")
r1s = sorted(R1, key=lambda nv: (state_key(nv[0]), nv[1], nv[2]))
L.append("  [" + ", ".join(f"({ms_state_lean(st)}, {vec3_lean(v)}, {vec3_lean(h)})" for st, v, h in r1s) + "]")
L.append("""
end MStar

namespace MSat

/-- M_SAT tape symbols (25). B bit β f; L bit α; S neg d σ (neg = true
    means negative literal); V value; plus the three separators. -/
inductive Sym where
  | B (bit beta f : Bool)
  | L (bit alpha : Bool)
  | S (neg d sigma : Bool)
  | V (v : Bool)
  | hash | bar | dollar
  deriving DecidableEq, Repr, Inhabited

/-- M_SAT states: 20 bases, 59 concrete states (ACC/REJ have no rows).
    Parameters are the filed parenthesised bits, in order. -/
inductive State where
  | START
  | AFTERHASH
  | LITSTART (neg : Bool)
  | LIT1 (neg : Bool)
  | TOFIRST (neg : Bool)
  | FINDA (neg eq : Bool)
  | PEEK (neg x eq : Bool)
  | FINDB (neg x more eq : Bool)
  | SETB (neg eq : Bool)
  | ENDCMP (neg eq : Bool)
  | TOLIT (t : Bool)
  | SKIPLB (sat : Bool)
  | NEXTCL
  | NEXTBLK (neg : Bool)
  | RETRY (neg : Bool)
  | RETRY1 (neg : Bool)
  | FAILLEFT
  | INC
  | ACC
  | REJ
  deriving DecidableEq, Repr, Inhabited

/-- The filed M_SAT transition table (999 rows), CSV order. -/
def table : List (State × Sym × State × Sym × Move) :=""")
for k in orders:
    n, w, mv = Ts[k]
    L.append(f"  [({sat_state_lean(k[0])}, {sat_sym_lean(k[1])}, {sat_state_lean(n)}, {sat_sym_lean(w)}, {MOVE[mv]})," if k == orders[0] else
             f"   ({sat_state_lean(k[0])}, {sat_sym_lean(k[1])}, {sat_state_lean(n)}, {sat_sym_lean(w)}, {MOVE[mv]}),")
L[-1] = L[-1][:-1] + "]"
L.append("""
def allStates : List State :=""")
L.append("  [" + ", ".join(sat_state_lean(s) for s in sat_states) + "]")
L.append("""
def allSyms : List Sym :=""")
L.append("  [" + ", ".join(sat_sym_lean(y) for y in sat_syms) + "]")
L.append("""
/-- Refined presence reachable set: (state, (β, α, d, σ) presence vector)
    under the σ⊆d co-location discipline. 111 nodes. Closure /
    dangerous-absence / entry facts are proved in EMO_Tables.lean. -/
def R : List (State × Bool × Bool × Bool × Bool) :=""")
rss = sorted(RS, key=lambda nv: (state_key(nv[0]), nv[1]))
L.append("  [" + ", ".join(f"({sat_state_lean(st)}, {vec4_lean(v)})" for st, v in rss) + "]")
L.append("""
end MSat

end EMOTables
""")
open(OUT, "w").write("\n".join(L) + "\n")
print("wrote", OUT, "lines:", len(L))
print("M* R2", len(R2), "R1", len(R1), "| MSAT R", len(RS))

# ---------------- emit Nat-code literals (EMO_Tables_Codes.lean) ----------------
# These mirror the Lean code functions in EMO_Tables.lean exactly; Lean
# re-proves `tableC = table.map rowCode` etc. by decide, so any mismatch
# fails loudly there. Literals keep kernel `decide` evaluation cheap
# (no rowCode re-evaluation per checker traversal).

MS_OFF = {"START": 0, "FINDSEP": 1, "ROWS": 3, "ROWMARK": 5, "FINDV0": 7,
          "READX": 9, "GOC": 13, "NEXTC": 21, "FINDVM": 25, "MARKNEXTV": 29,
          "FINDVMEND": 33, "BTLEFT": 35, "BTAT": 37, "RESET": 39,
          "RETURN": 40, "ACC": 41, "REJ": 42}
def ms_state_code(st):
    base, ps = st
    v = MS_OFF[base]
    if len(ps) == 1: v += ps[0]
    elif len(ps) == 2: v += 2 * ps[0] + ps[1]
    elif len(ps) == 3: v += 4 * ps[0] + 2 * ps[1] + ps[2]
    return v
def ms_sym_code(y):
    if y[0] == "S":
        return {"#": 0, "|": 1, "$": 2}[y[1]] + 32 * y[2]
    if y[0] == "V":
        return 64 + (8 if y[1] == "A" else 0) + 4 * y[2] + 2 * y[3] + y[4] + 32 * y[5]
    return 128 + {"0": 0, "P": 1, "N": 2}[y[1]] + 32 * y[2]
def ms_vec_code(v): return v[0] + 2 * v[1] + 4 * v[2]
MVCODE = {-1: 0, 0: 1, 1: 2}

SAT_OFF = {"START": 0, "AFTERHASH": 1, "LITSTART": 2, "LIT1": 4, "TOFIRST": 6,
           "FINDA": 8, "PEEK": 12, "FINDB": 20, "SETB": 36, "ENDCMP": 40,
           "TOLIT": 44, "SKIPLB": 46, "NEXTCL": 48, "NEXTBLK": 49,
           "RETRY": 51, "RETRY1": 53, "FAILLEFT": 55, "INC": 56,
           "ACC": 57, "REJ": 58}
def sat_state_code(st):
    base, ps = st
    v = SAT_OFF[base]
    if len(ps) == 1: v += ps[0]
    elif len(ps) == 2: v += 2 * ps[0] + ps[1]
    elif len(ps) == 3: v += 4 * ps[0] + 2 * ps[1] + ps[2]
    elif len(ps) == 4: v += 8 * ps[0] + 4 * ps[1] + 2 * ps[2] + ps[3]
    return v
def sat_sym_code(y):
    if y[0] == "B": return 4 * y[1] + 2 * y[2] + y[3]
    if y[0] == "L": return 64 + 2 * y[1] + y[2]
    if y[0] == "S": return 128 + 4 * y[1] + 2 * y[2] + y[3]
    if y[0] == "V": return 192 + y[1]
    return {"#": 256, "|": 320, "$": 384}[y[0]]
def sat_vec_code(v): return v[0] + 2 * v[1] + 4 * v[2] + 8 * v[3]

def rowc(scode, ycode, ncode, wcode, mv):
    return f"({scode}, {ycode}, {ncode}, {wcode}, {MVCODE[mv]})"

C = []
C.append(f"""/-
  EMO_Tables_Codes.lean — GENERATED by gen_tables.py (7 Dec 2026). Do not
  edit by hand; regenerate from the filed CSVs.

  Nat-code literals for the M* / M_SAT tables, mirroring the code functions
  in EMO_Tables.lean. Nothing here is trusted: EMO_Tables.lean proves
  `tableC = table.map rowCode` (and analogues) by kernel-checked `decide`,
  tying these literals to the structured tables in EMO_Tables_Data.lean.
  Literals (rather than `table.map rowCode` definitions) keep kernel
  `decide` evaluation of the finite checkers within memory: checker
  traversals read Nat literals directly instead of re-evaluating rowCode
  per traversal.

  Provenance (SHA-256 of source CSVs at generation time):
    M*    tqbf_machine_table_s1.csv  {sha(MSTAR_CSV)}  (1324 rows)
    M_SAT sat_table_s2.csv           {sha(MSAT_CSV)}  (999 rows)
-/

namespace EMOTables

namespace MStar

/-- M* table as Nat codes (state, read, next, write, move), CSV order. -/
def tableC : List (Nat × Nat × Nat × Nat × Nat) :=""")
for k in orderm:
    n, w, mv = Tm[k]
    C.append(("  [" if k == orderm[0] else "   ") +
             rowc(ms_state_code(k[0]), ms_sym_code(k[1]), ms_state_code(n), ms_sym_code(w), mv) + ",")
C[-1] = C[-1][:-1] + "]"
C.append("""
def R2C : List (Nat × Nat) :=""")
C.append("  [" + ", ".join(f"({ms_state_code(st)}, {ms_vec_code(v)})" for st, v in r2s) + "]")
C.append("""
def R1C : List (Nat × Nat × Nat) :=""")
C.append("  [" + ", ".join(f"({ms_state_code(st)}, {ms_vec_code(v)}, {ms_vec_code(h)})" for st, v, h in r1s) + "]")
C.append("""
def keysC : List Nat :=""")
C.append("  [" + ", ".join(str(ms_state_code(k[0]) * 256 + ms_sym_code(k[1])) for k in orderm) + "]")
C.append("""
def keysByStateC : List (List Nat) :=""")
_osc = []
for _k in orderm:
    _sc = ms_state_code(_k[0])
    if _sc not in _osc: _osc.append(_sc)
assert len(_osc) == 43
C.append("  [" + ", ".join(
    "[" + ", ".join(str(ms_state_code(k[0]) * 256 + ms_sym_code(k[1]))
                    for k in orderm if ms_state_code(k[0]) == sc) + "]"
    for sc in _osc) + "]")
C.append("""
def allStatesC : List Nat :=""")
C.append("  [" + ", ".join(str(ms_state_code(s)) for s in ms_states) + "]")
C.append("""
def allSymsC : List Nat :=""")
C.append("  [" + ", ".join(str(ms_sym_code(y)) for y in ms_syms) + "]")
C.append("""
end MStar

namespace MSat

/-- M_SAT table as Nat codes (state, read, next, write, move), CSV order. -/
def tableC : List (Nat × Nat × Nat × Nat × Nat) :=""")
for k in orders:
    n, w, mv = Ts[k]
    C.append(("  [" if k == orders[0] else "   ") +
             rowc(sat_state_code(k[0]), sat_sym_code(k[1]), sat_state_code(n), sat_sym_code(w), mv) + ",")
C[-1] = C[-1][:-1] + "]"
C.append("""
def RC : List (Nat × Nat) :=""")
C.append("  [" + ", ".join(f"({sat_state_code(st)}, {sat_vec_code(v)})" for st, v in rss) + "]")
C.append("""
def keysC : List Nat :=""")
C.append("  [" + ", ".join(str(sat_state_code(k[0]) * 512 + sat_sym_code(k[1])) for k in orders) + "]")
C.append("""
def keysByStateC : List (List Nat) :=""")
_osc2 = []
for _k in orders:
    _sc = sat_state_code(_k[0])
    if _sc not in _osc2: _osc2.append(_sc)
assert len(_osc2) == 57
C.append("  [" + ", ".join(
    "[" + ", ".join(str(sat_state_code(k[0]) * 512 + sat_sym_code(k[1]))
                    for k in orders if sat_state_code(k[0]) == sc) + "]"
    for sc in _osc2) + "]")
C.append("""
def allStatesC : List Nat :=""")
C.append("  [" + ", ".join(str(sat_state_code(s)) for s in sat_states) + "]")
C.append("""
def allSymsC : List Nat :=""")
C.append("  [" + ", ".join(str(sat_sym_code(y)) for y in sat_syms) + "]")
C.append("""
end MSat

end EMOTables
""")
OUTC = "/home/hatch/workspace/commercial/mathnet/cycle24-work/emo-completion/tables/EMO_Tables_Codes.lean"
open(OUTC, "w").write("\n".join(C) + "\n")
print("wrote", OUTC, "lines:", len(C))
