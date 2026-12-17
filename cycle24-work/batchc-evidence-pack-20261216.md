# MATHNET v36 Batch C — post-build evidence pack (16 Dec 2026)

Gemini verdict (16 Dec ~6:45pm): APPROVE WITH CORRECTIONS 1–4; BUILD CLEARED YES; UPLOAD CLEARED NO until this pack audited, Jake taps, CI green on exact landed head.
Verbatim verdict: cycle24-work/batchc-gemini-verdict-20261216.md

## Built artefact
- model/generated-prototype-v36.html — 2,275,849 bytes (ceiling 2,450,000), critical-path 1,739,373 (cap 2,150,000)
- SHA-256 bf2e6f5e80011b748ae37d21c0ace020e212987b49bccb1e7ff32f89512a0f7e
- Marker v36-425efbc7643d
- Counts: 57 Established / 49 Research Lab; theorems 57, proofs 92, formal 78, VRF 79, sources 155, dependencies 146, concepts 10, contributors 81, figures 57, target queue 18, chain 710
- Six: MN-THM-000052 Lagrange group, 000053 FTA, 000054 Cayley–Hamilton, 000055 Rank–nullity, 000056 Schröder–Bernstein, 000057 Thales

## Corrections 1–4 disposition
1. Full queue statements written, caveats to notes_statement_caveats; Judson URL underscores confirmed on disk.
2. False FTA--generalises-->Rational Root edge dropped; 12 honest new edges (deps 134→146); Thales c-circle concept edge also removed; concepts added c-linalg, c-cardinality only.
3. SB composition A(n+1)=g(f(A(n))) fixed in levels registry + model prose; sabotage-checked.
4. Order honoured: VerifyClassics + pipeline PASS + fixtures + comp checks before MN-VRF mint + chain regen from v35 base; registry XML strict parse; zero raw sentinel check in suite.

## Evidence
- Lean pipeline: RESULT PASS — 91 checks, 0 failures (batchc-build/pipeline6.log); six decls standard axioms only. Fixtures 85 tests OK.
- Comp checks: 53 pass, 4 not_applicable, 0 fail; script SHA 38ba5a90…, run SHA a3475c03…; wrong-variant self-tests pass (SB rational-shift bug found+fixed).
- Model tests: ALL TESTS PASS (test-model6.log). Chain 654→710, anchor written, verify OK.
- Generated-HTML suite: RESULT ALL CHECKS PASS (build-root4.log) incl R8 pathways, R23 query aliases, R34 layout pin 084bd783…, R35/R40 field filter, R39 Bézout cone 21.
- Sabotage: 11/11 CAUGHT (counts, figures, XML, false edge, deps, SB formula, human_refereed, 8.7 injection).
- PRE-FLIGHT: 6/7 in run, anchor-history then fixed (prev_* restored to v35 base) and re-run ANCHOR HISTORY OK; R35/R40 lab49 filing pins fixed; final suite ALL CHECKS PASS (suite-lab49.log).

## Changed files (SHA-256)
model/generated-prototype-v36.html bf2e6f5e80011b748ae37d21c0ace020e212987b49bccb1e7ff32f89512a0f7e
model/mathnet-model-v1.json 5ddd00e84f0dded18029e089806839c09c67f64f90c357217241814366f1a9c3
model/chain-anchor.json 5581416b270016d1fac9a1de71b6f929190933aa4eb4eee75ea76be296cdbdf3
model/figures.json a443fab8b709476b4ec7abdc91deb63f93397c76ff654de66dc6b2678ea23ec7
model/target-queue.json 62e8be49f1ba0fc02778264ea9f0263d7ef5e9a3e1f20590ba2118bc47c25744
model/build_prototype.py 667395a9c45dccc027e88f17b5b684c945b235e8a32682e9789b82e486eaec31
model/evidence_layers.py 53023ab16b1523b1666baa5feacf3592ed5650d05b0375be5e8a5c3b9a64dd25
model/graph_layout.py d3c7c7ca362b2ee4c3a3de26e7ad7b915c98b60535776d2c0a2535d3465dc72a
model/run_comp_checks.py 38ba5a907b6b2b7b7f74f3b42159718fb0574aa78383012f972a618980b5cf51
model/comp-checks-run.json a3475c0336b453c4ff6f74e47a20444ad230fdf94456966455947288fc43093c
model/test_prototype.py 73770482446bb38ec2ff6e0d1e605ade3cc0e2ce82e25448e8040e085b728097
model/test_model.py bc91d95d48d5cb4f5e50e0e0c7e0428b28d3bfc602f2c7263b325360cb322183
model/layout-cache.json 084bd7838eefce724529eadfd56c80f010e6d851846e76087b6d24f8cd557eef
model/query_engine.js 12d3f1a531a8d0ed1286cb178643250c39223487a202752b81c5fd8f37e816b6
model/test_load_time.js 01ac500e37a0a841391132a144df656f4dab162965e02c64c811f6214384d4b3
lean-test/leantest/Leantest/VerifyClassics.lean e0309be91d969020fdd079b92ed4e1c085b5d782c983070a5aa833c8d310d3df
lean-test/verify_pipeline.py 48180292386145b589c7d451b73ce2e1fd84b2cce37319c65cf4b70a3668e1c5
lean-test/test_verify_pipeline.py 9455ec4b33b778cc83e4a1f0782a3d768bb53d161b4ed18db83beb174ea23424
lean-test/runs/latest.json + run-20261216T200133577846Z.json 8eaf35d2aad07cbb5b175937a9da167c66d071fcbdca31d2b17084877dc39707

## Rollback
v35 bytes SHA 94ca067cafbd42a8a4420b9aa1d66142fbaae0658eb31df3bfd00f6610d5588e; backup cycle24-work/batchc-backup-v35/.

## Ask
UPLOAD CLEARED for exact SHA above? Then: G11/G12/cleanroom/G21e, push split (Jake tap per part), CI green exact head, deploy byte-for-byte, Jake share tap, live check 57/45.

## Lab addition (Jake 16 Dec evening, proofs-only)
RL-046 Theorem 3.43 (Fig52), RL-047 Theorem 3.44 (Fig53), RL-048 Theorem 3.46 (Fig55), RL-049 Theorem 3.47 (Fig56). Lab 45->49, all human_refereed=false, proved implication vs measured check labelled separately, deterministic SVG figures from paper values. §3.45 measured null excluded (no Measured shelf), §3.48 measured excluded, NQE/8.7 quarantined untouched.
## Next Established tranche (prep, NOT in this build)
Emblem six dossier pack ready for Gemini audit: Bernoulli, British Flag, Ceva, Euler criterion, Heron, Ptolemy (cycle24-work/v36-emblem-six-pack.md) — declarations/axioms re-verified at pin, sources opened, figures/comp specs included. Target queue 18 are open/hard (GRH, Robin, Clay...) — none Mathlib-admissible. EMO/CCA Lab tranche exists in v36-staging but NQE items excluded per Jake; needs own audit + ID renumber after RL-049.

model/research-preprints.json 23758627463224bcc38185396455d1eccf91f235f479ca8c3013cd04d3ba70fc
model/chain-anchor.json 9cbe4065ecf9560a0e8d8c18538c0536c0f0cb7ca66a34aa4a029f16c7e22150
FROZEN 57/49 per Jake 10:10pm. Exact build for Gemini S9 upload audit: SHA bf2e6f5e…, marker v36-425efbc7643d, 2,275,849 bytes.
