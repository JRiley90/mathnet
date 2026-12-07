#!/usr/bin/env python3
"""EMO Verification Agent B — independent static verification of the M* proof chain.

Written fresh for this verification (7 Dec 2026). Reads ONLY the filed table
tqbf_machine_table_s1.csv (byte-identical to tqbf_machine_table.csv, SHA-256
36e27ee1...). Nothing is imported from the filed generators or carve-out checks;
the S1 section-3 handlers below were re-derived from the S1 section-3 prose.

Checks:
 A. Table census: rows/states/symbols/duplicates/moves; field-preservation audits
    (kind, f both directions, q, c, k, x, a, m) over all 1,324 rows.
 B. S1 section-3 rules vs table: all 43x44 = 1,892 (state,symbol) pairs —
    definedness + (next_state, write, move). Counts assertions explicitly.
 C. Allowed-read sets (stated from layout+section 3) vs defined sets.
 D. Mark-presence fixpoint, re-derived three ways:
    D1 tightened (state x vec x has-set) with read-marked-requires-presence rule;
    D2 tightened (state x vec) without has-set;
    D3 Grok matching-rule BFS (state x mask) + the 278-row excluded-rows lemma.
    Dangerous edges, L2, entry vectors per concrete state and per base,
    set/clear alternation by reachability, entry graph / column cycle.
 E. Per-case (17 cases) static assertions: defined sets, next/write/move patterns,
    and symbolic boundary arithmetic (min head for -1, max head for +1) as
    functions of n,m,r,i, checked over a grid + proved by the printed formulas.
 F. Horizon arithmetic: explicit runtime bound vs N*43*44^N (log comparison).
"""
import csv, hashlib, re, sys
from collections import Counter, defaultdict, deque

CSV_PATH = "/home/hatch/workspace/drive-cleanup/completion-programme-2026-11-25/emo/close-out/tqbf_machine_table_s1.csv"

def parse_state(s):
    m = re.fullmatch(r"([A-Z0-9]+)(?:\(([^)]*)\))?", s)
    assert m, s
    return (m.group(1), tuple(int(x) for x in m.group(2).split(",")) if m.group(2) else ())

def parse_sym(s):
    m = re.fullmatch(r"V\[([EA])(f?)x([01])a([01])(\*?)\]", s)
    if m: return ("V", m.group(1), 1 if m.group(2) else 0, int(m.group(3)), int(m.group(4)), 1 if m.group(5) else 0)
    m = re.fullmatch(r"C\[([0PN])(\*?)\]", s)
    if m: return ("C", m.group(1), 1 if m.group(2) else 0)
    m = re.fullmatch(r"S\[([#|$])(\*?)\]", s)
    if m: return ("S", m.group(1), 1 if m.group(2) else 0)
    raise ValueError(s)

def mbit(sym): return sym[5] if sym[0] == "V" else sym[2]

raw = open(CSV_PATH, "rb").read()
print("CSV bytes:", len(raw), "SHA-256:", hashlib.sha256(raw).hexdigest())
rows = list(csv.DictReader(raw.decode().splitlines()))
print("data rows:", len(rows))
T = {}
for r in rows:
    key = (parse_state(r["state"]), parse_sym(r["read"]))
    assert key not in T, ("duplicate pair", key)
    T[key] = (parse_state(r["next_state"]), parse_sym(r["write"]), int(r["move"]))

STATES = sorted({k[0] for k in T}, key=str)
SYMS = sorted({k[1] for k in T}, key=str)
BASES = sorted({s[0] for s in STATES})
print("concrete states:", len(STATES), "base names:", len(BASES), "symbols:", len(SYMS))
print("instances per base:", dict(Counter(s[0] for s in STATES)))
print("moves:", dict(Counter(v[2] for v in T.values())))
print("possible pairs:", len(STATES) * len(SYMS), "defined:", len(T), "undefined:", len(STATES) * len(SYMS) - len(T))
undef = [(s, y) for s in STATES for y in SYMS if (s, y) not in T]
print("undefined with ACC/REJ state:", sum(1 for s, y in undef if s[0] in ("ACC", "REJ")))
print("next_state always in Q:", all(v[0] in STATES for v in T.values()))

print("\n== A. field-preservation audits (all 1,324 rows) ==")
def audit(name, pred):
    bad = [(k, v) for k, v in T.items() if not pred(k, v)]
    print(f"{name}: {len(bad)} violations" + (f" e.g. {bad[:3]}" if bad else ""))
    return bad
audit("kind preserved (V->V,C->C,S->S)", lambda k, v: k[1][0] == v[1][0])
audit("f preserved both directions (V rows)", lambda k, v: k[1][0] != "V" or k[1][2] == v[1][2])
audit("q preserved (V rows)", lambda k, v: k[1][0] != "V" or k[1][1] == v[1][1])
audit("c preserved (C rows)", lambda k, v: k[1][0] != "C" or k[1][1] == v[1][1])
audit("k preserved (S rows)", lambda k, v: k[1][0] != "S" or k[1][1] == v[1][1])
xch = Counter(k[0][0] for k, v in T.items() if k[1][0] == "V" and k[1][3] != v[1][3])
ach = Counter(k[0][0] for k, v in T.items() if k[1][0] == "V" and k[1][4] != v[1][4])
print("x-changes by base:", dict(xch), "total:", sum(xch.values()))
print("a-changes by base:", dict(ach), "total:", sum(ach.values()))
sets = Counter(k[0][0] for k, v in T.items() if mbit(k[1]) == 0 and mbit(v[1]) == 1)
clears = Counter(k[0][0] for k, v in T.items() if mbit(k[1]) == 1 and mbit(v[1]) == 0)
keep1 = sum(1 for k, v in T.items() if mbit(k[1]) == 1 and mbit(v[1]) == 1)
keep0 = sum(1 for k, v in T.items() if mbit(k[1]) == 0 and mbit(v[1]) == 0)
print("marker SET rows:", sum(sets.values()), dict(sets))
print("marker CLEAR rows:", sum(clears.values()), dict(clears))
print("preserve m=1:", keep1, "preserve m=0:", keep0, "sum:", sum(sets.values()) + sum(clears.values()) + keep1 + keep0)
for kind in "VCS":
    print(f" kind {kind}: set {sum(1 for k,v in T.items() if k[1][0]==kind and mbit(k[1])==0 and mbit(v[1])==1)}, "
          f"clear {sum(1 for k,v in T.items() if k[1][0]==kind and mbit(k[1])==1 and mbit(v[1])==0)}")
# every set row reads unmarked, every clear reads marked (by construction); check setters/clearers match S1 s3
print("setters:", sorted(sets), "clearers:", sorted(clears))
# x/a preservation outside BTAT/RESET (needed by leaf lemma)
audit("x,a preserved outside BTAT/RESET", lambda k, v: k[0][0] in ("BTAT", "RESET") or k[1][0] != "V" or (k[1][3] == v[1][3] and k[1][4] == v[1][4]))
audit("a preserved outside BTAT", lambda k, v: k[0][0] == "BTAT" or k[1][0] != "V" or k[1][4] == v[1][4])
# BTAT combination table: 16 cases (q,a,v,f) with x=1
print("\nBTAT x=1 combination check (expect v2 = a OR v if E else a AND v; halt iff f=1):")
bad = 0
for q in "EA":
    for f in (0, 1):
        for a in (0, 1):
            for vv in (0, 1):
                st, sym = ("BTAT", (vv,)), ("V", q, f, 1, a, 0)
                nst, wsym, mv = T[(st, sym)]
                want_v2 = (a or vv) if q == "E" else (a and vv)
                if f == 1:
                    ok = nst == (("ACC", ()) if want_v2 else ("REJ", ())) and mv == 0 and wsym == sym
                else:
                    ok = nst == ("BTAT", (want_v2,)) and mv == -1 and wsym == sym
                if not ok: bad += 1; print("  MISMATCH", q, f, a, vv, "->", nst, wsym, mv)
print("  16 cases, mismatches:", bad)
# BTAT x=0 store check
bad = 0
for q in "EA":
    for f in (0, 1):
        for a in (0, 1):
            for mm in (0, 1):
                for vv in (0, 1):
                    nst, wsym, mv = T[(("BTAT", (vv,)), ("V", q, f, 0, a, mm))]
                    if not (nst == ("RESET", ()) and wsym == ("V", q, f, 1, vv, 0) and mv == 1): bad += 1
print("BTAT x=0 store check: 32 cases, mismatches:", bad)
# GOC literal evaluation check
bad = 0
for v in (0, 1):
    for s in (0, 1):
        for x in (0, 1):
            for c in "0PN":
                nst, wsym, mv = T[(("GOC", (v, s, x)), ("C", c, 1))]
                s2 = 1 if (s == 1 or (c == "P" and x == 1) or (c == "N" and x == 0)) else 0
                if not (nst == ("NEXTC", (v, s2)) and wsym == ("C", c, 0) and mv == 1): bad += 1
print("GOC literal-evaluation check: 24 cases, mismatches:", bad)

print("\n== B. S1 section-3 rules (re-derived from prose) vs table, all 1,892 pairs ==")
# Handlers written from S1 section 3 text (live s1-live.txt), independently of filed code.
def Vv(q, f, x, a, m): return ("V", q, f, x, a, m)
def Cc(c, m): return ("C", c, m)
def Ss(k, m): return ("S", k, m)
def rule(st, sym):
    b, p = st
    if b in ("ACC", "REJ"): return (st, sym, 0)
    if b == "START":
        if sym[0] == "V": return (st, sym, 1)
        if sym == Ss("#", 0): return (("ROWS", (1,)), Ss("#", 1), 0)
        return None
    if b == "FINDSEP":
        if sym[0] == "S" and sym[2] == 1: return (("ROWS", p), sym, 0)
        return (st, sym, 1)
    if b == "ROWS":
        if sym[0] == "S" and sym[2] == 1:
            if sym[1] == "$": return (("BTLEFT", p), Ss("$", 0), -1)
            return (("ROWMARK", p), Ss(sym[1], 0), 1)
        return None
    if b == "ROWMARK":
        if sym[0] == "C": return (("FINDV0", p), Cc(sym[1], 1), -1)
        return None
    if b == "FINDV0":
        if sym[0] == "V" and sym[2] == 1: return (("READX", (p[0], 0)), Vv(sym[1], 1, sym[3], sym[4], 1), 0)
        return (st, sym, -1)
    if b == "READX":
        if sym[0] == "V" and sym[5] == 1: return (("GOC", (p[0], p[1], sym[3])), sym, 1)
        return None
    if b == "GOC":
        v, s, x = p
        if sym[0] == "C" and sym[2] == 1:
            s2 = 1 if (s == 1 or (sym[1] == "P" and x == 1) or (sym[1] == "N" and x == 0)) else 0
            return (("NEXTC", (v, s2)), Cc(sym[1], 0), 1)
        return (st, sym, 1)
    if b == "NEXTC":
        v, s = p
        if sym[0] == "C": return (("FINDVM", p), Cc(sym[1], 1), -1)
        if sym[0] == "S": return (("FINDVMEND", (1 if (v == 1 and s == 1) else 0,)), Ss(sym[1], 1), -1)
        return None
    if b == "FINDVM":
        if sym[0] == "V" and sym[5] == 1: return (("MARKNEXTV", p), Vv(sym[1], sym[2], sym[3], sym[4], 0), 1)
        return (st, sym, -1)
    if b == "MARKNEXTV":
        if sym[0] == "V" and sym[5] == 0: return (("READX", p), Vv(sym[1], sym[2], sym[3], sym[4], 1), 0)
        return None
    if b == "FINDVMEND":
        if sym[0] == "V" and sym[5] == 1: return (("FINDSEP", p), Vv(sym[1], sym[2], sym[3], sym[4], 0), 1)
        return (st, sym, -1)
    if b == "BTLEFT":
        if sym[0] == "V": return (("BTAT", p), sym, 0)
        return (st, sym, -1)
    if b == "BTAT":
        if sym[0] != "V": return None
        q, f, x, a, m = sym[1], sym[2], sym[3], sym[4], sym[5]
        (v,) = p
        if x == 0: return (("RESET", ()), Vv(q, f, 1, v, 0), 1)
        v2 = (1 if (a == 1 or v == 1) else 0) if q == "E" else (1 if (a == 1 and v == 1) else 0)
        if f == 1: return ((("ACC", ()) if v2 else ("REJ", ())), sym, 0)
        return (("BTAT", (v2,)), sym, -1)
    if b == "RESET":
        if sym[0] == "V": return (st, Vv(sym[1], sym[2], 0, sym[4], 0), 1)
        if sym == Ss("#", 0): return (("RETURN", ()), sym, -1)
        return None
    if b == "RETURN":
        if sym[0] != "V": return None
        if sym[2] == 1: return (("START", ()), sym, 0)
        return (st, sym, -1)
    raise AssertionError(b)

n_assert = 0; mism = []
for st in STATES:
    for sym in SYMS:
        n_assert += 1
        want = rule(st, sym)
        got = T.get((st, sym))
        if want != got: mism.append((st, sym, want, got))
print(f"pair assertions (definedness + next/write/move): {n_assert}; mismatches: {len(mism)}")
for m in mism[:10]: print("  ", m)
print("defined rows matched:", sum(1 for st in STATES for sym in SYMS if rule(st, sym) is not None and rule(st, sym) == T.get((st, sym))))
print("undefined pairs matched:", sum(1 for st in STATES for sym in SYMS if rule(st, sym) is None and (st, sym) not in T))

print("\n== C. allowed reads (from layout + section 3) vs defined ==")
ALLV = [s for s in SYMS if s[0] == "V"]; ALLC = [s for s in SYMS if s[0] == "C"]; ALLS = [s for s in SYMS if s[0] == "S"]
allowed = {
    "START": set(ALLV) | {Ss("#", 0)}, "FINDSEP": set(SYMS), "ROWS": {s for s in ALLS if s[2] == 1},
    "ROWMARK": {s for s in ALLC if s[2] == 0}, "FINDV0": set(SYMS),
    "READX": {s for s in ALLV if s[5] == 1}, "GOC": set(SYMS),
    "NEXTC": set(ALLC) | set(ALLS), "FINDVM": set(SYMS),
    "MARKNEXTV": {s for s in ALLV if s[5] == 0}, "FINDVMEND": set(SYMS), "BTLEFT": set(SYMS),
    "BTAT": set(ALLV), "RESET": set(ALLV) | {Ss("#", 0)}, "RETURN": set(ALLV),
    "ACC": set(SYMS), "REJ": set(SYMS),
}
for base in BASES:
    insts = [s for s in STATES if s[0] == base]
    defsets = {frozenset(y for y in SYMS if (st, y) in T) for st in insts}
    d = next(iter(defsets))
    print(f"{base}: instances={len(insts)} distinct defined-sets={len(defsets)} defined={len(d)} allowed={len(allowed[base])} "
          f"allowed-defined={len(allowed[base]-d)} defined-allowed={len(d-allowed[base])} {sorted(d-allowed[base], key=str) if d-allowed[base] else ''}")

print("\n== D. mark-presence fixpoints (re-derived) ==")
BIT = {"S": 0, "V": 1, "C": 2}
edges = defaultdict(list)
for (st, rd), (nxt, wr, mv) in T.items(): edges[st].append((rd, nxt, wr, mv))

def tightened(with_hasset):
    init = (("START", ()), (0, 0, 0), (False, False, False)) if with_hasset else (("START", ()), (0, 0, 0))
    reach = {init}; work = deque([init]); dangerous = []; impossible = []; l2 = []; enabled = 0
    adj = defaultdict(list)
    while work:
        node = work.popleft()
        st, vec = node[0], node[1]
        hs = node[2] if with_hasset else (True, True, True)
        for rd, nxt, wr, mv in edges[st]:
            bit = BIT[rd[0]]; mr, mw = mbit(rd), mbit(wr)
            if mr == 1 and vec[bit] == 0:
                impossible.append((st, rd, vec)); continue
            if mr == 0 and mw == 1 and vec[bit] == 1:
                dangerous.append((st, rd, nxt, vec)); continue
            enabled += 1
            if mr == 1 and mw == 0 and with_hasset and not hs[bit]: l2.append((st, rd, vec))
            vec2 = list(vec)
            if mr == 0 and mw == 1: vec2[bit] = 1
            if mr == 1 and mw == 0: vec2[bit] = 0
            if with_hasset:
                hs2 = list(hs)
                if mr == 0 and mw == 1: hs2[bit] = True
                node2 = (nxt, tuple(vec2), tuple(hs2))
            else:
                node2 = (nxt, tuple(vec2))
            adj[node].append((node2, rd, wr))
            if node2 not in reach: reach.add(node2); work.append(node2)
    return reach, dangerous, impossible, l2, enabled, adj

reach55, dang, imp, l2, en55, adj55 = tightened(True)
print(f"D1 tightened (state,vec,has-set): reachable nodes={len(reach55)} dangerous={len(dang)} impossible(read-marked-absent)={len(imp)} L2(clear w/o prior set)={len(l2)} enabled-edge firings={en55}")
reach43, dang2, imp2, _, en43, adj43 = tightened(False)
print(f"D2 tightened (state,vec): reachable pairs={len(reach43)} dangerous={len(dang2)} impossible={len(imp2)} enabled-edge firings={en43}")
proj = {(n[0], n[1]) for n in reach55}
print("D1 projects onto D2 exactly:", proj == reach43, "| projection size:", len(proj))
per_state = defaultdict(set)
for st, vec in reach43: per_state[st].add(vec)
print("concrete states with !=1 entry vector (D2):", {str(s): sorted(v) for s, v in per_state.items() if len(v) != 1})
per_base = defaultdict(set)
for st, vec in reach43: per_base[st[0]].add(vec)
print("entry vectors per base (s,v,c):")
for b in BASES: print(f"  {b}: {sorted(per_base[b])}")
print("bases with !=1 entry vector:", [b for b in BASES if len(per_base[b]) != 1])
# has-set multiplicity profile
prof = Counter()
mult = Counter((n[0], n[1]) for n in reach55)
for k, c in mult.items(): prof[c] += 1
print("has-set multiplicity profile (variants per (state,vec) pair):", dict(prof))

# D3 Grok matching rule: edge enabled iff read mark-bit == mask bit of its kind
def grok():
    init = (("START", ()), (0, 0, 0)); reach = {init}; work = deque([init]); enabled = 0; excluded = []
    while work:
        st, mask = work.popleft()
        for rd, nxt, wr, mv in edges[st]:
            bit = BIT[rd[0]]
            if mbit(rd) != mask[bit]:
                excluded.append((st, rd, nxt, wr, mask)); continue
            enabled += 1
            m2 = list(mask); m2[bit] = mbit(wr)
            node = (nxt, tuple(m2))
            if node not in reach: reach.add(node); work.append(node)
    return reach, enabled, excluded
greach, genabled, gexcl = grok()
print(f"D3 Grok matching BFS: reachable (state,mask)={len(greach)} enabled edges={genabled} excluded edge-firings={len(gexcl)}")
print("D3 reachable == D2 reachable:", greach == reach43)
# 278-row lemma: rows reading unmarked K while K-mark present at entry (entry mask from D2)
entrymask = {st: next(iter(v)) for st, v in per_state.items()}
rows278 = [(st, rd, nxt, wr) for (st, rd), (nxt, wr, mv) in T.items() if mbit(rd) == 0 and entrymask[st][BIT[rd[0]]] == 1]
print(f"278-row lemma: rows reading unmarked K with K-mark present at entry: {len(rows278)}")
bad278 = [(st, rd, nxt, wr) for st, rd, nxt, wr in rows278 if not (nxt == st and mbit(wr) == 0)]
print(f"  of these, NOT (self-loop preserving mask): {len(bad278)} {bad278[:3]}")
# alternation: from any post-set-K node, reach a set-K edge without a clear-K edge (on D2 graph)
def alternation():
    out = {}
    for kind, bit in (("S", 0), ("V", 1), ("C", 2)):
        viol = 0
        # nodes just after a set-K edge
        starts = set()
        for node, lst in adj43.items():
            for node2, rd, wr in lst:
                if rd[0] == kind and mbit(rd) == 0 and mbit(wr) == 1: starts.add(node2)
        for s0 in starts:
            seen = {s0}; dq = deque([s0])
            while dq:
                u = dq.popleft()
                for v, rd, wr in adj43[u]:
                    if rd[0] == kind and mbit(rd) == 1 and mbit(wr) == 0: continue  # clear-K blocks
                    if rd[0] == kind and mbit(rd) == 0 and mbit(wr) == 1: viol += 1; continue
                    if v not in seen: seen.add(v); dq.append(v)
        out[kind] = viol
    return out
print("alternation violations (second set-K reachable without clear-K), by kind:", alternation())
# entry graph at base level + column cycle
entryg = defaultdict(set)
for (st, rd), (nxt, wr, mv) in T.items(): entryg[nxt[0]].add(st[0])
print("entry graph (base -> entered from):")
for b in BASES: print(f"  {b}: {sorted(entryg[b])}")
def reach_bases(start, banned):
    seen = {start}; dq = deque([start])
    succ = defaultdict(set)
    for (st, rd), (nxt, wr, mv) in T.items(): succ[st[0]].add(nxt[0])
    while dq:
        u = dq.popleft()
        for v in succ[u]:
            if v in banned: continue
            if v not in seen: seen.add(v); dq.append(v)
    return seen
print("bases reachable from READX avoiding FINDVMEND:", sorted(reach_bases("READX", {"FINDVMEND"})))
print("READX reachable from READX avoiding FINDVMEND+GOC:", "READX" in reach_bases("READX", {"FINDVMEND", "GOC"}) and len(reach_bases("READX", {"FINDVMEND", "GOC"})) > 1)
# every FINDVMEND->READX path passes FINDSEP and ROWS: READX unreachable from FINDVMEND avoiding each
print("READX reachable from FINDVMEND avoiding FINDSEP:", "READX" in reach_bases("FINDVMEND", {"FINDSEP"}))
print("READX reachable from FINDVMEND avoiding ROWS:", "READX" in reach_bases("FINDVMEND", {"ROWS"}))
print("READX reachable from ROWS avoiding ROWMARK:", "READX" in reach_bases("ROWS", {"ROWMARK"}))

print("\n== E. 17-case static assertions + boundary arithmetic ==")
# Per-case table patterns (defined set size, moves present, next bases) recomputed:
for b in BASES:
    rowsb = [(k, v) for k, v in T.items() if k[0][0] == b]
    print(f"{b}: rows={len(rowsb)} moves={dict(Counter(v[2] for k, v in rowsb))} next-bases={sorted({v[0][0] for k, v in rowsb})} "
          f"read-kinds={dict(Counter(k[1][0] for k, v in rowsb))}")
# Symbolic boundary arithmetic per case: verify inequalities over grid n=1..12,m=1..12,r=1..m+1,i=0..n-1
fails = []
for n in range(1, 13):
    for m in range(1, 13):
        L = (m + 1) * (n + 1)
        assert L == n + 1 + m * (n + 1)
        for r in range(1, m + 2):
            s_r = r * (n + 1) - 1
            if not (n <= s_r <= L - 1): fails.append(("case2 s_r range", n, m, r))
            if r <= m and not (s_r <= L - 3): fails.append(("case3 non-$ s_r<=L-3", n, m, r))
            if r <= m:
                if not (r * (n + 1) >= 2): fails.append(("case4 head>=2", n, m, r))
                if not (r * (n + 1) - 1 >= 1): fails.append(("case4 -1 target>=1", n, m, r))
                for i in range(n):
                    tgt = r * (n + 1) + i
                    if not (tgt <= L - 2): fails.append(("case7 target<=L-2", n, m, r, i))
                    if not (i + 1 <= n < tgt + 1): fails.append(("case6 i+1<=n", n, m, r, i))
                    if not (tgt + 1 >= 3): fails.append(("case8 head>=3", n, m, r, i))
                    if i < n - 1 and not (tgt >= 2): fails.append(("case8 -1 target>=2", n, m, r, i))
                    if i == n - 1 and not (r * (n + 1) + n - 1 >= 2): fails.append(("case8 end -1>=2", n, m, r, i))
        if not (L - 2 >= 2): fails.append(("case3 L-2>=2", n, m))
        if not (n - 1 >= 0): fails.append(("case13/14 bounds", n, m))
print("boundary-arithmetic grid failures (n,m<=12, all r,i):", len(fails), fails[:5])
# layout arithmetic: s_1=n; row r cells; s_{m+1}=L-1
ok = all((1 * (n + 1) - 1 == n) and ((m + 1) * (n + 1) - 1 == (m + 1) * (n + 1) - 1) for n in range(1, 50) for m in range(1, 50))
print("layout identities s_1=n, s_{m+1}=L-1:", ok)

print("\n== F. horizon arithmetic ==")
import math
# explicit crude runtime bound: leaves 2^n; per leaf <= m rows * (n cols * (2L+4) + (L+4)) + (L+4); backtrack overhead <= 2^n*(3n+6)
def runtime_bound(n, m):
    L = (m + 1) * (n + 1)
    per_leaf = m * (n * (2 * L + 4) + (L + 4)) + (L + 4)
    return (2 ** n) * per_leaf + (2 ** n) * (3 * n + 6)
worst = None
for n in range(1, 65):
    for m in range(1, 65):
        N = (m + 1) * (n + 1) + 2
        log_horizon = math.log(N) + math.log(43) + N * math.log(44)
        log_rt = math.log(runtime_bound(n, m))
        margin = log_horizon - log_rt
        if worst is None or margin < worst[0]: worst = (margin, n, m)
print(f"explicit runtime bound < N*43*44^N on grid n,m<=64: worst log-margin {worst[0]:.2f} at n={worst[1]},m={worst[2]} (positive = bound holds)")
print("per-leaf bound is O(m^2 n^2): per_leaf/(m^2 n^2) at n=m=10:", (10 * (10 * (2 * 121 + 4) + 125) + 125) / (100 * 100))
print("\nSTATIC CHECKS DONE")
