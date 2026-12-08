# EMO full-table formalisation — report

7 Dec 2026. Workdir: `emo-completion/tables/`. Status: **complete for the
table layer** — both machine tables (M* for TQBF, M_SAT for SAT) are
formalised in Lean 4.36.0, all files compile with exit 0, and every
headline theorem depends only on the standard axioms
(`propext`, `Classical.choice`, `Quot.sound`; no `sorryAx`, no
`native_decide` anywhere).

## 1. Files and method

| File | Lines | Contents |
|---|---|---|
| `EMO_Tables_Data.lean` | 2,477 | Generated: structured tables (M* 1,324 rows, M_SAT 999 rows), state/symbol types, abstract reachable sets (M* R2=43, R1=55; M_SAT R=111) |
| `EMO_Tables_Codes.lean` | 2,392 | Generated: the same tables as Nat-code literals |
| `EMO_Tables.lean` | 2,040 | Codes + correspondence lemmas, fixpoint checkers, structured fixpoint derivations for both machines |
| `EMO_Tables_Bridge.lean` | 2,201 | M*: concrete step semantics, invariant, static audits, §3 rule identity, L3 patterns, undefined-pair census |
| `EMO_Tables_Bridge_MSat.lean` | 1,848 | M_SAT: step semantics, invariant, synchronisation traces, discharge facts, per-base census, undefined-pair census |
| `EMO_Tables_Connect.lean` | 219 | Trace-level packages (φ_M ERR-freedom, mark discipline, sync discharges) and the connection to `EMO_Completion_Cores.lean`'s `evalQ_correct` |
| `AxiomCheck.lean` | 35 | `#print axioms` for the 31 headline theorems |
| `gen_tables.py` | 486 | Generator: filed CSVs → Data/Codes |

Method: reflection over Nat-coded tables. Every finite check is a Bool
function over the code literals, proved `= true` by `decide` — i.e. by
kernel reduction of Nat literals (kernel-accelerated), never
`native_decide`. Structured ∀-statements about the machines are then
derived from the code-level checks through correspondence lemmas
(`tableC_eq`, `R2C_eq`, `RC_eq`, `enabledC_code`, `dangerousC_code`,
`succC_code`, `lookupC_eq`, …), each itself proved by `decide` or by
short structural proofs. Total: 492 theorems, 273 `by decide` proofs.

### Trust boundary (precise)

- **Kernel-checked:** every proof term in the six Lean files, including
  all `decide` reductions. A wrong table entry, a wrong reachable set,
  or a false checker would make the corresponding `decide` fail.
- **Checker soundness** rests on the correspondence lemmas tying the
  Nat literals to the structured tables and the structured predicates
  (`enabled`, `dangerous`, `succ`, `lookup`) to their code versions.
  These lemmas are themselves kernel-checked; there is no unverified
  reflection gap.
- **The one non-kernel link** is CSV → `gen_tables.py` → Data/Codes.
  Mitigations, all verified this session: re-running the generator
  reproduces both files **byte-identically**; the CSV SHA-256 pins in
  the file headers match the filed CSVs (M*
  `36e27ee13500bb7a3ba31eb1b07ab9d6872cdf7d43ba7f7b3277e857c793db73`,
  M_SAT `1f41af310362d866fc320d5f360c42d10bffd56a939a7157b2678442ec3e72b2`);
  and the formalisation re-proves closure, no-duplicate-pairs and the
  firing censuses from the literals, so a transcription error in the
  table or the reachable sets would fail those checks rather than pass
  silently.
- **Faithful-formalisation caveat:** the kernel verifies properties of
  the formalised tables and step semantics as defined in these files.
  That these definitions faithfully encode the intended machines of
  S1/S2 is a modelling judgement — supported by the CSV provenance
  above and by the §3 rule identity (§2.2), but ultimately for human
  audit, exactly as with any formalisation.

## 2. Properties proved (exact theorem names)

All names below are in namespace `EMOTables.MStar` or
`EMOTables.MSat` as indicated. Axioms for the 31 headline theorems are
in `axiomcheck1.log`: standard axioms only in every case
(`MSat.sigma_write` uses only `propext, Quot.sound`).

### 2.1 M* — abstract fixpoint layer (`EMO_Tables.lean`)

- `R2_closed_rows` — R2 (43 abstract nodes) is closed under every
  enabled table row.
- `R2_no_dangerous_rows` — no row is dangerous (sets a mark of a kind
  already present) at any R2 node. This is the D2 fixpoint fact behind
  φ_M.
- `R2_entry_unique` — entry vectors are unique per state on R2.
- `table_nodup_pairs` — the 1,324 rows have distinct (state, read)
  pairs, so `lookup` is a genuine function.
- `kind_preserved` — every row writes a symbol of the same kind it
  reads.
- Census: `R2_enabled_rows` (1,008 firing rows), `R2_never_fire_rows`
  (316 rows never fire on R2), `table_length` 1324, `R2_length` 43.
- D1 layer (R1, 55 nodes): `R1_closed_rows`, `R1_no_dangerous_rows`,
  `R1_L2`, `R1_proj` (R1 projects onto R2).

### 2.2 M* — semantics, audits, rule identity (`EMO_Tables_Bridge.lean`)

- Step semantics: `step_facts`, `inv_step`, `inv_stepN`, `inv_initial`,
  `at_most_one_mark` (≤1 mark of each kind on every reachable tape),
  `entry_vector`, `step_uses_firing_row` (every step from a reachable
  configuration uses one of the 1,008 firing rows), `alternation`
  (between two sets of kind k there is a clear of kind k).
- Static audits: `f_preserved`, `q_preserved`, `c_preserved`,
  `k_preserved`, `x_change_bases`, `a_change_btat`, `setters_bases`,
  `clearers_bases`; counts `set_count` 111, `clear_count` 158,
  `preserve_m1_count` 506, `preserve_m0_count` 549,
  `move_right_count` 694, `move_left_count` 343, `move_stay_count` 287.
- **§3 rule identity (D8):** `rule_identity : ∀ s y, lookup s y = rule s y`
  — the filed table and the §3 prose rule (encoded directly from the
  text as `rule`) agree on all 1,892 (state, symbol) pairs. This
  upgrades D8 from computational evidence to a kernel-checked identity.
- L3 patterns: `goc_always_right`, `goc_formula`, `nextc_pattern`,
  `readx_pattern`, `btat_store`, `btat_combine_root`,
  `btat_combine_step`, `rowmark_marked_C`.
- Definedness: `defined_uniform` (definedness depends only on the base
  state), `allowed_defined` (every allowed pair is defined),
  `undefined_count` (568 undefined pairs of 1,892),
  `no_undefined_halting` (ACC/REJ pairs are never undefined — stated
  as: `lookup .ACC y ≠ none ∧ lookup .REJ y ≠ none`, i.e. both halting
  states are defined on every symbol; equivalently the 568 undefined
  pairs all sit in non-halting states).

### 2.3 M* — connection layer (`EMO_Tables_Connect.lean`)

- `phiM_err_free` — **φ_M ERR-freedom in trace form**: from any
  invariant configuration, every step keeps ≤1 mark of each kind and
  uses a row that is not dangerous at the current abstract node.
  `phiM_err_free_initial` specialises to unmarked initial tapes.
- `stepR_eq_step`, `stepRN_eq_stepN` — D8 lifted to the step semantics:
  the rule-driven machine and the table-driven machine make identical
  runs.
- `btat_combine`, `btat_combine_root'`, `combine_true_iff`,
  `evalQ_cons_combine` — the BTAT rows compute exactly the cons-case
  combine of `EMOCompletion.evalQ` (`||` for ∃, `&&` for ∀);
  `evalQ_combine_correct` restates `EMOCompletion.evalQ_correct` at
  that combine step. This is the formal link between the table
  semantics and the abstract evaluator core.

### 2.4 M_SAT — abstract fixpoint layer (`EMO_Tables.lean`)

- `R_closed_rows` — R (111 abstract nodes) closed under every enabled
  row.
- `R_no_dangerous_rows` — no row sets a mark bit already present at
  any R node.
- `R_entry_unique3` — entry (β, α, d) triples unique per state on R,
  **with a REJ exemption** (see §3).
- `table_nodup_pairs`, `kind_preserved`.
- `sigma_write` — the σ-write discipline in its corrected form (§3):
  every row writing σ∧¬d either writes d=1 or reads σ∧¬d.
- Synchronisation facts (abstract forms): `findb_beta`, `finda_sync`
  (at FINDA all of β/α/d present), `endcmp_bits` (at ENDCMP β and α
  absent), `setb_bits`, `nextblk_bits`, `sigma_d`, `zero_vec`.
- Census: `R_enabled_rows` (827 firing rows), `R_never_fire_rows`
  (172), `table_length` 999, `R_length` 111.

### 2.5 M_SAT — semantics and audits (`EMO_Tables_Bridge_MSat.lean`)

- Step semantics: `step_facts`, `inv_step`, `inv_stepN`, `inv_initial`,
  `at_most_one_bit`, `sigma_subset_d` (σ⊆d co-location on reachable
  tapes), `exists_marked_cell`, `no_marked_cell`,
  `step_uses_firing_row`.
- Synchronisation traces: `finda_sync_trace`, `findb_beta_trace`,
  `endcmp_trace` — the sync facts as statements about concrete
  reachable tapes (marked cells exist / do not exist).
- Static audits: `f_preserved`, `bitB_static`, `bitL_static`,
  `neg_static`, `v_change_only_inc`, `v_change_count` (2 rows change
  the V bit, both in INC).
- Per-base census: `censusC` / `census` — row counts and read-symbol
  counts per base state match the expected table (`rowsExpected` /
  `readsExpected`) for all 20 bases.
- `discharge_all` — the twelve read-kind/move discharge facts (the
  table-level forms of the records §2.1 repairs): per-base read kinds
  for LIT1/TOFIRST/FINDA/PEEK/FINDB/SETB/ENDCMP/SKIPLB/NEXTCL/RETRY/
  RETRY1/INC, ENDCMP reads V moving right, and the stay-move facts
  for the #-reading rows of FINDA/INC.
- Undefined pairs: `undefined_count` (476 of 1,475),
  `undefined_halting` (ACC and REJ are undefined on every symbol —
  they have no rows, as halting states should).

### 2.6 M_SAT — connection layer

- `msat_mark_discipline` — trace form: ≤1 of each mark bit, σ⊆d
  co-location, non-dangerous step rows.
- `msat_sync_discharges` — FINDA/ENDCMP/FINDB sync facts packaged for
  traces.
- `msat_step_discharge` — every step's row satisfies the twelve
  discharge facts.

## 3. Two findings from the formalisation (honesty items)

Formalising the hand-proof claims caught two statements that were
false as first encoded. Both are immaterial to the theorems, but the
records should carry the corrected forms:

1. **M_SAT entry uniqueness needs a REJ exemption.** REJ is entered
   with d=0 and with d=1 (every other concrete state has a unique
   (β, α, d) entry triple). REJ is halting (no rows), so nothing
   depends on it. The checker (`entryUnique3C`) and
   `R_entry_unique3` now carry the exemption explicitly
   (hypothesis `n₁.1 ≠ State.REJ`).
2. **The σ-write claim needed its identity-write case.** 72 rows write
   S[ns]/S[ps] (σ=1, d=0) reading the same symbol — identity writes.
   No row sets σ from 0 without d, and no row clears d while writing
   σ (verified against the CSV). `sigma_write` is therefore the
   disjunction: a σ∧¬d write either writes d=1 or reads σ∧¬d; the
   second case never occurs on invariant tapes (σ⊆d co-location),
   which is how `step_facts` discharges it.

## 4. Measurements

Compile times are wall-clock on this machine (Lean 4.36.0,
`LEAN_PATH` = tables dir, plus Cores/Mathlib paths for Connect);
compilation includes kernel checking of all `decide` proofs, so these
are also the re-verification times from scratch.

| File | Compile | Result |
|---|---|---|
| `EMO_Tables_Data.lean` | 12.6 s | exit 0 |
| `EMO_Tables_Codes.lean` | 18.1 s | exit 0 |
| `EMO_Tables.lean` | 652 s (10m52s) | exit 0 |
| `EMO_Tables_Bridge.lean` | 618 s (10m18s) | exit 0 |
| `EMO_Tables_Bridge_MSat.lean` | 300 s (5m00s) | exit 0 |
| `EMO_Tables_Connect.lean` | 8 s (imports prebuilt) | exit 0 |
| `AxiomCheck.lean` | 4 s | standard axioms only, all 31 |

Full fresh re-verification of the table layer ≈ 27 minutes
(≈ 30 minutes including `EMO_Completion_Cores.lean`, 209 s under
contention when last measured). Size: 4,869 generated data lines
(Data+Codes) and 6,308 proof/definition lines (Tables+Bridge+
Bridge_MSat+Connect), 492 theorems. The bulk of compile time is
kernel reduction of the 273 `decide` checks over the code literals —
that is the cost of kernel-checked, rather than trusted, finite
verification, and it is paid once per fresh build, not per use
(oleans load without re-checking).

## 5. What remains unformalised, and why

The table layer is complete; the **positional layer** is not
formalised. Specifically, none of the following is proved in Lean:

- That M*'s sweeps reach BTAT carrying the correct child values for
  the quantifier tree of an encoded TQBF input — i.e. the
  L_semantic/L_term induction over concrete configurations (phases,
  head positions, row/variable layout on the tape).
- Halting and ACC/REJ correctness on encoded inputs for either
  machine (M* accepts iff the TQBF is true; M_SAT accepts iff the
  formula is satisfiable), including the input-encoding lemmas.
- The runtime bound formula for M* (the C(3,ε) accounting is proved
  at the abstract level in `EMO_Completion_Cores.lean`; the link from
  concrete step counts to that accounting is not formalised).
- M*'s D1 layer is formalised abstractly (R1 fixpoint facts), not as
  concrete positional statements.

Why: these need a phase/positional induction over concrete
configurations — per-state-family lemmas about head position and tape
layout — which is a different and larger development than the table
layer. For scale (estimate, not measurement): the step semantics +
invariant + trace corollaries here took ≈ 2,200 lines for M*; a
positional induction with phase lemmas for each of the 17 M* base
states and each tape region would plausibly run to several times
that. The abstract halves are in place (`evalQ_correct` for the
quantifier recursion, the constant accounting in the Cores file, and
now the combine-level link `evalQ_cons_combine`/`btat_combine`), so
the remaining gap is precisely the concrete-sweep induction, which
continues to rest on the hand proofs and the exact batteries
(M_SAT 5,273 instances / 0 failures; M* 13,402 / 0) recorded in the
EMO completion records.

Also unchanged by this work: Theorem 5.1 remains ETH-conditional;
neither EMO result is human-refereed; specialist human audit and
independent human replication remain outstanding (records §8).

## 6. Lab-record upgrade wording (exact)

For `emo-51-43-records.md` §8 / the MATHNET Research Lab records for
EMO 5.1 and 4.3, replace the "full-table formalisation outstanding"
item with:

> **Table layer machine-checked (7 Dec 2026).** Both machine tables
> (M*, 1,324 rows; M_SAT, 999 rows) are formalised in Lean
> (`emo-completion/tables/`): abstract fixpoint closure and
> no-dangerous-rows on the reachable sets (M* R2=43/R1=55, M_SAT
> R=111), entry uniqueness (M_SAT with a halting-REJ exemption),
> no-duplicate (state, read) pairs, kind preservation, firing
> censuses (1,008/1,324 and 827/999), undefined-pair censuses
> (568/1,892 and 476/1,475), the §3 rule identity for M* (table =
> prose rule on all 1,892 pairs), φ_M ERR-freedom and the M_SAT mark
> discipline in trace form, the FINDA/ENDCMP/FINDB synchronisation
> discharges, and the BTAT combine link to the abstract evaluator
> (`evalQ_correct`). All files compile with exit 0; every headline
> theorem depends only on the standard Lean axioms (no `sorryAx`, no
> `native_decide`). The formalised tables are tied to the filed CSVs
> by generator provenance (byte-identical regeneration; SHA-256 pins
> in the file headers). Caveats: this machine-checks the table layer
> of the formalised machines — that the formalisation faithfully
> encodes the intended machines remains a modelling judgement for
> human audit; the positional/sweep induction (concrete runs reaching
> BTAT with correct child values, ACC/REJ correctness on encoded
> inputs, runtime accounting) remains with the hand proofs and
> batteries. Theorem 5.1 remains ETH-conditional; neither result is
> human-refereed.

Chip changes for the Lab records:

- "Full-table formalisation outstanding" → **"Table layer
  machine-checked (Lean, kernel-verified)"** with the caveat above.
- "Specialist human audit outstanding" → **unchanged**.
- "Independent human replication outstanding" → **unchanged**.
- "Not human-refereed" labelling → **unchanged**.
- 5.1 ETH-conditional labelling → **unchanged**.
