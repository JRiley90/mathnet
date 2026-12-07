# MATHNET Cycle 24 Increment 2 — Evidence Pack

## 0. What Gemini is asked to verify
Cycle 24 Increment 2: RH DEEPENING (Gemini Part 3 Increment 2 build in the shared Doc). Muse verified every claim in Gemini's build against primary sources before integrating (Sutherland's grh/shortgrh verification pages, the Lean FRO + Mathlib Initiative joint statement, the Robin1984 and schoenfeld-rh-lean repositories, Schoenfeld 1976, the pinned Mathlib checkout, recomputed arithmetic) — claim-by-claim verdicts in §4 (log §2.1), with two attribution corrections (Schoenfeld composition split; comparator/pp.all scope), one precision fix (code lines), one relabel (π-form). Integration: RH Level 3 pilot text ("How this proof was checked"); community-certification branch in the derived L3/L4 text (fixes a pre-existing false "Type-checked locally" claim for RH/FLT/Poincaré); 3 new sources + 2 contributors; FML-000041 certification arithmetic_consequences; RH Level 1 precision edits; 3 glossary entries; new guard R30 + 4 break-proofs. Model staged from the Cycle 23 base, ONE regeneration (chain 422 → 427). Disk only — NOT uploaded, NOT deployed. Verdict wanted: (a) RH L3 text accurate against the primary sources (statement, 175,187 modules, sandbox rebuild, three comparators, kernels incl. formally verified con-leche/con-ron, zeta-free compositions, Robin boundary arithmetic, Schoenfeld ψ vs π attribution, honest boundary); (b) community L3/L4 branch correct and complete (no local-type-check claim remains for any community theorem; statement-declaration framing right); (c) model staging sound (new sources/contributors, status_sources binding, FML certification extension, Level 1 edits, single regeneration, T20 intact, scores unchanged justified); (d) glossary entries accurate, examples verbatim, R28c χ/Λ extension sound; (e) R30 guard sound and break-proofs adequate; (f) deviations in log §2.4 acceptable; (g) cleared for upload or fixes required. WORKING-SPLIT (Jake, 7 Dec 2026): for every flag, write the FULL FIX (complete replacement code/text) in the shared Doc — not just a description. Muse applies + re-verifies.

Build under audit: `model/generated-prototype-v25.html`, 1,612,941 bytes, SHA-256 `bb92e83c34ce69de9a855b37c6a8b7aad6bef320a0b848700fd10713798a48ae`. Model: pre (Cycle 23 base) `840b59db684db8fa4929c22f1bd140160efc80dcd5ddb3eb0e1af93b5bfb3ac1` → post `2f033f319862ce014fc76dbab8b8b62e4d06c144dbd5f0f20e24014269d9587a`; chain 422 → 427, cumulative `84ce0d1677aa…` → `c3b666388807…`. Status bar recomputed, unchanged: 34 Established · depth 5.0 of 6 · strength 77/100 (RH 94/5 — no evidence-dimension change, no score change).

## 1. Changed files (SHA pins, pre → post)
- `model/build_prototype.py`: pre `51b34f9190ec4c20…` → post `93badb04fbc4f9fb…`
- `model/test_prototype.py`: pre `dc6104badba0e175…` → post `7df8e2bf771a9709…`
- `model/learn_guide.py`: pre `975fd10584bd32d2…` → post `b57dcb7cc7b424b0…`
- `model/check_committed_html.py`: pre `591c4dc9be986fb1…` → post `27914bc0d8ba0738…`
- `run_all_checks.py`: pre `f4c78dec66b7fb44…` → post `97d66c5a5a0ad6a5…`
- `model/mathnet-model-v1.json`: pre `840b59db684db8fa…` → post `2f033f319862ce01…`
- `model/chain-anchor.json`: pre `111cd7e4bba68cee…` → post `9b7e4a30b7b08f95…`
- `model/generated-prototype-v25.html`: new, `bb92e83c34ce69de…` (1,612,941 bytes)
- `cycle-24-log.md`: §2 appended, `1d6650c5e26a8b17…`
- `cycle24-work/stage_inc2.py`: new, `49f53a7bc88da3af…`
- `cycle24-work/breakproofs/break_r30.py`: new, `812608325af4ea56…`
- Pre-increment code files recovered from repo head `2cc0d8b896df6fea2614fca483d35521a9994ec6` (Increment 1 ship) into `cycle24-work/prefix-inc2/`.

## 2. Diffs (pre-increment → shipped)
### Diff: model/build_prototype.py
```diff
--- a/model/build_prototype.py
+++ b/model/build_prototype.py
@@ -8,10 +8,12 @@
 
   python3 build_prototype.py
 
-Writes: generated-prototype-v24.html (next to this file; Cycle 24
-Increment 1 adds the copyright/licence footer and the public
-proof submission channel — generator + CSS + test-guard only,
-model and chain untouched)
+Writes: generated-prototype-v25.html (next to this file; Cycle 24
+Increment 2 deepens the Riemann Hypothesis record — verified
+Level 3 checking account, community-certification L3/L4 honesty
+branch, arithmetic-consequence sources; Increment 1 added the
+copyright/licence footer and the public proof submission
+channel)
 Rules:
   * The model is the source of truth for PROOFS / CONCEPTS / EDGES / POS /
     SHORT_LABEL / LEVELS. The template HTML is never hand-edited.
@@ -147,7 +149,7 @@
 # so the generator works from ANY working directory.
 MODEL = str(_HERE / "mathnet-model-v1.json")
 TEMPLATE = str((_HERE / "../../../your_files/mathnet-mathematical-intelligence-network/mathnet-mathematical-intelligence-network.html").resolve())
-OUT = "generated-prototype-v24.html"
+OUT = "generated-prototype-v25.html"
 
 m = json.load(open(MODEL))
 html = open(TEMPLATE).read()
@@ -218,7 +220,88 @@
 
 # Pilot L3 corrections (WS-C verified against fc4f59e; Gemini's
 # sqrt2 multiplicity claim was false — see cycle-20-log).
+# Cycle 24 Increment 2: RH deepening. Every claim below was
+# verified against primary sources on 7 Dec 2026 (Sutherland's
+# grh/shortgrh verification pages, the Lean FRO + Mathlib
+# Initiative joint statement, Robin1984 + schoenfeld-rh-lean
+# repositories, Schoenfeld 1976; sigma arithmetic recomputed).
+# Corrections to Gemini's draft are recorded in cycle-24-log.md
+# section 2 (Schoenfeld attribution, pp.all scope, code lines).
 _PILOT_L3 = {
+    "riemann-hypothesis": (
+        "<strong>Formal specification.</strong> Mathlib defines "
+        "<code>def RiemannHypothesis : Prop := ∀ (s : ℂ) "
+        "(_ : riemannZeta s = 0) (_ : ¬∃ n : ℕ, "
+        "s = -2 * (n + 1)) (_ : s ≠ 1), s.re = 1 / 2</code> "
+        "(Mathlib/NumberTheory/LSeries/RiemannZeta.lean:185). "
+        "The <code>s ≠ 1</code> clause excludes ζ's pole at "
+        "s = 1, where Mathlib assigns a conventional value; "
+        "the ¬∃ clause excludes the trivial zeros at the "
+        "negative even integers. The external proof proves "
+        "<code>theorem riemannHypothesis : "
+        "RiemannHypothesis</code> — Mathlib's vetted "
+        "statement, not a private redefinition.<br><br>"
+        "<strong>How this proof was checked</strong> (Andrew "
+        "Sutherland, MIT; Lean FRO + Mathlib Initiative, Nov "
+        "2026 — MATHNET did not replay this proof locally):<br>"
+        "1. <em>Full source re-elaboration.</em> All 175,187 "
+        "modules of Alpöge's original compile with zero "
+        "errors; a sandboxed rebuild (no network, separate "
+        "machine) reproduced the published proof export byte "
+        "for byte. Both Sernau editions (readable 299,902 "
+        "code lines; compact 76,149) also compile clean, with "
+        "byte-identical exports across two machines.<br>"
+        "2. <em>Statement identity.</em> Three "
+        "statement-matching tools — Comparator, "
+        "<code>con-leche --compare</code> and "
+        "<code>con-ron --compare</code> — confirmed the proved "
+        "theorems against a Mathlib-only challenge file; "
+        "<code>#print axioms</code> reports only "
+        "<code>propext</code>, <code>Classical.choice</code>, "
+        "<code>Quot.sound</code>, and no axioms are declared "
+        "outside Lean core.<br>"
+        "3. <em>Multi-kernel export verification.</em> The "
+        "inert exported proof terms were accepted by Lean's "
+        "default and paranoid kernels and by four independent "
+        "checkers — nanoda (Rust), con-leche, con-ron and "
+        "lean4lean (five modules needed a raised step limit "
+        "in lean4lean). con-leche and con-ron carry formal "
+        "proofs, relative to set theory, that they cannot "
+        "accept a false proof.<br>"
+        "4. <em>Zeta-free arithmetic cross-checks.</em> "
+        "Composing <code>riemannHypothesis</code> with the "
+        "independent Robin1984 formalisation yields "
+        "<code>robin_inequality</code> and "
+        "<code>lagarias_inequality</code> — statements with "
+        "no mention of zeta zeros (they still use Mathlib's "
+        "arithmetic definitions: σ, γ, exp, log). Separately, "
+        "schoenfeld-rh-lean proves Schoenfeld's ψ bound "
+        "equivalent to RH, and the bound itself was derived "
+        "from Sernau's compact edition; both passed "
+        "<code>lake comparator --paranoid</code>. A wrong or "
+        "vacuous definition of ζ could not survive these "
+        "consequences.<br><br>"
+        "<strong>Finite checkable illustrations</strong> "
+        "(finite checks only — never proofs of RH):<br>"
+        "• <em>Robin's boundary:</em> σ(5040) = 19,344 "
+        "exceeds e^γ·5040·log log 5040 ≈ 19,237.06 — 5040 is "
+        "where Robin's inequality fails, which is why the "
+        "theorem starts at 5041; there σ(5041) = 5,113 "
+        "(5041 = 71²) sits far below the bound ≈ 19,241.09.<br>"
+        "• <em>Schoenfeld's prime-counting face:</em> "
+        "|ψ(x) − x| &lt; √x·log²x/(8π) for x ≥ 73.2 "
+        "(Lean-checked, above). Schoenfeld also proved in "
+        "1976 that RH implies |π(x) − li(x)| &lt; "
+        "√x·log x/(8π) for x ≥ 2657; with RH proved, that "
+        "bound now holds unconditionally as a mathematical "
+        "consequence (it was not separately Lean-checked in "
+        "the Nov 2026 record).<br>"
+        "• <em>Honest boundary:</em> no complete "
+        "human-readable proof exists yet (as of 3 Dec 2026) "
+        "and no mathematician has read the formal proof "
+        "through; Grand RH, ERH and Selberg-class GRH "
+        "remain unproven; the Clay prize process is "
+        "separate."),
     "sqrt2": ("<code>irrational_sqrt_two</code> "
               "(Mathlib/NumberTheory/Real/Irrational.lean:139) is "
               "proved via <code>Nat.prime_two.irrational_sqrt</code> "
@@ -248,6 +331,21 @@
             "factorisation refutes it — permutation is the "
             "correct uniqueness statement."),
 }
+# Pilot step title/why overrides (Cycle 24 Increment 2): the
+# default "How Mathlib actually proves it" framing is false for
+# community-certified theorems, whose proofs live outside
+# Mathlib.
+_PILOT_L3_META = {
+    "riemann-hypothesis": {
+        "title": "How this proof was checked",
+        "why": ("MATHNET did not type-check this proof locally "
+                "— the checking was done by the Lean "
+                "community. This step records exactly what "
+                "they did, from their published reports, so "
+                "the verification can be inspected rather "
+                "than trusted."),
+    },
+}
 
 def _derive_levels(t, main, fml):
     """Levels 0-4 for the page: 0-2 from the model record
@@ -269,7 +367,18 @@
             f"(Lean core, toolchain 4.36.0 commit "
             f"{_LEAN_CORE_COMMIT[:8]}…)" if _core else
             f"(Mathlib v4.36.0, rev {_MATHLIB_REV[:8]}…)")
+        # Cycle 24 Increment 2: community-certified formal
+        # proofs were NOT type-checked by MATHNET's pipeline.
+        # The derived L3/L4 text must say so (the pre-Increment-2
+        # text claimed a local type-check for every theorem).
+        _community = (fml.get("verification_basis")
+                      == "community_certification")
         _boundary = (
+            "Not type-checked locally: MATHNET's pipeline did "
+            "not replay this proof. The axiom footprint above "
+            "is the external certification's "
+            "<code>#print axioms</code> result (see the Formal "
+            "tab's certification record)." if _community else
             "Type-checked locally against Lean 4.36.0 core "
             f"(commit {_LEAN_CORE_COMMIT[:8]}…) with the Mathlib "
             "v4.36.0 pre-built .olean cache, upstream proofs not "
@@ -277,6 +386,33 @@
             "Type-checked locally against Mathlib v4.36.0 "
             "pre-built .olean cache, upstream proofs not "
             "recompiled from source.")
+        if _community:
+            _decl_step = {
+                "title": "The Mathlib statement declaration",
+                "body": (f"<code>{fml['mathlib_declaration']}</code> "
+                         f"at {fml['mathlib_file']}:"
+                         f"{fml['mathlib_line']} {_decl_loc} is "
+                         "the vetted statement the external proof "
+                         "proves — Mathlib holds the statement, "
+                         "not this proof. The View-in-Lean links "
+                         "in the Formal tab open the pinned "
+                         "statement source."),
+                "why": "The statement is the contract: comparator "
+                       "tools confirmed the external proof proves "
+                       "exactly this declaration, so the formal "
+                       "statement means what mathematicians mean."}
+        else:
+            _decl_step = {
+                "title": f"The {_decl_home} declaration",
+                "body": (f"<code>{fml['mathlib_declaration']}</code> "
+                         f"at {fml['mathlib_file']}:{fml['mathlib_line']} "
+                         f"{_decl_loc}. "
+                         "The View-in-Lean links in the Formal tab "
+                         "open the pinned source and the "
+                         "documentation."),
+                "why": f"MATHNET does not re-prove {_decl_home}'s "
+                       "theorems; it verifies that this declaration "
+                       "says what the record claims and type-checks."}
         l3_steps = [
             {"title": "The statement in Lean's terms",
              "body": f"<span class=\"math\">{_esc(t['formal_statement'])}</span>",
@@ -284,26 +420,21 @@
                     "actually checks — compare it with the plain "
                     "English statement to see the formalisation "
                     "bridge."},
-            {"title": f"The {_decl_home} declaration",
-             "body": (f"<code>{fml['mathlib_declaration']}</code> "
-                      f"at {fml['mathlib_file']}:{fml['mathlib_line']} "
-                      f"{_decl_loc}. "
-                      "The View-in-Lean links in the Formal tab "
-                      "open the pinned source and the "
-                      "documentation."),
-             "why": f"MATHNET does not re-prove {_decl_home}'s "
-                    "theorems; it verifies that this declaration "
-                    "says what the record claims and type-checks."},
+            _decl_step,
         ]
         pilot = _PILOT_L3.get(t["legacy_id"])
         if pilot:
+            _pmeta = _PILOT_L3_META.get(t["legacy_id"], {})
             l3_steps.append(
-                {"title": "How Mathlib actually proves it",
+                {"title": _pmeta.get(
+                    "title", "How Mathlib actually proves it"),
                  "body": pilot,
-                 "why": "Checked against the pinned Mathlib "
-                        "source for this cycle — the record "
-                        "describes the real proof route, not a "
-                        "plausible one."})
+                 "why": _pmeta.get(
+                     "why",
+                     "Checked against the pinned Mathlib "
+                     "source for this cycle — the record "
+                     "describes the real proof route, not a "
+                     "plausible one.")})
         l3_steps.append(
             {"title": "The axioms it rests on",
              "body": f"Axioms used: {ax_text}. No <code>sorry</code>, "
@@ -333,31 +464,59 @@
         out["4"] = {
             "objectives": [
                 "Read the Lean code that carries the verification",
-                "Reproduce the check from the repository",
+                ("Reproduce the check from the external "
+                 "repository" if _community else
+                 "Reproduce the check from the repository"),
             ],
             "steps": [
                 {"title": "The Lean code",
                  "body": f"<pre class=\"lvl-code\">{_esc(fml['lean_source'])}</pre>",
-                 "why": "This is the exact code the pipeline "
-                        "type-checked — nothing is paraphrased."},
+                 "why": ("This is the statement code MATHNET "
+                         "pins and links; the proof term itself "
+                         "lives in the external repository (see "
+                         "the Formal tab) and is not reproduced "
+                         "here." if _community else
+                         "This is the exact code the pipeline "
+                         "type-checked — nothing is paraphrased.")},
                 {"title": "The axiom check",
-                 "body": (f"<code>#print axioms "
-                          f"{fml['mathlib_declaration']}</code> "
-                          f"reports: {ax_text}."),
+                 "body": ((f"The external certification's "
+                           f"<code>#print axioms</code> audit "
+                           f"reports: {ax_text}.") if _community
+                          else
+                          (f"<code>#print axioms "
+                           f"{fml['mathlib_declaration']}</code> "
+                           f"reports: {ax_text}.")),
                  "why": "If a hidden assumption crept in, it "
                         "would show up here."},
                 {"title": "Run it yourself",
-                 "body": ("The example lives in "
-                          "<code>lean-test/leantest/"
-                          "VerifyClassics.lean</code> in the "
-                          "MATHNET repository; "
-                          "<code>lean-test/verify_pipeline.py</code> "
-                          "type-checks it against Mathlib v4.36.0 "
-                          f"and records the run. Latest recorded "
-                          f"run: {latest['id']}, "
-                          f"{latest.get('timestamp', '')}."),
-                 "why": "Verification you cannot re-run is a "
-                        "claim, not a check."},
+                 "body": (("Reproduction is external: clone the "
+                           "proof repository linked in the "
+                           "Formal tab and run its comparator "
+                           "configuration (<code>lake comparator "
+                           "--paranoid</code>) — the certifying "
+                           "parties' pages record the exact "
+                           "commands, machines and logs. "
+                           "MATHNET's own pipeline does not "
+                           "replay this proof; its local checks "
+                           "cover the statement binding and this "
+                           "record's evidence.") if _community
+                          else
+                          ("The example lives in "
+                           "<code>lean-test/leantest/"
+                           "VerifyClassics.lean</code> in the "
+                           "MATHNET repository; "
+                           "<code>lean-test/verify_pipeline.py</code> "
+                           "type-checks it against Mathlib v4.36.0 "
+                           f"and records the run. Latest recorded "
+                           f"run: {latest['id']}, "
+                           f"{latest.get('timestamp', '')}.")),
+                 "why": ("Independent reproduction is possible "
+                         "but heavyweight; the recorded external "
+                         "runs are the evidence until an "
+                         "independent party replays them."
+                         if _community else
+                         "Verification you cannot re-run is a "
+                         "claim, not a check.")},
             ],
             "misconceptions": "",
             "provenance": "derived-from-formal-record",
```
### Diff: model/test_prototype.py
```diff
--- a/model/test_prototype.py
+++ b/model/test_prototype.py
@@ -218,7 +218,7 @@
 # root and died with "cannot read html/model". The defaults are now
 # resolved from this file's own location, so the suite works from
 # ANY working directory.
-HTML = sys.argv[1] if len(sys.argv) > 1 else str(_HERE / "generated-prototype-v24.html")
+HTML = sys.argv[1] if len(sys.argv) > 1 else str(_HERE / "generated-prototype-v25.html")
 MODEL = sys.argv[2] if len(sys.argv) > 2 else str(_HERE / "mathnet-model-v1.json")
 
 DIM_LABELS = [
@@ -3250,7 +3250,7 @@
         _all_text28 += "\n" + _c.get("definition", "")
     _SYMBOL_CHARS28 = set(
         "∀∃∄∈∉⊆⊂⊊⊄⊇∪⋃∩⋂∅∖∣∤≡≢≠≤≥<>→⇒⟹⟺↔↦∘√∑Σ∏∞πφζσ"
-        "εδ αβγλθ∎□∴∵∠△⊥∥⟨⟩‖⌊⌋⌈⌉·×÷−±²³¹⁰⁴⁵⁶⁷⁸⁹°½…′∧∨"
+        "εδ αβγλθχΛ∎□∴∵∠△⊥∥⟨⟩‖⌊⌋⌈⌉·×÷−±²³¹⁰⁴⁵⁶⁷⁸⁹°½…′∧∨"
         "₀₁₂₃₄₅₆₇₈₉ₙℕℤℚℝℂ𝕜𝓝𝒟≃≅≈∝⊕⊗✓".replace(" ", ""))
     _found28 = {ch for ch in _all_text28
                 if ch in _SYMBOL_CHARS28}
@@ -3556,6 +3556,90 @@
         "terms present, zero affirmative 'human checked' claims",
     )
 
+    # --- R30: community-certification L3/L4 honesty + RH
+    # deepening (Cycle 24 Increment 2) ---
+    # Community-certified formal proofs were NOT type-checked by
+    # MATHNET's pipeline: their derived Level 3/4 text must never
+    # claim a local type-check or a VerifyClassics example, and
+    # must carry the not-type-checked-locally boundary. The RH
+    # Level 3 pilot step must carry the verified checking
+    # account (primary-source figures pinned here).
+    r30_detail = []
+    _comm30 = {}
+    for _f30 in model["formal_proofs"]:
+        if _f30.get("verification_basis") == "community_certification":
+            _pr30 = next((p for p in model["proofs"]
+                          if p["id"] == _f30["proof_id"]), None)
+            if _pr30 is not None:
+                _comm30[_pr30["theorem_id"]] = _f30["id"]
+    if not _comm30:
+        r30_detail.append("no community-certified theorems found")
+    _proofs30 = {p.get("mnId"): p for p in proofs
+                 if isinstance(p, dict)}
+    for _tid30, _fid30 in sorted(_comm30.items()):
+        _p30 = _proofs30.get(_tid30)
+        if _p30 is None:
+            r30_detail.append(f"{_tid30}: proof record absent")
+            continue
+        _l34 = json.dumps(
+            {k: (_p30.get("levels") or {}).get(k)
+             for k in ("3", "4")}, ensure_ascii=False)
+        if "Type-checked locally" in _l34:
+            r30_detail.append(
+                f"{_tid30}: L3/L4 claims a local type-check "
+                "for a community-certified proof")
+        if "VerifyClassics.lean" in _l34:
+            r30_detail.append(
+                f"{_tid30}: L3/L4 points at VerifyClassics "
+                "for a community-certified proof")
+        if "did not replay" not in _l34 and \
+                "did not type-check" not in _l34:
+            r30_detail.append(
+                f"{_tid30}: L3/L4 lacks the "
+                "not-type-checked-locally boundary")
+        if "The Mathlib statement declaration" not in _l34:
+            r30_detail.append(
+                f"{_tid30}: L3 lacks the statement-declaration "
+                "step for a community-certified proof")
+    _rh30 = _proofs30.get("MN-THM-000032")
+    if _rh30 is None:
+        r30_detail.append("MN-THM-000032: proof record absent")
+    else:
+        _rh_l3 = json.dumps((_rh30.get("levels") or {}).get("3"),
+                            ensure_ascii=False)
+        for _frag30 in ("How this proof was checked",
+                        "175,187", "299,902", "76,149",
+                        "con-ron --compare", "robin_inequality",
+                        "lagarias_inequality", "73.2",
+                        "19,344", "19,237.06", "5,113",
+                        "did not replay this proof locally",
+                        "Grand RH, ERH and Selberg-class GRH "
+                        "remain unproven"):
+            if _frag30 not in _rh_l3:
+                r30_detail.append(
+                    f"RH L3 missing verified fragment "
+                    f"{_frag30!r}")
+        for _hm30 in re.finditer(r"human[\s-]+checked",
+                                 _rh_l3, re.I):
+            _pre30 = _rh_l3[max(0, _hm30.start() - 100):
+                            _hm30.start()].lower()
+            if not any(tok in _pre30 for tok in
+                       ("not", "never", "no ", "neither",
+                        "withheld", "without")):
+                r30_detail.append(
+                    "affirmative 'human checked' claim in RH L3")
+                break
+    check(
+        "R30 community-certification L3/L4 honesty + RH "
+        "deepening (Cycle 24 Inc 2)",
+        not r30_detail,
+        "; ".join(r30_detail[:6]) if r30_detail else
+        f"{len(_comm30)} community theorems carry the "
+        "not-locally-checked boundary; RH L3 verified "
+        "fragments present; zero affirmative 'human checked' "
+        "in RH L3",
+    )
+
 
 except Exception as exc:  # the suite fails with a named check, never crashes
     import traceback as _tb
```
### Diff: model/learn_guide.py
```diff
--- a/model/learn_guide.py
+++ b/model/learn_guide.py
@@ -669,6 +669,40 @@
                         "divergence.",
      "example": {"text": "ζ(s) = 0", "theorem_id": "MN-THM-000032",
                  "occurrence": "model"}},
+    {"category": "D", "symbol": "χ", "key": "χ",
+     "also_covers": ["DirichletCharacter"],
+     "name": "Chi — Dirichlet character",
+     "read_aloud": "chi",
+     "meaning": "A periodic, completely multiplicative arithmetic "
+                "function mod q that turns congruence classes "
+                "coprime to q into roots of unity (and sends "
+                "non-coprime numbers to 0). Used to twist prime "
+                "sums and build Dirichlet L-functions L(χ, s). "
+                "Lean writes DirichletCharacter.",
+     "convention_note": "",
+     "example": {"text": "χ_K", "theorem_id": "MN-THM-000032",
+                 "occurrence": "model"}},
+    {"category": "D", "symbol": "Λ(n)", "key": "Λ", "also_covers": [],
+     "name": "Lambda — von Mangoldt function",
+     "read_aloud": "capital lambda of n",
+     "meaning": "Λ(n) = log p when n = p^k is a prime power, and "
+                "0 otherwise. It weights prime powers cleanly so "
+                "prime-counting sums link directly to the "
+                "logarithmic derivative −ζ′(s)/ζ(s). Lean writes "
+                "ArithmeticFunction.vonMangoldt, notation Λ.",
+     "convention_note": "",
+     "example": {"text": "Λ(n)", "theorem_id": "MN-THM-000032",
+                 "occurrence": "model"}},
+    {"category": "E", "symbol": "Re(s)", "key": "Re(",
+     "also_covers": ["s.re"],
+     "name": "Real part of a complex number",
+     "read_aloud": "the real part of s",
+     "meaning": "For s = σ + it with σ, t ∈ ℝ, Re(s) = σ (Lean: "
+                "s.re). The critical strip is 0 < Re(s) < 1 and "
+                "the critical line is Re(s) = 1/2.",
+     "convention_note": "",
+     "example": {"text": "s.re = 1 / 2", "theorem_id": "MN-THM-000032",
+                 "occurrence": "model"}},
     {"category": "D", "symbol": "σ", "key": "σ",
      "also_covers": [],
      "name": "Sigma — sum of divisors σ(n)",
```
### Diff: model/check_committed_html.py
```diff
--- a/model/check_committed_html.py
+++ b/model/check_committed_html.py
@@ -33,7 +33,7 @@
 from pathlib import Path
 
 HERE = Path(__file__).resolve().parent
-HTML = sys.argv[1] if len(sys.argv) > 1 else "generated-prototype-v24.html"
+HTML = sys.argv[1] if len(sys.argv) > 1 else "generated-prototype-v25.html"
 
 # A path given on the command line is taken as given (relative to the
 # caller's working directory, exactly as typed — the workflow passes
```
### Diff: run_all_checks.py
```diff
--- a/run_all_checks.py
+++ b/run_all_checks.py
@@ -69,7 +69,7 @@
         ("model suite (T1-T19)", [sys.executable, "model/test_model.py"]),
         ("pipeline unit suite",
          [sys.executable, "lean-test/test_verify_pipeline.py"]),
-        ("generated-HTML suite (R0-R29)",
+        ("generated-HTML suite (R0-R30)",
          [sys.executable, "model/test_prototype.py"]),
         ("committed HTML freshness",
          [sys.executable, "model/check_committed_html.py"]),
```
### Model record diff (Cycle 23 base → staged)

New records (full):
#### contributors: MN-CON-000045
```json
{
 "id": "MN-CON-000045",
 "name": "Lowell Schoenfeld",
 "role": [
  "author"
 ],
 "affiliation": "Analytic number theory (1920-2002); explicit prime-counting bounds under the Riemann hypothesis (1976)",
 "source_url": "https://doi.org/10.2307/2005976",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-07",
   "by": "MN-AGT-000001",
   "reason": "Cycle 24 Increment 2: RH deepening — arithmetic-consequence sources (Schoenfeld 1976; Robin1984 and schoenfeld-rh-lean compositions in the Nov 2026 verification record).",
   "changes": "Created."
  }
 ]
}
```
#### contributors: MN-CON-000046
```json
{
 "id": "MN-CON-000046",
 "name": "kimihiro64",
 "role": [
  "formaliser"
 ],
 "affiliation": "Author of the Robin1984 Lean formalisation (GitHub handle kimihiro64; real name not stated in the repository)",
 "source_url": "https://github.com/kimihiro64/Robin1984",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-07",
   "by": "MN-AGT-000001",
   "reason": "Cycle 24 Increment 2: RH deepening — arithmetic-consequence sources (Schoenfeld 1976; Robin1984 and schoenfeld-rh-lean compositions in the Nov 2026 verification record).",
   "changes": "Created."
  }
 ]
}
```
#### sources: MN-SRC-000099
```json
{
 "id": "MN-SRC-000099",
 "type": "paper",
 "title": "Schoenfeld — Sharper bounds for the Chebyshev functions theta(x) and psi(x). II",
 "authors": [
  "MN-CON-000045"
 ],
 "publication_reference": "L. Schoenfeld, 'Sharper bounds for the Chebyshev functions theta(x) and psi(x). II', Mathematics of Computation 30 (1976), 337-360; doi:10.2307/2005976. Theorem 10: under RH, |psi(x) - x| < sqrt(x) log^2 x / (8 pi) for x >= 73.2; Corollary 1: under RH, |pi(x) - li(x)| < sqrt(x) log x / (8 pi) for x >= 2657.",
 "source_url": "https://doi.org/10.2307/2005976",
 "date": "1976",
 "peer_reviewed": "yes",
 "source_party": "Lowell Schoenfeld (Mathematics of Computation)",
 "verified_live": "2026-12-07 (bibliographic record + both bounds confirmed via the schoenfeld-rh-lean README citation of Theorem 10 (6.2), Sutherland's shortgrh page, and the Ramanujan Journal citation of Corollary 1)",
 "supports_theorems": [
  "MN-THM-000032"
 ],
 "source_type": "peer_reviewed_journal",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-07",
   "by": "MN-AGT-000001",
   "reason": "Cycle 24 Increment 2: RH deepening — arithmetic-consequence sources (Schoenfeld 1976; Robin1984 and schoenfeld-rh-lean compositions in the Nov 2026 verification record).",
   "changes": "Created."
  }
 ],
 "note": "Classical conditional bounds: Schoenfeld proved RH implies both bounds; with RH proved (Nov 2026) they hold unconditionally. The psi-form equivalence and bound were Lean-checked in Nov 2026 (MN-SRC-000101 + MN-SRC-000083); the pi-form was not separately Lean-checked in that record."
}
```
#### sources: MN-SRC-000100
```json
{
 "id": "MN-SRC-000100",
 "type": "other",
 "title": "Robin1984 — Lean formalisation of Robin's and Lagarias's RH equivalences (kimihiro64)",
 "authors": [
  "MN-CON-000046"
 ],
 "publication_reference": "kimihiro64, 'Robin1984', github.com/kimihiro64/Robin1984 (Apache-2.0) — Lean 4 formalisation of Robin's 1984 equivalence (RH iff sigma(n) < e^gamma n log log n for n > 5040), Lagarias's criterion, and corrected ideal-Robin criteria. Commit 5ce18bf3 (23 Nov 2026) is the version Sutherland composed with Alpoge's proof.",
 "source_url": "https://github.com/kimihiro64/Robin1984",
 "date": "2026-11-23",
 "peer_reviewed": "no",
 "source_party": "kimihiro64 (Robin1984 formalisation)",
 "verified_live": "2026-12-07 (repository opened live: headline equivalences Robin + Lagarias confirmed in README; Sutherland's grh page records the composition checks at commit 5ce18bf3 — builds, con-leche/con-ron --compare, Comparator, standard axioms only)",
 "supports_theorems": [
  "MN-THM-000032"
 ],
 "source_type": "repo",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-07",
   "by": "MN-AGT-000001",
   "reason": "Cycle 24 Increment 2: RH deepening — arithmetic-consequence sources (Schoenfeld 1976; Robin1984 and schoenfeld-rh-lean compositions in the Nov 2026 verification record).",
   "changes": "Created."
  }
 ],
 "note": "Independent formalisation of the equivalences (not of RH itself). Composed with riemannHypothesis it yields robin_inequality and lagarias_inequality with no mention of zeta zeros — a zeta-free cross-check of the formal statement. The repository has since advanced past 5ce18bf3; the recorded checks concern that commit."
}
```
#### sources: MN-SRC-000101
```json
{
 "id": "MN-SRC-000101",
 "type": "other",
 "title": "schoenfeld-rh-lean — Lean equivalence of RH with Schoenfeld's psi bound (Sutherland)",
 "authors": [
  "MN-CON-000031"
 ],
 "publication_reference": "Andrew V. Sutherland, 'schoenfeld-rh-lean', github.com/AndrewVSutherland/schoenfeld-rh-lean @0e52d7b1 (26 Nov 2026, Apache-2.0) — proves schoenfeld_strict_bound_iff_riemannHypothesis: (forall x >= 73.2, |psi(x) - x| < sqrt(x) log^2 x / (8 pi)) iff RiemannHypothesis (Mathlib's statement). Proves the equivalence only — neither RH nor the bound alone.",
 "source_url": "https://github.com/AndrewVSutherland/schoenfeld-rh-lean",
 "date": "2026-11-26",
 "peer_reviewed": "no",
 "source_party": "Andrew Sutherland (schoenfeld-rh-lean)",
 "verified_live": "2026-12-07 (repository opened live at commit 0e52d7b1: Challenge.lean statement, Theorem 10 (6.2) citation, standard axioms only; Sutherland's shortgrh page records lake comparator --paranoid PASS for the equivalence and for the bound derived from Sernau's compact edition)",
 "supports_theorems": [
  "MN-THM-000032"
 ],
 "source_type": "repo",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-07",
   "by": "MN-AGT-000001",
   "reason": "Cycle 24 Increment 2: RH deepening — arithmetic-consequence sources (Schoenfeld 1976; Robin1984 and schoenfeld-rh-lean compositions in the Nov 2026 verification record).",
   "changes": "Created."
  }
 ],
 "note": "Written by AI agents at Sutherland's request; the repository states none of the Lean code has been reviewed line by line by a human — machine-checked only, like the RH proof itself. Vendors PrimeNumberTheoremAnd modules (Apache-2.0)."
}
```
Changed records (fields changed; revision_history v2 appended by regenerate_chain):
#### theorems: MN-THM-000032 — fields: levels, status_sources, status_sources_note
- `levels` before:
```json
{
 "0": {
  "objectives": [
   "See how the prime count wobbles around its prediction",
   "Meet ζ's zeros as the frequencies behind the wobble"
  ],
  "steps": [
   {
    "title": "Counting primes",
    "body": "π(x) counts the primes up to x: π(10) = 4 (2, 3, 5, 7), π(100) = 25, π(1000) = 168. The prime number theorem says π(x) ≈ x/log x — close, but never exact. The gap between the true count and the prediction is the wobble the Riemann hypothesis controls.",
    "why": "RH is a theorem about primes, stated through ζ: optimal control of the prime-counting error."
   },
   {
    "title": "The zeta function and its zeros",
    "body": "ζ(s) = 1 + 2⁻ˢ + 3⁻ˢ + … also equals a product over primes, ∏(1 − p⁻ˢ)⁻¹, which is how the primes are encoded in it. Continued to the complex plane, ζ has zeros at −2, −4, −6, … (the trivial zeros) and infinitely many nontrivial zeros scattered in the strip 0 < Re s < 1.",
    "why": "Through the explicit formula, each nontrivial zero contributes a wave to the prime count; the zeros' positions set the wobble's size."
   },
   {
    "title": "All zeros on one line",
    "body": "The critical line is Re s = 1/2, the strip's centre line. The hypothesis says every nontrivial zero sits exactly on it. A zero further right would make a bigger wave — a bigger error in the prime count — so 'all zeros on the line' means 'the wobble is as small as possible': square-root sized, like √x next to x.",
    "why": "Square-root error is optimal: RH is equivalent to |ψ(x) − x| < √x·log²x/(8π) for x ≥ 73.2 (Schoenfeld's form)."
   }
  ],
  "misconceptions": "RH does not locate individual primes or give a formula for the nth prime: it bounds the collective error of the count. The zeros are not primes, and ζ's trivial zeros at negative even integers are not what the hypothesis is about.",
  "provenance": "authored from plain + status sources (Cycle 23 WS-I)"
 },
 "1": {
  "objectives": [
   "State RH precisely, including which zeros count",
   "Check RH's arithmetic face: Robin's inequality at the 5040 boundary"
  ],
  "steps": [
   {
    "title": "The precise statement",
    "body": "If ζ(s) = 0, s is not a negative even integer, and s ≠ 1 (ζ's pole, where Mathlib assigns a conventional value), then Re s = 1/2. In Lean (Mathlib's vetted definition): ∀ (s : ℂ) (_ : riemannZeta s = 0) (_ : ¬∃ n : ℕ, s = -2 * (n + 1)) (_ : s ≠ 1), s.re = 1 / 2.",
    "why": "The proved statement is Mathlib's RiemannHypothesis, comparator-matched against a Mathlib-only challenge file."
   },
   {
    "title": "The prime-counting face",
    "body": "RH is equivalent to square-root control of ψ(x) = Σ_{n≤x} Λ(n) (Λ weights prime powers by log p): Schoenfeld's explicit form is |ψ(x) − x| < √x·log²x/(8π) for all x ≥ 73.2. The equivalence and the bound were both machine-checked from the formal proof in Nov 2026.",
    "why": "An equivalent statement about primes directly — no ζ zeros mentioned — cross-checks that the formal statement means what mathematicians 
```
- `levels` after:
```json
{
 "0": {
  "objectives": [
   "See how the prime count wobbles around its prediction",
   "Meet ζ's zeros as the frequencies behind the wobble"
  ],
  "steps": [
   {
    "title": "Counting primes",
    "body": "π(x) counts the primes up to x: π(10) = 4 (2, 3, 5, 7), π(100) = 25, π(1000) = 168. The prime number theorem says π(x) ≈ x/log x — close, but never exact. The gap between the true count and the prediction is the wobble the Riemann hypothesis controls.",
    "why": "RH is a theorem about primes, stated through ζ: optimal control of the prime-counting error."
   },
   {
    "title": "The zeta function and its zeros",
    "body": "ζ(s) = 1 + 2⁻ˢ + 3⁻ˢ + … also equals a product over primes, ∏(1 − p⁻ˢ)⁻¹, which is how the primes are encoded in it. Continued to the complex plane, ζ has zeros at −2, −4, −6, … (the trivial zeros) and infinitely many nontrivial zeros scattered in the strip 0 < Re s < 1.",
    "why": "Through the explicit formula, each nontrivial zero contributes a wave to the prime count; the zeros' positions set the wobble's size."
   },
   {
    "title": "All zeros on one line",
    "body": "The critical line is Re s = 1/2, the strip's centre line. The hypothesis says every nontrivial zero sits exactly on it. A zero further right would make a bigger wave — a bigger error in the prime count — so 'all zeros on the line' means 'the wobble is as small as possible': square-root sized, like √x next to x.",
    "why": "Square-root error is optimal: RH is equivalent to |ψ(x) − x| < √x·log²x/(8π) for x ≥ 73.2 (Schoenfeld's form)."
   }
  ],
  "misconceptions": "RH does not locate individual primes or give a formula for the nth prime: it bounds the collective error of the count. The zeros are not primes, and ζ's trivial zeros at negative even integers are not what the hypothesis is about.",
  "provenance": "authored from plain + status sources (Cycle 23 WS-I)"
 },
 "1": {
  "objectives": [
   "State RH precisely, including which zeros count",
   "Check RH's arithmetic face: Robin's inequality at the 5040 boundary"
  ],
  "steps": [
   {
    "title": "The precise statement",
    "body": "If ζ(s) = 0, s is not a negative even integer, and s ≠ 1 (ζ's pole, where Mathlib assigns a conventional value), then Re s = 1/2. In Lean (Mathlib's vetted definition): ∀ (s : ℂ) (_ : riemannZeta s = 0) (_ : ¬∃ n : ℕ, s = -2 * (n + 1)) (_ : s ≠ 1), s.re = 1 / 2.",
    "why": "The proved statement is Mathlib's RiemannHypothesis, comparator-matched against a Mathlib-only challenge file."
   },
   {
    "title": "The prime-counting face",
    "body": "RH is equivalent to square-root control of ψ(x) = Σ_{n≤x} Λ(n) (Λ weights prime powers by log p): Schoenfeld's explicit form (1976, Theorem 10) is |ψ(x) − x| < √x·log²x/(8π) for all x ≥ 73.2. In Nov 2026 the equivalence was proved in Lean (schoenfeld_strict_bound_iff_riemannHypothesis) and the bound itself derived from the compact edition of the RH proof — both accepted by lake comparator --paranoid (standard axioms only). Schoenfeld also proved the prime-counting form |π(x) − li(x)| < √x·log x/(8π) for x ≥ 2657 under RH; that form was not separately Lean-checked in the Nov 2026 record.",
    "why": "An equivalent statement about primes directly — no ζ zeros mentioned — cross-checks that the formal statement means what mathematicians mean."
   },
   {
    "title": "Robin's inequality: a checkable face",
    "body": "Robin (1984) proved RH ⟺ σ(n) < e^γ·n·log log n for all n > 5040, where σ(n) is the sum of divisors. At the boundary: σ(5040) = 19344, but e^γ·5040·log log 5040 ≈ 19237 — 5040 breaks the bound, which is why the theorem starts at 5041. There σ(5041) = 5113 (5041 = 71²) against a bound of ≈ 19241: satisfied easily. (σ values exact; bounds shown as decimal approximations.) In Nov 2026 robin_inequality was also derived in Lean: the proved riemannHypothesis composed with the independent Robin1984 formalisation of Robin's equivalence, checked with standard axioms only.",
    "why": "A purely arithmetic equivalent: anyone can test instances with divisor sums, no complex analysis needed."
   },
   {
    "title": "Scope: what else was proved, and what was not",
    "body": "The same formal proof proves GRH for Dirichlet L-functions (all moduli, all characters). It does not prove the extended RH for Dedekind zeta functions, Selberg-class GRH, or the grand RH for automorphic L-functions — those remain unproven.",
    "why": "'GRH proved' without qualification overclaims: the certified scope is Dirichlet L-functions only."
   }
  ],
  "misconceptions": "Computer-checked does not mean human-understood: the Lean proof is verified and independently re-verified by machines, but no mathematician has read it through and no complete human-readable proof exists yet. The Clay prize is a separate, undecided process (two-year waiting rule reaffirmed 4 Dec 2026).",
  "provenance": "authored from plain + main proof + Sutherland arithmetic consequences (Cycle 23 WS-I)"
 },
 "2": {
  "objectives": [
   "Follow the architecture of the formal proof end-to-end",
   "See where Stepanov's idea, theta lifts and the product formula each do their work"
  ],
  "steps": [
   {
    "title": "Architecture, not a readable proof",
    "body": "What follows is the architecture of the Lean formal proof (Alpöge's Remark; Sernau's GUIDE/INDEX), not a human-readable proof: no complete human-readable proof exists yet. The formal proof proves GRH for Dirichlet L-functions first (no Dirichlet L-function vanishes for Re s > 1/2) and derives RH from it.",
    "why": "Honest framing: the structure below maps the formalisation; it does not reproduce its 300,000 lines."
   },
   {
    "title": "Step 1 — Reduce to a one-sided prime-sum bound",
    "body": "Work with a smoothed prime-counting remainder (Riesz remainder; Lean primeRemainder over Λ(n)(1−χ_K(n)) sums). Its Mellin transform has poles at the nontrivial zeros, so a one-sided bound R(x) = O(x^(−1/2+ε)) excludes any zero with Re s > 1/2
```
- `status_sources` before:
```json
[
 "MN-SRC-000080",
 "MN-SRC-000081",
 "MN-SRC-000082",
 "MN-SRC-000083",
 "MN-SRC-000084",
 "MN-SRC-000085",
 "MN-SRC-000008"
]
```
- `status_sources` after:
```json
[
 "MN-SRC-000080",
 "MN-SRC-000081",
 "MN-SRC-000082",
 "MN-SRC-000083",
 "MN-SRC-000084",
 "MN-SRC-000085",
 "MN-SRC-000008",
 "MN-SRC-000099",
 "MN-SRC-000100",
 "MN-SRC-000101"
]
```
- `status_sources_note` before:
```json
"PROVED rests on primary sources from distinct parties: Alpöge's Remark and Lean archive (claimant), the Lean FRO + Mathlib Initiative joint certification (21 Nov 2026), Andrew Sutherland's MIT verification logs for the original and shorter proofs (independent compilation, kernel replays, comparator matching, standard axioms only), Sernau's grh-lean editions (distinct formalisation text, same Anthropic circle — corroboration, not independent authorship), Wikipedia (secondary map/reception), and Mathlib's vetted RiemannHypothesis definition (MN-SRC-000008, grepped at fc4f59e). Verification independence rests on the Lean FRO/Mathlib Initiative and Sutherland, not on the claimant circle. No journal publication exists yet; no human has read the proof through."
```
- `status_sources_note` after:
```json
"PROVED rests on primary sources from distinct parties: Alpöge's Remark and Lean archive (claimant), the Lean FRO + Mathlib Initiative joint certification (21 Nov 2026), Andrew Sutherland's MIT verification logs for the original and shorter proofs (independent compilation, kernel replays, comparator matching, standard axioms only), Sernau's grh-lean editions (distinct formalisation text, same Anthropic circle — corroboration, not independent authorship), Wikipedia (secondary map/reception), and Mathlib's vetted RiemannHypothesis definition (MN-SRC-000008, grepped at fc4f59e). Verification independence rests on the Lean FRO/Mathlib Initiative and Sutherland, not on the claimant circle. No journal publication exists yet; no human has read the proof through. Arithmetic consequences cross-check the statement from outside the zeta definition: composing the proved riemannHypothesis with the independent Robin1984 formalisation (MN-SRC-000100) yields robin_inequality and lagarias_inequality, and Schoenfeld's psi bound (MN-SRC-000099) was Lean-checked as an equivalence (MN-SRC-000101) and derived from Sernau's compact edition in Nov 2026 (MN-SRC-000083)."
```
#### formal_proofs: MN-FML-000041 — fields: certification
- `certification` before:
```json
{
 "parties": [
  "Lean FRO + Mathlib Initiative (joint statement, 21 Nov 2026)",
  "Andrew Sutherland, MIT (independent verification, 20–27 Nov 2026)"
 ],
 "certified_on": "2026-11-21",
 "statement_declaration": "RiemannHypothesis",
 "kernels": [
  "Lean default kernel (leanchecker, incl. --from-export)",
  "Lean paranoid kernel (leanchecker-paranoid)",
  "nanoda (independent Rust kernel)",
  "con-leche (formally verified checker, incl. --compare)",
  "con-ron (formally verified Rust port, incl. --compare)",
  "lean4lean (independent Lean-in-Lean kernel)"
 ],
 "comparator_statement_check": true,
 "source_urls": [
  "https://leanprover-community.github.io/blog/posts/riemann-hypothesis/",
  "https://math.mit.edu/~drew/grh/",
  "https://math.mit.edu/~drew/shortgrh/"
 ],
 "criteria": [
  "1. Statement correct: Mathlib's RiemannHypothesis, vetted by Lean/number-theory experts",
  "2. Library compiles: dozens of independent compilations reproducing the same raw export",
  "3. Code proves the correct statement: comparator + con-leche --compare against Mathlib-only challenge",
  "4. Proof valid: inert export accepted by Lean kernel + independent/formally verified checkers"
 ],
 "axioms": [
  "propext",
  "Classical.choice",
  "Quot.sound"
 ],
 "editions_checked": [
  "Alpöge original: 175,187 files, 17,374,215 lines, Lean v4.33.1 / Mathlib 0df444a3; export 61,570,595,788 bytes sha256 5ea74b912147c5c93cc2b6d70cc727cf908df2f62ac6a20480a3fa02f6be244e",
  "Sernau readable: 803 files, 299,902 code lines, Lean v4.35.0 / Mathlib 56a00585; export sha256 baf221c81749bf4bcbd6cd56238adfb4e8e780c38ef92d6a7ab458d57df36fc1",
  "Sernau compact: 794 files, 76,149 code lines, Lean v4.35.0 / Mathlib 56a00585; export sha256 ab7b4223b9bd748a1aa68bdb63afb6d6264121fc834aadba7ba3d3796c32115b"
 ],
 "boundary": "MATHNET did not type-check this proof locally; verification is the external community certification recorded here (Directive v2.0 separate reproducible process)."
}
```
- `certification` after:
```json
{
 "parties": [
  "Lean FRO + Mathlib Initiative (joint statement, 21 Nov 2026)",
  "Andrew Sutherland, MIT (independent verification, 20–27 Nov 2026)"
 ],
 "certified_on": "2026-11-21",
 "statement_declaration": "RiemannHypothesis",
 "kernels": [
  "Lean default kernel (leanchecker, incl. --from-export)",
  "Lean paranoid kernel (leanchecker-paranoid)",
  "nanoda (independent Rust kernel)",
  "con-leche (formally verified checker, incl. --compare)",
  "con-ron (formally verified Rust port, incl. --compare)",
  "lean4lean (independent Lean-in-Lean kernel)"
 ],
 "comparator_statement_check": true,
 "source_urls": [
  "https://leanprover-community.github.io/blog/posts/riemann-hypothesis/",
  "https://math.mit.edu/~drew/grh/",
  "https://math.mit.edu/~drew/shortgrh/",
  "https://github.com/kimihiro64/Robin1984",
  "https://github.com/AndrewVSutherland/schoenfeld-rh-lean"
 ],
 "criteria": [
  "1. Statement correct: Mathlib's RiemannHypothesis, vetted by Lean/number-theory experts",
  "2. Library compiles: dozens of independent compilations reproducing the same raw export",
  "3. Code proves the correct statement: comparator + con-leche --compare against Mathlib-only challenge",
  "4. Proof valid: inert export accepted by Lean kernel + independent/formally verified checkers"
 ],
 "axioms": [
  "propext",
  "Classical.choice",
  "Quot.sound"
 ],
 "editions_checked": [
  "Alpöge original: 175,187 files, 17,374,215 lines, Lean v4.33.1 / Mathlib 0df444a3; export 61,570,595,788 bytes sha256 5ea74b912147c5c93cc2b6d70cc727cf908df2f62ac6a20480a3fa02f6be244e",
  "Sernau readable: 803 files, 299,902 code lines, Lean v4.35.0 / Mathlib 56a00585; export sha256 baf221c81749bf4bcbd6cd56238adfb4e8e780c38ef92d6a7ab458d57df36fc1",
  "Sernau compact: 794 files, 76,149 code lines, Lean v4.35.0 / Mathlib 56a00585; export sha256 ab7b4223b9bd748a1aa68bdb63afb6d6264121fc834aadba7ba3d3796c32115b"
 ],
 "boundary": "MATHNET did not type-check this proof locally; verification is the external community certification recorded here (Directive v2.0 separate reproducible process).",
 "arithmetic_consequences": [
  "robin_inequality (forall n > 5040, sigma(n) < e^gamma n log log n) and lagarias_inequality (forall n >= 1, sigma(n) <= H_n + e^{H_n} log H_n): derived by composing riemannHypothesis with the independent Robin1984 formalisation (commit 5ce18bf3); statements mention no zeta or L-function zeros; con-leche/con-ron --compare and nanoda accept; standard axioms only (Sutherland grh page, 24 Nov 2026). The composition still relies on Mathlib's arithmetic definitions (sigma, eulerMascheroniConstant, exp, log).",
  "cyclotomic_corrected_ideal_robin: derived from LFunction_eq_zero_re (GRH for Dirichlet L-functions) through Robin1984's dirichletGRH_iff_cyclotomicCorrectedIdealRobin (Sutherland grh page).",
  "schoenfeld_strict_bound (forall x >= 73.2, |psi(x) - x| < sqrt(x) log^2 x / (8 pi)): equivalence schoenfeld_strict_bound_iff_riemannHypothesis proved in schoenfeld-rh-lean (@0e52d7b1); bound derived from Sernau's compact edition; lake comparator --paranoid PASS for both (Sutherland shortgrh page, 26 Nov 2026)."
 ]
}
```
## 3. Break-proofs — script in full + results verbatim
Script: `cycle24-work/breakproofs/break_r30.py` (mutates copies of the shipped v25; the shipped file is never mutated). Each run is the real suite (`model/test_prototype.py`) against the mutated copy; a break-proof is caught iff the suite exits non-zero AND reports `FAIL R30`.

```python
#!/usr/bin/env python3
"""Cycle 24 Inc 2 R30 break-proofs.

Each mutation is applied to a COPY of generated-prototype-v25.html
and the real suite (model/test_prototype.py) is run against it.
A break-proof passes iff the suite exits non-zero AND reports
"FAIL R30". The shipped v25 file is never mutated.

Mutations (each attacks one R30 clause):
  R30-1  reintroduce a local-type-check claim into the RH L3
         axioms step ("Not type-checked locally" ->
         "Type-checked locally").
  R30-2  strip the verified module count from the RH L3 pilot
         step (175,187 -> 175,186).
  R30-3  insert an affirmative 'human checked' claim into the
         RH L3 pilot step.
  R30-4  point the RH L4 "Run it yourself" step back at
         VerifyClassics.lean.
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "model" / "generated-prototype-v25.html"
OUTDIR = Path(__file__).resolve().parent
html = SRC.read_text(encoding="utf-8")

MUTATIONS = [
    ("R30-1",
     "RH L3 axioms step claims a local type-check",
     lambda h: h.replace(
         "Not type-checked locally: MATHNET's pipeline did "
         "not replay this proof.",
         "Type-checked locally against Mathlib v4.36.0 "
         "pre-built .olean cache.", 1)),
    ("R30-2",
     "strip verified module count 175,187 from RH L3",
     lambda h: h.replace("All 175,187 modules",
                         "All 175,186 modules", 1)),
    ("R30-3",
     "insert affirmative 'human checked' claim into RH L3",
     lambda h: h.replace(
         "How this proof was checked",
         "How this proof was checked — every step human "
         "checked", 1)),
    ("R30-4",
     "RH L4 run-it-yourself points at VerifyClassics.lean",
     lambda h: h.replace(
         "Reproduction is external: clone the proof "
         "repository linked in the Formal tab",
         "The example lives in lean-test/leantest/"
         "VerifyClassics.lean in the MATHNET repository; "
         "clone the proof repository linked in the Formal "
         "tab", 1)),
]

results = []
for name, desc, mutate in MUTATIONS:
    mutated = mutate(html)
    assert mutated != html, f"{name}: mutation did not apply"
    path = OUTDIR / f"{name.lower()}.html"
    path.write_text(mutated, encoding="utf-8")
    proc = subprocess.run(
        [sys.executable, str(ROOT / "model" / "test_prototype.py"),
         str(path)],
        capture_output=True, text=True, cwd=str(ROOT / "model"))
    caught = proc.returncode != 0 and "FAIL R30" in proc.stdout
    fail_lines = [ln for ln in proc.stdout.splitlines()
                  if ln.startswith("FAIL")]
    results.append((name, desc, caught, proc.returncode, fail_lines))
    print(f"{name} ({desc}): "
          f"{'CAUGHT' if caught else 'NOT CAUGHT'} "
          f"(suite exit {proc.returncode})")
    for ln in fail_lines:
        print(f"    {ln}")

ok = all(r[2] for r in results)
print(f"R30 break-proofs: {sum(r[2] for r in results)}/"
      f"{len(results)} caught")
sys.exit(0 if ok else 1)
```

Results (verbatim, `cycle24-work/breakproofs/breakproofs-inc2-summary.log`):
```
R30-1 (RH L3 axioms step claims a local type-check): CAUGHT (suite exit 1)
    FAIL R30 community-certification L3/L4 honesty + RH deepening (Cycle 24 Inc 2) — MN-THM-000032: L3/L4 claims a local type-check for a community-certified proof
R30-2 (strip verified module count 175,187 from RH L3): CAUGHT (suite exit 1)
    FAIL R30 community-certification L3/L4 honesty + RH deepening (Cycle 24 Inc 2) — RH L3 missing verified fragment '175,187'
R30-3 (insert affirmative 'human checked' claim into RH L3): CAUGHT (suite exit 1)
    FAIL R29 copyright/licence footer + Contribute form + truth bar (Cycle 24 Inc 1) — affirmative 'human checked' claim found in full-page
    FAIL R30 community-certification L3/L4 honesty + RH deepening (Cycle 24 Inc 2) — affirmative 'human checked' claim in RH L3
R30-4 (RH L4 run-it-yourself points at VerifyClassics.lean): CAUGHT (suite exit 1)
    FAIL R30 community-certification L3/L4 honesty + RH deepening (Cycle 24 Inc 2) — MN-THM-000032: L3/L4 points at VerifyClassics for a community-certified proof
R30 break-proofs: 4/4 caught
```

## 4. Cycle log (cycle-24-log.md §2, verbatim)
## 2. Increment 2 — RH deepening (MN-THM-000032) — VERIFIED (disk)

Gemini's Part 3 Increment 2 build (shared Doc, "INCREMENT 2
(BUILD): RH DEEPENING") supplied a full Level 3 text for
`_PILOT_L3["riemann-hypothesis"]` and three glossary additions
(χ, Λ(n), Re(s)). Every factual claim was checked against
primary sources before integration (7 Dec 2026): Sutherland's
verification pages (math.mit.edu/~drew/grh/ and /shortgrh/,
both last updated 27 Nov 2026), the Lean FRO + Mathlib
Initiative joint statement, the Robin1984 and
schoenfeld-rh-lean repositories opened live, Schoenfeld 1976's
bibliographic record, the pinned Mathlib checkout (fc4f59e),
and recomputed arithmetic. Disk only — the parent handles
Gemini's verdict turn, upload, CI, live check, and deploy.

### 2.1 Claim-by-claim verification of Gemini's build

- **Mathlib statement verbatim** (`def RiemannHypothesis` at
  RiemannZeta.lean:185; `s ≠ 1` excludes the pole where
  Mathlib assigns a conventional value; ¬∃ excludes trivial
  zeros) — **VERIFIED** (grep at fc4f59e; Sutherland states
  the conventional-value point in the same words).
- **175,187 modules compile; sandboxed rebuild reproduces
  the export byte for byte** — **VERIFIED** (Sutherland grh
  page: zero errors; sandbox = no network, read-only source,
  separate machine; export identical, 61,570,595,788 bytes).
  Nuance recorded: 175,186 of 175,187 compiled files identical
  (one module compiles non-deterministically); the export
  itself is byte-identical.
- **Sernau editions "~300k / ~76k lines"** — **CORRECTED** to
  code lines: readable 299,902 code lines (803 files),
  compact 76,149 (794 files); total lines are 477,124 /
  112,827 (Sutherland shortgrh page). Exports byte-identical
  across two machines — verified.
- **Comparators** — **CORRECTED**: three statement-matching
  tools ran (Comparator, `con-leche --compare`,
  `con-ron --compare`), not "two independent comparators".
  Gemini's "published pp.all elaborations" applies to the
  Robin/Lagarias elaborated statements (Sutherland's
  "elaborated statements" section); the five headline
  statements are published verbatim from the Mathlib-only
  challenge file. "Zero hidden notation or axioms" replaced
  by the sourced facts: `#print axioms` standard three only;
  no axioms declared outside Lean core (15 axioms in the
  environment, all in Init).
- **Multi-kernel acceptance** (Lean default + paranoid
  kernels; nanoda, con-leche, con-ron, lean4lean; con-leche/
  con-ron formally verified relative to set theory) —
  **VERIFIED** (Sutherland tables; Lean FRO joint statement:
  con-leche/con-ron "come with a formal proof, relative to
  set theory, that they cannot accept a false proof").
  Precision added: five modules needed a raised step limit
  in lean4lean on the original proof.
- **Zeta-free cross-check** — **CORRECTED attribution**:
  composing `riemannHypothesis` with Robin1984 (commit
  5ce18bf3) yields `robin_inequality` and
  `lagarias_inequality` (plus `cyclotomic_corrected_ideal_
  robin` from GRH-Dirichlet) — verified. Schoenfeld's bound
  did NOT come from that composition: the ψ-form equivalence
  was proved in schoenfeld-rh-lean (@0e52d7b1) and the bound
  derived from Sernau's compact edition, both passing
  `lake comparator --paranoid` (Sutherland shortgrh page).
  Sutherland's own caveat kept: the consequences still rely
  on Mathlib's arithmetic definitions (σ, γ, exp, log).
- **Robin boundary arithmetic** — **VERIFIED by
  recomputation**: σ(5040) = 19,344 > e^γ·5040·log log 5040
  = 19,237.06; σ(5041) = 5,113 = 1 + 71 + 5041, 5041 = 71²,
  bound at 5041 ≈ 19,241.09.
- **Schoenfeld π-form** (|π(x) − li(x)| < √x·log x/(8π),
  x ≥ 2657) — **VERIFIED as classical** (Schoenfeld 1976,
  Corollary 1; cited in Johnston, Ramanujan J. 2022) but
  **relabelled**: it was not separately Lean-checked in the
  Nov 2026 record. The Lean-checked Schoenfeld consequence
  is the ψ-form (Theorem 10, x ≥ 73.2). The shipped text
  presents the π-form as Schoenfeld's 1976 consequence of
  RH, now unconditional because RH is proved, and says
  plainly it was not separately Lean-checked. Gemini's
  bare "RH is equivalent to [π-form]" is carried by the
  ψ-form equivalence (Lean-proved iff) instead.
- **Honest boundary** (no complete human-readable proof as
  of 3 Dec 2026; no mathematician has read it through;
  Grand RH / ERH / Selberg GRH unproven; Clay separate) —
  **VERIFIED** (Wikipedia, Alpöge's proof article, crawled
  7 Dec 2026; Sutherland's scope note: Dedekind/Hecke/
  automorphic L-functions not among the checked statements).
- **Glossary additions** — **VERIFIED**: Λ(n) definition
  matches Mathlib's `ArithmeticFunction.vonMangoldt`
  (VonMangoldt.lean:65, notation Λ); χ matches
  `DirichletCharacter R n := MulChar (ZMod n) R`
  (DirichletCharacter/Basic.lean:39) in arithmetic-function
  form; Re(s)/s.re standard. All three examples occur
  verbatim in MN-THM-000032 model text (χ_K in
  MN-PRF-000059 step 2; Λ(n) in Level 1; `s.re = 1 / 2` in
  the formal statement) — R28c enforces this.

Nothing was dropped outright; two attributions corrected
(comparators/pp.all scope; Schoenfeld composition), one
precision fix (code lines), one relabel (π-form).

### 2.2 What changed

Model (staged from the Cycle 23 base; ONE regeneration,
chain 422 → 427, cumulative 84ce0d1677aa → c3b666388807;
model SHA-256 `2f033f319862…`):

- **+2 contributors**: MN-CON-000045 Lowell Schoenfeld;
  MN-CON-000046 kimihiro64 (Robin1984 author, GitHub handle
  — real name not stated in the repository, recorded as
  such).
- **+3 sources**: MN-SRC-000099 Schoenfeld 1976 (Math.
  Comp. 30, 337–360, doi:10.2307/2005976, peer-reviewed);
  MN-SRC-000100 Robin1984 (checked commit 5ce18bf3
  recorded; repo has since advanced); MN-SRC-000101
  schoenfeld-rh-lean (@0e52d7b1; AI-written, not
  human-reviewed line by line — recorded).
- **MN-THM-000032**: status_sources 7 → 10 (the three new
  sources; T9a2 reverse binding satisfied both ways);
  status_sources_note extended with the arithmetic-
  consequence cross-check; Level 1 step 2 rewritten for
  exact attribution (equivalence in schoenfeld-rh-lean,
  bound from the compact edition, π-form labelled
  not-separately-Lean-checked); Level 1 step 3 gains the
  Robin1984 Lean derivation sentence. Evidence dimensions
  unchanged: L3 community certification, L4 machine
  re-verification, L5 not_applicable; strength 94, depth
  5/6 — the deepening adds sourced detail, not new
  evidence layers, so no score change is justified.
- **MN-FML-000041** certification: new
  `arithmetic_consequences` field (robin + lagarias via
  Robin1984; cyclotomic ideal Robin from GRH-Dirichlet;
  Schoenfeld ψ bound via schoenfeld-rh-lean + compact
  edition, each with its check record); source_urls gains
  both repository URLs (3 → 5). T20 still satisfied.

Generator (`model/build_prototype.py`):

- `_PILOT_L3["riemann-hypothesis"]`: the verified Level 3
  text (formal specification; the four-part checking
  account; finite illustrations; honest boundary).
- `_PILOT_L3_META`: pilot step title/why overrides — RH's
  step is "How this proof was checked", not the false
  "How Mathlib actually proves it".
- **Community-certification branch in `_derive_levels`**
  (correctness fix, all three landmarks): pre-Increment-2
  derived L3/L4 text claimed "Type-checked locally against
  Mathlib v4.36.0 pre-built .olean cache" and a
  VerifyClassics example for RH/FLT/Poincaré — false,
  MATHNET never replayed those proofs. Community theorems
  now derive: statement-declaration step (Mathlib holds
  the statement, not the proof; comparator contract),
  axioms boundary "Not type-checked locally: MATHNET's
  pipeline did not replay this proof…", L4 axiom check
  from the external certification's `#print axioms` audit,
  L4 reproduction via the external repository's comparator
  configuration. Local theorems' derived text is
  byte-unchanged.
- OUT bumped to `generated-prototype-v25.html` (lockstep:
  build_prototype.py, test_prototype.py,
  check_committed_html.py; run_all_checks label R0–R30).

Glossary (`model/learn_guide.py`): χ, Λ(n), Re(s) entries
added (123 → 126). R28c's symbol set extended with χ and Λ
so coverage enforces them going forward.

Guard: **R30** (test_prototype.py) — every
community-certified theorem's L3/L4 must not contain
"Type-checked locally" or "VerifyClassics.lean", must carry
the not-replayed boundary and the statement-declaration
step; RH L3 must carry the verified fragments (175,187;
299,902; 76,149; con-ron --compare; robin_inequality;
lagarias_inequality; 73.2; 19,344; 19,237.06; 5,113;
"did not replay this proof locally"; the Grand RH/ERH/
Selberg boundary); zero affirmative "human checked" in
RH L3. Break-proofs `cycle24-work/breakproofs/
break_r30.py` (R30-1 local-type-check claim reintroduced;
R30-2 module count mutated; R30-3 affirmative human-checked
inserted; R30-4 VerifyClassics pointer restored) — results
in §2.3.

Status bar recomputed from the model: unchanged (34
Established · 5.0 of 6 · 77/100) — the increment changes
no theorem's evidence dimensions. Footer data-model counts
derive from the model (sources 98 → 101, contributors
44 → 46 where shown).

### 2.3 Checks

- Regeneration: chain verify OK (427 entries); record diff
  exactly the staged edits (changed MN-THM-000032,
  MN-FML-000041; added 5 records; removed none).
- Generator build: v25 shipped with the generated-HTML
  suite PASS on the shipped file (R30 PASS line in build
  output).
- PRE-FLIGHT OK 7/7 (`cycle24-work/preflight-inc2.log`:
  model suite ALL TESTS PASS; generated-HTML R0–R30 ALL
  CHECKS PASS; FRESH; QUERY OK; chain 427 verify; anchor
  history OK 422 → 427).
- R30 break-proofs **4/4 caught**, each failing R30 (R30-3
  also trips R29's full-page human-checked scan, as
  expected): R30-1 local-type-check claim → "L3/L4 claims
  a local type-check"; R30-2 module count mutated →
  "RH L3 missing verified fragment '175,187'"; R30-3
  affirmative human-checked → caught by R30 and R29;
  R30-4 VerifyClassics pointer → "L3/L4 points at
  VerifyClassics".

### 2.4 Deviations from Gemini's text

1. **Schoenfeld attribution split** (Gemini grouped the
   Schoenfeld bound under the Robin1984 composition): the
   shipped text separates the two compositions (Robin1984
   → robin/lagarias; schoenfeld-rh-lean + compact edition
   → ψ bound), per Sutherland's pages.
2. **π-form relabelled** from a Lean-checked consequence
   to Schoenfeld's 1976 classical corollary, now
   unconditional via the proved RH, explicitly not
   separately Lean-checked in the Nov 2026 record.
3. **Comparator wording corrected** (three tools; pp.all
   scope narrowed to the arithmetic consequences; axiom
   facts stated as sourced).
4. **Code-line counts** replace Gemini's rounded "~300k /
   ~76k lines" (299,902 / 76,149 code lines).
5. **Community L3/L4 honesty branch** (beyond Gemini's
   RH-only text): the derived-text fix applies to FLT and
   Poincaré too, since the false local-type-check claim
   was in their L3/L4 as well. Their pilot deepening texts
   remain Increments 3–4.
6. **Model sources added** (Gemini's build was generator-
   only): the new L3 citations are backed by MN-SRC
   records so every claim traces to a source record, per
   MATHNET's evidence rules.

### 2.5 Honest limits

- The checking account is REPORTED from the certifying
  parties' published records (Sutherland's logs, Lean FRO
  statement), not re-run by MATHNET: MATHNET did not
  replay the RH proof, and L4 remains machine
  re-verification by external parties, never human
  comprehension. `human_review_status` stays "unreviewed";
  "human checked" stays withheld.
- Robin1984's repository has advanced past the checked
  commit 5ce18bf3; the record's checks concern that
  commit. schoenfeld-rh-lean is AI-written and not
  human-reviewed line by line (its own provenance note);
  it is machine-checked evidence, not human review.
- The π-form bound's unconditional status follows from
  Schoenfeld's 1976 conditional theorem plus the proved
  RH; MATHNET records it as a mathematical consequence,
  not as a separately machine-checked theorem.
- No rendered-page/browser check was run by this agent
  (no DOM on the VM); the parent's live test after deploy
  is the rendering authority.


## 5. Suite outputs (verbatim)
PRE-FLIGHT (`python3 run_all_checks.py --base-model cycle24-work/base-model-cycle23.json --base-anchor cycle24-work/base-anchor-cycle23.json`, exit 0):
```
PASS T4a no duplicate IDs — 427 ids, 427 unique
PASS T4b every MN- reference resolves — missing: []
PASS T4c no duplicate contributor names — 46 contributors, names unique
PASS T1 every edge has a resolvable source — 78 edges, 0 without a source
PASS T2 at least one theorem→theorem edge — 33 found: ['MN-DEP-000008', 'MN-DEP-000011', 'MN-DEP-000012', 'MN-DEP-000013', 'MN-DEP-000015', 'MN-DEP-000028', 'MN-DEP-000029', 'MN-DEP-000030', 'MN-DEP-000031', 'MN-DEP-000033', 'MN-DEP-000034', 'MN-DEP-000036', 'MN-DEP-000041', 'MN-DEP-000045', 'MN-DEP-000047', 'MN-DEP-000048', 'MN-DEP-000050', 'MN-DEP-000051', 'MN-DEP-000052', 'MN-DEP-000053', 'MN-DEP-000054', 'MN-DEP-000055', 'MN-DEP-000056', 'MN-DEP-000060', 'MN-DEP-000061', 'MN-DEP-000062', 'MN-DEP-000064', 'MN-DEP-000065', 'MN-DEP-000067', 'MN-DEP-000069', 'MN-DEP-000070', 'MN-DEP-000073', 'MN-DEP-000076']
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
PASS T3 two-source rule MN-THM-000032 (PROVED) — 9 independent parties: ['Andrew Sutherland (MIT)', 'Andrew Sutherland (schoenfeld-rh-lean)', 'Lean FRO + Mathlib Initiative', 'Levent Alpöge (Anthropic)', 'Lowell Schoenfeld (Mathematics of Computation)', 'Luke Sernau / Anthropic (grh-lean)', 'Mathlib community', 'Wikipedia community', 'kimihiro64 (Robin1984 formalisation)']
PASS T3 two-source rule MN-THM-000033 (PROVED) — 5 independent parties: ['Anthropic', 'Kevin Buzzard / Imperial College London', 'Mathlib community', 'Papex', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000034 (PROVED) — 6 independent parties: ['Bruce Kleiner & John Lott (Geometry & Topology)', 'Deep Bhattacharjee', 'FrenzyMath', 'Mathlib community', 'Qin–Liao–Khaitan–Chow (Cornell/UCSD/Princeton PLI)', 'Wikipedia community']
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
PASS T7 no NQE / Theorem 8.7 as content — scope_note exclusion mention only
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
PASS T9a every status_source of MN-THM-000032 actually supports it — 10 sources all support MN-THM-000032
PASS T9a every status_source of MN-THM-000033 actually supports it — 7 sources all support MN-THM-000033
PASS T9a every status_source of MN-THM-000034 actually supports it — 8 sources all support MN-THM-000034
PASS T9a2 source MN-SRC-000001 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000002 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000003 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000004 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000005 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000006 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000007 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000008 supports_theorems reciprocated by each theorem's status_sources — 34 theorem(s) reciprocate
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
PASS T10a manifest count matches theorems — manifest=34 actual=34
PASS T10b theorems ids contiguous from 1 (deletion breaks this) — ids=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021', 'MN-THM-000022', 'MN-THM-000023', 'MN-THM-000024', 'MN-THM-000025', 'MN-THM-000026', 'MN-THM-000027', 'MN-THM-000028', 'MN-THM-000029', 'MN-THM-000030', 'MN-THM-000031', 'MN-THM-000032', 'MN-THM-000033', 'MN-THM-000034']
PASS T10a manifest count matches proofs — manifest=61 actual=61
PASS T10b proofs ids contiguous from 1 (deletion breaks this) — ids=['MN-PRF-000001', 'MN-PRF-000002', 'MN-PRF-000003', 'MN-PRF-000004', 'MN-PRF-000005', 'MN-PRF-000006', 'MN-PRF-000007', 'MN-PRF-000008', 'MN-PRF-000009', 'MN-PRF-000010', 'MN-PRF-000011', 'MN-PRF-000012', 'MN-PRF-000013', 'MN-PRF-000014', 'MN-PRF-000015', 'MN-PRF-000016', 'MN-PRF-000017', 'MN-PRF-000018', 'MN-PRF-000019', 'MN-PRF-000020', 'MN-PRF-000021', 'MN-PRF-000022', 'MN-PRF-000023', 'MN-PRF-000024', 'MN-PRF-000025', 'MN-PRF-000026', 'MN-PRF-000027', 'MN-PRF-000028', 'MN-PRF-000029', 'MN-PRF-000030', 'MN-PRF-000031', 'MN-PRF-000032', 'MN-PRF-000033', 'MN-PRF-000034', 'MN-PRF-000035', 'MN-PRF-000036', 'MN-PRF-000037', 'MN-PRF-000038', 'MN-PRF-000039', 'MN-PRF-000040', 'MN-PRF-000041', 'MN-PRF-000042', 'MN-PRF-000043', 'MN-PRF-000044', 'MN-PRF-000045', 'MN-PRF-000046', 'MN-PRF-000047', 'MN-PRF-000048', 'MN-PRF-000049', 'MN-PRF-000050', 'MN-PRF-000051', 'MN-PRF-000052', 'MN-PRF-000053', 'MN-PRF-000054', 'MN-PRF-000055', 'MN-PRF-000056', 'MN-PRF-000057', 'MN-PRF-000058', 'MN-PRF-000059', 'MN-PRF-000060', 'MN-PRF-000061']
PASS T10a manifest count matches formal_proofs — manifest=43 actual=43
PASS T10b formal_proofs ids contiguous from 1 (deletion breaks this) — ids=['MN-FML-000001', 'MN-FML-000002', 'MN-FML-000003', 'MN-FML-000004', 'MN-FML-000005', 'MN-FML-000006', 'MN-FML-000007', 'MN-FML-000008', 'MN-FML-000009', 'MN-FML-000010', 'MN-FML-000011', 'MN-FML-000012', 'MN-FML-000013', 'MN-FML-000014', 'MN-FML-000015', 'MN-FML-000016', 'MN-FML-000017', 'MN-FML-000018', 'MN-FML-000019', 'MN-FML-000020', 'MN-FML-000021', 'MN-FML-000022', 'MN-FML-000023', 'MN-FML-000024', 'MN-FML-000025', 'MN-FML-000026', 'MN-FML-000027', 'MN-FML-000028', 'MN-FML-000029', 'MN-FML-000030', 'MN-FML-000031', 'MN-FML-000032', 'MN-FML-000033', 'MN-FML-000034', 'MN-FML-000035', 'MN-FML-000036', 'MN-FML-000037', 'MN-FML-000038', 'MN-FML-000039', 'MN-FML-000040', 'MN-FML-000041', 'MN-FML-000042', 'MN-FML-000043']
PASS T10a manifest count matches verification_runs — manifest=44 actual=44
PASS T10b verification_runs ids contiguous from 1 (deletion breaks this) — ids=['MN-VRF-000001', 'MN-VRF-000002', 'MN-VRF-000003', 'MN-VRF-000004', 'MN-VRF-000005', 'MN-VRF-000006', 'MN-VRF-000007', 'MN-VRF-000008', 'MN-VRF-000009', 'MN-VRF-000010', 'MN-VRF-000011', 'MN-VRF-000012', 'MN-VRF-000013', 'MN-VRF-000014', 'MN-VRF-000015', 'MN-VRF-000016', 'MN-VRF-000017', 'MN-VRF-000018', 'MN-VRF-000019', 'MN-VRF-000020', 'MN-VRF-000021', 'MN-VRF-000022', 'MN-VRF-000023', 'MN-VRF-000024', 'MN-VRF-000025', 'MN-VRF-000026', 'MN-VRF-000027', 'MN-VRF-000028', 'MN-VRF-000029', 'MN-VRF-000030', 'MN-VRF-000031', 'MN-VRF-000032', 'MN-VRF-000033', 'MN-VRF-000034', 'MN-VRF-000035', 'MN-VRF-000036', 'MN-VRF-000037', 'MN-VRF-000038', 'MN-VRF-000039', 'MN-VRF-000040', 'MN-VRF-000041', 'MN-VRF-000042', 'MN-VRF-000043', 'MN-VRF-000044']
PASS T10a manifest count matches sources — manifest=101 actual=101
PASS T10b sources ids contiguous from 1 (deletion breaks this) — ids=['MN-SRC-000001', 'MN-SRC-000002', 'MN-SRC-000003', 'MN-SRC-000004', 'MN-SRC-000005', 'MN-SRC-000006', 'MN-SRC-000007', 'MN-SRC-000008', 'MN-SRC-000009', 'MN-SRC-000010', 'MN-SRC-000011', 'MN-SRC-000012', 'MN-SRC-000013', 'MN-SRC-000014', 'MN-SRC-000015', 'MN-SRC-000016', 'MN-SRC-000017', 'MN-SRC-000018', 'MN-SRC-000019', 'MN-SRC-000020', 'MN-SRC-000021', 'MN-SRC-000022', 'MN-SRC-000023', 'MN-SRC-000024', 'MN-SRC-000025', 'MN-SRC-000026', 'MN-SRC-000027', 'MN-SRC-000028', 'MN-SRC-000029', 'MN-SRC-000030', 'MN-SRC-000031', 'MN-SRC-000032', 'MN-SRC-000033', 'MN-SRC-000034', 'MN-SRC-000035', 'MN-SRC-000036', 'MN-SRC-000037', 'MN-SRC-000038', 'MN-SRC-000039', 'MN-SRC-000040', 'MN-SRC-000041', 'MN-SRC-000042', 'MN-SRC-000043', 'MN-SRC-000044', 'MN-SRC-000045', 'MN-SRC-000046', 'MN-SRC-000047', 'MN-SRC-000048', 'MN-SRC-000049', 'MN-SRC-000050', 'MN-SRC-000051', 'MN-SRC-000052', 'MN-SRC-000053', 'MN-SRC-000054', 'MN-SRC-000055', 'MN-SRC-000056', 'MN-SRC-000057', 'MN-SRC-000058', 'MN-SRC-000059', 'MN-SRC-000060', 'MN-SRC-000061', 'MN-SRC-000062', 'MN-SRC-000063', 'MN-SRC-000064', 'MN-SRC-000065', 'MN-SRC-000066', 'MN-SRC-000067', 'MN-SRC-000068', 'MN-SRC-000069', 'MN-SRC-000070', 'MN-SRC-000071', 'MN-SRC-000072', 'MN-SRC-000073', 'MN-SRC-000074', 'MN-SRC-000075', 'MN-SRC-000076', 'MN-SRC-000077', 'MN-SRC-000078', 'MN-SRC-000079', 'MN-SRC-000080', 'MN-SRC-000081', 'MN-SRC-000082', 'MN-SRC-000083', 'MN-SRC-000084', 'MN-SRC-000085', 'MN-SRC-000086', 'MN-SRC-000087', 'MN-SRC-000088', 'MN-SRC-000089', 'MN-SRC-000090', 'MN-SRC-000091', 'MN-SRC-000092', 'MN-SRC-000093', 'MN-SRC-000094', 'MN-SRC-000095', 'MN-SRC-000096', 'MN-SRC-000097', 'MN-SRC-000098', 'MN-SRC-000099', 'MN-SRC-000100', 'MN-SRC-000101']
PASS T10a manifest count matches dependencies — manifest=78 actual=78
PASS T10b dependencies ids contiguous from 1 (deletion breaks this) — ids=['MN-DEP-000001', 'MN-DEP-000002', 'MN-DEP-000003', 'MN-DEP-000004', 'MN-DEP-000005', 'MN-DEP-000006', 'MN-DEP-000007', 'MN-DEP-000008', 'MN-DEP-000009', 'MN-DEP-000010', 'MN-DEP-000011', 'MN-DEP-000012', 'MN-DEP-000013', 'MN-DEP-000014', 'MN-DEP-000015', 'MN-DEP-000016', 'MN-DEP-000017', 'MN-DEP-000018', 'MN-DEP-000019', 'MN-DEP-000020', 'MN-DEP-000021', 'MN-DEP-000022', 'MN-DEP-000023', 'MN-DEP-000024', 'MN-DEP-000025', 'MN-DEP-000026', 'MN-DEP-000027', 'MN-DEP-000028', 'MN-DEP-000029', 'MN-DEP-000030', 'MN-DEP-000031', 'MN-DEP-000032', 'MN-DEP-000033', 'MN-DEP-000034', 'MN-DEP-000035', 'MN-DEP-000036', 'MN-DEP-000037', 'MN-DEP-000038', 'MN-DEP-000039', 'MN-DEP-000040', 'MN-DEP-000041', 'MN-DEP-000042', 'MN-DEP-000043', 'MN-DEP-000044', 'MN-DEP-000045', 'MN-DEP-000046', 'MN-DEP-000047', 'MN-DEP-000048', 'MN-DEP-000049', 'MN-DEP-000050', 'MN-DEP-000051', 'MN-DEP-000052', 'MN-DEP-000053', 'MN-DEP-000054', 'MN-DEP-000055', 'MN-DEP-000056', 'MN-DEP-000057', 'MN-DEP-000058', 'MN-DEP-000059', 'MN-DEP-000060', 'MN-DEP-000061', 'MN-DEP-000062', 'MN-DEP-000063', 'MN-DEP-000064', 'MN-DEP-000065', 'MN-DEP-000066', 'MN-DEP-000067', 'MN-DEP-000068', 'MN-DEP-000069', 'MN-DEP-000070', 'MN-DEP-000071', 'MN-DEP-000072', 'MN-DEP-000073', 'MN-DEP-000074', 'MN-DEP-000075', 'MN-DEP-000076', 'MN-DEP-000077', 'MN-DEP-000078']
PASS T10a manifest count matches contributors — manifest=46 actual=46
PASS T10b contributors ids contiguous from 1 (deletion breaks this) — ids=['MN-CON-000001', 'MN-CON-000002', 'MN-CON-000003', 'MN-CON-000004', 'MN-CON-000005', 'MN-CON-000006', 'MN-CON-000007', 'MN-CON-000008', 'MN-CON-000009', 'MN-CON-000010', 'MN-CON-000011', 'MN-CON-000012', 'MN-CON-000013', 'MN-CON-000014', 'MN-CON-000015', 'MN-CON-000016', 'MN-CON-000017', 'MN-CON-000018', 'MN-CON-000019', 'MN-CON-000020', 'MN-CON-000021', 'MN-CON-000022', 'MN-CON-000023', 'MN-CON-000024', 'MN-CON-000025', 'MN-CON-000026', 'MN-CON-000027', 'MN-CON-000028', 'MN-CON-000029', 'MN-CON-000030', 'MN-CON-000031', 'MN-CON-000032', 'MN-CON-000033', 'MN-CON-000034', 'MN-CON-000035', 'MN-CON-000036', 'MN-CON-000037', 'MN-CON-000038', 'MN-CON-000039', 'MN-CON-000040', 'MN-CON-000041', 'MN-CON-000042', 'MN-CON-000043', 'MN-CON-000044', 'MN-CON-000045', 'MN-CON-000046']
PASS T10a manifest count matches pathways — manifest=4 actual=4
PASS T10b pathways ids contiguous from 1 (deletion breaks this) — ids=['MN-PTH-000001', 'MN-PTH-000002', 'MN-PTH-000003', 'MN-PTH-000004']
PASS T10a manifest count matches concepts — manifest=8 actual=8
PASS T10a manifest count matches ai_agents — manifest=5 actual=5
PASS T10b ai_agents ids contiguous from 1 (deletion breaks this) — ids=['MN-AGT-000001', 'MN-AGT-000002', 'MN-AGT-000003', 'MN-AGT-000004', 'MN-AGT-000005']
PASS T10a manifest count matches guided_paths — manifest=3 actual=3
PASS T10b guided_paths ids contiguous from 1 (deletion breaks this) — ids=['MN-GP-000001', 'MN-GP-000002', 'MN-GP-000003']
PASS T10c revision_history of MN-THM-000001 contiguous from 1 — versions=[1, 2, 3, 4, 5]
PASS T10c revision_history of MN-THM-000002 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9]
PASS T10c revision_history of MN-THM-000003 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6]
PASS T10c revision_history of MN-THM-000004 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6]
PASS T10c revision_history of MN-THM-000005 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6]
PASS T10c revision_history of MN-THM-000006 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7]
PASS T10c revision_history of MN-THM-000007 contiguous from 1 — versions=[1, 2, 3, 4, 5]
PASS T10c revision_history of MN-THM-000008 contiguous from 1 — versions=[1, 2, 3, 4, 5]
PASS T10c revision_history of MN-THM-000009 contiguous from 1 — versions=[1, 2, 3, 4, 5]
PASS T10c revision_history of MN-THM-000010 contiguous from 1 — versions=[1, 2, 3, 4, 5]
PASS T10c revision_history of MN-THM-000011 contiguous from 1 — versions=[1, 2, 3, 4, 5]
PASS T10c revision_history of MN-THM-000012 contiguous from 1 — versions=[1, 2, 3, 4, 5]
PASS T10c revision_history of MN-THM-000013 contiguous from 1 — versions=[1, 2, 3, 4, 5]
PASS T10c revision_history of MN-THM-000014 contiguous from 1 — versions=[1, 2, 3, 4]
PASS T10c revision_history of MN-THM-000015 contiguous from 1 — versions=[1, 2, 3, 4]
PASS T10c revision_history of MN-THM-000016 contiguous from 1 — versions=[1, 2, 3, 4]
PASS T10c revision_history of MN-THM-000017 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-THM-000018 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-THM-000019 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-THM-000020 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-THM-000021 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-THM-000022 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-THM-000023 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-THM-000024 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-THM-000025 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-THM-000026 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-THM-000027 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000028 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000029 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000030 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000031 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000032 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-THM-000033 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000034 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000006 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-PRF-000007 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000008 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000009 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000010 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000011 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000012 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-PRF-000013 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-PRF-000014 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000015 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000016 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000017 contiguous from 1 — versions=[1]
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
PASS T10c revision_history of MN-FML-000043 contiguous from 1 — versions=[1]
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
PASS T10c revision_history of MN-SRC-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000006 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000007 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000008 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
PASS T10c revision_history of MN-SRC-000009 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000010 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000011 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000012 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000013 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000014 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000015 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000016 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000017 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-SRC-000018 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000019 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000020 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000021 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000022 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000023 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000024 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000025 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000026 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000027 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000028 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000029 contiguous from 1 — versions=[1]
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
PASS T10c revision_history of MN-SRC-000095 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000096 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000097 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000098 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000099 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000100 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000101 contiguous from 1 — versions=[1]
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
PASS T10c revision_history of MN-CON-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000002 contiguous from 1 — versions=[1]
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
PASS T10c revision_history of MN-CON-000044 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000045 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000046 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PTH-000001 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-PTH-000002 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-PTH-000003 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
PASS T10c revision_history of MN-PTH-000004 contiguous from 1 — versions=[1, 2, 3, 4]
PASS T10c revision_history of c-prime contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of c-div contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of c-contra contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of c-induct contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of c-right contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of c-cont contiguous from 1 — versions=[1]
PASS T10c revision_history of c-inner contiguous from 1 — versions=[1]
PASS T10c revision_history of c-limit contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-AGT-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-AGT-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-AGT-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-AGT-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-AGT-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-GP-000001 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-GP-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-GP-000003 contiguous from 1 — versions=[1, 2]
PASS T10d revision_chain recomputes (hash chain over current versions) — 427 entries, 427 records
PASS T10f chain anchor matches the model (tip + cumulative tip + length + model SHA + manifest counts) — anchor tip=3fa4ad582726 model tip=3fa4ad582726 anchor cumulative=c3b666388807 current=c3b666388807 anchor model sha=2f033f319862 current=2f033f319862
PASS T10e dated tombstone for the intentional NQE 8.7 removal — 1 tombstone(s)
PASS T10g anchor pins tombstones + environment hashes, tombstone count and per-tombstone hashes — anchor tombstones=3f7472b17ed6 current=3f7472b17ed6 anchor env=c95f92f022a6 current=c95f92f022a6 anchor count=1 actual=1 anchor tombstone_hashes=['64ef62fe'] current=['64ef62fe']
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
PASS T11b MN-PRF-000003 peer-reviewed 'present' backed by a qualifying source — ref=MN-SRC-000007 source_type=peer_reviewed_journal
PASS T11b MN-PRF-000021 peer-reviewed 'present' backed by a qualifying source — ref=MN-SRC-000036 source_type=peer_reviewed_journal
PASS T11b MN-PRF-000060 peer-reviewed 'present' backed by a qualifying source — ref=MN-SRC-000090 source_type=peer_reviewed_journal
PASS T11b MN-PRF-000061 peer-reviewed 'present' backed by a qualifying source — ref=MN-SRC-000098 source_type=peer_reviewed_journal
PASS T12a latest.json exists and parses
PASS T12b latest.json result is PASS/FAIL/ERROR — result=PASS
PASS T12c latest.json run_file exists in runs/ — run_file=run-20261206T222751128831Z.json
PASS T12d latest.json run_finished_utc is a valid ISO timestamp — run_finished_utc=2026-12-06T22:27:51.128632+00:00
PASS T12e latest.json verify_file_sha256 == model pin == on-disk file hash — latest=ed19bbec104e model=ed19bbec104e disk=ed19bbec104e
PASS T12e latest.json test_file_sha256 == model pin == on-disk file hash — latest=6aba60dad635 model=6aba60dad635 disk=6aba60dad635
PASS T12f latest.json is byte-identical to runs/<run_file> on disk — run file sha=77f1af392691 latest sha=77f1af392691
PASS T12g latest.json OBSERVED lean_toolchain / mathlib_rev match the model pins — observed toolchain=leanprover/lean4:v4.36.0 mathlib=fc4f59e577fe pinned toolchain=4.36.0 model toolchain=4.36.0 model mathlib=fc4f59e577fe
PASS T13a theorem statements non-empty and distinct — 34 statements, 34 distinct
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
PASS T13f theorem→theorem MN-DEP relationships are valid spec §3.2.6 values — 33 theorem→theorem edges, relationships valid
PASS T13g every MN-DEP relationship is a valid spec §3.2.6 value — 78 dependencies, relationships valid
PASS T13f no duplicate theorem→theorem (from_id, to_id) edges — 33 edges, all distinct
PASS T13f theorem→theorem dependency graph is acyclic (no A -> B -> A, no self-loop A -> A) — 33 edges, acyclic
PASS T13f MN-THM-000001 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000001 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000032'] edges=['MN-THM-000032']
PASS T13f MN-THM-000002 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000004', 'MN-THM-000005'] edges=['MN-THM-000004', 'MN-THM-000005']
PASS T13f MN-THM-000002 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000027'] edges=['MN-THM-000027']
PASS T13f MN-THM-000003 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000003 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000004 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000004 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000002'] edges=['MN-THM-000002']
PASS T13f MN-THM-000005 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000006'] edges=['MN-THM-000006']
PASS T13f MN-THM-000005 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000002', 'MN-THM-000033', 'MN-THM-000027'] edges=['MN-THM-000002', 'MN-THM-000027', 'MN-THM-000033']
PASS T13f MN-THM-000006 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000007'] edges=['MN-THM-000007']
PASS T13f MN-THM-000006 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000005', 'MN-THM-000008', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000020', 'MN-THM-000027'] edges=['MN-THM-000005', 'MN-THM-000008', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000020', 'MN-THM-000027']
PASS T13f MN-THM-000007 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000023'] edges=['MN-THM-000023']
PASS T13f MN-THM-000007 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000006', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019'] edges=['MN-THM-000006', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019']
PASS T13f MN-THM-000008 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000006'] edges=['MN-THM-000006']
PASS T13f MN-THM-000008 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000019'] edges=['MN-THM-000019']
PASS T13f MN-THM-000009 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000009 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000010 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000010 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000011 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000011 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000012 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000012 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000013 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000013 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000014 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000014 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000015 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000015 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000016 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000024', 'MN-THM-000025'] edges=['MN-THM-000024', 'MN-THM-000025']
PASS T13f MN-THM-000016 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000017 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000007', 'MN-THM-000006'] edges=['MN-THM-000006', 'MN-THM-000007']
PASS T13f MN-THM-000017 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000018 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000007', 'MN-THM-000006'] edges=['MN-THM-000006', 'MN-THM-000007']
PASS T13f MN-THM-000018 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000019 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000008', 'MN-THM-000007'] edges=['MN-THM-000007', 'MN-THM-000008']
PASS T13f MN-THM-000019 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000020 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000006'] edges=['MN-THM-000006']
PASS T13f MN-THM-000020 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000021 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000021 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000022 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000022 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000023', 'MN-THM-000027'] edges=['MN-THM-000023', 'MN-THM-000027']
PASS T13f MN-THM-000023 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000022'] edges=['MN-THM-000022']
PASS T13f MN-THM-000023 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000007'] edges=['MN-THM-000007']
PASS T13f MN-THM-000024 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000024 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000025', 'MN-THM-000026', 'MN-THM-000016', 'MN-THM-000028', 'MN-THM-000030', 'MN-THM-000031'] edges=['MN-THM-000016', 'MN-THM-000025', 'MN-THM-000026', 'MN-THM-000028', 'MN-THM-000030', 'MN-THM-000031']
PASS T13f MN-THM-000025 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000024'] edges=['MN-THM-000024']
PASS T13f MN-THM-000025 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000026', 'MN-THM-000016'] edges=['MN-THM-000016', 'MN-THM-000026']
PASS T13f MN-THM-000026 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000024', 'MN-THM-000025'] edges=['MN-THM-000024', 'MN-THM-000025']
PASS T13f MN-THM-000026 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000028', 'MN-THM-000031'] edges=['MN-THM-000028', 'MN-THM-000031']
PASS T13f MN-THM-000027 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000002', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000022'] edges=['MN-THM-000002', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000022']
PASS T13f MN-THM-000027 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000028 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000024', 'MN-THM-000026', 'MN-THM-000031'] edges=['MN-THM-000024', 'MN-THM-000026', 'MN-THM-000031']
PASS T13f MN-THM-000028 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000029'] edges=['MN-THM-000029']
PASS T13f MN-THM-000029 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000028', 'MN-THM-000031'] edges=['MN-THM-000028', 'MN-THM-000031']
PASS T13f MN-THM-000029 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000030 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000024'] edges=['MN-THM-000024']
PASS T13f MN-THM-000030 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000031 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000024', 'MN-THM-000026'] edges=['MN-THM-000024', 'MN-THM-000026']
PASS T13f MN-THM-000031 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000028', 'MN-THM-000029'] edges=['MN-THM-000028', 'MN-THM-000029']
PASS T13f MN-THM-000032 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000001'] edges=['MN-THM-000001']
PASS T13f MN-THM-000032 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000033 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000005'] edges=['MN-THM-000005']
PASS T13f MN-THM-000033 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000034 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000034 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T14 formal_proofs mathlib_declaration == VerifyClassics.lean #print axioms declarations — lean=['EuclideanGeometry.angle_add_angle_add_angle_eq_pi', 'EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two', 'Finset.sum_range_id', 'Fintype.exists_ne_map_eq_of_card_lt', 'Function.cantor_surjective', 'Int.gcd_eq_gcd_ab', 'IsCompact.exists_isMaxOn', 'IsCompact.exists_isMinOn', 'Nat.ModEq.pow_totient', 'Nat.Prime.dvd_mul', 'Nat.Prime.irrational_sqrt', 'Nat.div_add_mod', "Nat.find_min'", 'Nat.find_spec', 'Nat.infinite_setOfPred_prime', 'Nat.mod_lt', 'Nat.primeFactorsList_unique', 'Nat.prime_iff_fac_equiv_neg_one', 'Real.exists_isLUB', 'Real.geom_mean_le_arith_mean2_weighted', 'Real.not_summable_one_div_natCast', 'ZMod.chineseRemainder', 'ZMod.pow_card_sub_one_eq_one', 'abs_real_inner_le_norm', 'add_pow', 'den_dvd_of_is_root', 'exists_deriv_eq_slope', 'exists_deriv_eq_zero', 'exists_hasDerivAt_eq_slope', 'exists_hasDerivAt_eq_zero', 'exists_nat_gt', 'geom_sum_eq', 'intermediate_value_Icc', 'irrational_sqrt_natCast_iff', 'irrational_sqrt_two', 'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero', 'num_dvd_of_is_root', 'tendsto_of_tendsto_of_tendsto_of_le_of_le', "tendsto_of_tendsto_of_tendsto_of_le_of_le'", 'tendsto_subseq_of_bounded'] model=['EuclideanGeometry.angle_add_angle_add_angle_eq_pi', 'EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two', 'Finset.sum_range_id', 'Fintype.exists_ne_map_eq_of_card_lt', 'Function.cantor_surjective', 'Int.gcd_eq_gcd_ab', 'IsCompact.exists_isMaxOn', 'IsCompact.exists_isMinOn', 'Nat.ModEq.pow_totient', 'Nat.Prime.dvd_mul', 'Nat.Prime.irrational_sqrt', 'Nat.div_add_mod', "Nat.find_min'", 'Nat.find_spec', 'Nat.infinite_setOfPred_prime', 'Nat.mod_lt', 'Nat.primeFactorsList_unique', 'Nat.prime_iff_fac_equiv_neg_one', 'Real.exists_isLUB', 'Real.geom_mean_le_arith_mean2_weighted', 'Real.not_summable_one_div_natCast', 'ZMod.chineseRemainder', 'ZMod.pow_card_sub_one_eq_one', 'abs_real_inner_le_norm', 'add_pow', 'den_dvd_of_is_root', 'exists_deriv_eq_slope', 'exists_deriv_eq_zero', 'exists_hasDerivAt_eq_slope', 'exists_hasDerivAt_eq_zero', 'exists_nat_gt', 'geom_sum_eq', 'intermediate_value_Icc', 'irrational_sqrt_natCast_iff', 'irrational_sqrt_two', 'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero', 'num_dvd_of_is_root', 'tendsto_of_tendsto_of_tendsto_of_le_of_le', "tendsto_of_tendsto_of_tendsto_of_le_of_le'", 'tendsto_subseq_of_bounded']
PASS T20 community-certification formal proofs carry complete certification evidence (Cycle 23)
PASS T15 challenge_log schema on every theorem (L6)
PASS T16 computational_checks pinned to the recorded run (L5)
PASS T17 Proof Journey Levels 0-2 complete + provenance
PASS T18 guided_paths resolve to model records
PASS T18b guided-path adjacency is edge-backed or motivates
PASS T19 target queue disjoint from admitted theorems

RESULT: ALL TESTS PASS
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
Ran 85 tests in 2.045s

OK
[PASS] model suite (T1-T19)
[PASS] pipeline unit suite
MATHNET generated-HTML code/data test suite — MN-BL-02 (Cycle 4)
  html=/home/hatch/workspace/commercial/mathnet/model/generated-prototype-v25.html model=/home/hatch/workspace/commercial/mathnet/model/mathnet-model-v1.json
PASS R0 PROOFS/CONCEPTS/EDGES parse as JSON — proofs=list concepts=list edges=list
PASS R1 theorem count matches the model, MN- IDs match the model — 34 proofs, mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021', 'MN-THM-000022', 'MN-THM-000023', 'MN-THM-000024', 'MN-THM-000025', 'MN-THM-000026', 'MN-THM-000027', 'MN-THM-000028', 'MN-THM-000029', 'MN-THM-000030', 'MN-THM-000031', 'MN-THM-000032', 'MN-THM-000033', 'MN-THM-000034'], model=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021', 'MN-THM-000022', 'MN-THM-000023', 'MN-THM-000024', 'MN-THM-000025', 'MN-THM-000026', 'MN-THM-000027', 'MN-THM-000028', 'MN-THM-000029', 'MN-THM-000030', 'MN-THM-000031', 'MN-THM-000032', 'MN-THM-000033', 'MN-THM-000034']
PASS R2 0 quarantine matches (NQE / Theorem 8.7 / Jensen stability / Theorem 8 / Nonlinear Quantum Extensions / Thm 8.7, regex-scoped) — counts={'\\bNQE\\b': 0, 'Theorem\\s+8\\.7\\b': 0, 'Jensen\\s+stability': 0, 'Theorem\\s+8(?!\\.\\d|\\d)': 0, 'Nonlinear\\s+Quantum\\s+Extensions': 0, '\\bThm\\.?\\s*8\\.7\\b': 0} self_test=True
PASS R3 edges count matches model, all endpoints resolve — 78 edges in page, 78 in model, unresolved=[], field errors=[]
PASS R3b theorem->theorem edge sqrt2 -> pythagoras present — model theorem->theorem edges=33
PASS R4 evidence 5 rows per proof, labels + values match model — 34 proofs x 5 rows, values match model
PASS R5 back-nav + scroll-restoration code present (code-presence only, not a rendering check) — 11 needles present
PASS R6 lean code-block wrapping CSS present (.term pre) (code-presence only) — rule=found
PASS R6b evidence-cell wrapping CSS present (td.note) (code-presence only) — rule=found
PASS R7 footer model counts match the model — footer=('34', '61', '78', '33', '43', '44') expected=(34, 61, 78, 33, 43, 44); 'Data model:' paragraphs=1 (must be 1)
PASS R8 LEVELS visit arrays + POS (parsed) contain all theorem legacy ids — POS ids=['am-gm', 'angle-sum', 'archimedean', 'bezout', 'binomial', 'bolzano-weierstrass', 'cantor', 'cauchy-schwarz', 'completeness', 'crt', 'division-algorithm', 'euclid-lemma', 'euler', 'evt', 'fermat', 'fermat-last-theorem', 'fta', 'geom-sum', 'harmonic', 'ivt', 'mvt', 'pigeonhole', 'poincare-conjecture-3d', 'primes', 'pythagoras', 'rational-root', 'riemann-hypothesis', 'rolle', 'sqrt-p', 'sqrt2', 'squeeze', 'sum', 'well-ordering', 'wilson'] visit ids=['am-gm', 'angle-sum', 'archimedean', 'bezout', 'binomial', 'bolzano-weierstrass', 'cantor', 'cauchy-schwarz', 'completeness', 'crt', 'division-algorithm', 'euclid-lemma', 'euler', 'evt', 'fermat', 'fermat-last-theorem', 'fta', 'geom-sum', 'harmonic', 'ivt', 'mvt', 'pigeonhole', 'poincare-conjecture-3d', 'primes', 'pythagoras', 'rational-root', 'riemann-hypothesis', 'rolle', 'sqrt-p', 'sqrt2', 'squeeze', 'sum', 'well-ordering', 'wilson'] legacy=['am-gm', 'angle-sum', 'archimedean', 'bezout', 'binomial', 'bolzano-weierstrass', 'cantor', 'cauchy-schwarz', 'completeness', 'crt', 'division-algorithm', 'euclid-lemma', 'euler', 'evt', 'fermat', 'fermat-last-theorem', 'fta', 'geom-sum', 'harmonic', 'ivt', 'mvt', 'pigeonhole', 'poincare-conjecture-3d', 'primes', 'pythagoras', 'rational-root', 'riemann-hypothesis', 'rolle', 'sqrt-p', 'sqrt2', 'squeeze', 'sum', 'well-ordering', 'wilson']
PASS R8b no duplicate MN- IDs or proof ids — mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021', 'MN-THM-000022', 'MN-THM-000023', 'MN-THM-000024', 'MN-THM-000025', 'MN-THM-000026', 'MN-THM-000027', 'MN-THM-000028', 'MN-THM-000029', 'MN-THM-000030', 'MN-THM-000031', 'MN-THM-000032', 'MN-THM-000033', 'MN-THM-000034']
PASS R9 footer latest Lean re-run matches latest.json exactly (result + run file + run_finished_utc + sha prefix; banner iff FAIL/ERROR with result + timestamp + wording; FAIL banner only when no proof still claims verified and no formalised proof's dim3 is still present; footer note iff not PASS) — footer shows PASS — run-20261206T222751128831Z.json (2026-12-06T22:27:51.128632+00:00, sha ed19bbec104e…); banner absent with result wording; footer note absent as required for PASS
PASS R10 checkTag matches the model (lean iff formal Lean verification present, else none) — 34 proofs, checkTag derived from dim3
PASS R11 emitted JavaScript parses (node --check on <script> + JSON parse of data blocks) — node --check OK (2 script block(s))
PASS R12 hero + Lean Centre + status-bar copy derived from the model (counts, evidence depth, last verification, manifesto verbatim, avatar once, VerifyClassics examples, axiom audit, run date) — 34 theorems, 34 formalised, 40 formal proofs
PASS R13 desktop graph geometry (LAYOUT glyph boxes + 2-unit margin, zero curve crossings, >=11px titles at 804px, canvas paint order labels last) — counts={'a_outside': 0, 'b_overlap': 0, 'c_core': 0, 'd_edge_label': 0, 'e_edge_overlap': 0, 'f_curve_crossings': 0}
PASS R14 graph + inspector interactivity present (canvas, mirror keyboard list, cones, pin-path, 7 tabs, levels, query box, filters) — 56 fragments + 7 tabs + levels ok
PASS R15 field-filter parity (options derived from the model: set equality, "All areas" first, model == page, both selects agree) — 34 fields, options == model fields ['Number theory', 'Algebra & series', 'Geometry', 'Combinatorics', 'Set theory & logic', 'Analysis']
PASS R16 narrow portrait layout (zero hard geometry violations, >=11px titles at 350px, aspect-fit stage, scroll pass-through) — counts={'a_outside': 0, 'b_overlap': 0, 'c_core': 0, 'd_edge_label': 0, 'e_edge_overlap': 0, 'f_curve_crossings': 0}
PASS R17 Research Lab segregation + honesty (disjoint ids, counts exclude preprints, banner verbatim, per-item chips + statements, quarantine regexes, RL-036 failure stated) — 39 preprints, 6 with Lean bundles, 0 human-refereed
PASS R18 AI/SI Breakthroughs guards (schema, two distinct sources, status enum, sourced numbers, Banzai bubbles verbatim, segregation, no proof language) — 14 breakthroughs, bubbles verbatim, sources linked
PASS R19 six-layer evidence derivations recomputed (layers, strength, depth, gate, status bar) — 34 theorems recomputed, bar matches
PASS R20 Established gate integrity in rendered data — gate counts {'ESTABLISHED': 34, 'UNDER_CHALLENGE': 0, 'NOT_ESTABLISHED': 0}
PASS R21 graph structural contract + cones vs Python BFS — cones + pin rows match BFS
PASS R22 View-in-Lean links pinned + Lean Centre queue — 43 queue rows, all permalinks pinned
PASS R23 query engine catalogue + Node suites + queue embed — catalogue + 6 Node suites pass
PASS R24 light-mode WCAG AA contrast + toggle persistence — all light pairs >= 4.5
PASS R25 Cycle 21 Part A live-test fix bundle — focus/search/refit/hash/evidence/redraw/copy guards pass
PASS R26 Cycle 22 paths/clusters/polish bundle — stepper+clusters+companion pass; synthetic30 f={'desktop': 1, 'narrow': 27}
PASS R27 Cycle 22 live-fix init-order counter/cluster refresh contract — counter/chips/mirror consistent pre+post init, toggles/search/filter refresh, deferred layout ok
PASS R28a knockout blast radius == model BFS + caveat + collapse-all (Cycle 23) — JS blastRadius matches Python BFS for bezout=10, completeness=7, cantor=0, well-ordering=12, c-contra=23, c-div=14, sqrt2=1, fta=3
PASS R28b proof route comparator data + badge honesty (Cycle 23) — routes == model proofs for all theorems (23 multi-route), verified flags re-derived, badge strings + WS-D checker pass
PASS R28c Beginner's Guide Learn: symbol coverage, example occurrence, links, truth bar (Cycle 23) — 84 model symbols covered, 142 theorem links resolve, examples occur, negation intact, exercise arithmetic recomputed
PASS R28d L4 attestation rule: shipped tree cannot self-certify (Cycle 23) — example attestation unconfirmed, L4 present only for 3 community-certified landmark(s) (absent for all other theorems), replay script + break-tests pass
PASS R29 copyright/licence footer + Contribute form + truth bar (Cycle 24 Inc 1) — footer copyright/public-math notice verbatim, Contribute form URL + terms present, zero affirmative 'human checked' claims
PASS R30 community-certification L3/L4 honesty + RH deepening (Cycle 24 Inc 2) — 3 community theorems carry the not-locally-checked boundary; RH L3 verified fragments present; zero affirmative 'human checked' in RH L3

RESULT: ALL CHECKS PASS
[PASS] generated-HTML suite (R0-R30)
latest.json: PASS — run-20261206T222751128831Z.json (2026-12-06T22:27:51.128632+00:00)
MATHNET generated-HTML code/data test suite — MN-BL-02 (Cycle 4)
  html=/home/hatch/workspace/commercial/mathnet/model/generated-prototype-v25.html model=/home/hatch/workspace/commercial/mathnet/model/mathnet-model-v1.json
PASS R0 PROOFS/CONCEPTS/EDGES parse as JSON — proofs=list concepts=list edges=list
PASS R1 theorem count matches the model, MN- IDs match the model — 34 proofs, mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021', 'MN-THM-000022', 'MN-THM-000023', 'MN-THM-000024', 'MN-THM-000025', 'MN-THM-000026', 'MN-THM-000027', 'MN-THM-000028', 'MN-THM-000029', 'MN-THM-000030', 'MN-THM-000031', 'MN-THM-000032', 'MN-THM-000033', 'MN-THM-000034'], model=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021', 'MN-THM-000022', 'MN-THM-000023', 'MN-THM-000024', 'MN-THM-000025', 'MN-THM-000026', 'MN-THM-000027', 'MN-THM-000028', 'MN-THM-000029', 'MN-THM-000030', 'MN-THM-000031', 'MN-THM-000032', 'MN-THM-000033', 'MN-THM-000034']
PASS R2 0 quarantine matches (NQE / Theorem 8.7 / Jensen stability / Theorem 8 / Nonlinear Quantum Extensions / Thm 8.7, regex-scoped) — counts={'\\bNQE\\b': 0, 'Theorem\\s+8\\.7\\b': 0, 'Jensen\\s+stability': 0, 'Theorem\\s+8(?!\\.\\d|\\d)': 0, 'Nonlinear\\s+Quantum\\s+Extensions': 0, '\\bThm\\.?\\s*8\\.7\\b': 0} self_test=True
PASS R3 edges count matches model, all endpoints resolve — 78 edges in page, 78 in model, unresolved=[], field errors=[]
PASS R3b theorem->theorem edge sqrt2 -> pythagoras present — model theorem->theorem edges=33
PASS R4 evidence 5 rows per proof, labels + values match model — 34 proofs x 5 rows, values match model
PASS R5 back-nav + scroll-restoration code present (code-presence only, not a rendering check) — 11 needles present
PASS R6 lean code-block wrapping CSS present (.term pre) (code-presence only) — rule=found
PASS R6b evidence-cell wrapping CSS present (td.note) (code-presence only) — rule=found
PASS R7 footer model counts match the model — footer=('34', '61', '78', '33', '43', '44') expected=(34, 61, 78, 33, 43, 44); 'Data model:' paragraphs=1 (must be 1)
PASS R8 LEVELS visit arrays + POS (parsed) contain all theorem legacy ids — POS ids=['am-gm', 'angle-sum', 'archimedean', 'bezout', 'binomial', 'bolzano-weierstrass', 'cantor', 'cauchy-schwarz', 'completeness', 'crt', 'division-algorithm', 'euclid-lemma', 'euler', 'evt', 'fermat', 'fermat-last-theorem', 'fta', 'geom-sum', 'harmonic', 'ivt', 'mvt', 'pigeonhole', 'poincare-conjecture-3d', 'primes', 'pythagoras', 'rational-root', 'riemann-hypothesis', 'rolle', 'sqrt-p', 'sqrt2', 'squeeze', 'sum', 'well-ordering', 'wilson'] visit ids=['am-gm', 'angle-sum', 'archimedean', 'bezout', 'binomial', 'bolzano-weierstrass', 'cantor', 'cauchy-schwarz', 'completeness', 'crt', 'division-algorithm', 'euclid-lemma', 'euler', 'evt', 'fermat', 'fermat-last-theorem', 'fta', 'geom-sum', 'harmonic', 'ivt', 'mvt', 'pigeonhole', 'poincare-conjecture-3d', 'primes', 'pythagoras', 'rational-root', 'riemann-hypothesis', 'rolle', 'sqrt-p', 'sqrt2', 'squeeze', 'sum', 'well-ordering', 'wilson'] legacy=['am-gm', 'angle-sum', 'archimedean', 'bezout', 'binomial', 'bolzano-weierstrass', 'cantor', 'cauchy-schwarz', 'completeness', 'crt', 'division-algorithm', 'euclid-lemma', 'euler', 'evt', 'fermat', 'fermat-last-theorem', 'fta', 'geom-sum', 'harmonic', 'ivt', 'mvt', 'pigeonhole', 'poincare-conjecture-3d', 'primes', 'pythagoras', 'rational-root', 'riemann-hypothesis', 'rolle', 'sqrt-p', 'sqrt2', 'squeeze', 'sum', 'well-ordering', 'wilson']
PASS R8b no duplicate MN- IDs or proof ids — mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021', 'MN-THM-000022', 'MN-THM-000023', 'MN-THM-000024', 'MN-THM-000025', 'MN-THM-000026', 'MN-THM-000027', 'MN-THM-000028', 'MN-THM-000029', 'MN-THM-000030', 'MN-THM-000031', 'MN-THM-000032', 'MN-THM-000033', 'MN-THM-000034']
PASS R9 footer latest Lean re-run matches latest.json exactly (result + run file + run_finished_utc + sha prefix; banner iff FAIL/ERROR with result + timestamp + wording; FAIL banner only when no proof still claims verified and no formalised proof's dim3 is still present; footer note iff not PASS) — footer shows PASS — run-20261206T222751128831Z.json (2026-12-06T22:27:51.128632+00:00, sha ed19bbec104e…); banner absent with result wording; footer note absent as required for PASS
PASS R10 checkTag matches the model (lean iff formal Lean verification present, else none) — 34 proofs, checkTag derived from dim3
PASS R11 emitted JavaScript parses (node --check on <script> + JSON parse of data blocks) — node --check OK (2 script block(s))
PASS R12 hero + Lean Centre + status-bar copy derived from the model (counts, evidence depth, last verification, manifesto verbatim, avatar once, VerifyClassics examples, axiom audit, run date) — 34 theorems, 34 formalised, 40 formal proofs
PASS R13 desktop graph geometry (LAYOUT glyph boxes + 2-unit margin, zero curve crossings, >=11px titles at 804px, canvas paint order labels last) — counts={'a_outside': 0, 'b_overlap': 0, 'c_core': 0, 'd_edge_label': 0, 'e_edge_overlap': 0, 'f_curve_crossings': 0}
PASS R14 graph + inspector interactivity present (canvas, mirror keyboard list, cones, pin-path, 7 tabs, levels, query box, filters) — 56 fragments + 7 tabs + levels ok
PASS R15 field-filter parity (options derived from the model: set equality, "All areas" first, model == page, both selects agree) — 34 fields, options == model fields ['Number theory', 'Algebra & series', 'Geometry', 'Combinatorics', 'Set theory & logic', 'Analysis']
PASS R16 narrow portrait layout (zero hard geometry violations, >=11px titles at 350px, aspect-fit stage, scroll pass-through) — counts={'a_outside': 0, 'b_overlap': 0, 'c_core': 0, 'd_edge_label': 0, 'e_edge_overlap': 0, 'f_curve_crossings': 0}
PASS R17 Research Lab segregation + honesty (disjoint ids, counts exclude preprints, banner verbatim, per-item chips + statements, quarantine regexes, RL-036 failure stated) — 39 preprints, 6 with Lean bundles, 0 human-refereed
PASS R18 AI/SI Breakthroughs guards (schema, two distinct sources, status enum, sourced numbers, Banzai bubbles verbatim, segregation, no proof language) — 14 breakthroughs, bubbles verbatim, sources linked
PASS R19 six-layer evidence derivations recomputed (layers, strength, depth, gate, status bar) — 34 theorems recomputed, bar matches
PASS R20 Established gate integrity in rendered data — gate counts {'ESTABLISHED': 34, 'UNDER_CHALLENGE': 0, 'NOT_ESTABLISHED': 0}
PASS R21 graph structural contract + cones vs Python BFS — cones + pin rows match BFS
PASS R22 View-in-Lean links pinned + Lean Centre queue — 43 queue rows, all permalinks pinned
PASS R23 query engine catalogue + Node suites + queue embed — catalogue + 6 Node suites pass
PASS R24 light-mode WCAG AA contrast + toggle persistence — all light pairs >= 4.5
PASS R25 Cycle 21 Part A live-test fix bundle — focus/search/refit/hash/evidence/redraw/copy guards pass
PASS R26 Cycle 22 paths/clusters/polish bundle — stepper+clusters+companion pass; synthetic30 f={'desktop': 1, 'narrow': 27}
PASS R27 Cycle 22 live-fix init-order counter/cluster refresh contract — counter/chips/mirror consistent pre+post init, toggles/search/filter refresh, deferred layout ok
PASS R28a knockout blast radius == model BFS + caveat + collapse-all (Cycle 23) — JS blastRadius matches Python BFS for bezout=10, completeness=7, cantor=0, well-ordering=12, c-contra=23, c-div=14, sqrt2=1, fta=3
PASS R28b proof route comparator data + badge honesty (Cycle 23) — routes == model proofs for all theorems (23 multi-route), verified flags re-derived, badge strings + WS-D checker pass
PASS R28c Beginner's Guide Learn: symbol coverage, example occurrence, links, truth bar (Cycle 23) — 84 model symbols covered, 142 theorem links resolve, examples occur, negation intact, exercise arithmetic recomputed
PASS R28d L4 attestation rule: shipped tree cannot self-certify (Cycle 23) — example attestation unconfirmed, L4 present only for 3 community-certified landmark(s) (absent for all other theorems), replay script + break-tests pass
PASS R29 copyright/licence footer + Contribute form + truth bar (Cycle 24 Inc 1) — footer copyright/public-math notice verbatim, Contribute form URL + terms present, zero affirmative 'human checked' claims
PASS R30 community-certification L3/L4 honesty + RH deepening (Cycle 24 Inc 2) — 3 community theorems carry the not-locally-checked boundary; RH L3 verified fragments present; zero affirmative 'human checked' in RH L3

RESULT: ALL CHECKS PASS
RESULT: FRESH — generated-prototype-v25.html matches the model and latest.json.
[PASS] committed HTML freshness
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
    author: Bernhard Riemann (MN-CON-000029) posed the hypothesis in 1859 (Ueber die Anzahl der Primzahlen unter einer gegebenen Grösse). It was proved in November 2026 by Levent Alpöge (MN-CON-000028, Anthropic), working with Claude (MN-AGT-000002): Alpöge's Remark (20 Nov 2026) states 'I believe I have, working with Claude, discovered a proof of the Riemann Hypothesis' and 'Claude and I have also formalized the arguments without assumptions', with Claude suggesting the theta-lift chain length √X and carrying toy-setting insights to full arguments in tens of cases, under Alpöge's guidance. The Lean FRO and Mathlib Initiative certified the statement and proof on 21 Nov 2026; Andrew Sutherland (MN-CON-000031, MIT) independently verified the original proof and, on 25–26 Nov 2026, the shorter readable (~300,000 lines) and compact (~76,000 lines) editions by Luke Sernau (MN-CON-000030) with Anthropic colleagues and Claude. No complete human-readable proof exists yet (as of 3 Dec 2026); the Clay Mathematics Institute's prize process is separate and undecided.  |  date: 20 Nov 2026
    proofs: MN-PRF-000059 (main)
MN-THM-000033  Fermat's Last Theorem  [PROVED]  level 4  number theory
    author: Proposed by Pierre de Fermat c.1637. Proved by Andrew Wiles with Richard Taylor (announced 1993; gap found; completed and published 1995, Annals of Mathematics 141(3)). Formalised in Lean by Anthropic's Claude agents (released 4 Sept 2026), following the Darmon–Diamond–Taylor exposition; independently compiled and verified by Kevin Buzzard (Imperial College London).  |  date: 1995
    proofs: MN-PRF-000060 (main)
MN-THM-000034  Poincaré Conjecture (Three-Dimensional)  [PROVED]  level 4  geometry
    author: Proposed by Henri Poincaré (1904). Proved by Grigori Perelman (2002–03), completing Richard Hamilton's Ricci-flow programme; Clay Millennium Prize awarded 2010 (declined). Formalised in Lean twice independently in autumn 2026: Qin–Liao–Khaitan–Chow (27 Sept 2026) and FrenzyMath (6 Oct 2026, Morgan–Tian route); independently rebuilt and kernel-replayed by Deep Bhattacharjee (10 Oct 2026).  |  date: 2003
    proofs: MN-PRF-000061 (main)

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

Totals: 34 theorems, 78 edges, 33 theorem→theorem edge(s)
QUERY OK: complete correct list for all 34 theorems and all 78 edges.
[PASS] model query
chain (Cycle 20 (11 collections)): OK — 427 entries verify
anchor: OK — tip=3fa4ad582726 model tip=3fa4ad582726 cumulative=c3b666388807 model cumulative=c3b666388807 tombstones=3f7472b17ed6 env=c95f92f022a6 tombstone_count=1
[PASS] chain verify-only
base=HEAD~1 model_changed=True anchor_changed=True chain_length=422->427
RESULT: ANCHOR HISTORY OK — anchor pins the HEAD model, continuity holds, no count decreased
[PASS] anchor history
PRE-FLIGHT OK: all 7 checks passed.
```

## Appendix A. Staging script (cycle24-work/stage_inc2.py, in full)
```python
#!/usr/bin/env python3
"""Cycle 24 Increment 2 staging: RH deepening model edits.

Stages from the Cycle 23 base model (chain 422). Content edits only;
model/regenerate_chain.py performs the single regeneration afterwards.
Edits:
  - 2 contributors (Lowell Schoenfeld; kimihiro64)
  - 3 sources (Schoenfeld 1976; Robin1984; schoenfeld-rh-lean)
  - RH theorem: status_sources += 3, note extended; Level 1 steps 2-3
    precision edits (exact attribution of the Nov 2026 machine checks)
  - FML-000041 certification: arithmetic_consequences + 2 source URLs
Every added claim was verified against primary sources on 7 Dec 2026
(Sutherland grh/shortgrh pages, Lean FRO/Mathlib joint statement,
Robin1984 + schoenfeld-rh-lean repos opened live, Schoenfeld 1976
bibliographic record, sigma arithmetic recomputed).
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
MODEL = HERE.parent / "model" / "mathnet-model-v1.json"
m = json.loads(MODEL.read_text(encoding="utf-8"))

DATE = "2026-12-07"
REASON = ("Cycle 24 Increment 2: RH deepening — arithmetic-"
          "consequence sources (Schoenfeld 1976; Robin1984 and "
          "schoenfeld-rh-lean compositions in the Nov 2026 "
          "verification record).")


def v1():
    return [{"version": 1, "date": DATE, "by": "MN-AGT-000001",
             "reason": REASON, "changes": "Created."}]


# --- contributors -------------------------------------------------
con_ids = {c["id"] for c in m["contributors"]}
assert "MN-CON-000045" not in con_ids and "MN-CON-000046" not in con_ids
m["contributors"].append({
    "id": "MN-CON-000045",
    "name": "Lowell Schoenfeld",
    "role": ["author"],
    "affiliation": ("Analytic number theory (1920-2002); explicit "
                    "prime-counting bounds under the Riemann "
                    "hypothesis (1976)"),
    "source_url": "https://doi.org/10.2307/2005976",
    "revision_history": v1(),
})
m["contributors"].append({
    "id": "MN-CON-000046",
    "name": "kimihiro64",
    "role": ["formaliser"],
    "affiliation": ("Author of the Robin1984 Lean formalisation "
                    "(GitHub handle kimihiro64; real name not "
                    "stated in the repository)"),
    "source_url": "https://github.com/kimihiro64/Robin1984",
    "revision_history": v1(),
})

# --- sources ------------------------------------------------------
src_ids = {s["id"] for s in m["sources"]}
for n in (99, 100, 101):
    assert f"MN-SRC-000{n}" not in src_ids

m["sources"].append({
    "id": "MN-SRC-000099",
    "type": "paper",
    "title": ("Schoenfeld — Sharper bounds for the Chebyshev "
              "functions theta(x) and psi(x). II"),
    "authors": ["MN-CON-000045"],
    "publication_reference": ("L. Schoenfeld, 'Sharper bounds for "
                              "the Chebyshev functions theta(x) and "
                              "psi(x). II', Mathematics of "
                              "Computation 30 (1976), 337-360; "
                              "doi:10.2307/2005976. Theorem 10: under "
                              "RH, |psi(x) - x| < sqrt(x) log^2 x / "
                              "(8 pi) for x >= 73.2; Corollary 1: "
                              "under RH, |pi(x) - li(x)| < sqrt(x) "
                              "log x / (8 pi) for x >= 2657."),
    "source_url": "https://doi.org/10.2307/2005976",
    "date": "1976",
    "peer_reviewed": "yes",
    "source_party": "Lowell Schoenfeld (Mathematics of Computation)",
    "verified_live": ("2026-12-07 (bibliographic record + both "
                      "bounds confirmed via the schoenfeld-rh-lean "
                      "README citation of Theorem 10 (6.2), "
                      "Sutherland's shortgrh page, and the "
                      "Ramanujan Journal citation of Corollary 1)"),
    "supports_theorems": ["MN-THM-000032"],
    "source_type": "peer_reviewed_journal",
    "revision_history": v1(),
    "note": ("Classical conditional bounds: Schoenfeld proved RH "
             "implies both bounds; with RH proved (Nov 2026) they "
             "hold unconditionally. The psi-form equivalence and "
             "bound were Lean-checked in Nov 2026 "
             "(MN-SRC-000101 + MN-SRC-000083); the pi-form was "
             "not separately Lean-checked in that record."),
})
m["sources"].append({
    "id": "MN-SRC-000100",
    "type": "other",
    "title": ("Robin1984 — Lean formalisation of Robin's and "
              "Lagarias's RH equivalences (kimihiro64)"),
    "authors": ["MN-CON-000046"],
    "publication_reference": ("kimihiro64, 'Robin1984', "
                              "github.com/kimihiro64/Robin1984 "
                              "(Apache-2.0) — Lean 4 formalisation "
                              "of Robin's 1984 equivalence (RH iff "
                              "sigma(n) < e^gamma n log log n for "
                              "n > 5040), Lagarias's criterion, and "
                              "corrected ideal-Robin criteria. "
                              "Commit 5ce18bf3 (23 Nov 2026) is the "
                              "version Sutherland composed with "
                              "Alpoge's proof."),
    "source_url": "https://github.com/kimihiro64/Robin1984",
    "date": "2026-11-23",
    "peer_reviewed": "no",
    "source_party": "kimihiro64 (Robin1984 formalisation)",
    "verified_live": ("2026-12-07 (repository opened live: "
                      "headline equivalences Robin + Lagarias "
                      "confirmed in README; Sutherland's grh page "
                      "records the composition checks at commit "
                      "5ce18bf3 — builds, con-leche/con-ron "
                      "--compare, Comparator, standard axioms "
                      "only)"),
    "supports_theorems": ["MN-THM-000032"],
    "source_type": "repo",
    "revision_history": v1(),
    "note": ("Independent formalisation of the equivalences (not "
             "of RH itself). Composed with riemannHypothesis it "
             "yields robin_inequality and lagarias_inequality "
             "with no mention of zeta zeros — a zeta-free "
             "cross-check of the formal statement. The "
             "repository has since advanced past 5ce18bf3; the "
             "recorded checks concern that commit."),
})
m["sources"].append({
    "id": "MN-SRC-000101",
    "type": "other",
    "title": ("schoenfeld-rh-lean — Lean equivalence of RH with "
              "Schoenfeld's psi bound (Sutherland)"),
    "authors": ["MN-CON-000031"],
    "publication_reference": ("Andrew V. Sutherland, "
                              "'schoenfeld-rh-lean', "
                              "github.com/AndrewVSutherland/"
                              "schoenfeld-rh-lean @0e52d7b1 "
                              "(26 Nov 2026, Apache-2.0) — proves "
                              "schoenfeld_strict_bound_iff_"
                              "riemannHypothesis: (forall x >= 73.2, "
                              "|psi(x) - x| < sqrt(x) log^2 x / "
                              "(8 pi)) iff RiemannHypothesis "
                              "(Mathlib's statement). Proves the "
                              "equivalence only — neither RH nor "
                              "the bound alone."),
    "source_url": "https://github.com/AndrewVSutherland/schoenfeld-rh-lean",
    "date": "2026-11-26",
    "peer_reviewed": "no",
    "source_party": "Andrew Sutherland (schoenfeld-rh-lean)",
    "verified_live": ("2026-12-07 (repository opened live at "
                      "commit 0e52d7b1: Challenge.lean statement, "
                      "Theorem 10 (6.2) citation, standard axioms "
                      "only; Sutherland's shortgrh page records "
                      "lake comparator --paranoid PASS for the "
                      "equivalence and for the bound derived from "
                      "Sernau's compact edition)"),
    "supports_theorems": ["MN-THM-000032"],
    "source_type": "repo",
    "revision_history": v1(),
    "note": ("Written by AI agents at Sutherland's request; the "
             "repository states none of the Lean code has been "
             "reviewed line by line by a human — machine-checked "
             "only, like the RH proof itself. Vendors "
             "PrimeNumberTheoremAnd modules (Apache-2.0)."),
})

# --- RH theorem ---------------------------------------------------
t = [x for x in m["theorems"] if x["id"] == "MN-THM-000032"][0]
for sid in ("MN-SRC-000099", "MN-SRC-000100", "MN-SRC-000101"):
    assert sid not in t["status_sources"]
    t["status_sources"].append(sid)
t["status_sources_note"] += (
    " Arithmetic consequences cross-check the statement from "
    "outside the zeta definition: composing the proved "
    "riemannHypothesis with the independent Robin1984 "
    "formalisation (MN-SRC-000100) yields robin_inequality and "
    "lagarias_inequality, and Schoenfeld's psi bound "
    "(MN-SRC-000099) was Lean-checked as an equivalence "
    "(MN-SRC-000101) and derived from Sernau's compact edition "
    "in Nov 2026 (MN-SRC-000083).")

lv1 = t["levels"]["1"]["steps"]
assert lv1[1]["title"] == "The prime-counting face"
lv1[1]["body"] = (
    "RH is equivalent to square-root control of "
    "ψ(x) = Σ_{n≤x} Λ(n) (Λ weights prime powers by log p): "
    "Schoenfeld's explicit form (1976, Theorem 10) is "
    "|ψ(x) − x| < √x·log²x/(8π) for all x ≥ 73.2. In Nov 2026 "
    "the equivalence was proved in Lean "
    "(schoenfeld_strict_bound_iff_riemannHypothesis) and the "
    "bound itself derived from the compact edition of the RH "
    "proof — both accepted by lake comparator --paranoid "
    "(standard axioms only). Schoenfeld also proved the "
    "prime-counting form |π(x) − li(x)| < √x·log x/(8π) for "
    "x ≥ 2657 under RH; that form was not separately "
    "Lean-checked in the Nov 2026 record.")
assert lv1[2]["title"] == "Robin's inequality: a checkable face"
lv1[2]["body"] += (
    " In Nov 2026 robin_inequality was also derived in Lean: "
    "the proved riemannHypothesis composed with the "
    "independent Robin1984 formalisation of Robin's "
    "equivalence, checked with standard axioms only.")

# --- FML-000041 certification ------------------------------------
f = [x for x in m["formal_proofs"] if x["id"] == "MN-FML-000041"][0]
cert = f["certification"]
cert["arithmetic_consequences"] = [
    ("robin_inequality (forall n > 5040, sigma(n) < "
     "e^gamma n log log n) and lagarias_inequality "
     "(forall n >= 1, sigma(n) <= H_n + e^{H_n} log H_n): "
     "derived by composing riemannHypothesis with the "
     "independent Robin1984 formalisation (commit 5ce18bf3); "
     "statements mention no zeta or L-function zeros; "
     "con-leche/con-ron --compare and nanoda accept; standard "
     "axioms only (Sutherland grh page, 24 Nov 2026). The "
     "composition still relies on Mathlib's arithmetic "
     "definitions (sigma, eulerMascheroniConstant, exp, log)."),
    ("cyclotomic_corrected_ideal_robin: derived from "
     "LFunction_eq_zero_re (GRH for Dirichlet L-functions) "
     "through Robin1984's dirichletGRH_iff_"
     "cyclotomicCorrectedIdealRobin (Sutherland grh page)."),
    ("schoenfeld_strict_bound (forall x >= 73.2, "
     "|psi(x) - x| < sqrt(x) log^2 x / (8 pi)): equivalence "
     "schoenfeld_strict_bound_iff_riemannHypothesis proved "
     "in schoenfeld-rh-lean (@0e52d7b1); bound derived from "
     "Sernau's compact edition; lake comparator --paranoid "
     "PASS for both (Sutherland shortgrh page, 26 Nov 2026)."),
]
for u in ("https://github.com/kimihiro64/Robin1984",
          "https://github.com/AndrewVSutherland/schoenfeld-rh-lean"):
    assert u not in cert["source_urls"]
    cert["source_urls"].append(u)

MODEL.write_text(json.dumps(m, indent=1, ensure_ascii=False) + "\n",
                 encoding="utf-8")
print("staged: +2 contributors, +3 sources, RH status_sources "
      f"now {len(t['status_sources'])}, FML cert consequences "
      f"{len(cert['arithmetic_consequences'])}")
```

## Appendix B. Regeneration record
```
staged: +2 contributors, +3 sources, RH status_sources now 10, FML cert consequences 3
record diff vs previous model: changed=['MN-FML-000041', 'MN-THM-000032'] added=['MN-CON-000045', 'MN-CON-000046', 'MN-SRC-000099', 'MN-SRC-000100', 'MN-SRC-000101'] removed=[]
  MN-THM-000032: revision_history v2 appended (fields: levels, status_sources, status_sources_note)
  MN-FML-000041: revision_history v2 appended (fields: certification)
revision_history v1 added to 0 record(s): []
chain: 422 -> 427 entries; tip 3fa4ad582726 -> 3fa4ad582726; cumulative 84ce0d1677aa -> c3b666388807
anchor written: model_sha256=2f033f319862… chain_length=427
chain verify after regeneration: OK — 427 entries verify
```

--- END OF PACK ---
