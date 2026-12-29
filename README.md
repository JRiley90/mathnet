# MATHNET — The Global Mathematical Intelligence Network

**Owner:** Jake Riley (UK) · **Formal verification:** Lean 4 + Mathlib

MATHNET is a collection of proven, checkable mathematical proofs from the wider mathematical literature, shown with their evidence, ancestry, alternative proofs and sources. The prototype is a static web page generated from a relational data model.

> **STATUS**
>
> Status labels in this repository (for example PROVED, VERIFIED, "Established") mean checks by MATHNET's local Lean pipeline and its test suites. They are **not peer review**.
>
> This repository is a public archive of **v45** (last commit 26 Dec 2026).

> **CORRECTION**
>
> v45 shows RH as Established, which is wrong. RH is unsolved per the Clay Mathematics Institute. The 21 Nov 2026 Lean FRO/Mathlib certification is unrefereed and not replayed by MATHNET. v48 files RH as Frontier · External Lean-Certified · Unrefereed / Not CMI-Settled.

Book manuscripts are not part of this repository.

## Scope (Jake's corrections, 5 Dec 2026)

- **World proofs only.** MATHNET's collection is PROVEN, CHECKABLE proofs from the ENTIRE WORLD — not from Jake's work. Jake's own work (NQE, EMO, CCA, Ingression, EVG, Synthetic Minds, his books) does NOT go in as collection records unless and until it independently meets the same bar as any other world proof (established literature + human review, per spec §5.2).
- **Five evidence dimensions, no Lean gate.** Established results with traceable proofs qualify; a theorem does NOT need a Lean formalisation. Five separate evidence dimensions on every proof page, never conflated: (1) established proof in recognised literature, (2) peer-reviewed publication, (3) formal Lean verification, (4) independent reproduction, (5) AI contribution to discovery or formalisation. Each shown present / absent / unknown.
- **Proof Ancestry Timeline + three-way AI split.** Every theorem page shows its ancestry timeline (definitions, lemmas, earlier theorems, in order established, dates/authors/sources where traceable). AI discovery, AI formalisation and AI verification are fundamentally different achievements and are never conflated. AI formalisation is never presented as discovery.
- **Frozen distinctions:** (1) Discovery order is NOT logical dependency order — the Ancestry Timeline shows them separately. (2) Alternative proofs are preserved — no single definitive ancestry; each proof route has its own timeline and evidence dimensions.

Note: the 5 Dec 2026 scope also said "MATHNET is ONLY for proven mathematical proofs" and put open problems and conjectures, including Riemann, outside the collection. The v45 content does not match that frozen scope; see the CORRECTION above.

## What's in the repository

- `model/generated-prototype-v45.html` — the v45 prototype page. Open it in a browser.
- `model/mathnet-model-v1.json` — the relational data model (the source of truth for the generator).
- `model/build_prototype.py` — generates the prototype from the model.
- `model/assets/` — versioned data and third-party notices (`third-party-notices-v45.txt`).
- `lean-test/` — Lean test files, the Lake project (`lean-test/leantest/`) and the verification pipeline (`verify_pipeline.py`) with its run records.
- `run_all_checks.py` — runs the repository checks.
- Research, specification and audit files, cycle logs and evidence packs, and earlier prototype builds.

## How to run the checks

```bash
python3 run_all_checks.py
```

The Lean project is pinned in `lean-test/leantest/lean-toolchain` to `leanprover/lean4:v4.36.0`, and `lakefile.toml` requires Mathlib `v4.36.0`. The GitHub CI workflow (`.github/workflows/mathnet-ci.yml`) runs the model, pipeline-unit and generated-HTML suites. It does not run the live Lean pipeline, because the runners have no Mathlib cache; the live run is done locally.

## Lean test record (5 Dec 2026)

From `03-lean-test.md`: Lean 4.36.0, Lake 5.0.0, elan 4.4.0. Kernel-checked run on 5 Dec 2026, exit 0, for `2+2=4`, `3 ∣ 12`, `a+b=b+a` and `1+2+3=6`. The Mathlib check of the four classical theorems (Euclid's infinitude of primes, irrationality of √2, sum 1..n, Pythagoras) is recorded against Mathlib rev `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`.

## Known discrepancy (flagged, not hidden)

The research file (§Scope, "Five evidence dimensions") lists a different five-dimensions set (mathematical maturity, proof ancestry, AI discovery, formal verification, human verification) from the frozen spec §3.3 (literature, peer review, Lean, independent reproduction, AI contribution). **The spec is authoritative** per Jake's 5 Dec 4:39pm clarification; the prototype uses the spec's five.

## Licence

- Code: MIT License — see `LICENSE`.
- Content: Creative Commons Attribution 4.0 International (CC BY 4.0) — see `LICENSE-CONTENT.md`. Third-party material is listed in `model/assets/third-party-notices-v45.txt`.
