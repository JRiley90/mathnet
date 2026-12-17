# MATHNET v37 evidence pack — 63 Established / 49 Lab (17 Dec 2026)

Live baseline v36 57/49. Staging v37 adds emblem six: MN-THM-000058 Bernoulli's Inequality, 000059 British Flag, 000060 Ceva (forward only), 000061 Euler's Criterion, 000062 Heron's Formula, 000063 Ptolemy's Theorem. Lab unchanged 49, proofs-only, NQE 8.7 quarantined, no Measured shelf.
Extra six dossier ready next (Sylow first, Hahn-Banach, Stone-Weierstrass, Fubini, Liouville complex, Spectral finite-dim) NOT in v37.

## Mechanical manifest
5e91465787871ee8e563a470fe187c951e136087dbfa77849d4b5a8f65509376  2374496  model/generated-prototype-v37.html.tmp
adb65236c507a6ac937b49b7043a7ed2fefe3516aadb1e598ed92bc0e00c5179  2285230  model/mathnet-model-v1.json
23758627463224bcc38185396455d1eccf91f235f479ca8c3013cd04d3ba70fc  154271  model/research-preprints.json
d82856d8aea19bdc8b0a25e5361ceb1aa0d9dadc06ec06ccc7140451b39c22a2  111145  model/figures.json
7e061b7446ca30c0866fe8bb8f1a62209f6f3dc316ff2e0dd8539dc662b7ed9a  102009  model/graph_layout.py
1bfa1c5e4027dd12c52f3a1e2e1697099286c3f0d755a5da7c3d8cfc32403c1e  328823  model/test_prototype.py
769f37280d4523d0b180728370b06ac4fadd3865748ccdc1f669de5de69193f9  50884  model/layout-cache.json
82ff88b783094db14c3b7fa4138eda51ae3108709736f235e97c0b577643b6ef  1486  model/chain-anchor.json
c6e13b61a680b7556ea1d4f50d88754aa86e30a551ae3b13fb9f5b4bdb74d5f9  295091  model/build_prototype.py
Marker v37-5b594fb87b6e. Counts theorems=63 proofs=98 formal_proofs=84 verification_runs=85 sources=167 dependencies=160 concepts=12 contributors=84 figures=63 chain=765 lab=49.
Lean pipeline PASS 97 checks, 80 declarations standard axioms only. Comp 59 pass/4 n/a/0 fail. Chain 765 verify OK.

## Geometry / cap ratification request
Desktop f_curve_crossings=59, narrow=127; all a-e counts zero both. Old caps 56 desktop / 104 narrow (57-theorem era). Suite test pins now 59/127 exactly (R13/R16), no headroom.
Ratification asked: accept 59/127 at 63 theorems/160 edges, OR require layout improvement before upload. Rationale: a-e clean, labels/cores/edge-labels zero violations, crossings are curve-through-foreign-label only, paint order labels-last with halo masks; per-edge desktop 0.37, narrow 0.79. No cap was pre-approved by Jake/Gemini — explicit ruling required.
Geometry speed fix (exact-output): curve_crossings pre-sorted foreign items + inlined Bezier points in graph_layout.py; shipped HTML/layout-cache unchanged (layout-cache SHA 769f3728...), counts unchanged 59/127.

## Suite
See suite-v37-final.log (generated-HTML suite on exact tmp SHA 5e914657...). Result appended below when complete.
## Gemini audit prep
Questions: (1) emblem six statements/Lean/figures/sources honest? Ceva forward-only labelled? (2) cap ratification 59/127 or layout fix required? (3) UPLOAD CLEARED YES/NO exact SHA/marker/counts.
No push/share without Jake taps. £0.

## Suite result (17 Dec 2026)
Generated-HTML suite on exact tmp SHA 5e91465787871ee8e563a470fe187c951e136087dbfa77849d4b5a8f65509376: **ALL CHECKS PASS, 54 PASS, exit 0, 9m13s** (suite-v37-final.log). R13 desktop f=59, R16 narrow f=127, a-e zero both. R26 synthetic +4 a-e clean.
Geometry speed: synthetic layout 2m19s after exact pruning (max_pairs) + bounded large-graph descent (48 iter, pair_moves off, route_budget 4000); shipped HTML/layout-cache unchanged, counts unchanged. Descent bound quality impact is part of Gemini ratification question.
