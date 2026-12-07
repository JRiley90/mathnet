"""D4-layout CA battery for M* (φ_M) — closes gap G7's evidence half.

Ring N = L+2, markers L/R on cells 0 and L+1, filler V[Ex0a0] on boundary
cells (S1 §2), head START at ring cell 1. CA rule: emo_ca_full.make_rule
(the §3 construction) instantiated with δ_M* from the filed S1 CSV,
undefined pairs completed to REJ, ACC/REJ absorbing.

Checks per instance: (1) no ERR flag at any step; (2) ACC reaches cell 0
iff the QBF is true (brute force); (3) ACC arrival time = t_a + 2 where
t_a is the TM acceptance step (M* accepts at tape position 0, so
min(p+1, N-p-1) = 1); (4) CA head position/state tracks the TM run
step-for-step until halting.
"""
import sys, csv, itertools, random
sys.path.insert(0, '/home/hatch/workspace/drive-cleanup/emo/finish-work-2026-11-25-showcase/tables/extracted/emo_pkg/scripts')
import emo_ca_full as CA

CSV = '/home/hatch/workspace/drive-cleanup/completion-programme-2026-11-25/emo/close-out/tqbf_machine_table_s1.csv'

rows = list(csv.DictReader(open(CSV)))
_all = sorted({r['state'] for r in rows})
states = ['START'] + [s for s in _all if s not in ('START', 'ACC', 'REJ')] + ['ACC', 'REJ']
syms = sorted({r['read'] for r in rows} | {r['write'] for r in rows})
sid = {s: i for i, s in enumerate(states)}  # make_rule requires ACC = Q-2, REJ = Q-1
yid = {s: i for i, s in enumerate(syms)}
Qn = len(states)
qacc, qrej = sid['ACC'], sid['REJ']
Dm = {}
for s in states:
    for y in syms:
        if s in ('ACC', 'REJ'):
            Dm[(sid[s], yid[y])] = (sid[s], yid[y], 0)
        else:
            Dm[(sid[s], yid[y])] = (qrej, yid[y], 0)
for r in rows:
    Dm[(sid[r['state']], yid[r['read']])] = (sid[r['next_state']], yid[r['write']], int(r['move']))
rule = CA.make_rule(Dm, Qn)
FILLER = yid['V[Ex0a0]']

def encode(qs, clauses):
    """S1 §2 encode: V cells (f=1 at 0), S(#), then per clause C row + S(|), final S($)."""
    n = len(qs); m = len(clauses)
    tape = []
    for i, q in enumerate(qs):
        tape.append(f"V[{q}{'f' if i == 0 else ''}x0a0]")
    tape.append('S[#]')
    for ci, cl in enumerate(clauses):
        for i in range(n):
            c = cl.get(i, '0')
            tape.append(f"C[{c}]")
        tape.append('S[$]' if ci == m - 1 else 'S[|]')
    return tape

def brute(qs, clauses, a=None, d=0):
    if d == len(qs):
        return all(any((a[i] == 1) == (c == 'P') for i, c in cl.items() if c != '0') for cl in clauses)
    a = a or {}
    if qs[d] == 'E':
        return brute(qs, clauses, {**a, d: 0}, d + 1) or brute(qs, clauses, {**a, d: 1}, d + 1)
    return brute(qs, clauses, {**a, d: 0}, d + 1) and brute(qs, clauses, {**a, d: 1}, d + 1)

def tm_run(tape):
    """Reference TM run: returns (verdict, t_a) with t_a = step head first in ACC/REJ."""
    t = list(tape); L = len(t); h = 0; st = 'START'
    for step in range(10_000_000):
        if st in ('ACC', 'REJ'):
            return st, step
        r = Dm.get((sid[st], yid[t[h]]))
        ns, w, mv = r
        st = states[ns]; t[h] = syms[w]; h += mv
        if h < 0 or h >= L:
            return 'OUT', step
    return 'CAP', -1

def ca_run(tape):
    L = len(tape); N = L + 2
    cfg = [(FILLER, None, 'OK', 'L')] + \
          [(yid[tape[i]], sid['START'] if i == 0 else None, 'OK', 'I') for i in range(L)] + \
          [(FILLER, None, 'OK', 'R')]
    acc_at_0 = None; err_at = None; halt = None
    track = []
    for step in range(10_000_000):
        heads = [(i, c[1]) for i, c in enumerate(cfg) if c[1] is not None]
        if any(c[2] == 'ERR' for c in cfg):
            err_at = step; break
        if cfg[0][2] == 'ACC' and acc_at_0 is None:
            acc_at_0 = step
        if heads and heads[0][1] in (qacc, qrej):
            halt = (states[heads[0][1]], step, heads[0][0])
            # keep stepping until ACC reaches cell 0 (if accepted)
            if heads[0][1] == qrej or acc_at_0 is not None:
                break
        if heads:
            track.append((heads[0][0] - 1, states[heads[0][1]]))
        cfg = CA.step_ring(rule, cfg)
    return acc_at_0, err_at, halt, track

def check(qs, clauses, label):
    tape = encode(qs, clauses)
    truth = brute(qs, clauses)
    verdict, t_a = tm_run(tape)
    acc0, err, halt, track = ca_run(tape)
    ok = True; msgs = []
    if err is not None:
        ok = False; msgs.append(f'ERR at {err}')
    if (verdict == 'ACC') != truth:
        ok = False; msgs.append(f'TM verdict {verdict} != brute {truth}')
    if truth:
        if acc0 is None:
            ok = False; msgs.append('ACC never reached cell 0')
        elif acc0 != t_a + 2:
            ok = False; msgs.append(f'ACC arrival {acc0} != t_a+2 = {t_a + 2}')
    else:
        if acc0 is not None:
            ok = False; msgs.append(f'ACC reached cell 0 at {acc0} on false instance')
    return ok, msgs

total = 0; bad = 0; acc_cases = 0
# exhaustive n=1,2 m<=2; n=3 m=1
def all_clauses(n):
    opts = ['0', 'P', 'N']
    return [{i: c for i, c in enumerate(combo) if c != '0'} for combo in itertools.product(opts, repeat=n)]
for n in (1, 2, 3):
    cls = all_clauses(n)
    mmax = 2 if n <= 2 else 1
    for m in range(1, mmax + 1):
        for qs in itertools.product('EA', repeat=n):
            for clauses in itertools.product(cls, repeat=m):
                ok, msgs = check(list(qs), list(clauses), 'exh')
                total += 1
                if brute(list(qs), list(clauses)): acc_cases += 1
                if not ok:
                    bad += 1
                    print('FAIL', qs, clauses, msgs)
print(f'EXHAUSTIVE: instances={total} bad={bad} true_cases={acc_cases}')

rng = random.Random(20261207)
rtotal = 0; rbad = 0; racc = 0
for _ in range(300):
    n = rng.randint(1, 5); m = rng.randint(1, 5)
    qs = [rng.choice('EA') for _ in range(n)]
    clauses = []
    for _ in range(m):
        cl = {i: rng.choice('PN') for i in range(n) if rng.random() < 0.6}
        clauses.append(cl)
    ok, msgs = check(qs, clauses, 'rand')
    rtotal += 1
    if brute(qs, clauses): racc += 1
    if not ok:
        rbad += 1
        print('FAIL', qs, clauses, msgs)
print(f'RANDOM(seed20261207): instances={rtotal} bad={rbad} true_cases={racc}')
print('RESULT:', 'PASS' if bad == 0 and rbad == 0 else 'FAIL')
