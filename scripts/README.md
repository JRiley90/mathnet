# mathnet-scripts

MathNet checker and repair scripts from Google Drive. For each duplicate group, only the newest copy is included.

Language: Python.

**Status: UNVERIFIED.** Nothing here was run in this job. `py_compile` was run as a syntax check only, which is not verification.

Note: `v44-round6-check_physics_briefing.py` contains two local path strings inside test data (lines 378 and 421). They are not credentials.

## Files

| File | Language | Purpose | Dependencies (imports) |
|---|---|---|---|
| check_physics_briefing.py | Python | Validator for the v44 physics-bridge briefing pack. | standard library only |
| v44-round5-check_round5_fixC.py | Python | Round5 fix C checker: Lab exact plots + pinned figure instances. | standard library only |
| v44-round6-check_physics_briefing.py | Python | Validator for the v44 physics-bridge briefing pack (Round 6). | standard library only |
| v44-round6-check_round6_fixC.py | Python | Round6 fix C checker: Lab exact plots + pinned figure instances. | standard library only |
| v45-round2-check_v45_round2.py | Python | MATHNET v45 Round2 lock validator. | standard library only |
| v45-round4-lab-check_lab_plots.py | Python | Validator for MATHNET v45 Round4 surgical repair of the Lab plots. | standard library only |
| v45-round4-lab-generate_lab_plots.py | Python | MATHNET v45 Round4: surgical repair of the Round3 exact-value Lab plots RL-106..RL-123 (Theorems 3.102..3.119), per Gemini Round3 blockers. | standard library only |
| v45-round4-schema-measure_slimming.py | Python | MATHNET v45a slimming proof (Round4 schema leg). | standard library only |
| v45-round4-world-build_schema_measured_round4.py | Python | MATHNET v45 Round4 WORLD: exact-schema measured rerun on repaired Round4 world12 (simulation only, Gemini Round3 blocker d). | statistics |
| v45-round4-world-check_facts.py | Python | R33 checker (Round4 deterministic: sorted(tokens) at every output-affecting iteration, so stdout is hash-seed independent). | standard library only |
| v45-round4-world-check_v45_round4.py | Python | MATHNET v45 Round4 WORLD deterministic checker (world + lab + schema + lean pin + byte ledger). | standard library only |
| v45-round4-world-repair_world12_round4.py | Python | MATHNET v45 Round4 WORLD surgical repair (deterministic, £0, no model edit). | standard library only |

Third-party Python packages imported: statistics.

See SOURCES.md for the Drive file ID of each file.
