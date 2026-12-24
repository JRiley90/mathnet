# MATHNET v44 closure pack — BL-V44-1..6 (24 Dec 2026)
Exact-build audit verdict: UPLOAD CLEARED NO (summary-only pack). This pack supplies verbatim evidence AND fixes two real faults found while gathering it. Live remains v43. No push/deploy/share. £0.
Gemini: UPLOAD CLEARED YES/NO for the NEW identity in BL-1 only. The audited identity v44-eaeb5c9349dd / b2762581... must NOT be pushed (see faults).

## Real faults found and fixed in closure
1. STALE ANCHOR: badge-literal fix edited model after anchoring. test_model T10d/T10f FAIL (anchor model sha c4923dc4c597 vs current a524bf785947). Reconstructed pre-badge model by reversing the two literals: SHA c4923dc4c597e1ab98bd0bf780b23b8a5d086992ce1ee5639e9368077052298c exactly matches anchor (+218B forensic, BL-3 ledger). Re-anchored via regenerate_chain.py --previous-model (35 records, badgeLabels only), prev_* squashed to last pushed v43 anchor (two disk-only re-anchors, neither pushed), anchor-history vs v43 base PASS, test_model ALL PASS.
2. FACTS DRIFT: model/ai-facts.json FACT-132..135 were pre-Round-6 versions (hype banzai lines Gemini rejected). Swapped verbatim to Round 6 core4 (facts-2026-core4-full.json). Shell rebuilt. Suite on tmp: all PASS except R40 harness ENOENT (tmp removed by concurrent agent mid-run; R35 harness on same tmp PASS, R40-IDX PASS) — pre-flight rerun on promoted shell is the verdict below. Rebuild x2 byte-identical (rebuild2/rebuild3, cmp clean, sha in BL-1).

## BL-V44-1 verbatim identity / marker / diffs
- shell model/generated-prototype-v44.html bytes=2032704 sha256=3b9c64d1224a8a10e3c45f6ba3a0850c72a973622bfe867a6bb635b61ecfafe8 marker=v44-55ecd3a4aa8f marker_occurrences=2
- superseded audited shell bytes=2032704 sha256=b2762581eb05aaf04f1a0ce3ebce009602855172c7525f3d4449ed1aee2aeb07 marker=v44-eaeb5c9349dd (DO NOT PUSH)
- counts: Established 87 / Lab 105 / Briefings 26 + PHYS-BRIDGE-001 / SI Facts 135 + Mathlib Index 5000
- headroom to 2150000 cap: 117296 bytes
- model sha256=60d1cc1ec7a3fb3c349502f49a4838dbafebe0427272efcf9d4777a3efd40792 anchor sha256=4bd929300d553a71285ccede06b6280ff05e422bfa1a5e6619462b87e87112a7
- ai-facts sha256=d3d6c449987e083fcad02b9d7a17f2461521940972b987348cb1918a2b43d700 physics-bridge sha256=1add18fb9c643bf109e76c500414ca1a562503fc2ba4d673b0d510133ef5ae80

## BL-V44-2 verbatim rebuild1.log (0B sha256=e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855)
```

```

## BL-V44-2 verbatim suite-tmp.log (20414B sha256=a801f35fa6b2d91c480a98efd296fb7727b09c52df82d23d302cfb8d42bc97fd)
```
MATHNET generated-HTML code/data test suite — MN-BL-02 (Cycle 4)
  html=generated-prototype-v44.html.tmp model=/home/hatch/workspace/commercial/mathnet/model/mathnet-model-v1.json
PASS R0 PROOFS/CONCEPTS/EDGES parse as JSON — proofs=list concepts=list edges=list
PASS R1 theorem count matches the model, MN- IDs match the model — 87 proofs, mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021', 'MN-THM-000022', 'MN-THM-000023', 'MN-THM-000024', 'MN-THM-000025', 'MN-THM-000026', 'MN-THM-000027', 'MN-THM-000028', 'MN-THM-000029', 'MN-THM-000030', 'MN-THM-000031', 'MN-THM-000032', 'MN-THM-000033', 'MN-THM-000034', 'MN-THM-000035', 'MN-THM-000036', 'MN-THM-000037', 'MN-THM-000038', 'MN-THM-000039', 'MN-THM-000040', 'MN-THM-000041', 'MN-THM-000042', 'MN-THM-000043', 'MN-THM-000044', 'MN-THM-000045', 'MN-THM-000046', 'MN-THM-000047', 'MN-THM-000048', 'MN-THM-000049', 'MN-THM-000050', 'MN-THM-000051', 'MN-THM-000052', 'MN-THM-000053', 'MN-THM-000054', 'MN-THM-000055', 'MN-THM-000056', 'MN-THM-000057', 'MN-THM-000058', 'MN-THM-000059', 'MN-THM-000060', 'MN-THM-000061', 'MN-THM-000062', 'MN-THM-000063', 'MN-THM-000064', 'MN-THM-000065', 'MN-THM-000066', 'MN-THM-000067', 'MN-THM-000068', 'MN-THM-000069', 'MN-THM-000070', 'MN-THM-000071', 'MN-THM-000072', 'MN-THM-000073', 'MN-THM-000074', 'MN-THM-000075', 'MN-THM-000076', 'MN-THM-000077', 'MN-THM-000078', 'MN-THM-000079', 'MN-THM-000080', 'MN-THM-000081', 'MN-THM-000082', 'MN-THM-000083', 'MN-THM-000084', 'MN-THM-000085', 'MN-THM-000086', 'MN-THM-000087'], model=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021', 'MN-THM-000022', 'MN-THM-000023', 'MN-THM-000024', 'MN-THM-000025', 'MN-THM-000026', 'MN-THM-000027', 'MN-THM-000028', 'MN-THM-000029', 'MN-THM-000030', 'MN-THM-000031', 'MN-THM-000032', 'MN-THM-000033', 'MN-THM-000034', 'MN-THM-000035', 'MN-THM-000036', 'MN-THM-000037', 'MN-THM-000038', 'MN-THM-000039', 'MN-THM-000040', 'MN-THM-000041', 'MN-THM-000042', 'MN-THM-000043', 'MN-THM-000044', 'MN-THM-000045', 'MN-THM-000046', 'MN-THM-000047', 'MN-THM-000048', 'MN-THM-000049', 'MN-THM-000050', 'MN-THM-000051', 'MN-THM-000052', 'MN-THM-000053', 'MN-THM-000054', 'MN-THM-000055', 'MN-THM-000056', 'MN-THM-000057', 'MN-THM-000058', 'MN-THM-000059', 'MN-THM-000060', 'MN-THM-000061', 'MN-THM-000062', 'MN-THM-000063', 'MN-THM-000064', 'MN-THM-000065', 'MN-THM-000066', 'MN-THM-000067', 'MN-THM-000068', 'MN-THM-000069', 'MN-THM-000070', 'MN-THM-000071', 'MN-THM-000072', 'MN-THM-000073', 'MN-THM-000074', 'MN-THM-000075', 'MN-THM-000076', 'MN-THM-000077', 'MN-THM-000078', 'MN-THM-000079', 'MN-THM-000080', 'MN-THM-000081', 'MN-THM-000082', 'MN-THM-000083', 'MN-THM-000084', 'MN-THM-000085', 'MN-THM-000086', 'MN-THM-000087']
PASS R2 0 quarantine matches (NQE / Theorem 8.7 / Jensen stability / Theorem 8 / Nonlinear Quantum Extensions / Thm 8.7, regex-scoped) — counts={'\\bNQE\\b': 0, 'Theorem\\s+8\\.7\\b': 0, 'Jensen\\s+stability': 0, 'Theorem\\s+8(?!\\.\\d|\\d)': 0, 'Nonlinear\\s+Quantum\\s+Extensions': 0, '\\bThm\\.?\\s*8\\.7\\b': 0} self_test=True
PASS R3 edges count matches model, all endpoints resolve — 190 edges in page, 190 in model, unresolved=[], field errors=[]
PASS R3b theorem->theorem edge sqrt2 -> pythagoras present — model theorem->theorem edges=101
PASS R4 evidence 5 rows per proof, labels + values match model — 87 proofs x 5 rows, values match model
PASS R5 back-nav + scroll-restoration code present (code-presence only, not a rendering check) — 11 needles present
PASS R6 lean code-block wrapping CSS present (.term pre) (code-presence only) — rule=found
PASS R6b evidence-cell wrapping CSS present (td.note) (code-presence only) — rule=found
PASS R7 footer model counts match the model — footer=('87', '122', '190', '101', '108', '109') expected=(87, 122, 190, 101, 108, 109); 'Data model:' paragraphs=1 (must be 1)
PASS R8 LEVELS visit arrays + POS (parsed) contain all theorem legacy ids — POS ids=['abel-summation', 'am-gm', 'angle-sum', 'archimedean', 'banach-fixed-point', 'basel-problem', 'bayes-theorem', 'bernoulli-inequality', 'bertrand', 'bessel-inequality', 'bezout', 'binomial', 'bolzano-weierstrass', 'british-flag', 'burnside-lemma', 'cantor', 'cauchy-schwarz', 'cayley-hamilton', 'ceva', 'chebyshev-bounds', 'chebyshev-inequality', 'completeness', 'crt', 'de-moivre-theorem', 'determinant-multiplicativity', 'dirichlet-theorem', 'division-algorithm', 'eisenstein-criterion', 'euclid-lemma', 'euler', 'euler-criterion', 'euler-product', 'evt', 'exp-limit', 'fermat', 'fermat-last-theorem', 'flt-four', 'four-squares', 'fta', 'fundamental-theorem-of-algebra', 'fundamental-theorem-of-calculus', 'gauss-lemma-primitive-product', 'geom-sum', 'halls-marriage-theorem', 'handshaking-lemma', 'harmonic', 'heine-cantor', 'heron', 'holder-inequality', 'inclusion-exclusion', 'ivt', 'jensen-inequality', 'lagrange-group', 'law-of-cosines', 'liouville-theorem-complex', 'markov-inequality', 'minkowski-inequality', 'mobius-inversion', 'mvt', 'orbit-stabilizer', 'pigeonhole', 'poincare-conjecture-3d', 'prime-number-theorem', 'prime-reciprocals', 'primes', 'ptolemy', 'pythagoras', 'quadratic-reciprocity', 'rank-nullity', 'rational-root', 'riemann-hypothesis', 'rolle', 'schroeder-bernstein', 'spectral-theorem-hermitian', 'sqrt-p', 'sqrt2', 'squeeze', 'sum', 'sum-two-squares', 'sylow-first-existence', 'taylor-remainder', 'thales-theorem', 'vieta-formulas', 'weil-conjectures', 'well-ordering', 'wilson', 'youngs-inequality-products'] visit ids=['abel-summation', 'am-gm', 'angle-sum', 'archimedean', 'banach-fixed-point', 'basel-problem', 'bayes-theorem', 'bernoulli-inequality', 'bertrand', 'bessel-inequality', 'bezout', 'binomial', 'bolzano-weierstrass', 'british-flag', 'burnside-lemma', 'cantor', 'cauchy-schwarz', 'cayley-hamilton', 'ceva', 'chebyshev-bounds', 'chebyshev-inequality', 'completeness', 'crt', 'de-moivre-theorem', 'determinant-multiplicativity', 'dirichlet-theorem', 'division-algorithm', 'eisenstein-criterion', 'euclid-lemma', 'euler', 'euler-criterion', 'euler-product', 'evt', 'exp-limit', 'fermat', 'fermat-last-theorem', 'flt-four', 'four-squares', 'fta', 'fundamental-theorem-of-algebra', 'fundamental-theorem-of-calculus', 'gauss-lemma-primitive-product', 'geom-sum', 'halls-marriage-theorem', 'handshaking-lemma', 'harmonic', 'heine-cantor', 'heron', 'holder-inequality', 'inclusion-exclusion', 'ivt', 'jensen-inequality', 'lagrange-group', 'law-of-cosines', 'liouville-theorem-complex', 'markov-inequality', 'minkowski-inequality', 'mobius-inversion', 'mvt', 'orbit-stabilizer', 'pigeonhole', 'poincare-conjecture-3d', 'prime-number-theorem', 'prime-reciprocals', 'primes', 'ptolemy', 'pythagoras', 'quadratic-reciprocity', 'rank-nullity', 'rational-root', 'riemann-hypothesis', 'rolle', 'schroeder-bernstein', 'spectral-theorem-hermitian', 'sqrt-p', 'sqrt2', 'squeeze', 'sum', 'sum-two-squares', 'sylow-first-existence', 'taylor-remainder', 'thales-theorem', 'vieta-formulas', 'weil-conjectures', 'well-ordering', 'wilson', 'youngs-inequality-products'] legacy=['abel-summation', 'am-gm', 'angle-sum', 'archimedean', 'banach-fixed-point', 'basel-problem', 'bayes-theorem', 'bernoulli-inequality', 'bertrand', 'bessel-inequality', 'bezout', 'binomial', 'bolzano-weierstrass', 'british-flag', 'burnside-lemma', 'cantor', 'cauchy-schwarz', 'cayley-hamilton', 'ceva', 'chebyshev-bounds', 'chebyshev-inequality', 'completeness', 'crt', 'de-moivre-theorem', 'determinant-multiplicativity', 'dirichlet-theorem', 'division-algorithm', 'eisenstein-criterion', 'euclid-lemma', 'euler', 'euler-criterion', 'euler-product', 'evt', 'exp-limit', 'fermat', 'fermat-last-theorem', 'flt-four', 'four-squares', 'fta', 'fundamental-theorem-of-algebra', 'fundamental-theorem-of-calculus', 'gauss-lemma-primitive-product', 'geom-sum', 'halls-marriage-theorem', 'handshaking-lemma', 'harmonic', 'heine-cantor', 'heron', 'holder-inequality', 'inclusion-exclusion', 'ivt', 'jensen-inequality', 'lagrange-group', 'law-of-cosines', 'liouville-theorem-complex', 'markov-inequality', 'minkowski-inequality', 'mobius-inversion', 'mvt', 'orbit-stabilizer', 'pigeonhole', 'poincare-conjecture-3d', 'prime-number-theorem', 'prime-reciprocals', 'primes', 'ptolemy', 'pythagoras', 'quadratic-reciprocity', 'rank-nullity', 'rational-root', 'riemann-hypothesis', 'rolle', 'schroeder-bernstein', 'spectral-theorem-hermitian', 'sqrt-p', 'sqrt2', 'squeeze', 'sum', 'sum-two-squares', 'sylow-first-existence', 'taylor-remainder', 'thales-theorem', 'vieta-formulas', 'weil-conjectures', 'well-ordering', 'wilson', 'youngs-inequality-products']
PASS R8b no duplicate MN- IDs or proof ids — mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021', 'MN-THM-000022', 'MN-THM-000023', 'MN-THM-000024', 'MN-THM-000025', 'MN-THM-000026', 'MN-THM-000027', 'MN-THM-000028', 'MN-THM-000029', 'MN-THM-000030', 'MN-THM-000031', 'MN-THM-000032', 'MN-THM-000033', 'MN-THM-000034', 'MN-THM-000035', 'MN-THM-000036', 'MN-THM-000037', 'MN-THM-000038', 'MN-THM-000039', 'MN-THM-000040', 'MN-THM-000041', 'MN-THM-000042', 'MN-THM-000043', 'MN-THM-000044', 'MN-THM-000045', 'MN-THM-000046', 'MN-THM-000047', 'MN-THM-000048', 'MN-THM-000049', 'MN-THM-000050', 'MN-THM-000051', 'MN-THM-000052', 'MN-THM-000053', 'MN-THM-000054', 'MN-THM-000055', 'MN-THM-000056', 'MN-THM-000057', 'MN-THM-000058', 'MN-THM-000059', 'MN-THM-000060', 'MN-THM-000061', 'MN-THM-000062', 'MN-THM-000063', 'MN-THM-000064', 'MN-THM-000065', 'MN-THM-000066', 'MN-THM-000067', 'MN-THM-000068', 'MN-THM-000069', 'MN-THM-000070', 'MN-THM-000071', 'MN-THM-000072', 'MN-THM-000073', 'MN-THM-000074', 'MN-THM-000075', 'MN-THM-000076', 'MN-THM-000077', 'MN-THM-000078', 'MN-THM-000079', 'MN-THM-000080', 'MN-THM-000081', 'MN-THM-000082', 'MN-THM-000083', 'MN-THM-000084', 'MN-THM-000085', 'MN-THM-000086', 'MN-THM-000087']
PASS R9 footer latest Lean re-run matches latest.json exactly (result + run file + run_finished_utc + sha prefix; banner iff FAIL/ERROR with result + timestamp + wording; FAIL banner only when no proof still claims verified and no formalised proof's dim3 is still present; footer note iff not PASS) — footer shows PASS — run-20261221T042930983270Z.json (2026-12-21T04:29:30.983074+00:00, sha a7b3794de7cc…); banner absent with result wording; footer note absent as required for PASS
PASS R10 checkTag matches the model (lean iff formal Lean verification present, else none) — 87 proofs, checkTag derived from dim3
PASS R11 emitted JavaScript parses (node --check on <script> + JSON parse of data blocks) — node --check OK (4 script block(s))
PASS R12 hero + Lean Centre + ticker/trust copy derived from the model (counts, evidence depth, last verification, manifesto verbatim, avatar once, VerifyClassics examples, axiom audit, run date) — 87 theorems, 87 formalised, 104 formal proofs
PASS R13 desktop graph geometry (LAYOUT glyph boxes + 2-unit margin, zero curve crossings, >=11px titles at 804px, canvas paint order labels last) — counts={'a_outside': 0, 'b_overlap': 0, 'c_core': 0, 'd_edge_label': 0, 'e_edge_overlap': 0, 'f_curve_crossings': 74}; banach-fixed-point->c-cont crosses c-limit; banach-fixed-point->geom-sum crosses crt; bernoulli-inequality->c-induct crosses c-prime; burnside-lemma->lagrange-group crosses flt-four; cayley-hamilton->c-linalg crosses eisenstein-criterion
PASS R14 graph + inspector interactivity present (canvas, mirror keyboard list, cones, pin-path, 7 tabs, levels, query box, filters) — 57 fragments + 7 tabs + levels ok
PASS R15 field-filter parity (options derived from the model: set equality, "All areas" first, model == page, both selects agree) — 87 fields, options == model fields ['Number theory', 'Algebra & series', 'Geometry', 'Combinatorics', 'Set theory & logic', 'Analysis']
PASS R16 narrow portrait layout (zero hard geometry violations, >=11px titles at 350px, aspect-fit stage, scroll pass-through) — counts={'a_outside': 0, 'b_overlap': 0, 'c_core': 0, 'd_edge_label': 0, 'e_edge_overlap': 0, 'f_curve_crossings': 221}; abel-summation->geom-sum crosses de-moivre-theorem; abel-summation->sum crosses angle-sum; abel-summation->sum crosses de-moivre-theorem; abel-summation->sum crosses geom-sum; abel-summation->sum crosses pythagoras
PASS R17 Research Lab segregation + honesty (disjoint ids, counts exclude preprints, banner verbatim, per-item chips + statements, quarantine regexes, RL-036 failure stated) — 105 preprints, 12 with Lean bundles, 0 human-refereed
PASS R33 SI Facts lazy asset (135 facts chronological, FACT-063 canonical)
PASS R18 AI/SI Breakthroughs guards (schema, two distinct sources, status enum, sourced numbers, Banzai bubbles verbatim, segregation, no proof language) — 26 breakthroughs, bubbles verbatim, sources linked
PASS R19 six-layer evidence derivations recomputed (layers, strength, depth, gate, ticker/trust) — 87 theorems recomputed, ticker/trust match
PASS R20 Established gate integrity in rendered data — gate counts {'ESTABLISHED': 87, 'UNDER_CHALLENGE': 0, 'NOT_ESTABLISHED': 0}
PASS R21 graph structural contract + cones vs Python BFS + concept-link hierarchy (Cycle 24 Inc 3) — cones + pin rows match BFS
PASS R22 View-in-Lean links pinned + Lean Centre queue — 108 queue rows, all permalinks pinned
PASS R23 query engine catalogue + Node suites + queue embed + Inc 3 derived resolution (Cycle 24 Inc 3) — catalogue + 6 Node suites pass; every theorem resolves from an unaccented query; qLandmarks/qKnockout agree with the graph
PASS R24 light-mode WCAG AA contrast + toggle persistence — all light pairs >= 4.5
PASS R25 Cycle 21 Part A live-test fix bundle — focus/search/refit/hash/evidence/redraw/copy guards pass
PASS R26 Cycle 22 paths/clusters/polish bundle — stepper+clusters+companion pass; synthetic30 f={'desktop': 86, 'narrow': 220}
PASS R27 Cycle 22 live-fix init-order counter/cluster refresh contract — counter/chips/mirror consistent pre+post init, toggles/search/filter refresh, deferred layout ok
PASS R28a knockout blast radius == model BFS + caveat + collapse-all (Cycle 23) — JS blastRadius matches Python BFS for bezout=28, completeness=17, cantor=0, well-ordering=30, c-contra=49, c-div=32, sqrt2=1, fta=14
PASS R28b proof route comparator data + badge honesty (Cycle 23) — routes == model proofs for all theorems (31 multi-route), verified flags re-derived, badge strings + WS-D checker pass
PASS R28c Beginner's Guide Learn: symbol coverage, example occurrence, links, truth bar (Cycle 23) — 95 model symbols covered, 152 theorem links resolve, examples occur, negation intact, exercise arithmetic recomputed
PASS R28d L4 attestation rule: shipped tree cannot self-certify (Cycle 23) — example attestation unconfirmed, L4 present only for 4 community-certified landmark(s) (absent for all other theorems), replay script + break-tests pass
PASS R29 copyright/licence footer + Contribute form + truth bar (Cycle 24 Inc 1) — footer copyright/public-math notice verbatim, Contribute form URL + terms present, zero affirmative 'human checked' claims
PASS R30 community-certification L3/L4 honesty + RH deepening + pilot-title ban + route-card strip (Cycle 24 Inc 2-3) — 4 community theorems carry the not-locally-checked boundary; RH L3 verified fragments present; zero affirmative 'human checked' in RH L3
PASS R31 Batch A honesty fragments + citation + tab cue + glossary (Cycle 24 Inc 3) — six Batch A honesty notes verbatim; citation format exact; tab fade + Inc 3 glossary present
PASS R32 Inc 4 honesty fragments + Banzai cut-out (Cycle 24 Inc 4) — PNT/Dirichlet honesty notes verbatim; Banzai is the transparent cut-out (no white box, no plate)
PASS R34 Theme Increment integrity (Cycle 24 Theme) — Observatory tokens pinned, offline, reduced-motion, micro-arcs/orbits from model data, layout untouched
LOADMAX load1max=3.87 cores=4 (R35 harness run)
PASS R35 load-time execution guard (Cycle 24 Theme live-check fix) — page executes clean (0 pageerrors, every card/chip/link lands, filters+Ask+deep links ok); weight 2032704B of 2600000B budget (headroom 567296B); perf settle=1010ms firstPaint=452ms tab=120ms detail=375ms frame=6.22ms
PASS R36 design-token integrity (Revamp U1) — strict inventory 0 unallowlisted (sources + compiled); contrast v2 pass; Lab quarantine dashed amber, zero cyan/phosphor; grid alpha <=0.04; backdrop rationed
PASS R37 navigation shell geometry (Revamp U1) — all 13 sections top-level in desktop rail (wraps) and phone bottom bar (scrolls, 48px targets, 72px clearance); no More menu; SI Facts own place
PASS R43 scroll-reachability occlusion invariants (RSI-49 v2) — clearance 72px >= bar 66px; toolbar never fixed; mirror sr-only 1px; footer cleared (adjudicated invariants)
FAIL R40 performance engine structure (Revamp U1) — R40 harness run failed rc=1: leLoad (node:internal/modules/cjs/loader:261:19)
    at Module.executeUserEntryPoint [as runMain] (node:internal/modules/run_main:154:5)
    at node:internal/main/run_main_module:33:47 {
  errno: -2,
  code: 'ENOENT',
  syscall: 'open',
  path: 'generated-prototype-v44.html.tmp'
}

Node.js v24.22.1

PASS R40-IDX boot indexes recomputed (Revamp U1) — adjacency/cones/depth/facets/era/tokenIndex exactly match independent Python recomputation from the model
PASS R38 Layered Proof Sheet (Revamp U2) — sheet Big Idea->Watch->Dial->Formal; Trust Pill + decoder + drawer present; 7-tab inspector retired; paused Home markup absent; Full Map button visible
PASS R39 Local Constellation parity (Revamp U2) — Built on/Current/Unlocks + Knockout caveat + Pin-a-Path consume U1 indexes; Bézout cone 28 recomputed from model dependencies
PASS R42 Watch-the-proof locks (Revamp U2) — data-videos [] (Option A: hosting unauthorised); slot + renderer locks present; zero cards, zero dead buttons
PASS R47 Monograph Phase 1 (v30) — catalogue 42 model-order rows; masthead/ledger/facets; no observatory; Banzai excluded from header+catalogue; figures provenance/alt/SVG; print stylesheet
PASS R48 Monograph Phase 2 + fixes + Tier 1 figures (v31) — light default + explicit toggle; serif title; bottom nav parity; axioms table; Lab/Verification restyle; 6 Tier 1 figures
PASS R49 Monograph Phase 3 + Tier 2 figures (v32) — Briefings/Learn mastheads + derived ledgers; hairline/serif CSS; no Banzai/observatory chrome; 11 Tier 2 exact figures, registry 87 unique
PASS R50 Lab105 Established87 Weil StudySheet print figures — Lab 105 unrefereed + RL-038 fix; Established 87 (Weil, Betti excluded); figures 87/87; blueprint palette + rain alphas; print exact values + light cascade; Study Sheet guarded print
PASS R51 v35 lossless string interning — table 1126 strings, 3530 refs, saving 357324B vs uninterned PROOFS; expansion sentinel-free, counts unchanged
PASS R52 Lab SVG bounds + Lean pins (v44 RL-060..105) — RL-050..105 SVG coords in viewBox; EMO-3/5/6 labels; table-layer Lean SHA pins; RL-060..105 hand-proof only
    BRIDGE-EXEC gz disabled=false value=prime items=20 status="20 shown of 596 matches (5000 indexed), 2.3ms." OK
    BRIDGE-EXEC fallback disabled=false value=prime items=20 status="20 shown of 596 matches (5000 indexed), 2.2ms." OK
PASS R53 Tier I Mathlib Index (5000, Apache-only, lazy gz, segregated, sabotage 13/13) — 5000 entries exact-keys audited=false tier=I Apache-2.0 copyright headers, manifest sha/sizes/files, gz roundtrip<=250KB, notices full Apache+Perseus+Joyce+4(b), sabotage 13/13

RESULT: 1 FAILING CHECK(S): ['R40 performance engine structure (Revamp U1)']

```

## BL-V44-2 verbatim rebuild2.log (889B sha256=eae81a86c3477d6bcd77d69f952d87399fe6edfa1c6616bdc07537672e0a6369)
```
Interned strings: 1126 refs: 3530
Back-nav fix (§19.1) confirmed present in template — not re-applied.
  [skip card MN id: already applied]
  [skip detail MN id: already applied]
v6 fixes confirmed in generated output (scroll restoration + evidence wrap).
v7 fix confirmed in generated output (lean code block wrap).
U1 MOUNT_EXPECT: {'explore': {'sel': '.card', 'count': 87}, 'journey': {'sel': '.guided-path', 'count': 3}, 'learn': {'sel': '[id^="learn-part"]', 'count': 4}, 'lean': {'sel': '.term', 'count': 4}, 'lab': {'sel': '.lab-card', 'count': 105}, 'ai': {'sel': '.ai-card', 'count': 26}, 'contribute': {'sel': '.contrib-card', 'count': 4}, 'phys_bridge': {'sel': '.phys-card', 'count': 1}}
Monograph catalogue rows: 87 figures: 87
U2 decoder symbols: 152 videos: 0
WROTE generated-prototype-v44.html.tmp (2032704 bytes; 2007514 chars)
SKIP-SUITE: tmp left for byte comparison

```

## BL-V44-2 verbatim rebuild3.log (889B sha256=eae81a86c3477d6bcd77d69f952d87399fe6edfa1c6616bdc07537672e0a6369)
```
Interned strings: 1126 refs: 3530
Back-nav fix (§19.1) confirmed present in template — not re-applied.
  [skip card MN id: already applied]
  [skip detail MN id: already applied]
v6 fixes confirmed in generated output (scroll restoration + evidence wrap).
v7 fix confirmed in generated output (lean code block wrap).
U1 MOUNT_EXPECT: {'explore': {'sel': '.card', 'count': 87}, 'journey': {'sel': '.guided-path', 'count': 3}, 'learn': {'sel': '[id^="learn-part"]', 'count': 4}, 'lean': {'sel': '.term', 'count': 4}, 'lab': {'sel': '.lab-card', 'count': 105}, 'ai': {'sel': '.ai-card', 'count': 26}, 'contribute': {'sel': '.contrib-card', 'count': 4}, 'phys_bridge': {'sel': '.phys-card', 'count': 1}}
Monograph catalogue rows: 87 figures: 87
U2 decoder symbols: 152 videos: 0
WROTE generated-prototype-v44.html.tmp (2032704 bytes; 2007514 chars)
SKIP-SUITE: tmp left for byte comparison

```

## BL-V44-2 verbatim preflight-v44.log (429511B sha256=c39dca802399a77c8b8740cbfabe337f01654b167e2e825927f06b514dc4f6f9)
```
LAUNCH-QUIET load1=2.09 cores=4
LOADSTAMP load1=2.09 cores=4 step=model suite (T1-T19)
MIDRUN-WATCHDOG step=model suite (T1-T19) maxload1=2.09 thresh=12 sustain=180s verdict=clean
PASS T4a no duplicate IDs — 975 ids, 975 unique
PASS T4b every MN- reference resolves — missing: []
PASS T4c no duplicate contributor names — 111 contributors, names unique
PASS T1 every edge has a resolvable source — 190 edges, 0 without a source
PASS T2 at least one theorem→theorem edge — 101 found: ['MN-DEP-000008', 'MN-DEP-000011', 'MN-DEP-000012', 'MN-DEP-000013', 'MN-DEP-000015', 'MN-DEP-000028', 'MN-DEP-000029', 'MN-DEP-000030', 'MN-DEP-000031', 'MN-DEP-000033', 'MN-DEP-000034', 'MN-DEP-000036', 'MN-DEP-000041', 'MN-DEP-000045', 'MN-DEP-000047', 'MN-DEP-000048', 'MN-DEP-000050', 'MN-DEP-000051', 'MN-DEP-000052', 'MN-DEP-000053', 'MN-DEP-000054', 'MN-DEP-000055', 'MN-DEP-000056', 'MN-DEP-000060', 'MN-DEP-000061', 'MN-DEP-000062', 'MN-DEP-000064', 'MN-DEP-000065', 'MN-DEP-000067', 'MN-DEP-000069', 'MN-DEP-000070', 'MN-DEP-000073', 'MN-DEP-000076', 'MN-DEP-000079', 'MN-DEP-000082', 'MN-DEP-000083', 'MN-DEP-000087', 'MN-DEP-000088', 'MN-DEP-000090', 'MN-DEP-000092', 'MN-DEP-000093', 'MN-DEP-000094', 'MN-DEP-000096', 'MN-DEP-000097', 'MN-DEP-000098', 'MN-DEP-000101', 'MN-DEP-000102', 'MN-DEP-000103', 'MN-DEP-000105', 'MN-DEP-000108', 'MN-DEP-000109', 'MN-DEP-000112', 'MN-DEP-000113', 'MN-DEP-000114', 'MN-DEP-000116', 'MN-DEP-000117', 'MN-DEP-000118', 'MN-DEP-000121', 'MN-DEP-000122', 'MN-DEP-000125', 'MN-DEP-000126', 'MN-DEP-000127', 'MN-DEP-000129', 'MN-DEP-000131', 'MN-DEP-000132', 'MN-DEP-000135', 'MN-DEP-000136', 'MN-DEP-000137', 'MN-DEP-000138', 'MN-DEP-000139', 'MN-DEP-000140', 'MN-DEP-000142', 'MN-DEP-000145', 'MN-DEP-000148', 'MN-DEP-000152', 'MN-DEP-000157', 'MN-DEP-000161', 'MN-DEP-000162', 'MN-DEP-000163', 'MN-DEP-000164', 'MN-DEP-000165', 'MN-DEP-000166', 'MN-DEP-000167', 'MN-DEP-000168', 'MN-DEP-000169', 'MN-DEP-000170', 'MN-DEP-000171', 'MN-DEP-000173', 'MN-DEP-000174', 'MN-DEP-000175', 'MN-DEP-000176', 'MN-DEP-000177', 'MN-DEP-000178', 'MN-DEP-000183', 'MN-DEP-000184', 'MN-DEP-000185', 'MN-DEP-000186', 'MN-DEP-000187', 'MN-DEP-000188', 'MN-DEP-000189', 'MN-DEP-000190']
PASS T3 two-source rule MN-THM-000001 (PROVED) — 5 independent parties: ['Euclid / Heath-Joyce edition', 'Euler / St. Petersburg Academy', 'Fürstenberg / American Mathematical Monthly', 'Mathlib community', 'ProofWiki community']
PASS T3 two-source rule MN-THM-000002 (PROVED) — 5 independent parties: ['Aristotle / Jenkinson translation', 'Aristotle / Loeb-Thomas edition', 'Corry / Tel Aviv University', 'Euclidean tradition / Heiberg edition', 'Mathlib community']
PASS T3 two-source rule MN-THM-000003 (PROVED) — 4 independent parties: ['Mathlib community', 'OpenStax / Strang & Herman', 'Oscar Levin / OpenMathBooks', 'UT Austin course text']
PASS T3 two-source rule MN-THM-000004 (PROVED) — 3 independent parties: ['Euclid / Heath-Joyce edition', 'Mathlib community', 'Todhunter edition (independent edition from Heath-Joyce)']
PASS T3 two-source rule MN-THM-000005 (PROVED) — 3 independent parties: ['Euclid / Heath-Joyce edition', 'Gauss', 'Mathlib community']
PASS T3 two-source rule MN-THM-000006 (PROVED) — 4 independent parties: ['Euclid / Heath-Joyce edition', 'Euclid / Heath-Perseus edition', 'Mathlib community', 'ProofWiki community']
PASS T3 two-source rule MN-THM-000007 (PROVED) — 4 independent parties: ['Mathlib community', 'ProofWiki community', 'University of Southampton (course material)', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000008 (PROVED) — 4 independent parties: ['Keith Conrad, University of Connecticut (course material)', 'Mathlib community', 'ProofWiki community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000009 (PROVED) — 3 independent parties: ['Euclid / Heath-Joyce edition', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000010 (PROVED) — 3 independent parties: ['Euclid / Heath-Joyce edition', 'Mathlib community', 'OpenStax / Strang & Herman']
PASS T3 two-source rule MN-THM-000011 (PROVED) — 3 independent parties: ['Mathlib community', 'University of Louisiana / Ilioaea', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000012 (PROVED) — 3 independent parties: ['Mathlib community', 'OpenStax', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000013 (PROVED) — 4 independent parties: ['Georg Cantor / Jahresbericht DMV', 'Mathlib community', 'NYU / Cian Dorr', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000014 (PROVED) — 4 independent parties: ['Mathlib community', 'OpenStax', 'Wikipedia community', 'Wolfram MathWorld / Eric W. Weisstein']
PASS T3 two-source rule MN-THM-000015 (PROVED) — 3 independent parties: ['Brilliant', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000016 (PROVED) — 4 independent parties: ['Bernard Bolzano / DML-CZ (Czech Digital Mathematics Library)', 'Mathlib community', 'UCLA (MATH 131BH course notes)', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000017 (PROVED) — 3 independent parties: ['LibreTexts / Poritz', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000018 (PROVED) — 3 independent parties: ['Brilliant', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000019 (PROVED) — 3 independent parties: ['Keith Conrad, University of Connecticut (course material)', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000020 (PROVED) — 4 independent parties: ['Encyclopaedia Britannica', 'Mathlib community', 'OpenStax', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000021 (PROVED) — 4 independent parties: ['LibreTexts / Baraniuk (Rice University)', 'MIT OpenCourseWare', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000022 (PROVED) — 3 independent parties: ['Brilliant', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000023 (PROVED) — 3 independent parties: ['Andrew Lutz / University of Oklahoma', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000024 (PROVED) — 3 independent parties: ['LibreTexts / Dumas & McCarthy', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000025 (PROVED) — 3 independent parties: ['LibreTexts / Zakon', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000026 (PROVED) — 3 independent parties: ['LibreTexts / Boman & Rogers', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000027 (PROVED) — 4 independent parties: ['ChiliMath', 'Khan Academy', 'Mathlib community', 'Mizar Mathematical Library']
PASS T3 two-source rule MN-THM-000028 (PROVED) — 3 independent parties: ['Mathlib community', 'OpenStax / Strang & Herman', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000029 (PROVED) — 3 independent parties: ['Mathlib community', 'OpenStax / Strang & Herman', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000030 (PROVED) — 3 independent parties: ['Mathlib community', 'OpenStax / Strang & Herman', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000031 (PROVED) — 4 independent parties: ['LibreTexts / Hutchinson', 'Mathlib community', 'University of Massachusetts Boston', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000032 (PROVED) — 11 independent parties: ['Andrew Sutherland (MIT)', 'Andrew Sutherland (schoenfeld-rh-lean)', 'Clay Mathematics Institute', 'Lean FRO + Mathlib Initiative', 'Levent Alpöge (Anthropic)', 'Lowell Schoenfeld (Mathematics of Computation)', 'Luke Sernau / Anthropic (grh-lean)', 'Mathlib community', 'Michael Rubinstein (University of Waterloo)', 'Wikipedia community', 'kimihiro64 (Robin1984 formalisation)']
PASS T3 two-source rule MN-THM-000033 (PROVED) — 5 independent parties: ['Anthropic', 'Kevin Buzzard / Imperial College London', 'Mathlib community', 'Papex', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000034 (PROVED) — 6 independent parties: ['Bruce Kleiner & John Lott (Geometry & Topology)', 'Deep Bhattacharjee', 'FrenzyMath', 'Mathlib community', 'Qin–Liao–Khaitan–Chow (Cornell/UCSD/Princeton PLI)', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000035 (PROVED) — 3 independent parties: ['Kent State University', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000036 (PROVED) — 3 independent parties: ['Mathlib community', 'University of Manchester', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000037 (PROVED) — 3 independent parties: ['Hassler–Hosseinkouchack (arXiv)', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000038 (PROVED) — 3 independent parties: ['Mathlib community', 'University of Connecticut', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000039 (PROVED) — 3 independent parties: ['Broadbent et al. (arXiv)', 'Mathlib community', 'Nonagon Ex Libris']
PASS T3 two-source rule MN-THM-000040 (PROVED) — 3 independent parties: ['Mathlib community', 'University of Montréal', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000041 (PROVED) — 3 independent parties: ['MIT (18.785 Number Theory I)', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000042 (PROVED) — 3 independent parties: ['MIT (18.785 Number Theory I)', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000043 (PROVED) — 3 independent parties: ['Mathlib community', 'Stanford PBC notes', 'Wikipedia']
PASS T3 two-source rule MN-THM-000044 (PROVED) — 3 independent parties: ['Mathlib community', 'Stanford PBC notes', 'Wikipedia']
PASS T3 two-source rule MN-THM-000045 (PROVED) — 3 independent parties: ['ETSU Gardner Dudley notes', 'Mathlib community', 'Wikipedia']
PASS T3 two-source rule MN-THM-000046 (PROVED) — 3 independent parties: ['ETSU Gardner Dudley notes', 'Mathlib community', 'Wikipedia']
PASS T3 two-source rule MN-THM-000047 (PROVED) — 4 independent parties: ['Bary-Soroker and Leher, Tel-Aviv University (arXiv)', 'Keith Conrad, UConn', 'Mathlib community', 'Wikipedia']
PASS T3 two-source rule MN-THM-000048 (PROVED) — 4 independent parties: ['Duke University, Harvey and Gray', 'Louis A. Talman, MSU Denver', 'MacTutor History of Mathematics', 'Mathlib community']
PASS T3 two-source rule MN-THM-000049 (PROVED) — 4 independent parties: ['Georgia Tech lecture notes', 'Jacob Shapiro, Princeton', 'MacTutor History of Mathematics', 'Mathlib community']
PASS T3 two-source rule MN-THM-000050 (PROVED) — 3 independent parties: ['Mathlib community', 'University of Waterloo PMATH351', 'Wikipedia']
PASS T3 two-source rule MN-THM-000051 (PROVED) — 4 independent parties: ['LeanEval (Lean project leaderboard)', "Publications Mathématiques de l'IHÉS (Numdam)", 'formal-arithmetic-geometry/weil-conjectures', 'leanprover/lean-eval (Junyan Xu statement)']
PASS T3 two-source rule MN-THM-000052 (PROVED) — 2 independent parties: ['Lancaster MATH225', 'LibreTexts Judson']
PASS T3 two-source rule MN-THM-000053 (PROVED) — 2 independent parties: ['Wikipedia', 'nLab']
PASS T3 two-source rule MN-THM-000054 (PROVED) — 2 independent parties: ['Lancaster MATH220', 'Wikipedia']
PASS T3 two-source rule MN-THM-000055 (PROVED) — 2 independent parties: ['Dartmouth linear algebra', 'Wikipedia']
PASS T3 two-source rule MN-THM-000056 (PROVED) — 2 independent parties: ['Wikipedia', 'cut-the-knot']
PASS T3 two-source rule MN-THM-000057 (PROVED) — 2 independent parties: ['AMSI', 'Wikipedia']
PASS T3 two-source rule MN-THM-000058 (PROVED) — 2 independent parties: ['Oxford Analysis I (Priestley)', 'Wikipedia']
PASS T3 two-source rule MN-THM-000059 (PROVED) — 2 independent parties: ['Brilliant', 'Wikipedia']
PASS T3 two-source rule MN-THM-000060 (PROVED) — 2 independent parties: ['Wikipedia', 'cut-the-knot']
PASS T3 two-source rule MN-THM-000061 (PROVED) — 2 independent parties: ['Brilliant', 'Number Theory: In Context (Gordon)']
PASS T3 two-source rule MN-THM-000062 (PROVED) — 2 independent parties: ['The Math Doctors', 'Wikipedia']
PASS T3 two-source rule MN-THM-000063 (PROVED) — 2 independent parties: ['Knežević & Savić (Teaching of Mathematics)', 'Wikipedia']
PASS T3 two-source rule MN-THM-000064 (PROVED) — 2 independent parties: ['Mathlib community', 'Wikipedia']
PASS T3 two-source rule MN-THM-000065 (PROVED) — 3 independent parties: ['Mathlib community', 'NIST Digital Library of Mathematical Functions', 'Wikipedia']
PASS T3 two-source rule MN-THM-000066 (PROVED) — 3 independent parties: ['Encyclopedia of Mathematics', 'Mathlib community', 'NIST Digital Library of Mathematical Functions']
PASS T3 two-source rule MN-THM-000067 (PROVED) — 2 independent parties: ['Mathlib community', 'Wikipedia']
PASS T3 two-source rule MN-THM-000068 (PROVED) — 3 independent parties: ['Mathlib community', 'Northeastern University (Dummit notes)', 'Purdue University (Eremenko notes)']
PASS T3 two-source rule MN-THM-000069 (PROVED) — 3 independent parties: ['Mathlib community', 'Wikipedia', 'arXiv (Cameron)']
PASS T3 two-source rule MN-THM-000070 (PROVED) — 2 independent parties: ['Mathlib community', 'Wikipedia']
PASS T3 two-source rule MN-THM-000071 (PROVED) — 2 independent parties: ['Mathlib community', 'Wikipedia']
PASS T3 two-source rule MN-THM-000072 (PROVED) — 2 independent parties: ['Mathlib community', 'Proofs from THE BOOK formalisation (ZIB)']
PASS T3 two-source rule MN-THM-000073 (PROVED) — 3 independent parties: ['Mathlib community', 'University of Pennsylvania (Gressman notes)', 'Wikipedia']
PASS T3 two-source rule MN-THM-000074 (PROVED) — 2 independent parties: ['Mathlib community', 'Wikipedia']
PASS T3 two-source rule MN-THM-000075 (PROVED) — 3 independent parties: ['Mathlib community', 'University of Tennessee (textbook notes)', 'Wikipedia']
PASS T3 two-source rule MN-THM-000076 (PROVED) — 3 independent parties: ['LibreTexts (Cleveland State linear algebra)', 'Mathlib community', 'Wikipedia']
PASS T3 two-source rule MN-THM-000077 (PROVED) — 2 independent parties: ['Mathlib community', 'Newcastle University (HELM / mathcentre)']
PASS T3 two-source rule MN-THM-000078 (PROVED) — 2 independent parties: ['Mathlib community', 'Wikipedia']
PASS T3 two-source rule MN-THM-000079 (PROVED) — 2 independent parties: ['Mathlib community', 'Wikipedia']
PASS T3 two-source rule MN-THM-000080 (PROVED) — 2 independent parties: ['Mathlib community', 'Wikipedia']
PASS T3 two-source rule MN-THM-000081 (PROVED) — 2 independent parties: ['Mathlib community', 'Wikipedia']
PASS T3 two-source rule MN-THM-000082 (PROVED) — 2 independent parties: ['Mathlib community', 'Wikipedia']
PASS T3 two-source rule MN-THM-000083 (PROVED) — 2 independent parties: ['Mathlib community', 'Wikipedia']
PASS T3 two-source rule MN-THM-000084 (PROVED) — 2 independent parties: ['Mathlib community', 'University of Michigan (notes)']
PASS T3 two-source rule MN-THM-000085 (PROVED) — 2 independent parties: ['Mathlib community', 'Wikipedia']
PASS T3 two-source rule MN-THM-000086 (PROVED) — 3 independent parties: ['East Tennessee State University (Fraleigh notes)', 'Mathlib community', 'Wikipedia']
PASS T3 two-source rule MN-THM-000087 (PROVED) — 2 independent parties: ['Mathlib community', 'Wikipedia']
PASS T5a MN-THM-000001 has exactly one main proof — 1 main, 4 total
PASS T5b MN-PRF-000001 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000002 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000003 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000004 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000002 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000005 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000006 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000003 has exactly one main proof — 1 main, 3 total
PASS T5b MN-PRF-000007 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000008 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000009 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000004 has exactly one main proof — 1 main, 3 total
PASS T5b MN-PRF-000010 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000011 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000012 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000005 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000013 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000006 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000014 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000007 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000015 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000008 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000016 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000009 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000017 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000010 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000018 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000011 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000019 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000012 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000020 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000022 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000013 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000021 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000014 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000023 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000024 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000015 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000025 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000026 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000016 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000027 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000028 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000017 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000029 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000030 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000018 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000031 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000032 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000019 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000033 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000034 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000020 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000035 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000036 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000021 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000037 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000038 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000022 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000039 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000040 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000023 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000041 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000042 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000024 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000043 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000044 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000025 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000045 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000046 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000026 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000047 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000048 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000027 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000049 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000050 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000028 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000051 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000052 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000029 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000053 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000054 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000030 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000055 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000056 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000031 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000057 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000058 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000032 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000059 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000033 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000060 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000034 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000061 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000035 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000062 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000063 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000036 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000064 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000065 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000037 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000066 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000067 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000038 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000068 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000069 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000039 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000070 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000071 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000040 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000072 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000073 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000041 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000074 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000075 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000042 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000076 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000077 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000043 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000078 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000044 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000079 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000045 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000080 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000046 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000081 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000047 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000082 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000048 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000083 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000049 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000084 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000050 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000085 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000051 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000086 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000052 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000087 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000053 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000088 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000054 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000089 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000055 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000090 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000056 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000091 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000057 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000092 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000058 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000093 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000059 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000094 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000060 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000095 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000061 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000096 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000062 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000097 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000063 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000098 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000064 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000099 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000065 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000100 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000066 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000101 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000067 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000102 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000068 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000103 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000069 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000104 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000070 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000105 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000071 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000106 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000072 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000107 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000073 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000108 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000074 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000109 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000075 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000110 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000076 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000111 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000077 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000112 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000078 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000113 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000079 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000114 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000080 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000115 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000081 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000116 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000082 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000117 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000083 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000118 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000084 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000119 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000085 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000120 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000086 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000121 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000087 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000122 has own ancestry + 5 evidence dims
PASS T5c no orphan proofs — orphans: []
PASS T6a MN-PRF-000001 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000001 (formal_proof_id=MN-FML-000001, expected one of ['MN-FML-000001'])
PASS T6a MN-PRF-000005 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000002 (formal_proof_id=MN-FML-000002, expected one of ['MN-FML-000002'])
PASS T6a MN-PRF-000007 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000003 (formal_proof_id=MN-FML-000003, expected one of ['MN-FML-000003'])
PASS T6a MN-PRF-000010 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000004 (formal_proof_id=MN-FML-000004, expected one of ['MN-FML-000004', 'MN-FML-000005'])
PASS T6a MN-PRF-000013 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000007 (formal_proof_id=MN-FML-000006, expected one of ['MN-FML-000006'])
PASS T6a MN-PRF-000014 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000008 (formal_proof_id=MN-FML-000007, expected one of ['MN-FML-000007'])
PASS T6a MN-PRF-000015 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000009 (formal_proof_id=MN-FML-000008, expected one of ['MN-FML-000008'])
PASS T6a MN-PRF-000016 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000010 (formal_proof_id=MN-FML-000009, expected one of ['MN-FML-000009'])
PASS T6a MN-PRF-000017 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000011 (formal_proof_id=MN-FML-000010, expected one of ['MN-FML-000010'])
PASS T6a MN-PRF-000018 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000012 (formal_proof_id=MN-FML-000011, expected one of ['MN-FML-000011'])
PASS T6a MN-PRF-000019 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000013 (formal_proof_id=MN-FML-000012, expected one of ['MN-FML-000012'])
PASS T6a MN-PRF-000020 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000014 (formal_proof_id=MN-FML-000013, expected one of ['MN-FML-000013'])
PASS T6a MN-PRF-000021 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000015 (formal_proof_id=MN-FML-000014, expected one of ['MN-FML-000014'])
PASS T6a MN-PRF-000023 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000016 (formal_proof_id=MN-FML-000015, expected one of ['MN-FML-000015'])
PASS T6a MN-PRF-000025 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000017 (formal_proof_id=MN-FML-000016, expected one of ['MN-FML-000016'])
PASS T6a MN-PRF-000027 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000018 (formal_proof_id=MN-FML-000017, expected one of ['MN-FML-000017'])
PASS T6a MN-PRF-000029 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000019 (formal_proof_id=MN-FML-000018, expected one of ['MN-FML-000018'])
PASS T6a MN-PRF-000031 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000020 (formal_proof_id=MN-FML-000019, expected one of ['MN-FML-000019'])
PASS T6a MN-PRF-000033 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000021 (formal_proof_id=MN-FML-000020, expected one of ['MN-FML-000020'])
PASS T6a MN-PRF-000035 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000022 (formal_proof_id=MN-FML-000021, expected one of ['MN-FML-000021', 'MN-FML-000022'])
PASS T6a MN-PRF-000037 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000024 (formal_proof_id=MN-FML-000023, expected one of ['MN-FML-000023'])
PASS T6a MN-PRF-000039 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000025 (formal_proof_id=MN-FML-000024, expected one of ['MN-FML-000024', 'MN-FML-000025'])
PASS T6a MN-PRF-000041 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000027 (formal_proof_id=MN-FML-000026, expected one of ['MN-FML-000026', 'MN-FML-000027'])
PASS T6a MN-PRF-000043 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000029 (formal_proof_id=MN-FML-000028, expected one of ['MN-FML-000028'])
PASS T6a MN-PRF-000045 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000030 (formal_proof_id=MN-FML-000029, expected one of ['MN-FML-000029'])
PASS T6a MN-PRF-000047 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000031 (formal_proof_id=MN-FML-000030, expected one of ['MN-FML-000030'])
PASS T6a MN-PRF-000049 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000032 (formal_proof_id=MN-FML-000031, expected one of ['MN-FML-000031', 'MN-FML-000032'])
PASS T6a MN-PRF-000051 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000034 (formal_proof_id=MN-FML-000033, expected one of ['MN-FML-000033', 'MN-FML-000034'])
PASS T6a MN-PRF-000053 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000036 (formal_proof_id=MN-FML-000035, expected one of ['MN-FML-000035', 'MN-FML-000036'])
PASS T6a MN-PRF-000055 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000038 (formal_proof_id=MN-FML-000037, expected one of ['MN-FML-000037', 'MN-FML-000038'])
PASS T6a MN-PRF-000057 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000040 (formal_proof_id=MN-FML-000039, expected one of ['MN-FML-000039', 'MN-FML-000040'])
PASS T6a MN-PRF-000059 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000042 (formal_proof_id=MN-FML-000041, expected one of ['MN-FML-000041'])
PASS T6a MN-PRF-000060 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000043 (formal_proof_id=MN-FML-000042, expected one of ['MN-FML-000042'])
PASS T6a MN-PRF-000061 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000044 (formal_proof_id=MN-FML-000043, expected one of ['MN-FML-000043'])
PASS T6a MN-PRF-000062 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000045 (formal_proof_id=MN-FML-000044, expected one of ['MN-FML-000044', 'MN-FML-000045'])
PASS T6a MN-PRF-000064 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000047 (formal_proof_id=MN-FML-000046, expected one of ['MN-FML-000046'])
PASS T6a MN-PRF-000066 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000048 (formal_proof_id=MN-FML-000047, expected one of ['MN-FML-000047'])
PASS T6a MN-PRF-000068 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000049 (formal_proof_id=MN-FML-000048, expected one of ['MN-FML-000048'])
PASS T6a MN-PRF-000070 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000050 (formal_proof_id=MN-FML-000049, expected one of ['MN-FML-000049', 'MN-FML-000050', 'MN-FML-000051', 'MN-FML-000052'])
PASS T6a MN-PRF-000072 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000054 (formal_proof_id=MN-FML-000053, expected one of ['MN-FML-000053'])
PASS T6a MN-PRF-000074 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000055 (formal_proof_id=MN-FML-000054, expected one of ['MN-FML-000054', 'MN-FML-000055', 'MN-FML-000056'])
PASS T6a MN-PRF-000076 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000058 (formal_proof_id=MN-FML-000057, expected one of ['MN-FML-000057', 'MN-FML-000058'])
PASS T6a MN-PRF-000078 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000060 (formal_proof_id=MN-FML-000059, expected one of ['MN-FML-000059'])
PASS T6a MN-PRF-000079 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000061 (formal_proof_id=MN-FML-000060, expected one of ['MN-FML-000060', 'MN-FML-000067'])
PASS T6a MN-PRF-000080 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000062 (formal_proof_id=MN-FML-000061, expected one of ['MN-FML-000061'])
PASS T6a MN-PRF-000081 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000063 (formal_proof_id=MN-FML-000062, expected one of ['MN-FML-000062', 'MN-FML-000068'])
PASS T6a MN-PRF-000082 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000064 (formal_proof_id=MN-FML-000063, expected one of ['MN-FML-000063', 'MN-FML-000069'])
PASS T6a MN-PRF-000083 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000065 (formal_proof_id=MN-FML-000064, expected one of ['MN-FML-000064'])
PASS T6a MN-PRF-000084 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000066 (formal_proof_id=MN-FML-000065, expected one of ['MN-FML-000065'])
PASS T6a MN-PRF-000085 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000067 (formal_proof_id=MN-FML-000066, expected one of ['MN-FML-000066', 'MN-FML-000070', 'MN-FML-000071'])
PASS T6a MN-PRF-000086 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000073 (formal_proof_id=MN-FML-000072, expected one of ['MN-FML-000072'])
PASS T6a MN-PRF-000087 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000074 (formal_proof_id=MN-FML-000073, expected one of ['MN-FML-000073'])
PASS T6a MN-PRF-000088 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000075 (formal_proof_id=MN-FML-000074, expected one of ['MN-FML-000074'])
PASS T6a MN-PRF-000089 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000076 (formal_proof_id=MN-FML-000075, expected one of ['MN-FML-000075'])
PASS T6a MN-PRF-000090 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000077 (formal_proof_id=MN-FML-000076, expected one of ['MN-FML-000076'])
PASS T6a MN-PRF-000091 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000078 (formal_proof_id=MN-FML-000077, expected one of ['MN-FML-000077'])
PASS T6a MN-PRF-000092 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000079 (formal_proof_id=MN-FML-000078, expected one of ['MN-FML-000078'])
PASS T6a MN-PRF-000093 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000080 (formal_proof_id=MN-FML-000079, expected one of ['MN-FML-000079'])
PASS T6a MN-PRF-000094 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000081 (formal_proof_id=MN-FML-000080, expected one of ['MN-FML-000080'])
PASS T6a MN-PRF-000095 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000082 (formal_proof_id=MN-FML-000081, expected one of ['MN-FML-000081'])
PASS T6a MN-PRF-000096 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000083 (formal_proof_id=MN-FML-000082, expected one of ['MN-FML-000082'])
PASS T6a MN-PRF-000097 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000084 (formal_proof_id=MN-FML-000083, expected one of ['MN-FML-000083'])
PASS T6a MN-PRF-000098 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000085 (formal_proof_id=MN-FML-000084, expected one of ['MN-FML-000084'])
PASS T6a MN-PRF-000099 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000086 (formal_proof_id=MN-FML-000085, expected one of ['MN-FML-000085'])
PASS T6a MN-PRF-000100 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000087 (formal_proof_id=MN-FML-000086, expected one of ['MN-FML-000086'])
PASS T6a MN-PRF-000101 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000088 (formal_proof_id=MN-FML-000087, expected one of ['MN-FML-000087'])
PASS T6a MN-PRF-000102 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000089 (formal_proof_id=MN-FML-000088, expected one of ['MN-FML-000088'])
PASS T6a MN-PRF-000103 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000090 (formal_proof_id=MN-FML-000089, expected one of ['MN-FML-000089'])
PASS T6a MN-PRF-000104 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000091 (formal_proof_id=MN-FML-000090, expected one of ['MN-FML-000090'])
PASS T6a MN-PRF-000105 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000092 (formal_proof_id=MN-FML-000091, expected one of ['MN-FML-000091'])
PASS T6a MN-PRF-000106 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000093 (formal_proof_id=MN-FML-000092, expected one of ['MN-FML-000092'])
PASS T6a MN-PRF-000107 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000094 (formal_proof_id=MN-FML-000093, expected one of ['MN-FML-000093'])
PASS T6a MN-PRF-000108 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000095 (formal_proof_id=MN-FML-000094, expected one of ['MN-FML-000094'])
PASS T6a MN-PRF-000109 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000096 (formal_proof_id=MN-FML-000095, expected one of ['MN-FML-000095'])
PASS T6a MN-PRF-000110 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000097 (formal_proof_id=MN-FML-000096, expected one of ['MN-FML-000096'])
PASS T6a MN-PRF-000111 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000098 (formal_proof_id=MN-FML-000097, expected one of ['MN-FML-000097'])
PASS T6a MN-PRF-000112 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000099 (formal_proof_id=MN-FML-000098, expected one of ['MN-FML-000098'])
PASS T6a MN-PRF-000113 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000100 (formal_proof_id=MN-FML-000099, expected one of ['MN-FML-000099'])
PASS T6a MN-PRF-000114 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000101 (formal_proof_id=MN-FML-000100, expected one of ['MN-FML-000100'])
PASS T6a MN-PRF-000115 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000102 (formal_proof_id=MN-FML-000101, expected one of ['MN-FML-000101'])
PASS T6a MN-PRF-000116 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000103 (formal_proof_id=MN-FML-000102, expected one of ['MN-FML-000102'])
PASS T6a MN-PRF-000117 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000104 (formal_proof_id=MN-FML-000103, expected one of ['MN-FML-000103'])
PASS T6a MN-PRF-000118 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000105 (formal_proof_id=MN-FML-000104, expected one of ['MN-FML-000104'])
PASS T6a MN-PRF-000119 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000106 (formal_proof_id=MN-FML-000105, expected one of ['MN-FML-000105'])
PASS T6a MN-PRF-000120 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000107 (formal_proof_id=MN-FML-000106, expected one of ['MN-FML-000106'])
PASS T6a MN-PRF-000121 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000108 (formal_proof_id=MN-FML-000107, expected one of ['MN-FML-000107'])
PASS T6a MN-PRF-000122 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000109 (formal_proof_id=MN-FML-000108, expected one of ['MN-FML-000108'])
PASS T6b MN-FML-000001 (proof MN-PRF-000001) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000002 (proof MN-PRF-000005) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000003 (proof MN-PRF-000007) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000004 (proof MN-PRF-000010) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000005 (proof MN-PRF-000010) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000006 (proof MN-PRF-000013) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000007 (proof MN-PRF-000014) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000008 (proof MN-PRF-000015) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000009 (proof MN-PRF-000016) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000010 (proof MN-PRF-000017) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000011 (proof MN-PRF-000018) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000012 (proof MN-PRF-000019) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000013 (proof MN-PRF-000020) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000014 (proof MN-PRF-000021) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000015 (proof MN-PRF-000023) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000016 (proof MN-PRF-000025) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000017 (proof MN-PRF-000027) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000018 (proof MN-PRF-000029) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000019 (proof MN-PRF-000031) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000020 (proof MN-PRF-000033) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000021 (proof MN-PRF-000035) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000022 (proof MN-PRF-000035) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000023 (proof MN-PRF-000037) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000024 (proof MN-PRF-000039) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000025 (proof MN-PRF-000039) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000026 (proof MN-PRF-000041) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000027 (proof MN-PRF-000041) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000028 (proof MN-PRF-000043) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000029 (proof MN-PRF-000045) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000030 (proof MN-PRF-000047) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000031 (proof MN-PRF-000049) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000032 (proof MN-PRF-000049) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000033 (proof MN-PRF-000051) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000034 (proof MN-PRF-000051) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000035 (proof MN-PRF-000053) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000036 (proof MN-PRF-000053) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000037 (proof MN-PRF-000055) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000038 (proof MN-PRF-000055) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000039 (proof MN-PRF-000057) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000040 (proof MN-PRF-000057) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000041 (proof MN-PRF-000059) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000042 (proof MN-PRF-000060) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000043 (proof MN-PRF-000061) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000044 (proof MN-PRF-000062) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000045 (proof MN-PRF-000062) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000046 (proof MN-PRF-000064) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000047 (proof MN-PRF-000066) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000048 (proof MN-PRF-000068) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000049 (proof MN-PRF-000070) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000050 (proof MN-PRF-000070) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000051 (proof MN-PRF-000070) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000052 (proof MN-PRF-000070) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000053 (proof MN-PRF-000072) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000054 (proof MN-PRF-000074) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000055 (proof MN-PRF-000074) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000056 (proof MN-PRF-000074) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000057 (proof MN-PRF-000076) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000058 (proof MN-PRF-000076) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000059 (proof MN-PRF-000078) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000060 (proof MN-PRF-000079) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000061 (proof MN-PRF-000080) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000062 (proof MN-PRF-000081) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000063 (proof MN-PRF-000082) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000064 (proof MN-PRF-000083) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000065 (proof MN-PRF-000084) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000066 (proof MN-PRF-000085) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000067 (proof MN-PRF-000079) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000068 (proof MN-PRF-000081) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000069 (proof MN-PRF-000082) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000070 (proof MN-PRF-000085) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000071 (proof MN-PRF-000085) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000072 (proof MN-PRF-000086) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000073 (proof MN-PRF-000087) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000074 (proof MN-PRF-000088) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000075 (proof MN-PRF-000089) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000076 (proof MN-PRF-000090) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000077 (proof MN-PRF-000091) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000078 (proof MN-PRF-000092) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000079 (proof MN-PRF-000093) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000080 (proof MN-PRF-000094) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000081 (proof MN-PRF-000095) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000082 (proof MN-PRF-000096) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000083 (proof MN-PRF-000097) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000084 (proof MN-PRF-000098) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000085 (proof MN-PRF-000099) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000086 (proof MN-PRF-000100) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000087 (proof MN-PRF-000101) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000088 (proof MN-PRF-000102) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000089 (proof MN-PRF-000103) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000090 (proof MN-PRF-000104) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000091 (proof MN-PRF-000105) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000092 (proof MN-PRF-000106) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000093 (proof MN-PRF-000107) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000094 (proof MN-PRF-000108) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000095 (proof MN-PRF-000109) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000096 (proof MN-PRF-000110) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000097 (proof MN-PRF-000111) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000098 (proof MN-PRF-000112) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000099 (proof MN-PRF-000113) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000100 (proof MN-PRF-000114) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000101 (proof MN-PRF-000115) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000102 (proof MN-PRF-000116) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000103 (proof MN-PRF-000117) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000104 (proof MN-PRF-000118) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000105 (proof MN-PRF-000119) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000106 (proof MN-PRF-000120) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000107 (proof MN-PRF-000121) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000108 (proof MN-PRF-000122) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T7 no NQE / Theorem 8.7 / Jensen stability as content (Jensen's inequality admitted, regex-scoped, sabotage-proved) — counts={'\\bNQE\\b': 0, 'Theorem\\s+8\\.7\\b': 0, 'Jensen\\s+stability': 0, 'Theorem\\s+8(?!\\.\\d|\\d)': 0, 'Nonlinear\\s+Quantum\\s+Extensions': 0, '\\bThm\\.?\\s*8\\.7\\b': 0} self_test=True
PASS T7b no theorem/proof record for NQE
PASS T8 AI-discovery claims require human review or community certification — bad: []
PASS T9a every status_source of MN-THM-000001 actually supports it — 5 sources all support MN-THM-000001
PASS T9a every status_source of MN-THM-000002 actually supports it — 5 sources all support MN-THM-000002
PASS T9a every status_source of MN-THM-000003 actually supports it — 4 sources all support MN-THM-000003
PASS T9a every status_source of MN-THM-000004 actually supports it — 5 sources all support MN-THM-000004
PASS T9a every status_source of MN-THM-000005 actually supports it — 4 sources all support MN-THM-000005
PASS T9a every status_source of MN-THM-000006 actually supports it — 4 sources all support MN-THM-000006
PASS T9a every status_source of MN-THM-000007 actually supports it — 4 sources all support MN-THM-000007
PASS T9a every status_source of MN-THM-000008 actually supports it — 4 sources all support MN-THM-000008
PASS T9a every status_source of MN-THM-000009 actually supports it — 3 sources all support MN-THM-000009
PASS T9a every status_source of MN-THM-000010 actually supports it — 3 sources all support MN-THM-000010
PASS T9a every status_source of MN-THM-000011 actually supports it — 3 sources all support MN-THM-000011
PASS T9a every status_source of MN-THM-000012 actually supports it — 3 sources all support MN-THM-000012
PASS T9a every status_source of MN-THM-000013 actually supports it — 4 sources all support MN-THM-000013
PASS T9a every status_source of MN-THM-000014 actually supports it — 4 sources all support MN-THM-000014
PASS T9a every status_source of MN-THM-000015 actually supports it — 3 sources all support MN-THM-000015
PASS T9a every status_source of MN-THM-000016 actually supports it — 4 sources all support MN-THM-000016
PASS T9a every status_source of MN-THM-000017 actually supports it — 3 sources all support MN-THM-000017
PASS T9a every status_source of MN-THM-000018 actually supports it — 3 sources all support MN-THM-000018
PASS T9a every status_source of MN-THM-000019 actually supports it — 3 sources all support MN-THM-000019
PASS T9a every status_source of MN-THM-000020 actually supports it — 4 sources all support MN-THM-000020
PASS T9a every status_source of MN-THM-000021 actually supports it — 4 sources all support MN-THM-000021
PASS T9a every status_source of MN-THM-000022 actually supports it — 3 sources all support MN-THM-000022
PASS T9a every status_source of MN-THM-000023 actually supports it — 3 sources all support MN-THM-000023
PASS T9a every status_source of MN-THM-000024 actually supports it — 3 sources all support MN-THM-000024
PASS T9a every status_source of MN-THM-000025 actually supports it — 3 sources all support MN-THM-000025
PASS T9a every status_source of MN-THM-000026 actually supports it — 3 sources all support MN-THM-000026
PASS T9a every status_source of MN-THM-000027 actually supports it — 4 sources all support MN-THM-000027
PASS T9a every status_source of MN-THM-000028 actually supports it — 3 sources all support MN-THM-000028
PASS T9a every status_source of MN-THM-000029 actually supports it — 3 sources all support MN-THM-000029
PASS T9a every status_source of MN-THM-000030 actually supports it — 3 sources all support MN-THM-000030
PASS T9a every status_source of MN-THM-000031 actually supports it — 4 sources all support MN-THM-000031
PASS T9a every status_source of MN-THM-000032 actually supports it — 13 sources all support MN-THM-000032
PASS T9a every status_source of MN-THM-000033 actually supports it — 7 sources all support MN-THM-000033
PASS T9a every status_source of MN-THM-000034 actually supports it — 8 sources all support MN-THM-000034
PASS T9a every status_source of MN-THM-000035 actually supports it — 3 sources all support MN-THM-000035
PASS T9a every status_source of MN-THM-000036 actually supports it — 3 sources all support MN-THM-000036
PASS T9a every status_source of MN-THM-000037 actually supports it — 3 sources all support MN-THM-000037
PASS T9a every status_source of MN-THM-000038 actually supports it — 3 sources all support MN-THM-000038
PASS T9a every status_source of MN-THM-000039 actually supports it — 3 sources all support MN-THM-000039
PASS T9a every status_source of MN-THM-000040 actually supports it — 3 sources all support MN-THM-000040
PASS T9a every status_source of MN-THM-000041 actually supports it — 3 sources all support MN-THM-000041
PASS T9a every status_source of MN-THM-000042 actually supports it — 3 sources all support MN-THM-000042
PASS T9a every status_source of MN-THM-000043 actually supports it — 3 sources all support MN-THM-000043
PASS T9a every status_source of MN-THM-000044 actually supports it — 3 sources all support MN-THM-000044
PASS T9a every status_source of MN-THM-000045 actually supports it — 3 sources all support MN-THM-000045
PASS T9a every status_source of MN-THM-000046 actually supports it — 3 sources all support MN-THM-000046
PASS T9a every status_source of MN-THM-000047 actually supports it — 4 sources all support MN-THM-000047
PASS T9a every status_source of MN-THM-000048 actually supports it — 4 sources all support MN-THM-000048
PASS T9a every status_source of MN-THM-000049 actually supports it — 4 sources all support MN-THM-000049
PASS T9a every status_source of MN-THM-000050 actually supports it — 3 sources all support MN-THM-000050
PASS T9a every status_source of MN-THM-000051 actually supports it — 4 sources all support MN-THM-000051
PASS T9a every status_source of MN-THM-000052 actually supports it — 2 sources all support MN-THM-000052
PASS T9a every status_source of MN-THM-000053 actually supports it — 2 sources all support MN-THM-000053
PASS T9a every status_source of MN-THM-000054 actually supports it — 2 sources all support MN-THM-000054
PASS T9a every status_source of MN-THM-000055 actually supports it — 2 sources all support MN-THM-000055
PASS T9a every status_source of MN-THM-000056 actually supports it — 2 sources all support MN-THM-000056
PASS T9a every status_source of MN-THM-000057 actually supports it — 2 sources all support MN-THM-000057
PASS T9a every status_source of MN-THM-000058 actually supports it — 2 sources all support MN-THM-000058
PASS T9a every status_source of MN-THM-000059 actually supports it — 2 sources all support MN-THM-000059
PASS T9a every status_source of MN-THM-000060 actually supports it — 2 sources all support MN-THM-000060
PASS T9a every status_source of MN-THM-000061 actually supports it — 2 sources all support MN-THM-000061
PASS T9a every status_source of MN-THM-000062 actually supports it — 2 sources all support MN-THM-000062
PASS T9a every status_source of MN-THM-000063 actually supports it — 2 sources all support MN-THM-000063
PASS T9a every status_source of MN-THM-000064 actually supports it — 2 sources all support MN-THM-000064
PASS T9a every status_source of MN-THM-000065 actually supports it — 3 sources all support MN-THM-000065
PASS T9a every status_source of MN-THM-000066 actually supports it — 3 sources all support MN-THM-000066
PASS T9a every status_source of MN-THM-000067 actually supports it — 2 sources all support MN-THM-000067
PASS T9a every status_source of MN-THM-000068 actually supports it — 3 sources all support MN-THM-000068
PASS T9a every status_source of MN-THM-000069 actually supports it — 3 sources all support MN-THM-000069
PASS T9a every status_source of MN-THM-000070 actually supports it — 2 sources all support MN-THM-000070
PASS T9a every status_source of MN-THM-000071 actually supports it — 2 sources all support MN-THM-000071
PASS T9a every status_source of MN-THM-000072 actually supports it — 2 sources all support MN-THM-000072
PASS T9a every status_source of MN-THM-000073 actually supports it — 3 sources all support MN-THM-000073
PASS T9a every status_source of MN-THM-000074 actually supports it — 2 sources all support MN-THM-000074
PASS T9a every status_source of MN-THM-000075 actually supports it — 3 sources all support MN-THM-000075
PASS T9a every status_source of MN-THM-000076 actually supports it — 3 sources all support MN-THM-000076
PASS T9a every status_source of MN-THM-000077 actually supports it — 2 sources all support MN-THM-000077
PASS T9a every status_source of MN-THM-000078 actually supports it — 2 sources all support MN-THM-000078
PASS T9a every status_source of MN-THM-000079 actually supports it — 2 sources all support MN-THM-000079
PASS T9a every status_source of MN-THM-000080 actually supports it — 2 sources all support MN-THM-000080
PASS T9a every status_source of MN-THM-000081 actually supports it — 2 sources all support MN-THM-000081
PASS T9a every status_source of MN-THM-000082 actually supports it — 2 sources all support MN-THM-000082
PASS T9a every status_source of MN-THM-000083 actually supports it — 2 sources all support MN-THM-000083
PASS T9a every status_source of MN-THM-000084 actually supports it — 2 sources all support MN-THM-000084
PASS T9a every status_source of MN-THM-000085 actually supports it — 2 sources all support MN-THM-000085
PASS T9a every status_source of MN-THM-000086 actually supports it — 3 sources all support MN-THM-000086
PASS T9a every status_source of MN-THM-000087 actually supports it — 2 sources all support MN-THM-000087
PASS T9a2 source MN-SRC-000001 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000002 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000003 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000004 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000005 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000006 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000007 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000008 supports_theorems reciprocated by each theorem's status_sources — 50 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000009 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000010 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000011 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000012 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000013 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000014 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000015 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000016 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000017 supports_theorems reciprocated by each theorem's status_sources — 2 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000018 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000019 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000020 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000021 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000022 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000023 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000024 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000025 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000026 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000027 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000028 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000029 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000030 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000031 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000032 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000033 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000034 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000035 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000036 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000037 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000038 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000039 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000040 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000041 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000042 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000043 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000044 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000045 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000046 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000047 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000048 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000049 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000050 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000051 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000052 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000053 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000054 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000055 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000056 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000057 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000058 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000059 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000060 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000061 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000062 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000063 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000064 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000065 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000066 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000067 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000068 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000069 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000070 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000071 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000072 supports_theorems reciprocated by each theorem's status_sources — 2 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000073 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000074 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000075 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000076 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000077 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000078 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000079 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000080 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000081 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000082 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000083 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000084 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000085 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000086 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000087 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000088 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000089 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000090 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000091 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000092 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000093 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000094 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000095 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000096 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000097 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000098 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000099 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000100 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000101 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000102 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000103 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000104 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000105 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000106 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000107 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000108 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000109 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000110 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000111 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000112 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000113 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000114 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000115 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000116 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000117 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000118 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000119 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000120 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000121 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000122 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000123 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000124 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000125 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000126 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000127 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000128 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000129 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000130 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000131 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000132 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000133 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000134 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000135 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000136 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000137 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000138 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000139 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000140 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000141 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000142 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000143 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000144 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000145 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000146 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000147 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000148 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000149 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000150 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000151 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000152 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000153 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000154 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000155 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000156 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000157 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000158 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000159 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000160 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000161 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000162 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000163 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000164 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000165 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000166 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000167 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000168 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000169 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000170 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000171 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000172 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000173 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000174 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000175 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000176 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000177 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000178 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000179 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000180 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000181 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000182 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000183 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000184 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000185 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000186 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000187 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000188 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000189 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000190 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000191 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000192 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000193 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000194 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000195 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000196 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000197 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000198 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000199 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000200 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000201 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000202 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000203 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000204 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000205 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000206 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000207 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000208 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000209 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000210 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000211 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000212 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000213 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000214 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000215 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000216 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000217 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000218 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000219 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000220 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000221 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000222 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000223 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9b verified formal proof MN-FML-000001 has a passing MN-VRF — logs=['MN-VRF-000001'] latest=success
PASS T9b verified formal proof MN-FML-000002 has a passing MN-VRF — logs=['MN-VRF-000002'] latest=success
PASS T9b verified formal proof MN-FML-000003 has a passing MN-VRF — logs=['MN-VRF-000003'] latest=success
PASS T9b verified formal proof MN-FML-000004 has a passing MN-VRF — logs=['MN-VRF-000004'] latest=success
PASS T9b verified formal proof MN-FML-000005 has a passing MN-VRF — logs=['MN-VRF-000005'] latest=success
PASS T9b verified formal proof MN-FML-000006 has a passing MN-VRF — logs=['MN-VRF-000007'] latest=success
PASS T9b verified formal proof MN-FML-000007 has a passing MN-VRF — logs=['MN-VRF-000008'] latest=success
PASS T9b verified formal proof MN-FML-000008 has a passing MN-VRF — logs=['MN-VRF-000009'] latest=success
PASS T9b verified formal proof MN-FML-000009 has a passing MN-VRF — logs=['MN-VRF-000010'] latest=success
PASS T9b verified formal proof MN-FML-000010 has a passing MN-VRF — logs=['MN-VRF-000011'] latest=success
PASS T9b verified formal proof MN-FML-000011 has a passing MN-VRF — logs=['MN-VRF-000012'] latest=success
PASS T9b verified formal proof MN-FML-000012 has a passing MN-VRF — logs=['MN-VRF-000013'] latest=success
PASS T9b verified formal proof MN-FML-000013 has a passing MN-VRF — logs=['MN-VRF-000014'] latest=success
PASS T9b verified formal proof MN-FML-000014 has a passing MN-VRF — logs=['MN-VRF-000015'] latest=success
PASS T9b verified formal proof MN-FML-000015 has a passing MN-VRF — logs=['MN-VRF-000016'] latest=success
PASS T9b verified formal proof MN-FML-000016 has a passing MN-VRF — logs=['MN-VRF-000017'] latest=success
PASS T9b verified formal proof MN-FML-000017 has a passing MN-VRF — logs=['MN-VRF-000018'] latest=success
PASS T9b verified formal proof MN-FML-000018 has a passing MN-VRF — logs=['MN-VRF-000019'] latest=success
PASS T9b verified formal proof MN-FML-000019 has a passing MN-VRF — logs=['MN-VRF-000020'] latest=success
PASS T9b verified formal proof MN-FML-000020 has a passing MN-VRF — logs=['MN-VRF-000021'] latest=success
PASS T9b verified formal proof MN-FML-000021 has a passing MN-VRF — logs=['MN-VRF-000022'] latest=success
PASS T9b verified formal proof MN-FML-000022 has a passing MN-VRF — logs=['MN-VRF-000023'] latest=success
PASS T9b verified formal proof MN-FML-000023 has a passing MN-VRF — logs=['MN-VRF-000024'] latest=success
PASS T9b verified formal proof MN-FML-000024 has a passing MN-VRF — logs=['MN-VRF-000025'] latest=success
PASS T9b verified formal proof MN-FML-000025 has a passing MN-VRF — logs=['MN-VRF-000026'] latest=success
PASS T9b verified formal proof MN-FML-000026 has a passing MN-VRF — logs=['MN-VRF-000027'] latest=success
PASS T9b verified formal proof MN-FML-000027 has a passing MN-VRF — logs=['MN-VRF-000028'] latest=success
PASS T9b verified formal proof MN-FML-000028 has a passing MN-VRF — logs=['MN-VRF-000029'] latest=success
PASS T9b verified formal proof MN-FML-000029 has a passing MN-VRF — logs=['MN-VRF-000030'] latest=success
PASS T9b verified formal proof MN-FML-000030 has a passing MN-VRF — logs=['MN-VRF-000031'] latest=success
PASS T9b verified formal proof MN-FML-000031 has a passing MN-VRF — logs=['MN-VRF-000032'] latest=success
PASS T9b verified formal proof MN-FML-000032 has a passing MN-VRF — logs=['MN-VRF-000033'] latest=success
PASS T9b verified formal proof MN-FML-000033 has a passing MN-VRF — logs=['MN-VRF-000034'] latest=success
PASS T9b verified formal proof MN-FML-000034 has a passing MN-VRF — logs=['MN-VRF-000035'] latest=success
PASS T9b verified formal proof MN-FML-000035 has a passing MN-VRF — logs=['MN-VRF-000036'] latest=success
PASS T9b verified formal proof MN-FML-000036 has a passing MN-VRF — logs=['MN-VRF-000037'] latest=success
PASS T9b verified formal proof MN-FML-000037 has a passing MN-VRF — logs=['MN-VRF-000038'] latest=success
PASS T9b verified formal proof MN-FML-000038 has a passing MN-VRF — logs=['MN-VRF-000039'] latest=success
PASS T9b verified formal proof MN-FML-000039 has a passing MN-VRF — logs=['MN-VRF-000040'] latest=success
PASS T9b verified formal proof MN-FML-000040 has a passing MN-VRF — logs=['MN-VRF-000041'] latest=success
PASS T9b verified formal proof MN-FML-000041 has a passing MN-VRF — logs=['MN-VRF-000042'] latest=success
PASS T9b verified formal proof MN-FML-000042 has a passing MN-VRF — logs=['MN-VRF-000043'] latest=success
PASS T9b verified formal proof MN-FML-000043 has a passing MN-VRF — logs=['MN-VRF-000044'] latest=success
PASS T9b verified formal proof MN-FML-000044 has a passing MN-VRF — logs=['MN-VRF-000045'] latest=success
PASS T9b verified formal proof MN-FML-000045 has a passing MN-VRF — logs=['MN-VRF-000046'] latest=success
PASS T9b verified formal proof MN-FML-000046 has a passing MN-VRF — logs=['MN-VRF-000047'] latest=success
PASS T9b verified formal proof MN-FML-000047 has a passing MN-VRF — logs=['MN-VRF-000048'] latest=success
PASS T9b verified formal proof MN-FML-000048 has a passing MN-VRF — logs=['MN-VRF-000049'] latest=success
PASS T9b verified formal proof MN-FML-000049 has a passing MN-VRF — logs=['MN-VRF-000050'] latest=success
PASS T9b verified formal proof MN-FML-000050 has a passing MN-VRF — logs=['MN-VRF-000051'] latest=success
PASS T9b verified formal proof MN-FML-000051 has a passing MN-VRF — logs=['MN-VRF-000052'] latest=success
PASS T9b verified formal proof MN-FML-000052 has a passing MN-VRF — logs=['MN-VRF-000053'] latest=success
PASS T9b verified formal proof MN-FML-000053 has a passing MN-VRF — logs=['MN-VRF-000054'] latest=success
PASS T9b verified formal proof MN-FML-000054 has a passing MN-VRF — logs=['MN-VRF-000055'] latest=success
PASS T9b verified formal proof MN-FML-000055 has a passing MN-VRF — logs=['MN-VRF-000056'] latest=success
PASS T9b verified formal proof MN-FML-000056 has a passing MN-VRF — logs=['MN-VRF-000057'] latest=success
PASS T9b verified formal proof MN-FML-000057 has a passing MN-VRF — logs=['MN-VRF-000058'] latest=success
PASS T9b verified formal proof MN-FML-000058 has a passing MN-VRF — logs=['MN-VRF-000059'] latest=success
PASS T9b verified formal proof MN-FML-000059 has a passing MN-VRF — logs=['MN-VRF-000060'] latest=success
PASS T9b verified formal proof MN-FML-000060 has a passing MN-VRF — logs=['MN-VRF-000061'] latest=success
PASS T9b verified formal proof MN-FML-000061 has a passing MN-VRF — logs=['MN-VRF-000062'] latest=success
PASS T9b verified formal proof MN-FML-000062 has a passing MN-VRF — logs=['MN-VRF-000063'] latest=success
PASS T9b verified formal proof MN-FML-000063 has a passing MN-VRF — logs=['MN-VRF-000064'] latest=success
PASS T9b verified formal proof MN-FML-000064 has a passing MN-VRF — logs=['MN-VRF-000065'] latest=success
PASS T9b verified formal proof MN-FML-000065 has a passing MN-VRF — logs=['MN-VRF-000066'] latest=success
PASS T9b verified formal proof MN-FML-000066 has a passing MN-VRF — logs=['MN-VRF-000067'] latest=success
PASS T9b verified formal proof MN-FML-000067 has a passing MN-VRF — logs=['MN-VRF-000068'] latest=success
PASS T9b verified formal proof MN-FML-000068 has a passing MN-VRF — logs=['MN-VRF-000069'] latest=success
PASS T9b verified formal proof MN-FML-000069 has a passing MN-VRF — logs=['MN-VRF-000070'] latest=success
PASS T9b verified formal proof MN-FML-000070 has a passing MN-VRF — logs=['MN-VRF-000071'] latest=success
PASS T9b verified formal proof MN-FML-000071 has a passing MN-VRF — logs=['MN-VRF-000072'] latest=success
PASS T9b verified formal proof MN-FML-000072 has a passing MN-VRF — logs=['MN-VRF-000073'] latest=success
PASS T9b verified formal proof MN-FML-000073 has a passing MN-VRF — logs=['MN-VRF-000074'] latest=success
PASS T9b verified formal proof MN-FML-000074 has a passing MN-VRF — logs=['MN-VRF-000075'] latest=success
PASS T9b verified formal proof MN-FML-000075 has a passing MN-VRF — logs=['MN-VRF-000076'] latest=success
PASS T9b verified formal proof MN-FML-000076 has a passing MN-VRF — logs=['MN-VRF-000077'] latest=success
PASS T9b verified formal proof MN-FML-000077 has a passing MN-VRF — logs=['MN-VRF-000078'] latest=success
PASS T9b verified formal proof MN-FML-000078 has a passing MN-VRF — logs=['MN-VRF-000079'] latest=success
PASS T9b verified formal proof MN-FML-000079 has a passing MN-VRF — logs=['MN-VRF-000080'] latest=success
PASS T9b verified formal proof MN-FML-000080 has a passing MN-VRF — logs=['MN-VRF-000081'] latest=success
PASS T9b verified formal proof MN-FML-000081 has a passing MN-VRF — logs=['MN-VRF-000082'] latest=success
PASS T9b verified formal proof MN-FML-000082 has a passing MN-VRF — logs=['MN-VRF-000083'] latest=success
PASS T9b verified formal proof MN-FML-000083 has a passing MN-VRF — logs=['MN-VRF-000084'] latest=success
PASS T9b verified formal proof MN-FML-000084 has a passing MN-VRF — logs=['MN-VRF-000085'] latest=success
PASS T9b verified formal proof MN-FML-000085 has a passing MN-VRF — logs=['MN-VRF-000086'] latest=success
PASS T9b verified formal proof MN-FML-000086 has a passing MN-VRF — logs=['MN-VRF-000087'] latest=success
PASS T9b verified formal proof MN-FML-000087 has a passing MN-VRF — logs=['MN-VRF-000088'] latest=success
PASS T9b verified formal proof MN-FML-000088 has a passing MN-VRF — logs=['MN-VRF-000089'] latest=success
PASS T9b verified formal proof MN-FML-000089 has a passing MN-VRF — logs=['MN-VRF-000090'] latest=success
PASS T9b verified formal proof MN-FML-000090 has a passing MN-VRF — logs=['MN-VRF-000091'] latest=success
PASS T9b verified formal proof MN-FML-000091 has a passing MN-VRF — logs=['MN-VRF-000092'] latest=success
PASS T9b verified formal proof MN-FML-000092 has a passing MN-VRF — logs=['MN-VRF-000093'] latest=success
PASS T9b verified formal proof MN-FML-000093 has a passing MN-VRF — logs=['MN-VRF-000094'] latest=success
PASS T9b verified formal proof MN-FML-000094 has a passing MN-VRF — logs=['MN-VRF-000095'] latest=success
PASS T9b verified formal proof MN-FML-000095 has a passing MN-VRF — logs=['MN-VRF-000096'] latest=success
PASS T9b verified formal proof MN-FML-000096 has a passing MN-VRF — logs=['MN-VRF-000097'] latest=success
PASS T9b verified formal proof MN-FML-000097 has a passing MN-VRF — logs=['MN-VRF-000098'] latest=success
PASS T9b verified formal proof MN-FML-000098 has a passing MN-VRF — logs=['MN-VRF-000099'] latest=success
PASS T9b verified formal proof MN-FML-000099 has a passing MN-VRF — logs=['MN-VRF-000100'] latest=success
PASS T9b verified formal proof MN-FML-000100 has a passing MN-VRF — logs=['MN-VRF-000101'] latest=success
PASS T9b verified formal proof MN-FML-000101 has a passing MN-VRF — logs=['MN-VRF-000102'] latest=success
PASS T9b verified formal proof MN-FML-000102 has a passing MN-VRF — logs=['MN-VRF-000103'] latest=success
PASS T9b verified formal proof MN-FML-000103 has a passing MN-VRF — logs=['MN-VRF-000104'] latest=success
PASS T9b verified formal proof MN-FML-000104 has a passing MN-VRF — logs=['MN-VRF-000105'] latest=success
PASS T9b verified formal proof MN-FML-000105 has a passing MN-VRF — logs=['MN-VRF-000106'] latest=success
PASS T9b verified formal proof MN-FML-000106 has a passing MN-VRF — logs=['MN-VRF-000107'] latest=success
PASS T9b verified formal proof MN-FML-000107 has a passing MN-VRF — logs=['MN-VRF-000108'] latest=success
PASS T9b verified formal proof MN-FML-000108 has a passing MN-VRF — logs=['MN-VRF-000109'] latest=success
PASS T9c MN-PRF-000001 formalisation belongs to this proof — formal proof MN-FML-000001 proof_id=MN-PRF-000001
PASS T9c MN-PRF-000005 formalisation belongs to this proof — formal proof MN-FML-000002 proof_id=MN-PRF-000005
PASS T9c MN-PRF-000007 formalisation belongs to this proof — formal proof MN-FML-000003 proof_id=MN-PRF-000007
PASS T9c MN-PRF-000010 formalisation belongs to this proof — formal proof MN-FML-000004 proof_id=MN-PRF-000010
PASS T9c MN-PRF-000013 formalisation belongs to this proof — formal proof MN-FML-000006 proof_id=MN-PRF-000013
PASS T9c MN-PRF-000014 formalisation belongs to this proof — formal proof MN-FML-000007 proof_id=MN-PRF-000014
PASS T9c MN-PRF-000015 formalisation belongs to this proof — formal proof MN-FML-000008 proof_id=MN-PRF-000015
PASS T9c MN-PRF-000016 formalisation belongs to this proof — formal proof MN-FML-000009 proof_id=MN-PRF-000016
PASS T9c MN-PRF-000017 formalisation belongs to this proof — formal proof MN-FML-000010 proof_id=MN-PRF-000017
PASS T9c MN-PRF-000018 formalisation belongs to this proof — formal proof MN-FML-000011 proof_id=MN-PRF-000018
PASS T9c MN-PRF-000019 formalisation belongs to this proof — formal proof MN-FML-000012 proof_id=MN-PRF-000019
PASS T9c MN-PRF-000020 formalisation belongs to this proof — formal proof MN-FML-000013 proof_id=MN-PRF-000020
PASS T9c MN-PRF-000021 formalisation belongs to this proof — formal proof MN-FML-000014 proof_id=MN-PRF-000021
PASS T9c MN-PRF-000023 formalisation belongs to this proof — formal proof MN-FML-000015 proof_id=MN-PRF-000023
PASS T9c MN-PRF-000025 formalisation belongs to this proof — formal proof MN-FML-000016 proof_id=MN-PRF-000025
PASS T9c MN-PRF-000027 formalisation belongs to this proof — formal proof MN-FML-000017 proof_id=MN-PRF-000027
PASS T9c MN-PRF-000029 formalisation belongs to this proof — formal proof MN-FML-000018 proof_id=MN-PRF-000029
PASS T9c MN-PRF-000031 formalisation belongs to this proof — formal proof MN-FML-000019 proof_id=MN-PRF-000031
PASS T9c MN-PRF-000033 formalisation belongs to this proof — formal proof MN-FML-000020 proof_id=MN-PRF-000033
PASS T9c MN-PRF-000035 formalisation belongs to this proof — formal proof MN-FML-000021 proof_id=MN-PRF-000035
PASS T9c MN-PRF-000037 formalisation belongs to this proof — formal proof MN-FML-000023 proof_id=MN-PRF-000037
PASS T9c MN-PRF-000039 formalisation belongs to this proof — formal proof MN-FML-000024 proof_id=MN-PRF-000039
PASS T9c MN-PRF-000041 formalisation belongs to this proof — formal proof MN-FML-000026 proof_id=MN-PRF-000041
PASS T9c MN-PRF-000043 formalisation belongs to this proof — formal proof MN-FML-000028 proof_id=MN-PRF-000043
PASS T9c MN-PRF-000045 formalisation belongs to this proof — formal proof MN-FML-000029 proof_id=MN-PRF-000045
PASS T9c MN-PRF-000047 formalisation belongs to this proof — formal proof MN-FML-000030 proof_id=MN-PRF-000047
PASS T9c MN-PRF-000049 formalisation belongs to this proof — formal proof MN-FML-000031 proof_id=MN-PRF-000049
PASS T9c MN-PRF-000051 formalisation belongs to this proof — formal proof MN-FML-000033 proof_id=MN-PRF-000051
PASS T9c MN-PRF-000053 formalisation belongs to this proof — formal proof MN-FML-000035 proof_id=MN-PRF-000053
PASS T9c MN-PRF-000055 formalisation belongs to this proof — formal proof MN-FML-000037 proof_id=MN-PRF-000055
PASS T9c MN-PRF-000057 formalisation belongs to this proof — formal proof MN-FML-000039 proof_id=MN-PRF-000057
PASS T9c MN-PRF-000059 formalisation belongs to this proof — formal proof MN-FML-000041 proof_id=MN-PRF-000059
PASS T9c MN-PRF-000060 formalisation belongs to this proof — formal proof MN-FML-000042 proof_id=MN-PRF-000060
PASS T9c MN-PRF-000061 formalisation belongs to this proof — formal proof MN-FML-000043 proof_id=MN-PRF-000061
PASS T9c MN-PRF-000062 formalisation belongs to this proof — formal proof MN-FML-000044 proof_id=MN-PRF-000062
PASS T9c MN-PRF-000064 formalisation belongs to this proof — formal proof MN-FML-000046 proof_id=MN-PRF-000064
PASS T9c MN-PRF-000066 formalisation belongs to this proof — formal proof MN-FML-000047 proof_id=MN-PRF-000066
PASS T9c MN-PRF-000068 formalisation belongs to this proof — formal proof MN-FML-000048 proof_id=MN-PRF-000068
PASS T9c MN-PRF-000070 formalisation belongs to this proof — formal proof MN-FML-000049 proof_id=MN-PRF-000070
PASS T9c MN-PRF-000072 formalisation belongs to this proof — formal proof MN-FML-000053 proof_id=MN-PRF-000072
PASS T9c MN-PRF-000074 formalisation belongs to this proof — formal proof MN-FML-000054 proof_id=MN-PRF-000074
PASS T9c MN-PRF-000076 formalisation belongs to this proof — formal proof MN-FML-000057 proof_id=MN-PRF-000076
PASS T9c MN-PRF-000078 formalisation belongs to this proof — formal proof MN-FML-000059 proof_id=MN-PRF-000078
PASS T9c MN-PRF-000079 formalisation belongs to this proof — formal proof MN-FML-000060 proof_id=MN-PRF-000079
PASS T9c MN-PRF-000080 formalisation belongs to this proof — formal proof MN-FML-000061 proof_id=MN-PRF-000080
PASS T9c MN-PRF-000081 formalisation belongs to this proof — formal proof MN-FML-000062 proof_id=MN-PRF-000081
PASS T9c MN-PRF-000082 formalisation belongs to this proof — formal proof MN-FML-000063 proof_id=MN-PRF-000082
PASS T9c MN-PRF-000083 formalisation belongs to this proof — formal proof MN-FML-000064 proof_id=MN-PRF-000083
PASS T9c MN-PRF-000084 formalisation belongs to this proof — formal proof MN-FML-000065 proof_id=MN-PRF-000084
PASS T9c MN-PRF-000085 formalisation belongs to this proof — formal proof MN-FML-000066 proof_id=MN-PRF-000085
PASS T9c MN-PRF-000086 formalisation belongs to this proof — formal proof MN-FML-000072 proof_id=MN-PRF-000086
PASS T9c MN-PRF-000087 formalisation belongs to this proof — formal proof MN-FML-000073 proof_id=MN-PRF-000087
PASS T9c MN-PRF-000088 formalisation belongs to this proof — formal proof MN-FML-000074 proof_id=MN-PRF-000088
PASS T9c MN-PRF-000089 formalisation belongs to this proof — formal proof MN-FML-000075 proof_id=MN-PRF-000089
PASS T9c MN-PRF-000090 formalisation belongs to this proof — formal proof MN-FML-000076 proof_id=MN-PRF-000090
PASS T9c MN-PRF-000091 formalisation belongs to this proof — formal proof MN-FML-000077 proof_id=MN-PRF-000091
PASS T9c MN-PRF-000092 formalisation belongs to this proof — formal proof MN-FML-000078 proof_id=MN-PRF-000092
PASS T9c MN-PRF-000093 formalisation belongs to this proof — formal proof MN-FML-000079 proof_id=MN-PRF-000093
PASS T9c MN-PRF-000094 formalisation belongs to this proof — formal proof MN-FML-000080 proof_id=MN-PRF-000094
PASS T9c MN-PRF-000095 formalisation belongs to this proof — formal proof MN-FML-000081 proof_id=MN-PRF-000095
PASS T9c MN-PRF-000096 formalisation belongs to this proof — formal proof MN-FML-000082 proof_id=MN-PRF-000096
PASS T9c MN-PRF-000097 formalisation belongs to this proof — formal proof MN-FML-000083 proof_id=MN-PRF-000097
PASS T9c MN-PRF-000098 formalisation belongs to this proof — formal proof MN-FML-000084 proof_id=MN-PRF-000098
PASS T9c MN-PRF-000099 formalisation belongs to this proof — formal proof MN-FML-000085 proof_id=MN-PRF-000099
PASS T9c MN-PRF-000100 formalisation belongs to this proof — formal proof MN-FML-000086 proof_id=MN-PRF-000100
PASS T9c MN-PRF-000101 formalisation belongs to this proof — formal proof MN-FML-000087 proof_id=MN-PRF-000101
PASS T9c MN-PRF-000102 formalisation belongs to this proof — formal proof MN-FML-000088 proof_id=MN-PRF-000102
PASS T9c MN-PRF-000103 formalisation belongs to this proof — formal proof MN-FML-000089 proof_id=MN-PRF-000103
PASS T9c MN-PRF-000104 formalisation belongs to this proof — formal proof MN-FML-000090 proof_id=MN-PRF-000104
PASS T9c MN-PRF-000105 formalisation belongs to this proof — formal proof MN-FML-000091 proof_id=MN-PRF-000105
PASS T9c MN-PRF-000106 formalisation belongs to this proof — formal proof MN-FML-000092 proof_id=MN-PRF-000106
PASS T9c MN-PRF-000107 formalisation belongs to this proof — formal proof MN-FML-000093 proof_id=MN-PRF-000107
PASS T9c MN-PRF-000108 formalisation belongs to this proof — formal proof MN-FML-000094 proof_id=MN-PRF-000108
PASS T9c MN-PRF-000109 formalisation belongs to this proof — formal proof MN-FML-000095 proof_id=MN-PRF-000109
PASS T9c MN-PRF-000110 formalisation belongs to this proof — formal proof MN-FML-000096 proof_id=MN-PRF-000110
PASS T9c MN-PRF-000111 formalisation belongs to this proof — formal proof MN-FML-000097 proof_id=MN-PRF-000111
PASS T9c MN-PRF-000112 formalisation belongs to this proof — formal proof MN-FML-000098 proof_id=MN-PRF-000112
PASS T9c MN-PRF-000113 formalisation belongs to this proof — formal proof MN-FML-000099 proof_id=MN-PRF-000113
PASS T9c MN-PRF-000114 formalisation belongs to this proof — formal proof MN-FML-000100 proof_id=MN-PRF-000114
PASS T9c MN-PRF-000115 formalisation belongs to this proof — formal proof MN-FML-000101 proof_id=MN-PRF-000115
PASS T9c MN-PRF-000116 formalisation belongs to this proof — formal proof MN-FML-000102 proof_id=MN-PRF-000116
PASS T9c MN-PRF-000117 formalisation belongs to this proof — formal proof MN-FML-000103 proof_id=MN-PRF-000117
PASS T9c MN-PRF-000118 formalisation belongs to this proof — formal proof MN-FML-000104 proof_id=MN-PRF-000118
PASS T9c MN-PRF-000119 formalisation belongs to this proof — formal proof MN-FML-000105 proof_id=MN-PRF-000119
PASS T9c MN-PRF-000120 formalisation belongs to this proof — formal proof MN-FML-000106 proof_id=MN-PRF-000120
PASS T9c MN-PRF-000121 formalisation belongs to this proof — formal proof MN-FML-000107 proof_id=MN-PRF-000121
PASS T9c MN-PRF-000122 formalisation belongs to this proof — formal proof MN-FML-000108 proof_id=MN-PRF-000122
PASS T10a manifest count matches theorems — manifest=87 actual=87
PASS T10b theorems ids contiguous from 1 (deletion breaks this) — ids=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021', 'MN-THM-000022', 'MN-THM-000023', 'MN-THM-000024', 'MN-THM-000025', 'MN-THM-000026', 'MN-THM-000027', 'MN-THM-000028', 'MN-THM-000029', 'MN-THM-000030', 'MN-THM-000031', 'MN-THM-000032', 'MN-THM-000033', 'MN-THM-000034', 'MN-THM-000035', 'MN-THM-000036', 'MN-THM-000037', 'MN-THM-000038', 'MN-THM-000039', 'MN-THM-000040', 'MN-THM-000041', 'MN-THM-000042', 'MN-THM-000043', 'MN-THM-000044', 'MN-THM-000045', 'MN-THM-000046', 'MN-THM-000047', 'MN-THM-000048', 'MN-THM-000049', 'MN-THM-000050', 'MN-THM-000051', 'MN-THM-000052', 'MN-THM-000053', 'MN-THM-000054', 'MN-THM-000055', 'MN-THM-000056', 'MN-THM-000057', 'MN-THM-000058', 'MN-THM-000059', 'MN-THM-000060', 'MN-THM-000061', 'MN-THM-000062', 'MN-THM-000063', 'MN-THM-000064', 'MN-THM-000065', 'MN-THM-000066', 'MN-THM-000067', 'MN-THM-000068', 'MN-THM-000069', 'MN-THM-000070', 'MN-THM-000071', 'MN-THM-000072', 'MN-THM-000073', 'MN-THM-000074', 'MN-THM-000075', 'MN-THM-000076', 'MN-THM-000077', 'MN-THM-000078', 'MN-THM-000079', 'MN-THM-000080', 'MN-THM-000081', 'MN-THM-000082', 'MN-THM-000083', 'MN-THM-000084', 'MN-THM-000085', 'MN-THM-000086', 'MN-THM-000087']
PASS T10a manifest count matches proofs — manifest=122 actual=122
PASS T10b proofs ids contiguous from 1 (deletion breaks this) — ids=['MN-PRF-000001', 'MN-PRF-000002', 'MN-PRF-000003', 'MN-PRF-000004', 'MN-PRF-000005', 'MN-PRF-000006', 'MN-PRF-000007', 'MN-PRF-000008', 'MN-PRF-000009', 'MN-PRF-000010', 'MN-PRF-000011', 'MN-PRF-000012', 'MN-PRF-000013', 'MN-PRF-000014', 'MN-PRF-000015', 'MN-PRF-000016', 'MN-PRF-000017', 'MN-PRF-000018', 'MN-PRF-000019', 'MN-PRF-000020', 'MN-PRF-000021', 'MN-PRF-000022', 'MN-PRF-000023', 'MN-PRF-000024', 'MN-PRF-000025', 'MN-PRF-000026', 'MN-PRF-000027', 'MN-PRF-000028', 'MN-PRF-000029', 'MN-PRF-000030', 'MN-PRF-000031', 'MN-PRF-000032', 'MN-PRF-000033', 'MN-PRF-000034', 'MN-PRF-000035', 'MN-PRF-000036', 'MN-PRF-000037', 'MN-PRF-000038', 'MN-PRF-000039', 'MN-PRF-000040', 'MN-PRF-000041', 'MN-PRF-000042', 'MN-PRF-000043', 'MN-PRF-000044', 'MN-PRF-000045', 'MN-PRF-000046', 'MN-PRF-000047', 'MN-PRF-000048', 'MN-PRF-000049', 'MN-PRF-000050', 'MN-PRF-000051', 'MN-PRF-000052', 'MN-PRF-000053', 'MN-PRF-000054', 'MN-PRF-000055', 'MN-PRF-000056', 'MN-PRF-000057', 'MN-PRF-000058', 'MN-PRF-000059', 'MN-PRF-000060', 'MN-PRF-000061', 'MN-PRF-000062', 'MN-PRF-000063', 'MN-PRF-000064', 'MN-PRF-000065', 'MN-PRF-000066', 'MN-PRF-000067', 'MN-PRF-000068', 'MN-PRF-000069', 'MN-PRF-000070', 'MN-PRF-000071', 'MN-PRF-000072', 'MN-PRF-000073', 'MN-PRF-000074', 'MN-PRF-000075', 'MN-PRF-000076', 'MN-PRF-000077', 'MN-PRF-000078', 'MN-PRF-000079', 'MN-PRF-000080', 'MN-PRF-000081', 'MN-PRF-000082', 'MN-PRF-000083', 'MN-PRF-000084', 'MN-PRF-000085', 'MN-PRF-000086', 'MN-PRF-000087', 'MN-PRF-000088', 'MN-PRF-000089', 'MN-PRF-000090', 'MN-PRF-000091', 'MN-PRF-000092', 'MN-PRF-000093', 'MN-PRF-000094', 'MN-PRF-000095', 'MN-PRF-000096', 'MN-PRF-000097', 'MN-PRF-000098', 'MN-PRF-000099', 'MN-PRF-000100', 'MN-PRF-000101', 'MN-PRF-000102', 'MN-PRF-000103', 'MN-PRF-000104', 'MN-PRF-000105', 'MN-PRF-000106', 'MN-PRF-000107', 'MN-PRF-000108', 'MN-PRF-000109', 'MN-PRF-000110', 'MN-PRF-000111', 'MN-PRF-000112', 'MN-PRF-000113', 'MN-PRF-000114', 'MN-PRF-000115', 'MN-PRF-000116', 'MN-PRF-000117', 'MN-PRF-000118', 'MN-PRF-000119', 'MN-PRF-000120', 'MN-PRF-000121', 'MN-PRF-000122']
PASS T10a manifest count matches formal_proofs — manifest=108 actual=108
PASS T10b formal_proofs ids contiguous from 1 (deletion breaks this) — ids=['MN-FML-000001', 'MN-FML-000002', 'MN-FML-000003', 'MN-FML-000004', 'MN-FML-000005', 'MN-FML-000006', 'MN-FML-000007', 'MN-FML-000008', 'MN-FML-000009', 'MN-FML-000010', 'MN-FML-000011', 'MN-FML-000012', 'MN-FML-000013', 'MN-FML-000014', 'MN-FML-000015', 'MN-FML-000016', 'MN-FML-000017', 'MN-FML-000018', 'MN-FML-000019', 'MN-FML-000020', 'MN-FML-000021', 'MN-FML-000022', 'MN-FML-000023', 'MN-FML-000024', 'MN-FML-000025', 'MN-FML-000026', 'MN-FML-000027', 'MN-FML-000028', 'MN-FML-000029', 'MN-FML-000030', 'MN-FML-000031', 'MN-FML-000032', 'MN-FML-000033', 'MN-FML-000034', 'MN-FML-000035', 'MN-FML-000036', 'MN-FML-000037', 'MN-FML-000038', 'MN-FML-000039', 'MN-FML-000040', 'MN-FML-000041', 'MN-FML-000042', 'MN-FML-000043', 'MN-FML-000044', 'MN-FML-000045', 'MN-FML-000046', 'MN-FML-000047', 'MN-FML-000048', 'MN-FML-000049', 'MN-FML-000050', 'MN-FML-000051', 'MN-FML-000052', 'MN-FML-000053', 'MN-FML-000054', 'MN-FML-000055', 'MN-FML-000056', 'MN-FML-000057', 'MN-FML-000058', 'MN-FML-000059', 'MN-FML-000060', 'MN-FML-000061', 'MN-FML-000062', 'MN-FML-000063', 'MN-FML-000064', 'MN-FML-000065', 'MN-FML-000066', 'MN-FML-000067', 'MN-FML-000068', 'MN-FML-000069', 'MN-FML-000070', 'MN-FML-000071', 'MN-FML-000072', 'MN-FML-000073', 'MN-FML-000074', 'MN-FML-000075', 'MN-FML-000076', 'MN-FML-000077', 'MN-FML-000078', 'MN-FML-000079', 'MN-FML-000080', 'MN-FML-000081', 'MN-FML-000082', 'MN-FML-000083', 'MN-FML-000084', 'MN-FML-000085', 'MN-FML-000086', 'MN-FML-000087', 'MN-FML-000088', 'MN-FML-000089', 'MN-FML-000090', 'MN-FML-000091', 'MN-FML-000092', 'MN-FML-000093', 'MN-FML-000094', 'MN-FML-000095', 'MN-FML-000096', 'MN-FML-000097', 'MN-FML-000098', 'MN-FML-000099', 'MN-FML-000100', 'MN-FML-000101', 'MN-FML-000102', 'MN-FML-000103', 'MN-FML-000104', 'MN-FML-000105', 'MN-FML-000106', 'MN-FML-000107', 'MN-FML-000108']
PASS T10a manifest count matches verification_runs — manifest=109 actual=109
PASS T10b verification_runs ids contiguous from 1 (deletion breaks this) — ids=['MN-VRF-000001', 'MN-VRF-000002', 'MN-VRF-000003', 'MN-VRF-000004', 'MN-VRF-000005', 'MN-VRF-000006', 'MN-VRF-000007', 'MN-VRF-000008', 'MN-VRF-000009', 'MN-VRF-000010', 'MN-VRF-000011', 'MN-VRF-000012', 'MN-VRF-000013', 'MN-VRF-000014', 'MN-VRF-000015', 'MN-VRF-000016', 'MN-VRF-000017', 'MN-VRF-000018', 'MN-VRF-000019', 'MN-VRF-000020', 'MN-VRF-000021', 'MN-VRF-000022', 'MN-VRF-000023', 'MN-VRF-000024', 'MN-VRF-000025', 'MN-VRF-000026', 'MN-VRF-000027', 'MN-VRF-000028', 'MN-VRF-000029', 'MN-VRF-000030', 'MN-VRF-000031', 'MN-VRF-000032', 'MN-VRF-000033', 'MN-VRF-000034', 'MN-VRF-000035', 'MN-VRF-000036', 'MN-VRF-000037', 'MN-VRF-000038', 'MN-VRF-000039', 'MN-VRF-000040', 'MN-VRF-000041', 'MN-VRF-000042', 'MN-VRF-000043', 'MN-VRF-000044', 'MN-VRF-000045', 'MN-VRF-000046', 'MN-VRF-000047', 'MN-VRF-000048', 'MN-VRF-000049', 'MN-VRF-000050', 'MN-VRF-000051', 'MN-VRF-000052', 'MN-VRF-000053', 'MN-VRF-000054', 'MN-VRF-000055', 'MN-VRF-000056', 'MN-VRF-000057', 'MN-VRF-000058', 'MN-VRF-000059', 'MN-VRF-000060', 'MN-VRF-000061', 'MN-VRF-000062', 'MN-VRF-000063', 'MN-VRF-000064', 'MN-VRF-000065', 'MN-VRF-000066', 'MN-VRF-000067', 'MN-VRF-000068', 'MN-VRF-000069', 'MN-VRF-000070', 'MN-VRF-000071', 'MN-VRF-000072', 'MN-VRF-000073', 'MN-VRF-000074', 'MN-VRF-000075', 'MN-VRF-000076', 'MN-VRF-000077', 'MN-VRF-000078', 'MN-VRF-000079', 'MN-VRF-000080', 'MN-VRF-000081', 'MN-VRF-000082', 'MN-VRF-000083', 'MN-VRF-000084', 'MN-VRF-000085', 'MN-VRF-000086', 'MN-VRF-000087', 'MN-VRF-000088', 'MN-VRF-000089', 'MN-VRF-000090', 'MN-VRF-000091', 'MN-VRF-000092', 'MN-VRF-000093', 'MN-VRF-000094', 'MN-VRF-000095', 'MN-VRF-000096', 'MN-VRF-000097', 'MN-VRF-000098', 'MN-VRF-000099', 'MN-VRF-000100', 'MN-VRF-000101', 'MN-VRF-000102', 'MN-VRF-000103', 'MN-VRF-000104', 'MN-VRF-000105', 'MN-VRF-000106', 'MN-VRF-000107', 'MN-VRF-000108', 'MN-VRF-000109']
PASS T10a manifest count matches sources — manifest=223 actual=223
PASS T10b sources ids contiguous from 1 (deletion breaks this) — ids=['MN-SRC-000001', 'MN-SRC-000002', 'MN-SRC-000003', 'MN-SRC-000004', 'MN-SRC-000005', 'MN-SRC-000006', 'MN-SRC-000007', 'MN-SRC-000008', 'MN-SRC-000009', 'MN-SRC-000010', 'MN-SRC-000011', 'MN-SRC-000012', 'MN-SRC-000013', 'MN-SRC-000014', 'MN-SRC-000015', 'MN-SRC-000016', 'MN-SRC-000017', 'MN-SRC-000018', 'MN-SRC-000019', 'MN-SRC-000020', 'MN-SRC-000021', 'MN-SRC-000022', 'MN-SRC-000023', 'MN-SRC-000024', 'MN-SRC-000025', 'MN-SRC-000026', 'MN-SRC-000027', 'MN-SRC-000028', 'MN-SRC-000029', 'MN-SRC-000030', 'MN-SRC-000031', 'MN-SRC-000032', 'MN-SRC-000033', 'MN-SRC-000034', 'MN-SRC-000035', 'MN-SRC-000036', 'MN-SRC-000037', 'MN-SRC-000038', 'MN-SRC-000039', 'MN-SRC-000040', 'MN-SRC-000041', 'MN-SRC-000042', 'MN-SRC-000043', 'MN-SRC-000044', 'MN-SRC-000045', 'MN-SRC-000046', 'MN-SRC-000047', 'MN-SRC-000048', 'MN-SRC-000049', 'MN-SRC-000050', 'MN-SRC-000051', 'MN-SRC-000052', 'MN-SRC-000053', 'MN-SRC-000054', 'MN-SRC-000055', 'MN-SRC-000056', 'MN-SRC-000057', 'MN-SRC-000058', 'MN-SRC-000059', 'MN-SRC-000060', 'MN-SRC-000061', 'MN-SRC-000062', 'MN-SRC-000063', 'MN-SRC-000064', 'MN-SRC-000065', 'MN-SRC-000066', 'MN-SRC-000067', 'MN-SRC-000068', 'MN-SRC-000069', 'MN-SRC-000070', 'MN-SRC-000071', 'MN-SRC-000072', 'MN-SRC-000073', 'MN-SRC-000074', 'MN-SRC-000075', 'MN-SRC-000076', 'MN-SRC-000077', 'MN-SRC-000078', 'MN-SRC-000079', 'MN-SRC-000080', 'MN-SRC-000081', 'MN-SRC-000082', 'MN-SRC-000083', 'MN-SRC-000084', 'MN-SRC-000085', 'MN-SRC-000086', 'MN-SRC-000087', 'MN-SRC-000088', 'MN-SRC-000089', 'MN-SRC-000090', 'MN-SRC-000091', 'MN-SRC-000092', 'MN-SRC-000093', 'MN-SRC-000094', 'MN-SRC-000095', 'MN-SRC-000096', 'MN-SRC-000097', 'MN-SRC-000098', 'MN-SRC-000099', 'MN-SRC-000100', 'MN-SRC-000101', 'MN-SRC-000102', 'MN-SRC-000103', 'MN-SRC-000104', 'MN-SRC-000105', 'MN-SRC-000106', 'MN-SRC-000107', 'MN-SRC-000108', 'MN-SRC-000109', 'MN-SRC-000110', 'MN-SRC-000111', 'MN-SRC-000112', 'MN-SRC-000113', 'MN-SRC-000114', 'MN-SRC-000115', 'MN-SRC-000116', 'MN-SRC-000117', 'MN-SRC-000118', 'MN-SRC-000119', 'MN-SRC-000120', 'MN-SRC-000121', 'MN-SRC-000122', 'MN-SRC-000123', 'MN-SRC-000124', 'MN-SRC-000125', 'MN-SRC-000126', 'MN-SRC-000127', 'MN-SRC-000128', 'MN-SRC-000129', 'MN-SRC-000130', 'MN-SRC-000131', 'MN-SRC-000132', 'MN-SRC-000133', 'MN-SRC-000134', 'MN-SRC-000135', 'MN-SRC-000136', 'MN-SRC-000137', 'MN-SRC-000138', 'MN-SRC-000139', 'MN-SRC-000140', 'MN-SRC-000141', 'MN-SRC-000142', 'MN-SRC-000143', 'MN-SRC-000144', 'MN-SRC-000145', 'MN-SRC-000146', 'MN-SRC-000147', 'MN-SRC-000148', 'MN-SRC-000149', 'MN-SRC-000150', 'MN-SRC-000151', 'MN-SRC-000152', 'MN-SRC-000153', 'MN-SRC-000154', 'MN-SRC-000155', 'MN-SRC-000156', 'MN-SRC-000157', 'MN-SRC-000158', 'MN-SRC-000159', 'MN-SRC-000160', 'MN-SRC-000161', 'MN-SRC-000162', 'MN-SRC-000163', 'MN-SRC-000164', 'MN-SRC-000165', 'MN-SRC-000166', 'MN-SRC-000167', 'MN-SRC-000168', 'MN-SRC-000169', 'MN-SRC-000170', 'MN-SRC-000171', 'MN-SRC-000172', 'MN-SRC-000173', 'MN-SRC-000174', 'MN-SRC-000175', 'MN-SRC-000176', 'MN-SRC-000177', 'MN-SRC-000178', 'MN-SRC-000179', 'MN-SRC-000180', 'MN-SRC-000181', 'MN-SRC-000182', 'MN-SRC-000183', 'MN-SRC-000184', 'MN-SRC-000185', 'MN-SRC-000186', 'MN-SRC-000187', 'MN-SRC-000188', 'MN-SRC-000189', 'MN-SRC-000190', 'MN-SRC-000191', 'MN-SRC-000192', 'MN-SRC-000193', 'MN-SRC-000194', 'MN-SRC-000195', 'MN-SRC-000196', 'MN-SRC-000197', 'MN-SRC-000198', 'MN-SRC-000199', 'MN-SRC-000200', 'MN-SRC-000201', 'MN-SRC-000202', 'MN-SRC-000203', 'MN-SRC-000204', 'MN-SRC-000205', 'MN-SRC-000206', 'MN-SRC-000207', 'MN-SRC-000208', 'MN-SRC-000209', 'MN-SRC-000210', 'MN-SRC-000211', 'MN-SRC-000212', 'MN-SRC-000213', 'MN-SRC-000214', 'MN-SRC-000215', 'MN-SRC-000216', 'MN-SRC-000217', 'MN-SRC-000218', 'MN-SRC-000219', 'MN-SRC-000220', 'MN-SRC-000221', 'MN-SRC-000222', 'MN-SRC-000223']
PASS T10a manifest count matches dependencies — manifest=190 actual=190
PASS T10b dependencies ids contiguous from 1 (deletion breaks this) — ids=['MN-DEP-000001', 'MN-DEP-000002', 'MN-DEP-000003', 'MN-DEP-000004', 'MN-DEP-000005', 'MN-DEP-000006', 'MN-DEP-000007', 'MN-DEP-000008', 'MN-DEP-000009', 'MN-DEP-000010', 'MN-DEP-000011', 'MN-DEP-000012', 'MN-DEP-000013', 'MN-DEP-000014', 'MN-DEP-000015', 'MN-DEP-000016', 'MN-DEP-000017', 'MN-DEP-000018', 'MN-DEP-000019', 'MN-DEP-000020', 'MN-DEP-000021', 'MN-DEP-000022', 'MN-DEP-000023', 'MN-DEP-000024', 'MN-DEP-000025', 'MN-DEP-000026', 'MN-DEP-000027', 'MN-DEP-000028', 'MN-DEP-000029', 'MN-DEP-000030', 'MN-DEP-000031', 'MN-DEP-000032', 'MN-DEP-000033', 'MN-DEP-000034', 'MN-DEP-000035', 'MN-DEP-000036', 'MN-DEP-000037', 'MN-DEP-000038', 'MN-DEP-000039', 'MN-DEP-000040', 'MN-DEP-000041', 'MN-DEP-000042', 'MN-DEP-000043', 'MN-DEP-000044', 'MN-DEP-000045', 'MN-DEP-000046', 'MN-DEP-000047', 'MN-DEP-000048', 'MN-DEP-000049', 'MN-DEP-000050', 'MN-DEP-000051', 'MN-DEP-000052', 'MN-DEP-000053', 'MN-DEP-000054', 'MN-DEP-000055', 'MN-DEP-000056', 'MN-DEP-000057', 'MN-DEP-000058', 'MN-DEP-000059', 'MN-DEP-000060', 'MN-DEP-000061', 'MN-DEP-000062', 'MN-DEP-000063', 'MN-DEP-000064', 'MN-DEP-000065', 'MN-DEP-000066', 'MN-DEP-000067', 'MN-DEP-000068', 'MN-DEP-000069', 'MN-DEP-000070', 'MN-DEP-000071', 'MN-DEP-000072', 'MN-DEP-000073', 'MN-DEP-000074', 'MN-DEP-000075', 'MN-DEP-000076', 'MN-DEP-000077', 'MN-DEP-000078', 'MN-DEP-000079', 'MN-DEP-000080', 'MN-DEP-000081', 'MN-DEP-000082', 'MN-DEP-000083', 'MN-DEP-000084', 'MN-DEP-000085', 'MN-DEP-000086', 'MN-DEP-000087', 'MN-DEP-000088', 'MN-DEP-000089', 'MN-DEP-000090', 'MN-DEP-000091', 'MN-DEP-000092', 'MN-DEP-000093', 'MN-DEP-000094', 'MN-DEP-000095', 'MN-DEP-000096', 'MN-DEP-000097', 'MN-DEP-000098', 'MN-DEP-000099', 'MN-DEP-000100', 'MN-DEP-000101', 'MN-DEP-000102', 'MN-DEP-000103', 'MN-DEP-000104', 'MN-DEP-000105', 'MN-DEP-000106', 'MN-DEP-000107', 'MN-DEP-000108', 'MN-DEP-000109', 'MN-DEP-000110', 'MN-DEP-000111', 'MN-DEP-000112', 'MN-DEP-000113', 'MN-DEP-000114', 'MN-DEP-000115', 'MN-DEP-000116', 'MN-DEP-000117', 'MN-DEP-000118', 'MN-DEP-000119', 'MN-DEP-000120', 'MN-DEP-000121', 'MN-DEP-000122', 'MN-DEP-000123', 'MN-DEP-000124', 'MN-DEP-000125', 'MN-DEP-000126', 'MN-DEP-000127', 'MN-DEP-000128', 'MN-DEP-000129', 'MN-DEP-000130', 'MN-DEP-000131', 'MN-DEP-000132', 'MN-DEP-000133', 'MN-DEP-000134', 'MN-DEP-000135', 'MN-DEP-000136', 'MN-DEP-000137', 'MN-DEP-000138', 'MN-DEP-000139', 'MN-DEP-000140', 'MN-DEP-000141', 'MN-DEP-000142', 'MN-DEP-000143', 'MN-DEP-000144', 'MN-DEP-000145', 'MN-DEP-000146', 'MN-DEP-000147', 'MN-DEP-000148', 'MN-DEP-000149', 'MN-DEP-000150', 'MN-DEP-000151', 'MN-DEP-000152', 'MN-DEP-000153', 'MN-DEP-000154', 'MN-DEP-000155', 'MN-DEP-000156', 'MN-DEP-000157', 'MN-DEP-000158', 'MN-DEP-000159', 'MN-DEP-000160', 'MN-DEP-000161', 'MN-DEP-000162', 'MN-DEP-000163', 'MN-DEP-000164', 'MN-DEP-000165', 'MN-DEP-000166', 'MN-DEP-000167', 'MN-DEP-000168', 'MN-DEP-000169', 'MN-DEP-000170', 'MN-DEP-000171', 'MN-DEP-000172', 'MN-DEP-000173', 'MN-DEP-000174', 'MN-DEP-000175', 'MN-DEP-000176', 'MN-DEP-000177', 'MN-DEP-000178', 'MN-DEP-000179', 'MN-DEP-000180', 'MN-DEP-000181', 'MN-DEP-000182', 'MN-DEP-000183', 'MN-DEP-000184', 'MN-DEP-000185', 'MN-DEP-000186', 'MN-DEP-000187', 'MN-DEP-000188', 'MN-DEP-000189', 'MN-DEP-000190']
PASS T10a manifest count matches contributors — manifest=111 actual=111
PASS T10b contributors ids contiguous from 1 (deletion breaks this) — ids=['MN-CON-000001', 'MN-CON-000002', 'MN-CON-000003', 'MN-CON-000004', 'MN-CON-000005', 'MN-CON-000006', 'MN-CON-000007', 'MN-CON-000008', 'MN-CON-000009', 'MN-CON-000010', 'MN-CON-000011', 'MN-CON-000012', 'MN-CON-000013', 'MN-CON-000014', 'MN-CON-000015', 'MN-CON-000016', 'MN-CON-000017', 'MN-CON-000018', 'MN-CON-000019', 'MN-CON-000020', 'MN-CON-000021', 'MN-CON-000022', 'MN-CON-000023', 'MN-CON-000024', 'MN-CON-000025', 'MN-CON-000026', 'MN-CON-000027', 'MN-CON-000028', 'MN-CON-000029', 'MN-CON-000030', 'MN-CON-000031', 'MN-CON-000032', 'MN-CON-000033', 'MN-CON-000034', 'MN-CON-000035', 'MN-CON-000036', 'MN-CON-000037', 'MN-CON-000038', 'MN-CON-000039', 'MN-CON-000040', 'MN-CON-000041', 'MN-CON-000042', 'MN-CON-000043', 'MN-CON-000044', 'MN-CON-000045', 'MN-CON-000046', 'MN-CON-000047', 'MN-CON-000048', 'MN-CON-000049', 'MN-CON-000050', 'MN-CON-000051', 'MN-CON-000052', 'MN-CON-000053', 'MN-CON-000054', 'MN-CON-000055', 'MN-CON-000056', 'MN-CON-000057', 'MN-CON-000058', 'MN-CON-000059', 'MN-CON-000060', 'MN-CON-000061', 'MN-CON-000062', 'MN-CON-000063', 'MN-CON-000064', 'MN-CON-000065', 'MN-CON-000066', 'MN-CON-000067', 'MN-CON-000068', 'MN-CON-000069', 'MN-CON-000070', 'MN-CON-000071', 'MN-CON-000072', 'MN-CON-000073', 'MN-CON-000074', 'MN-CON-000075', 'MN-CON-000076', 'MN-CON-000077', 'MN-CON-000078', 'MN-CON-000079', 'MN-CON-000080', 'MN-CON-000081', 'MN-CON-000082', 'MN-CON-000083', 'MN-CON-000084', 'MN-CON-000085', 'MN-CON-000086', 'MN-CON-000087', 'MN-CON-000088', 'MN-CON-000089', 'MN-CON-000090', 'MN-CON-000091', 'MN-CON-000092', 'MN-CON-000093', 'MN-CON-000094', 'MN-CON-000095', 'MN-CON-000096', 'MN-CON-000097', 'MN-CON-000098', 'MN-CON-000099', 'MN-CON-000100', 'MN-CON-000101', 'MN-CON-000102', 'MN-CON-000103', 'MN-CON-000104', 'MN-CON-000105', 'MN-CON-000106', 'MN-CON-000107', 'MN-CON-000108', 'MN-CON-000109', 'MN-CON-000110', 'MN-CON-000111']
PASS T10a manifest count matches pathways — manifest=4 actual=4
PASS T10b pathways ids contiguous from 1 (deletion breaks this) — ids=['MN-PTH-000001', 'MN-PTH-000002', 'MN-PTH-000003', 'MN-PTH-000004']
PASS T10a manifest count matches concepts — manifest=13 actual=13
PASS T10a manifest count matches ai_agents — manifest=5 actual=5
PASS T10b ai_agents ids contiguous from 1 (deletion breaks this) — ids=['MN-AGT-000001', 'MN-AGT-000002', 'MN-AGT-000003', 'MN-AGT-000004', 'MN-AGT-000005']
PASS T10a manifest count matches guided_paths — manifest=3 actual=3
PASS T10b guided_paths ids contiguous from 1 (deletion breaks this) — ids=['MN-GP-000001', 'MN-GP-000002', 'MN-GP-000003']
PASS T10c revision_history of MN-THM-000001 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]
PASS T10c revision_history of MN-THM-000002 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
PASS T10c revision_history of MN-THM-000003 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17]
PASS T10c revision_history of MN-THM-000004 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18]
PASS T10c revision_history of MN-THM-000005 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17]
PASS T10c revision_history of MN-THM-000006 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17]
PASS T10c revision_history of MN-THM-000007 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
PASS T10c revision_history of MN-THM-000008 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]
PASS T10c revision_history of MN-THM-000009 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
PASS T10c revision_history of MN-THM-000010 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]
PASS T10c revision_history of MN-THM-000011 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]
PASS T10c revision_history of MN-THM-000012 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17]
PASS T10c revision_history of MN-THM-000013 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
PASS T10c revision_history of MN-THM-000014 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
PASS T10c revision_history of MN-THM-000015 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
PASS T10c revision_history of MN-THM-000016 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
PASS T10c revision_history of MN-THM-000017 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
PASS T10c revision_history of MN-THM-000018 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]
PASS T10c revision_history of MN-THM-000019 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]
PASS T10c revision_history of MN-THM-000020 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]
PASS T10c revision_history of MN-THM-000021 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]
PASS T10c revision_history of MN-THM-000022 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]
PASS T10c revision_history of MN-THM-000023 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]
PASS T10c revision_history of MN-THM-000024 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]
PASS T10c revision_history of MN-THM-000025 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]
PASS T10c revision_history of MN-THM-000026 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]
PASS T10c revision_history of MN-THM-000027 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
PASS T10c revision_history of MN-THM-000028 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]
PASS T10c revision_history of MN-THM-000029 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]
PASS T10c revision_history of MN-THM-000030 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]
PASS T10c revision_history of MN-THM-000031 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
PASS T10c revision_history of MN-THM-000032 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17]
PASS T10c revision_history of MN-THM-000033 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
PASS T10c revision_history of MN-THM-000034 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
PASS T10c revision_history of MN-THM-000035 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
PASS T10c revision_history of MN-THM-000036 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
PASS T10c revision_history of MN-THM-000037 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
PASS T10c revision_history of MN-THM-000038 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
PASS T10c revision_history of MN-THM-000039 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
PASS T10c revision_history of MN-THM-000040 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
PASS T10c revision_history of MN-THM-000041 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
PASS T10c revision_history of MN-THM-000042 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
PASS T10c revision_history of MN-THM-000043 contiguous from 1 — versions=[1, 2, 3, 4, 5]
PASS T10c revision_history of MN-THM-000044 contiguous from 1 — versions=[1, 2, 3, 4, 5]
PASS T10c revision_history of MN-THM-000045 contiguous from 1 — versions=[1, 2, 3, 4, 5]
PASS T10c revision_history of MN-THM-000046 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6]
PASS T10c revision_history of MN-THM-000047 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6]
PASS T10c revision_history of MN-THM-000048 contiguous from 1 — versions=[1, 2, 3, 4, 5]
PASS T10c revision_history of MN-THM-000049 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6]
PASS T10c revision_history of MN-THM-000050 contiguous from 1 — versions=[1, 2, 3, 4, 5]
PASS T10c revision_history of MN-THM-000051 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
PASS T10c revision_history of MN-THM-000052 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-THM-000053 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-THM-000054 contiguous from 1 — versions=[1, 2, 3, 4]
PASS T10c revision_history of MN-THM-000055 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-THM-000056 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-THM-000057 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-THM-000058 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-THM-000059 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-THM-000060 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-THM-000061 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-THM-000062 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-THM-000063 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-THM-000064 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000065 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000066 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000067 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000068 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000069 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000070 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000071 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-THM-000072 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000073 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000074 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000075 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000076 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000077 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000078 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000079 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-THM-000080 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000081 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000082 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000083 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000084 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000085 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000086 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000087 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000001 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-PRF-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000005 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-PRF-000006 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-PRF-000007 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000008 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000009 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000010 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000011 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000012 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-PRF-000013 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-PRF-000014 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-PRF-000015 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000016 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000017 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-PRF-000018 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000019 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000020 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000021 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000022 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000023 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000024 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000025 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000026 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000027 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000028 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000029 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000030 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000031 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000032 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000033 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000034 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000035 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000036 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000037 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000038 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000039 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000040 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000041 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000042 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000043 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000044 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000045 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000046 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000047 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000048 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000049 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000050 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000051 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000052 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000053 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000054 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000055 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000056 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000057 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000058 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000059 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000060 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000061 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000062 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000063 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000064 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000065 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000066 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000067 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000068 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000069 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000070 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000071 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000072 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000073 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000074 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000075 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000076 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000077 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000078 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000079 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000080 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000081 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-PRF-000082 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-PRF-000083 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000084 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-PRF-000085 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000086 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-PRF-000087 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000088 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000089 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-PRF-000090 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000091 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000092 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000093 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000094 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000095 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000096 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000097 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000098 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000099 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000100 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000101 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000102 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000103 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000104 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000105 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000106 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-PRF-000107 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000108 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000109 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000110 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000111 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000112 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000113 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000114 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-PRF-000115 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000116 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000117 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000118 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000119 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000120 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000121 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000122 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000006 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000007 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000008 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000009 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000010 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000011 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000012 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000013 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000014 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000015 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000016 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000017 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000018 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000019 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000020 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000021 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000022 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000023 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000024 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000025 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000026 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000027 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000028 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000029 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000030 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000031 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000032 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000033 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000034 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000035 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000036 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000037 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000038 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000039 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000040 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000041 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-FML-000042 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000043 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-FML-000044 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000045 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000046 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000047 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000048 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000049 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000050 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000051 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000052 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000053 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000054 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000055 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000056 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000057 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000058 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000059 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000060 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000061 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000062 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000063 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000064 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000065 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000066 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000067 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000068 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000069 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000070 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000071 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000072 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-FML-000073 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000074 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000075 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000076 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000077 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000078 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000079 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000080 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000081 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000082 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000083 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000084 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000085 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000086 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000087 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000088 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000089 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000090 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000091 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000092 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000093 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000094 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000095 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000096 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000097 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000098 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000099 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000100 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000101 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000102 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000103 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000104 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000105 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000106 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000107 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000108 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000006 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000007 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-VRF-000008 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-VRF-000009 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000010 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000011 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000012 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000013 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000014 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000015 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000016 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000017 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000018 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000019 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000020 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000021 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000022 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000023 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000024 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000025 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000026 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000027 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000028 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000029 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000030 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000031 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000042 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000043 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000044 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000032 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000033 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000034 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000035 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000036 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000037 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000038 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000039 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000040 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000041 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000045 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000046 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000047 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000048 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000049 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000050 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000051 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000052 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000053 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000054 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000055 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000056 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000057 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000058 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000059 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000060 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000061 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000062 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000063 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000064 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000065 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000066 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000067 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000068 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000069 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000070 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000071 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000072 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000073 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-VRF-000074 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000075 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000076 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000077 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000078 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000079 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000080 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000081 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000082 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000083 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000084 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000085 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000086 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-VRF-000087 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-VRF-000088 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-VRF-000089 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-VRF-000090 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-VRF-000091 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-VRF-000092 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-VRF-000093 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-VRF-000094 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-VRF-000095 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-VRF-000096 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-VRF-000097 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-VRF-000098 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-VRF-000099 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-VRF-000100 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-VRF-000101 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-VRF-000102 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-VRF-000103 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-VRF-000104 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-VRF-000105 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-VRF-000106 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-VRF-000107 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-VRF-000108 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-VRF-000109 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-SRC-000001 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-SRC-000002 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-SRC-000003 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-SRC-000004 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-SRC-000005 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-SRC-000006 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000007 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000008 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]
PASS T10c revision_history of MN-SRC-000009 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000010 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000011 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000012 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000013 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000014 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000015 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-SRC-000016 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000017 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-SRC-000018 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-SRC-000019 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000020 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000021 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000022 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000023 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000024 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000025 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000026 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000027 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-SRC-000028 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000029 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-SRC-000030 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000031 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000032 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000033 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000034 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000035 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000036 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000037 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000038 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000039 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000040 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000041 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000042 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000043 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000044 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000045 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000046 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000047 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000048 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000049 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000050 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000051 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000052 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000053 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000054 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000055 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000056 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000057 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000058 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000059 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000060 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000061 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000062 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000063 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000064 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000065 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000066 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000067 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000068 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000069 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000070 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000071 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000072 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000073 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000074 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000075 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000076 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000077 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000078 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000079 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000080 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000081 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000082 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000083 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000084 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000085 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000086 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000087 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000088 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000089 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000090 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000091 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000092 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000093 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000094 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000095 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-SRC-000096 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000097 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000098 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000099 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000100 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000101 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000102 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000103 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000104 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000105 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000106 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000107 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000108 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000109 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000110 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000111 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000112 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000113 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000114 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000115 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000116 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000117 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000118 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000119 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000120 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000121 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000122 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000123 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000124 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000125 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000126 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000127 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-SRC-000128 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000129 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000130 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000131 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-SRC-000132 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000133 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000134 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000135 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-SRC-000136 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000137 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000138 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000139 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000140 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000141 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-SRC-000142 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000143 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000144 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000145 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000146 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000147 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000148 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000149 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-SRC-000150 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000151 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000152 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000153 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000154 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000155 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000156 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000157 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000158 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000159 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000160 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000161 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000162 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000163 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000164 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000165 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000166 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000167 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000168 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000169 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000170 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000171 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000172 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000173 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000174 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000175 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000176 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000177 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000178 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000179 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000180 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000181 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000182 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000183 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000184 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000185 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000186 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000187 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-SRC-000188 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000189 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000190 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000191 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000192 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000193 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000194 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000195 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000196 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000197 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000198 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000199 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000200 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000201 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000202 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000203 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000204 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000205 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000206 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-SRC-000207 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000208 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000209 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000210 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000211 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000212 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000213 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000214 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000215 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000216 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000217 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000218 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000219 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000220 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000221 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000222 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000223 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000006 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000007 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000008 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000009 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000010 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000011 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000012 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000013 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000014 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000015 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000016 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000017 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000018 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000019 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000020 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000021 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000022 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000023 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000024 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000025 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000026 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000027 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000028 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000029 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000030 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000031 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000032 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000033 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000034 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000035 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000036 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000037 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000038 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000039 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000040 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000041 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000042 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000043 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000044 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000045 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000046 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000047 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000048 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000049 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000050 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000051 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000052 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000053 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000054 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000055 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000056 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000057 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000058 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000059 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000060 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000061 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000062 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000063 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000064 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000065 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000066 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000067 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000068 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000069 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000070 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000071 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000072 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000073 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000074 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000075 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000076 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000077 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000078 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000079 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000080 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000081 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000082 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000083 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000084 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000085 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000086 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000087 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000088 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000089 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000090 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000091 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000092 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000093 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000094 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000095 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000096 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000097 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000098 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000099 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000100 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000101 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000102 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000103 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000104 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000105 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000106 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000107 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000108 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000109 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000110 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000111 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000112 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000113 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000114 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000115 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000116 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000117 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000118 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000119 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000120 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000121 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000122 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000123 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000124 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000125 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000126 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000127 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000128 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000129 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000130 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000131 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000132 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000133 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000134 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000135 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000136 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000137 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000138 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000139 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000140 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000141 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000142 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000143 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000144 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000145 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000146 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000147 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000148 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000149 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000150 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000151 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000152 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000153 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000154 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000155 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000156 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000157 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000158 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000159 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000160 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000161 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000162 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000163 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000164 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000165 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000166 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000167 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000168 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000169 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000170 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000171 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000172 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000173 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000174 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000175 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000176 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000177 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000178 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000179 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000180 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000181 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000182 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000183 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000184 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000185 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000186 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000187 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000188 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000189 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000190 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000001 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-CON-000002 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-CON-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000006 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000007 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000008 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000009 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000010 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000011 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000012 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000013 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000014 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000015 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000016 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000017 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000018 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000019 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000020 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000021 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000022 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000023 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000024 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000025 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000026 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000027 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000028 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000029 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000030 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000031 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000032 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000033 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000034 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000035 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000036 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000037 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000038 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000039 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000040 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000041 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000042 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000043 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000044 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-CON-000045 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000046 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000047 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000048 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000049 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000050 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000051 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000052 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000053 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000054 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000055 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000056 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000057 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000058 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000059 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000060 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000061 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000062 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000063 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000064 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000065 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000066 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000067 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000068 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000069 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000070 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000071 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000072 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000073 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000074 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000075 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000076 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000077 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000078 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000079 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000080 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000081 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000082 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000083 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000084 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000085 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000086 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000087 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000088 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000089 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000090 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000091 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000092 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000093 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000094 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000095 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000096 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000097 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000098 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000099 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000100 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000101 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000102 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000103 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000104 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000105 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000106 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000107 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000108 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000109 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000110 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000111 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PTH-000001 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9]
PASS T10c revision_history of MN-PTH-000002 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
PASS T10c revision_history of MN-PTH-000003 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22]
PASS T10c revision_history of MN-PTH-000004 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9]
PASS T10c revision_history of c-prime contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of c-div contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of c-contra contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of c-induct contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of c-right contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of c-cont contiguous from 1 — versions=[1]
PASS T10c revision_history of c-inner contiguous from 1 — versions=[1]
PASS T10c revision_history of c-limit contiguous from 1 — versions=[1]
PASS T10c revision_history of c-linalg contiguous from 1 — versions=[1]
PASS T10c revision_history of c-cardinality contiguous from 1 — versions=[1]
PASS T10c revision_history of c-affine contiguous from 1 — versions=[1]
PASS T10c revision_history of c-circle contiguous from 1 — versions=[1]
PASS T10c revision_history of c-probability contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-AGT-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-AGT-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-AGT-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-AGT-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-AGT-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-GP-000001 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-GP-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-GP-000003 contiguous from 1 — versions=[1, 2]
PASS T10d revision_chain recomputes (hash chain over current versions) — 975 entries, 975 records
PASS T10f chain anchor matches the model (tip + cumulative tip + length + model SHA + manifest counts) — anchor tip=3fa4ad582726 model tip=3fa4ad582726 anchor cumulative=650381242e87 current=650381242e87 anchor model sha=60d1cc1ec7a3 current=60d1cc1ec7a3
PASS T10e dated tombstone for the intentional NQE 8.7 removal — 1 tombstone(s)
PASS T10g anchor pins tombstones + environment hashes, tombstone count and per-tombstone hashes — anchor tombstones=3f7472b17ed6 current=3f7472b17ed6 anchor env=23a830bfef34 current=23a830bfef34 anchor count=1 actual=1 anchor tombstone_hashes=['64ef62fe'] current=['64ef62fe']
PASS T11a publication_reference of MN-THM-000001 resolves to MN-SRC keys with URLs — ['MN-SRC-000001']
PASS T11a publication_reference of MN-THM-000002 resolves to MN-SRC keys with URLs — ['MN-SRC-000004', 'MN-SRC-000005', 'MN-SRC-000015']
PASS T11a publication_reference of MN-THM-000003 resolves to MN-SRC keys with URLs — ['MN-SRC-000009', 'MN-SRC-000013', 'MN-SRC-000014']
PASS T11a publication_reference of MN-THM-000004 resolves to MN-SRC keys with URLs — ['MN-SRC-000002', 'MN-SRC-000003']
PASS T11a publication_reference of MN-THM-000005 resolves to MN-SRC keys with URLs — ['MN-SRC-000016', 'MN-SRC-000017', 'MN-SRC-000018']
PASS T11a publication_reference of MN-THM-000006 resolves to MN-SRC keys with URLs — ['MN-SRC-000017', 'MN-SRC-000019']
PASS T11a publication_reference of MN-THM-000007 resolves to MN-SRC keys with URLs — ['MN-SRC-000021', 'MN-SRC-000022', 'MN-SRC-000023']
PASS T11a publication_reference of MN-THM-000008 resolves to MN-SRC keys with URLs — ['MN-SRC-000024', 'MN-SRC-000025', 'MN-SRC-000026']
PASS T11a publication_reference of MN-THM-000009 resolves to MN-SRC keys with URLs — ['MN-SRC-000027', 'MN-SRC-000028']
PASS T11a publication_reference of MN-THM-000010 resolves to MN-SRC keys with URLs — ['MN-SRC-000029', 'MN-SRC-000030']
PASS T11a publication_reference of MN-THM-000011 resolves to MN-SRC keys with URLs — ['MN-SRC-000032', 'MN-SRC-000031']
PASS T11a publication_reference of MN-THM-000012 resolves to MN-SRC keys with URLs — ['MN-SRC-000033', 'MN-SRC-000034']
PASS T11a publication_reference of MN-THM-000013 resolves to MN-SRC keys with URLs — ['MN-SRC-000036', 'MN-SRC-000037']
PASS T11a publication_reference of MN-THM-000014 resolves to MN-SRC keys with URLs — ['MN-SRC-000038', 'MN-SRC-000039']
PASS T11a publication_reference of MN-THM-000015 resolves to MN-SRC keys with URLs — ['MN-SRC-000041', 'MN-SRC-000042']
PASS T11a publication_reference of MN-THM-000016 resolves to MN-SRC keys with URLs — ['MN-SRC-000045', 'MN-SRC-000044']
PASS T11a publication_reference of MN-THM-000017 resolves to MN-SRC keys with URLs — ['MN-SRC-000047', 'MN-SRC-000048']
PASS T11a publication_reference of MN-THM-000018 resolves to MN-SRC keys with URLs — ['MN-SRC-000049', 'MN-SRC-000050']
PASS T11a publication_reference of MN-THM-000019 resolves to MN-SRC keys with URLs — ['MN-SRC-000051', 'MN-SRC-000052']
PASS T11a publication_reference of MN-THM-000020 resolves to MN-SRC keys with URLs — ['MN-SRC-000053', 'MN-SRC-000054', 'MN-SRC-000055']
PASS T11a publication_reference of MN-THM-000021 resolves to MN-SRC keys with URLs — ['MN-SRC-000056', 'MN-SRC-000057', 'MN-SRC-000058']
PASS T11a publication_reference of MN-THM-000022 resolves to MN-SRC keys with URLs — ['MN-SRC-000059', 'MN-SRC-000060']
PASS T11a publication_reference of MN-THM-000023 resolves to MN-SRC keys with URLs — ['MN-SRC-000061', 'MN-SRC-000062']
PASS T11a publication_reference of MN-THM-000024 resolves to MN-SRC keys with URLs — ['MN-SRC-000063', 'MN-SRC-000064']
PASS T11a publication_reference of MN-THM-000025 resolves to MN-SRC keys with URLs — ['MN-SRC-000065', 'MN-SRC-000066']
PASS T11a publication_reference of MN-THM-000026 resolves to MN-SRC keys with URLs — ['MN-SRC-000067', 'MN-SRC-000068']
PASS T11a publication_reference of MN-THM-000027 resolves to MN-SRC keys with URLs — ['MN-SRC-000069', 'MN-SRC-000070', 'MN-SRC-000079']
PASS T11a publication_reference of MN-THM-000028 resolves to MN-SRC keys with URLs — ['MN-SRC-000071', 'MN-SRC-000072']
PASS T11a publication_reference of MN-THM-000029 resolves to MN-SRC keys with URLs — ['MN-SRC-000072', 'MN-SRC-000073']
PASS T11a publication_reference of MN-THM-000030 resolves to MN-SRC keys with URLs — ['MN-SRC-000074', 'MN-SRC-000075']
PASS T11a publication_reference of MN-THM-000031 resolves to MN-SRC keys with URLs — ['MN-SRC-000076', 'MN-SRC-000077', 'MN-SRC-000078']
PASS T11a publication_reference of MN-THM-000032 resolves to MN-SRC keys with URLs — ['MN-SRC-000080', 'MN-SRC-000081', 'MN-SRC-000082']
PASS T11a publication_reference of MN-THM-000033 resolves to MN-SRC keys with URLs — ['MN-SRC-000090']
PASS T11a publication_reference of MN-THM-000034 resolves to MN-SRC keys with URLs — ['MN-SRC-000098', 'MN-SRC-000096']
PASS T11a publication_reference of MN-THM-000035 resolves to MN-SRC keys with URLs — ['MN-SRC-000102', 'MN-SRC-000103']
PASS T11a publication_reference of MN-THM-000036 resolves to MN-SRC keys with URLs — ['MN-SRC-000104', 'MN-SRC-000105']
PASS T11a publication_reference of MN-THM-000037 resolves to MN-SRC keys with URLs — ['MN-SRC-000106', 'MN-SRC-000107']
PASS T11a publication_reference of MN-THM-000038 resolves to MN-SRC keys with URLs — ['MN-SRC-000108', 'MN-SRC-000109']
PASS T11a publication_reference of MN-THM-000039 resolves to MN-SRC keys with URLs — ['MN-SRC-000110', 'MN-SRC-000111']
PASS T11a publication_reference of MN-THM-000040 resolves to MN-SRC keys with URLs — ['MN-SRC-000112', 'MN-SRC-000113']
PASS T11a publication_reference of MN-THM-000041 resolves to MN-SRC keys with URLs — ['MN-SRC-000114', 'MN-SRC-000115']
PASS T11a publication_reference of MN-THM-000042 resolves to MN-SRC keys with URLs — ['MN-SRC-000116', 'MN-SRC-000117']
PASS T11a publication_reference of MN-THM-000043 resolves to MN-SRC keys with URLs — ['MN-SRC-000121', 'MN-SRC-000122']
PASS T11a publication_reference of MN-THM-000044 resolves to MN-SRC keys with URLs — ['MN-SRC-000123', 'MN-SRC-000124']
PASS T11a publication_reference of MN-THM-000045 resolves to MN-SRC keys with URLs — ['MN-SRC-000125', 'MN-SRC-000126']
PASS T11a publication_reference of MN-THM-000046 resolves to MN-SRC keys with URLs — ['MN-SRC-000127', 'MN-SRC-000128']
PASS T11a publication_reference of MN-THM-000047 resolves to MN-SRC keys with URLs — ['MN-SRC-000129', 'MN-SRC-000130', 'MN-SRC-000131']
PASS T11a publication_reference of MN-THM-000048 resolves to MN-SRC keys with URLs — ['MN-SRC-000132', 'MN-SRC-000133', 'MN-SRC-000134']
PASS T11a publication_reference of MN-THM-000049 resolves to MN-SRC keys with URLs — ['MN-SRC-000135', 'MN-SRC-000136', 'MN-SRC-000137']
PASS T11a publication_reference of MN-THM-000050 resolves to MN-SRC keys with URLs — ['MN-SRC-000138', 'MN-SRC-000139']
PASS T11a publication_reference of MN-THM-000051 resolves to MN-SRC keys with URLs — ['MN-SRC-000143', 'MN-SRC-000140']
PASS T11a publication_reference of MN-THM-000052 resolves to MN-SRC keys with URLs — ['MN-SRC-000144', 'MN-SRC-000145']
PASS T11a publication_reference of MN-THM-000053 resolves to MN-SRC keys with URLs — ['MN-SRC-000146', 'MN-SRC-000147']
PASS T11a publication_reference of MN-THM-000054 resolves to MN-SRC keys with URLs — ['MN-SRC-000148', 'MN-SRC-000149']
PASS T11a publication_reference of MN-THM-000055 resolves to MN-SRC keys with URLs — ['MN-SRC-000150', 'MN-SRC-000151']
PASS T11a publication_reference of MN-THM-000056 resolves to MN-SRC keys with URLs — ['MN-SRC-000152', 'MN-SRC-000153']
PASS T11a publication_reference of MN-THM-000057 resolves to MN-SRC keys with URLs — ['MN-SRC-000154', 'MN-SRC-000155']
PASS T11a publication_reference of MN-THM-000058 resolves to MN-SRC keys with URLs — ['MN-SRC-000156', 'MN-SRC-000157']
PASS T11a publication_reference of MN-THM-000059 resolves to MN-SRC keys with URLs — ['MN-SRC-000158', 'MN-SRC-000159']
PASS T11a publication_reference of MN-THM-000060 resolves to MN-SRC keys with URLs — ['MN-SRC-000160', 'MN-SRC-000161']
PASS T11a publication_reference of MN-THM-000061 resolves to MN-SRC keys with URLs — ['MN-SRC-000162', 'MN-SRC-000163']
PASS T11a publication_reference of MN-THM-000062 resolves to MN-SRC keys with URLs — ['MN-SRC-000164', 'MN-SRC-000165']
PASS T11a publication_reference of MN-THM-000063 resolves to MN-SRC keys with URLs — ['MN-SRC-000166', 'MN-SRC-000167']
PASS T11a publication_reference of MN-THM-000064 resolves to MN-SRC keys with URLs — ['MN-SRC-000168', 'MN-SRC-000169']
PASS T11a publication_reference of MN-THM-000065 resolves to MN-SRC keys with URLs — ['MN-SRC-000170', 'MN-SRC-000171', 'MN-SRC-000172']
PASS T11a publication_reference of MN-THM-000066 resolves to MN-SRC keys with URLs — ['MN-SRC-000173', 'MN-SRC-000174', 'MN-SRC-000175']
PASS T11a publication_reference of MN-THM-000067 resolves to MN-SRC keys with URLs — ['MN-SRC-000176', 'MN-SRC-000177']
PASS T11a publication_reference of MN-THM-000068 resolves to MN-SRC keys with URLs — ['MN-SRC-000178', 'MN-SRC-000179', 'MN-SRC-000180']
PASS T11a publication_reference of MN-THM-000069 resolves to MN-SRC keys with URLs — ['MN-SRC-000181', 'MN-SRC-000182', 'MN-SRC-000183']
PASS T11a publication_reference of MN-THM-000070 resolves to MN-SRC keys with URLs — ['MN-SRC-000184', 'MN-SRC-000185']
PASS T11a publication_reference of MN-THM-000071 resolves to MN-SRC keys with URLs — ['MN-SRC-000186', 'MN-SRC-000187']
PASS T11a publication_reference of MN-THM-000072 resolves to MN-SRC keys with URLs — ['MN-SRC-000188', 'MN-SRC-000189']
PASS T11a publication_reference of MN-THM-000073 resolves to MN-SRC keys with URLs — ['MN-SRC-000190', 'MN-SRC-000191', 'MN-SRC-000192']
PASS T11a publication_reference of MN-THM-000074 resolves to MN-SRC keys with URLs — ['MN-SRC-000193', 'MN-SRC-000194']
PASS T11a publication_reference of MN-THM-000075 resolves to MN-SRC keys with URLs — ['MN-SRC-000195', 'MN-SRC-000196', 'MN-SRC-000197']
PASS T11a publication_reference of MN-THM-000076 resolves to MN-SRC keys with URLs — ['MN-SRC-000198', 'MN-SRC-000199', 'MN-SRC-000200']
PASS T11a publication_reference of MN-THM-000077 resolves to MN-SRC keys with URLs — ['MN-SRC-000201', 'MN-SRC-000202']
PASS T11a publication_reference of MN-THM-000078 resolves to MN-SRC keys with URLs — ['MN-SRC-000203', 'MN-SRC-000204']
PASS T11a publication_reference of MN-THM-000079 resolves to MN-SRC keys with URLs — ['MN-SRC-000205', 'MN-SRC-000206']
PASS T11a publication_reference of MN-THM-000080 resolves to MN-SRC keys with URLs — ['MN-SRC-000207', 'MN-SRC-000208']
PASS T11a publication_reference of MN-THM-000081 resolves to MN-SRC keys with URLs — ['MN-SRC-000209', 'MN-SRC-000210']
PASS T11a publication_reference of MN-THM-000082 resolves to MN-SRC keys with URLs — ['MN-SRC-000211', 'MN-SRC-000212']
PASS T11a publication_reference of MN-THM-000083 resolves to MN-SRC keys with URLs — ['MN-SRC-000213', 'MN-SRC-000214']
PASS T11a publication_reference of MN-THM-000084 resolves to MN-SRC keys with URLs — ['MN-SRC-000215', 'MN-SRC-000216']
PASS T11a publication_reference of MN-THM-000085 resolves to MN-SRC keys with URLs — ['MN-SRC-000217', 'MN-SRC-000218']
PASS T11a publication_reference of MN-THM-000086 resolves to MN-SRC keys with URLs — ['MN-SRC-000219', 'MN-SRC-000220', 'MN-SRC-000221']
PASS T11a publication_reference of MN-THM-000087 resolves to MN-SRC keys with URLs — ['MN-SRC-000222', 'MN-SRC-000223']
PASS T11b MN-PRF-000003 peer-reviewed 'present' backed by a qualifying source — ref=MN-SRC-000007 source_type=peer_reviewed_journal
PASS T11b MN-PRF-000021 peer-reviewed 'present' backed by a qualifying source — ref=MN-SRC-000036 source_type=peer_reviewed_journal
PASS T11b MN-PRF-000060 peer-reviewed 'present' backed by a qualifying source — ref=MN-SRC-000090 source_type=peer_reviewed_journal
PASS T11b MN-PRF-000061 peer-reviewed 'present' backed by a qualifying source — ref=MN-SRC-000098 source_type=peer_reviewed_journal
PASS T11b MN-PRF-000086 peer-reviewed 'present' backed by a qualifying source — ref=MN-SRC-000143 source_type=peer_reviewed_journal
PASS T12a latest.json exists and parses
PASS T12b latest.json result is PASS/FAIL/ERROR — result=PASS
PASS T12c latest.json run_file exists in runs/ — run_file=run-20261221T042930983270Z.json
PASS T12d latest.json run_finished_utc is a valid ISO timestamp — run_finished_utc=2026-12-21T04:29:30.983074+00:00
PASS T12e latest.json verify_file_sha256 == model pin == on-disk file hash — latest=a7b3794de7cc model=a7b3794de7cc disk=a7b3794de7cc
PASS T12e latest.json test_file_sha256 == model pin == on-disk file hash — latest=6aba60dad635 model=6aba60dad635 disk=6aba60dad635
PASS T12f latest.json is byte-identical to runs/<run_file> on disk — run file sha=1747549873a4 latest sha=1747549873a4
PASS T12g latest.json OBSERVED lean_toolchain / mathlib_rev match the model pins — observed toolchain=leanprover/lean4:v4.36.0 mathlib=fc4f59e577fe pinned toolchain=4.36.0 model toolchain=4.36.0 model mathlib=fc4f59e577fe
PASS T13a theorem statements non-empty and distinct — 87 statements, 87 distinct
PASS T13b MN-THM-000001 author resolves to a contributor or 'unknown' — author=['MN-CON-000001']
PASS T13c MN-THM-000001 date present — date=c. 300 BCE
PASS T13d MN-THM-000001 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000002 author resolves to a contributor or 'unknown' — author=unknown
PASS T13c MN-THM-000002 date present — date=Earliest surviving reference in Aristotle, Prior Analytics I.23 (c. 350 BCE — standard scholarly estimate, not stated in the text)
PASS T13d MN-THM-000002 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000003 author resolves to a contributor or 'unknown' — author=unknown
PASS T13c MN-THM-000003 date present — date=Unknown for the original result
PASS T13d MN-THM-000003 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000004 author resolves to a contributor or 'unknown' — author=['MN-CON-000001']
PASS T13c MN-THM-000004 date present — date=c. 300 BCE for Euclid's proof, Elements Book I, Proposition 47 (forward) and Proposition 48 (converse)
PASS T13d MN-THM-000004 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000005 author resolves to a contributor or 'unknown' — author=['MN-CON-000001', 'MN-CON-000005']
PASS T13c MN-THM-000005 date present — date=c. 300 BCE (Euclid); 1801 (Gauss, explicit full statement and proof)
PASS T13d MN-THM-000005 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000006 author resolves to a contributor or 'unknown' — author=['MN-CON-000001']
PASS T13c MN-THM-000006 date present — date=c. 300 BCE
PASS T13d MN-THM-000006 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000007 author resolves to a contributor or 'unknown' — author=['MN-CON-000006', 'MN-CON-000007']
PASS T13c MN-THM-000007 date present — date=1624 / 1779
PASS T13d MN-THM-000007 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000008 author resolves to a contributor or 'unknown' — author=['MN-CON-000008', 'MN-CON-000003']
PASS T13c MN-THM-000008 date present — date=1640 / 1736
PASS T13d MN-THM-000008 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000009 author resolves to a contributor or 'unknown' — author=['MN-CON-000001']
PASS T13c MN-THM-000009 date present — date=c. 300 BCE
PASS T13d MN-THM-000009 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000010 author resolves to a contributor or 'unknown' — author=['MN-CON-000001']
PASS T13c MN-THM-000010 date present — date=c. 300 BCE
PASS T13d MN-THM-000010 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000011 author resolves to a contributor or 'unknown' — author=['MN-CON-000009', 'MN-CON-000010']
PASS T13c MN-THM-000011 date present — date=1622 (first written reference); 1834 (Dirichlet's formal treatment)
PASS T13d MN-THM-000011 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000012 author resolves to a contributor or 'unknown' — author=['MN-CON-000011', 'MN-CON-000012']
PASS T13c MN-THM-000012 date present — date=c. 1000 (first appearance); 1654 (rigorous proof)
PASS T13d MN-THM-000012 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000013 author resolves to a contributor or 'unknown' — author=['MN-CON-000013']
PASS T13c MN-THM-000013 date present — date=1891
PASS T13d MN-THM-000013 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000014 author resolves to a contributor or 'unknown' — author=['MN-CON-000014']
PASS T13c MN-THM-000014 date present — date=c. 1350
PASS T13d MN-THM-000014 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000015 author resolves to a contributor or 'unknown' — author=['MN-CON-000015']
PASS T13c MN-THM-000015 date present — date=1821 (Cauchy's general proof); two-variable case implicit in Euclid, Elements V.25
PASS T13d MN-THM-000015 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000016 author resolves to a contributor or 'unknown' — author=['MN-CON-000016']
PASS T13c MN-THM-000016 date present — date=1817
PASS T13d MN-THM-000016 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000017 author resolves to a contributor or 'unknown' — author=['MN-CON-000017', 'MN-CON-000018']
PASS T13c MN-THM-000017 date present — date=c. 1000 (first stated); first proof 1771
PASS T13d MN-THM-000017 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000018 author resolves to a contributor or 'unknown' — author=['MN-CON-000019', 'MN-CON-000020']
PASS T13c MN-THM-000018 date present — date=3rd–5th century CE (problem); complete solution 1247
PASS T13d MN-THM-000018 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000019 author resolves to a contributor or 'unknown' — author=['MN-CON-000003']
PASS T13c MN-THM-000019 date present — date=1763
PASS T13d MN-THM-000019 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000020 author resolves to a contributor or 'unknown' — author=unknown
PASS T13c MN-THM-000020 date present — date=unknown (Descartes credited with devising the test, 17th century)
PASS T13d MN-THM-000020 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000021 author resolves to a contributor or 'unknown' — author=['MN-CON-000015', 'MN-CON-000021', 'MN-CON-000022']
PASS T13c MN-THM-000021 date present — date=1821 (sums); 1859 / 1888 (integrals)
PASS T13d MN-THM-000021 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000022 author resolves to a contributor or 'unknown' — author=unknown
PASS T13c MN-THM-000022 date present — date=unknown (classical property of the natural numbers, equivalent to induction)
PASS T13d MN-THM-000022 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000023 author resolves to a contributor or 'unknown' — author=unknown
PASS T13c MN-THM-000023 date present — date=unknown (implicit in Euclid, Elements VII, c. 300 BCE; stated form later)
PASS T13d MN-THM-000023 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000024 author resolves to a contributor or 'unknown' — author=['MN-CON-000016', 'MN-CON-000023', 'MN-CON-000013']
PASS T13c MN-THM-000024 date present — date=1817 (Bolzano); 1872 (Dedekind, Cantor)
PASS T13d MN-THM-000024 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000025 author resolves to a contributor or 'unknown' — author=['MN-CON-000024', 'MN-CON-000025']
PASS T13c MN-THM-000025 date present — date=c. 4th century BCE (Eudoxus); c. 225 BCE (Archimedes)
PASS T13d MN-THM-000025 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000026 author resolves to a contributor or 'unknown' — author=['MN-CON-000016', 'MN-CON-000026']
PASS T13c MN-THM-000026 date present — date=1817 (Bolzano); 1860s (Weierstrass)
PASS T13d MN-THM-000026 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000027 author resolves to a contributor or 'unknown' — author=unknown
PASS T13c MN-THM-000027 date present — date=unknown (standard consequence of unique factorisation; the √2 case is classical — see MN-THM-000002)
PASS T13d MN-THM-000027 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000028 author resolves to a contributor or 'unknown' — author=['MN-CON-000027']
PASS T13c MN-THM-000028 date present — date=1691 (Rolle, polynomial case); general theorem first proved by Cauchy, 1823
PASS T13d MN-THM-000028 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000029 author resolves to a contributor or 'unknown' — author=['MN-CON-000018']
PASS T13c MN-THM-000029 date present — date=1797 (Lagrange); modern form stated and proved by Cauchy, 1823
PASS T13d MN-THM-000029 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000030 author resolves to a contributor or 'unknown' — author=unknown
PASS T13c MN-THM-000030 date present — date=unknown (geometric squeeze used by Archimedes and Eudoxus for π; modern limit formulation attributed to Gauss — no traced first proof of the limit statement is claimed)
PASS T13d MN-THM-000030 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000031 author resolves to a contributor or 'unknown' — author=['MN-CON-000016', 'MN-CON-000026']
PASS T13c MN-THM-000031 date present — date=1830s (Bolzano, Function Theory, unpublished until 1930); 1860 (Weierstrass)
PASS T13d MN-THM-000031 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000032 author resolves to a contributor or 'unknown' — author=['MN-CON-000028']
PASS T13c MN-THM-000032 date present — date=20 Nov 2026
PASS T13d MN-THM-000032 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000033 author resolves to a contributor or 'unknown' — author=['MN-CON-000032', 'MN-CON-000033']
PASS T13c MN-THM-000033 date present — date=1995
PASS T13d MN-THM-000033 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000034 author resolves to a contributor or 'unknown' — author=['MN-CON-000037']
PASS T13c MN-THM-000034 date present — date=2003
PASS T13d MN-THM-000034 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000035 author resolves to a contributor or 'unknown' — author=['MN-CON-000047', 'MN-CON-000048', 'MN-CON-000049', 'MN-CON-000050']
PASS T13c MN-THM-000035 date present — date=1668 (Gregory); 1670 (Barrow); 1684 (Leibniz, published)
PASS T13d MN-THM-000035 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000036 author resolves to a contributor or 'unknown' — author=['MN-CON-000003']
PASS T13c MN-THM-000036 date present — date=1737 (presented); 1744 (published)
PASS T13d MN-THM-000036 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000037 author resolves to a contributor or 'unknown' — author=['MN-CON-000003']
PASS T13c MN-THM-000037 date present — date=1644 (Mengoli, posed); 1734 (Euler, solved)
PASS T13d MN-THM-000037 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000038 author resolves to a contributor or 'unknown' — author=['MN-CON-000003', 'MN-CON-000053']
PASS T13c MN-THM-000038 date present — date=1737 (Euler); 1938 (Erdős)
PASS T13d MN-THM-000038 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000039 author resolves to a contributor or 'unknown' — author=['MN-CON-000052']
PASS T13c MN-THM-000039 date present — date=1850 (memoir); 1852 (published)
PASS T13d MN-THM-000039 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000040 author resolves to a contributor or 'unknown' — author=['MN-CON-000051', 'MN-CON-000052', 'MN-CON-000053']
PASS T13c MN-THM-000040 date present — date=1845 (Bertrand, conjectured); 1852 (Chebyshev, proved); 1932 (Erdős)
PASS T13d MN-THM-000040 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000041 author resolves to a contributor or 'unknown' — author=['MN-CON-000054', 'MN-CON-000055', 'MN-CON-000057', 'MN-CON-000005']
PASS T13c MN-THM-000041 date present — date=1792/93 (Gauss, conjectured); 1896 (Hadamard; de la Vallée Poussin, proved); 1949 (Erdős–Selberg)
PASS T13d MN-THM-000041 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000042 author resolves to a contributor or 'unknown' — author=['MN-CON-000010', 'MN-CON-000057', 'MN-CON-000003']
PASS T13c MN-THM-000042 date present — date=1775 (Euler, a = 1 case); 1837 (Dirichlet, proved); 1949 (Selberg, elementary)
PASS T13d MN-THM-000042 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000043 author resolves to a contributor or 'unknown' — author=['MN-CON-000005']
PASS T13c MN-THM-000043 date present — date=1801 (Gauss, first proof)
PASS T13d MN-THM-000043 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000044 author resolves to a contributor or 'unknown' — author=['MN-CON-000008', 'MN-CON-000003']
PASS T13c MN-THM-000044 date present — date=1640 (Fermat, stated); 1749 (Euler, proved)
PASS T13d MN-THM-000044 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000045 author resolves to a contributor or 'unknown' — author=['MN-CON-000018']
PASS T13c MN-THM-000045 date present — date=1621 (Bachet, stated); 1770 (Lagrange, proved)
PASS T13d MN-THM-000045 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000046 author resolves to a contributor or 'unknown' — author=['MN-CON-000008']
PASS T13c MN-THM-000046 date present — date=c.1640s (Fermat); 1670 (published)
PASS T13d MN-THM-000046 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000047 author resolves to a contributor or 'unknown' — author=['MN-CON-000058', 'MN-CON-000018']
PASS T13c MN-THM-000047 date present — date=1715 (Taylor)
PASS T13d MN-THM-000047 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000048 author resolves to a contributor or 'unknown' — author=['MN-CON-000059', 'MN-CON-000003']
PASS T13c MN-THM-000048 date present — date=1683 (Bernoulli); 1748 (Euler)
PASS T13d MN-THM-000048 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000049 author resolves to a contributor or 'unknown' — author=['MN-CON-000060', 'MN-CON-000013']
PASS T13c MN-THM-000049 date present — date=1872 (Heine)
PASS T13d MN-THM-000049 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000050 author resolves to a contributor or 'unknown' — author=['MN-CON-000061']
PASS T13c MN-THM-000050 date present — date=1922 (Banach)
PASS T13d MN-THM-000050 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000051 author resolves to a contributor or 'unknown' — author=['MN-CON-000065']
PASS T13c MN-THM-000051 date present — date=1974
PASS T13d MN-THM-000051 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000052 author resolves to a contributor or 'unknown' — author=['MN-CON-000018']
PASS T13c MN-THM-000052 date present — date=1771 (Lagrange, special case); 1861 (Jordan, general form)
PASS T13d MN-THM-000052 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000053 author resolves to a contributor or 'unknown' — author=['MN-CON-000005', 'MN-CON-000076']
PASS T13c MN-THM-000053 date present — date=1799 (Gauss); 1806 (Argand)
PASS T13d MN-THM-000053 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000054 author resolves to a contributor or 'unknown' — author=['MN-CON-000077', 'MN-CON-000078', 'MN-CON-000079']
PASS T13c MN-THM-000054 date present — date=1853 (Hamilton); 1858 (Cayley); 1878 (Frobenius)
PASS T13d MN-THM-000054 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000055 author resolves to a contributor or 'unknown' — author=unknown
PASS T13c MN-THM-000055 date present — date=standard textbook theorem
PASS T13d MN-THM-000055 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000056 author resolves to a contributor or 'unknown' — author=['MN-CON-000013', 'MN-CON-000023', 'MN-CON-000080']
PASS T13c MN-THM-000056 date present — date=1887 (Cantor, Dedekind); 1898 (Bernstein)
PASS T13d MN-THM-000056 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000057 author resolves to a contributor or 'unknown' — author=['MN-CON-000081', 'MN-CON-000001']
PASS T13c MN-THM-000057 date present — date=traditional (Thales); c. 300 BC (Euclid III.31)
PASS T13d MN-THM-000057 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000058 author resolves to a contributor or 'unknown' — author=['MN-CON-000059']
PASS T13c MN-THM-000058 date present — date=1668 (Sluse); 1689 (Bernoulli)
PASS T13d MN-THM-000058 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000059 author resolves to a contributor or 'unknown' — author=unknown
PASS T13c MN-THM-000059 date present — date=classical; Lardner 1848
PASS T13d MN-THM-000059 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000060 author resolves to a contributor or 'unknown' — author=['MN-CON-000082']
PASS T13c MN-THM-000060 date present — date=11th century (ibn Hud); 1678 (Ceva)
PASS T13d MN-THM-000060 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000061 author resolves to a contributor or 'unknown' — author=['MN-CON-000003']
PASS T13c MN-THM-000061 date present — date=1748 (Euler)
PASS T13d MN-THM-000061 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000062 author resolves to a contributor or 'unknown' — author=['MN-CON-000083', 'MN-CON-000020']
PASS T13c MN-THM-000062 date present — date=c. 60 AD (Heron); 1247 (Qin Jiushao)
PASS T13d MN-THM-000062 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000063 author resolves to a contributor or 'unknown' — author=['MN-CON-000084']
PASS T13c MN-THM-000063 date present — date=2nd century AD (Ptolemy, Almagest I)
PASS T13d MN-THM-000063 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000064 author resolves to a contributor or 'unknown' — author=['MN-CON-000085']
PASS T13c MN-THM-000064 date present — date=1906
PASS T13d MN-THM-000064 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000065 author resolves to a contributor or 'unknown' — author=['MN-CON-000086', 'MN-CON-000087']
PASS T13c MN-THM-000065 date present — date=1888 (Rogers) / 1889 (Hölder)
PASS T13d MN-THM-000065 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000066 author resolves to a contributor or 'unknown' — author=['MN-CON-000088']
PASS T13c MN-THM-000066 date present — date=1896
PASS T13d MN-THM-000066 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000067 author resolves to a contributor or 'unknown' — author=['MN-CON-000089']
PASS T13c MN-THM-000067 date present — date=1828 (special case)
PASS T13d MN-THM-000067 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000068 author resolves to a contributor or 'unknown' — author=['MN-CON-000090']
PASS T13c MN-THM-000068 date present — date=1855 (real eigenvalues); finite-dimensional diagonalisation classical thereafter
PASS T13d MN-THM-000068 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000069 author resolves to a contributor or 'unknown' — author=['MN-CON-000091']
PASS T13c MN-THM-000069 date present — date=1935
PASS T13d MN-THM-000069 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000070 author resolves to a contributor or 'unknown' — author=['MN-CON-000092', 'MN-CON-000093', 'MN-CON-000094']
PASS T13c MN-THM-000070 date present — date=1718 (de Moivre attribution); 1854 (da Silva); 1883 (Sylvester)
PASS T13d MN-THM-000070 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000071 author resolves to a contributor or 'unknown' — author=['MN-CON-000095']
PASS T13c MN-THM-000071 date present — date=1832
PASS T13d MN-THM-000071 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000072 author resolves to a contributor or 'unknown' — author=['MN-CON-000003']
PASS T13c MN-THM-000072 date present — date=1736
PASS T13d MN-THM-000072 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000073 author resolves to a contributor or 'unknown' — author=['MN-CON-000096']
PASS T13c MN-THM-000073 date present — date=1912
PASS T13d MN-THM-000073 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000074 author resolves to a contributor or 'unknown' — author=['MN-CON-000001', 'MN-CON-000097']
PASS T13c MN-THM-000074 date present — date=c. 300 BC (Euclid, Elements Book II, geometric form); modern form 15th century (al-Kāshī)
PASS T13d MN-THM-000074 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000075 author resolves to a contributor or 'unknown' — author=['MN-CON-000005']
PASS T13c MN-THM-000075 date present — date=1801 (Disquisitiones Arithmeticae, Article 42)
PASS T13d MN-THM-000075 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000076 author resolves to a contributor or 'unknown' — author=['MN-CON-000015', 'MN-CON-000098']
PASS T13c MN-THM-000076 date present — date=1812
PASS T13d MN-THM-000076 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000077 author resolves to a contributor or 'unknown' — author=['MN-CON-000092']
PASS T13c MN-THM-000077 date present — date=1707 (formula); compact form via Euler 1748
PASS T13d MN-THM-000077 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000078 author resolves to a contributor or 'unknown' — author=['MN-CON-000099', 'MN-CON-000100']
PASS T13c MN-THM-000078 date present — date=1763 (Bayes, posthumous); Laplace independently thereafter
PASS T13d MN-THM-000078 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000079 author resolves to a contributor or 'unknown' — author=['MN-CON-000101']
PASS T13c MN-THM-000079 date present — date=1884 (in Markov's thesis work; after Chebyshev)
PASS T13d MN-THM-000079 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000080 author resolves to a contributor or 'unknown' — author=['MN-CON-000102', 'MN-CON-000052', 'MN-CON-000101']
PASS T13c MN-THM-000080 date present — date=1853 (Bienaymé); 1867 (Chebyshev); 1884 (Markov's proof)
PASS T13d MN-THM-000080 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000081 author resolves to a contributor or 'unknown' — author=['MN-CON-000103', 'MN-CON-000015']
PASS T13c MN-THM-000081 date present — date=1844 (first proved by Cauchy; named for Liouville)
PASS T13d MN-THM-000081 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000082 author resolves to a contributor or 'unknown' — author=['MN-CON-000104', 'MN-CON-000105']
PASS T13c MN-THM-000082 date present — date=1846 (Schönemann, first); 1847 (Eisenstein)
PASS T13d MN-THM-000082 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000083 author resolves to a contributor or 'unknown' — author=['MN-CON-000106', 'MN-CON-000107']
PASS T13c MN-THM-000083 date present — date=1591 (Viète, positive roots); 1629 (Girard, general form)
PASS T13d MN-THM-000083 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000084 author resolves to a contributor or 'unknown' — author=unknown
PASS T13c MN-THM-000084 date present — date=19th century (classical group-action theory)
PASS T13d MN-THM-000084 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000085 author resolves to a contributor or 'unknown' — author=['MN-CON-000015', 'MN-CON-000108', 'MN-CON-000109']
PASS T13c MN-THM-000085 date present — date=1845 (Cauchy); 1887 (Frobenius); 1897 (Burnside)
PASS T13d MN-THM-000085 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000086 author resolves to a contributor or 'unknown' — author=['MN-CON-000110']
PASS T13c MN-THM-000086 date present — date=1872 (Mathematische Annalen)
PASS T13d MN-THM-000086 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000087 author resolves to a contributor or 'unknown' — author=['MN-CON-000111']
PASS T13c MN-THM-000087 date present — date=1826
PASS T13d MN-THM-000087 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13e dependency MN-DEP-000001 endpoints resolve — theorem:MN-THM-000001 -> concept:c-prime
PASS T13e dependency MN-DEP-000002 endpoints resolve — theorem:MN-THM-000001 -> concept:c-div
PASS T13e dependency MN-DEP-000003 endpoints resolve — theorem:MN-THM-000002 -> concept:c-div
PASS T13e dependency MN-DEP-000004 endpoints resolve — theorem:MN-THM-000002 -> concept:c-contra
PASS T13e dependency MN-DEP-000005 endpoints resolve — theorem:MN-THM-000001 -> concept:c-contra
PASS T13e dependency MN-DEP-000006 endpoints resolve — theorem:MN-THM-000003 -> concept:c-induct
PASS T13e dependency MN-DEP-000007 endpoints resolve — theorem:MN-THM-000004 -> concept:c-right
PASS T13e dependency MN-DEP-000008 endpoints resolve — theorem:MN-THM-000002 -> theorem:MN-THM-000004
PASS T13e dependency MN-DEP-000009 endpoints resolve — theorem:MN-THM-000005 -> concept:c-prime
PASS T13e dependency MN-DEP-000010 endpoints resolve — theorem:MN-THM-000005 -> concept:c-div
PASS T13e dependency MN-DEP-000011 endpoints resolve — theorem:MN-THM-000002 -> theorem:MN-THM-000005
PASS T13e dependency MN-DEP-000012 endpoints resolve — theorem:MN-THM-000005 -> theorem:MN-THM-000006
PASS T13e dependency MN-DEP-000013 endpoints resolve — theorem:MN-THM-000006 -> theorem:MN-THM-000007
PASS T13e dependency MN-DEP-000014 endpoints resolve — theorem:MN-THM-000007 -> concept:c-div
PASS T13e dependency MN-DEP-000015 endpoints resolve — theorem:MN-THM-000008 -> theorem:MN-THM-000006
PASS T13e dependency MN-DEP-000016 endpoints resolve — theorem:MN-THM-000008 -> concept:c-prime
PASS T13e dependency MN-DEP-000017 endpoints resolve — theorem:MN-THM-000008 -> concept:c-div
PASS T13e dependency MN-DEP-000018 endpoints resolve — theorem:MN-THM-000009 -> concept:c-right
PASS T13e dependency MN-DEP-000019 endpoints resolve — theorem:MN-THM-000010 -> concept:c-induct
PASS T13e dependency MN-DEP-000020 endpoints resolve — theorem:MN-THM-000011 -> concept:c-contra
PASS T13e dependency MN-DEP-000021 endpoints resolve — theorem:MN-THM-000012 -> concept:c-induct
PASS T13e dependency MN-DEP-000022 endpoints resolve — theorem:MN-THM-000013 -> concept:c-contra
PASS T13e dependency MN-DEP-000023 endpoints resolve — theorem:MN-THM-000014 -> concept:c-induct
PASS T13e dependency MN-DEP-000024 endpoints resolve — theorem:MN-THM-000016 -> concept:c-cont
PASS T13e dependency MN-DEP-000025 endpoints resolve — theorem:MN-THM-000015 -> concept:c-induct
PASS T13e dependency MN-DEP-000026 endpoints resolve — theorem:MN-THM-000017 -> concept:c-prime
PASS T13e dependency MN-DEP-000027 endpoints resolve — theorem:MN-THM-000017 -> concept:c-div
PASS T13e dependency MN-DEP-000028 endpoints resolve — theorem:MN-THM-000017 -> theorem:MN-THM-000007
PASS T13e dependency MN-DEP-000029 endpoints resolve — theorem:MN-THM-000017 -> theorem:MN-THM-000006
PASS T13e dependency MN-DEP-000030 endpoints resolve — theorem:MN-THM-000018 -> theorem:MN-THM-000007
PASS T13e dependency MN-DEP-000031 endpoints resolve — theorem:MN-THM-000018 -> theorem:MN-THM-000006
PASS T13e dependency MN-DEP-000032 endpoints resolve — theorem:MN-THM-000018 -> concept:c-div
PASS T13e dependency MN-DEP-000033 endpoints resolve — theorem:MN-THM-000019 -> theorem:MN-THM-000008
PASS T13e dependency MN-DEP-000034 endpoints resolve — theorem:MN-THM-000019 -> theorem:MN-THM-000007
PASS T13e dependency MN-DEP-000035 endpoints resolve — theorem:MN-THM-000019 -> concept:c-div
PASS T13e dependency MN-DEP-000036 endpoints resolve — theorem:MN-THM-000020 -> theorem:MN-THM-000006
PASS T13e dependency MN-DEP-000037 endpoints resolve — theorem:MN-THM-000020 -> concept:c-div
PASS T13e dependency MN-DEP-000038 endpoints resolve — theorem:MN-THM-000021 -> concept:c-inner
PASS T13e dependency MN-DEP-000039 endpoints resolve — theorem:MN-THM-000022 -> concept:c-induct
PASS T13e dependency MN-DEP-000040 endpoints resolve — theorem:MN-THM-000022 -> concept:c-contra
PASS T13e dependency MN-DEP-000041 endpoints resolve — theorem:MN-THM-000023 -> theorem:MN-THM-000022
PASS T13e dependency MN-DEP-000042 endpoints resolve — theorem:MN-THM-000023 -> concept:c-div
PASS T13e dependency MN-DEP-000043 endpoints resolve — theorem:MN-THM-000023 -> concept:c-induct
PASS T13e dependency MN-DEP-000044 endpoints resolve — theorem:MN-THM-000024 -> concept:c-cont
PASS T13e dependency MN-DEP-000045 endpoints resolve — theorem:MN-THM-000025 -> theorem:MN-THM-000024
PASS T13e dependency MN-DEP-000046 endpoints resolve — theorem:MN-THM-000025 -> concept:c-contra
PASS T13e dependency MN-DEP-000047 endpoints resolve — theorem:MN-THM-000026 -> theorem:MN-THM-000024
PASS T13e dependency MN-DEP-000048 endpoints resolve — theorem:MN-THM-000026 -> theorem:MN-THM-000025
PASS T13e dependency MN-DEP-000049 endpoints resolve — theorem:MN-THM-000026 -> concept:c-cont
PASS T13e dependency MN-DEP-000050 endpoints resolve — theorem:MN-THM-000007 -> theorem:MN-THM-000023
PASS T13e dependency MN-DEP-000051 endpoints resolve — theorem:MN-THM-000016 -> theorem:MN-THM-000024
PASS T13e dependency MN-DEP-000052 endpoints resolve — theorem:MN-THM-000016 -> theorem:MN-THM-000025
PASS T13e dependency MN-DEP-000053 endpoints resolve — theorem:MN-THM-000027 -> theorem:MN-THM-000005
PASS T13e dependency MN-DEP-000054 endpoints resolve — theorem:MN-THM-000027 -> theorem:MN-THM-000002
PASS T13e dependency MN-DEP-000055 endpoints resolve — theorem:MN-THM-000027 -> theorem:MN-THM-000006
PASS T13e dependency MN-DEP-000056 endpoints resolve — theorem:MN-THM-000027 -> theorem:MN-THM-000022
PASS T13e dependency MN-DEP-000057 endpoints resolve — theorem:MN-THM-000027 -> concept:c-prime
PASS T13e dependency MN-DEP-000058 endpoints resolve — theorem:MN-THM-000027 -> concept:c-div
PASS T13e dependency MN-DEP-000059 endpoints resolve — theorem:MN-THM-000027 -> concept:c-contra
PASS T13e dependency MN-DEP-000060 endpoints resolve — theorem:MN-THM-000028 -> theorem:MN-THM-000031
PASS T13e dependency MN-DEP-000061 endpoints resolve — theorem:MN-THM-000028 -> theorem:MN-THM-000026
PASS T13e dependency MN-DEP-000062 endpoints resolve — theorem:MN-THM-000028 -> theorem:MN-THM-000024
PASS T13e dependency MN-DEP-000063 endpoints resolve — theorem:MN-THM-000028 -> concept:c-cont
PASS T13e dependency MN-DEP-000064 endpoints resolve — theorem:MN-THM-000029 -> theorem:MN-THM-000028
PASS T13e dependency MN-DEP-000065 endpoints resolve — theorem:MN-THM-000029 -> theorem:MN-THM-000031
PASS T13e dependency MN-DEP-000066 endpoints resolve — theorem:MN-THM-000029 -> concept:c-cont
PASS T13e dependency MN-DEP-000067 endpoints resolve — theorem:MN-THM-000030 -> theorem:MN-THM-000024
PASS T13e dependency MN-DEP-000068 endpoints resolve — theorem:MN-THM-000030 -> concept:c-limit
PASS T13e dependency MN-DEP-000069 endpoints resolve — theorem:MN-THM-000031 -> theorem:MN-THM-000026
PASS T13e dependency MN-DEP-000070 endpoints resolve — theorem:MN-THM-000031 -> theorem:MN-THM-000024
PASS T13e dependency MN-DEP-000071 endpoints resolve — theorem:MN-THM-000031 -> concept:c-cont
PASS T13e dependency MN-DEP-000072 endpoints resolve — theorem:MN-THM-000026 -> concept:c-limit
PASS T13e dependency MN-DEP-000073 endpoints resolve — theorem:MN-THM-000032 -> theorem:MN-THM-000001
PASS T13e dependency MN-DEP-000074 endpoints resolve — theorem:MN-THM-000032 -> concept:c-prime
PASS T13e dependency MN-DEP-000075 endpoints resolve — theorem:MN-THM-000032 -> concept:c-contra
PASS T13e dependency MN-DEP-000076 endpoints resolve — theorem:MN-THM-000033 -> theorem:MN-THM-000005
PASS T13e dependency MN-DEP-000077 endpoints resolve — theorem:MN-THM-000033 -> concept:c-contra
PASS T13e dependency MN-DEP-000078 endpoints resolve — theorem:MN-THM-000033 -> concept:c-prime
PASS T13e dependency MN-DEP-000079 endpoints resolve — theorem:MN-THM-000035 -> theorem:MN-THM-000029
PASS T13e dependency MN-DEP-000080 endpoints resolve — theorem:MN-THM-000035 -> concept:c-cont
PASS T13e dependency MN-DEP-000081 endpoints resolve — theorem:MN-THM-000035 -> concept:c-limit
PASS T13e dependency MN-DEP-000082 endpoints resolve — theorem:MN-THM-000036 -> theorem:MN-THM-000005
PASS T13e dependency MN-DEP-000083 endpoints resolve — theorem:MN-THM-000036 -> theorem:MN-THM-000010
PASS T13e dependency MN-DEP-000084 endpoints resolve — theorem:MN-THM-000036 -> concept:c-prime
PASS T13e dependency MN-DEP-000085 endpoints resolve — theorem:MN-THM-000036 -> concept:c-limit
PASS T13e dependency MN-DEP-000086 endpoints resolve — theorem:MN-THM-000037 -> concept:c-limit
PASS T13e dependency MN-DEP-000087 endpoints resolve — theorem:MN-THM-000038 -> theorem:MN-THM-000005
PASS T13e dependency MN-DEP-000088 endpoints resolve — theorem:MN-THM-000038 -> theorem:MN-THM-000001
PASS T13e dependency MN-DEP-000089 endpoints resolve — theorem:MN-THM-000038 -> concept:c-prime
PASS T13e dependency MN-DEP-000090 endpoints resolve — theorem:MN-THM-000039 -> theorem:MN-THM-000005
PASS T13e dependency MN-DEP-000091 endpoints resolve — theorem:MN-THM-000039 -> concept:c-prime
PASS T13e dependency MN-DEP-000092 endpoints resolve — theorem:MN-THM-000040 -> theorem:MN-THM-000001
PASS T13e dependency MN-DEP-000093 endpoints resolve — theorem:MN-THM-000040 -> theorem:MN-THM-000005
PASS T13e dependency MN-DEP-000094 endpoints resolve — theorem:MN-THM-000040 -> theorem:MN-THM-000039
PASS T13e dependency MN-DEP-000095 endpoints resolve — theorem:MN-THM-000040 -> concept:c-prime
PASS T13e dependency MN-DEP-000096 endpoints resolve — theorem:MN-THM-000041 -> theorem:MN-THM-000001
PASS T13e dependency MN-DEP-000097 endpoints resolve — theorem:MN-THM-000041 -> theorem:MN-THM-000039
PASS T13e dependency MN-DEP-000098 endpoints resolve — theorem:MN-THM-000041 -> theorem:MN-THM-000036
PASS T13e dependency MN-DEP-000099 endpoints resolve — theorem:MN-THM-000041 -> concept:c-prime
PASS T13e dependency MN-DEP-000100 endpoints resolve — theorem:MN-THM-000041 -> concept:c-limit
PASS T13e dependency MN-DEP-000101 endpoints resolve — theorem:MN-THM-000042 -> theorem:MN-THM-000001
PASS T13e dependency MN-DEP-000102 endpoints resolve — theorem:MN-THM-000042 -> theorem:MN-THM-000019
PASS T13e dependency MN-DEP-000103 endpoints resolve — theorem:MN-THM-000042 -> theorem:MN-THM-000036
PASS T13e dependency MN-DEP-000104 endpoints resolve — theorem:MN-THM-000042 -> concept:c-prime
PASS T13e dependency MN-DEP-000105 endpoints resolve — theorem:MN-THM-000043 -> theorem:MN-THM-000008
PASS T13e dependency MN-DEP-000106 endpoints resolve — theorem:MN-THM-000043 -> concept:c-prime
PASS T13e dependency MN-DEP-000107 endpoints resolve — theorem:MN-THM-000043 -> concept:c-div
PASS T13e dependency MN-DEP-000108 endpoints resolve — theorem:MN-THM-000044 -> theorem:MN-THM-000017
PASS T13e dependency MN-DEP-000109 endpoints resolve — theorem:MN-THM-000044 -> theorem:MN-THM-000022
PASS T13e dependency MN-DEP-000110 endpoints resolve — theorem:MN-THM-000044 -> concept:c-prime
PASS T13e dependency MN-DEP-000111 endpoints resolve — theorem:MN-THM-000044 -> concept:c-div
PASS T13e dependency MN-DEP-000112 endpoints resolve — theorem:MN-THM-000045 -> theorem:MN-THM-000005
PASS T13e dependency MN-DEP-000113 endpoints resolve — theorem:MN-THM-000045 -> theorem:MN-THM-000011
PASS T13e dependency MN-DEP-000114 endpoints resolve — theorem:MN-THM-000045 -> theorem:MN-THM-000022
PASS T13e dependency MN-DEP-000115 endpoints resolve — theorem:MN-THM-000045 -> concept:c-prime
PASS T13e dependency MN-DEP-000116 endpoints resolve — theorem:MN-THM-000046 -> theorem:MN-THM-000004
PASS T13e dependency MN-DEP-000117 endpoints resolve — theorem:MN-THM-000046 -> theorem:MN-THM-000005
PASS T13e dependency MN-DEP-000118 endpoints resolve — theorem:MN-THM-000046 -> theorem:MN-THM-000022
PASS T13e dependency MN-DEP-000119 endpoints resolve — theorem:MN-THM-000046 -> concept:c-right
PASS T13e dependency MN-DEP-000120 endpoints resolve — theorem:MN-THM-000046 -> concept:c-div
PASS T13e dependency MN-DEP-000121 endpoints resolve — theorem:MN-THM-000047 -> theorem:MN-THM-000028
PASS T13e dependency MN-DEP-000122 endpoints resolve — theorem:MN-THM-000047 -> theorem:MN-THM-000029
PASS T13e dependency MN-DEP-000123 endpoints resolve — theorem:MN-THM-000047 -> concept:c-cont
PASS T13e dependency MN-DEP-000124 endpoints resolve — theorem:MN-THM-000047 -> concept:c-limit
PASS T13e dependency MN-DEP-000125 endpoints resolve — theorem:MN-THM-000048 -> theorem:MN-THM-000012
PASS T13e dependency MN-DEP-000126 endpoints resolve — theorem:MN-THM-000048 -> theorem:MN-THM-000024
PASS T13e dependency MN-DEP-000127 endpoints resolve — theorem:MN-THM-000048 -> theorem:MN-THM-000030
PASS T13e dependency MN-DEP-000128 endpoints resolve — theorem:MN-THM-000048 -> concept:c-limit
PASS T13e dependency MN-DEP-000129 endpoints resolve — theorem:MN-THM-000049 -> theorem:MN-THM-000024
PASS T13e dependency MN-DEP-000130 endpoints resolve — theorem:MN-THM-000049 -> concept:c-cont
PASS T13e dependency MN-DEP-000131 endpoints resolve — theorem:MN-THM-000050 -> theorem:MN-THM-000010
PASS T13e dependency MN-DEP-000132 endpoints resolve — theorem:MN-THM-000050 -> theorem:MN-THM-000024
PASS T13e dependency MN-DEP-000133 endpoints resolve — theorem:MN-THM-000050 -> concept:c-limit
PASS T13e dependency MN-DEP-000134 endpoints resolve — theorem:MN-THM-000050 -> concept:c-cont
PASS T13e dependency MN-DEP-000135 endpoints resolve — theorem:MN-THM-000052 -> theorem:MN-THM-000008
PASS T13e dependency MN-DEP-000136 endpoints resolve — theorem:MN-THM-000052 -> theorem:MN-THM-000019
PASS T13e dependency MN-DEP-000137 endpoints resolve — theorem:MN-THM-000053 -> theorem:MN-THM-000024
PASS T13e dependency MN-DEP-000138 endpoints resolve — theorem:MN-THM-000053 -> theorem:MN-THM-000016
PASS T13e dependency MN-DEP-000139 endpoints resolve — theorem:MN-THM-000053 -> theorem:MN-THM-000026
PASS T13e dependency MN-DEP-000140 endpoints resolve — theorem:MN-THM-000053 -> theorem:MN-THM-000031
PASS T13e dependency MN-DEP-000141 endpoints resolve — theorem:MN-THM-000054 -> concept:c-linalg
PASS T13e dependency MN-DEP-000142 endpoints resolve — theorem:MN-THM-000054 -> theorem:MN-THM-000053
PASS T13e dependency MN-DEP-000143 endpoints resolve — theorem:MN-THM-000055 -> concept:c-linalg
PASS T13e dependency MN-DEP-000144 endpoints resolve — theorem:MN-THM-000056 -> concept:c-cardinality
PASS T13e dependency MN-DEP-000145 endpoints resolve — theorem:MN-THM-000057 -> theorem:MN-THM-000009
PASS T13e dependency MN-DEP-000146 endpoints resolve — theorem:MN-THM-000013 -> concept:c-cardinality
PASS T13e dependency MN-DEP-000147 endpoints resolve — theorem:MN-THM-000058 -> concept:c-induct
PASS T13e dependency MN-DEP-000148 endpoints resolve — theorem:MN-THM-000059 -> theorem:MN-THM-000004
PASS T13e dependency MN-DEP-000149 endpoints resolve — theorem:MN-THM-000059 -> concept:c-right
PASS T13e dependency MN-DEP-000150 endpoints resolve — theorem:MN-THM-000060 -> concept:c-affine
PASS T13e dependency MN-DEP-000151 endpoints resolve — theorem:MN-THM-000060 -> concept:c-right
PASS T13e dependency MN-DEP-000152 endpoints resolve — theorem:MN-THM-000061 -> theorem:MN-THM-000008
PASS T13e dependency MN-DEP-000153 endpoints resolve — theorem:MN-THM-000061 -> concept:c-prime
PASS T13e dependency MN-DEP-000154 endpoints resolve — theorem:MN-THM-000061 -> concept:c-div
PASS T13e dependency MN-DEP-000155 endpoints resolve — theorem:MN-THM-000062 -> concept:c-right
PASS T13e dependency MN-DEP-000156 endpoints resolve — theorem:MN-THM-000062 -> concept:c-affine
PASS T13e dependency MN-DEP-000157 endpoints resolve — theorem:MN-THM-000062 -> theorem:MN-THM-000004
PASS T13e dependency MN-DEP-000158 endpoints resolve — theorem:MN-THM-000063 -> concept:c-circle
PASS T13e dependency MN-DEP-000159 endpoints resolve — theorem:MN-THM-000057 -> concept:c-circle
PASS T13e dependency MN-DEP-000160 endpoints resolve — theorem:MN-THM-000013 -> concept:c-cardinality
PASS T13e dependency MN-DEP-000161 endpoints resolve — theorem:MN-THM-000064 -> theorem:MN-THM-000015
PASS T13e dependency MN-DEP-000162 endpoints resolve — theorem:MN-THM-000065 -> theorem:MN-THM-000021
PASS T13e dependency MN-DEP-000163 endpoints resolve — theorem:MN-THM-000066 -> theorem:MN-THM-000021
PASS T13e dependency MN-DEP-000164 endpoints resolve — theorem:MN-THM-000067 -> theorem:MN-THM-000021
PASS T13e dependency MN-DEP-000165 endpoints resolve — theorem:MN-THM-000067 -> theorem:MN-THM-000004
PASS T13e dependency MN-DEP-000166 endpoints resolve — theorem:MN-THM-000068 -> theorem:MN-THM-000054
PASS T13e dependency MN-DEP-000167 endpoints resolve — theorem:MN-THM-000068 -> theorem:MN-THM-000055
PASS T13e dependency MN-DEP-000168 endpoints resolve — theorem:MN-THM-000069 -> theorem:MN-THM-000011
PASS T13e dependency MN-DEP-000169 endpoints resolve — theorem:MN-THM-000070 -> theorem:MN-THM-000012
PASS T13e dependency MN-DEP-000170 endpoints resolve — theorem:MN-THM-000071 -> theorem:MN-THM-000019
PASS T13e dependency MN-DEP-000171 endpoints resolve — theorem:MN-THM-000071 -> theorem:MN-THM-000005
PASS T13e dependency MN-DEP-000172 endpoints resolve — theorem:MN-THM-000072 -> concept:c-cardinality
PASS T13e dependency MN-DEP-000173 endpoints resolve — theorem:MN-THM-000073 -> theorem:MN-THM-000015
PASS T13e dependency MN-DEP-000174 endpoints resolve — theorem:MN-THM-000074 -> theorem:MN-THM-000004
PASS T13e dependency MN-DEP-000175 endpoints resolve — theorem:MN-THM-000075 -> theorem:MN-THM-000005
PASS T13e dependency MN-DEP-000176 endpoints resolve — theorem:MN-THM-000075 -> theorem:MN-THM-000006
PASS T13e dependency MN-DEP-000177 endpoints resolve — theorem:MN-THM-000076 -> theorem:MN-THM-000054
PASS T13e dependency MN-DEP-000178 endpoints resolve — theorem:MN-THM-000077 -> theorem:MN-THM-000012
PASS T13e dependency MN-DEP-000179 endpoints resolve — theorem:MN-THM-000078 -> concept:c-probability
PASS T13e dependency MN-DEP-000180 endpoints resolve — theorem:MN-THM-000079 -> concept:c-probability
PASS T13e dependency MN-DEP-000181 endpoints resolve — theorem:MN-THM-000080 -> concept:c-probability
PASS T13e dependency MN-DEP-000182 endpoints resolve — theorem:MN-THM-000081 -> concept:c-limit
PASS T13e dependency MN-DEP-000183 endpoints resolve — theorem:MN-THM-000082 -> theorem:MN-THM-000020
PASS T13e dependency MN-DEP-000184 endpoints resolve — theorem:MN-THM-000082 -> theorem:MN-THM-000005
PASS T13e dependency MN-DEP-000185 endpoints resolve — theorem:MN-THM-000083 -> theorem:MN-THM-000053
PASS T13e dependency MN-DEP-000186 endpoints resolve — theorem:MN-THM-000084 -> theorem:MN-THM-000052
PASS T13e dependency MN-DEP-000187 endpoints resolve — theorem:MN-THM-000085 -> theorem:MN-THM-000052
PASS T13e dependency MN-DEP-000188 endpoints resolve — theorem:MN-THM-000086 -> theorem:MN-THM-000052
PASS T13e dependency MN-DEP-000189 endpoints resolve — theorem:MN-THM-000087 -> theorem:MN-THM-000003
PASS T13e dependency MN-DEP-000190 endpoints resolve — theorem:MN-THM-000087 -> theorem:MN-THM-000010
PASS T13f theorem→theorem MN-DEP relationships are valid spec §3.2.6 values — 101 theorem→theorem edges, relationships valid
PASS T13g every MN-DEP relationship is a valid spec §3.2.6 value — 190 dependencies, relationships valid
PASS T13f no duplicate theorem→theorem (from_id, to_id) edges — 101 edges, all distinct
PASS T13f theorem→theorem dependency graph is acyclic (no A -> B -> A, no self-loop A -> A) — 101 edges, acyclic
PASS T13f MN-THM-000001 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000001 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000032', 'MN-THM-000038', 'MN-THM-000040', 'MN-THM-000041', 'MN-THM-000042'] edges=['MN-THM-000032', 'MN-THM-000038', 'MN-THM-000040', 'MN-THM-000041', 'MN-THM-000042']
PASS T13f MN-THM-000002 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000004', 'MN-THM-000005'] edges=['MN-THM-000004', 'MN-THM-000005']
PASS T13f MN-THM-000002 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000027'] edges=['MN-THM-000027']
PASS T13f MN-THM-000003 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000003 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000087'] edges=['MN-THM-000087']
PASS T13f MN-THM-000004 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000004 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000002', 'MN-THM-000046', 'MN-THM-000059', 'MN-THM-000062', 'MN-THM-000067', 'MN-THM-000074'] edges=['MN-THM-000002', 'MN-THM-000046', 'MN-THM-000059', 'MN-THM-000062', 'MN-THM-000067', 'MN-THM-000074']
PASS T13f MN-THM-000005 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000006'] edges=['MN-THM-000006']
PASS T13f MN-THM-000005 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000002', 'MN-THM-000027', 'MN-THM-000033', 'MN-THM-000036', 'MN-THM-000038', 'MN-THM-000039', 'MN-THM-000040', 'MN-THM-000045', 'MN-THM-000046', 'MN-THM-000071', 'MN-THM-000075', 'MN-THM-000082'] edges=['MN-THM-000002', 'MN-THM-000027', 'MN-THM-000033', 'MN-THM-000036', 'MN-THM-000038', 'MN-THM-000039', 'MN-THM-000040', 'MN-THM-000045', 'MN-THM-000046', 'MN-THM-000071', 'MN-THM-000075', 'MN-THM-000082']
PASS T13f MN-THM-000006 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000007'] edges=['MN-THM-000007']
PASS T13f MN-THM-000006 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000005', 'MN-THM-000008', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000020', 'MN-THM-000027', 'MN-THM-000075'] edges=['MN-THM-000005', 'MN-THM-000008', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000020', 'MN-THM-000027', 'MN-THM-000075']
PASS T13f MN-THM-000007 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000023'] edges=['MN-THM-000023']
PASS T13f MN-THM-000007 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000006', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019'] edges=['MN-THM-000006', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019']
PASS T13f MN-THM-000008 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000006'] edges=['MN-THM-000006']
PASS T13f MN-THM-000008 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000019', 'MN-THM-000043', 'MN-THM-000052', 'MN-THM-000061'] edges=['MN-THM-000019', 'MN-THM-000043', 'MN-THM-000052', 'MN-THM-000061']
PASS T13f MN-THM-000009 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000009 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000057'] edges=['MN-THM-000057']
PASS T13f MN-THM-000010 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000010 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000036', 'MN-THM-000050', 'MN-THM-000087'] edges=['MN-THM-000036', 'MN-THM-000050', 'MN-THM-000087']
PASS T13f MN-THM-000011 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000011 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000045', 'MN-THM-000069'] edges=['MN-THM-000045', 'MN-THM-000069']
PASS T13f MN-THM-000012 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000012 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000048', 'MN-THM-000070', 'MN-THM-000077'] edges=['MN-THM-000048', 'MN-THM-000070', 'MN-THM-000077']
PASS T13f MN-THM-000013 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000013 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000014 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000014 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000015 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000015 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000064', 'MN-THM-000073'] edges=['MN-THM-000064', 'MN-THM-000073']
PASS T13f MN-THM-000016 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000024', 'MN-THM-000025'] edges=['MN-THM-000024', 'MN-THM-000025']
PASS T13f MN-THM-000016 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000053'] edges=['MN-THM-000053']
PASS T13f MN-THM-000017 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000006', 'MN-THM-000007'] edges=['MN-THM-000006', 'MN-THM-000007']
PASS T13f MN-THM-000017 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000044'] edges=['MN-THM-000044']
PASS T13f MN-THM-000018 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000006', 'MN-THM-000007'] edges=['MN-THM-000006', 'MN-THM-000007']
PASS T13f MN-THM-000018 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000019 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000007', 'MN-THM-000008'] edges=['MN-THM-000007', 'MN-THM-000008']
PASS T13f MN-THM-000019 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000042', 'MN-THM-000052', 'MN-THM-000071'] edges=['MN-THM-000042', 'MN-THM-000052', 'MN-THM-000071']
PASS T13f MN-THM-000020 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000006'] edges=['MN-THM-000006']
PASS T13f MN-THM-000020 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000082'] edges=['MN-THM-000082']
PASS T13f MN-THM-000021 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000021 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000065', 'MN-THM-000066', 'MN-THM-000067'] edges=['MN-THM-000065', 'MN-THM-000066', 'MN-THM-000067']
PASS T13f MN-THM-000022 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000022 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000023', 'MN-THM-000027', 'MN-THM-000044', 'MN-THM-000045', 'MN-THM-000046'] edges=['MN-THM-000023', 'MN-THM-000027', 'MN-THM-000044', 'MN-THM-000045', 'MN-THM-000046']
PASS T13f MN-THM-000023 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000022'] edges=['MN-THM-000022']
PASS T13f MN-THM-000023 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000007'] edges=['MN-THM-000007']
PASS T13f MN-THM-000024 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000024 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000016', 'MN-THM-000025', 'MN-THM-000026', 'MN-THM-000028', 'MN-THM-000030', 'MN-THM-000031', 'MN-THM-000048', 'MN-THM-000049', 'MN-THM-000050', 'MN-THM-000053'] edges=['MN-THM-000016', 'MN-THM-000025', 'MN-THM-000026', 'MN-THM-000028', 'MN-THM-000030', 'MN-THM-000031', 'MN-THM-000048', 'MN-THM-000049', 'MN-THM-000050', 'MN-THM-000053']
PASS T13f MN-THM-000025 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000024'] edges=['MN-THM-000024']
PASS T13f MN-THM-000025 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000016', 'MN-THM-000026'] edges=['MN-THM-000016', 'MN-THM-000026']
PASS T13f MN-THM-000026 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000024', 'MN-THM-000025'] edges=['MN-THM-000024', 'MN-THM-000025']
PASS T13f MN-THM-000026 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000028', 'MN-THM-000031', 'MN-THM-000053'] edges=['MN-THM-000028', 'MN-THM-000031', 'MN-THM-000053']
PASS T13f MN-THM-000027 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000002', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000022'] edges=['MN-THM-000002', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000022']
PASS T13f MN-THM-000027 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000028 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000024', 'MN-THM-000026', 'MN-THM-000031'] edges=['MN-THM-000024', 'MN-THM-000026', 'MN-THM-000031']
PASS T13f MN-THM-000028 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000029', 'MN-THM-000047'] edges=['MN-THM-000029', 'MN-THM-000047']
PASS T13f MN-THM-000029 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000028', 'MN-THM-000031'] edges=['MN-THM-000028', 'MN-THM-000031']
PASS T13f MN-THM-000029 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000035', 'MN-THM-000047'] edges=['MN-THM-000035', 'MN-THM-000047']
PASS T13f MN-THM-000030 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000024'] edges=['MN-THM-000024']
PASS T13f MN-THM-000030 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000048'] edges=['MN-THM-000048']
PASS T13f MN-THM-000031 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000024', 'MN-THM-000026'] edges=['MN-THM-000024', 'MN-THM-000026']
PASS T13f MN-THM-000031 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000028', 'MN-THM-000029', 'MN-THM-000053'] edges=['MN-THM-000028', 'MN-THM-000029', 'MN-THM-000053']
PASS T13f MN-THM-000032 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000001'] edges=['MN-THM-000001']
PASS T13f MN-THM-000032 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000033 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000005'] edges=['MN-THM-000005']
PASS T13f MN-THM-000033 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000034 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000034 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000035 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000029'] edges=['MN-THM-000029']
PASS T13f MN-THM-000035 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000036 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000005', 'MN-THM-000010'] edges=['MN-THM-000005', 'MN-THM-000010']
PASS T13f MN-THM-000036 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000041', 'MN-THM-000042'] edges=['MN-THM-000041', 'MN-THM-000042']
PASS T13f MN-THM-000037 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000037 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000038 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000001', 'MN-THM-000005'] edges=['MN-THM-000001', 'MN-THM-000005']
PASS T13f MN-THM-000038 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000039 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000005'] edges=['MN-THM-000005']
PASS T13f MN-THM-000039 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000040', 'MN-THM-000041'] edges=['MN-THM-000040', 'MN-THM-000041']
PASS T13f MN-THM-000040 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000001', 'MN-THM-000005', 'MN-THM-000039'] edges=['MN-THM-000001', 'MN-THM-000005', 'MN-THM-000039']
PASS T13f MN-THM-000040 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000041 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000001', 'MN-THM-000036', 'MN-THM-000039'] edges=['MN-THM-000001', 'MN-THM-000036', 'MN-THM-000039']
PASS T13f MN-THM-000041 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000042 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000001', 'MN-THM-000019', 'MN-THM-000036'] edges=['MN-THM-000001', 'MN-THM-000019', 'MN-THM-000036']
PASS T13f MN-THM-000042 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000043 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000008'] edges=['MN-THM-000008']
PASS T13f MN-THM-000043 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000044 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000017', 'MN-THM-000022'] edges=['MN-THM-000017', 'MN-THM-000022']
PASS T13f MN-THM-000044 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000045 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000005', 'MN-THM-000011', 'MN-THM-000022'] edges=['MN-THM-000005', 'MN-THM-000011', 'MN-THM-000022']
PASS T13f MN-THM-000045 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000046 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000004', 'MN-THM-000005', 'MN-THM-000022'] edges=['MN-THM-000004', 'MN-THM-000005', 'MN-THM-000022']
PASS T13f MN-THM-000046 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000047 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000028', 'MN-THM-000029'] edges=['MN-THM-000028', 'MN-THM-000029']
PASS T13f MN-THM-000047 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000048 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000012', 'MN-THM-000024', 'MN-THM-000030'] edges=['MN-THM-000012', 'MN-THM-000024', 'MN-THM-000030']
PASS T13f MN-THM-000048 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000049 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000024'] edges=['MN-THM-000024']
PASS T13f MN-THM-000049 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000050 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000010', 'MN-THM-000024'] edges=['MN-THM-000010', 'MN-THM-000024']
PASS T13f MN-THM-000050 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000051 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000051 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000052 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000008', 'MN-THM-000019'] edges=['MN-THM-000008', 'MN-THM-000019']
PASS T13f MN-THM-000052 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000084', 'MN-THM-000085', 'MN-THM-000086'] edges=['MN-THM-000084', 'MN-THM-000085', 'MN-THM-000086']
PASS T13f MN-THM-000053 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000016', 'MN-THM-000024', 'MN-THM-000026', 'MN-THM-000031'] edges=['MN-THM-000016', 'MN-THM-000024', 'MN-THM-000026', 'MN-THM-000031']
PASS T13f MN-THM-000053 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000054', 'MN-THM-000083'] edges=['MN-THM-000054', 'MN-THM-000083']
PASS T13f MN-THM-000054 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000053'] edges=['MN-THM-000053']
PASS T13f MN-THM-000054 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000068', 'MN-THM-000076'] edges=['MN-THM-000068', 'MN-THM-000076']
PASS T13f MN-THM-000055 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000055 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000068'] edges=['MN-THM-000068']
PASS T13f MN-THM-000056 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000056 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000057 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000009'] edges=['MN-THM-000009']
PASS T13f MN-THM-000057 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000058 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000058 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000059 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000004'] edges=['MN-THM-000004']
PASS T13f MN-THM-000059 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000060 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000060 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000061 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000008'] edges=['MN-THM-000008']
PASS T13f MN-THM-000061 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000062 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000004'] edges=['MN-THM-000004']
PASS T13f MN-THM-000062 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000063 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000063 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000064 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000015'] edges=['MN-THM-000015']
PASS T13f MN-THM-000064 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000065 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000021'] edges=['MN-THM-000021']
PASS T13f MN-THM-000065 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000066 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000021'] edges=['MN-THM-000021']
PASS T13f MN-THM-000066 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000067 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000004', 'MN-THM-000021'] edges=['MN-THM-000004', 'MN-THM-000021']
PASS T13f MN-THM-000067 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000068 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000054', 'MN-THM-000055'] edges=['MN-THM-000054', 'MN-THM-000055']
PASS T13f MN-THM-000068 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000069 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000011'] edges=['MN-THM-000011']
PASS T13f MN-THM-000069 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000070 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000012'] edges=['MN-THM-000012']
PASS T13f MN-THM-000070 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000071 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000005', 'MN-THM-000019'] edges=['MN-THM-000005', 'MN-THM-000019']
PASS T13f MN-THM-000071 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000072 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000072 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000073 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000015'] edges=['MN-THM-000015']
PASS T13f MN-THM-000073 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000074 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000004'] edges=['MN-THM-000004']
PASS T13f MN-THM-000074 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000075 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000005', 'MN-THM-000006'] edges=['MN-THM-000005', 'MN-THM-000006']
PASS T13f MN-THM-000075 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000076 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000054'] edges=['MN-THM-000054']
PASS T13f MN-THM-000076 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000077 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000012'] edges=['MN-THM-000012']
PASS T13f MN-THM-000077 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000078 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000078 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000079 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000079 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000080 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000080 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000081 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000081 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000082 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000005', 'MN-THM-000020'] edges=['MN-THM-000005', 'MN-THM-000020']
PASS T13f MN-THM-000082 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000083 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000053'] edges=['MN-THM-000053']
PASS T13f MN-THM-000083 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000084 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000052'] edges=['MN-THM-000052']
PASS T13f MN-THM-000084 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000085 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000052'] edges=['MN-THM-000052']
PASS T13f MN-THM-000085 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000086 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000052'] edges=['MN-THM-000052']
PASS T13f MN-THM-000086 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000087 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000003', 'MN-THM-000010'] edges=['MN-THM-000003', 'MN-THM-000010']
PASS T13f MN-THM-000087 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T14 formal_proofs mathlib_declaration == VerifyClassics.lean #print axioms declarations — lean=['Affine.Triangle.prod_div_one_sub_eq_one_of_mem_line_point_lineMap', 'Affine.Triangle.volume_eq_sqrt_mul_sub_mul_sub_mul_sub', 'ArithmeticFunction.sum_eq_iff_sum_mul_moebius_eq', 'Chebyshev.isEquivalent_psi_id', 'Chebyshev.isEquivalent_theta_id', 'Chebyshev.psi_ge', 'Chebyshev.psi_le', 'Chebyshev.psi_le_const_mul_self', 'Chebyshev.theta_le_log4_mul_x', 'Complex.cos_add_sin_mul_I_pow', 'Complex.exists_root', 'Continuous.deriv_integral', 'ContractingWith.eq_or_edist_eq_top_of_fixedPoints', 'ContractingWith.exists_fixedPoint', "ContractingWith.fixedPoint_unique'", 'ConvexOn.map_sum_le', 'Differentiable.apply_eq_apply_of_bounded', 'EuclideanGeometry.Sphere.angle_eq_pi_div_two_iff_mem_sphere_of_isDiameter', 'EuclideanGeometry.angle_add_angle_add_angle_eq_pi', 'EuclideanGeometry.dist_sq_add_dist_sq_eq_dist_sq_add_dist_sq_of_angle_eq_pi_div_two', 'EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two', 'EuclideanGeometry.law_cos', 'EuclideanGeometry.mul_dist_add_mul_dist_eq_mul_dist_of_cospherical', 'Finset.all_card_le_biUnion_card_iff_exists_injective', 'Finset.inclusion_exclusion_card_biUnion', 'Finset.sum_range_by_parts', 'Finset.sum_range_id', 'Fintype.exists_ne_map_eq_of_card_lt', 'Function.Embedding.antisymm', 'Function.cantor_surjective', 'Int.gcd_eq_gcd_ab', 'IsCompact.exists_isMaxOn', 'IsCompact.exists_isMinOn', 'IsCompact.uniformContinuousOn_of_continuous', 'LinearMap.finrank_range_add_finrank_ker', 'Matrix.IsHermitian.spectral_theorem', 'Matrix.aeval_self_charpoly', 'Matrix.det_mul', 'MeasureTheory.mul_meas_ge_le_integral_of_nonneg', 'MulAction.card_orbit_mul_card_stabilizer_eq_card_group', 'MulAction.sum_card_fixedBy_eq_card_orbits_mul_card_group', 'Nat.ModEq.pow_totient', 'Nat.Prime.dvd_mul', 'Nat.Prime.irrational_sqrt', 'Nat.Prime.sq_add_sq', 'Nat.Primes.not_summable_one_div', 'Nat.div_add_mod', 'Nat.eq_sq_add_sq_iff', 'Nat.exists_prime_lt_and_le_two_mul', "Nat.find_min'", 'Nat.find_spec', 'Nat.forall_exists_prime_gt_and_modEq', 'Nat.infinite_setOfPred_prime', 'Nat.isEquivalent_card_prime_modEq', 'Nat.isEquivalent_primeCounting', 'Nat.mod_lt', 'Nat.primeFactorsList_unique', 'Nat.prime_iff_fac_equiv_neg_one', 'Nat.sum_four_squares', 'Orthonormal.sum_inner_products_le', 'Polynomial.IsPrimitive.mul', 'Polynomial.coeff_eq_esymm_roots_of_card', 'Polynomial.irreducible_of_eisenstein_criterion', 'ProbabilityTheory.cond_eq_inv_mul_cond_mul', 'ProbabilityTheory.meas_ge_le_variance_div_sq', 'Real.Lp_add_le', 'Real.exists_isLUB', 'Real.geom_mean_le_arith_mean2_weighted', 'Real.inner_le_Lp_mul_Lq', 'Real.not_summable_one_div_natCast', 'Real.tendsto_one_add_div_pow_exp', 'Real.young_inequality_of_nonneg', 'SimpleGraph.sum_degrees_eq_twice_card_edges', 'Subgroup.card_subgroup_dvd_card', 'Sylow.exists_subgroup_card_pow_prime', 'ZMod.chineseRemainder', 'ZMod.euler_criterion', 'ZMod.pow_card_sub_one_eq_one', 'abs_real_inner_le_norm', 'add_pow', 'den_dvd_of_is_root', 'exists_deriv_eq_slope', 'exists_deriv_eq_zero', 'exists_hasDerivAt_eq_slope', 'exists_hasDerivAt_eq_zero', 'exists_nat_gt', 'fermatLastTheoremFour', 'geom_sum_eq', 'hasSum_zeta_two', 'intermediate_value_Icc', 'intervalIntegral.integral_deriv_eq_sub', 'irrational_sqrt_natCast_iff', 'irrational_sqrt_two', 'legendreSym.quadratic_reciprocity', 'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero', 'not_fermat_42', 'num_dvd_of_is_root', 'one_add_mul_le_pow', 'riemannZeta_eulerProduct_hasProd', 'taylor_mean_remainder_lagrange', 'taylor_mean_remainder_lagrange_iteratedDeriv', 'tendsto_of_tendsto_of_tendsto_of_le_of_le', "tendsto_of_tendsto_of_tendsto_of_le_of_le'", 'tendsto_subseq_of_bounded'] model=['Affine.Triangle.prod_div_one_sub_eq_one_of_mem_line_point_lineMap', 'Affine.Triangle.volume_eq_sqrt_mul_sub_mul_sub_mul_sub', 'ArithmeticFunction.sum_eq_iff_sum_mul_moebius_eq', 'Chebyshev.isEquivalent_psi_id', 'Chebyshev.isEquivalent_theta_id', 'Chebyshev.psi_ge', 'Chebyshev.psi_le', 'Chebyshev.psi_le_const_mul_self', 'Chebyshev.theta_le_log4_mul_x', 'Complex.cos_add_sin_mul_I_pow', 'Complex.exists_root', 'Continuous.deriv_integral', 'ContractingWith.eq_or_edist_eq_top_of_fixedPoints', 'ContractingWith.exists_fixedPoint', "ContractingWith.fixedPoint_unique'", 'ConvexOn.map_sum_le', 'Differentiable.apply_eq_apply_of_bounded', 'EuclideanGeometry.Sphere.angle_eq_pi_div_two_iff_mem_sphere_of_isDiameter', 'EuclideanGeometry.angle_add_angle_add_angle_eq_pi', 'EuclideanGeometry.dist_sq_add_dist_sq_eq_dist_sq_add_dist_sq_of_angle_eq_pi_div_two', 'EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two', 'EuclideanGeometry.law_cos', 'EuclideanGeometry.mul_dist_add_mul_dist_eq_mul_dist_of_cospherical', 'Finset.all_card_le_biUnion_card_iff_exists_injective', 'Finset.inclusion_exclusion_card_biUnion', 'Finset.sum_range_by_parts', 'Finset.sum_range_id', 'Fintype.exists_ne_map_eq_of_card_lt', 'Function.Embedding.antisymm', 'Function.cantor_surjective', 'Int.gcd_eq_gcd_ab', 'IsCompact.exists_isMaxOn', 'IsCompact.exists_isMinOn', 'IsCompact.uniformContinuousOn_of_continuous', 'LinearMap.finrank_range_add_finrank_ker', 'Matrix.IsHermitian.spectral_theorem', 'Matrix.aeval_self_charpoly', 'Matrix.det_mul', 'MeasureTheory.mul_meas_ge_le_integral_of_nonneg', 'MulAction.card_orbit_mul_card_stabilizer_eq_card_group', 'MulAction.sum_card_fixedBy_eq_card_orbits_mul_card_group', 'Nat.ModEq.pow_totient', 'Nat.Prime.dvd_mul', 'Nat.Prime.irrational_sqrt', 'Nat.Prime.sq_add_sq', 'Nat.Primes.not_summable_one_div', 'Nat.div_add_mod', 'Nat.eq_sq_add_sq_iff', 'Nat.exists_prime_lt_and_le_two_mul', "Nat.find_min'", 'Nat.find_spec', 'Nat.forall_exists_prime_gt_and_modEq', 'Nat.infinite_setOfPred_prime', 'Nat.isEquivalent_card_prime_modEq', 'Nat.isEquivalent_primeCounting', 'Nat.mod_lt', 'Nat.primeFactorsList_unique', 'Nat.prime_iff_fac_equiv_neg_one', 'Nat.sum_four_squares', 'Orthonormal.sum_inner_products_le', 'Polynomial.IsPrimitive.mul', 'Polynomial.coeff_eq_esymm_roots_of_card', 'Polynomial.irreducible_of_eisenstein_criterion', 'ProbabilityTheory.cond_eq_inv_mul_cond_mul', 'ProbabilityTheory.meas_ge_le_variance_div_sq', 'Real.Lp_add_le', 'Real.exists_isLUB', 'Real.geom_mean_le_arith_mean2_weighted', 'Real.inner_le_Lp_mul_Lq', 'Real.not_summable_one_div_natCast', 'Real.tendsto_one_add_div_pow_exp', 'Real.young_inequality_of_nonneg', 'SimpleGraph.sum_degrees_eq_twice_card_edges', 'Subgroup.card_subgroup_dvd_card', 'Sylow.exists_subgroup_card_pow_prime', 'ZMod.chineseRemainder', 'ZMod.euler_criterion', 'ZMod.pow_card_sub_one_eq_one', 'abs_real_inner_le_norm', 'add_pow', 'den_dvd_of_is_root', 'exists_deriv_eq_slope', 'exists_deriv_eq_zero', 'exists_hasDerivAt_eq_slope', 'exists_hasDerivAt_eq_zero', 'exists_nat_gt', 'fermatLastTheoremFour', 'geom_sum_eq', 'hasSum_zeta_two', 'intermediate_value_Icc', 'intervalIntegral.integral_deriv_eq_sub', 'irrational_sqrt_natCast_iff', 'irrational_sqrt_two', 'legendreSym.quadratic_reciprocity', 'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero', 'not_fermat_42', 'num_dvd_of_is_root', 'one_add_mul_le_pow', 'riemannZeta_eulerProduct_hasProd', 'taylor_mean_remainder_lagrange', 'taylor_mean_remainder_lagrange_iteratedDeriv', 'tendsto_of_tendsto_of_tendsto_of_le_of_le', "tendsto_of_tendsto_of_tendsto_of_le_of_le'", 'tendsto_subseq_of_bounded']
PASS T20 community-certification formal proofs carry complete certification evidence (Cycle 23)
PASS T20b external statement-home fail-closed gate (v34 Q1-A)
PASS T15 challenge_log schema on every theorem (L6)
PASS T16 computational_checks pinned to the recorded run (L5)
PASS T17 Proof Journey Levels 0-2 complete + provenance
PASS T18 guided_paths resolve to model records
PASS T18b guided-path adjacency is edge-backed or motivates
PASS T19 target queue disjoint from admitted theorems
PASS T21 no bare-homepage source URLs

RESULT: ALL TESTS PASS
[PASS] model suite (T1-T19)
LOADSTAMP load1=2.09 cores=4 step=pipeline unit suite
MIDRUN-WATCHDOG step=pipeline unit suite maxload1=2.09 thresh=12 sustain=180s verdict=clean
test_write_record_does_not_touch_the_model (__main__.TestAtomicWriteAndNoMint.test_write_record_does_not_touch_the_model) ... ok
test_write_record_is_atomic_and_valid (__main__.TestAtomicWriteAndNoMint.test_write_record_is_atomic_and_valid) ... ok
test_boundary_derived_without_hardcoded_version (__main__.TestBoundaryAndPaths.test_boundary_derived_without_hardcoded_version) ... ok
test_boundary_from_model_verbatim (__main__.TestBoundaryAndPaths.test_boundary_from_model_verbatim) ... ok
test_unique_run_paths_do_not_collide (__main__.TestBoundaryAndPaths.test_unique_run_paths_do_not_collide) ... ok
test_axiom_reasons_cover_every_test_decl (__main__.TestClassifyResult.test_axiom_reasons_cover_every_test_decl) ... ok
test_genuine_failure_is_fail (__main__.TestClassifyResult.test_genuine_failure_is_fail) ... ok
test_genuine_failure_outranks_infra_error (__main__.TestClassifyResult.test_genuine_failure_outranks_infra_error) ... ok
test_infra_only_is_error_not_fail (__main__.TestClassifyResult.test_infra_only_is_error_not_fail) ... ok
test_no_failures_is_pass (__main__.TestClassifyResult.test_no_failures_is_pass) ... ok
test_pipeline_error_only_is_error (__main__.TestClassifyResult.test_pipeline_error_only_is_error) ... ok
test_sha_mismatch_is_never_downgraded_to_error (__main__.TestClassifyResult.test_sha_mismatch_is_never_downgraded_to_error) ... ok
test_sorry_is_never_downgraded_to_error (__main__.TestClassifyResult.test_sorry_is_never_downgraded_to_error) ... ok
test_137_and_143_are_infra (__main__.TestClassifySubprocessExit.test_137_and_143_are_infra) ... ok
test_exit_0_is_pass (__main__.TestClassifySubprocessExit.test_exit_0_is_pass) ... ok
test_exit_1_is_genuine (__main__.TestClassifySubprocessExit.test_exit_1_is_genuine) ... ok
test_negative_return_code_is_infra (__main__.TestClassifySubprocessExit.test_negative_return_code_is_infra) ... ok
test_none_exit_is_infra (__main__.TestClassifySubprocessExit.test_none_exit_is_infra) ... ok
test_timeout_is_infra (__main__.TestClassifySubprocessExit.test_timeout_is_infra) ... ok
test_counts_trailing_errors_on_same_sha (__main__.TestConsecutiveErrors.test_counts_trailing_errors_on_same_sha) ... ok
test_different_sha_breaks_the_streak (__main__.TestConsecutiveErrors.test_different_sha_breaks_the_streak) ... ok
test_mixed_streak_timeouts_reset_on_non_timeout_error (__main__.TestConsecutiveErrors.test_mixed_streak_timeouts_reset_on_non_timeout_error) ... ok
test_non_timeout_errors_count_toward_error_streak (__main__.TestConsecutiveErrors.test_non_timeout_errors_count_toward_error_streak) ... ok
test_pass_breaks_the_streak (__main__.TestConsecutiveErrors.test_pass_breaks_the_streak) ... ok
test_error_never_requires_mint (__main__.TestMintDecision.test_error_never_requires_mint) ... ok
test_fail_on_verified_proof_requires_mint (__main__.TestMintDecision.test_fail_on_verified_proof_requires_mint) ... ok
test_fail_with_nothing_verified_requires_no_mint (__main__.TestMintDecision.test_fail_with_nothing_verified_requires_no_mint) ... ok
test_pass_never_requires_mint (__main__.TestMintDecision.test_pass_never_requires_mint) ... ok
test_custom_axiom_rejected (__main__.TestParseAxioms.test_custom_axiom_rejected) ... ok
test_duplicate_across_forms_rejected (__main__.TestParseAxioms.test_duplicate_across_forms_rejected) ... ok
test_duplicate_declaration_rejected (__main__.TestParseAxioms.test_duplicate_declaration_rejected) ... ok
test_empty_stdout_rejected (__main__.TestParseAxioms.test_empty_stdout_rejected) ... ok
test_extra_declaration_rejected (__main__.TestParseAxioms.test_extra_declaration_rejected) ... ok
test_missing_declaration_rejected (__main__.TestParseAxioms.test_missing_declaration_rejected) ... ok
test_of_reduce_bool_and_trust_compiler_rejected (__main__.TestParseAxioms.test_of_reduce_bool_and_trust_compiler_rejected) ... ok
test_reordered_axiom_lists (__main__.TestParseAxioms.test_reordered_axiom_lists) ... ok
test_sorry_ax_rejected (__main__.TestParseAxioms.test_sorry_ax_rejected) ... ok
test_stderr_error_rejected (__main__.TestParseAxioms.test_stderr_error_rejected) ... ok
test_stderr_sorry_rejected (__main__.TestParseAxioms.test_stderr_sorry_rejected) ... ok
test_test_lean_expected_axioms (__main__.TestParseAxioms.test_test_lean_expected_axioms) ... ok
test_wrapped_output (__main__.TestParseAxioms.test_wrapped_output) ... ok
test_zero_axiom_form (__main__.TestParseAxioms.test_zero_axiom_form) ... ok
test_axiom_creep_into_find_min_and_div_add_mod_fails (__main__.TestPerDeclMaxAxiomGate.test_axiom_creep_into_find_min_and_div_add_mod_fails) ... ok
test_classical_axiom_regression_into_rfl_decl_fails (__main__.TestPerDeclMaxAxiomGate.test_classical_axiom_regression_into_rfl_decl_fails) ... ok
test_classical_choice_in_bezout_fails_tightened_gate (__main__.TestPerDeclMaxAxiomGate.test_classical_choice_in_bezout_fails_tightened_gate) ... ok
test_classical_choice_in_cantor_fails_tightened_gate (__main__.TestPerDeclMaxAxiomGate.test_classical_choice_in_cantor_fails_tightened_gate) ... ok
test_classical_choice_in_find_spec_fails_tightened_gate (__main__.TestPerDeclMaxAxiomGate.test_classical_choice_in_find_spec_fails_tightened_gate) ... ok
test_classical_choice_in_mod_lt_fails_tightened_gate (__main__.TestPerDeclMaxAxiomGate.test_classical_choice_in_mod_lt_fails_tightened_gate) ... ok
test_current_map_passes_max_gate (__main__.TestPerDeclMaxAxiomGate.test_current_map_passes_max_gate) ... ok
test_cycle20_tight_bounds_match_observed_axioms (__main__.TestPerDeclMaxAxiomGate.test_cycle20_tight_bounds_match_observed_axioms) ... ok
test_cycle21_wave3_bounds_match_observed_axioms (__main__.TestPerDeclMaxAxiomGate.test_cycle21_wave3_bounds_match_observed_axioms) ... ok
test_cycle22_bounds_match_observed_axioms (__main__.TestPerDeclMaxAxiomGate.test_cycle22_bounds_match_observed_axioms) ... ok
test_cycle22_missing_bound_is_reported_not_defaulted (__main__.TestPerDeclMaxAxiomGate.test_cycle22_missing_bound_is_reported_not_defaulted) ... ok
test_cycle23_axiom_creep_fails_tightened_gate (__main__.TestPerDeclMaxAxiomGate.test_cycle23_axiom_creep_fails_tightened_gate) ... ok
test_cycle23_bounds_match_observed_axioms (__main__.TestPerDeclMaxAxiomGate.test_cycle23_bounds_match_observed_axioms) ... ok
test_dropping_an_axiom_still_passes_tightened_gate (__main__.TestPerDeclMaxAxiomGate.test_dropping_an_axiom_still_passes_tightened_gate) ... ok
test_empty_axiom_map_fails_max_gate (__main__.TestPerDeclMaxAxiomGate.test_empty_axiom_map_fails_max_gate) ... ok
test_empty_max_map_with_axioms_fails (__main__.TestPerDeclMaxAxiomGate.test_empty_max_map_with_axioms_fails) ... ok
test_exact_match_is_not_a_gate (__main__.TestPerDeclMaxAxiomGate.test_exact_match_is_not_a_gate) ... ok
test_forbidden_axiom_fails_max_gate (__main__.TestPerDeclMaxAxiomGate.test_forbidden_axiom_fails_max_gate) ... ok
test_future_propext_free_map_passes (__main__.TestPerDeclMaxAxiomGate.test_future_propext_free_map_passes) ... ok
test_global_subset_gate_is_gone (__main__.TestPerDeclMaxAxiomGate.test_global_subset_gate_is_gone) ... ok
test_known_declarations_all_have_explicit_bounds (__main__.TestPerDeclMaxAxiomGate.test_known_declarations_all_have_explicit_bounds) ... ok
test_no_silent_default_max_in_step_4 (__main__.TestPerDeclMaxAxiomGate.test_no_silent_default_max_in_step_4) ... ok
test_primed_declaration_name_parses (__main__.TestPerDeclMaxAxiomGate.test_primed_declaration_name_parses) ... ok
test_propext_regression_into_sum_first_three_fails (__main__.TestPerDeclMaxAxiomGate.test_propext_regression_into_sum_first_three_fails) ... ok
test_quot_sound_regression_into_add_comm_fails (__main__.TestPerDeclMaxAxiomGate.test_quot_sound_regression_into_add_comm_fails) ... ok
test_unknown_declaration_has_no_silent_default_max (__main__.TestPerDeclMaxAxiomGate.test_unknown_declaration_has_no_silent_default_max) ... ok
test_wave3_axiom_creep_fails_tightened_gate (__main__.TestPerDeclMaxAxiomGate.test_wave3_axiom_creep_fails_tightened_gate) ... ok
test_false_exit_1_is_genuine (__main__.TestRealSubprocessClassification.test_false_exit_1_is_genuine) ... ok
test_nonexistent_binary_raises_file_not_found (__main__.TestRealSubprocessClassification.test_nonexistent_binary_raises_file_not_found) ... ok
test_sigkill_gives_negative_return_code (__main__.TestRealSubprocessClassification.test_sigkill_gives_negative_return_code) ... ok
test_sleep_with_short_timeout_raises (__main__.TestRealSubprocessClassification.test_sleep_with_short_timeout_raises) ... ok
test_true_exit_0_is_pass (__main__.TestRealSubprocessClassification.test_true_exit_0_is_pass) ... ok
test_clean_stderr_is_none (__main__.TestStderrSorryScan.test_clean_stderr_is_none) ... ok
test_run_captured_keeps_timeout_stderr (__main__.TestStderrSorryScan.test_run_captured_keeps_timeout_stderr) ... ok
test_run_captured_pass_returns_proc_no_exc (__main__.TestStderrSorryScan.test_run_captured_pass_returns_proc_no_exc) ... ok
test_sorry_ax_in_stderr_found (__main__.TestStderrSorryScan.test_sorry_ax_in_stderr_found) ... ok
test_sorry_in_stderr_found (__main__.TestStderrSorryScan.test_sorry_in_stderr_found) ... ok
test_block_comment_markers_inside_string_preserved (__main__.TestStripComments.test_block_comment_markers_inside_string_preserved) ... ok
test_block_comment_with_sorry_removed (__main__.TestStripComments.test_block_comment_with_sorry_removed) ... ok
test_dashes_inside_string_preserved (__main__.TestStripComments.test_dashes_inside_string_preserved) ... ok
test_line_comment_with_sorry_removed (__main__.TestStripComments.test_line_comment_with_sorry_removed) ... ok
test_line_numbers_preserved (__main__.TestStripComments.test_line_numbers_preserved) ... ok
test_nested_block_comments (__main__.TestStripComments.test_nested_block_comments) ... ok

----------------------------------------------------------------------
Ran 85 tests in 2.059s

OK
[PASS] pipeline unit suite
LOADSTAMP load1=1.93 cores=4 step=generated-HTML suite (R0-R53)
MIDRUN-WATCHDOG step=generated-HTML suite (R0-R53) maxload1=3.09 thresh=12 sustain=180s verdict=clean
MATHNET generated-HTML code/data test suite — MN-BL-02 (Cycle 4)
  html=/home/hatch/workspace/commercial/mathnet/model/generated-prototype-v44.html model=/home/hatch/workspace/commercial/mathnet/model/mathnet-model-v1.json
PASS R0 PROOFS/CONCEPTS/EDGES parse as JSON — proofs=list concepts=list edges=list
PASS R1 theorem count matches the model, MN- IDs match the model — 87 proofs, mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021', 'MN-THM-000022', 'MN-THM-000023', 'MN-THM-000024', 'MN-THM-000025', 'MN-THM-000026', 'MN-THM-000027', 'MN-THM-000028', 'MN-THM-000029', 'MN-THM-000030', 'MN-THM-000031', 'MN-THM-000032', 'MN-THM-000033', 'MN-THM-000034', 'MN-THM-000035', 'MN-THM-000036', 'MN-THM-000037', 'MN-THM-000038', 'MN-THM-000039', 'MN-THM-000040', 'MN-THM-000041', 'MN-THM-000042', 'MN-THM-000043', 'MN-THM-000044', 'MN-THM-000045', 'MN-THM-000046', 'MN-THM-000047', 'MN-THM-000048', 'MN-THM-000049', 'MN-THM-000050', 'MN-THM-000051', 'MN-THM-000052', 'MN-THM-000053', 'MN-THM-000054', 'MN-THM-000055', 'MN-THM-000056', 'MN-THM-000057', 'MN-THM-000058', 'MN-THM-000059', 'MN-THM-000060', 'MN-THM-000061', 'MN-THM-000062', 'MN-THM-000063', 'MN-THM-000064', 'MN-THM-000065', 'MN-THM-000066', 'MN-THM-000067', 'MN-THM-000068', 'MN-THM-000069', 'MN-THM-000070', 'MN-THM-000071', 'MN-THM-000072', 'MN-THM-000073', 'MN-THM-000074', 'MN-THM-000075', 'MN-THM-000076', 'MN-THM-000077', 'MN-THM-000078', 'MN-THM-000079', 'MN-THM-000080', 'MN-THM-000081', 'MN-THM-000082', 'MN-THM-000083', 'MN-THM-000084', 'MN-THM-000085', 'MN-THM-000086', 'MN-THM-000087'], model=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021', 'MN-THM-000022', 'MN-THM-000023', 'MN-THM-000024', 'MN-THM-000025', 'MN-THM-000026', 'MN-THM-000027', 'MN-THM-000028', 'MN-THM-000029', 'MN-THM-000030', 'MN-THM-000031', 'MN-THM-000032', 'MN-THM-000033', 'MN-THM-000034', 'MN-THM-000035', 'MN-THM-000036', 'MN-THM-000037', 'MN-THM-000038', 'MN-THM-000039', 'MN-THM-000040', 'MN-THM-000041', 'MN-THM-000042', 'MN-THM-000043', 'MN-THM-000044', 'MN-THM-000045', 'MN-THM-000046', 'MN-THM-000047', 'MN-THM-000048', 'MN-THM-000049', 'MN-THM-000050', 'MN-THM-000051', 'MN-THM-000052', 'MN-THM-000053', 'MN-THM-000054', 'MN-THM-000055', 'MN-THM-000056', 'MN-THM-000057', 'MN-THM-000058', 'MN-THM-000059', 'MN-THM-000060', 'MN-THM-000061', 'MN-THM-000062', 'MN-THM-000063', 'MN-THM-000064', 'MN-THM-000065', 'MN-THM-000066', 'MN-THM-000067', 'MN-THM-000068', 'MN-THM-000069', 'MN-THM-000070', 'MN-THM-000071', 'MN-THM-000072', 'MN-THM-000073', 'MN-THM-000074', 'MN-THM-000075', 'MN-THM-000076', 'MN-THM-000077', 'MN-THM-000078', 'MN-THM-000079', 'MN-THM-000080', 'MN-THM-000081', 'MN-THM-000082', 'MN-THM-000083', 'MN-THM-000084', 'MN-THM-000085', 'MN-THM-000086', 'MN-THM-000087']
PASS R2 0 quarantine matches (NQE / Theorem 8.7 / Jensen stability / Theorem 8 / Nonlinear Quantum Extensions / Thm 8.7, regex-scoped) — counts={'\\bNQE\\b': 0, 'Theorem\\s+8\\.7\\b': 0, 'Jensen\\s+stability': 0, 'Theorem\\s+8(?!\\.\\d|\\d)': 0, 'Nonlinear\\s+Quantum\\s+Extensions': 0, '\\bThm\\.?\\s*8\\.7\\b': 0} self_test=True
PASS R3 edges count matches model, all endpoints resolve — 190 edges in page, 190 in model, unresolved=[], field errors=[]
PASS R3b theorem->theorem edge sqrt2 -> pythagoras present — model theorem->theorem edges=101
PASS R4 evidence 5 rows per proof, labels + values match model — 87 proofs x 5 rows, values match model
PASS R5 back-nav + scroll-restoration code present (code-presence only, not a rendering check) — 11 needles present
PASS R6 lean code-block wrapping CSS present (.term pre) (code-presence only) — rule=found
PASS R6b evidence-cell wrapping CSS present (td.note) (code-presence only) — rule=found
PASS R7 footer model counts match the model — footer=('87', '122', '190', '101', '108', '109') expected=(87, 122, 190, 101, 108, 109); 'Data model:' paragraphs=1 (must be 1)
PASS R8 LEVELS visit arrays + POS (parsed) contain all theorem legacy ids — POS ids=['abel-summation', 'am-gm', 'angle-sum', 'archimedean', 'banach-fixed-point', 'basel-problem', 'bayes-theorem', 'bernoulli-inequality', 'bertrand', 'bessel-inequality', 'bezout', 'binomial', 'bolzano-weierstrass', 'british-flag', 'burnside-lemma', 'cantor', 'cauchy-schwarz', 'cayley-hamilton', 'ceva', 'chebyshev-bounds', 'chebyshev-inequality', 'completeness', 'crt', 'de-moivre-theorem', 'determinant-multiplicativity', 'dirichlet-theorem', 'division-algorithm', 'eisenstein-criterion', 'euclid-lemma', 'euler', 'euler-criterion', 'euler-product', 'evt', 'exp-limit', 'fermat', 'fermat-last-theorem', 'flt-four', 'four-squares', 'fta', 'fundamental-theorem-of-algebra', 'fundamental-theorem-of-calculus', 'gauss-lemma-primitive-product', 'geom-sum', 'halls-marriage-theorem', 'handshaking-lemma', 'harmonic', 'heine-cantor', 'heron', 'holder-inequality', 'inclusion-exclusion', 'ivt', 'jensen-inequality', 'lagrange-group', 'law-of-cosines', 'liouville-theorem-complex', 'markov-inequality', 'minkowski-inequality', 'mobius-inversion', 'mvt', 'orbit-stabilizer', 'pigeonhole', 'poincare-conjecture-3d', 'prime-number-theorem', 'prime-reciprocals', 'primes', 'ptolemy', 'pythagoras', 'quadratic-reciprocity', 'rank-nullity', 'rational-root', 'riemann-hypothesis', 'rolle', 'schroeder-bernstein', 'spectral-theorem-hermitian', 'sqrt-p', 'sqrt2', 'squeeze', 'sum', 'sum-two-squares', 'sylow-first-existence', 'taylor-remainder', 'thales-theorem', 'vieta-formulas', 'weil-conjectures', 'well-ordering', 'wilson', 'youngs-inequality-products'] visit ids=['abel-summation', 'am-gm', 'angle-sum', 'archimedean', 'banach-fixed-point', 'basel-problem', 'bayes-theorem', 'bernoulli-inequality', 'bertrand', 'bessel-inequality', 'bezout', 'binomial', 'bolzano-weierstrass', 'british-flag', 'burnside-lemma', 'cantor', 'cauchy-schwarz', 'cayley-hamilton', 'ceva', 'chebyshev-bounds', 'chebyshev-inequality', 'completeness', 'crt', 'de-moivre-theorem', 'determinant-multiplicativity', 'dirichlet-theorem', 'division-algorithm', 'eisenstein-criterion', 'euclid-lemma', 'euler', 'euler-criterion', 'euler-product', 'evt', 'exp-limit', 'fermat', 'fermat-last-theorem', 'flt-four', 'four-squares', 'fta', 'fundamental-theorem-of-algebra', 'fundamental-theorem-of-calculus', 'gauss-lemma-primitive-product', 'geom-sum', 'halls-marriage-theorem', 'handshaking-lemma', 'harmonic', 'heine-cantor', 'heron', 'holder-inequality', 'inclusion-exclusion', 'ivt', 'jensen-inequality', 'lagrange-group', 'law-of-cosines', 'liouville-theorem-complex', 'markov-inequality', 'minkowski-inequality', 'mobius-inversion', 'mvt', 'orbit-stabilizer', 'pigeonhole', 'poincare-conjecture-3d', 'prime-number-theorem', 'prime-reciprocals', 'primes', 'ptolemy', 'pythagoras', 'quadratic-reciprocity', 'rank-nullity', 'rational-root', 'riemann-hypothesis', 'rolle', 'schroeder-bernstein', 'spectral-theorem-hermitian', 'sqrt-p', 'sqrt2', 'squeeze', 'sum', 'sum-two-squares', 'sylow-first-existence', 'taylor-remainder', 'thales-theorem', 'vieta-formulas', 'weil-conjectures', 'well-ordering', 'wilson', 'youngs-inequality-products'] legacy=['abel-summation', 'am-gm', 'angle-sum', 'archimedean', 'banach-fixed-point', 'basel-problem', 'bayes-theorem', 'bernoulli-inequality', 'bertrand', 'bessel-inequality', 'bezout', 'binomial', 'bolzano-weierstrass', 'british-flag', 'burnside-lemma', 'cantor', 'cauchy-schwarz', 'cayley-hamilton', 'ceva', 'chebyshev-bounds', 'chebyshev-inequality', 'completeness', 'crt', 'de-moivre-theorem', 'determinant-multiplicativity', 'dirichlet-theorem', 'division-algorithm', 'eisenstein-criterion', 'euclid-lemma', 'euler', 'euler-criterion', 'euler-product', 'evt', 'exp-limit', 'fermat', 'fermat-last-theorem', 'flt-four', 'four-squares', 'fta', 'fundamental-theorem-of-algebra', 'fundamental-theorem-of-calculus', 'gauss-lemma-primitive-product', 'geom-sum', 'halls-marriage-theorem', 'handshaking-lemma', 'harmonic', 'heine-cantor', 'heron', 'holder-inequality', 'inclusion-exclusion', 'ivt', 'jensen-inequality', 'lagrange-group', 'law-of-cosines', 'liouville-theorem-complex', 'markov-inequality', 'minkowski-inequality', 'mobius-inversion', 'mvt', 'orbit-stabilizer', 'pigeonhole', 'poincare-conjecture-3d', 'prime-number-theorem', 'prime-reciprocals', 'primes', 'ptolemy', 'pythagoras', 'quadratic-reciprocity', 'rank-nullity', 'rational-root', 'riemann-hypothesis', 'rolle', 'schroeder-bernstein', 'spectral-theorem-hermitian', 'sqrt-p', 'sqrt2', 'squeeze', 'sum', 'sum-two-squares', 'sylow-first-existence', 'taylor-remainder', 'thales-theorem', 'vieta-formulas', 'weil-conjectures', 'well-ordering', 'wilson', 'youngs-inequality-products']
PASS R8b no duplicate MN- IDs or proof ids — mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021', 'MN-THM-000022', 'MN-THM-000023', 'MN-THM-000024', 'MN-THM-000025', 'MN-THM-000026', 'MN-THM-000027', 'MN-THM-000028', 'MN-THM-000029', 'MN-THM-000030', 'MN-THM-000031', 'MN-THM-000032', 'MN-THM-000033', 'MN-THM-000034', 'MN-THM-000035', 'MN-THM-000036', 'MN-THM-000037', 'MN-THM-000038', 'MN-THM-000039', 'MN-THM-000040', 'MN-THM-000041', 'MN-THM-000042', 'MN-THM-000043', 'MN-THM-000044', 'MN-THM-000045', 'MN-THM-000046', 'MN-THM-000047', 'MN-THM-000048', 'MN-THM-000049', 'MN-THM-000050', 'MN-THM-000051', 'MN-THM-000052', 'MN-THM-000053', 'MN-THM-000054', 'MN-THM-000055', 'MN-THM-000056', 'MN-THM-000057', 'MN-THM-000058', 'MN-THM-000059', 'MN-THM-000060', 'MN-THM-000061', 'MN-THM-000062', 'MN-THM-000063', 'MN-THM-000064', 'MN-THM-000065', 'MN-THM-000066', 'MN-THM-000067', 'MN-THM-000068', 'MN-THM-000069', 'MN-THM-000070', 'MN-THM-000071', 'MN-THM-000072', 'MN-THM-000073', 'MN-THM-000074', 'MN-THM-000075', 'MN-THM-000076', 'MN-THM-000077', 'MN-THM-000078', 'MN-THM-000079', 'MN-THM-000080', 'MN-THM-000081', 'MN-THM-000082', 'MN-THM-000083', 'MN-THM-000084', 'MN-THM-000085', 'MN-THM-000086', 'MN-THM-000087']
PASS R9 footer latest Lean re-run matches latest.json exactly (result + run file + run_finished_utc + sha prefix; banner iff FAIL/ERROR with result + timestamp + wording; FAIL banner only when no proof still claims verified and no formalised proof's dim3 is still present; footer note iff not PASS) — footer shows PASS — run-20261221T042930983270Z.json (2026-12-21T04:29:30.983074+00:00, sha a7b3794de7cc…); banner absent with result wording; footer note absent as required for PASS
PASS R10 checkTag matches the model (lean iff formal Lean verification present, else none) — 87 proofs, checkTag derived from dim3
PASS R11 emitted JavaScript parses (node --check on <script> + JSON parse of data blocks) — node --check OK (4 script block(s))
PASS R12 hero + Lean Centre + ticker/trust copy derived from the model (counts, evidence depth, last verification, manifesto verbatim, avatar once, VerifyClassics examples, axiom audit, run date) — 87 theorems, 87 formalised, 104 formal proofs
PASS R13 desktop graph geometry (LAYOUT glyph boxes + 2-unit margin, zero curve crossings, >=11px titles at 804px, canvas paint order labels last) — counts={'a_outside': 0, 'b_overlap': 0, 'c_core': 0, 'd_edge_label': 0, 'e_edge_overlap': 0, 'f_curve_crossings': 74}; banach-fixed-point->c-cont crosses c-limit; banach-fixed-point->geom-sum crosses crt; bernoulli-inequality->c-induct crosses c-prime; burnside-lemma->lagrange-group crosses flt-four; cayley-hamilton->c-linalg crosses eisenstein-criterion
PASS R14 graph + inspector interactivity present (canvas, mirror keyboard list, cones, pin-path, 7 tabs, levels, query box, filters) — 57 fragments + 7 tabs + levels ok
PASS R15 field-filter parity (options derived from the model: set equality, "All areas" first, model == page, both selects agree) — 87 fields, options == model fields ['Number theory', 'Algebra & series', 'Geometry', 'Combinatorics', 'Set theory & logic', 'Analysis']
PASS R16 narrow portrait layout (zero hard geometry violations, >=11px titles at 350px, aspect-fit stage, scroll pass-through) — counts={'a_outside': 0, 'b_overlap': 0, 'c_core': 0, 'd_edge_label': 0, 'e_edge_overlap': 0, 'f_curve_crossings': 221}; abel-summation->geom-sum crosses de-moivre-theorem; abel-summation->sum crosses angle-sum; abel-summation->sum crosses de-moivre-theorem; abel-summation->sum crosses geom-sum; abel-summation->sum crosses pythagoras
PASS R17 Research Lab segregation + honesty (disjoint ids, counts exclude preprints, banner verbatim, per-item chips + statements, quarantine regexes, RL-036 failure stated) — 105 preprints, 12 with Lean bundles, 0 human-refereed
PASS R33 SI Facts lazy asset (135 facts chronological, FACT-063 canonical)
PASS R18 AI/SI Breakthroughs guards (schema, two distinct sources, status enum, sourced numbers, Banzai bubbles verbatim, segregation, no proof language) — 26 breakthroughs, bubbles verbatim, sources linked
PASS R19 six-layer evidence derivations recomputed (layers, strength, depth, gate, ticker/trust) — 87 theorems recomputed, ticker/trust match
PASS R20 Established gate integrity in rendered data — gate counts {'ESTABLISHED': 87, 'UNDER_CHALLENGE': 0, 'NOT_ESTABLISHED': 0}
PASS R21 graph structural contract + cones vs Python BFS + concept-link hierarchy (Cycle 24 Inc 3) — cones + pin rows match BFS
PASS R22 View-in-Lean links pinned + Lean Centre queue — 108 queue rows, all permalinks pinned
PASS R23 query engine catalogue + Node suites + queue embed + Inc 3 derived resolution (Cycle 24 Inc 3) — catalogue + 6 Node suites pass; every theorem resolves from an unaccented query; qLandmarks/qKnockout agree with the graph
PASS R24 light-mode WCAG AA contrast + toggle persistence — all light pairs >= 4.5
PASS R25 Cycle 21 Part A live-test fix bundle — focus/search/refit/hash/evidence/redraw/copy guards pass
PASS R26 Cycle 22 paths/clusters/polish bundle — stepper+clusters+companion pass; synthetic30 f={'desktop': 86, 'narrow': 220}
PASS R27 Cycle 22 live-fix init-order counter/cluster refresh contract — counter/chips/mirror consistent pre+post init, toggles/search/filter refresh, deferred layout ok
PASS R28a knockout blast radius == model BFS + caveat + collapse-all (Cycle 23) — JS blastRadius matches Python BFS for bezout=28, completeness=17, cantor=0, well-ordering=30, c-contra=49, c-div=32, sqrt2=1, fta=14
PASS R28b proof route comparator data + badge honesty (Cycle 23) — routes == model proofs for all theorems (31 multi-route), verified flags re-derived, badge strings + WS-D checker pass
PASS R28c Beginner's Guide Learn: symbol coverage, example occurrence, links, truth bar (Cycle 23) — 95 model symbols covered, 152 theorem links resolve, examples occur, negation intact, exercise arithmetic recomputed
PASS R28d L4 attestation rule: shipped tree cannot self-certify (Cycle 23) — example attestation unconfirmed, L4 present only for 4 community-certified landmark(s) (absent for all other theorems), replay script + break-tests pass
PASS R29 copyright/licence footer + Contribute form + truth bar (Cycle 24 Inc 1) — footer copyright/public-math notice verbatim, Contribute form URL + terms present, zero affirmative 'human checked' claims
PASS R30 community-certification L3/L4 honesty + RH deepening + pilot-title ban + route-card strip (Cycle 24 Inc 2-3) — 4 community theorems carry the not-locally-checked boundary; RH L3 verified fragments present; zero affirmative 'human checked' in RH L3
PASS R31 Batch A honesty fragments + citation + tab cue + glossary (Cycle 24 Inc 3) — six Batch A honesty notes verbatim; citation format exact; tab fade + Inc 3 glossary present
PASS R32 Inc 4 honesty fragments + Banzai cut-out (Cycle 24 Inc 4) — PNT/Dirichlet honesty notes verbatim; Banzai is the transparent cut-out (no white box, no plate)
PASS R34 Theme Increment integrity (Cycle 24 Theme) — Observatory tokens pinned, offline, reduced-motion, micro-arcs/orbits from model data, layout untouched
LOADMAX load1max=1.75 cores=4 (R35 harness run)
PASS R35 load-time execution guard (Cycle 24 Theme live-check fix) — page executes clean (0 pageerrors, every card/chip/link lands, filters+Ask+deep links ok); weight 2032704B of 2600000B budget (headroom 567296B); perf settle=637ms firstPaint=274ms tab=48ms detail=327ms frame=4.45ms
PASS R36 design-token integrity (Revamp U1) — strict inventory 0 unallowlisted (sources + compiled); contrast v2 pass; Lab quarantine dashed amber, zero cyan/phosphor; grid alpha <=0.04; backdrop rationed
PASS R37 navigation shell geometry (Revamp U1) — all 13 sections top-level in desktop rail (wraps) and phone bottom bar (scrolls, 48px targets, 72px clearance); no More menu; SI Facts own place
PASS R43 scroll-reachability occlusion invariants (RSI-49 v2) — clearance 72px >= bar 66px; toolbar never fixed; mirror sr-only 1px; footer cleared (adjudicated invariants)
LOADMAX load1max=3.10 cores=4 (R40 median-of-3 window)
PASS R40 performance engine structure (Revamp U1) — all six islands external lazy assets external assets {'lab': 504609, 'ai': 99185, 'learn': 120971, 'lean': 145930, 'journey': 15460, 'contribute': 6313}, sections empty; total 2032704B <= 2,450,000B; critical-path 2032704B <= 2,150,000B (two methods agree); anchors resolve over DOM+islands; perf medians of 3 inside hard spec {'parseMs': 39, 'evalMs': 139, 'firstPaintMs': 253, 'settleMs': 596, 'tabSwitchMaxMs': 38, 'tabSwitchFirstChunkMs': 38, 'tabSwitchFullMountMs': 92, 'searchLatencyMs': 14, 'detailOpenMaxMs': 256, 'frameAvgMs': 4.466666666666667, 'loadMax1': 2.31}
PASS R40-IDX boot indexes recomputed (Revamp U1) — adjacency/cones/depth/facets/era/tokenIndex exactly match independent Python recomputation from the model
PASS R38 Layered Proof Sheet (Revamp U2) — sheet Big Idea->Watch->Dial->Formal; Trust Pill + decoder + drawer present; 7-tab inspector retired; paused Home markup absent; Full Map button visible
PASS R39 Local Constellation parity (Revamp U2) — Built on/Current/Unlocks + Knockout caveat + Pin-a-Path consume U1 indexes; Bézout cone 28 recomputed from model dependencies
PASS R42 Watch-the-proof locks (Revamp U2) — data-videos [] (Option A: hosting unauthorised); slot + renderer locks present; zero cards, zero dead buttons
PASS R47 Monograph Phase 1 (v30) — catalogue 42 model-order rows; masthead/ledger/facets; no observatory; Banzai excluded from header+catalogue; figures provenance/alt/SVG; print stylesheet
PASS R48 Monograph Phase 2 + fixes + Tier 1 figures (v31) — light default + explicit toggle; serif title; bottom nav parity; axioms table; Lab/Verification restyle; 6 Tier 1 figures
PASS R49 Monograph Phase 3 + Tier 2 figures (v32) — Briefings/Learn mastheads + derived ledgers; hairline/serif CSS; no Banzai/observatory chrome; 11 Tier 2 exact figures, registry 87 unique
PASS R50 Lab105 Established87 Weil StudySheet print figures — Lab 105 unrefereed + RL-038 fix; Established 87 (Weil, Betti excluded); figures 87/87; blueprint palette + rain alphas; print exact values + light cascade; Study Sheet guarded print
PASS R51 v35 lossless string interning — table 1126 strings, 3530 refs, saving 357324B vs uninterned PROOFS; expansion sentinel-free, counts unchanged
PASS R52 Lab SVG bounds + Lean pins (v44 RL-060..105) — RL-050..105 SVG coords in viewBox; EMO-3/5/6 labels; table-layer Lean SHA pins; RL-060..105 hand-proof only
    BRIDGE-EXEC gz disabled=false value=prime items=20 status="20 shown of 596 matches (5000 indexed), 2.2ms." OK
    BRIDGE-EXEC fallback disabled=false value=prime items=20 status="20 shown of 596 matches (5000 indexed), 2.2ms." OK
PASS R53 Tier I Mathlib Index (5000, Apache-only, lazy gz, segregated, sabotage 13/13) — 5000 entries exact-keys audited=false tier=I Apache-2.0 copyright headers, manifest sha/sizes/files, gz roundtrip<=250KB, notices full Apache+Perseus+Joyce+4(b), sabotage 13/13

RESULT: ALL CHECKS PASS
[PASS] generated-HTML suite (R0-R53)
LOADSTAMP load1=2.84 cores=4 step=committed HTML freshness
MIDRUN-WATCHDOG step=committed HTML freshness maxload1=2.84 thresh=12 sustain=180s verdict=clean
latest.json: PASS — run-20261221T042930983270Z.json (2026-12-21T04:29:30.983074+00:00)
Interned strings: 1126 refs: 3530
Back-nav fix (§19.1) confirmed present in template — not re-applied.
  [skip card MN id: already applied]
  [skip detail MN id: already applied]
v6 fixes confirmed in generated output (scroll restoration + evidence wrap).
v7 fix confirmed in generated output (lean code block wrap).
U1 MOUNT_EXPECT: {'explore': {'sel': '.card', 'count': 87}, 'journey': {'sel': '.guided-path', 'count': 3}, 'learn': {'sel': '[id^="learn-part"]', 'count': 4}, 'lean': {'sel': '.term', 'count': 4}, 'lab': {'sel': '.lab-card', 'count': 105}, 'ai': {'sel': '.ai-card', 'count': 26}, 'contribute': {'sel': '.contrib-card', 'count': 4}, 'phys_bridge': {'sel': '.phys-card', 'count': 1}}
Monograph catalogue rows: 87 figures: 87
U2 decoder symbols: 152 videos: 0
WROTE generated-prototype-v44.html.tmp (2032704 bytes; 2007514 chars)
SKIP-SUITE: tmp left for byte comparison
committed SHA-256: 3b9c64d1224a8a10e3c45f6ba3a0850c72a973622bfe867a6bb635b61ecfafe8
rebuild   SHA-256: 3b9c64d1224a8a10e3c45f6ba3a0850c72a973622bfe867a6bb635b61ecfafe8
RESULT: FRESH — generated-prototype-v44.html is byte-identical to a fresh rebuild and matches latest.json.
[PASS] committed HTML freshness
LOADSTAMP load1=2.84 cores=4 step=model query
MIDRUN-WATCHDOG step=model query maxload1=2.84 thresh=12 sustain=180s verdict=clean
THEOREMS
--------
MN-THM-000001  Infinitude of Primes  [PROVED]  level 2  number theory
    author: ['MN-CON-000001']  |  date: c. 300 BCE
    proofs: MN-PRF-000001 (main), MN-PRF-000002 (independent_route), MN-PRF-000003 (independent_route), MN-PRF-000004 (variant)
MN-THM-000002  Irrationality of √2  [PROVED]  level 3  number theory
    author: Unknown — traditionally attributed to the Pythagoreans. Shown as unknown rather than guessing. Aristotle (Prior Analytics I.23, c. 350 BCE) is the earliest surviving textual witness citing an already-known odd/even reductio, NOT its discoverer/author; c. 350 BCE is a standard scholarly date estimate, not stated in the text.  |  date: Earliest surviving reference in Aristotle, Prior Analytics I.23 (c. 350 BCE — standard scholarly estimate, not stated in the text)
    proofs: MN-PRF-000005 (main), MN-PRF-000006 (independent_route)
MN-THM-000003  Sum of the First n Numbers, by Induction  [PROVED]  level 3  algebra
    author: Unknown (result known since antiquity; the induction proof is the standard modern form). The famous classroom anecdote about the young Gauss is a story, not a traceable proof record, so it is not used as evidence here.  |  date: Unknown for the original result
    proofs: MN-PRF-000007 (main), MN-PRF-000008 (independent_route), MN-PRF-000009 (independent_route)
MN-THM-000004  Pythagorean Theorem  [PROVED]  level 1  geometry
    author: Euclid (proof as recorded in Elements I.47/I.48, c. 300 BCE); the result was known in several ancient cultures — the relation was known to Old Babylonians ca. 1900–1600 BCE (Plimpton 322). I.47 is "often called the Pythagorean theorem, called so by Proclus and others centuries after Pythagoras"; per Proclus the specific proof in the Elements is Euclid's own. Pythagorean attribution is traditional/via Proclus, not Pythagoras's own proof. No single inventor is named because none can be traced.  |  date: c. 300 BCE for Euclid's proof, Elements Book I, Proposition 47 (forward) and Proposition 48 (converse)
    proofs: MN-PRF-000010 (main), MN-PRF-000011 (independent_route), MN-PRF-000012 (independent_route)
MN-THM-000005  Fundamental Theorem of Arithmetic  [PROVED]  level 3  number theory
    author: Euclid proved the pieces (Euclid's lemma, Elements VII.30; uniqueness for least multiples, IX.14, c. 300 BCE); Carl Friedrich Gauss gave the first explicit full statement and proof of uniqueness, Disquisitiones Arithmeticae §16 (1801). Credited to both, in that order — Euclid for the foundations, Gauss for the theorem as stated.  |  date: c. 300 BCE (Euclid); 1801 (Gauss, explicit full statement and proof)
    proofs: MN-PRF-000013 (main)
MN-THM-000006  Euclid's Lemma  [PROVED]  level 3  number theory
    author: Euclid, Elements Book VII, Proposition 30 (c. 300 BCE) — the earliest surviving statement and proof; the lemma is named after Euclid and is the key step in the uniqueness proof of the fundamental theorem of arithmetic.  |  date: c. 300 BCE
    proofs: MN-PRF-000014 (main)
MN-THM-000007  Bézout's Identity  [PROVED]  level 3  number theory
    author: Claude Gaspard Bachet de Méziriac first noticed it for integers (Problèmes plaisants et délectables, 1624); Étienne Bézout generalised it to polynomials (Théorie générale des équations algébriques, 1779) — hence the name. The identity is the key step in the Bézout proof of Euclid's lemma (MN-THM-000006).  |  date: 1624 / 1779
    proofs: MN-PRF-000015 (main)
MN-THM-000008  Fermat's Little Theorem  [PROVED]  level 3  number theory
    author: Pierre de Fermat stated it in a letter to Frénicle de Bessy, 18 Oct 1640, without proof; Leonhard Euler gave the first published proof in 1736 (Theorematum Quorundam ad Numeros Primos Spectantium Demonstratio, Commentarii Academiae Scientiarum Imperialis Petropolitanae 8, pp. 141–146). Leibniz had virtually the same proof in an unpublished manuscript from before 1683.  |  date: 1640 / 1736
    proofs: MN-PRF-000016 (main)
MN-THM-000009  Sum of Angles of a Triangle  [PROVED]  level 1  geometry
    author: Euclid's Elements I.32 (c. 300 BCE) is the earliest surviving written proof. Proclus, in his Commentary on Euclid's Elements Book I, attributes the theorem to the Pythagoreans — the same attribution nuance as I.47 (Pythagoras): the discovery may be older than the written proof, but Euclid's text is the first proof we still have.  |  date: c. 300 BCE
    proofs: MN-PRF-000017 (main)
MN-THM-000010  Sum of a Geometric Series  [PROVED]  level 3  algebra
    author: Euclid's Elements IX.35 (c. 300 BCE) is the earliest surviving general finite proof of the geometric sum — stated for numbers in continued proportion and proved by Euclid's own route. The multiply-and-subtract (telescoping) proof used in modern textbooks is the same result in algebraic dress.  |  date: c. 300 BCE
    proofs: MN-PRF-000018 (main)
MN-THM-000011  Pigeonhole Principle  [PROVED]  level 1  combinatorics
    author: The principle's first written reference is Jean Leurechon's Selectæ Propositiones (1622); Peter Gustav Lejeune Dirichlet gave it its first formal treatment in 1834 under the name Schubfachprinzip ('drawer principle'), using it in Diophantine approximation. Both sources below agree on this history.  |  date: 1622 (first written reference); 1834 (Dirichlet's formal treatment)
    proofs: MN-PRF-000019 (main)
MN-THM-000012  Binomial Theorem  [PROVED]  level 3  algebra
    author: The theorem's first appearance is credited to al-Karajī (c. 1000), whose now-lost book contained the binomial theorem and a table of binomial coefficients; al-Samawʾal's al-Bāhir (12th century) states it explicitly. Blaise Pascal's Traité du triangle arithmétique (1654) gave the first rigorous proof, by complete induction. Special cases are far older — Euclid's Elements gives n = 2 geometrically (4th century BCE) and the coefficient triangle appears in Piṅgala's and Halāyudha's work on Sanskrit prosody. Newton's generalised binomial theorem (1664–65), for fractional and negative exponents, is a different theorem and is not recorded here.  |  date: c. 1000 (first appearance); 1654 (rigorous proof)
    proofs: MN-PRF-000020 (main), MN-PRF-000022 (independent_route)
MN-THM-000013  Cantor's Theorem  [PROVED]  level 3  set theory
    author: Georg Cantor published the diagonal argument in 1891 ('Ueber eine elementare Frage der Mannigfaltigkeitslehre', Jahresbericht der Deutschen Mathematiker-Vereinigung 1, 75–78), including the general proposition that for any given set there is a set of larger cardinality. His first proof that the reals are uncountable (1874) used a different, nested-interval argument.  |  date: 1891
    proofs: MN-PRF-000021 (main)
MN-THM-000014  Divergence of the Harmonic Series  [PROVED]  level 3  analysis
    author: Nicole Oresme first proved the divergence in the 14th century (Wikipedia: 'first proven in 1350 by Nicole Oresme'; MathWorld: 'first demonstrated by Nicole d'Oresme (ca. 1323-1382), but was mislaid for several centuries'). The result was proved again by Pietro Mengoli in 1647, by Johann Bernoulli in 1687, and by Jakob Bernoulli shortly thereafter (MathWorld, citing Derbyshire 2004).  |  date: c. 1350
    proofs: MN-PRF-000023 (main), MN-PRF-000024 (independent_route)
MN-THM-000015  AM–GM Inequality  [PROVED]  level 2  algebra
    author: The two-variable case is implicit in Euclid's Elements, Book V, Proposition 25 (Wikipedia). The general inequality's classical proof is Augustin-Louis Cauchy's forward–backward induction, in his Cours d'analyse (1821, Note II, Theorem 17, pp. 457–459 — Wikipedia; Brilliant states the proof as Cauchy's). No single inventor of the two-variable inequality is claimed.  |  date: 1821 (Cauchy's general proof); two-variable case implicit in Euclid, Elements V.25
    proofs: MN-PRF-000025 (main), MN-PRF-000026 (independent_route)
MN-THM-000016  Intermediate Value Theorem  [PROVED]  level 4  analysis
    author: Bernard Bolzano first proved the theorem in 1817 (Wikipedia: 'The theorem was first proved by Bernard Bolzano in 1817'; UCLA notes: 'the classical result dating back to B. Bolzano in 1817 (although attributions to K. Weierstrass are made as well)'). His Rein analytischer Beweis (Gottlieb Haase, Prague, 1817) is the primary source (MN-SRC-000045): between any two values giving opposite-sign results lies a real root.  |  date: 1817
    proofs: MN-PRF-000027 (main), MN-PRF-000028 (independent_route)
MN-THM-000017  Wilson's Theorem  [PROVED]  level 3  number theory
    author: First stated by Ibn al-Haytham c. 1000 (Wikipedia; Poritz: 'first stated by Ibn al-Haytham nearly 800 years earlier'). Edward Waring announced it in 1770 crediting his student John Wilson — hence the name — but Wilson neither stated it first nor proved it, so he is credited here in this note rather than as a contributor. Joseph-Louis Lagrange gave the first proof in 1771 (Nouveaux Mémoires, Berlin, vol. 2, pp. 125–137).  |  date: c. 1000 (first stated); first proof 1771
    proofs: MN-PRF-000029 (main), MN-PRF-000030 (independent_route)
MN-THM-000018  Chinese Remainder Theorem  [PROVED]  level 3  number theory
    author: The remainder problem appears in the Sunzi Suanjing (3rd–5th century CE): 'there are things whose number is unknown; repeatedly divided by 3 the remainder is 2, by 5 the remainder is 3, by 7 the remainder is 2' (answer 23). Sunzi's text gives a method for that problem, not a theorem in the modern sense. The complete general solution (Da-yan-shu) is Qin Jiushao's, 1247 (Wikipedia).  |  date: 3rd–5th century CE (problem); complete solution 1247
    proofs: MN-PRF-000031 (main), MN-PRF-000032 (independent_route)
MN-THM-000019  Euler's Totient Theorem  [PROVED]  level 3  number theory
    author: Leonhard Euler published the generalisation in 1763 (Theorema 11, Novi Commentarii academiae scientiarum Petropolitanae 8, p. 102), having proved Fermat's little theorem in 1736 (Wikipedia). Euler's own 1763 proof differs in detail from the modern permutation presentation recorded here (Conrad, footnote 4).  |  date: 1763
    proofs: MN-PRF-000033 (main), MN-PRF-000034 (independent_route)
MN-THM-000020  Rational Root Theorem  [PROVED]  level 3  algebra
    author: Author unknown — no traced first proof is claimed. Encyclopaedia Britannica: 'René Descartes is usually credited with devising the test' (MN-SRC-000055); that credit is recorded here, but it does not establish a first proof, so the author stays 'unknown' plainly. (A Girard 1629 attribution was searched for this admission and not sourced for this theorem specifically, so it is not claimed.)  |  date: unknown (Descartes credited with devising the test, 17th century)
    proofs: MN-PRF-000035 (main), MN-PRF-000036 (independent_route)
MN-THM-000021  Cauchy–Schwarz Inequality  [PROVED]  level 4  analysis
    author: Augustin-Louis Cauchy published the sums form in 1821; Viktor Bunyakovsky the integral form in 1859; Hermann Schwarz gave the modern integral proof in 1888 (Wikipedia — the Cycle 21 brief said 1885; the sourced date 1888 is used and the discrepancy recorded). Cauchy reuses the existing contributor record MN-CON-000015.  |  date: 1821 (sums); 1859 / 1888 (integrals)
    proofs: MN-PRF-000037 (main), MN-PRF-000038 (independent_route)
MN-THM-000022  Well-Ordering Principle  [PROVED]  level 2  set theory
    author: Author unknown — no traced first proof is claimed. The well-ordering principle is a classical property of ℕ, equivalent to mathematical induction: Wikipedia notes that in Peano arithmetic it 'is derived from the principle of mathematical induction, which is itself taken as basic', and Brilliant proves the equivalence in both directions. It is not the set-theoretic well-ordering theorem (every set can be well-ordered, equivalent to the axiom of choice) — Brilliant's disambiguation is recorded to keep the two apart.  |  date: unknown (classical property of the natural numbers, equivalent to induction)
    proofs: MN-PRF-000039 (main), MN-PRF-000040 (independent_route)
MN-THM-000023  Division Algorithm  [PROVED]  level 2  number theory
    author: Author unknown — no traced first proof is claimed. Division by repeated subtraction is implicit in Euclid's Elements VII (c. 300 BCE): propositions VII.1–2 find the greatest common measure by anthyphairesis, 'the less being continually subtracted in turn from the greater', and the Book VII gcd machinery built on it underlies later results such as VII.30. Wikipedia is explicit that Euclid apparently did not know the existence-and-uniqueness theorem as stated ('the only computation method that he knew was the division by repeated subtraction'); the stated theorem with uniqueness is the later textbook form (e.g. Burton 2010, Elementary Number Theory, pp. 17–19, cited by Wikipedia). The name 'Euclidean division' itself is 20th-century (Wikipedia).  |  date: unknown (implicit in Euclid, Elements VII, c. 300 BCE; stated form later)
    proofs: MN-PRF-000041 (main), MN-PRF-000042 (independent_route)
MN-THM-000024  Completeness of the Real Numbers  [PROVED]  level 4  analysis
    author: Bernard Bolzano (MN-CON-000016, existing contributor) first recognised the importance of the least-upper-bound property in his 1817 Rein analytischer Beweis (Wikipedia), whose intermediate-value proof rests on a least-upper-bound principle. Richard Dedekind (MN-CON-000023) and Georg Cantor (MN-CON-000013, existing contributor) independently constructed ℝ in 1872 — Dedekind by cuts (Continuity and Irrational Numbers, 1872: 'to every definite cut there corresponds a definite rational or irrational number'), Cantor by fundamental (Cauchy) sequences (Mathematische Annalen 5, 1872) — turning completeness from an assumed principle into a proved theorem about the constructed reals. (Cuts had been anticipated by Joseph Bertrand in 1849; Dedekind's 1872 construction is the recorded one.)  |  date: 1817 (Bolzano); 1872 (Dedekind, Cantor)
    proofs: MN-PRF-000043 (main), MN-PRF-000044 (independent_route)
MN-THM-000025  Archimedean Property  [PROVED]  level 4  analysis
    author: Eudoxus of Cnidus (MN-CON-000024; c. 390–c. 340 BCE, 4th century BCE) is credited by Archimedes himself: the property is Elements V Definition 4 ('Magnitudes are said to have a ratio to one another which can, when multiplied, exceed one another') and 'Because Archimedes credited it to Eudoxus of Cnidus it is also known as the "Theorem of Eudoxus"' (Wikipedia). Archimedes (MN-CON-000025; c. 287–c. 212 BCE) states it as Axiom V of On the Sphere and Cylinder; Zakon credits Archimedes as 'first to observe' the yardstick form. Otto Stolz gave it the name 'Archimedean' in the 1880s (Wikipedia; the Cycle 22 brief said 1883 — the opened source gives the decade, recorded here).  |  date: c. 4th century BCE (Eudoxus); c. 225 BCE (Archimedes)
    proofs: MN-PRF-000045 (main), MN-PRF-000046 (independent_route)
MN-THM-000026  Bolzano–Weierstrass Theorem  [PROVED]  level 4  analysis
    author: Bernard Bolzano (MN-CON-000016, existing contributor) first proved the theorem in 1817 as a lemma in the proof of the intermediate value theorem; 'some fifty years later the result was identified as significant in its own right, and proven again by Weierstrass' (Wikipedia). Karl Weierstrass (MN-CON-000026) gave the independent proof in the 1860s; Boman & Rogers state the theorem was 'introduced by Bernhard Bolzano and, later, independently proven by Karl Weierstrass'.  |  date: 1817 (Bolzano); 1860s (Weierstrass)
    proofs: MN-PRF-000047 (main), MN-PRF-000048 (independent_route)
MN-THM-000027  Irrationality of √p for Prime p  [PROVED]  level 3  number theory
    author: Author unknown — no traced first proof is claimed. The theorem is the uniform generalisation of the classical √2 result (MN-THM-000002, earliest surviving reference Aristotle, Prior Analytics I.23); the recorded sources present it as the standard valuation argument from unique factorisation, with no single originator named.  |  date: unknown (standard consequence of unique factorisation; the √2 case is classical — see MN-THM-000002)
    proofs: MN-PRF-000049 (main), MN-PRF-000050 (independent_route)
MN-THM-000028  Rolle's Theorem  [PROVED]  level 4  analysis
    author: Named after Michel Rolle, whose 1691 proof covered only polynomial functions and did not use differential calculus (which he then considered fallacious); the general theorem was first proved by Cauchy in 1823 as a corollary of a proof of the mean value theorem. Bhāskara II stated an early form in the 12th century without a modern formal proof (MN-SRC-000071). The recorded main proof is the modern extreme-value + Fermat organisation.  |  date: 1691 (Rolle, polynomial case); general theorem first proved by Cauchy, 1823
    proofs: MN-PRF-000051 (main), MN-PRF-000052 (independent_route)
MN-THM-000029  Mean Value Theorem  [PROVED]  level 4  analysis
    author: Lagrange's mean value theorem: Lagrange introduced the theorem (and the f′ notation) in Théorie des fonctions analytiques (1797), where his proof ran through power series; the modern form was stated and proved by Cauchy in 1823. A special case for inverse interpolation of the sine was described by Parameshvara (1380–1460) (MN-SRC-000073). The recorded main proof is the standard reduction to Rolle.  |  date: 1797 (Lagrange); modern form stated and proved by Cauchy, 1823
    proofs: MN-PRF-000053 (main), MN-PRF-000054 (independent_route)
MN-THM-000030  Squeeze Theorem  [PROVED]  level 4  analysis
    author: Author unknown plainly. The squeezing idea was first used geometrically by Archimedes and Eudoxus in computing π and was formulated in modern terms by Gauss (MN-SRC-000074); no traced first proof of the ε–N limit statement is claimed, so no author is credited.  |  date: unknown (geometric squeeze used by Archimedes and Eudoxus for π; modern limit formulation attributed to Gauss — no traced first proof of the limit statement is claimed)
    proofs: MN-PRF-000055 (main), MN-PRF-000056 (independent_route)
MN-THM-000031  Extreme Value Theorem  [PROVED]  level 4  analysis
    author: Originally proved by Bernard Bolzano in the 1830s in Function Theory (unpublished until 1930); both his boundedness and attainment arguments involved what is now the Bolzano–Weierstrass theorem. Weierstrass independently gave the compact-space formulation in 1860: a continuous function from a non-empty compact space to ℝ attains its maximum and minimum (MN-SRC-000076). The recorded main proof is Bolzano's sequence route; the independent route is Weierstrass's compact-image route, which is also Mathlib's.  |  date: 1830s (Bolzano, Function Theory, unpublished until 1930); 1860 (Weierstrass)
    proofs: MN-PRF-000057 (main), MN-PRF-000058 (independent_route)
MN-THM-000032  Riemann Hypothesis  [PROVED]  level 4  number theory
    author: Bernhard Riemann (MN-CON-000029) posed the hypothesis in 1859 (Ueber die Anzahl der Primzahlen unter einer gegebenen Grösse). It was proved in November 2026 by Levent Alpöge (MN-CON-000028, Anthropic), working with Claude (MN-AGT-000002): Alpöge's Remark (20 Nov 2026) states 'I believe I have, working with Claude, discovered a proof of the Riemann Hypothesis' and 'Claude and I have also formalized the arguments without assumptions', with Claude suggesting the theta-lift chain length √X and carrying toy-setting insights to full arguments in tens of cases, under Alpöge's guidance. The Lean FRO and Mathlib Initiative certified the statement and proof on 21 Nov 2026; Andrew Sutherland (MN-CON-000031, MIT) independently verified the original proof and, on 25–26 Nov 2026, the shorter readable (~300,000 lines) and compact (~76,000 lines) editions by Luke Sernau (MN-CON-000030) with Anthropic colleagues and Claude. FORMALLY VERIFIED — INDEPENDENT MACHINE CHECKING PASSED — HUMAN MATHEMATICAL REVIEW ONGOING: no human has read the proof through, no complete human-readable proof exists yet and there is no peer-reviewed journal publication (as of 12 Dec 2026); Rubinstein's partial guides (265pp original-proof guide rev. 9 Dec 2026; 61pp shortened-proof outline rev. 11 Dec 2026) are unreviewed work in progress. Michael Rubinstein (Waterloo) independently verified the original proof (complete 21 Nov 2026) and the compact edition (26 Nov 2026). The Clay Mathematics Institute stated on 4 Dec 2026 that this is a moment of enormous historic significance while rigorous human understanding is still to be established, evaluation will be unhurried, and the problem remains listed Active with no prize decision. Scope: the generalised statement proved is GRH for Dirichlet L-functions only; Dedekind zeta, Hecke and general automorphic L-functions are not among the checked statements.  |  date: 20 Nov 2026
    proofs: MN-PRF-000059 (main)
MN-THM-000033  Fermat's Last Theorem  [PROVED]  level 4  number theory
    author: Proposed by Pierre de Fermat c.1637. Proved by Andrew Wiles with Richard Taylor (announced 1993; gap found; completed and published 1995, Annals of Mathematics 141(3)). Formalised in Lean by Anthropic's Claude agents (released 4 Sept 2026), following the Darmon–Diamond–Taylor exposition; independently compiled and verified by Kevin Buzzard (Imperial College London).  |  date: 1995
    proofs: MN-PRF-000060 (main)
MN-THM-000034  Poincaré Conjecture (Three-Dimensional)  [PROVED]  level 4  geometry
    author: Proposed by Henri Poincaré (1904). Proved by Grigori Perelman (2002–03), completing Richard Hamilton's Ricci-flow programme; Clay Millennium Prize awarded 2010 (declined). Formalised in Lean twice independently in autumn 2026: Qin–Liao–Khaitan–Chow (27 Sept 2026) and FrenzyMath (6 Oct 2026, Morgan–Tian route); independently rebuilt and kernel-replayed by Deep Bhattacharjee (10 Oct 2026).  |  date: 2003
    proofs: MN-PRF-000061 (main)
MN-THM-000035  Fundamental Theorem of Calculus  [PROVED]  level 4  analysis
    author: The first published proof is James Gregory's (Geometriae Pars Universalis, 1668), a geometric form of Part 1; Isaac Barrow's Lectiones Geometricae (1670) contains the inverse relationship between tangents and areas. Newton and Leibniz independently built the general analytic theory in the 1670s–80s (Leibniz published 1684). The theorem is often credited to Newton and Leibniz alone, but the published record starts with Gregory (MN-SRC-000102).  |  date: 1668 (Gregory); 1670 (Barrow); 1684 (Leibniz, published)
    proofs: MN-PRF-000062 (main), MN-PRF-000063 (independent_route)
MN-THM-000036  Euler's Product Formula for ζ(s)  [PROVED]  level 3  number theory
    author: Euler, 1737 (Variae observationes circa series infinitas, presented 1737, published 1744): the product identity for the zeta series. The recorded main route is the modern geometric-series presentation; Euler's own sieve-removal proof is the independent route.  |  date: 1737 (presented); 1744 (published)
    proofs: MN-PRF-000064 (main), MN-PRF-000065 (independent_route)
MN-THM-000037  Basel Problem: ζ(2) = π²/6  [PROVED]  level 4  analysis
    author: Posed by Pietro Mengoli (1644). Solved by Euler (announced 1734; De summis serierum reciprocarum, 1735) via the sine product. Euler's factorisation step was unjustified in 1734 — the gap is real and was closed by the Weierstrass factorisation theorem (1876); this record states the completion explicitly. Mathlib's Bernoulli/Fourier proof is the independent route.  |  date: 1644 (Mengoli, posed); 1734 (Euler, solved)
    proofs: MN-PRF-000066 (main), MN-PRF-000067 (independent_route)
MN-THM-000038  Divergence of Σ 1/p over the Primes  [PROVED]  level 3  number theory
    author: Euler (1737): divergence from the Euler product — the recorded main route. Erdős (1938): the elementary smooth/rough counting proof Mathlib formalises — the independent route, and the route through which this record's Fundamental Theorem of Arithmetic dependency is traced.  |  date: 1737 (Euler); 1938 (Erdős)
    proofs: MN-PRF-000068 (main), MN-PRF-000069 (independent_route)
MN-THM-000039  Chebyshev Bounds on θ(x) and ψ(x)  [PROVED]  level 4  number theory
    author: Pafnuty Chebyshev (memoir 1850, published 1852): 0.92129…·x < θ(x) < 1.1056…·x via the T(x)/S(x) identities — the main route. The elementary constants log 2 / log 4 formalised in Mathlib come from primorial/lcm arguments (θ(x) ≤ (log 4)·x is Erdős 1932) and are weaker than Chebyshev's 1852 constants; both are recorded, and Mathlib's constants are never presented as Chebyshev's.  |  date: 1850 (memoir); 1852 (published)
    proofs: MN-PRF-000070 (main), MN-PRF-000071 (independent_route)
MN-THM-000040  Bertrand's Postulate  [PROVED]  level 3  number theory
    author: Conjectured by Joseph Bertrand (1845, verified to 3·10⁶). First proved by Chebyshev (1852) from the θ(x) bounds of MN-THM-000039 — the main route, and the reason this record depends_on Chebyshev Bounds. Erdős (1932) gave the elementary central-binomial proof Mathlib formalises — the independent route; its primorial step (primorial_le_four_pow) is the θ-bound in integer form, so the dependency is traced in Mathlib's own proof.  |  date: 1845 (Bertrand, conjectured); 1852 (Chebyshev, proved); 1932 (Erdős)
    proofs: MN-PRF-000072 (main), MN-PRF-000073 (independent_route)
MN-THM-000041  The Prime Number Theorem  [PROVED]  level 4  number theory
    author: Conjectured by Legendre (1797/98) and Gauss (1792/93); proved by Hadamard and de la Vallée Poussin, independently, 1896 — the main route. Erdős and Selberg's elementary proof (1949) is the independent route. Mathlib's formalisation follows the analytic route in Wiener–Ikehara Tauberian form.  |  date: 1792/93 (Gauss, conjectured); 1896 (Hadamard; de la Vallée Poussin, proved); 1949 (Erdős–Selberg)
    proofs: MN-PRF-000074 (main), MN-PRF-000075 (independent_route)
MN-THM-000042  Dirichlet's Theorem on Primes in Arithmetic Progressions  [PROVED]  level 4  number theory
    author: Proved by Dirichlet, 1837 — the main route (characters + L(1, χ) ≠ 0). Conjectured by Legendre in general form; Euler had the a = 1 case in 1775. Selberg's elementary proof (1949) is the independent route. Mathlib formalises Dirichlet's route; the PNT-in-AP strengthening is recorded as MN-FML-000058.  |  date: 1775 (Euler, a = 1 case); 1837 (Dirichlet, proved); 1949 (Selberg, elementary)
    proofs: MN-PRF-000076 (main), MN-PRF-000077 (independent_route)
MN-THM-000043  Law of Quadratic Reciprocity  [PROVED]  level 3  number theory
    author: Conjectured by Euler and Legendre; first proved by Gauss (Disquisitiones Arithmeticae, 1801).  |  date: 1801 (Gauss, first proof)
    proofs: MN-PRF-000078 (main)
MN-THM-000044  Sum of Two Squares Theorem  [PROVED]  level 3  number theory
    author: Girard observed the general form in 1625; Fermat's letter of 25 December 1640 stated the prime form; Euler announced the first proof in 1747/1749 (published 1752–1755).  |  date: 1640 (Fermat, stated); 1749 (Euler, proved)
    proofs: MN-PRF-000079 (main)
MN-THM-000045  Lagrange's Four-Square Theorem  [PROVED]  level 3  number theory
    author: Stated by Claude Gaspard Bachet in 1621; proved by Lagrange in 1770 using Euler's results.  |  date: 1621 (Bachet, stated); 1770 (Lagrange, proved)
    proofs: MN-PRF-000080 (main)
MN-THM-000046  Fermat's Last Theorem for n = 4  [PROVED]  level 3  number theory
    author: Fermat, c.1640s; published posthumously in the 1670 Arithmetica. Distinct from the general theorem of Wiles (MN-THM-000033).  |  date: c.1640s (Fermat); 1670 (published)
    proofs: MN-PRF-000081 (main)
MN-THM-000047  Taylor's Theorem (Lagrange Remainder)  [PROVED]  level 3  analysis
    author: Taylor 1715 (Gregory had an earlier version, 1671); the remainder form is named for Lagrange.  |  date: 1715 (Taylor)
    proofs: MN-PRF-000082 (main)
MN-THM-000048  Exponential Limit: eᵗ = lim (1 + t/n)ⁿ  [PROVED]  level 2  analysis
    author: Bernoulli studied (1 + 1/n)ⁿ in 1683; Euler unified the limit with the series in the Introductio (1748).  |  date: 1683 (Bernoulli); 1748 (Euler)
    proofs: MN-PRF-000083 (main)
MN-THM-000049  Heine–Cantor Theorem  [PROVED]  level 3  analysis
    author: Heine 1872 (from Dirichlet's 1862 lectures, published 1904); named jointly with Cantor for the compact/metric form.  |  date: 1872 (Heine)
    proofs: MN-PRF-000084 (main)
MN-THM-000050  Banach Fixed-Point Theorem  [PROVED]  level 4  analysis
    author: Banach, 1922, Fundamenta Mathematicae.  |  date: 1922 (Banach)
    proofs: MN-PRF-000085 (main)
MN-THM-000051  The Weil Conjectures (Deligne's theorem)  [PROVED]  level 4  number theory
    author: Conjectured by André Weil (1949, 'Numbers of solutions of equations in finite fields'). Rationality: Bernard Dwork (1960). Functional equation: Alexander Grothendieck (1965, with Artin and Verdier, after Dwork). Riemann hypothesis: Pierre Deligne (1974, Weil I; Weil II 1980, proof route via Laumon 1987 / Katz). Formal statement: Junyan Xu (LeanEval problem, PR 500, 2026). Formal proof: Bin Dong, Nailin Guan, Jiedong Jiang, Ruochuan Liu, Christian Merten, Xiangyu Pan, Tingxiao Shi, Bin Wu, Edison Xie and Wei Yang (README's 10 human authors; formalization.yaml lists 9 minus Edison Xie), with Claude Code agents (Claude Opus 5.5 and earlier, Anthropic), human-orchestrated; submitted to LeanEval by @littlebin530; accepted 10 Nov 2026. AxiomMath/Weil is a claimed-unverified second formalisation (not LeanEval-accepted) and is not counted in this record's certification.  |  date: 1974
    proofs: MN-PRF-000086 (main)
MN-THM-000052  Lagrange's Theorem (Group Theory)  [PROVED]  level 2  algebra
    author: Lagrange 1771 proved a permutation special case; the general form came via Gauss (1801), Cauchy (1844) and Jordan (1861). Lagrange did not prove the general statement.  |  date: 1771 (Lagrange, special case); 1861 (Jordan, general form)
    proofs: MN-PRF-000087 (main)
MN-THM-000053  Fundamental Theorem of Algebra  [PROVED]  level 3  algebra
    author: Gauss 1799 (first accepted proof; topological gap filled by Ostrowski 1920); Argand 1806 (first rigorous proof).  |  date: 1799 (Gauss); 1806 (Argand)
    proofs: MN-PRF-000088 (main)
MN-THM-000054  Cayley–Hamilton Theorem  [PROVED]  level 3  algebra
    author: Hamilton 1853 (special case), Cayley 1858 (statement, small cases), Frobenius 1878 (first general proof).  |  date: 1853 (Hamilton); 1858 (Cayley); 1878 (Frobenius)
    proofs: MN-PRF-000089 (main)
MN-THM-000055  Rank–Nullity Theorem  [PROVED]  level 2  algebra
    author: Standard textbook theorem; neither opened source credits a single discoverer, so none is credited here.  |  date: standard textbook theorem
    proofs: MN-PRF-000090 (main)
MN-THM-000056  Schröder–Bernstein Theorem  [PROVED]  level 2  set theory
    author: Cantor 1887 (stated), Dedekind 1887 (first proof, unpublished), Bernstein 1898 (first published proof). Schröder's 1898 proof was flawed — not credited with a correct proof.  |  date: 1887 (Cantor, Dedekind); 1898 (Bernstein)
    proofs: MN-PRF-000091 (main)
MN-THM-000057  Thales' Theorem  [PROVED]  level 1  geometry
    author: Traditional attribution to Thales (early 6th century BC; no writing survives); earliest surviving proof Euclid, Elements III.31 (c. 300 BC).  |  date: traditional (Thales); c. 300 BC (Euclid III.31)
    proofs: MN-PRF-000092 (main)
MN-THM-000058  Bernoulli's Inequality  [PROVED]  level 2  algebra
    author: Sluse, Mesolabum (1668), has priority (Hofmann); Jacob Bernoulli, Positiones Arithmeticae de Seriebus Infinitis (Basel, 1689).  |  date: 1668 (Sluse); 1689 (Bernoulli)
    proofs: MN-PRF-000093 (main)
MN-THM-000059  British Flag Theorem  [PROVED]  level 1  geometry
    author: Classical result (Lardner 1848 lists it among results inferred from Euclid Book II); no discoverer credited; name from the Union Flag figure. Mathlib file is recent (© 2026 Daniel Liao at the pin) — no antiquity claim for the formalisation.  |  date: classical; Lardner 1848
    proofs: MN-PRF-000094 (main)
MN-THM-000060  Ceva's Theorem  [PROVED]  level 2  geometry
    author: Proved much earlier by Yusuf al-Mu'taman ibn Hud, 11th-century king of Zaragoza (rediscovered 1985); Giovanni Ceva, De lineis rectis (1678). Card history carries ibn Hud priority.  |  date: 11th century (ibn Hud); 1678 (Ceva)
    proofs: MN-PRF-000095 (main)
MN-THM-000061  Euler's Criterion  [PROVED]  level 3  number theory
    author: Euler, 1748.  |  date: 1748 (Euler)
    proofs: MN-PRF-000096 (main)
MN-THM-000062  Heron's Formula  [PROVED]  level 2  geometry
    author: Credited to Heron (fl. 60 AD), proof in Metrica, probably known earlier (Archimedes per Heath/al-Biruni tradition); Qin Jiushao independent equivalent 1247. Never 'Heron invented it from nothing'. Mathlib file recent (© 2026 Weiyi Wang, Matt Kempster at the pin).  |  date: c. 60 AD (Heron); 1247 (Qin Jiushao)
    proofs: MN-PRF-000097 (main)
MN-THM-000063  Ptolemy's Theorem  [PROVED]  level 2  geometry
    author: Ptolemy (c. 100–178), Almagest Book I ch. 10–11, chord table radius 60. Freek Wiedijk No. 95 (Mathlib file header).  |  date: 2nd century AD (Ptolemy, Almagest I)
    proofs: MN-PRF-000098 (main)
MN-THM-000064  Jensen's Inequality (finite weighted, convex)  [PROVED]  level 2  analysis
    author: Johan Jensen, 1906. Scoped to the exact Lean declaration ConvexOn.map_sum_le; where the classical theorem is broader, the record says so.  |  date: 1906
    proofs: MN-PRF-000099 (main)
MN-THM-000065  Hölder's Inequality (finite sums, real)  [PROVED]  level 3  analysis
    author: Otto Hölder, Leonard James Rogers, 1888 (Rogers) / 1889 (Hölder). Scoped to the exact Lean declaration Real.inner_le_Lp_mul_Lq; where the classical theorem is broader, the record says so.  |  date: 1888 (Rogers) / 1889 (Hölder)
    proofs: MN-PRF-000100 (main)
MN-THM-000066  Minkowski Inequality (finite ℓ^p sums, p ≥ 1)  [PROVED]  level 3  analysis
    author: Hermann Minkowski, 1896. Scoped to the exact Lean declaration Real.Lp_add_le; where the classical theorem is broader, the record says so.  |  date: 1896
    proofs: MN-PRF-000101 (main)
MN-THM-000067  Bessel's Inequality (finite orthonormal family)  [PROVED]  level 3  analysis
    author: Friedrich Bessel, 1828 (special case). Scoped to the exact Lean declaration Orthonormal.sum_inner_products_le; where the classical theorem is broader, the record says so.  |  date: 1828 (special case)
    proofs: MN-PRF-000102 (main)
MN-THM-000068  Spectral Theorem for Hermitian Matrices (unitary diagonalisation)  [PROVED]  level 4  algebra
    author: Charles Hermite, 1855 (real eigenvalues); finite-dimensional diagonalisation classical thereafter. Scoped to the exact Lean declaration Matrix.IsHermitian.spectral_theorem; where the classical theorem is broader, the record says so.  |  date: 1855 (real eigenvalues); finite-dimensional diagonalisation classical thereafter
    proofs: MN-PRF-000103 (main)
MN-THM-000069  Hall's Marriage Theorem (distinct representatives)  [PROVED]  level 3  combinatorics
    author: Philip Hall, 1935. Scoped to the exact Lean declaration Finset.all_card_le_biUnion_card_iff_exists_injective; where the classical theorem is broader, the record says so.  |  date: 1935
    proofs: MN-PRF-000104 (main)
MN-THM-000070  Inclusion–Exclusion Principle (finite union cardinality)  [PROVED]  level 2  combinatorics
    author: Abraham de Moivre, Daniel da Silva, James Joseph Sylvester, 1718 (de Moivre attribution); 1854 (da Silva); 1883 (Sylvester). Scoped to the exact Lean declaration Finset.inclusion_exclusion_card_biUnion; where the classical theorem is broader, the record says so.  |  date: 1718 (de Moivre attribution); 1854 (da Silva); 1883 (Sylvester)
    proofs: MN-PRF-000105 (main)
MN-THM-000071  Möbius Inversion (divisor sums)  [PROVED]  level 3  number theory
    author: August Ferdinand Möbius, 1832. Scoped to the exact Lean declaration ArithmeticFunction.sum_eq_iff_sum_mul_moebius_eq; where the classical theorem is broader, the record says so.  |  date: 1832
    proofs: MN-PRF-000106 (main)
MN-THM-000072  Handshaking Lemma (degree sum of a finite graph)  [PROVED]  level 1  combinatorics
    author: Leonhard Euler, 1736. Scoped to the exact Lean declaration SimpleGraph.sum_degrees_eq_twice_card_edges; where the classical theorem is broader, the record says so.  |  date: 1736
    proofs: MN-PRF-000107 (main)
MN-THM-000073  Young's Inequality for Products  [PROVED]  level 2  analysis
    author: William Henry Young, 1912. Scoped to the exact Lean declaration Real.young_inequality_of_nonneg; where the classical theorem is broader, the record says so.  |  date: 1912
    proofs: MN-PRF-000108 (main)
MN-THM-000074  Law of Cosines (Euclidean triangle)  [PROVED]  level 1  geometry
    author: Euclid, Jamshīd al-Kāshī, c. 300 BC (Euclid, Elements Book II, geometric form); modern form 15th century (al-Kāshī). Scoped to the exact Lean declaration EuclideanGeometry.law_cos; where the classical theorem is broader, the record says so.  |  date: c. 300 BC (Euclid, Elements Book II, geometric form); modern form 15th century (al-Kāshī)
    proofs: MN-PRF-000109 (main)
MN-THM-000075  Gauss's Lemma (product of primitive polynomials)  [PROVED]  level 3  algebra
    author: Carl Friedrich Gauss, 1801 (Disquisitiones Arithmeticae, Article 42). Scoped to the exact Lean declaration Polynomial.IsPrimitive.mul; where the classical theorem is broader, the record says so.  |  date: 1801 (Disquisitiones Arithmeticae, Article 42)
    proofs: MN-PRF-000110 (main)
MN-THM-000076  Determinant Multiplicativity: det(M × N) = det M × det N  [PROVED]  level 2  algebra
    author: Augustin-Louis Cauchy, Jacques Philippe Marie Binet, 1812. Scoped to the exact Lean declaration Matrix.det_mul; where the classical theorem is broader, the record says so.  |  date: 1812
    proofs: MN-PRF-000111 (main)
MN-THM-000077  De Moivre's Theorem (natural power, complex angle)  [PROVED]  level 2  analysis
    author: Abraham de Moivre, 1707 (formula); compact form via Euler 1748. Scoped to the exact Lean declaration Complex.cos_add_sin_mul_I_pow; where the classical theorem is broader, the record says so.  |  date: 1707 (formula); compact form via Euler 1748
    proofs: MN-PRF-000112 (main)
MN-THM-000078  Bayes' Theorem (conditional probability, finite measure)  [PROVED]  level 2  analysis
    author: Thomas Bayes, Pierre-Simon Laplace, 1763 (Bayes, posthumous); Laplace independently thereafter. Scoped to the exact Lean declaration ProbabilityTheory.cond_eq_inv_mul_cond_mul; where the classical theorem is broader, the record says so.  |  date: 1763 (Bayes, posthumous); Laplace independently thereafter
    proofs: MN-PRF-000113 (main)
MN-THM-000079  Markov's Inequality (nonnegative integrable, measure form)  [PROVED]  level 2  analysis
    author: Andrey Markov, 1884 (in Markov's thesis work; after Chebyshev). Scoped to the exact Lean declaration MeasureTheory.mul_meas_ge_le_integral_of_nonneg; where the classical theorem is broader, the record says so.  |  date: 1884 (in Markov's thesis work; after Chebyshev)
    proofs: MN-PRF-000114 (main)
MN-THM-000080  Chebyshev's Inequality (variance bound)  [PROVED]  level 3  analysis
    author: Irénée-Jules Bienaymé, Pafnuty Chebyshev, Andrey Markov, 1853 (Bienaymé); 1867 (Chebyshev); 1884 (Markov's proof). Scoped to the exact Lean declaration ProbabilityTheory.meas_ge_le_variance_div_sq; where the classical theorem is broader, the record says so.  |  date: 1853 (Bienaymé); 1867 (Chebyshev); 1884 (Markov's proof)
    proofs: MN-PRF-000115 (main)
MN-THM-000081  Liouville's Theorem (bounded differentiable, complex)  [PROVED]  level 4  analysis
    author: Joseph Liouville, Augustin-Louis Cauchy, 1844 (first proved by Cauchy; named for Liouville). Scoped to the exact Lean declaration Differentiable.apply_eq_apply_of_bounded; where the classical theorem is broader, the record says so.  |  date: 1844 (first proved by Cauchy; named for Liouville)
    proofs: MN-PRF-000116 (main)
MN-THM-000082  Eisenstein's Criterion (prime ideal, primitive polynomial)  [PROVED]  level 3  algebra
    author: Theodor Schönemann, Gotthold Eisenstein, 1846 (Schönemann, first); 1847 (Eisenstein). Scoped to the exact Lean declaration Polynomial.irreducible_of_eisenstein_criterion; where the classical theorem is broader, the record says so.  |  date: 1846 (Schönemann, first); 1847 (Eisenstein)
    proofs: MN-PRF-000117 (main)
MN-THM-000083  Vieta's Formulas (coefficients and roots, full root count)  [PROVED]  level 2  algebra
    author: François Viète, Albert Girard, 1591 (Viète, positive roots); 1629 (Girard, general form). Scoped to the exact Lean declaration Polynomial.coeff_eq_esymm_roots_of_card; where the classical theorem is broader, the record says so.  |  date: 1591 (Viète, positive roots); 1629 (Girard, general form)
    proofs: MN-PRF-000118 (main)
MN-THM-000084  Orbit–Stabilizer Theorem (finite group action)  [PROVED]  level 3  algebra
    author: Classical group theory, 19th century (classical group-action theory). Scoped to the exact Lean declaration MulAction.card_orbit_mul_card_stabilizer_eq_card_group; where the classical theorem is broader, the record says so.  |  date: 19th century (classical group-action theory)
    proofs: MN-PRF-000119 (main)
MN-THM-000085  Burnside's Lemma (orbit counting, sum form)  [PROVED]  level 3  combinatorics
    author: Augustin-Louis Cauchy, Georg Frobenius, William Burnside, 1845 (Cauchy); 1887 (Frobenius); 1897 (Burnside). Scoped to the exact Lean declaration MulAction.sum_card_fixedBy_eq_card_orbits_mul_card_group; where the classical theorem is broader, the record says so.  |  date: 1845 (Cauchy); 1887 (Frobenius); 1897 (Burnside)
    proofs: MN-PRF-000120 (main)
MN-THM-000086  Sylow's First Theorem (existence of p-subgroups)  [PROVED]  level 4  algebra
    author: Peter Ludwig Sylow, 1872 (Mathematische Annalen). Scoped to the exact Lean declaration Sylow.exists_subgroup_card_pow_prime; where the classical theorem is broader, the record says so.  |  date: 1872 (Mathematische Annalen)
    proofs: MN-PRF-000121 (main)
MN-THM-000087  Abel Summation (summation by parts, finite range)  [PROVED]  level 2  algebra
    author: Niels Henrik Abel, 1826. Scoped to the exact Lean declaration Finset.sum_range_by_parts; where the classical theorem is broader, the record says so.  |  date: 1826
    proofs: MN-PRF-000122 (main)

DEPENDENCY EDGES (with sources)
--------------------------------
MN-DEP-000001  [theorem→concept]  MN-THM-000001 (Infinitude of Primes) --depends_on--> c-prime (c-prime)
    confidence: traced  |  source: MN-SRC-000001 — Euclid, Elements, Book IX, Proposition 20
MN-DEP-000002  [theorem→concept]  MN-THM-000001 (Infinitude of Primes) --uses_definition--> c-div (c-div)
    confidence: traced  |  source: MN-SRC-000001 — Euclid, Elements, Book IX, Proposition 20
MN-DEP-000003  [theorem→concept]  MN-THM-000002 (Irrationality of √2) --uses_definition--> c-div (c-div)
    confidence: traced  |  source: MN-SRC-000004 — Aristotle, Prior Analytics, Book I, chapter 23 (41a26-27)
MN-DEP-000004  [theorem→concept]  MN-THM-000002 (Irrationality of √2) --proves_using--> c-contra (c-contra)
    confidence: traced  |  source: MN-SRC-000004 — Aristotle, Prior Analytics, Book I, chapter 23 (41a26-27)
MN-DEP-000005  [theorem→concept]  MN-THM-000001 (Infinitude of Primes) --proves_using--> c-contra (c-contra)
    confidence: inferred_from_source  |  source: MN-SRC-000010 — ProofWiki — Euclid, The Elements, Book IX
MN-DEP-000006  [theorem→concept]  MN-THM-000003 (Sum of the First n Numbers, by Induction) --proves_using--> c-induct (c-induct)
    confidence: traced  |  source: MN-SRC-000009 — The Sum of the First n Positive Integers (University of Texas at Austin course text)
MN-DEP-000007  [theorem→concept]  MN-THM-000004 (Pythagorean Theorem) --depends_on--> c-right (c-right)
    confidence: traced  |  source: MN-SRC-000002 — Euclid, Elements, Book I, Proposition 47
MN-DEP-000008  [THEOREM→THEOREM]  MN-THM-000002 (Irrationality of √2) --depends_on--> MN-THM-000004 (Pythagorean Theorem)
    confidence: traced  |  source: MN-SRC-000012 — Corry — footnote on Aristotle on incommensurability (Heath's I.47 justification)
MN-DEP-000009  [theorem→concept]  MN-THM-000005 (Fundamental Theorem of Arithmetic) --depends_on--> c-prime (c-prime)
    confidence: traced  |  source: MN-SRC-000016 — Gauss, Disquisitiones Arithmeticae, §16
MN-DEP-000010  [theorem→concept]  MN-THM-000005 (Fundamental Theorem of Arithmetic) --uses_definition--> c-div (c-div)
    confidence: traced  |  source: MN-SRC-000016 — Gauss, Disquisitiones Arithmeticae, §16
MN-DEP-000011  [THEOREM→THEOREM]  MN-THM-000002 (Irrationality of √2) --depends_on--> MN-THM-000005 (Fundamental Theorem of Arithmetic)
    confidence: traced  |  source: MN-SRC-000005 — Euclid, Elements, Book X, Appendix 27 (formerly Proposition 117) — later interpolation
MN-DEP-000012  [THEOREM→THEOREM]  MN-THM-000005 (Fundamental Theorem of Arithmetic) --depends_on--> MN-THM-000006 (Euclid's Lemma)
    confidence: traced  |  source: MN-SRC-000017 — Euclid, Elements, Book VII, Proposition 30 (Euclid's lemma)
MN-DEP-000013  [THEOREM→THEOREM]  MN-THM-000006 (Euclid's Lemma) --proves_using--> MN-THM-000007 (Bézout's Identity)
    confidence: traced  |  source: MN-SRC-000021 — ProofWiki — Bézout's Identity
MN-DEP-000014  [theorem→concept]  MN-THM-000007 (Bézout's Identity) --uses_definition--> c-div (c-div)
    confidence: traced  |  source: MN-SRC-000022 — University of Southampton MATH1001 Introduction to Number Theory — Theorem 3.16 Bézout's Identity
MN-DEP-000015  [THEOREM→THEOREM]  MN-THM-000008 (Fermat's Little Theorem) --proves_using--> MN-THM-000006 (Euclid's Lemma)
    confidence: traced  |  source: MN-SRC-000026 — Keith Conrad (University of Connecticut) — Fermat's Little Theorem
MN-DEP-000016  [theorem→concept]  MN-THM-000008 (Fermat's Little Theorem) --depends_on--> c-prime (c-prime)
    confidence: traced  |  source: MN-SRC-000025 — Wikipedia — Fermat's little theorem
MN-DEP-000017  [theorem→concept]  MN-THM-000008 (Fermat's Little Theorem) --uses_definition--> c-div (c-div)
    confidence: traced  |  source: MN-SRC-000026 — Keith Conrad (University of Connecticut) — Fermat's Little Theorem
MN-DEP-000018  [theorem→concept]  MN-THM-000009 (Sum of Angles of a Triangle) --uses_definition--> c-right (c-right)
    confidence: traced  |  source: MN-SRC-000027 — Euclid, Elements, Book I, Proposition 32
MN-DEP-000019  [theorem→concept]  MN-THM-000010 (Sum of a Geometric Series) --proves_using--> c-induct (c-induct)
    confidence: traced  |  source: MN-SRC-000030 — Strang & Herman, Calculus Volume 2 (OpenStax), §5.2 Infinite Series
MN-DEP-000020  [theorem→concept]  MN-THM-000011 (Pigeonhole Principle) --proves_using--> c-contra (c-contra)
    confidence: traced  |  source: MN-SRC-000032 — Ilioaea, Logical Thinking through Discrete Mathematics, §6.3 The Pigeonhole Principle (University of Louisiana Pressbooks)
MN-DEP-000021  [theorem→concept]  MN-THM-000012 (Binomial Theorem) --proves_using--> c-induct (c-induct)
    confidence: traced  |  source: MN-SRC-000034 — Wikipedia — Binomial theorem
MN-DEP-000022  [theorem→concept]  MN-THM-000013 (Cantor's Theorem) --proves_using--> c-contra (c-contra)
    confidence: traced  |  source: MN-SRC-000036 — Cantor (1891), Ueber eine elementare Frage der Mannigfaltigkeitslehre, Jahresbericht der Deutschen Mathematiker-Vereinigung 1, 75–78
MN-DEP-000023  [theorem→concept]  MN-THM-000014 (Divergence of the Harmonic Series) --proves_using--> c-induct (c-induct)
    confidence: inferred_from_source  |  source: MN-SRC-000038 — Wikipedia — Harmonic series (mathematics)
MN-DEP-000024  [theorem→concept]  MN-THM-000016 (Intermediate Value Theorem) --depends_on--> c-cont (c-cont)
    confidence: traced  |  source: MN-SRC-000043 — Wikipedia — Intermediate value theorem
MN-DEP-000025  [theorem→concept]  MN-THM-000015 (AM–GM Inequality) --proves_using--> c-induct (c-induct)
    confidence: traced  |  source: MN-SRC-000042 — Brilliant Math & Science Wiki — Arithmetic Mean - Geometric Mean
MN-DEP-000026  [theorem→concept]  MN-THM-000017 (Wilson's Theorem) --depends_on--> c-prime (c-prime)
    confidence: traced  |  source: MN-SRC-000047 — Wikipedia — Wilson's theorem
MN-DEP-000027  [theorem→concept]  MN-THM-000017 (Wilson's Theorem) --uses_definition--> c-div (c-div)
    confidence: traced  |  source: MN-SRC-000047 — Wikipedia — Wilson's theorem
MN-DEP-000028  [THEOREM→THEOREM]  MN-THM-000017 (Wilson's Theorem) --proves_using--> MN-THM-000007 (Bézout's Identity)
    confidence: traced  |  source: MN-SRC-000048 — Poritz, Yet Another Introductory Number Theory Textbook — §3.2 Wilson's Theorem (LibreTexts)
MN-DEP-000029  [THEOREM→THEOREM]  MN-THM-000017 (Wilson's Theorem) --proves_using--> MN-THM-000006 (Euclid's Lemma)
    confidence: traced  |  source: MN-SRC-000047 — Wikipedia — Wilson's theorem
MN-DEP-000030  [THEOREM→THEOREM]  MN-THM-000018 (Chinese Remainder Theorem) --proves_using--> MN-THM-000007 (Bézout's Identity)
    confidence: traced  |  source: MN-SRC-000049 — Wikipedia — Chinese remainder theorem
MN-DEP-000031  [THEOREM→THEOREM]  MN-THM-000018 (Chinese Remainder Theorem) --proves_using--> MN-THM-000006 (Euclid's Lemma)
    confidence: traced  |  source: MN-SRC-000050 — Brilliant — Chinese Remainder Theorem
MN-DEP-000032  [theorem→concept]  MN-THM-000018 (Chinese Remainder Theorem) --uses_definition--> c-div (c-div)
    confidence: traced  |  source: MN-SRC-000049 — Wikipedia — Chinese remainder theorem
MN-DEP-000033  [THEOREM→THEOREM]  MN-THM-000019 (Euler's Totient Theorem) --generalises--> MN-THM-000008 (Fermat's Little Theorem)
    confidence: traced  |  source: MN-SRC-000051 — Wikipedia — Euler's theorem
MN-DEP-000034  [THEOREM→THEOREM]  MN-THM-000019 (Euler's Totient Theorem) --proves_using--> MN-THM-000007 (Bézout's Identity)
    confidence: traced  |  source: MN-SRC-000051 — Wikipedia — Euler's theorem
MN-DEP-000035  [theorem→concept]  MN-THM-000019 (Euler's Totient Theorem) --uses_definition--> c-div (c-div)
    confidence: traced  |  source: MN-SRC-000052 — Conrad, Euler's theorem (UConn course notes)
MN-DEP-000036  [THEOREM→THEOREM]  MN-THM-000020 (Rational Root Theorem) --proves_using--> MN-THM-000006 (Euclid's Lemma)
    confidence: traced  |  source: MN-SRC-000053 — Wikipedia — Rational root theorem
MN-DEP-000037  [theorem→concept]  MN-THM-000020 (Rational Root Theorem) --uses_definition--> c-div (c-div)
    confidence: traced  |  source: MN-SRC-000053 — Wikipedia — Rational root theorem
MN-DEP-000038  [theorem→concept]  MN-THM-000021 (Cauchy–Schwarz Inequality) --depends_on--> c-inner (c-inner)
    confidence: traced  |  source: MN-SRC-000057 — Baraniuk et al., Signals and Systems §15.6 Cauchy–Schwarz Inequality (LibreTexts, Rice University)
MN-DEP-000039  [theorem→concept]  MN-THM-000022 (Well-Ordering Principle) --proves_using--> c-induct (c-induct)
    confidence: traced  |  source: MN-SRC-000060 — Brilliant — The Well-ordering Principle
MN-DEP-000040  [theorem→concept]  MN-THM-000022 (Well-Ordering Principle) --proves_using--> c-contra (c-contra)
    confidence: traced  |  source: MN-SRC-000060 — Brilliant — The Well-ordering Principle
MN-DEP-000041  [THEOREM→THEOREM]  MN-THM-000023 (Division Algorithm) --proves_using--> MN-THM-000022 (Well-Ordering Principle)
    confidence: traced  |  source: MN-SRC-000061 — Wikipedia — Euclidean division
MN-DEP-000042  [theorem→concept]  MN-THM-000023 (Division Algorithm) --uses_definition--> c-div (c-div)
    confidence: traced  |  source: MN-SRC-000061 — Wikipedia — Euclidean division
MN-DEP-000043  [theorem→concept]  MN-THM-000023 (Division Algorithm) --proves_using--> c-induct (c-induct)
    confidence: traced  |  source: MN-SRC-000062 — Lutz, Number Theory Notes (University of Oklahoma) — The Division Algorithm & Euclidean Algorithm
MN-DEP-000044  [theorem→concept]  MN-THM-000024 (Completeness of the Real Numbers) --depends_on--> c-cont (c-cont)
    confidence: traced  |  source: MN-SRC-000064 — Dumas & McCarthy, Transition to Higher Mathematics — §8.5 The Least Upper Bound Property (LibreTexts)
MN-DEP-000045  [THEOREM→THEOREM]  MN-THM-000025 (Archimedean Property) --proves_using--> MN-THM-000024 (Completeness of the Real Numbers)
    confidence: traced  |  source: MN-SRC-000066 — Zakon, Mathematical Analysis — §2.5 Some Consequences of the Completeness Axiom (LibreTexts)
MN-DEP-000046  [theorem→concept]  MN-THM-000025 (Archimedean Property) --proves_using--> c-contra (c-contra)
    confidence: traced  |  source: MN-SRC-000066 — Zakon, Mathematical Analysis — §2.5 Some Consequences of the Completeness Axiom (LibreTexts)
MN-DEP-000047  [THEOREM→THEOREM]  MN-THM-000026 (Bolzano–Weierstrass Theorem) --proves_using--> MN-THM-000024 (Completeness of the Real Numbers)
    confidence: traced  |  source: MN-SRC-000068 — Boman & Rogers, Real Analysis — §7.3 The Bolzano-Weierstrass Theorem (LibreTexts)
MN-DEP-000048  [THEOREM→THEOREM]  MN-THM-000026 (Bolzano–Weierstrass Theorem) --proves_using--> MN-THM-000025 (Archimedean Property)
    confidence: traced  |  source: MN-SRC-000068 — Boman & Rogers, Real Analysis — §7.3 The Bolzano-Weierstrass Theorem (LibreTexts)
MN-DEP-000049  [theorem→concept]  MN-THM-000026 (Bolzano–Weierstrass Theorem) --depends_on--> c-cont (c-cont)
    confidence: traced  |  source: MN-SRC-000067 — Wikipedia — Bolzano–Weierstrass theorem
MN-DEP-000050  [THEOREM→THEOREM]  MN-THM-000007 (Bézout's Identity) --proves_using--> MN-THM-000023 (Division Algorithm)
    confidence: traced  |  source: MN-SRC-000062 — Lutz, Number Theory Notes (University of Oklahoma) — The Division Algorithm & Euclidean Algorithm
MN-DEP-000051  [THEOREM→THEOREM]  MN-THM-000016 (Intermediate Value Theorem) --proves_using--> MN-THM-000024 (Completeness of the Real Numbers)
    confidence: traced  |  source: MN-SRC-000063 — Wikipedia — Least-upper-bound property
MN-DEP-000052  [THEOREM→THEOREM]  MN-THM-000016 (Intermediate Value Theorem) --proves_using--> MN-THM-000025 (Archimedean Property)
    confidence: traced  |  source: MN-SRC-000044 — UCLA MATH 131BH notes, Chapter 26 — Intermediate Value Theorem and Connectedness
MN-DEP-000053  [THEOREM→THEOREM]  MN-THM-000027 (Irrationality of √p for Prime p) --proves_using--> MN-THM-000005 (Fundamental Theorem of Arithmetic)
    confidence: traced  |  source: MN-SRC-000069 — ChiliMath — Proof: The Square Root of a Prime Number is Irrational
MN-DEP-000054  [THEOREM→THEOREM]  MN-THM-000027 (Irrationality of √p for Prime p) --generalises--> MN-THM-000002 (Irrationality of √2)
    confidence: traced  |  source: MN-SRC-000069 — ChiliMath — Proof: The Square Root of a Prime Number is Irrational
MN-DEP-000055  [THEOREM→THEOREM]  MN-THM-000027 (Irrationality of √p for Prime p) --proves_using--> MN-THM-000006 (Euclid's Lemma)
    confidence: traced  |  source: MN-SRC-000079 — Mizar Mathematical Library — IRRAT_1 (Square roots of primes are irrational)
MN-DEP-000056  [THEOREM→THEOREM]  MN-THM-000027 (Irrationality of √p for Prime p) --proves_using--> MN-THM-000022 (Well-Ordering Principle)
    confidence: traced  |  source: MN-SRC-000079 — Mizar Mathematical Library — IRRAT_1 (Square roots of primes are irrational)
MN-DEP-000057  [theorem→concept]  MN-THM-000027 (Irrationality of √p for Prime p) --depends_on--> c-prime (c-prime)
    confidence: traced  |  source: MN-SRC-000069 — ChiliMath — Proof: The Square Root of a Prime Number is Irrational
MN-DEP-000058  [theorem→concept]  MN-THM-000027 (Irrationality of √p for Prime p) --uses_definition--> c-div (c-div)
    confidence: traced  |  source: MN-SRC-000070 — Khan Academy — Proof: square roots of prime numbers are irrational
MN-DEP-000059  [theorem→concept]  MN-THM-000027 (Irrationality of √p for Prime p) --proves_using--> c-contra (c-contra)
    confidence: traced  |  source: MN-SRC-000069 — ChiliMath — Proof: The Square Root of a Prime Number is Irrational
MN-DEP-000060  [THEOREM→THEOREM]  MN-THM-000028 (Rolle's Theorem) --proves_using--> MN-THM-000031 (Extreme Value Theorem)
    confidence: traced  |  source: MN-SRC-000072 — Strang & Herman, Calculus Volume 1 (OpenStax), §4.4 The Mean Value Theorem
MN-DEP-000061  [THEOREM→THEOREM]  MN-THM-000028 (Rolle's Theorem) --proves_using--> MN-THM-000026 (Bolzano–Weierstrass Theorem)
    confidence: traced  |  source: MN-SRC-000076 — Wikipedia — Extreme value theorem
MN-DEP-000062  [THEOREM→THEOREM]  MN-THM-000028 (Rolle's Theorem) --proves_using--> MN-THM-000024 (Completeness of the Real Numbers)
    confidence: traced  |  source: MN-SRC-000076 — Wikipedia — Extreme value theorem
MN-DEP-000063  [theorem→concept]  MN-THM-000028 (Rolle's Theorem) --depends_on--> c-cont (c-cont)
    confidence: traced  |  source: MN-SRC-000072 — Strang & Herman, Calculus Volume 1 (OpenStax), §4.4 The Mean Value Theorem
MN-DEP-000064  [THEOREM→THEOREM]  MN-THM-000029 (Mean Value Theorem) --proves_using--> MN-THM-000028 (Rolle's Theorem)
    confidence: traced  |  source: MN-SRC-000073 — Wikipedia — Mean value theorem
MN-DEP-000065  [THEOREM→THEOREM]  MN-THM-000029 (Mean Value Theorem) --proves_using--> MN-THM-000031 (Extreme Value Theorem)
    confidence: traced  |  source: MN-SRC-000072 — Strang & Herman, Calculus Volume 1 (OpenStax), §4.4 The Mean Value Theorem
MN-DEP-000066  [theorem→concept]  MN-THM-000029 (Mean Value Theorem) --depends_on--> c-cont (c-cont)
    confidence: traced  |  source: MN-SRC-000072 — Strang & Herman, Calculus Volume 1 (OpenStax), §4.4 The Mean Value Theorem
MN-DEP-000067  [THEOREM→THEOREM]  MN-THM-000030 (Squeeze Theorem) --proves_using--> MN-THM-000024 (Completeness of the Real Numbers)
    confidence: traced  |  source: MN-SRC-000074 — Wikipedia — Squeeze theorem
MN-DEP-000068  [theorem→concept]  MN-THM-000030 (Squeeze Theorem) --depends_on--> c-limit (c-limit)
    confidence: traced  |  source: MN-SRC-000074 — Wikipedia — Squeeze theorem
MN-DEP-000069  [THEOREM→THEOREM]  MN-THM-000031 (Extreme Value Theorem) --proves_using--> MN-THM-000026 (Bolzano–Weierstrass Theorem)
    confidence: traced  |  source: MN-SRC-000076 — Wikipedia — Extreme value theorem
MN-DEP-000070  [THEOREM→THEOREM]  MN-THM-000031 (Extreme Value Theorem) --proves_using--> MN-THM-000024 (Completeness of the Real Numbers)
    confidence: traced  |  source: MN-SRC-000076 — Wikipedia — Extreme value theorem
MN-DEP-000071  [theorem→concept]  MN-THM-000031 (Extreme Value Theorem) --depends_on--> c-cont (c-cont)
    confidence: traced  |  source: MN-SRC-000077 — LibreTexts (Hutchinson, College of Southern Nevada), Calculus §4.1 Maxima and Minima
MN-DEP-000072  [theorem→concept]  MN-THM-000026 (Bolzano–Weierstrass Theorem) --depends_on--> c-limit (c-limit)
    confidence: traced  |  source: MN-SRC-000067 — Wikipedia — Bolzano–Weierstrass theorem
MN-DEP-000073  [THEOREM→THEOREM]  MN-THM-000032 (Riemann Hypothesis) --depends_on--> MN-THM-000001 (Infinitude of Primes)
    confidence: traced  |  source: MN-SRC-000083 — Sutherland — Shorter Lean proof of RH and GRH for Dirichlet L-functions: verification files (MIT)
MN-DEP-000074  [theorem→concept]  MN-THM-000032 (Riemann Hypothesis) --uses_definition--> c-prime (c-prime)
    confidence: traced  |  source: MN-SRC-000084 — Sernau — GRH for Dirichlet L-functions, in Lean 4 (grh-lean repository)
MN-DEP-000075  [theorem→concept]  MN-THM-000032 (Riemann Hypothesis) --proves_using--> c-contra (c-contra)
    confidence: traced  |  source: MN-SRC-000084 — Sernau — GRH for Dirichlet L-functions, in Lean 4 (grh-lean repository)
MN-DEP-000076  [THEOREM→THEOREM]  MN-THM-000033 (Fermat's Last Theorem) --depends_on--> MN-THM-000005 (Fundamental Theorem of Arithmetic)
    confidence: traced  |  source: MN-SRC-000087 — anthropics/fermats-last-theorem (repository)
MN-DEP-000077  [theorem→concept]  MN-THM-000033 (Fermat's Last Theorem) --proves_using--> c-contra (c-contra)
    confidence: traced  |  source: MN-SRC-000090 — Wiles (1995) + Taylor–Wiles (1995), Annals of Mathematics 141
MN-DEP-000078  [theorem→concept]  MN-THM-000033 (Fermat's Last Theorem) --uses_definition--> c-prime (c-prime)
    confidence: traced  |  source: MN-SRC-000086 — Formalizing Fermat's Last Theorem
MN-DEP-000079  [THEOREM→THEOREM]  MN-THM-000035 (Fundamental Theorem of Calculus) --depends_on--> MN-THM-000029 (Mean Value Theorem)
    confidence: traced  |  source: MN-SRC-000103 — White (Kent State) — FTC lecture slides
MN-DEP-000080  [theorem→concept]  MN-THM-000035 (Fundamental Theorem of Calculus) --uses_definition--> c-cont (c-cont)
    confidence: traced  |  source: MN-SRC-000102 — Wikipedia — Fundamental theorem of calculus
MN-DEP-000081  [theorem→concept]  MN-THM-000035 (Fundamental Theorem of Calculus) --uses_definition--> c-limit (c-limit)
    confidence: traced  |  source: MN-SRC-000102 — Wikipedia — Fundamental theorem of calculus
MN-DEP-000082  [THEOREM→THEOREM]  MN-THM-000036 (Euler's Product Formula for ζ(s)) --depends_on--> MN-THM-000005 (Fundamental Theorem of Arithmetic)
    confidence: traced  |  source: MN-SRC-000105 — Hughes (Manchester) — LMS notes on the Euler product
MN-DEP-000083  [THEOREM→THEOREM]  MN-THM-000036 (Euler's Product Formula for ζ(s)) --proves_using--> MN-THM-000010 (Sum of a Geometric Series)
    confidence: traced  |  source: MN-SRC-000104 — Wikipedia — Proof of the Euler product formula for the Riemann zeta function
MN-DEP-000084  [theorem→concept]  MN-THM-000036 (Euler's Product Formula for ζ(s)) --uses_definition--> c-prime (c-prime)
    confidence: traced  |  source: MN-SRC-000104 — Wikipedia — Proof of the Euler product formula for the Riemann zeta function
MN-DEP-000085  [theorem→concept]  MN-THM-000036 (Euler's Product Formula for ζ(s)) --uses_definition--> c-limit (c-limit)
    confidence: traced  |  source: MN-SRC-000104 — Wikipedia — Proof of the Euler product formula for the Riemann zeta function
MN-DEP-000086  [theorem→concept]  MN-THM-000037 (Basel Problem: ζ(2) = π²/6) --uses_definition--> c-limit (c-limit)
    confidence: traced  |  source: MN-SRC-000106 — Wikipedia — Basel problem
MN-DEP-000087  [THEOREM→THEOREM]  MN-THM-000038 (Divergence of Σ 1/p over the Primes) --depends_on--> MN-THM-000005 (Fundamental Theorem of Arithmetic)
    confidence: traced  |  source: MN-SRC-000109 — Conrad (UConn) — handout on Σ 1/p divergence
MN-DEP-000088  [THEOREM→THEOREM]  MN-THM-000038 (Divergence of Σ 1/p over the Primes) --generalises--> MN-THM-000001 (Infinitude of Primes)
    confidence: traced  |  source: MN-SRC-000108 — Wikipedia — Divergence of the sum of the reciprocals of the primes
MN-DEP-000089  [theorem→concept]  MN-THM-000038 (Divergence of Σ 1/p over the Primes) --uses_definition--> c-prime (c-prime)
    confidence: traced  |  source: MN-SRC-000108 — Wikipedia — Divergence of the sum of the reciprocals of the primes
MN-DEP-000090  [THEOREM→THEOREM]  MN-THM-000039 (Chebyshev Bounds on θ(x) and ψ(x)) --depends_on--> MN-THM-000005 (Fundamental Theorem of Arithmetic)
    confidence: traced  |  source: MN-SRC-000008 — Mathlib v4.36.0 (Lean 4 formal mathematics library), pinned revision
MN-DEP-000091  [theorem→concept]  MN-THM-000039 (Chebyshev Bounds on θ(x) and ψ(x)) --uses_definition--> c-prime (c-prime)
    confidence: traced  |  source: MN-SRC-000110 — Broadbent et al. — Sharper bounds for the Chebyshev function θ(x) (arXiv:2002.11068)
MN-DEP-000092  [THEOREM→THEOREM]  MN-THM-000040 (Bertrand's Postulate) --generalises--> MN-THM-000001 (Infinitude of Primes)
    confidence: traced  |  source: MN-SRC-000112 — Wikipedia — Bertrand's postulate
MN-DEP-000093  [THEOREM→THEOREM]  MN-THM-000040 (Bertrand's Postulate) --depends_on--> MN-THM-000005 (Fundamental Theorem of Arithmetic)
    confidence: traced  |  source: MN-SRC-000008 — Mathlib v4.36.0 (Lean 4 formal mathematics library), pinned revision
MN-DEP-000094  [THEOREM→THEOREM]  MN-THM-000040 (Bertrand's Postulate) --depends_on--> MN-THM-000039 (Chebyshev Bounds on θ(x) and ψ(x))
    confidence: traced  |  source: MN-SRC-000008 — Mathlib v4.36.0 (Lean 4 formal mathematics library), pinned revision
MN-DEP-000095  [theorem→concept]  MN-THM-000040 (Bertrand's Postulate) --uses_definition--> c-prime (c-prime)
    confidence: traced  |  source: MN-SRC-000112 — Wikipedia — Bertrand's postulate
MN-DEP-000096  [THEOREM→THEOREM]  MN-THM-000041 (The Prime Number Theorem) --generalises--> MN-THM-000001 (Infinitude of Primes)
    confidence: traced  |  source: MN-SRC-000114 — Wikipedia — Prime number theorem
MN-DEP-000097  [THEOREM→THEOREM]  MN-THM-000041 (The Prime Number Theorem) --depends_on--> MN-THM-000039 (Chebyshev Bounds on θ(x) and ψ(x))
    confidence: traced  |  source: MN-SRC-000008 — Mathlib v4.36.0 (Lean 4 formal mathematics library), pinned revision
MN-DEP-000098  [THEOREM→THEOREM]  MN-THM-000041 (The Prime Number Theorem) --depends_on--> MN-THM-000036 (Euler's Product Formula for ζ(s))
    confidence: traced  |  source: MN-SRC-000008 — Mathlib v4.36.0 (Lean 4 formal mathematics library), pinned revision
MN-DEP-000099  [theorem→concept]  MN-THM-000041 (The Prime Number Theorem) --uses_definition--> c-prime (c-prime)
    confidence: traced  |  source: MN-SRC-000114 — Wikipedia — Prime number theorem
MN-DEP-000100  [theorem→concept]  MN-THM-000041 (The Prime Number Theorem) --uses_definition--> c-limit (c-limit)
    confidence: traced  |  source: MN-SRC-000115 — MIT 18.785 — Lecture 16 (Prime Number Theorem)
MN-DEP-000101  [THEOREM→THEOREM]  MN-THM-000042 (Dirichlet's Theorem on Primes in Arithmetic Progressions) --generalises--> MN-THM-000001 (Infinitude of Primes)
    confidence: traced  |  source: MN-SRC-000116 — Wikipedia — Dirichlet's theorem on arithmetic progressions
MN-DEP-000102  [THEOREM→THEOREM]  MN-THM-000042 (Dirichlet's Theorem on Primes in Arithmetic Progressions) --depends_on--> MN-THM-000019 (Euler's Totient Theorem)
    confidence: traced  |  source: MN-SRC-000008 — Mathlib v4.36.0 (Lean 4 formal mathematics library), pinned revision
MN-DEP-000103  [THEOREM→THEOREM]  MN-THM-000042 (Dirichlet's Theorem on Primes in Arithmetic Progressions) --depends_on--> MN-THM-000036 (Euler's Product Formula for ζ(s))
    confidence: traced  |  source: MN-SRC-000008 — Mathlib v4.36.0 (Lean 4 formal mathematics library), pinned revision
MN-DEP-000104  [theorem→concept]  MN-THM-000042 (Dirichlet's Theorem on Primes in Arithmetic Progressions) --uses_definition--> c-prime (c-prime)
    confidence: traced  |  source: MN-SRC-000116 — Wikipedia — Dirichlet's theorem on arithmetic progressions
MN-DEP-000105  [THEOREM→THEOREM]  MN-THM-000043 (Law of Quadratic Reciprocity) --depends_on--> MN-THM-000008 (Fermat's Little Theorem)
    confidence: traced  |  source: MN-SRC-000121 — Quadratic reciprocity - Wikipedia
MN-DEP-000106  [theorem→concept]  MN-THM-000043 (Law of Quadratic Reciprocity) --uses_definition--> c-prime (c-prime)
    confidence: traced  |  source: MN-SRC-000121 — Quadratic reciprocity - Wikipedia
MN-DEP-000107  [theorem→concept]  MN-THM-000043 (Law of Quadratic Reciprocity) --uses_definition--> c-div (c-div)
    confidence: traced  |  source: MN-SRC-000121 — Quadratic reciprocity - Wikipedia
MN-DEP-000108  [THEOREM→THEOREM]  MN-THM-000044 (Sum of Two Squares Theorem) --depends_on--> MN-THM-000017 (Wilson's Theorem)
    confidence: traced  |  source: MN-SRC-000123 — Fermat's theorem on sums of two squares - Wikipedia
MN-DEP-000109  [THEOREM→THEOREM]  MN-THM-000044 (Sum of Two Squares Theorem) --depends_on--> MN-THM-000022 (Well-Ordering Principle)
    confidence: traced  |  source: MN-SRC-000123 — Fermat's theorem on sums of two squares - Wikipedia
MN-DEP-000110  [theorem→concept]  MN-THM-000044 (Sum of Two Squares Theorem) --uses_definition--> c-prime (c-prime)
    confidence: traced  |  source: MN-SRC-000123 — Fermat's theorem on sums of two squares - Wikipedia
MN-DEP-000111  [theorem→concept]  MN-THM-000044 (Sum of Two Squares Theorem) --uses_definition--> c-div (c-div)
    confidence: traced  |  source: MN-SRC-000123 — Fermat's theorem on sums of two squares - Wikipedia
MN-DEP-000112  [THEOREM→THEOREM]  MN-THM-000045 (Lagrange's Four-Square Theorem) --depends_on--> MN-THM-000005 (Fundamental Theorem of Arithmetic)
    confidence: traced  |  source: MN-SRC-000125 — Lagrange's four-square theorem - Wikipedia
MN-DEP-000113  [THEOREM→THEOREM]  MN-THM-000045 (Lagrange's Four-Square Theorem) --depends_on--> MN-THM-000011 (Pigeonhole Principle)
    confidence: traced  |  source: MN-SRC-000125 — Lagrange's four-square theorem - Wikipedia
MN-DEP-000114  [THEOREM→THEOREM]  MN-THM-000045 (Lagrange's Four-Square Theorem) --depends_on--> MN-THM-000022 (Well-Ordering Principle)
    confidence: traced  |  source: MN-SRC-000125 — Lagrange's four-square theorem - Wikipedia
MN-DEP-000115  [theorem→concept]  MN-THM-000045 (Lagrange's Four-Square Theorem) --uses_definition--> c-prime (c-prime)
    confidence: traced  |  source: MN-SRC-000125 — Lagrange's four-square theorem - Wikipedia
MN-DEP-000116  [THEOREM→THEOREM]  MN-THM-000046 (Fermat's Last Theorem for n = 4) --depends_on--> MN-THM-000004 (Pythagorean Theorem)
    confidence: traced  |  source: MN-SRC-000127 — Elementary Number Theory — Section 17. Infinite Descent and Fermat’s Conjecture—Proofs of Theorems
MN-DEP-000117  [THEOREM→THEOREM]  MN-THM-000046 (Fermat's Last Theorem for n = 4) --depends_on--> MN-THM-000005 (Fundamental Theorem of Arithmetic)
    confidence: traced  |  source: MN-SRC-000127 — Elementary Number Theory — Section 17. Infinite Descent and Fermat’s Conjecture—Proofs of Theorems
MN-DEP-000118  [THEOREM→THEOREM]  MN-THM-000046 (Fermat's Last Theorem for n = 4) --depends_on--> MN-THM-000022 (Well-Ordering Principle)
    confidence: traced  |  source: MN-SRC-000127 — Elementary Number Theory — Section 17. Infinite Descent and Fermat’s Conjecture—Proofs of Theorems
MN-DEP-000119  [theorem→concept]  MN-THM-000046 (Fermat's Last Theorem for n = 4) --uses_definition--> c-right (c-right)
    confidence: traced  |  source: MN-SRC-000127 — Elementary Number Theory — Section 17. Infinite Descent and Fermat’s Conjecture—Proofs of Theorems
MN-DEP-000120  [theorem→concept]  MN-THM-000046 (Fermat's Last Theorem for n = 4) --uses_definition--> c-div (c-div)
    confidence: traced  |  source: MN-SRC-000127 — Elementary Number Theory — Section 17. Infinite Descent and Fermat’s Conjecture—Proofs of Theorems
MN-DEP-000121  [THEOREM→THEOREM]  MN-THM-000047 (Taylor's Theorem (Lagrange Remainder)) --depends_on--> MN-THM-000028 (Rolle's Theorem)
    confidence: traced  |  source: MN-SRC-000129 — Taylor's theorem - Wikipedia
MN-DEP-000122  [THEOREM→THEOREM]  MN-THM-000047 (Taylor's Theorem (Lagrange Remainder)) --depends_on--> MN-THM-000029 (Mean Value Theorem)
    confidence: traced  |  source: MN-SRC-000129 — Taylor's theorem - Wikipedia
MN-DEP-000123  [theorem→concept]  MN-THM-000047 (Taylor's Theorem (Lagrange Remainder)) --uses_definition--> c-cont (c-cont)
    confidence: traced  |  source: MN-SRC-000129 — Taylor's theorem - Wikipedia
MN-DEP-000124  [theorem→concept]  MN-THM-000047 (Taylor's Theorem (Lagrange Remainder)) --uses_definition--> c-limit (c-limit)
    confidence: traced  |  source: MN-SRC-000129 — Taylor's theorem - Wikipedia
MN-DEP-000125  [THEOREM→THEOREM]  MN-THM-000048 (Exponential Limit: eᵗ = lim (1 + t/n)ⁿ) --depends_on--> MN-THM-000012 (Binomial Theorem)
    confidence: traced  |  source: MN-SRC-000132 — WWWFinance - Proof of Formula for Continuous Compounding
MN-DEP-000126  [THEOREM→THEOREM]  MN-THM-000048 (Exponential Limit: eᵗ = lim (1 + t/n)ⁿ) --depends_on--> MN-THM-000024 (Completeness of the Real Numbers)
    confidence: traced  |  source: MN-SRC-000132 — WWWFinance - Proof of Formula for Continuous Compounding
MN-DEP-000127  [THEOREM→THEOREM]  MN-THM-000048 (Exponential Limit: eᵗ = lim (1 + t/n)ⁿ) --depends_on--> MN-THM-000030 (Squeeze Theorem)
    confidence: traced  |  source: MN-SRC-000132 — WWWFinance - Proof of Formula for Continuous Compounding
MN-DEP-000128  [theorem→concept]  MN-THM-000048 (Exponential Limit: eᵗ = lim (1 + t/n)ⁿ) --uses_definition--> c-limit (c-limit)
    confidence: traced  |  source: MN-SRC-000132 — WWWFinance - Proof of Formula for Continuous Compounding
MN-DEP-000129  [THEOREM→THEOREM]  MN-THM-000049 (Heine–Cantor Theorem) --depends_on--> MN-THM-000024 (Completeness of the Real Numbers)
    confidence: traced  |  source: MN-SRC-000135 — Math 4441 Aug 28, 2007 Differential Geometry Fall 2007, Georgia Tech Lecture Notes 1
MN-DEP-000130  [theorem→concept]  MN-THM-000049 (Heine–Cantor Theorem) --uses_definition--> c-cont (c-cont)
    confidence: traced  |  source: MN-SRC-000135 — Math 4441 Aug 28, 2007 Differential Geometry Fall 2007, Georgia Tech Lecture Notes 1
MN-DEP-000131  [THEOREM→THEOREM]  MN-THM-000050 (Banach Fixed-Point Theorem) --depends_on--> MN-THM-000010 (Sum of a Geometric Series)
    confidence: traced  |  source: MN-SRC-000138 — Banach fixed-point theorem - Wikipedia
MN-DEP-000132  [THEOREM→THEOREM]  MN-THM-000050 (Banach Fixed-Point Theorem) --depends_on--> MN-THM-000024 (Completeness of the Real Numbers)
    confidence: traced  |  source: MN-SRC-000138 — Banach fixed-point theorem - Wikipedia
MN-DEP-000133  [theorem→concept]  MN-THM-000050 (Banach Fixed-Point Theorem) --uses_definition--> c-limit (c-limit)
    confidence: traced  |  source: MN-SRC-000138 — Banach fixed-point theorem - Wikipedia
MN-DEP-000134  [theorem→concept]  MN-THM-000050 (Banach Fixed-Point Theorem) --uses_definition--> c-cont (c-cont)
    confidence: traced  |  source: MN-SRC-000138 — Banach fixed-point theorem - Wikipedia
MN-DEP-000135  [THEOREM→THEOREM]  MN-THM-000052 (Lagrange's Theorem (Group Theory)) --generalises--> MN-THM-000008 (Fermat's Little Theorem)
    confidence: traced  |  source: MN-SRC-000144 — MATH225 §1.7 Lagrange's theorem
MN-DEP-000136  [THEOREM→THEOREM]  MN-THM-000052 (Lagrange's Theorem (Group Theory)) --generalises--> MN-THM-000019 (Euler's Totient Theorem)
    confidence: traced  |  source: MN-SRC-000144 — MATH225 §1.7 Lagrange's theorem
MN-DEP-000137  [THEOREM→THEOREM]  MN-THM-000053 (Fundamental Theorem of Algebra) --depends_on--> MN-THM-000024 (Completeness of the Real Numbers)
    confidence: traced  |  source: MN-SRC-000146 — Fundamental theorem of algebra
MN-DEP-000138  [THEOREM→THEOREM]  MN-THM-000053 (Fundamental Theorem of Algebra) --depends_on--> MN-THM-000016 (Intermediate Value Theorem)
    confidence: traced  |  source: MN-SRC-000146 — Fundamental theorem of algebra
MN-DEP-000139  [THEOREM→THEOREM]  MN-THM-000053 (Fundamental Theorem of Algebra) --depends_on--> MN-THM-000026 (Bolzano–Weierstrass Theorem)
    confidence: traced  |  source: MN-SRC-000146 — Fundamental theorem of algebra
MN-DEP-000140  [THEOREM→THEOREM]  MN-THM-000053 (Fundamental Theorem of Algebra) --depends_on--> MN-THM-000031 (Extreme Value Theorem)
    confidence: traced  |  source: MN-SRC-000146 — Fundamental theorem of algebra
MN-DEP-000141  [theorem→concept]  MN-THM-000054 (Cayley–Hamilton Theorem) --uses_definition--> c-linalg (c-linalg)
    confidence: traced  |  source: MN-SRC-000148 — Cayley–Hamilton theorem
MN-DEP-000142  [THEOREM→THEOREM]  MN-THM-000054 (Cayley–Hamilton Theorem) --depends_on--> MN-THM-000053 (Fundamental Theorem of Algebra)
    confidence: traced  |  source: MN-SRC-000148 — Cayley–Hamilton theorem
MN-DEP-000143  [theorem→concept]  MN-THM-000055 (Rank–Nullity Theorem) --uses_definition--> c-linalg (c-linalg)
    confidence: traced  |  source: MN-SRC-000150 — Rank–nullity theorem
MN-DEP-000144  [theorem→concept]  MN-THM-000056 (Schröder–Bernstein Theorem) --uses_definition--> c-cardinality (c-cardinality)
    confidence: traced  |  source: MN-SRC-000152 — Cantor–Bernstein–Schröder theorem
MN-DEP-000145  [THEOREM→THEOREM]  MN-THM-000057 (Thales' Theorem) --depends_on--> MN-THM-000009 (Sum of Angles of a Triangle)
    confidence: traced  |  source: MN-SRC-000154 — Thales's theorem
MN-DEP-000146  [theorem→concept]  MN-THM-000013 (Cantor's Theorem) --uses_definition--> c-cardinality (c-cardinality)
    confidence: traced  |  source: MN-SRC-000008 — Mathlib v4.36.0 (Lean 4 formal mathematics library), pinned revision
MN-DEP-000147  [theorem→concept]  MN-THM-000058 (Bernoulli's Inequality) --proves_using--> c-induct (c-induct)
    confidence: traced  |  source: MN-SRC-000156 — Bernoulli's Inequality §2.4
MN-DEP-000148  [THEOREM→THEOREM]  MN-THM-000059 (British Flag Theorem) --proves_using--> MN-THM-000004 (Pythagorean Theorem)
    confidence: traced  |  source: MN-SRC-000158 — British flag theorem
MN-DEP-000149  [theorem→concept]  MN-THM-000059 (British Flag Theorem) --uses_definition--> c-right (c-right)
    confidence: traced  |  source: MN-SRC-000158 — British flag theorem
MN-DEP-000150  [theorem→concept]  MN-THM-000060 (Ceva's Theorem) --uses_definition--> c-affine (c-affine)
    confidence: traced  |  source: MN-SRC-000160 — Ceva's Theorem
MN-DEP-000151  [theorem→concept]  MN-THM-000060 (Ceva's Theorem) --uses_definition--> c-right (c-right)
    confidence: traced  |  source: MN-SRC-000160 — Ceva's Theorem
MN-DEP-000152  [THEOREM→THEOREM]  MN-THM-000061 (Euler's Criterion) --depends_on--> MN-THM-000008 (Fermat's Little Theorem)
    confidence: traced  |  source: MN-SRC-000162 — §16.5 Euler's Criterion
MN-DEP-000153  [theorem→concept]  MN-THM-000061 (Euler's Criterion) --uses_definition--> c-prime (c-prime)
    confidence: traced  |  source: MN-SRC-000162 — §16.5 Euler's Criterion
MN-DEP-000154  [theorem→concept]  MN-THM-000061 (Euler's Criterion) --uses_definition--> c-div (c-div)
    confidence: traced  |  source: MN-SRC-000162 — §16.5 Euler's Criterion
MN-DEP-000155  [theorem→concept]  MN-THM-000062 (Heron's Formula) --uses_definition--> c-right (c-right)
    confidence: traced  |  source: MN-SRC-000164 — Heron's formula
MN-DEP-000156  [theorem→concept]  MN-THM-000062 (Heron's Formula) --uses_definition--> c-affine (c-affine)
    confidence: traced  |  source: MN-SRC-000164 — Heron's formula
MN-DEP-000157  [THEOREM→THEOREM]  MN-THM-000062 (Heron's Formula) --proves_using--> MN-THM-000004 (Pythagorean Theorem)
    confidence: traced  |  source: MN-SRC-000164 — Heron's formula
MN-DEP-000158  [theorem→concept]  MN-THM-000063 (Ptolemy's Theorem) --uses_definition--> c-circle (c-circle)
    confidence: traced  |  source: MN-SRC-000166 — Ptolemy's theorem
MN-DEP-000159  [theorem→concept]  MN-THM-000057 (Thales' Theorem) --uses_definition--> c-circle (c-circle)
    confidence: traced  |  source: MN-SRC-000154 — Thales's theorem
MN-DEP-000160  [theorem→concept]  MN-THM-000013 (Cantor's Theorem) --uses_definition--> c-cardinality (c-cardinality)
    confidence: traced  |  source: MN-SRC-000008 — Mathlib v4.36.0 (Lean 4 formal mathematics library), pinned revision
MN-DEP-000161  [THEOREM→THEOREM]  MN-THM-000064 (Jensen's Inequality (finite weighted, convex)) --depends_on--> MN-THM-000015 (AM–GM Inequality)
    confidence: traced  |  source: MN-SRC-000168 — Mathlib documentation: Mathlib.Analysis.Convex.Jensen
MN-DEP-000162  [THEOREM→THEOREM]  MN-THM-000065 (Hölder's Inequality (finite sums, real)) --depends_on--> MN-THM-000021 (Cauchy–Schwarz Inequality)
    confidence: traced  |  source: MN-SRC-000170 — Mathlib documentation: Mathlib.Analysis.MeanInequalities
MN-DEP-000163  [THEOREM→THEOREM]  MN-THM-000066 (Minkowski Inequality (finite ℓ^p sums, p ≥ 1)) --depends_on--> MN-THM-000021 (Cauchy–Schwarz Inequality)
    confidence: traced  |  source: MN-SRC-000173 — Mathlib documentation: Mathlib.Analysis.MeanInequalities
MN-DEP-000164  [THEOREM→THEOREM]  MN-THM-000067 (Bessel's Inequality (finite orthonormal family)) --depends_on--> MN-THM-000021 (Cauchy–Schwarz Inequality)
    confidence: traced  |  source: MN-SRC-000176 — Mathlib documentation: Mathlib.Analysis.InnerProductSpace.Orthonormal
MN-DEP-000165  [THEOREM→THEOREM]  MN-THM-000067 (Bessel's Inequality (finite orthonormal family)) --depends_on--> MN-THM-000004 (Pythagorean Theorem)
    confidence: traced  |  source: MN-SRC-000176 — Mathlib documentation: Mathlib.Analysis.InnerProductSpace.Orthonormal
MN-DEP-000166  [THEOREM→THEOREM]  MN-THM-000068 (Spectral Theorem for Hermitian Matrices (unitary diagonalisation)) --depends_on--> MN-THM-000054 (Cayley–Hamilton Theorem)
    confidence: traced  |  source: MN-SRC-000178 — Mathlib documentation: Mathlib.Analysis.Matrix.Spectrum
MN-DEP-000167  [THEOREM→THEOREM]  MN-THM-000068 (Spectral Theorem for Hermitian Matrices (unitary diagonalisation)) --depends_on--> MN-THM-000055 (Rank–Nullity Theorem)
    confidence: traced  |  source: MN-SRC-000178 — Mathlib documentation: Mathlib.Analysis.Matrix.Spectrum
MN-DEP-000168  [THEOREM→THEOREM]  MN-THM-000069 (Hall's Marriage Theorem (distinct representatives)) --depends_on--> MN-THM-000011 (Pigeonhole Principle)
    confidence: traced  |  source: MN-SRC-000181 — Mathlib documentation: Mathlib.Combinatorics.Hall.Basic
MN-DEP-000169  [THEOREM→THEOREM]  MN-THM-000070 (Inclusion–Exclusion Principle (finite union cardinality)) --depends_on--> MN-THM-000012 (Binomial Theorem)
    confidence: traced  |  source: MN-SRC-000184 — Mathlib documentation: Mathlib.Combinatorics.Enumerative.InclusionExclusion
MN-DEP-000170  [THEOREM→THEOREM]  MN-THM-000071 (Möbius Inversion (divisor sums)) --depends_on--> MN-THM-000019 (Euler's Totient Theorem)
    confidence: traced  |  source: MN-SRC-000186 — Mathlib documentation: Mathlib.NumberTheory.ArithmeticFunction.Moebius
MN-DEP-000171  [THEOREM→THEOREM]  MN-THM-000071 (Möbius Inversion (divisor sums)) --depends_on--> MN-THM-000005 (Fundamental Theorem of Arithmetic)
    confidence: traced  |  source: MN-SRC-000186 — Mathlib documentation: Mathlib.NumberTheory.ArithmeticFunction.Moebius
MN-DEP-000172  [theorem→concept]  MN-THM-000072 (Handshaking Lemma (degree sum of a finite graph)) --uses_definition--> c-cardinality (c-cardinality)
    confidence: traced  |  source: MN-SRC-000188 — Mathlib documentation: Mathlib.Combinatorics.SimpleGraph.DegreeSum
MN-DEP-000173  [THEOREM→THEOREM]  MN-THM-000073 (Young's Inequality for Products) --depends_on--> MN-THM-000015 (AM–GM Inequality)
    confidence: traced  |  source: MN-SRC-000190 — Mathlib documentation: Mathlib.Analysis.MeanInequalities
MN-DEP-000174  [THEOREM→THEOREM]  MN-THM-000074 (Law of Cosines (Euclidean triangle)) --depends_on--> MN-THM-000004 (Pythagorean Theorem)
    confidence: traced  |  source: MN-SRC-000193 — Mathlib documentation: Mathlib.Geometry.Euclidean.Triangle
MN-DEP-000175  [THEOREM→THEOREM]  MN-THM-000075 (Gauss's Lemma (product of primitive polynomials)) --depends_on--> MN-THM-000005 (Fundamental Theorem of Arithmetic)
    confidence: traced  |  source: MN-SRC-000195 — Mathlib documentation: Mathlib.RingTheory.Polynomial.Content
MN-DEP-000176  [THEOREM→THEOREM]  MN-THM-000075 (Gauss's Lemma (product of primitive polynomials)) --depends_on--> MN-THM-000006 (Euclid's Lemma)
    confidence: traced  |  source: MN-SRC-000195 — Mathlib documentation: Mathlib.RingTheory.Polynomial.Content
MN-DEP-000177  [THEOREM→THEOREM]  MN-THM-000076 (Determinant Multiplicativity: det(M × N) = det M × det N) --depends_on--> MN-THM-000054 (Cayley–Hamilton Theorem)
    confidence: traced  |  source: MN-SRC-000198 — Mathlib documentation: Mathlib.LinearAlgebra.Matrix.Determinant.Basic
MN-DEP-000178  [THEOREM→THEOREM]  MN-THM-000077 (De Moivre's Theorem (natural power, complex angle)) --depends_on--> MN-THM-000012 (Binomial Theorem)
    confidence: traced  |  source: MN-SRC-000201 — Mathlib documentation: Mathlib.Analysis.Complex.Trigonometric
MN-DEP-000179  [theorem→concept]  MN-THM-000078 (Bayes' Theorem (conditional probability, finite measure)) --uses_definition--> c-probability (c-probability)
    confidence: traced  |  source: MN-SRC-000203 — Mathlib documentation: Mathlib.Probability.ConditionalProbability
MN-DEP-000180  [theorem→concept]  MN-THM-000079 (Markov's Inequality (nonnegative integrable, measure form)) --uses_definition--> c-probability (c-probability)
    confidence: traced  |  source: MN-SRC-000205 — Mathlib documentation: Mathlib.MeasureTheory.Integral.Bochner.Basic
MN-DEP-000181  [theorem→concept]  MN-THM-000080 (Chebyshev's Inequality (variance bound)) --uses_definition--> c-probability (c-probability)
    confidence: traced  |  source: MN-SRC-000207 — Mathlib documentation: Mathlib.Probability.Moments.Variance
MN-DEP-000182  [theorem→concept]  MN-THM-000081 (Liouville's Theorem (bounded differentiable, complex)) --uses_definition--> c-limit (c-limit)
    confidence: traced  |  source: MN-SRC-000209 — Mathlib documentation: Mathlib.Analysis.Complex.Liouville
MN-DEP-000183  [THEOREM→THEOREM]  MN-THM-000082 (Eisenstein's Criterion (prime ideal, primitive polynomial)) --depends_on--> MN-THM-000020 (Rational Root Theorem)
    confidence: traced  |  source: MN-SRC-000211 — Mathlib documentation: Mathlib.RingTheory.Polynomial.Eisenstein.Criterion
MN-DEP-000184  [THEOREM→THEOREM]  MN-THM-000082 (Eisenstein's Criterion (prime ideal, primitive polynomial)) --depends_on--> MN-THM-000005 (Fundamental Theorem of Arithmetic)
    confidence: traced  |  source: MN-SRC-000211 — Mathlib documentation: Mathlib.RingTheory.Polynomial.Eisenstein.Criterion
MN-DEP-000185  [THEOREM→THEOREM]  MN-THM-000083 (Vieta's Formulas (coefficients and roots, full root count)) --depends_on--> MN-THM-000053 (Fundamental Theorem of Algebra)
    confidence: traced  |  source: MN-SRC-000213 — Mathlib documentation: Mathlib.RingTheory.Polynomial.Vieta
MN-DEP-000186  [THEOREM→THEOREM]  MN-THM-000084 (Orbit–Stabilizer Theorem (finite group action)) --depends_on--> MN-THM-000052 (Lagrange's Theorem (Group Theory))
    confidence: traced  |  source: MN-SRC-000215 — Mathlib documentation: Mathlib.GroupTheory.GroupAction.Quotient
MN-DEP-000187  [THEOREM→THEOREM]  MN-THM-000085 (Burnside's Lemma (orbit counting, sum form)) --depends_on--> MN-THM-000052 (Lagrange's Theorem (Group Theory))
    confidence: traced  |  source: MN-SRC-000217 — Mathlib documentation: Mathlib.GroupTheory.GroupAction.Quotient
MN-DEP-000188  [THEOREM→THEOREM]  MN-THM-000086 (Sylow's First Theorem (existence of p-subgroups)) --depends_on--> MN-THM-000052 (Lagrange's Theorem (Group Theory))
    confidence: traced  |  source: MN-SRC-000219 — Mathlib documentation: Mathlib.GroupTheory.Sylow
MN-DEP-000189  [THEOREM→THEOREM]  MN-THM-000087 (Abel Summation (summation by parts, finite range)) --depends_on--> MN-THM-000003 (Sum of the First n Numbers, by Induction)
    confidence: traced  |  source: MN-SRC-000222 — Mathlib documentation: Mathlib.Algebra.BigOperators.Module
MN-DEP-000190  [THEOREM→THEOREM]  MN-THM-000087 (Abel Summation (summation by parts, finite range)) --depends_on--> MN-THM-000010 (Sum of a Geometric Series)
    confidence: traced  |  source: MN-SRC-000222 — Mathlib documentation: Mathlib.Algebra.BigOperators.Module

Totals: 87 theorems, 190 edges, 101 theorem→theorem edge(s)
QUERY OK: complete correct list for all 87 theorems and all 190 edges.
[PASS] model query
LOADSTAMP load1=2.84 cores=4 step=chain verify-only
MIDRUN-WATCHDOG step=chain verify-only maxload1=2.84 thresh=12 sustain=180s verdict=clean
chain (Cycle 20 (11 collections)): OK — 975 entries verify
anchor: OK — tip=3fa4ad582726 model tip=3fa4ad582726 cumulative=650381242e87 model cumulative=650381242e87 tombstones=3f7472b17ed6 env=23a830bfef34 tombstone_count=1
[PASS] chain verify-only
LOADSTAMP load1=2.61 cores=4 step=anchor history
MIDRUN-WATCHDOG step=anchor history maxload1=2.61 thresh=12 sustain=180s verdict=clean
base=HEAD~1 model_changed=True anchor_changed=True chain_length=975->975
RESULT: ANCHOR HISTORY OK — anchor pins the HEAD model, continuity holds, no count decreased
[PASS] anchor history
PRE-FLIGHT OK: all 7 checks passed.

```

## BL-V44-3 check_v44 source + sabotage, badge counts, +5B ledger, test_model clarification
Badge counts badgeLabels/shell: Multiple proof routes 31/31; Independent machine replay (L4) 4/4 (raw model string counts 66/39 include revision_history reason text; check_v44 counts badgeLabels semantically); superseded Second proof route recorded 0/0; Independently re-checked (machine - L4) 0/0; old badge literal 'Independent proof route' model 0 shell 2 — shell 2 are JS copy 'Independent proof routes outside the recorded chain may still exist.' (knockout banner + pin tree), not badges.
Byte ledger badge fix: 'Second proof route recorded'(27B)->'Multiple proof routes'(21B) = -6B x31 = -186B; 'Independently re-checked (machine - L4)'(40B)->'Independent machine replay (L4)'(32B) = -8B x4 = -32B; total model -218B (2897186->2896968, verified). Shell 2032922->2032704 = -218B exactly. Any '+5B' residual is marker/hash-length noise: markers are fixed 16 chars, no length change; no unexplained +5B in current identity.
test_model gate clarification: test_model.py is CI step 1 and pre-flight step 1 (model integrity T1-T14 incl chain+anchor). It FAILED before closure (T10d/T10f, stale anchor) and PASSES after re-anchor — verbatim tail in BL-2 preflight log. It is not optional and not replaced by check_v44.
check_v44 exit=0: V44 GATE PASS
check_v44 --sabotage exit=0: SABOTAGE 10/10 [('lab-drop', True), ('brief-drop', True), ('facts-drop', True), ('facts-order', True), ('badge-old', True), ('quarantine', True), ('marker', True), ('badge-count', True), ('badge-superseded-31', True), ('badge-superseded-4', True)]
### check_v44.py source verbatim
```python
#!/usr/bin/env python3
import json, re, sys, pathlib
ROOT=pathlib.Path(__file__).resolve().parents[2]; M=ROOT/'model'
def load(p): return json.load(open(p))
def checks(shell=None, lab=None, brief=None, facts=None, model=None):
    f=[]
    shell=shell if shell is not None else (M/'generated-prototype-v44.html').read_text(errors='ignore') if (M/'generated-prototype-v44.html').exists() else (M/'generated-prototype-v44.html.tmp').read_text(errors='ignore')
    lab=lab or load(M/'research-preprints.json')['items']
    brief=brief or load(M/'ai-breakthroughs.json')
    facts=facts or load(M/'ai-facts.json')
    model=model or load(M/'mathnet-model-v1.json')
    if len(lab)!=105: f.append(f'lab {len(lab)}')
    if lab[-1].get('id')!='RL-105': f.append('lab last')
    if any(x.get('verification',{}).get('human_refereed') for x in lab[-11:]): f.append('lab refereed claim')
    if len(brief)!=26 or brief[-1].get('id')!='AI-026': f.append(f'brief {len(brief)}')
    if len(facts)!=135 or facts[-1].get('id')!='FACT-135': f.append(f'facts {len(facts)}')
    dates=[x.get('sort_date','') for x in facts]
    if dates!=sorted(dates): f.append('facts chronology')
    if 'PHYS-BRIDGE-001' not in shell and 'PHYS-BRIDGE-001' not in (M/'assets/island-ai-v44.json').read_text(): f.append('physics shelf')
    if 'Rigor Scales With the Audience' not in (M/'assets/island-ai-v44.json').read_text() and 'Rigor Scales With the Audience' not in shell: f.append('physics title')
    s=json.dumps(model)
    _badges=[]
    def _walk(o):
        if isinstance(o,dict):
            for k,v in o.items():
                if k=='badgeLabels' and isinstance(v,list): _badges.extend(v)
                else: _walk(v)
        elif isinstance(o,list):
            for x in o: _walk(x)
    _walk(model)
    if _badges.count('Multiple proof routes')!=31: f.append(f"badge31 {_badges.count('Multiple proof routes')}")
    if _badges.count('Independent machine replay (L4)')!=4: f.append(f"badge4 {_badges.count('Independent machine replay (L4)')}")
    if 'Independent proof route' in s: f.append('old badge')
    for _sup in ('Second proof route recorded','Independently re-checked (machine - L4)'):
        if _sup in s or _sup in shell: f.append(f'superseded badge {_sup}')
    if shell.count('Multiple proof routes')!=31: f.append(f"shell badge31 {shell.count('Multiple proof routes')}")
    if shell.count('Independent machine replay (L4)')!=4: f.append(f"shell badge4 {shell.count('Independent machine replay (L4)')}")
    if re.search(r'\bNQE\b|Theorem\s+8\.7\b', shell): f.append('quarantine shell')
    if not re.search(r'v44-[a-f0-9]{12}', shell): f.append('marker')
    return f
if __name__=='__main__':
    if '--sabotage' in sys.argv:
        import copy
        base=dict(lab=load(M/'research-preprints.json')['items'],brief=load(M/'ai-breakthroughs.json'),facts=load(M/'ai-facts.json'),model=load(M/'mathnet-model-v1.json'))
        shell=(M/'generated-prototype-v44.html').read_text(errors='ignore') if (M/'generated-prototype-v44.html').exists() else (M/'generated-prototype-v44.html.tmp').read_text(errors='ignore')
        cases=[]
        def mut(name,fn):
            kw=copy.deepcopy(base); sh=shell; r=fn(kw,sh); sh=r if isinstance(r,str) else sh; cases.append((name, bool(checks(shell=sh,**kw))))
        mut('lab-drop',lambda kw,sh: kw['lab'].pop())
        mut('brief-drop',lambda kw,sh: kw['brief'].pop())
        mut('facts-drop',lambda kw,sh: kw['facts'].pop())
        mut('facts-order',lambda kw,sh: kw['facts'].reverse())
        mut('badge-old',lambda kw,sh: kw['model'].__setitem__('x','Independent proof route'))
        mut('quarantine',lambda kw,sh: sh+' NQE')
        mut('marker',lambda kw,sh: re.sub(r'v44-[a-f0-9]{12}','v44-000',sh))
        mut('badge-count',lambda kw,sh: kw['model'].__setitem__('x',{'badgeLabels':['Multiple proof routes']}))
        mut('badge-superseded-31',lambda kw,sh: kw['model'].__setitem__('x','Second proof route recorded'))
        mut('badge-superseded-4',lambda kw,sh: sh+' Independently re-checked (machine - L4)')
        ok=sum(v for _,v in cases); print(f'SABOTAGE {ok}/{len(cases)}',cases); sys.exit(0 if ok==len(cases) else 1)
    f=checks(); print('V44 GATE', 'PASS' if not f else 'FAIL '+str(f)); sys.exit(1 if f else 0)

```

## BL-V44-4 MOUNT_EXPECT / physics / facts
MOUNT_EXPECT verbatim from shell: `MOUNT_EXPECT = {"explore":{"sel":".card","count":87},"journey":{"sel":".guided-path","count":3},"learn":{"sel":"[id^=\"learn-part\"]","count":4},"lean":{"sel":".term","count":4},"lab":{"sel":".lab-card","count":105},"ai":{"sel":".ai-card","count":26},"contribute":{"sel":".contrib-card","count":4},"phys_bridge":{"sel":".phys-card","count":1}};`
(ai=26 and phys_bridge=1 separate, as locked; learn=4, lab=105, explore=87)
Physics single-source: model/physics-bridge.json sha256=1add18fb9c643bf109e76c500414ca1a562503fc2ba4d673b0d510133ef5ae80 == round6 canonical 1add18fb9c643bf109e76c500414ca1a562503fc2ba4d673b0d510133ef5ae80. Checker exit=0:
```
PASS model/physics-bridge.json sha256=1add18fb9c643bf109e76c500414ca1a562503fc2ba4d673b0d510133ef5ae80: title exact, 9 sections, 25 claims, 15 sources, 9 lab theorems, 789 strings leak-scanned, card domains arxiv.org != doi.org

```
Round6 sabotage stdout verbatim:
```
PASS physics-bridge.json sha256=1add18fb9c643bf109e76c500414ca1a562503fc2ba4d673b0d510133ef5ae80: title exact, 9 sections, 25 claims, 15 sources, 9 lab theorems, 789 strings leak-scanned, card domains arxiv.org != doi.org
  sabotage caught: title respelled to Rigour -> title != 'Rigor Scales With the Audience'
  sabotage caught: honesty label dropped -> RL-097 human_refereed not False
  sabotage caught: experiment invented -> banned overclaim pattern: experiments? (were|was|have been) (done|performed|run) for (them|3\.)
  sabotage caught: source ref broken -> claim C05 bad source SRC-NOPE
  sabotage caught: section dropped -> sections must be numbered 1..9
  sabotage caught: lab title altered -> lab mapping mismatch: [('RL-097', '3.93', 'Non-Identifiability of Causal Interchange Under Accuracy-and-Norm-Monitor Certificates'), ('RL-098', '3.94', 'Exact D
  sabotage caught: Rigor leaked into body -> Rigor leaked into body (title only)
  sabotage caught: card id forced to AI-026 -> card id must not be an AI-### id (not AI-026)
  sabotage caught: card status peer-reviewed -> card status must not reuse AI status enum
  sabotage caught: factual claim unsourced -> factual claim C05 unsourced
  sabotage caught: coverage gutted (Noether removed) -> coverage keyword missing: Noether
  sabotage caught: http:// source url (sources[0]) -> http:// URL at $.sources[0].url: 'http://arxiv.org/abs/physics/0503066'
  sabotage caught: http:// card additional_source url -> http:// URL at $.briefing_card.additional_sources[0].url: 'http://doi.org/10.1103/PhysRev.58.716'
  sabotage caught: http:// in section text string -> http:// URL at $.sections[0].paragraphs[0].text: 'Rigour is not one fixed costume. The amount of explicit checking a claim needs s'
  sabotage caught: local-path /home/ in honesty_banner string -> local-path leak /home/ at $.honesty_banner: 'Essay, not a milestone and not a proof record. Historical physics claims are sou'
  sabotage caught: local-path workspace/ in card caveats string -> local-path leak workspace/ at $.briefing_card.caveats: 'Status note: an essay, not a documented AI/SI milestone and not a proof record; '
  sabotage caught: local-path file:// in claim text string -> local-path leak file:// at $.claims[0].text: 'Rigour is not one fixed costume. The amount of explicit checking a claim needs s'
  sabotage caught: quarantine NQE in section text string -> quarantine leak NQE at $.sections[0].paragraphs[0].text: 'Rigour is not one fixed costume. The amount of explicit checking a claim needs s'
  sabotage caught: quarantine Theorem 8.7 in lab source string -> quarantine leak Theorem 8.7 at $.lab_theorems[0].source: 'From Grokking to Geometry, Theorem 3.93 (J. Riley; hand proof, not human-referee'
  sabotage caught: same-host corroborating (primary host, other path) -> card primary/corroborating registrable domains not distinct: 'arxiv.org' vs 'arxiv.org' (https://arxiv.org/abs/physics/0503066 / https://arxiv.org/abs/0000.0000
  sabotage caught: same registrable domain via subdomain corroborating -> card primary/corroborating registrable domains not distinct: 'arxiv.org' vs 'arxiv.org' (https://arxiv.org/abs/physics/0503066 / https://export.arxiv.org/abs/00
  sabotage caught: stale recommendation re-added without AI-026 -> recommendation must address AI-026 explicitly
  sabotage caught: duplicate source url in sources[] -> duplicate source urls
  sabotage caught: local-path ~/ home-relative variant in honesty_banner string -> local-path leak ~/ home-relative at $.honesty_banner: 'Essay, not a milestone and not a proof record. Historical physics claims are sou'
  sabotage caught: quarantine CCA_GAUGE in section text string -> quarantine leak CCA at $.sections[0].paragraphs[0].text: 'Rigour is not one fixed costume. The amount of explicit checking a claim needs s'
  sabotage caught: canonical stale/fork integration_exact re-added -> canonical stale/fork top-level keys: extra=['integration_exact'] missing=[]
  sabotage caught: local-path cycle24-work in honesty_banner string -> local-path leak cycle24-work at $.honesty_banner: 'Essay, not a milestone and not a proof record. Historical physics claims are sou'
  sabotage caught: quarantine CCA_GAUGE as dict key -> quarantine leak CCA at $.briefing_card.__key__: 'CCA_GAUGE'
SABOTAGE PASS: all 28 mutations caught by named gate

```
Facts: 135 records, sort_date chronological=True, FACT-132..135 now byte-equal to Round6 core4 records. check_facts on core4 verbatim: CLEAN: 4 records, 0 violations ; check_facts on full 135: 150 pre-existing violations (FACT-082..131 era, none in FACT-132..135 — grep verbatim in closure/check-facts-135.log sha256=2de7aa45849ab929c511f674639ea2343b9e5a43396e5a0dea5aab8d5d89c1f4), deferred to v45 SI hygiene as agreed, not introduced by v44. Tier0 FACT-092/089/008/017/031 disposition in round6 disposition; core4 primary/corroborating registrable domains distinct (anthropic.com/xenaproject.wordpress.com, frenzymath.com/zenodo.org, lean-lang.org/github.com, alpo.ge/leanprover-community.github.io).

## BL-V44-5 Lab / figures / AI-026 / deferred / quarantine
Lab RL-095..105: [('RL-095', False, 'none'), ('RL-096', False, 'none'), ('RL-097', False, 'none'), ('RL-098', False, 'none'), ('RL-099', False, 'none'), ('RL-100', False, 'none'), ('RL-101', False, 'none'), ('RL-102', False, 'none'), ('RL-103', False, 'none'), ('RL-104', False, 'none'), ('RL-105', False, 'none')] — all hand-proof, not human-refereed, no Lean claim. Exact plots FixC verbatim:
```
PASS fixC: 11 Lab exact plots (RL-095..105), 24 pinned figure instances, Vieta signs -6,+11,-6, no local paths, xmlns whitelisted
  sabotage caught: vieta sign inversion -> vieta signed coefficients -6,+11,-6 missing
  sabotage caught: local-path leak in source_snapshot -> lab: local-path leak in 'Frozen paper snapshot, SHA-256 e9d2cb7f8683ca38e002a0c312a6effdf83a278'
  sabotage caught: schematic caption restored -> RL-095: exact value '1 + 1 = 2' missing from figure
  sabotage caught: vague holder instance -> holder-inequality: instance still leaves an alternative open
  sabotage caught: non-xmlns http -> lab: non-xmlns http in '<svg viewBox="0 0 340 200" width="340" role="img" aria-label="Figure 1'
  sabotage caught: quarantine gauge programme in disposition -> disposition: quarantine leak CCA in 'From Grokking to Geometry; EMO Paper A with S1/S2; companion gauge man'
  sabotage caught: quarantine NQE in disposition -> disposition: quarantine leak NQE in 'see NQE programme'
SABOTAGE PASS: all 7 mutations caught

```
AI-026 verbatim record:
```json
{
 "id": "AI-026",
 "year": 2026,
 "title": "The Weil Conjectures formalised in Lean, community-certified",
 "people": [
  "Bin Dong",
  "Nailin Guan",
  "Jiedong Jiang",
  "Ruochuan Liu",
  "Christian Merten",
  "Xiangyu Pan",
  "Tingxiao Shi",
  "Bin Wu",
  "Edison Xie",
  "Wei Yang",
  "Junyan Xu"
 ],
 "organisation": "formal-arithmetic-geometry (ten human authors orchestrating Claude Code agents, Claude Opus 5.5 and earlier, Anthropic); statement by Junyan Xu for LeanEval (Lean project); submitted by @littlebin530",
 "what_happened": "In November 2026 a team of ten mathematicians, orchestrating Claude Code agents, formalised in Lean the proof of the Weil Conjectures — the historical name of proved theorems (Dwork 1960, Grothendieck 1965, Deligne 1974) on rationality, the functional equation and the Riemann hypothesis for smooth proper varieties over finite fields. LeanEval's Comparator CI accepted it on 10 November 2026 as the first accepted solution to Junyan Xu's vetted statement, checking statement identity, standard axioms and the Lean kernel. MATHNET did not replay this proof locally; the checking recorded here is the community certification, with its caveats stated on the record.",
 "why_it_matters": "A landmark of twentieth-century algebraic geometry, whose human proof runs through ℓ-adic cohomology and Deligne's weight bound, became a machine-checked formal proof — with the honesty boundary stated plainly: community certification by a separate reproducible process, not a local replay, and the Betti-number comparison outside the formal statement.",
 "banzai_line": "Deligne proved it on paper. Machines now check the formal proof instead.",
 "key_numbers": [
  {
   "label": "LeanEval acceptance, first accepted solution (Verification Passed)",
   "source_ref": "primary_source",
   "value": "10 November 2026"
  },
  {
   "label": "Human authors in the formalisation team (README)",
   "source_ref": "corroborating_source",
   "value": "10"
  },
  {
   "label": "Betti-number comparison in the formal statement",
   "source_ref": "additional_sources[0]",
   "value": "not included"
  }
 ],
 "status": "industry report",
 "primary_source": {
  "title": "Weil conjectures in terms of point counts — LeanEval leaderboard (accepted solution)",
  "authors": "LeanEval / Lean project; statement by Junyan Xu; accepted solution by Claude Opus 5.5 and earlier Claude Opus models (human-orchestrated), submitter @littlebin530",
  "venue": "LeanEval problem page, accepted 10 November 2026, Verification Passed",
  "year": 2026,
  "url": "https://lean-lang.org/eval/problems/weil_conjectures/"
 },
 "corroborating_source": {
  "title": "weil-conjectures Statement.lean — AlgebraicGeometry.Scheme.weil_conjectures (commit 8323c3ca)",
  "publisher": "formal-arithmetic-geometry/weil-conjectures (GitHub, pinned commit, Statement.lean:125)",
  "url": "https://github.com/formal-arithmetic-geometry/weil-conjectures/blob/8323c3caafae4dda4627e2cd5cba7df8d8b5dc54/WeilConjectures/Statement.lean#L125"
 },
 "additional_sources": [
  {
   "title": "LeanEval WeilConjectures.lean — vetted statement (Junyan Xu, commit 4990f12e)",
   "publisher": "leanprover/lean-eval (GitHub, pinned commit, WeilConjectures.lean:59)",
   "url": "https://github.com/leanprover/lean-eval/blob/4990f12e3debe7ecdd87bc5c53de49077c2a549b/LeanEval/AlgebraicGeometry/WeilConjectures.lean#L59"
  },
  {
   "title": "La conjecture de Weil. I (Deligne, 1974)",
   "publisher": "Publications Mathématiques de l'IHÉS 43 (1974), 273–307 (Numdam)",
   "url": "https://www.numdam.org/item/PMIHES_1974__43__273_0.pdf"
  }
 ],
 "caveats": "Status note: a community-certified formalisation accepted by LeanEval's Comparator CI, not peer-reviewed, not a peer-reviewed paper and not replayed by MATHNET locally. Scope: rationality, functional equation and the Riemann hypothesis for smooth proper varieties over finite fields; the Betti-number comparison is not part of this formal statement. Certification caveats from the Established record: the external-kernel (con-ron) run was on an ancestor commit, not the verified development itself; the independent build used the shared Lake build cache, not a from-scratch build; proof bodies were not human-reviewed line by line; the LeanEval CI log is not public and the leaderboard entry is the public acceptance record. AxiomMath/Weil is a claimed-unverified second formalisation, not LeanEval-accepted, and is not counted here. 'Conjectures' in the title is the historical name of proved theorems, not an open problem."
}
```
Quarantine shell counts: NQE=0 Theorem8.7=0 CCA=0. Deferred to v45 (agreed): World12, SI hygiene bulk (150 pre-existing fact violations), 3.102+ Lab, licence audit disposition. Figures 24 exact instances incl Vieta -6,+11,-6 (FixC above).

## BL-V44-6 git status / manifest parity / run_all_checks / gz
Workspace is not a git checkout (git status: fatal not a git repository) — push is via GitHub connector manifest, base = v43 head 9b5f976c791c5e6a2e6244eafc72999e18edbd0b. Manifest parity: 48 paths (46+run_all_checks.py+closure pack), total 10921277 bytes, every path exists, SHA list below regenerated for new identity. run_all_checks.py CHANGED 24 Dec (02:37) and was missing — now added to manifest. Unchanged since v43 push and already in repo, correctly absent: cycle24-work/materialize_ci_template.py (11 Dec), lean-test/runs/latest.json (21 Dec), lean-test/test_verify_pipeline.py (21 Dec), model/u2_shell.js (12 Dec), .github/workflows/mathnet-ci.yml (11 Dec). token_inventory.py + base-template + mono.css present (v43 CI lesson).
gz: mathlib-bridge-v44.json.gz bytes=63770 sha256=81e03e09e32dece59e55f2bdc7673b8000b40ec67bc2c2ec72ab4599a59e59ee; raw json bytes=1746503 sha256=f387e0403272d96147e16e1fcaaf7e55d9caf2486372fdc4f647d6cb83cf2cf8; manifest asset names corrected v43->v44 in mathlib-bridge-v44.manifest.json (asset/gzip_asset fields), count 5000.
### SHA manifest verbatim
```
3b9c64d1224a8a10e3c45f6ba3a0850c72a973622bfe867a6bb635b61ecfafe8  2032704  model/generated-prototype-v44.html
b79932c009c60de2cc8517d97c25c4e41b6d66fd0953fe99185c9e2caea7e630  323829  model/assets/ai-facts-v44.json
af55b4dd0a80b1d9da22c0aad75b7d1e47e452a6ed4b1ab917bd27a83cb4488d  160953  model/assets/figures-v44.json
23de5308147b66a6d48b4fd5fe5cdc0448e0c1b0c76deb0032a174ac2d52b676  99185  model/assets/island-ai-v44.json
a82f5887f6361eb737fcc38ca2b1f8321249fd6c5ed83ec7b3ca362492e91093  6313  model/assets/island-contribute-v44.json
63287f335f08200741b48786f9934cec08af4e4e1d0d500a325c79cb13a1bc8d  15460  model/assets/island-journey-v44.json
e7228580aeaff96844e2c72dc352f3f31f2317a9a7fd46024fd5db9db6022708  504609  model/assets/island-lab-v44.json
72aac2ff427784adffca30a977f0c610c0c60b5680a72df060a862ee56b176fa  145930  model/assets/island-lean-v44.json
585f6fa5af284b18182166a844c3f42f4c96245397578e1d6908b7df0aad8558  120971  model/assets/island-learn-v44.json
f387e0403272d96147e16e1fcaaf7e55d9caf2486372fdc4f647d6cb83cf2cf8  1746503  model/assets/mathlib-bridge-v44.json
81e03e09e32dece59e55f2bdc7673b8000b40ec67bc2c2ec72ab4599a59e59ee  63770  model/assets/mathlib-bridge-v44.json.gz
22381785821d9901cb1b19968ecb9de49cf153546857718bc3b5ff79a070d8db  11282  model/assets/mathlib-bridge-v44.manifest.json
115c443e628aa16ebe3e9f76f04d8a3dfd1ac1667ab7116cd5e5f557923175bf  13190  model/assets/third-party-notices-v44.txt
d3d6c449987e083fcad02b9d7a17f2461521940972b987348cb1918a2b43d700  356401  model/ai-facts.json
748f13c693e362f3907c6d0db8607aed4ed79ced8009f4b6bdc62aa274f94d5a  313443  model/build_prototype.py
4bd929300d553a71285ccede06b6280ff05e422bfa1a5e6619462b87e87112a7  1674  model/chain-anchor.json
3ad5c13cd88652495a696ed55040cd94aeb9e5acf23483129e070410b02a8f08  59735  model/comp-checks-run.json
79537ad8eba4af206230b101a0cde351bb95cf7b2f9c4b49c18d1ecd1b3e3fff  34979  model/evidence_layers.py
b45d47f0831675114e833663b9758666bb3c7cb998888dc3f699bf716ff29136  163391  model/figures.json
976a6b394adc67aec15d8b85a104e504cb42db6000c966c72c59bdf6585bb121  103330  model/graph_layout.py
9ddb39d7c586ac5cda7ec6de9a251c375b55a3d62cce5fe41b52177b57f0b55d  135559  model/learn_guide.py
60d1cc1ec7a3fb3c349502f49a4838dbafebe0427272efcf9d4777a3efd40792  2906386  model/mathnet-model-v1.json
33ae2cc0ac6d0db231cf6f9fbd962ab001f6daf99845b8bf158de6f25e3d7aca  351809  model/research-preprints.json
1bb4a50fecf69f8191564d4c491281584f216b7ac08092f9449293189b70e2a8  192875  model/run_comp_checks.py
5c673fa3f1be5ccb6e2509e7f31bfd5000f1e5c32c39486e746edd45ee9e9c39  61862  model/test_model.py
c5f616b75d245d9341183047507fdb546c3c1ff1b5f7c37f6f28a6bd6bba3649  360444  model/test_prototype.py
d5ea22fe1caa947f73262eeccd6690b1039015df1f97e5ce42f3cc45b9eb32ca  16856  model/u1_shell.js
e3787034038585056c503df753f2695ab56df4d181a32bff53c8648183ed909e  5141  model/mono.js
e0e65e4f466d9859787998ab3329fc324fbdddd0fc65ba1e0ca191c4005850ba  14752  model/boot_v28.js
6479c5cc1468ed779060b8aea5bcf1ed9aa56284e647a7ca7b319356128909d0  39597  model/query_engine.js
813b761ed959ba82f4d07e055a54886858d0b82c5b6718b6a32428a46243517d  62781  model/layout-cache.json
59ee4cd078c94ffb98a0a2f40706d77604e143f63c05d7682469a15e952361f9  101571  model/test_load_time.js
347749cc51b5e213bfce9507efcea74320bce170541f9ac74371de235b73623b  5103  model/check_committed_html.py
78aad29c3688cf792e02b549dd162f63beb31123ba3822ea786504b05c59ba1e  14922  model/check_anchor_history.py
6c8501c5b2ba4ffcaefb4a7f43ca4def8abf9fd7a73300fcbb61cca0662452ad  4281  cycle24-work/v44-build/check_v44.py
ab883f34723a3b256f69d5a7382df9a28101d25278405740c5bd6c914a343741  45342  model/cycle20.css
c0686f1123831bcae0c64ae70ee50d1be7ddc3069d6a37575e89d8e8257ac3e5  5952  model/u2.css
9b20b997771b447943bcdf254341ea1e9171c3899c62f3abd2f5fe806d4eaf30  62560  model/detail_v20.js
846451a37bb59773994edbd5b6345d7364766b2973f3439785047af96d4fbdec  9451  model/prefs_v28.js
c6e5d45f45df049d0090aaa304b5216d3d4ebd2f321b275547f5781865d2248b  7992  model/obs.js
36519f5e4762465f22f1349c1004fddc241256d0aaa3b0ed97b5c2ea46a5f570  85347  model/ai-breakthroughs.json
1add18fb9c643bf109e76c500414ca1a562503fc2ba4d673b0d510133ef5ae80  39224  model/physics-bridge.json
5bf275931d4066db9811d137682958d76bf75ca09e88ab323c879dc1aa61f237  19214  cycle24-work/token_inventory.py
7ff6c9c595ccf02af8de23eabe2de9b1c26e58b3f318d1f07b364f61eb9fb637  10048  model/mono.css
23d3c33c5ed66ceb59a644e892b56b46d24eed110f7b6c147488f56afcaabd11  74916  cycle24-work/base-template/mathnet-mathematical-intelligence-network.html
07f796cf366107816831215a4ca0f06ffc48a26b673e02cda5d7415ea3ce3f63  1074  cycle24-work/v44-build/GEMINI-AUDIT-PACK.md
7c65bfd7ba08fe74ea9516a0aa4155a4868ea0832a11eee591619bf5858ba69d  8566  run_all_checks.py
SELF (sha in Drive manifest, cannot self-hash)  cycle24-work/v44-build/closure/CLOSURE-PACK-BL1-6.md
```
