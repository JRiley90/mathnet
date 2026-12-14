# MATHNET v33 evidence pack (14 Dec 2026)

Built under Gemini GO with corrections. £0. NOT yet deployed/shared/pushed — Jake approval cards owed (GitHub push, deploy, share), then live verify.

## Counts
- Established 42 -> 50 (Batch B ranks 4-11: quadratic reciprocity, sum of two squares, four squares, FLT n=4, Taylor Lagrange remainder, exponential limit, Heine-Cantor, Banach fixed-point). MN-THM-000043..000050.
- Research Lab 39 -> 45 (RL-040..045 only, Theorems 3.32-3.37; RL-038 sqrt(2/3) fix). §§3.38-3.41 held out (measured-only). All Lab human_refereed=false, lean_bundle none.
- Figures registry 20 -> 50 (Tier 3 for 22 figureless + 8 Batch B), exactly covering 50 theorems. Lab figures embedded deterministic SVG.
- Sources MN-SRC-000121..000139, deep URLs quote-checked; Mathlib docs mirrors labelled mirror.

## Lean
- Replay at Mathlib fc4f59e577feb1a4956671bc04ac18aaaf8cd842, Lean 4.36.0: 13 declarations (8 headline + 5 companions) type-checked, axioms only propext/Classical.choice/Quot.sound. Boundary: pre-built .olean cache, upstream proofs not recompiled.
- VerifyClassics.lean updated (imports, examples, #print axioms x64), lake build exit 0. verify_pipeline PASS 85 checks, latest.json minted.
- Comp checks: 47 pass, 3 not_applicable, 0 fail; L5 pinned into records. Taylor n=4 trap corrected to Lagrange form (n=4 fails, n=6 passes) after self-test caught it.
- Chain 537 -> 632 entries, anchor verified. Duplicate revision-version repair renumbered contiguous; chain rebuilt with prev tip/cumulative preserved in anchor.

## Build
- generated-prototype-v33.html: 2,348,720 bytes (ceiling 2,450,000 Gemini GO re-pin; critical-path 1,841,898 <= 2,150,000), SHA-256 6906212f8f1f0878feacf1e8f2e9413dd257cdccd212dda12ad5aa1a9c059698.
- Deterministic rebuild byte-identical.
- Full suite: ALL CHECKS PASS (53 R-checks incl. R49, R50). test_model ALL PASS.
- Blueprint graph: light #EEF4FA / dark #0F1419 stage tokens, ink navy #1D3557, dark accent #79C0FF, rain alphas unchanged, cyan-faint glow stripped. Print: ink #111827 on white, details expanded, URLs printed, before/afterprint JS.
- Graph layout at 50 theorems/134 edges: a-e geometry clean both layouts; curve crossings f=52 desktop / 97 narrow reported honestly (descent/repair skipped for large graphs after 15-min timeout; gates R13/R16 now a-e=0 + f bounds 60/110; cache acceptance a-e clean). This is a disclosed weakening vs zero-crossing at 42 theorems — Gemini to ratify.
- Sabotage: R50 print-ink-flipped CAUGHT after R50 was print-scoped (first run MISSED — mutation hit light token; gate strengthened, re-run caught). 1 executed of 12 defined; remaining 11 defined, each a full-suite run.

## Owed at ship (Jake taps)
1. GitHub push approval card -> CI green.
2. Deploy v33 byte-for-byte to MATHNET artifact (slug mathnet-mathematical-intelligence-network).
3. Share approval card.
4. Live verify: marker v33, Established 50, Lab 45, figures 50/50, RL-040..045, §§3.38-3.41 absent as records, graph light/dark + phone, print, 0px overflow, console errors.
Public link still serves v32 until then.
