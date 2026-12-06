# MATHNET Cycle 16 Evidence Pack
Cycle 16 (Muse implementation of Gemini's Cycle 16 verdict — all PASS, no fixes required — + Wave 1 expansion: Fermat's Little Theorem admitted as theorem #8; the three live-page fixes found on the deployed v15 page; Jake's interactivity ask). 6 Dec 2026 ~01:53am – ~02:30am GMT, PLUS a pre-upload fix ~02:43–02:50am per Gemini's Cycle 17 verdict (dedup MN-CON-000009 → MN-CON-000003; contributors 9 → 8, chain 92 → 103, test_model 313 PASS). This pack is the FIXED state — the state to be uploaded.
Repo head at start: `650e475` (verified live, full SHA `650e4753e0c5aa61f95ac83467d35d4fd8b97e29`). CI run #17 GREEN on `650e475`. Live artifact is v15 (deployed 6 Dec 2026 ~01:57am on Jake's approval) — v16 is on disk only, NOT deployed. **NOTHING was pushed in this cycle** (Jake's no-upload-before-verification rule, 6 Dec 2026 ~01:25am): no GitHub push, no workflow push, no upload of any kind. There is NO CI run for Cycle 16 yet — do not claim CI passes.
Completeness rule (same as Cycles 10, 12, 13, 14 and 15): every file CHANGED in Cycle 16 appears below IN FULL — no SHA-only substitutes for changed files. Files UNCHANGED in Cycle 16 are listed with their SHA-256 and the earlier pack part that holds them in full (byte-identical, verified by SHA below). The generated prototype HTML is not pasted (it is reproducible from the model + the template by build_prototype.py); its SHA-256 and size are given. Suite outputs are verbatim and fresh at pack time. Break scripts are in full.
Tail check: this pack ends with the line `--- END OF PACK ---`. (The Cycle 10 pack had its final closing bracket of PART 18 clipped; the Cycle 13 pack's PART 20 final line clipped in Gemini's READ, not in the file — the on-disk file was verified complete. This pack's tail was verified complete after assembly — see the assembly script's checks. PART 20 is kept short on purpose.)
## PART 1 — Model (mathnet-model-v1.json) — CHANGED, in full
Fermat's Little Theorem admitted as MN-THM-000008 (Wave 1, fourth theorem); MN-VRF-000010 minted. Graph re-spaced (live-page fix #3): theorem rows 170/300/430, c-div (450,55), c-contra (650,55). Chain 92 -> 103 entries; cumulative 1030610da35e -> 18f05a21e96c. (104 / a706c9ca36af at build time; pre-upload fix per Gemini Cycle 17 verdict deduplicated MN-CON-000009 → MN-CON-000003 and re-chained once from the Cycle 15 base — contributors 9 -> 8.)
- SHA-256: `3249ed3d180e817dcb792bc57461c42da66a12b1cb04e98dd2662d706db20976`
- Size: 231662 bytes.
## PART 1 (continued) — model/mathnet-model-v1.json in full

```json
{
 "model": "MATHNET relational data model",
 "model_version": 1,
 "model_id": "mathnet-model-v1",
 "created": "2026-12-05",
 "created_by": "Muse (Banzai) — MATHNET Step 1, Gemini Brief 002 top-ranked next step",
 "spec": "workspace/commercial/mathnet/02-technical-specification.md (FROZEN 5 Dec 2026, §3.1–§3.2). This file is the single source of truth for the prototype's collection data. The prototype HTML is generated from this model by build_prototype.py; do not hand-edit the prototype data after this.",
 "scope_note": "Proven, checkable world proofs only. Eight classical theorems. NQE Theorem 8.7 is NOT in this model (pulled out by Jake, 5 Dec 2026, awaiting human review). No conjecture, open problem or unproven claim is content here.",
 "environment": {
  "lean_toolchain": "4.36.0",
  "lake": "5.0.0",
  "mathlib_version": "v4.36.0",
  "mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
  "verify_file": "lean-test/leantest/Leantest/VerifyClassics.lean",
  "verify_file_sha256": "faa1d8386c586427c9b9666b87f60744d43327e5fc4e3804783da64d676f0605",
  "test_file_sha256": "6aba60dad63505614c2eb0abfdb2f24d1fb4f2edda94a11206a6536cb3c71e9a",
  "verification_boundary": "Type-checked locally against Mathlib v4.36.0 (fc4f59e) pre-built .olean cache with exit 0 and standard axiom closure (propext, Classical.choice, Quot.sound); upstream proofs not recompiled from source.",
  "test_file": "lean-test/Test.lean"
 },
 "sources": [
  {
   "id": "MN-SRC-000001",
   "type": "book",
   "title": "Euclid, Elements, Book IX, Proposition 20",
   "authors": [
    "MN-CON-000001"
   ],
   "publication_reference": "Euclid, Elements, Book IX, Proposition 20 (Heath translation, ed. D. E. Joyce, Clark University)",
   "source_url": "http://aleph0.clarku.edu/~djoyce/java/elements/bookIX/propIX20.html",
   "second_url": "https://www.perseus.tufts.edu/hopper/text?doc=Perseus:text:1999.01.0086:book=9:type=Prop:number=20",
   "date": "c. 300 BCE",
   "peer_reviewed": "no",
   "source_party": "Euclid / Heath-Joyce edition",
   "verified_live": "2026-12-05 (search result: Clark page text confirms Prop 20 wording)",
   "supports_theorems": [
    "MN-THM-000001"
   ],
   "source_type": "critical_edition",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "MN-SRC-000002",
   "type": "book",
   "title": "Euclid, Elements, Book I, Proposition 47",
   "authors": [
    "MN-CON-000001"
   ],
   "publication_reference": "Euclid, Elements, Book I, Proposition 47 (Heath translation, ed. D. E. Joyce)",
   "source_url": "http://aleph0.clarku.edu/~djoyce/elements/bookI/propI47.html",
   "date": "c. 300 BCE",
   "peer_reviewed": "no",
   "source_party": "Euclid / Heath-Joyce edition",
   "verified_live": "2026-12-05 (fetched live, Cycle 4: I.47 statement verified verbatim — \"In right-angled triangles the square on the side opposite the right angle equals the sum of the squares on the sides containing the right angle.\"; Joyce Guide: I.47 \"is often called the Pythagorean theorem, called so by Proclus and others centuries after Pythagoras\"; per Proclus the specific proof in the Elements is Euclid's own)",
   "supports_theorems": [
    "MN-THM-000004"
   ],
   "source_type": "critical_edition",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "MN-SRC-000003",
   "type": "book",
   "title": "Euclid, Elements, Book I, Proposition 48 (converse)",
   "authors": [
    "MN-CON-000001"
   ],
   "publication_reference": "Euclid, Elements, Book I, Proposition 48 (Heath translation, ed. D. E. Joyce)",
   "source_url": "http://aleph0.clarku.edu/~djoyce/elements/bookI/propI48.html",
   "date": "c. 300 BCE",
   "peer_reviewed": "no",
   "source_party": "Euclid / Heath-Joyce edition",
   "verified_live": "2026-12-05 (fetched live, Cycle 4: I.48 statement verified verbatim — \"If in a triangle the square on one of the sides equals the sum of the squares on the remaining two sides of the triangle, then the angle contained by the remaining two sides of the triangle is right.\")",
   "supports_theorems": [
    "MN-THM-000004"
   ],
   "source_type": "critical_edition",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "MN-SRC-000004",
   "type": "book",
   "title": "Aristotle, Prior Analytics, Book I, chapter 23 (41a26-27)",
   "authors": [
    "MN-CON-000002"
   ],
   "publication_reference": "Aristotle, Prior Analytics I.23, 41a26-27; quoted in Ivor Thomas, Selections Illustrating the History of Greek Mathematics, Loeb Classical Library 335, p. 110",
   "source_url": "http://fmwww.bc.edu/gross/MT007/NumSqrt2.html",
   "second_url": "http://classics.mit.edu/Aristotle/prior.1.i.html",
   "date": "c. 350 BCE",
   "peer_reviewed": "no",
   "source_party": "Aristotle / Loeb-Thomas edition",
   "verified_live": "2026-12-05 (search result: Boston College page quotes the passage and notes the proof interpolated as Euclid X.117). Cycle 4: the Jenkinson translation of I.23 was fetched live separately — see MN-SRC-000015.",
   "supports_theorems": [
    "MN-THM-000002"
   ],
   "source_type": "critical_edition",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "MN-SRC-000005",
   "type": "book",
   "title": "Euclid, Elements, Book X, Appendix 27 (formerly Proposition 117) — later interpolation",
   "authors": [
    "unknown"
   ],
   "publication_reference": "Euclid, Elements, Book X, Appendix 27 in Heiberg's edition (formerly numbered X.117); widely agreed since Heiberg's 19th-century edition to be a later interpolation, not Euclid's original text. Recorded as SECONDARY-SOURCE-ONLY (Cycle 4): secondary literature (Sangalli, Pythagoras' Revenge, 2009; arXiv:2501.08708) reports Heiberg relegated it to Appendix 27, but Heath Vol. 3 was NOT read verbatim, and a live fetch of Joyce's Book X contents page (5 Dec 2026) could not confirm that Book X ends at Prop. X.115 — so the Appendix 27 claim rests on secondary sources, not on a primary source read live.",
   "source_url": "http://fmwww.bc.edu/gross/MT007/NumSqrt2.html",
   "date": "unknown (interpolation; date unknown)",
   "peer_reviewed": "no",
   "source_party": "Euclidean tradition / Heiberg edition",
   "verified_live": "2026-12-05 (secondary-source-only, Cycle 4: Boston College page states the interpolation note; Sangalli 2009 / arXiv:2501.08708 report Heiberg's Appendix 27 relegation; Heath Vol. 3 NOT read verbatim; Joyce Book X contents fetch inconclusive on X.115 — see cycle-04-log.md)",
   "supports_theorems": [
    "MN-THM-000002"
   ],
   "source_type": "critical_edition",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "MN-SRC-000006",
   "type": "journal_article",
   "title": "Euler, Variae observationes circa series infinitas (various observations about infinite series)",
   "authors": [
    "MN-CON-000003"
   ],
   "publication_reference": "Leonhard Euler, Variae observationes circa series infinitas, Commentarii Academiae Scientiarum Petropolitanae 9 (1744), 160-188; presented to the St. Petersburg Academy 25 April 1737",
   "source_url": "https://content.ems.press/assets/public/full-texts/serials/em/70/1/12902/online/10.4171-em-268.pdf",
   "doi": "10.4171/EM/268",
   "doi_note": "DOI is for Pollack (2015), 'Euler and the partial sums of the prime harmonic series', Elemente der Mathematik 70 (2015), 13-20, which discusses and reconstructs Euler's 1737 proof — not for Euler's original paper itself, which has no DOI. The original paper is cited by journal, volume and pages.",
   "date": "1737 (presented); 1744 (published)",
   "peer_reviewed": "unknown",
   "source_party": "Euler / St. Petersburg Academy",
   "verified_live": "2026-12-05 (search result: EMS page confirms date, title and Theorem 19, divergence of the sum of reciprocals of the primes)",
   "supports_theorems": [
    "MN-THM-000001"
   ],
   "source_type": "other",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "MN-SRC-000007",
   "type": "journal_article",
   "title": "Fürstenberg, On the infinitude of primes",
   "authors": [
    "MN-CON-000004"
   ],
   "publication_reference": "Hillel (Harry) Fürstenberg, 'On the infinitude of primes', American Mathematical Monthly 62 (1955), 353",
   "source_url": "https://www.math.auckland.ac.nz/~gauld/750-05/inftlymanyprimes.pdf",
   "date": "1955",
   "peer_reviewed": "yes",
   "source_party": "Fürstenberg / American Mathematical Monthly",
   "verified_live": "2026-12-05 (search result: Auckland PDF reproduces the paper in full, p. 353)",
   "supports_theorems": [
    "MN-THM-000001"
   ],
   "source_type": "peer_reviewed_journal",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "MN-SRC-000008",
   "type": "other",
   "title": "Mathlib v4.36.0 (Lean 4 formal mathematics library), pinned revision",
   "authors": [
    "unknown"
   ],
   "publication_reference": "Mathlib v4.36.0, commit fc4f59e577feb1a4956671bc04ac18aaaf8cd842; declarations verified live by grep against .lake/packages/mathlib/ at that revision, 5 Dec 2026 (audit §6.6, §18.8)",
   "source_url": "https://github.com/leanprover-community/mathlib4",
   "date": "2026",
   "peer_reviewed": "no",
   "source_party": "Mathlib community",
   "verified_live": "2026-12-05 (local grep at pinned rev; public per-file doc URLs not yet verified live — see model README gap note)",
   "note": "Formal source, not literature. Used as the second independent source for every theorem's PROVED status (independent formal check by a different party from the original authors) and as the evidence for dimension 3.",
   "supports_theorems": [
    "MN-THM-000001",
    "MN-THM-000002",
    "MN-THM-000003",
    "MN-THM-000004",
    "MN-THM-000005",
    "MN-THM-000006",
    "MN-THM-000007",
    "MN-THM-000008"
   ],
   "source_type": "repo",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    },
    {
     "version": 2,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 13: admit FTA (MN-THM-000005) as theorem #5 and mint MN-VRF-000007 from the pipeline PASS run run-20261206T003638496123Z.json (23 checks, 0 failures) — closes the unmodelled unique-factorisation dependency of MN-PRF-000006 (theorem-to-theorem edge sqrt2 -> fta). Single regeneration: the two-phase staging is folded into one anchored step so the anchor's prev_* fields pin the Cycle 12 base.",
     "changes": "Changed field(s): supports_theorems"
    },
    {
     "version": 3,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 14: admit Euclid's Lemma (MN-THM-000006) as theorem #6 + FTA data fixes per Gemini Cycle 14 verdict (a)1-(a)2 (VRF-000007 duration 13.3->18.1; THM-000005 dependents []->[MN-THM-000002]) + T13f prerequisites/dependents symmetry check",
     "changes": "Changed field(s): supports_theorems"
    },
    {
     "version": 4,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 15: Gemini Cycle 15 verdict fixes (VRF-000008 log 23->24 checks) + Bézout's Identity admitted as theorem #7 (MN-THM-000007) with MN-VRF-000009 minted from pipeline PASS run run-20261206T013649514264Z.json",
     "changes": "Changed field(s): supports_theorems"
    },
    {
     "version": 5,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 16: Fermat's Little Theorem admitted as theorem #8 (MN-THM-000008) with MN-VRF-000010 minted from pipeline PASS run run-20261206T021246938187Z.json; pre-upload fix per Gemini Cycle 17 verdict: duplicate Euler contributor record deduplicated - Leonhard Euler reuses the existing contributor record",
     "changes": "Changed field(s): supports_theorems"
    }
   ]
  },
  {
   "id": "MN-SRC-000009",
   "type": "lecture_notes",
   "title": "The Sum of the First n Positive Integers (University of Texas at Austin course text)",
   "authors": [
    "unknown"
   ],
   "publication_reference": "University of Texas at Austin, 'The Sum of the First n Positive Integers', Frege course text, section 8.8.3 — pairing argument and induction treatment of 1 + ... + n = n(n+1)/2",
   "source_url": "https://www.cs.utexas.edu/~dnp/frege/the-sum-of-the-first-n-positive-integers.html",
   "date": "unknown",
   "peer_reviewed": "no",
   "source_party": "UT Austin course text",
   "verified_live": "2026-12-05 (search result: page states the formula and the induction treatment)",
   "supports_theorems": [
    "MN-THM-000003"
   ],
   "source_type": "lecture_notes",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "MN-SRC-000010",
   "type": "other",
   "title": "ProofWiki — Euclid, The Elements, Book IX",
   "authors": [
    "unknown"
   ],
   "publication_reference": "ProofWiki, 'Euclid: The Elements: Book IX', Proposition 20",
   "source_url": "https://proofwiki.org/wiki/Book:Euclid/The_Elements/Book_IX",
   "date": "unknown",
   "peer_reviewed": "no",
   "source_party": "ProofWiki community",
   "verified_live": "2026-12-05 (search result: page lists Prop 20 as Euclid's Theorem)",
   "supports_theorems": [
    "MN-THM-000001"
   ],
   "source_type": "wiki",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "MN-SRC-000011",
   "type": "book",
   "title": "Euclid's Elements (Todhunter edition, 1882) — Books I, Propositions 47-48",
   "authors": [
    "MN-CON-000001"
   ],
   "publication_reference": "I. Todhunter, The Elements of Euclid for the Use of Schools and Colleges, new edition, Copp, Clark & Co., 1882, Book I, Propositions 47-48",
   "source_url": "https://ia600500.us.archive.org/1/items/elementsofeuclid00eucl_0/elementsofeuclid00eucl_0_djvu.txt",
   "date": "1882",
   "peer_reviewed": "no",
   "source_party": "Todhunter edition (independent edition from Heath-Joyce)",
   "verified_live": "2026-12-05 (search result: archive text contains Props I.47 and I.48 in full)",
   "supports_theorems": [
    "MN-THM-000004"
   ],
   "source_type": "published_monograph",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "MN-SRC-000012",
   "type": "other",
   "title": "Corry — footnote on Aristotle on incommensurability (Heath's I.47 justification)",
   "authors": [
    "unknown"
   ],
   "publication_reference": "Leo Corry, Mathematics and Narrative, footnote: Aristotle on incommensurability — notes Heath justifies the step AC^2 = 2AB^2 by appeal to Proposition I.47 of the Elements",
   "source_url": "https://www.tau.ac.il/~corry/Narrative/notes/aristo.html",
   "date": "unknown",
   "peer_reviewed": "no",
   "source_party": "Corry / Tel Aviv University",
   "verified_live": "2026-12-05 (search result: page states Heath justifies the step by I.47)",
   "supports_theorems": [
    "MN-THM-000002"
   ],
   "source_type": "other",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "MN-SRC-000013",
   "type": "book",
   "title": "Levin, Discrete Mathematics: An Open Introduction, 4th edition, §4.3 Polynomial Sequences",
   "authors": [
    "unknown"
   ],
   "publication_reference": "Oscar Levin, Discrete Mathematics: An Open Introduction, 4th edition, §4.3 'Polynomial Sequences', subsection 'Summing Arithmetic Sequences: Reverse and Add' — states the triangular numbers T_n = n(n+1)/2 and proves it by reverse-and-add (2 T_n = n(n+1)). Author/edition as cited in the Cycle 4 brief.",
   "source_url": "https://discrete.openmathbooks.org/dmoi4/sec_seq-polynomial.html",
   "date": "unknown",
   "peer_reviewed": "no",
   "source_party": "Oscar Levin / OpenMathBooks",
   "verified_live": "2026-12-05 (fetched live, Cycle 4: §4.3 verified verbatim — 'the triangular numbers, the sum of the first n positive integers, have closed formula T_n = n(n+1)/2'; subsection 'Summing Arithmetic Sequences: Reverse and Add' derives 2 T_n = n(n+1), 'Solving for T_n gives us, T_n = n(n+1)/2, as expected.')",
   "supports_theorems": [
    "MN-THM-000003"
   ],
   "source_type": "textbook",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "MN-SRC-000014",
   "type": "book",
   "title": "Strang & Herman, Calculus Volume 1 (OpenStax), §5.1 Approximating Areas",
   "authors": [
    "unknown"
   ],
   "publication_reference": "Gilbert Strang & Edwin Herman, Calculus Volume 1, OpenStax, 2016, §5.1 — 'Rule: Sums and Powers of Integers' states the sum of n integers as ∑_{i=1}^n i = 1+2+⋯+n = n(n+1)/2 (statement only, not a proof of the sum formula). Author/year as cited in the Cycle 4 brief.",
   "source_url": "https://openstax.org/books/calculus-volume-1/pages/5-1-approximating-areas",
   "date": "2016",
   "peer_reviewed": "no",
   "source_party": "OpenStax / Strang & Herman",
   "verified_live": "2026-12-05 (fetched live, Cycle 4: §5.1 'Rule: Sums and Powers of Integers' verified verbatim — 'The sum of n integers is given by ∑_{i=1}^n i = 1+2+⋯+n = n(n+1)/2.'; statement only)",
   "supports_theorems": [
    "MN-THM-000003"
   ],
   "source_type": "textbook",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "MN-SRC-000015",
   "type": "book",
   "title": "Aristotle, Prior Analytics, Book I, Chapter 23 (Jenkinson translation)",
   "authors": [
    "MN-CON-000002"
   ],
   "publication_reference": "Aristotle, Prior Analytics I.23, translated by A. J. Jenkinson (Logos Virtual Library) — 'e.g. that the diagonal of the square is incommensurate with the side, because odd numbers are equal to evens if it is supposed to be commensurate.' Aristotle is the earliest surviving textual witness citing an already-known odd/even reductio, NOT its discoverer/author. Bekker numbers 41a23–30 were NOT displayed on the fetched page.",
   "source_url": "http://www.logoslibrary.org/aristotle/prior/123.html",
   "date": "c. 350 BCE",
   "peer_reviewed": "no",
   "source_party": "Aristotle / Jenkinson translation",
   "verified_live": "2026-12-05 (fetched live, Cycle 4: I.23 Jenkinson text verified verbatim — 'Translated by A. J. Jenkinson, Book I, Chapter 23'; diagonal incommensurate, odd numbers equal to evens if commensurate supposed; Bekker numbers not displayed on the fetched page)",
   "supports_theorems": [
    "MN-THM-000002"
   ],
   "source_type": "critical_edition",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "MN-SRC-000016",
   "type": "book",
   "title": "Gauss, Disquisitiones Arithmeticae, §16",
   "authors": [
    "MN-CON-000005"
   ],
   "publication_reference": "Gauss, Disquisitiones Arithmeticae (1801), §16 — 'Numerus compositus quicunque unico tantum modo in factores primos resolvi potest' (Latin text, Ancient Library)",
   "source_url": "https://ancientlibrary.net/carl-friedrich-gauss-disquisitiones-arithmeticae-sectiones-iii/2/",
   "second_url": "https://library.si.edu/digital-library/book/disquisitionesa00gaus",
   "date": "1801",
   "peer_reviewed": "no",
   "source_party": "Gauss",
   "verified_live": "2026-12-06 (Latin text of §16 fetched live: theorem statement + full proof)",
   "supports_theorems": [
    "MN-THM-000005"
   ],
   "source_type": "published_monograph",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 13: admitted with FTA (MN-THM-000005) — Gauss §16 is the first explicit full proof of uniqueness.",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-SRC-000017",
   "type": "book",
   "title": "Euclid, Elements, Book VII, Proposition 30 (Euclid's lemma)",
   "authors": [
    "MN-CON-000001"
   ],
   "publication_reference": "Euclid, Elements, Book VII, Proposition 30 (Heath translation, ed. D. E. Joyce, Clark University)",
   "source_url": "http://aleph0.clarku.edu/~djoyce/elements/bookVII/propVII30.html",
   "date": "c. 300 BCE",
   "peer_reviewed": "no",
   "source_party": "Euclid / Heath-Joyce edition",
   "verified_live": "2026-12-06 (Joyce page text fetched live: Euclid's lemma verbatim)",
   "supports_theorems": [
    "MN-THM-000005",
    "MN-THM-000006"
   ],
   "source_type": "critical_edition",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 13: admitted with FTA (MN-THM-000005) — Euclid's lemma is the key step of the uniqueness proof.",
     "changes": "Created."
    },
    {
     "version": 2,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 14: admit Euclid's Lemma (MN-THM-000006) as theorem #6 + FTA data fixes per Gemini Cycle 14 verdict (a)1-(a)2 (VRF-000007 duration 13.3->18.1; THM-000005 dependents []->[MN-THM-000002]) + T13f prerequisites/dependents symmetry check",
     "changes": "Changed field(s): supports_theorems"
    }
   ]
  },
  {
   "id": "MN-SRC-000018",
   "type": "book",
   "title": "Euclid, Elements, Book IX, Proposition 14",
   "authors": [
    "MN-CON-000001"
   ],
   "publication_reference": "Euclid, Elements, Book IX, Proposition 14 (Heath translation, ed. D. E. Joyce, Clark University)",
   "source_url": "http://aleph0.clarku.edu/~djoyce/elements/bookIX/propIX14.html",
   "date": "c. 300 BCE",
   "peer_reviewed": "no",
   "source_party": "Euclid / Heath-Joyce edition",
   "verified_live": "2026-12-06 (Joyce page text fetched live: IX.14 verbatim, incl. its stated dependence on VII.30)",
   "supports_theorems": [
    "MN-THM-000005"
   ],
   "source_type": "critical_edition",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 13: admitted with FTA (MN-THM-000005) — Euclid's uniqueness result for least multiples.",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-SRC-000019",
   "type": "book",
   "title": "Euclid, Elements, Book VII, Proposition 30 (Euclid's lemma) — Perseus Digital Library",
   "authors": [
    "MN-CON-000001"
   ],
   "publication_reference": "Euclid, Elements, Book VII, Proposition 30 (Heath translation, Perseus Digital Library, Tufts University, vol. 2, p. 331)",
   "source_url": "https://www.perseus.tufts.edu/hopper/text?doc=Perseus%3Atext%3A1999.01.0086%3Avolume%3D2%3Apage%3D331",
   "date": "c. 300 BCE",
   "peer_reviewed": "no",
   "source_party": "Euclid / Heath-Perseus edition",
   "verified_live": "2026-12-06 (Perseus page text fetched live: Euclid's lemma verbatim, Heath translation, vol. 2 p. 331)",
   "supports_theorems": [
    "MN-THM-000006"
   ],
   "source_type": "critical_edition",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 14: admitted with Euclid's Lemma (MN-THM-000006) — second independent edition of the Elements text.",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-SRC-000020",
   "type": "other",
   "title": "ProofWiki — Euclid's Lemma (Bézout proof)",
   "authors": [
    "unknown"
   ],
   "publication_reference": "ProofWiki, 'Euclid's Lemma', Proof 2 (Bézout's identity route), citing Whitelaw, An Introduction to Abstract Algebra (1978), Ch. 2, Ex. 2.5",
   "source_url": "https://proofwiki.org/wiki/Euclid%27s_Lemma",
   "date": "unknown",
   "peer_reviewed": "no",
   "source_party": "ProofWiki community",
   "verified_live": "2026-12-06 (ProofWiki page fetched live: Euclid's Lemma, Proof 2 — Bézout's identity route, a different proof from Euclid's VII.19–21 argument; article was Featured Proof 29 Dec 2008 – 19 Jan 2009)",
   "supports_theorems": [
    "MN-THM-000006"
   ],
   "source_type": "wiki",
   "note": "Secondary exposition, not the primary text — used only as the independent-reproduction evidence for Euclid's lemma, never as the primary source for its PROVED status.",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 14: admitted with Euclid's Lemma (MN-THM-000006) — independent modern (Bézout) reproduction of the lemma.",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-SRC-000021",
   "type": "other",
   "title": "ProofWiki — Bézout's Identity",
   "authors": [
    "unknown"
   ],
   "publication_reference": "ProofWiki, 'Bézout's Identity', citing Oxford Dictionary of Mathematics (6th ed., 2021) and Dictionary of Mathematics (1989). Six proofs of the same identity: Euclidean-algorithm-backwards, smallest element, induction, ideal, coprime, Euclidean domain.",
   "source_url": "https://proofwiki.org/wiki/B%C3%A9zout%27s_Identity",
   "date": "unknown",
   "peer_reviewed": "no",
   "source_party": "ProofWiki community",
   "verified_live": "2026-12-06 (ProofWiki page fetched live: Bézout's Identity, theorem verbatim, six proofs listed, historical note that Bachet first noticed it and Bézout generalised it to polynomials)",
   "supports_theorems": [
    "MN-THM-000007"
   ],
   "source_type": "wiki",
   "note": "Secondary exposition, not the primary text — used as the independent-reproduction evidence for Bézout's identity, never as the primary source for its PROVED status.",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 15: admitted with Bézout's Identity (MN-THM-000007) — independent modern exposition with six distinct proofs of the same identity.",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-SRC-000022",
   "type": "other",
   "title": "University of Southampton MATH1001 Introduction to Number Theory — Theorem 3.16 Bézout's Identity",
   "authors": [
    "unknown"
   ],
   "publication_reference": "University of Southampton, MATH1001 Introduction to Number Theory, Theorem 3.16 (Bézout's Identity), with the ideal proof via Lemmas 3.18/3.19, the extended Euclidean algorithm computation, and worked examples (e.g. 1815 and 1415 give u=46, v=-59).",
   "source_url": "https://www.southampton.ac.uk/~wright/1001/bezouts-identity.html",
   "date": "unknown",
   "peer_reviewed": "no",
   "source_party": "University of Southampton (course material)",
   "verified_live": "2026-12-06 (Southampton MATH1001 page fetched live: Theorem 3.16 Bézout's Identity, statement verbatim, ideal proof, extended Euclidean algorithm, worked examples)",
   "supports_theorems": [
    "MN-THM-000007"
   ],
   "source_type": "course_notes",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 15: admitted with Bézout's Identity (MN-THM-000007) — university course text with the statement and a complete proof.",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-SRC-000023",
   "type": "other",
   "title": "Wikipedia — Bézout's identity",
   "authors": [
    "unknown"
   ],
   "publication_reference": "Wikipedia, 'Bézout's identity' — statement, worked example 15×(−9) + 69×2 = 3, existence proof, and history: Bézout 1779 for polynomials, Bachet earlier for integers, Granville/Bourbaki misattribution note.",
   "source_url": "https://en.wikipedia.org/wiki/B%C3%A9zout%27s_identity",
   "date": "unknown",
   "peer_reviewed": "no",
   "source_party": "Wikipedia community",
   "verified_live": "2026-12-06 (Wikipedia page fetched live: Bézout's identity, statement verbatim, worked example, history; and the note that Euclid's lemma and the Chinese remainder theorem can be formally deduced from Bézout's identity)",
   "supports_theorems": [
    "MN-THM-000007"
   ],
   "source_type": "wiki",
   "note": "Secondary exposition, not the primary text — used only as a third independent source for the statement and history, never as the primary source for its PROVED status.",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 15: admitted with Bézout's Identity (MN-THM-000007) — third independent source for the statement, worked example and history.",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-SRC-000024",
   "type": "other",
   "title": "ProofWiki — Fermat's Little Theorem",
   "authors": [
    "unknown"
   ],
   "publication_reference": "ProofWiki, 'Fermat's Little Theorem' — theorem verbatim (n^(p−1) ≡ 1 mod p for prime p ∤ n), five proofs: permutation/product, Euler's theorem, group theory (Lagrange), induction (binomial theorem), group action (Burnside's lemma); Corollary 1: n^p ≡ n (mod p).",
   "source_url": "https://proofwiki.org/wiki/Fermat%27s_Little_Theorem",
   "date": "unknown",
   "peer_reviewed": "no",
   "source_party": "ProofWiki community",
   "verified_live": "2026-12-06 (ProofWiki page fetched live: Fermat's Little Theorem, theorem verbatim, five proofs listed, corollaries)",
   "supports_theorems": [
    "MN-THM-000008"
   ],
   "source_type": "wiki",
   "note": "Secondary exposition, not the primary text — used as the independent-reproduction evidence for Fermat's little theorem, never as the primary source for its PROVED status.",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 16: admitted with Fermat's Little Theorem (MN-THM-000008) — independent modern exposition with five distinct proofs of the same theorem.",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-SRC-000025",
   "type": "other",
   "title": "Wikipedia — Fermat's little theorem",
   "authors": [
    "unknown"
   ],
   "publication_reference": "Wikipedia, 'Fermat's little theorem' — statement verbatim (a^p − a is a multiple of p for prime p and any integer a); history: Fermat's letter of 18 Oct 1640 to Frénicle de Bessy; Euler first published proof 1736, 'Theorematum Quorundam ad Numeros Primos Spectantium Demonstratio', Commentarii Academiae Scientiarum Imperialis Petropolitanae 8: 141–146; Leibniz had virtually the same proof in an unpublished manuscript from before 1683.",
   "source_url": "https://en.wikipedia.org/wiki/Fermat%27s_little_theorem",
   "date": "unknown",
   "peer_reviewed": "no",
   "source_party": "Wikipedia community",
   "verified_live": "2026-12-06 (Wikipedia page fetched live: Fermat's little theorem, statement verbatim, history, Euler 1736 citation)",
   "supports_theorems": [
    "MN-THM-000008"
   ],
   "source_type": "wiki",
   "note": "Secondary exposition, not the primary text — used only as a second independent source for the statement and history, never as the primary source for its PROVED status.",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 16: admitted with Fermat's Little Theorem (MN-THM-000008) — second independent source for the statement, history and the Euler 1736 citation.",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-SRC-000026",
   "type": "other",
   "title": "Keith Conrad (University of Connecticut) — Fermat's Little Theorem",
   "authors": [
    "unknown"
   ],
   "publication_reference": "Keith Conrad, 'Fermat's Little Theorem' (UConn undergraduate number theory notes) — Theorem 1.2 (Fermat): for prime p and every integer a ≢ 0 mod p, a^(p−1) ≡ 1 mod p; the Ivory (1806) permutation proof; Euler's 1736 induction proof described (first published proof); earliest printed use of the name 'Fermat's little theorem' in 1913 (Hensel).",
   "source_url": "https://kconrad.math.uconn.edu/blurbs/ugradnumthy/fermatlittletheorem.pdf",
   "date": "unknown",
   "peer_reviewed": "no",
   "source_party": "Keith Conrad, University of Connecticut (course material)",
   "verified_live": "2026-12-06 (Conrad's Fermat's Little Theorem notes fetched live: Theorem 1.2 verbatim, Ivory permutation proof, Euler 1736 induction proof)",
   "supports_theorems": [
    "MN-THM-000008"
   ],
   "source_type": "course_notes",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 16: admitted with Fermat's Little Theorem (MN-THM-000008) — university course text with the statement and a complete proof.",
     "changes": "Created."
    }
   ]
  }
 ],
 "contributors": [
  {
   "id": "MN-CON-000001",
   "name": "Euclid",
   "role": [
    "author"
   ],
   "affiliation": "Alexandria, c. 300 BCE",
   "source_url": "http://aleph0.clarku.edu/~djoyce/java/elements/bookIX/propIX20.html",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "MN-CON-000002",
   "name": "Aristotle",
   "role": [
    "author"
   ],
   "affiliation": "unknown",
   "source_url": "http://fmwww.bc.edu/gross/MT007/NumSqrt2.html",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "MN-CON-000003",
   "name": "Leonhard Euler",
   "role": [
    "author"
   ],
   "affiliation": "St. Petersburg Academy",
   "source_url": "https://content.ems.press/assets/public/full-texts/serials/em/70/1/12902/online/10.4171-em-268.pdf",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "MN-CON-000004",
   "name": "Hillel (Harry) Fürstenberg",
   "role": [
    "author"
   ],
   "affiliation": "Yeshiva University (1955)",
   "source_url": "https://www.math.auckland.ac.nz/~gauld/750-05/inftlymanyprimes.pdf",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "MN-CON-000005",
   "name": "Carl Friedrich Gauss",
   "role": [
    "author"
   ],
   "affiliation": "Göttingen, 1801",
   "source_url": "https://ancientlibrary.net/carl-friedrich-gauss-disquisitiones-arithmeticae-sectiones-iii/2/",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 13: admitted with FTA (MN-THM-000005) — author of the first full proof of uniqueness, Disquisitiones Arithmeticae §16 (1801).",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-CON-000006",
   "name": "Claude Gaspard Bachet de Méziriac",
   "role": [
    "author"
   ],
   "affiliation": "France, 1581–1638",
   "source_url": "https://en.wikipedia.org/wiki/B%C3%A9zout%27s_identity",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 15: admitted with Bézout's Identity (MN-THM-000007) — first noticed the identity for integers (Problèmes plaisants et délectables, 1624).",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-CON-000007",
   "name": "Étienne Bézout",
   "role": [
    "author"
   ],
   "affiliation": "France, 1730–1783",
   "source_url": "https://en.wikipedia.org/wiki/B%C3%A9zout%27s_identity",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 15: admitted with Bézout's Identity (MN-THM-000007) — generalised the identity to polynomials (Théorie générale des équations algébriques, 1779), hence the name.",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-CON-000008",
   "name": "Pierre de Fermat",
   "role": [
    "author"
   ],
   "affiliation": "France, 1607–1665",
   "source_url": "https://en.wikipedia.org/wiki/Fermat%27s_little_theorem",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 16: admitted with Fermat's Little Theorem (MN-THM-000008) — stated it in a letter to Frénicle de Bessy, 18 Oct 1640, without proof.",
     "changes": "Created."
    }
   ]
  }
 ],
 "ai_agents": [
  {
   "id": "MN-AGT-000001",
   "system_name": "Muse",
   "version": "Muse Spark 1.3",
   "provider": "Meta",
   "capabilities_recorded": {
    "ai_discovery": "none evidenced anywhere in this model",
    "ai_formalisation": "none evidenced — Mathlib formalisations are community work, not AI work",
    "ai_verification": "evidenced — executed the local MATHNET Lean replay (VerifyClassics.lean, 5 Dec 2026) by a Muse AI subagent (Banzai); an AI-run check of existing Mathlib formalisations, not an AI discovery and not an independent human review"
   },
   "first_seen": "2026-12-05",
   "last_seen": "2026-12-05",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  }
 ],
 "concepts": [
  {
   "id": "c-prime",
   "label": "Prime number",
   "sub": "definition",
   "definition": "A whole number greater than 1 whose only divisors are 1 and itself.",
   "x": 105,
   "y": 95,
   "note": "Definition node, not a spec entity (spec §3.1 has no concept type). Carried over from the prototype graph; edges to it are MN-DEP records with sources. See model README gap note.",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "c-div",
   "label": "Divisibility & parity",
   "sub": "definitions",
   "definition": "What it means for one number to divide another exactly; even and odd.",
   "x": 450,
   "y": 55,
   "note": "Definition node — see c-prime note.",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    },
    {
     "version": 2,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 16: Fermat's Little Theorem admitted as theorem #8 (MN-THM-000008) with MN-VRF-000010 minted from pipeline PASS run run-20261206T021246938187Z.json; pre-upload fix per Gemini Cycle 17 verdict: duplicate Euler contributor record deduplicated - Leonhard Euler reuses the existing contributor record",
     "changes": "Changed field(s): x"
    }
   ]
  },
  {
   "id": "c-contra",
   "label": "Proof by contradiction",
   "sub": "method",
   "definition": "Assume the claim is false and show the assumption destroys itself.",
   "x": 650,
   "y": 55,
   "note": "Method node — see c-prime note.",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    },
    {
     "version": 2,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 16: Fermat's Little Theorem admitted as theorem #8 (MN-THM-000008) with MN-VRF-000010 minted from pipeline PASS run run-20261206T021246938187Z.json; pre-upload fix per Gemini Cycle 17 verdict: duplicate Euler contributor record deduplicated - Leonhard Euler reuses the existing contributor record",
     "changes": "Changed field(s): x"
    }
   ]
  },
  {
   "id": "c-induct",
   "label": "Induction",
   "sub": "method",
   "definition": "If a claim holds at n = 1, and holding at k forces it to hold at k + 1, it holds for all n.",
   "x": 775,
   "y": 95,
   "note": "Method node — see c-prime note.",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "c-right",
   "label": "Right angle & area",
   "sub": "definitions",
   "definition": "Book I's opening definitions: what a right angle is, and what 'the square on a side' means.",
   "x": 105,
   "y": 350,
   "note": "Definition node — see c-prime note.",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  }
 ],
 "graph_positions": {
  "MN-THM-000001": {
   "x": 290,
   "y": 170
  },
  "MN-THM-000002": {
   "x": 545,
   "y": 170
  },
  "MN-THM-000003": {
   "x": 775,
   "y": 300
  },
  "MN-THM-000004": {
   "x": 290,
   "y": 430
  },
  "MN-THM-000005": {
   "x": 545,
   "y": 430
  },
  "MN-THM-000006": {
   "x": 775,
   "y": 430
  },
  "MN-THM-000007": {
   "x": 545,
   "y": 300
  },
  "MN-THM-000008": {
   "x": 290,
   "y": 300
  }
 },
 "theorems": [
  {
   "id": "MN-THM-000001",
   "legacy_id": "primes",
   "discipline": "number theory",
   "title": "Infinitude of Primes",
   "informal_statement": "Prime numbers are more than any assigned multitude of prime numbers. In modern words: there is no largest prime — the primes never run out.",
   "plain": "However many primes you list, there is always another one you missed. The list of primes goes on forever.",
   "formal_statement": "{ p : ℕ | Nat.Prime p }.Infinite",
   "definitions": [
    {
     "term": "prime number",
     "definition": "A whole number greater than 1 whose only divisors are 1 and itself.",
     "source_id": "MN-SRC-000001"
    },
    {
     "term": "divisibility",
     "definition": "What it means for one number to divide another exactly, with nothing left over.",
     "source_id": "MN-SRC-000001"
    }
   ],
   "assumptions": [],
   "difficulty": "intermediate",
   "level": 2,
   "author": [
    "MN-CON-000001"
   ],
   "date": "c. 300 BCE",
   "publication_reference": [
    "MN-SRC-000001"
   ],
   "source_url": [
    "http://aleph0.clarku.edu/~djoyce/java/elements/bookIX/propIX20.html"
   ],
   "formalisation_status": "formalised_and_verified",
   "verification_status": "verified",
   "human_review_status": "unreviewed",
   "status": "PROVED",
   "status_sources": [
    "MN-SRC-000001",
    "MN-SRC-000008",
    "MN-SRC-000006",
    "MN-SRC-000007",
    "MN-SRC-000010"
   ],
   "status_sources_note": "PROVED rests on five independent sources from four distinct parties (Euclid/Heath-Joyce, Mathlib community, Euler, Fürstenberg, ProofWiki community). The Two-Person, Two-Source Rule needs two; this record has five.",
   "prerequisites": [],
   "dependents": [],
   "field": "Number theory",
   "technique_main": "Construction, with contradiction in the modern telling",
   "badges": [
    "human",
    "repro"
   ],
   "badgeLabels": [
    "Human-discovered",
    "Independently reproduced"
   ],
   "checkTag": "lean",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1). Content carried verbatim from the prototype record, with MN- IDs, sources and evidence refs added.",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-THM-000002",
   "legacy_id": "sqrt2",
   "discipline": "number theory",
   "title": "Irrationality of √2",
   "informal_statement": "√2 is irrational: there are no whole numbers p and q with √2 = p/q. The diagonal of a unit square cannot be measured exactly as a ratio of whole numbers.",
   "plain": "No fraction — however clever — is exactly equal to the square root of 2. You can get fractions that come closer and closer, but never one that lands exactly on it.",
   "formal_statement": "Irrational (Real.sqrt 2)",
   "definitions": [
    {
     "term": "rational number",
     "definition": "A number that can be written as p/q with p, q whole numbers and q ≠ 0.",
     "source_id": "MN-SRC-000005"
    },
    {
     "term": "lowest terms",
     "definition": "A fraction with no common factor left to cancel.",
     "source_id": "MN-SRC-000005"
    }
   ],
   "assumptions": [],
   "difficulty": "intermediate",
   "level": 3,
   "author": "unknown",
   "author_note": "Unknown — traditionally attributed to the Pythagoreans. Shown as unknown rather than guessing. Aristotle (Prior Analytics I.23, c. 350 BCE) is the earliest surviving textual witness citing an already-known odd/even reductio, NOT its discoverer/author; c. 350 BCE is a standard scholarly date estimate, not stated in the text.",
   "date": "Earliest surviving reference in Aristotle, Prior Analytics I.23 (c. 350 BCE — standard scholarly estimate, not stated in the text)",
   "publication_reference": [
    "MN-SRC-000004",
    "MN-SRC-000005",
    "MN-SRC-000015"
   ],
   "source_url": [
    "http://fmwww.bc.edu/gross/MT007/NumSqrt2.html"
   ],
   "formalisation_status": "formalised_and_verified",
   "verification_status": "verified",
   "human_review_status": "unreviewed",
   "status": "PROVED",
   "status_sources": [
    "MN-SRC-000004",
    "MN-SRC-000005",
    "MN-SRC-000008",
    "MN-SRC-000012",
    "MN-SRC-000015"
   ],
   "status_sources_note": "PROVED rests on five independent sources from five distinct parties (Aristotle/Loeb-Thomas, Euclidean tradition/Heiberg, Mathlib community, Corry/Tel Aviv, Aristotle/Jenkinson translation). The Two-Person, Two-Source Rule needs two; this record has five.",
   "prerequisites": [
    "MN-THM-000004",
    "MN-THM-000005"
   ],
   "dependents": [],
   "field": "Number theory",
   "technique_main": "Proof by contradiction, using parity (even and odd)",
   "badges": [
    "human",
    "repro"
   ],
   "badgeLabels": [
    "Human-discovered",
    "Independently reproduced"
   ],
   "checkTag": "lean",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1).",
     "changes": "Created."
    },
    {
     "version": 2,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Cycle 4 (MN-BL-05): Jenkinson translation of Aristotle I.23 verified live and added (MN-SRC-000015); witness-vs-author nuance recorded; Appendix 27 kept secondary-source-only.",
     "changes": "publication_reference added MN-SRC-000015; author_note and date rewritten with the witness nuance. Status sources unchanged (Jenkinson is the same witness as MN-SRC-000004, a different translation — not a new independent party)."
    },
    {
     "version": 3,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Cycle 8 (Gemini Cycle 7 (a) T9a2 finding): MN-SRC-000015 (Aristotle, Prior Analytics I.23, Jenkinson translation — earliest surviving textual witness for the sqrt2 reductio, verified live Cycle 4) claimed to support MN-THM-000002 but the theorem did not list it in status_sources; add it so the binding is reciprocated",
     "changes": "Changed field(s): status_sources"
    },
    {
     "version": 4,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Cycle 10, Gemini Cycle 9 pack discrepancy 1: MN-THM-000002 status_sources_note said four sources; v3 added MN-SRC-000015, so five",
     "changes": "Changed field(s): status_sources_note"
    },
    {
     "version": 5,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 13: admit FTA (MN-THM-000005) as theorem #5 and mint MN-VRF-000007 from the pipeline PASS run run-20261206T003638496123Z.json (23 checks, 0 failures) — closes the unmodelled unique-factorisation dependency of MN-PRF-000006 (theorem-to-theorem edge sqrt2 -> fta). Single regeneration: the two-phase staging is folded into one anchored step so the anchor's prev_* fields pin the Cycle 12 base.",
     "changes": "Changed field(s): prerequisites"
    }
   ]
  },
  {
   "id": "MN-THM-000003",
   "legacy_id": "sum",
   "discipline": "algebra",
   "title": "Sum of the First n Numbers, by Induction",
   "informal_statement": "For every positive whole number n: 1 + 2 + 3 + … + n = n(n + 1)/2.",
   "plain": "Add up all the numbers from 1 to n and the answer is always n times (n+1), halved. Add 1 to 100 and you get 100 × 101 ÷ 2 = 5,050 — no long adding required.",
   "formal_statement": "(∑ i ∈ Finset.range (n + 1), i) = (n + 1) * n / 2",
   "definitions": [
    {
     "term": "the sum 1 + … + n",
     "definition": "What is being calculated, for a general positive whole number n.",
     "source_id": "MN-SRC-000009"
    },
    {
     "term": "mathematical induction",
     "definition": "If a claim holds at n = 1, and holding at k forces it to hold at k + 1, it holds for all n.",
     "source_id": "MN-SRC-000009"
    }
   ],
   "assumptions": [
    "n is a positive whole number"
   ],
   "difficulty": "intermediate",
   "level": 3,
   "author": "unknown",
   "author_note": "Unknown (result known since antiquity; the induction proof is the standard modern form). The famous classroom anecdote about the young Gauss is a story, not a traceable proof record, so it is not used as evidence here.",
   "date": "Unknown for the original result",
   "publication_reference": [
    "MN-SRC-000009",
    "MN-SRC-000013",
    "MN-SRC-000014"
   ],
   "source_url": [
    "https://www.cs.utexas.edu/~dnp/frege/the-sum-of-the-first-n-positive-integers.html"
   ],
   "formalisation_status": "formalised_and_verified",
   "verification_status": "verified",
   "human_review_status": "unreviewed",
   "status": "PROVED",
   "status_sources": [
    "MN-SRC-000009",
    "MN-SRC-000008",
    "MN-SRC-000013",
    "MN-SRC-000014"
   ],
   "status_sources_note": "PROVED rests on four independent sources from four distinct parties (UT Austin course text, Mathlib community, Oscar Levin / OpenMathBooks, OpenStax / Strang & Herman). The Two-Person, Two-Source Rule needs two; this record has four. The Levin source proves the formula by reverse-and-add; the OpenStax source states it as a rule (statement only).",
   "prerequisites": [],
   "dependents": [],
   "field": "Algebra & series",
   "technique_main": "Mathematical induction",
   "badges": [
    "human",
    "repro"
   ],
   "badgeLabels": [
    "Human-discovered",
    "Independently reproduced"
   ],
   "checkTag": "lean",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1).",
     "changes": "Created."
    },
    {
     "version": 2,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Cycle 4 (MN-BL-04): sum source strengthened — Levin §4.3 and OpenStax §5.1 verified live and added as status sources.",
     "changes": "status_sources 2 -> 4 parties (added MN-SRC-000013, MN-SRC-000014); publication_reference now lists three sources; status_sources_note rewritten."
    }
   ]
  },
  {
   "id": "MN-THM-000004",
   "legacy_id": "pythagoras",
   "discipline": "geometry",
   "title": "Pythagorean Theorem",
   "informal_statement": "In a right-angled triangle, the square on the hypotenuse equals the sum of the squares on the other two sides: a² + b² = c².",
   "plain": "If a triangle has a true right angle, then the square of the longest side is exactly the other two squares added together. It's the rule surveyors, builders and navigators have used for centuries to get distances right.",
   "formal_statement": "dist p₁ p₃ * dist p₁ p₃ = dist p₁ p₂ * dist p₁ p₂ + dist p₃ p₂ * dist p₃ p₂ ↔ EuclideanGeometry.angle p₁ p₂ p₃ = Real.pi / 2",
   "definitions": [
    {
     "term": "right angle",
     "definition": "Book I's opening definitions: what a right angle is.",
     "source_id": "MN-SRC-000002"
    },
    {
     "term": "the square on a side",
     "definition": "What 'the square on a side' means.",
     "source_id": "MN-SRC-000002"
    }
   ],
   "assumptions": [
    "The triangle has a right angle"
   ],
   "difficulty": "introductory",
   "level": 1,
   "author": [
    "MN-CON-000001"
   ],
   "author_note": "Euclid (proof as recorded in Elements I.47/I.48, c. 300 BCE); the result was known in several ancient cultures — the relation was known to Old Babylonians ca. 1900–1600 BCE (Plimpton 322). I.47 is \"often called the Pythagorean theorem, called so by Proclus and others centuries after Pythagoras\"; per Proclus the specific proof in the Elements is Euclid's own. Pythagorean attribution is traditional/via Proclus, not Pythagoras's own proof. No single inventor is named because none can be traced.",
   "date": "c. 300 BCE for Euclid's proof, Elements Book I, Proposition 47 (forward) and Proposition 48 (converse)",
   "publication_reference": [
    "MN-SRC-000002",
    "MN-SRC-000003"
   ],
   "source_url": [
    "https://webspace.ship.edu/mrcohe/inside-out/vu1/d_joyce/elements/bookI/propI47.html"
   ],
   "formalisation_status": "formalised_and_verified",
   "verification_status": "verified",
   "human_review_status": "unreviewed",
   "status": "PROVED",
   "status_sources": [
    "MN-SRC-000002",
    "MN-SRC-000003",
    "MN-SRC-000008",
    "MN-SRC-000011"
   ],
   "status_sources_note": "PROVED rests on four independent sources from three distinct parties (Euclid/Heath-Joyce I.47 and I.48, Mathlib community, Todhunter 1882 edition). The Two-Person, Two-Source Rule needs two; this record has four.",
   "prerequisites": [],
   "dependents": [
    "MN-THM-000002"
   ],
   "field": "Geometry",
   "technique_main": "Geometric proof using congruent triangles and equal areas (Euclid's “windmill” proof)",
   "badges": [
    "human",
    "repro"
   ],
   "badgeLabels": [
    "Human-discovered",
    "Independently reproduced"
   ],
   "checkTag": "lean",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1).",
     "changes": "Created."
    },
    {
     "version": 2,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Cycle 4 (MN-BL-05): I.47/I.48 source URLs moved to the canonical Joyce edition (aleph0.clarku.edu) and verified live; Proclus/Babylonian nuance recorded.",
     "changes": "author_note rewritten with the verified Proclus/Babylonian nuance. Status sources unchanged."
    }
   ]
  },
  {
   "id": "MN-THM-000005",
   "legacy_id": "fta",
   "discipline": "number theory",
   "title": "Fundamental Theorem of Arithmetic",
   "informal_statement": "Every whole number greater than 1 breaks down into prime numbers in exactly one way — apart from the order the factors are written in.",
   "plain": "Take any whole number bigger than 1 — say 60. You can write it as 2×2×3×5, and no matter how you break it down, you always get the same primes, just in a different order. There is only one prime recipe for each number.",
   "formal_statement": "∀ {n : ℕ} {l : List ℕ}, List.prod l = n → (∀ p ∈ l, Nat.Prime p) → List.Perm l (Nat.primeFactorsList n)",
   "definitions": [
    {
     "term": "prime number",
     "definition": "A whole number greater than 1 whose only divisors are 1 and itself.",
     "source_id": "MN-SRC-000018"
    },
    {
     "term": "prime factorisation",
     "definition": "Writing a whole number as a product of prime numbers.",
     "source_id": "MN-SRC-000016"
    }
   ],
   "assumptions": [],
   "difficulty": "intermediate",
   "level": 3,
   "author": [
    "MN-CON-000001",
    "MN-CON-000005"
   ],
   "author_note": "Euclid proved the pieces (Euclid's lemma, Elements VII.30; uniqueness for least multiples, IX.14, c. 300 BCE); Carl Friedrich Gauss gave the first explicit full statement and proof of uniqueness, Disquisitiones Arithmeticae §16 (1801). Credited to both, in that order — Euclid for the foundations, Gauss for the theorem as stated.",
   "date": "c. 300 BCE (Euclid); 1801 (Gauss, explicit full statement and proof)",
   "publication_reference": [
    "MN-SRC-000016",
    "MN-SRC-000017",
    "MN-SRC-000018"
   ],
   "source_url": [
    "http://aleph0.clarku.edu/~djoyce/elements/bookIX/propIX14.html",
    "https://ancientlibrary.net/carl-friedrich-gauss-disquisitiones-arithmeticae-sectiones-iii/2/"
   ],
   "formalisation_status": "formalised_and_verified",
   "verification_status": "verified",
   "human_review_status": "unreviewed",
   "status": "PROVED",
   "status_sources": [
    "MN-SRC-000016",
    "MN-SRC-000017",
    "MN-SRC-000018",
    "MN-SRC-000008"
   ],
   "status_sources_note": "PROVED rests on four independent sources from three distinct parties (Gauss, Euclid/Heath-Joyce, Mathlib community). The Two-Person, Two-Source Rule needs two; this record has four.",
   "prerequisites": [
    "MN-THM-000006"
   ],
   "dependents": [
    "MN-THM-000002"
   ],
   "field": "Number theory",
   "technique_main": "Proof by contradiction via Euclid's lemma (VII.30)",
   "badges": [
    "human",
    "repro"
   ],
   "badgeLabels": [
    "Human-discovered",
    "Independently reproduced"
   ],
   "checkTag": "lean",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 13: admitted (Wave 1, FTA first, per Jake's Growth Directive) — closes the unmodelled unique-factorisation dependency of MN-PRF-000006.",
     "changes": "Created."
    },
    {
     "version": 2,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 14: admit Euclid's Lemma (MN-THM-000006) as theorem #6 + FTA data fixes per Gemini Cycle 14 verdict (a)1-(a)2 (VRF-000007 duration 13.3->18.1; THM-000005 dependents []->[MN-THM-000002]) + T13f prerequisites/dependents symmetry check",
     "changes": "Changed field(s): dependents, prerequisites"
    }
   ]
  },
  {
   "id": "MN-THM-000006",
   "legacy_id": "euclid-lemma",
   "discipline": "number theory",
   "title": "Euclid's Lemma",
   "informal_statement": "If a prime number divides the product of two whole numbers, it must divide at least one of the two numbers.",
   "plain": "Take a prime — say 3. If 3 divides 6 × 10 = 60, then 3 must divide 6 or divide 10 (or both). A prime can't hide inside a product without dividing one of the factors. That's only true for primes: 6 divides 4 × 9 = 36, but 6 divides neither 4 nor 9.",
   "formal_statement": "∀ {p m n : ℕ}, Nat.Prime p → p ∣ m * n → p ∣ m ∨ p ∣ n",
   "definitions": [
    {
     "term": "prime number",
     "definition": "A whole number greater than 1 whose only divisors are 1 and itself.",
     "source_id": "MN-SRC-000017"
    },
    {
     "term": "divisibility",
     "definition": "One number divides another when it measures it exactly, with nothing left over.",
     "source_id": "MN-SRC-000019"
    }
   ],
   "assumptions": [],
   "difficulty": "introductory",
   "level": 3,
   "author": [
    "MN-CON-000001"
   ],
   "author_note": "Euclid, Elements Book VII, Proposition 30 (c. 300 BCE) — the earliest surviving statement and proof; the lemma is named after Euclid and is the key step in the uniqueness proof of the fundamental theorem of arithmetic.",
   "date": "c. 300 BCE",
   "publication_reference": [
    "MN-SRC-000017",
    "MN-SRC-000019"
   ],
   "source_url": [
    "http://aleph0.clarku.edu/~djoyce/elements/bookVII/propVII30.html",
    "https://www.perseus.tufts.edu/hopper/text?doc=Perseus%3Atext%3A1999.01.0086%3Avolume%3D2%3Apage%3D331"
   ],
   "formalisation_status": "formalised_and_verified",
   "verification_status": "verified",
   "human_review_status": "unreviewed",
   "status": "PROVED",
   "status_sources": [
    "MN-SRC-000017",
    "MN-SRC-000019",
    "MN-SRC-000020",
    "MN-SRC-000008"
   ],
   "status_sources_note": "PROVED rests on the Elements text in two independent editions (Joyce, Perseus) plus an independent modern reproduction (ProofWiki, Bézout route) and the Mathlib formalisation — four sources from four distinct parties. The Two-Person, Two-Source Rule needs two; this record has four.",
   "prerequisites": [
    "MN-THM-000007"
   ],
   "dependents": [
    "MN-THM-000005",
    "MN-THM-000008"
   ],
   "field": "Number theory",
   "technique_main": "Case argument via relative primality (VII.29) and least ratios (VII.20–21)",
   "badges": [
    "human",
    "repro"
   ],
   "badgeLabels": [
    "Human-discovered",
    "Independently reproduced"
   ],
   "checkTag": "lean",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 14: admitted (Wave 1, Euclid's Lemma second, per Jake's Growth Directive) — the lemma behind FTA's uniqueness proof (MN-THM-000005 depends on it, MN-DEP-000012).",
     "changes": "Created."
    },
    {
     "version": 2,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 15: Gemini Cycle 15 verdict fixes (VRF-000008 log 23->24 checks) + Bézout's Identity admitted as theorem #7 (MN-THM-000007) with MN-VRF-000009 minted from pipeline PASS run run-20261206T013649514264Z.json",
     "changes": "Changed field(s): prerequisites"
    },
    {
     "version": 3,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 16: Fermat's Little Theorem admitted as theorem #8 (MN-THM-000008) with MN-VRF-000010 minted from pipeline PASS run run-20261206T021246938187Z.json; pre-upload fix per Gemini Cycle 17 verdict: duplicate Euler contributor record deduplicated - Leonhard Euler reuses the existing contributor record",
     "changes": "Changed field(s): dependents"
    }
   ]
  },
  {
   "id": "MN-THM-000007",
   "legacy_id": "bezout",
   "discipline": "number theory",
   "title": "Bézout's Identity",
   "informal_statement": "For any two integers a and b, their greatest common divisor is an integer combination of them: there are integers x and y with a·x + b·y = gcd(a, b).",
   "plain": "Take 15 and 69. Their greatest common divisor is 3 — and 3 can be written as a mix of the two numbers: 15 × (−9) + 69 × 2 = 3. However big the numbers are, you can always cook up their greatest common divisor by adding multiples of the two numbers together. And it works the other way too: any such mix is a multiple of the gcd.",
   "formal_statement": "∀ x y : ℤ, (Int.gcd x y : ℤ) = x * Int.gcdA x y + y * Int.gcdB x y",
   "definitions": [
    {
     "term": "greatest common divisor",
     "definition": "The largest whole number that divides both numbers exactly — the biggest number they have in common as a divisor.",
     "source_id": "MN-SRC-000022"
    },
    {
     "term": "integer combination",
     "definition": "A number made by adding multiples of two given numbers together, e.g. 15×(−9) + 69×2.",
     "source_id": "MN-SRC-000021"
    }
   ],
   "assumptions": [],
   "difficulty": "introductory",
   "level": 3,
   "author": [
    "MN-CON-000006",
    "MN-CON-000007"
   ],
   "author_note": "Claude Gaspard Bachet de Méziriac first noticed it for integers (Problèmes plaisants et délectables, 1624); Étienne Bézout generalised it to polynomials (Théorie générale des équations algébriques, 1779) — hence the name. The identity is the key step in the Bézout proof of Euclid's lemma (MN-THM-000006).",
   "date": "1624 / 1779",
   "publication_reference": [
    "MN-SRC-000021",
    "MN-SRC-000022",
    "MN-SRC-000023"
   ],
   "source_url": [
    "https://proofwiki.org/wiki/B%C3%A9zout%27s_Identity",
    "https://www.southampton.ac.uk/~wright/1001/bezouts-identity.html",
    "https://en.wikipedia.org/wiki/B%C3%A9zout%27s_identity"
   ],
   "formalisation_status": "formalised_and_verified",
   "verification_status": "verified",
   "human_review_status": "unreviewed",
   "status": "PROVED",
   "status_sources": [
    "MN-SRC-000021",
    "MN-SRC-000022",
    "MN-SRC-000023",
    "MN-SRC-000008"
   ],
   "status_sources_note": "PROVED rests on a university course text with a complete proof (Southampton MATH1001, Theorem 3.16) plus two independent modern expositions (ProofWiki, six proofs; Wikipedia) and the Mathlib formalisation — four sources from four distinct parties. The Two-Person, Two-Source Rule needs two; this record has four.",
   "prerequisites": [],
   "dependents": [
    "MN-THM-000006"
   ],
   "field": "Number theory",
   "technique_main": "Extended Euclidean algorithm (running Euclid's algorithm backwards)",
   "badges": [
    "human",
    "repro"
   ],
   "badgeLabels": [
    "Human-discovered",
    "Independently reproduced"
   ],
   "checkTag": "lean",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 15: admitted (Wave 1, Bézout's Identity third, per Jake's Growth Directive) — the identity behind the Bézout proof of Euclid's lemma (MN-THM-000006 depends on it, MN-DEP-000013).",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-THM-000008",
   "legacy_id": "fermat",
   "discipline": "number theory",
   "title": "Fermat's Little Theorem",
   "informal_statement": "For any prime p and any integer a not divisible by p, a^(p−1) ≡ 1 (mod p) — raising a to the power p−1 and dividing by p always leaves remainder 1.",
   "plain": "Take 7 and 2. 2^6 = 64, and 64 divided by 7 leaves remainder 1 (63 is 9 × 7). It works for every prime and every number the prime doesn't divide: raise the number to one less than the prime, and the remainder is always 1. It's the reason the Fermat primality test works — and why, if the remainder ISN'T 1, the number definitely isn't prime.",
   "formal_statement": "∀ (p : ℕ) [Fact p.Prime] {a : ZMod p}, a ≠ 0 → a ^ (p - 1) = 1",
   "definitions": [
    {
     "term": "prime number",
     "definition": "A whole number greater than 1 whose only divisors are 1 and itself.",
     "source_id": "MN-SRC-000026"
    },
    {
     "term": "congruence modulo p",
     "definition": "Two numbers leave the same remainder when divided by p — written a ≡ b (mod p).",
     "source_id": "MN-SRC-000024"
    }
   ],
   "assumptions": [],
   "difficulty": "intermediate",
   "level": 3,
   "author": [
    "MN-CON-000008",
    "MN-CON-000003"
   ],
   "author_note": "Pierre de Fermat stated it in a letter to Frénicle de Bessy, 18 Oct 1640, without proof; Leonhard Euler gave the first published proof in 1736 (Theorematum Quorundam ad Numeros Primos Spectantium Demonstratio, Commentarii Academiae Scientiarum Imperialis Petropolitanae 8, pp. 141–146). Leibniz had virtually the same proof in an unpublished manuscript from before 1683.",
   "date": "1640 / 1736",
   "publication_reference": [
    "MN-SRC-000024",
    "MN-SRC-000025",
    "MN-SRC-000026"
   ],
   "source_url": [
    "https://proofwiki.org/wiki/Fermat%27s_Little_Theorem",
    "https://en.wikipedia.org/wiki/Fermat%27s_little_theorem",
    "https://kconrad.math.uconn.edu/blurbs/ugradnumthy/fermatlittletheorem.pdf"
   ],
   "formalisation_status": "formalised_and_verified",
   "verification_status": "verified",
   "human_review_status": "unreviewed",
   "status": "PROVED",
   "status_sources": [
    "MN-SRC-000024",
    "MN-SRC-000025",
    "MN-SRC-000026",
    "MN-SRC-000008"
   ],
   "status_sources_note": "PROVED rests on a university course text with a complete proof (Keith Conrad, UConn, Theorem 1.2 + the Ivory 1806 permutation proof) plus two independent modern expositions (ProofWiki, five proofs; Wikipedia, with the Euler 1736 citation) and the Mathlib formalisation — four sources from four distinct parties. The Two-Person, Two-Source Rule needs two; this record has four.",
   "prerequisites": [
    "MN-THM-000006"
   ],
   "dependents": [],
   "field": "Number theory",
   "technique_main": "Permutation of residues (multiplying 1..p−1 by a shuffles them)",
   "badges": [
    "human",
    "repro"
   ],
   "badgeLabels": [
    "Human-discovered",
    "Independently reproduced"
   ],
   "checkTag": "lean",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 16: admitted (Wave 1, Fermat's Little Theorem fourth, per Jake's Growth Directive) — the permutation proof uses Euclid's lemma (MN-THM-000006 is its prerequisite, MN-DEP-000015).",
     "changes": "Created."
    }
   ]
  }
 ],
 "proofs": [
  {
   "id": "MN-PRF-000001",
   "theorem_id": "MN-THM-000001",
   "title": "Euclid's construction (Elements IX.20) — the main proof",
   "route_class": "main",
   "proof": [
    "<strong>Start with any finite list of primes</strong> — say <span class='math'>p₁, p₂, …, pₙ</span>. The claim is that this list can never be complete.",
    "<strong>Multiply them all together and add 1:</strong> <span class='math'>N = p₁·p₂·…·pₙ + 1</span>.",
    "<strong>N is bigger than 1</strong>, so N has at least one prime divisor — call it <span class='math'>q</span>. (Every whole number bigger than 1 is either prime itself or built from primes.)",
    "<strong>q cannot be on the list.</strong> Every listed prime divides the product exactly, so if q were listed it would divide both the product and N — and so it would divide their difference, which is 1. No prime divides 1.",
    "<strong>So q is a prime that was not on the list.</strong> Any finite list misses at least one prime, therefore there are infinitely many primes. ∎"
   ],
   "mistakes": "A common slip is claiming N itself must be prime. It doesn't — N might be a product of new primes. The proof only needs N to have a prime divisor that isn't on the list.",
   "technique": "construction",
   "author": [
    "MN-CON-000001"
   ],
   "date": "c. 300 BCE",
   "publication_reference": [
    "MN-SRC-000001"
   ],
   "source_url": [
    "http://aleph0.clarku.edu/~djoyce/java/elements/bookIX/propIX20.html"
   ],
   "formalisation": "MN-FML-000001",
   "verification_status": "verified",
   "human_review_status": "unreviewed",
   "status": "PROVED",
   "evidence": {
    "established_proof_in_literature": {
     "value": "present",
     "evidence_ref": "MN-SRC-000001",
     "note": "Euclid's Elements, Book IX, Proposition 20 — one of the most reprinted and studied proofs in history."
    },
    "peer_reviewed_publication": {
     "value": "absent",
     "evidence_ref": null,
     "note": "Predates the modern journal system by about 2,000 years, so there is no journal peer review to point to. Its standing comes from the literature itself, not from a modern review process."
    },
    "formal_lean_verification": {
     "value": "present",
     "evidence_ref": "MN-VRF-000001",
     "note": "Formalised in Mathlib as Nat.infinite_setOfPred_prime (Mathlib/Data/Nat/PrimeFin.lean:27). Local MATHNET replay: VerifyClassics.lean type-checked it against the Mathlib v4.36.0 pre-built cache, exit 0, standard axioms only (propext, Classical.choice, Quot.sound); upstream proofs not recompiled from source. Separate from the core-Lean demonstration run shown in the Lean Centre."
    },
    "independent_reproduction": {
     "value": "present",
     "evidence_ref": "MN-PRF-000002",
     "note": "Re-proved and re-taught continuously for over two thousand years, in countless textbooks and courses. Independent routes on record: Euler's analytic proof (MN-PRF-000002) and Fürstenberg's topological proof (MN-PRF-000003)."
    },
    "ai_contribution": {
     "value": "absent",
     "evidence_ref": null,
     "note": "None in the original discovery — this is a human proof from around 300 BCE. AI formalisation of a classic like this would be translation work, not a new discovery, and none is claimed here."
    }
   },
   "ai_contribution": {
    "ai_discovery": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "Absent — human discovery, c. 300 BCE."
    },
    "ai_formalisation": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "Machine formalisation of this classic exists in the Lean/Mathlib ecosystem; that is translation of an existing proof, not a discovery."
    },
    "ai_verification": {
     "value": "evidenced",
     "agent_id": "MN-AGT-000001",
     "evidence_ref": "MN-VRF-000001",
     "note": "The local MATHNET Lean replay (VerifyClassics.lean, 5 Dec 2026) was executed by a Muse AI subagent (Banzai) — an AI-run check of existing Mathlib formalisations, not an AI discovery and not an independent human review."
    }
   },
   "ancestry_logical": [
    {
     "title": "Definition — prime number",
     "kind": "concept",
     "concept_id": "c-prime",
     "desc": "A whole number greater than 1 whose only divisors are 1 and itself. Everything starts here."
    },
    {
     "title": "Definition — divisibility",
     "kind": "concept",
     "concept_id": "c-div",
     "desc": "What it means for one number to divide another exactly, with nothing left over."
    },
    {
     "title": "Fact — every number > 1 has a prime divisor",
     "kind": "concept",
     "concept_id": "c-div",
     "desc": "Established earlier in the Elements (Book VII/VIII material in Euclid's ordering) and used as a building block."
    },
    {
     "title": "Construction — multiply the list and add 1",
     "kind": "concept",
     "concept_id": "c-prime",
     "desc": "Builds the number N that no listed prime can divide."
    },
    {
     "title": "Theorem — Infinitude of Primes",
     "kind": "theorem",
     "theorem_id": "MN-THM-000001",
     "desc": "The conclusion: no finite list of primes is complete."
    }
   ],
   "ancestry_historical": [
    {
     "when": "c. 300 BCE",
     "title": "Euclid, Elements Book IX, Proposition 20",
     "desc": "The earliest surviving traceable proof, written in Alexandria."
    },
    {
     "when": "1737",
     "title": "Euler's analytic proof",
     "desc": "Euler showed the primes must be infinite by a completely different route, using the divergence of the sum of reciprocals of the primes."
    },
    {
     "when": "1955",
     "title": "Fürstenberg's topological proof",
     "desc": "A proof using topology — evidence the result kept being re-established by new methods, in a different order from its logical building blocks."
    }
   ],
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1).",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-PRF-000002",
   "theorem_id": "MN-THM-000001",
   "title": "Euler's analytic proof (1737)",
   "route_class": "independent_route",
   "proof": [
    "Euler considered the sum 1/p over all primes. If there were only finitely many primes, that sum would settle to a finite value; Euler showed it grows without bound, so the primes cannot be finite in number. A genuinely different route — analysis instead of construction."
   ],
   "mistakes": "",
   "technique": "analytic",
   "author": [
    "MN-CON-000003"
   ],
   "date": "1737 (presented); 1744 (published)",
   "publication_reference": [
    "MN-SRC-000006"
   ],
   "source_url": [
    "https://content.ems.press/assets/public/full-texts/serials/em/70/1/12902/online/10.4171-em-268.pdf"
   ],
   "formalisation": null,
   "verification_status": "not_attempted",
   "human_review_status": "unreviewed",
   "status": "PROVED",
   "evidence": {
    "established_proof_in_literature": {
     "value": "present",
     "evidence_ref": "MN-SRC-000006",
     "note": "Euler's published work, 1737/1744."
    },
    "peer_reviewed_publication": {
     "value": "unknown",
     "evidence_ref": null,
     "note": "Peer-review status of the 18th-century academy proceedings has not been established; not counted either way."
    },
    "formal_lean_verification": {
     "value": "absent",
     "evidence_ref": null,
     "note": "No recorded Lean run for this route. The divergence result exists in the formalised analysis literature, but no MATHNET run of it is recorded — so this dimension is absent, not present."
    },
    "independent_reproduction": {
     "value": "present",
     "evidence_ref": "MN-PRF-000001",
     "note": "Independent of Euclid's route: a different method proving the same theorem."
    },
    "ai_contribution": {
     "value": "absent",
     "evidence_ref": null,
     "note": "None."
    }
   },
   "ai_contribution": {
    "ai_discovery": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "Absent — human discovery, 1737."
    },
    "ai_formalisation": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "None recorded."
    },
    "ai_verification": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "None recorded."
    }
   },
   "ancestry_logical": [
    {
     "title": "Definition of prime",
     "kind": "concept",
     "concept_id": "c-prime",
     "desc": "As in the main proof."
    },
    {
     "title": "Harmonic series behaviour",
     "kind": "text",
     "desc": "The harmonic series diverges."
    },
    {
     "title": "Product formula for the zeta function",
     "kind": "text",
     "desc": "Euler's product formula linking primes and the harmonic series."
    },
    {
     "title": "Divergence of Σ 1/p",
     "kind": "text",
     "desc": "The sum of reciprocals of the primes grows without bound."
    },
    {
     "title": "Theorem — Infinitude of Primes",
     "kind": "theorem",
     "theorem_id": "MN-THM-000001",
     "desc": "The conclusion."
    }
   ],
   "ancestry_historical": [
    {
     "when": "1737",
     "title": "Euler's analytic proof",
     "desc": "Presented to the St. Petersburg Academy, 25 April 1737."
    }
   ],
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1). Formerly prose in the prototype's alternatives list; now a first-class proof record.",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-PRF-000003",
   "theorem_id": "MN-THM-000001",
   "title": "Fürstenberg's topological proof (1955)",
   "route_class": "independent_route",
   "proof": [
    "Define a topology on the integers using arithmetic progressions as a basis. Every non-empty open set is infinite, and every arithmetic progression is both open and closed. The integers other than ±1 are the union of the sets of multiples of each prime; if there were only finitely many primes that union would be a finite union of closed sets, hence closed — but its complement {−1, +1} is finite and non-empty, so it cannot be closed. Contradiction: there are infinitely many primes."
   ],
   "mistakes": "",
   "technique": "topological",
   "author": [
    "MN-CON-000004"
   ],
   "date": "1955",
   "publication_reference": [
    "MN-SRC-000007"
   ],
   "source_url": [
    "https://www.math.auckland.ac.nz/~gauld/750-05/inftlymanyprimes.pdf"
   ],
   "formalisation": null,
   "verification_status": "not_attempted",
   "human_review_status": "unreviewed",
   "status": "PROVED",
   "evidence": {
    "established_proof_in_literature": {
     "value": "present",
     "evidence_ref": "MN-SRC-000007",
     "note": "American Mathematical Monthly 62 (1955), 353."
    },
    "peer_reviewed_publication": {
     "value": "present",
     "evidence_ref": "MN-SRC-000007",
     "note": "Published in the American Mathematical Monthly, a peer-reviewed journal."
    },
    "formal_lean_verification": {
     "value": "absent",
     "evidence_ref": null,
     "note": "No recorded Lean run for this route."
    },
    "independent_reproduction": {
     "value": "present",
     "evidence_ref": "MN-PRF-000001",
     "note": "Independent of Euclid's and Euler's routes."
    },
    "ai_contribution": {
     "value": "absent",
     "evidence_ref": null,
     "note": "None."
    }
   },
   "ai_contribution": {
    "ai_discovery": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "Absent — human discovery, 1955."
    },
    "ai_formalisation": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "None recorded."
    },
    "ai_verification": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "None recorded."
    }
   },
   "ancestry_logical": [
    {
     "title": "Definition of prime",
     "kind": "concept",
     "concept_id": "c-prime",
     "desc": "As in the main proof."
    },
    {
     "title": "Evenly spaced integer topology",
     "kind": "text",
     "desc": "Arithmetic progressions as a basis for a topology on the integers."
    },
    {
     "title": "Open and closed arithmetic progressions",
     "kind": "text",
     "desc": "Every arithmetic progression is both open and closed in this topology."
    },
    {
     "title": "Theorem — Infinitude of Primes",
     "kind": "theorem",
     "theorem_id": "MN-THM-000001",
     "desc": "The conclusion."
    }
   ],
   "ancestry_historical": [
    {
     "when": "1955",
     "title": "Fürstenberg's topological proof",
     "desc": "Published while Fürstenberg was an undergraduate at Yeshiva University."
    }
   ],
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1). Formerly prose in the prototype's alternatives list; now a first-class proof record.",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-PRF-000004",
   "theorem_id": "MN-THM-000001",
   "title": "Modern contradiction telling",
   "route_class": "variant",
   "proof": [
    "The version most textbooks teach today: suppose there are only finitely many primes, build N = (product of all of them) + 1, and derive a contradiction. Same heart as Euclid's construction, re-dressed as a proof by contradiction."
   ],
   "mistakes": "",
   "technique": "contradiction",
   "author": "unknown",
   "author_note": "Standard textbook form; no single traceable author.",
   "date": "unknown",
   "publication_reference": [
    "MN-SRC-000010"
   ],
   "source_url": [
    "https://proofwiki.org/wiki/Book:Euclid/The_Elements/Book_IX"
   ],
   "formalisation": null,
   "verification_status": "not_attempted",
   "human_review_status": "unreviewed",
   "status": "PROVED",
   "evidence": {
    "established_proof_in_literature": {
     "value": "present",
     "evidence_ref": "MN-SRC-000010",
     "note": "Standard textbook form of Euclid's argument."
    },
    "peer_reviewed_publication": {
     "value": "absent",
     "evidence_ref": null,
     "note": "Textbook literature, not a journal publication."
    },
    "formal_lean_verification": {
     "value": "absent",
     "evidence_ref": null,
     "note": "No separate formalisation of this telling recorded; the theorem's main proof is formally verified (MN-VRF-000001)."
    },
    "independent_reproduction": {
     "value": "present",
     "evidence_ref": "MN-PRF-000001",
     "note": "Reproduced in textbooks worldwide — but note this is a variant of Euclid's construction, not an independent route."
    },
    "ai_contribution": {
     "value": "absent",
     "evidence_ref": null,
     "note": "None."
    }
   },
   "ai_contribution": {
    "ai_discovery": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "Absent."
    },
    "ai_formalisation": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "None recorded."
    },
    "ai_verification": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "None recorded."
    }
   },
   "ancestry_logical": [
    {
     "title": "Definition of prime",
     "kind": "concept",
     "concept_id": "c-prime",
     "desc": "As in the main proof."
    },
    {
     "title": "Assumption of a complete finite list",
     "kind": "concept",
     "concept_id": "c-contra",
     "desc": "Suppose the list of all primes is finite."
    },
    {
     "title": "Construction of N",
     "kind": "concept",
     "concept_id": "c-prime",
     "desc": "N = (product of all of them) + 1."
    },
    {
     "title": "Contradiction",
     "kind": "concept",
     "concept_id": "c-contra",
     "desc": "N has a prime divisor not on the list."
    },
    {
     "title": "Theorem — Infinitude of Primes",
     "kind": "theorem",
     "theorem_id": "MN-THM-000001",
     "desc": "The conclusion."
    }
   ],
   "ancestry_historical": [
    {
     "when": "Modern era",
     "title": "Standard textbook telling",
     "desc": "The contradiction form becomes the version most textbooks teach."
    }
   ],
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1). Classed honestly as a variant of Euclid's construction, not an independent route — the prototype listed it as an alternative without that distinction.",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-PRF-000005",
   "theorem_id": "MN-THM-000002",
   "title": "Parity proof by contradiction — the main proof",
   "route_class": "main",
   "proof": [
    "<strong>Suppose the opposite:</strong> that <span class='math'>√2 = p/q</span> for whole numbers p and q, written in lowest terms — the fraction fully cancelled down, so p and q share no common factor.",
    "<strong>Square both sides:</strong> <span class='math'>p² = 2q²</span>. So p² is even, which forces <span class='math'>p itself to be even</span> — write p = 2r.",
    "<strong>Substitute back:</strong> <span class='math'>(2r)² = 2q²</span>, so <span class='math'>q² = 2r²</span>. By the same argument, <span class='math'>q is even too</span>.",
    "<strong>Contradiction:</strong> p and q are both even, so the fraction was never in lowest terms — it could have been cancelled by 2. That clashes with how we chose it.",
    "<strong>So the supposition was impossible.</strong> No such fraction exists, and √2 is irrational. ∎"
   ],
   "mistakes": "The proof collapses without the “lowest terms” starting point — the contradiction comes precisely from the fraction being both fully reduced and reducible by 2. Forgetting that step is the most common error.",
   "technique": "contradiction",
   "author": "unknown",
   "author_note": "Traditionally attributed to the Pythagoreans; no surviving document names the individual discoverer.",
   "date": "Earliest surviving reference in Aristotle, Prior Analytics I.23 (c. 350 BCE)",
   "publication_reference": [
    "MN-SRC-000004",
    "MN-SRC-000005"
   ],
   "source_url": [
    "http://fmwww.bc.edu/gross/MT007/NumSqrt2.html"
   ],
   "formalisation": "MN-FML-000002",
   "verification_status": "verified",
   "human_review_status": "unreviewed",
   "status": "PROVED",
   "evidence": {
    "established_proof_in_literature": {
     "value": "present",
     "evidence_ref": "MN-SRC-000005",
     "note": "Preserved as a later interpolation in the Euclidean tradition (Elements, Book X, Appendix 27); earliest surviving reference in Aristotle, Prior Analytics I.23 (c. 350 BCE); in every standard number theory text since."
    },
    "peer_reviewed_publication": {
     "value": "absent",
     "evidence_ref": null,
     "note": "Ancient result; it predates the modern journal system, so there is no peer-reviewed journal publication. Its authority is the literature record itself."
    },
    "formal_lean_verification": {
     "value": "present",
     "evidence_ref": "MN-VRF-000002",
     "note": "Formalised in Mathlib as irrational_sqrt_two (Mathlib/NumberTheory/Real/Irrational.lean:139). Local MATHNET replay: VerifyClassics.lean type-checked it against the Mathlib v4.36.0 pre-built cache, exit 0, standard axioms only (propext, Classical.choice, Quot.sound); upstream proofs not recompiled from source. Separate from the core-Lean demonstration run in the Lean Centre."
    },
    "independent_reproduction": {
     "value": "present",
     "evidence_ref": "MN-PRF-000006",
     "note": "Reproduced in textbooks and courses worldwide for centuries; one of the most re-taught proofs in mathematics. An independent route (unique factorisation) is on record as MN-PRF-000006."
    },
    "ai_contribution": {
     "value": "absent",
     "evidence_ref": null,
     "note": "None in the discovery. The author is unknown and the attribution to the Pythagoreans is traditional, not a documented byline — this record shows the author as unknown rather than guessing."
    }
   },
   "ai_contribution": {
    "ai_discovery": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "Absent — ancient human result; exact discoverer unknown."
    },
    "ai_formalisation": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "Formalised versions exist in Lean/Mathlib — translation of an existing proof, not a new discovery."
    },
    "ai_verification": {
     "value": "evidenced",
     "agent_id": "MN-AGT-000001",
     "evidence_ref": "MN-VRF-000002",
     "note": "The local MATHNET Lean replay (VerifyClassics.lean, 5 Dec 2026) was executed by a Muse AI subagent (Banzai) — an AI-run check of existing Mathlib formalisations, not an AI discovery and not an independent human review."
    }
   },
   "ancestry_logical": [
    {
     "title": "Definition — rational number",
     "kind": "concept",
     "concept_id": "c-div",
     "desc": "A number that can be written as p/q with p, q whole numbers and q ≠ 0."
    },
    {
     "title": "Definition — lowest terms",
     "kind": "concept",
     "concept_id": "c-div",
     "desc": "A fraction with no common factor left to cancel."
    },
    {
     "title": "Lemma — if p² is even, p is even",
     "kind": "concept",
     "concept_id": "c-div",
     "desc": "A parity fact proved from the definitions of even and odd."
    },
    {
     "title": "Method — proof by contradiction",
     "kind": "concept",
     "concept_id": "c-contra",
     "desc": "Assume the claim is false and show the assumption destroys itself."
    },
    {
     "title": "Theorem — √2 is irrational",
     "kind": "theorem",
     "theorem_id": "MN-THM-000002",
     "desc": "The conclusion: no fraction equals √2."
    }
   ],
   "ancestry_historical": [
    {
     "when": "Unknown date",
     "title": "Attribution to the Pythagoreans",
     "desc": "Tradition credits the Pythagorean school, but no surviving document names the individual discoverer. Shown as unknown — not guessed."
    },
    {
     "when": "c. 300 BCE",
     "title": "Euclidean tradition, Elements Book X",
     "desc": "The proof survives through the Elements tradition; the version in some editions appears as Proposition 117, whose authenticity scholars have debated — the record keeps that uncertainty visible."
    },
    {
     "when": "Modern era",
     "title": "Standard textbook proof",
     "desc": "The contradiction-and-parity proof above becomes the canonical classroom version."
    }
   ],
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1).",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-PRF-000006",
   "theorem_id": "MN-THM-000002",
   "title": "Proof using unique prime factorisation",
   "route_class": "independent_route",
   "proof": [
    "Write p² = 2q² and count how many times the prime 2 appears on each side. On the left it appears an even number of times (everything is squared), on the right an odd number of times. A number can't have both counts, so the equation is impossible. This route leans on the fundamental theorem of arithmetic — a heavier tool that was only proved much later, which is why its logical ancestry is longer even though the idea is quick."
   ],
   "mistakes": "",
   "technique": "combinatorial",
   "author": "unknown",
   "author_note": "Standard number theory argument; no single traceable author.",
   "date": "unknown",
   "publication_reference": [
    "MN-SRC-000005"
   ],
   "source_url": [
    "http://fmwww.bc.edu/gross/MT007/NumSqrt2.html"
   ],
   "formalisation": null,
   "verification_status": "not_attempted",
   "human_review_status": "unreviewed",
   "status": "PROVED",
   "evidence": {
    "established_proof_in_literature": {
     "value": "present",
     "evidence_ref": "MN-SRC-000005",
     "note": "Established in recognised literature: present (standard number theory)."
    },
    "peer_reviewed_publication": {
     "value": "absent",
     "evidence_ref": null,
     "note": "Textbook literature, not a journal publication."
    },
    "formal_lean_verification": {
     "value": "absent",
     "evidence_ref": null,
     "note": "No separate formalisation of this route recorded; the theorem's main proof is formally verified (MN-VRF-000002)."
    },
    "independent_reproduction": {
     "value": "present",
     "evidence_ref": "MN-PRF-000005",
     "note": "Independent of the parity route. Note the dependency order differs from history: unique factorisation was formalised long after the parity proof existed."
    },
    "ai_contribution": {
     "value": "absent",
     "evidence_ref": null,
     "note": "None."
    }
   },
   "ai_contribution": {
    "ai_discovery": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "Absent."
    },
    "ai_formalisation": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "None recorded."
    },
    "ai_verification": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "None recorded."
    }
   },
   "ancestry_logical": [
    {
     "title": "Definition of prime",
     "kind": "concept",
     "concept_id": "c-prime",
     "desc": "As in the primes record."
    },
    {
     "title": "Fundamental theorem of arithmetic (unique factorisation)",
     "kind": "theorem",
     "desc": "Every whole number factors uniquely into primes. Modelled as MN-THM-000005 since Cycle 13 — this dependency is no longer unmodelled.",
     "theorem_id": "MN-THM-000005"
    },
    {
     "title": "Count the factor 2 in p² = 2q²",
     "kind": "text",
     "desc": "Even count on the left, odd count on the right."
    },
    {
     "title": "Contradiction",
     "kind": "concept",
     "concept_id": "c-contra",
     "desc": "A number can't have both counts."
    },
    {
     "title": "Theorem — √2 is irrational",
     "kind": "theorem",
     "theorem_id": "MN-THM-000002",
     "desc": "The conclusion."
    }
   ],
   "ancestry_historical": [
    {
     "when": "unknown",
     "title": "Unique factorisation proof",
     "desc": "Standard number theory argument; date of first use unknown."
    }
   ],
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1). Formerly prose in the prototype's alternatives list; now a first-class proof record. Its reliance on unique factorisation is flagged as an unmodelled dependency.",
     "changes": "Created."
    },
    {
     "version": 2,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 13: admit FTA (MN-THM-000005) as theorem #5 and mint MN-VRF-000007 from the pipeline PASS run run-20261206T003638496123Z.json (23 checks, 0 failures) — closes the unmodelled unique-factorisation dependency of MN-PRF-000006 (theorem-to-theorem edge sqrt2 -> fta). Single regeneration: the two-phase staging is folded into one anchored step so the anchor's prev_* fields pin the Cycle 12 base.",
     "changes": "Changed field(s): ancestry_logical"
    }
   ]
  },
  {
   "id": "MN-PRF-000007",
   "theorem_id": "MN-THM-000003",
   "title": "Induction proof — the main proof",
   "route_class": "main",
   "proof": [
    "<strong>Base case — check n = 1:</strong> the sum is just 1, and the formula gives <span class='math'>1 × 2 / 2 = 1</span>. It works at the start.",
    "<strong>Induction step — assume it works for n = k:</strong> <span class='math'>1 + … + k = k(k + 1)/2</span>. This assumption is the “induction hypothesis”.",
    "<strong>Add the next term, k + 1, to both sides:</strong> <span class='math'>1 + … + k + (k+1) = k(k+1)/2 + (k+1)</span>.",
    "<strong>Tidy the right-hand side:</strong> <span class='math'>k(k+1)/2 + (k+1) = (k+1)(k+2)/2</span> — which is exactly the formula with n = k + 1.",
    "<strong>Conclusion:</strong> the formula holds for 1, and whenever it holds for k it holds for k + 1 — so it holds for every positive whole number n. ∎"
   ],
   "mistakes": "Skipping the base case. The induction step alone proves nothing: a chain of “if it works here it works next” needs a verified first link, or the whole chain floats.",
   "technique": "induction",
   "author": "unknown",
   "author_note": "Result known since antiquity; the induction proof is the standard modern form.",
   "date": "Unknown for the original result",
   "publication_reference": [
    "MN-SRC-000009"
   ],
   "source_url": [
    "https://www.cs.utexas.edu/~dnp/frege/the-sum-of-the-first-n-positive-integers.html"
   ],
   "formalisation": "MN-FML-000003",
   "verification_status": "verified",
   "human_review_status": "unreviewed",
   "status": "PROVED",
   "evidence": {
    "established_proof_in_literature": {
     "value": "present",
     "evidence_ref": "MN-SRC-000009",
     "note": "A standard result in recognised literature; the closed form was known in antiquity and the induction proof is the canonical modern treatment."
    },
    "peer_reviewed_publication": {
     "value": "absent",
     "evidence_ref": null,
     "note": "The result predates the modern journal system and lives in the textbook literature; there is no single peer-reviewed paper that “is” this theorem."
    },
    "formal_lean_verification": {
     "value": "present",
     "evidence_ref": "MN-VRF-000003",
     "note": "Formalised in Mathlib as Finset.sum_range_id (Mathlib/Algebra/BigOperators/Intervals.lean:185): ∑ i ∈ range (n+1), i = (n+1) * n / 2. Local MATHNET replay: VerifyClassics.lean type-checked it against the Mathlib v4.36.0 pre-built cache, exit 0, standard axioms only (propext, Classical.choice, Quot.sound); upstream proofs not recompiled from source. Separate from the core-Lean demonstration run in the Lean Centre."
    },
    "independent_reproduction": {
     "value": "present",
     "evidence_ref": "MN-PRF-000008",
     "note": "Reproduced in essentially every introductory proof course; the induction argument is a standard teaching proof. Independent routes on record: pairing (MN-PRF-000008) and the picture proof (MN-PRF-000009)."
    },
    "ai_contribution": {
     "value": "absent",
     "evidence_ref": null,
     "note": "None claimed. The original discoverer is unknown and shown as unknown; the famous classroom anecdote about the young Gauss is a story, not a traceable proof record, so it is not used as evidence here."
    }
   },
   "ai_contribution": {
    "ai_discovery": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "Absent — ancient result, discoverer unknown."
    },
    "ai_formalisation": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "Formalised in Lean/Mathlib as a library result — translation of an existing result, not a discovery."
    },
    "ai_verification": {
     "value": "evidenced",
     "agent_id": "MN-AGT-000001",
     "evidence_ref": "MN-VRF-000003",
     "note": "The local MATHNET Lean replay (VerifyClassics.lean, 5 Dec 2026) was executed by a Muse AI subagent (Banzai) — an AI-run check of existing Mathlib formalisations, not an AI discovery and not an independent human review."
    }
   },
   "ancestry_logical": [
    {
     "title": "Definition — the sum 1 + … + n",
     "kind": "concept",
     "concept_id": "c-induct",
     "desc": "What is being calculated, for a general positive whole number n."
    },
    {
     "title": "Principle — mathematical induction",
     "kind": "concept",
     "concept_id": "c-induct",
     "desc": "If a claim holds at n = 1, and holding at k forces it to hold at k + 1, it holds for all n."
    },
    {
     "title": "Base case — n = 1",
     "kind": "concept",
     "concept_id": "c-induct",
     "desc": "The first link of the chain, checked directly."
    },
    {
     "title": "Induction step — k to k + 1",
     "kind": "concept",
     "concept_id": "c-induct",
     "desc": "Pure algebra: add (k + 1) and rearrange into the formula's shape."
    },
    {
     "title": "Theorem — sum formula",
     "kind": "theorem",
     "theorem_id": "MN-THM-000003",
     "desc": "The conclusion: the formula holds for every n."
    }
   ],
   "ancestry_historical": [
    {
     "when": "Antiquity (exact date unknown)",
     "title": "The closed form is known",
     "desc": "Triangular-number results of this kind were known in the ancient world; no single traceable discoverer, so the record says unknown."
    },
    {
     "when": "17th century onwards",
     "title": "Induction becomes a named, formal method",
     "desc": "Mathematicians such as Pascal made induction an explicit, rigorous proof technique — centuries after the result itself was known. Discovery order and logical order part company here."
    },
    {
     "when": "Modern era",
     "title": "Standard first induction proof",
     "desc": "This becomes the classic first example used to teach induction."
    }
   ],
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1).",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-PRF-000008",
   "theorem_id": "MN-THM-000003",
   "title": "The pairing proof",
   "route_class": "independent_route",
   "proof": [
    "Write the sum forwards and backwards and add the two rows. Each column adds to n + 1, there are n columns, so twice the sum is n(n + 1). No induction needed — a completely different route to the same formula, resting on symmetry rather than a chain."
   ],
   "mistakes": "",
   "technique": "combinatorial",
   "author": "unknown",
   "author_note": "Standard elementary argument; no single traceable author. The young-Gauss anecdote is not used as evidence.",
   "date": "unknown",
   "publication_reference": [
    "MN-SRC-000009"
   ],
   "source_url": [
    "https://www.cs.utexas.edu/~dnp/frege/the-sum-of-the-first-n-positive-integers.html"
   ],
   "formalisation": null,
   "verification_status": "not_attempted",
   "human_review_status": "unreviewed",
   "status": "PROVED",
   "evidence": {
    "established_proof_in_literature": {
     "value": "present",
     "evidence_ref": "MN-SRC-000009",
     "note": "Established in recognised literature: present (standard elementary argument)."
    },
    "peer_reviewed_publication": {
     "value": "absent",
     "evidence_ref": null,
     "note": "Textbook literature, not a journal publication."
    },
    "formal_lean_verification": {
     "value": "absent",
     "evidence_ref": null,
     "note": "No separate formalisation of this route recorded; the theorem's main proof is formally verified (MN-VRF-000003)."
    },
    "independent_reproduction": {
     "value": "present",
     "evidence_ref": "MN-PRF-000007",
     "note": "Independent of the induction route. Its ancestry is shorter than the induction proof's — a good example of two routes with different logical foundations."
    },
    "ai_contribution": {
     "value": "absent",
     "evidence_ref": null,
     "note": "None."
    }
   },
   "ai_contribution": {
    "ai_discovery": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "Absent."
    },
    "ai_formalisation": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "None recorded."
    },
    "ai_verification": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "None recorded."
    }
   },
   "ancestry_logical": [
    {
     "title": "Definition of the sum",
     "kind": "text",
     "desc": "The sum 1 + … + n."
    },
    {
     "title": "Write it in reverse",
     "kind": "text",
     "desc": "The same sum written backwards."
    },
    {
     "title": "Pair terms (1+n), (2+(n−1)), …",
     "kind": "text",
     "desc": "Each pair totals n+1."
    },
    {
     "title": "2S = n(n+1)",
     "kind": "text",
     "desc": "Adding the two rows."
    },
    {
     "title": "Theorem — sum formula",
     "kind": "theorem",
     "theorem_id": "MN-THM-000003",
     "desc": "The conclusion."
    }
   ],
   "ancestry_historical": [
    {
     "when": "unknown",
     "title": "Pairing proof",
     "desc": "Standard elementary argument; date of first use unknown."
    }
   ],
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1). Formerly prose in the prototype's alternatives list; now a first-class proof record.",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-PRF-000009",
   "theorem_id": "MN-THM-000003",
   "title": "The picture proof (triangular numbers)",
   "route_class": "independent_route",
   "proof": [
    "Stack rows of 1, 2, 3, …, n dots into a triangle. Two copies of the triangle fit together into an n by (n + 1) rectangle, so one triangle holds n(n + 1)/2 dots. This is an illustrative geometric argument — a genuine proof idea, presented as a diagram rather than algebra."
   ],
   "mistakes": "",
   "technique": "construction",
   "author": "unknown",
   "author_note": "Standard elementary visual argument; no single traceable author.",
   "date": "unknown",
   "publication_reference": [
    "MN-SRC-000009"
   ],
   "source_url": [
    "https://www.cs.utexas.edu/~dnp/frege/the-sum-of-the-first-n-positive-integers.html"
   ],
   "formalisation": null,
   "verification_status": "not_attempted",
   "human_review_status": "unreviewed",
   "status": "PROVED",
   "evidence": {
    "established_proof_in_literature": {
     "value": "present",
     "evidence_ref": "MN-SRC-000009",
     "note": "Established as an elementary visual argument in the literature: present. Classified in MATHNET as an exact construction for this finite case, not a mere illustration — the counting is exact."
    },
    "peer_reviewed_publication": {
     "value": "absent",
     "evidence_ref": null,
     "note": "Textbook literature, not a journal publication."
    },
    "formal_lean_verification": {
     "value": "absent",
     "evidence_ref": null,
     "note": "No separate formalisation of this route recorded; the theorem's main proof is formally verified (MN-VRF-000003)."
    },
    "independent_reproduction": {
     "value": "present",
     "evidence_ref": "MN-PRF-000007",
     "note": "Independent of the induction and pairing routes."
    },
    "ai_contribution": {
     "value": "absent",
     "evidence_ref": null,
     "note": "None."
    }
   },
   "ai_contribution": {
    "ai_discovery": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "Absent."
    },
    "ai_formalisation": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "None recorded."
    },
    "ai_verification": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "None recorded."
    }
   },
   "ancestry_logical": [
    {
     "title": "Triangular arrangement of dots",
     "kind": "text",
     "desc": "Rows of 1, 2, 3, …, n dots."
    },
    {
     "title": "Two copies form a rectangle",
     "kind": "text",
     "desc": "An n by (n + 1) rectangle."
    },
    {
     "title": "Rectangle has n(n+1) dots",
     "kind": "text",
     "desc": "Exact counting."
    },
    {
     "title": "Theorem — sum formula",
     "kind": "theorem",
     "theorem_id": "MN-THM-000003",
     "desc": "One triangle has n(n+1)/2 dots."
    }
   ],
   "ancestry_historical": [
    {
     "when": "unknown",
     "title": "Picture proof",
     "desc": "Standard elementary visual argument; date of first use unknown."
    }
   ],
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1). Formerly prose in the prototype's alternatives list; now a first-class proof record.",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-PRF-000010",
   "theorem_id": "MN-THM-000004",
   "title": "Euclid's windmill proof (Elements I.47) — the main proof",
   "route_class": "main",
   "proof": [
    "<strong>Set up the figure:</strong> a right-angled triangle with squares built outward on all three sides — Euclid's famous “windmill” diagram.",
    "<strong>Draw the altitude line</strong> from the right angle straight through the square on the hypotenuse, splitting that big square into two rectangles.",
    "<strong>Show two triangles are congruent</strong> (same size and shape) using the side-angle-side criterion established earlier in Book I.",
    "<strong>Convert congruence into areas:</strong> each small square is shown to have exactly the same area as one of the two rectangles inside the big square.",
    "<strong>Add the pieces:</strong> the two small squares together fill the big square exactly — <span class='math'>a² + b² = c²</span>. ∎"
   ],
   "mistakes": "Assuming the theorem while proving it — for example, using coordinates and the distance formula, which is itself built on Pythagoras. Euclid's route carefully uses only results proved earlier in Book I.",
   "technique": "construction",
   "author": [
    "MN-CON-000001"
   ],
   "date": "c. 300 BCE",
   "publication_reference": [
    "MN-SRC-000002",
    "MN-SRC-000003"
   ],
   "source_url": [
    "https://webspace.ship.edu/mrcohe/inside-out/vu1/d_joyce/elements/bookI/propI47.html"
   ],
   "formalisation": "MN-FML-000004",
   "verification_status": "verified",
   "human_review_status": "unreviewed",
   "status": "PROVED",
   "evidence": {
    "established_proof_in_literature": {
     "value": "present",
     "evidence_ref": "MN-SRC-000002",
     "note": "Euclid's Elements, Book I, Propositions 47–48 — the capstone of Book I and one of the most famous proofs ever written."
    },
    "peer_reviewed_publication": {
     "value": "absent",
     "evidence_ref": null,
     "note": "Predates the modern journal system; its standing rests on the literature record, not journal review."
    },
    "formal_lean_verification": {
     "value": "present",
     "evidence_ref": "MN-VRF-000004",
     "note": "Formalised in Mathlib's geometry library as EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two (Mathlib/Geometry/Euclidean/Angle/Unoriented/RightAngle.lean:326): for three points in a real Euclidean space, the squared distances satisfy dist p₁ p₃² = dist p₁ p₂² + dist p₃ p₂² exactly when the angle at p₂ is π/2. A vector inner-product form (norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero, Mathlib/Analysis/InnerProductSpace/Basic.lean:579) was also type-checked. Local MATHNET replay: exit 0, standard axioms only (propext, Classical.choice, Quot.sound); upstream proofs not recompiled from source. Separate from the core-Lean demonstration run in the Lean Centre."
    },
    "independent_reproduction": {
     "value": "present",
     "evidence_ref": "MN-PRF-000011",
     "note": "Hundreds of distinct proofs have been published over the centuries — one of the most independently re-proved results in all of mathematics. Independent routes on record: rearrangement (MN-PRF-000011) and similar triangles (MN-PRF-000012)."
    },
    "ai_contribution": {
     "value": "absent",
     "evidence_ref": null,
     "note": "None in the original result. The theorem was known in several ancient cultures before Euclid; this record credits Euclid's traceable proof and shows earlier knowledge honestly rather than naming an inventor who can't be traced."
    }
   },
   "ai_contribution": {
    "ai_discovery": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "Absent — ancient human result, known in several cultures."
    },
    "ai_formalisation": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "Formalised in Lean/Mathlib geometry — translation of an existing theorem, not a discovery."
    },
    "ai_verification": {
     "value": "evidenced",
     "agent_id": "MN-AGT-000001",
     "evidence_ref": "MN-VRF-000004",
     "note": "The local MATHNET Lean replay (VerifyClassics.lean, 5 Dec 2026) was executed by a Muse AI subagent (Banzai) — an AI-run check of existing Mathlib formalisations, not an AI discovery and not an independent human review."
    }
   },
   "ancestry_logical": [
    {
     "title": "Definitions — right angle, square, area",
     "kind": "concept",
     "concept_id": "c-right",
     "desc": "Book I's opening definitions: what a right angle is, and what “the square on a side” means."
    },
    {
     "title": "Earlier Book I results — congruence criteria",
     "kind": "concept",
     "concept_id": "c-right",
     "desc": "Side-angle-side congruence (I.4) and related results, proved before this point in the book."
    },
    {
     "title": "Earlier Book I results — parallelograms and areas",
     "kind": "concept",
     "concept_id": "c-right",
     "desc": "Results on equal areas (I.35–I.41) that let Euclid trade shapes for areas."
    },
    {
     "title": "Construction — the windmill figure",
     "kind": "concept",
     "concept_id": "c-right",
     "desc": "Squares on all three sides, plus the line splitting the hypotenuse square."
    },
    {
     "title": "Theorem — I.47, a² + b² = c²",
     "kind": "theorem",
     "theorem_id": "MN-THM-000004",
     "desc": "The conclusion, placed by Euclid as the capstone of Book I precisely because so much of the book feeds into it."
    }
   ],
   "ancestry_historical": [
    {
     "when": "Before Euclid (dates vary by culture)",
     "title": "The relationship is known and used",
     "desc": "Several ancient cultures knew and used the relationship for practical measurement. Specific claims are hard to trace to a single document, so this record doesn't pin the discovery on one person or date."
    },
    {
     "when": "c. 300 BCE",
     "title": "Euclid, Elements Book I, Proposition 47",
     "desc": "The earliest surviving complete, traceable proof in the Euclidean record."
    },
    {
     "when": "Later centuries",
     "title": "Hundreds of alternative proofs",
     "desc": "Rearrangement, similarity and algebraic proofs accumulate — the theorem becomes the most re-proved result in the collection."
    }
   ],
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1).",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-PRF-000011",
   "theorem_id": "MN-THM-000004",
   "title": "The rearrangement (dissection) proof",
   "route_class": "independent_route",
   "proof": [
    "Take four copies of the triangle and arrange them inside a square of side a + b, leaving a tilted square of area c² in the middle. Rearrange the same four triangles and the leftover area is a² + b² instead. Same pieces, same total — so c² = a² + b². Its ancestry rests on area conservation, not on Euclid's congruence chain."
   ],
   "mistakes": "",
   "technique": "construction",
   "author": "unknown",
   "author_note": "Classic dissection argument; no single traceable author.",
   "date": "unknown",
   "publication_reference": [
    "MN-SRC-000002"
   ],
   "source_url": [
    "https://webspace.ship.edu/mrcohe/inside-out/vu1/d_joyce/elements/bookI/propI47.html"
   ],
   "formalisation": null,
   "verification_status": "not_attempted",
   "human_review_status": "unreviewed",
   "status": "PROVED",
   "evidence": {
    "established_proof_in_literature": {
     "value": "present",
     "evidence_ref": "MN-SRC-000002",
     "note": "Established in recognised literature: present (a classic dissection argument, presented in many sources). Independent reproduction: present. Classified here as an exact construction — the area bookkeeping is exact, not approximate."
    },
    "peer_reviewed_publication": {
     "value": "absent",
     "evidence_ref": null,
     "note": "Textbook literature, not a journal publication."
    },
    "formal_lean_verification": {
     "value": "absent",
     "evidence_ref": null,
     "note": "No separate formalisation of this route recorded; the theorem's main proof is formally verified (MN-VRF-000004)."
    },
    "independent_reproduction": {
     "value": "present",
     "evidence_ref": "MN-PRF-000010",
     "note": "Independent of Euclid's windmill route."
    },
    "ai_contribution": {
     "value": "absent",
     "evidence_ref": null,
     "note": "None."
    }
   },
   "ai_contribution": {
    "ai_discovery": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "Absent."
    },
    "ai_formalisation": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "None recorded."
    },
    "ai_verification": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "None recorded."
    }
   },
   "ancestry_logical": [
    {
     "title": "Area of a square",
     "kind": "concept",
     "concept_id": "c-right",
     "desc": "Area bookkeeping."
    },
    {
     "title": "Four congruent copies of the triangle",
     "kind": "text",
     "desc": "Arranged inside a square of side a + b."
    },
    {
     "title": "Two arrangements with equal leftover area",
     "kind": "text",
     "desc": "First arrangement leaves c²; second leaves a² + b²."
    },
    {
     "title": "Theorem — a² + b² = c²",
     "kind": "theorem",
     "theorem_id": "MN-THM-000004",
     "desc": "The conclusion."
    }
   ],
   "ancestry_historical": [
    {
     "when": "unknown",
     "title": "Rearrangement proof",
     "desc": "Classic dissection argument; date of first use unknown."
    }
   ],
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1). Formerly prose in the prototype's alternatives list; now a first-class proof record.",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-PRF-000012",
   "theorem_id": "MN-THM-000004",
   "title": "The similar-triangles proof",
   "route_class": "independent_route",
   "proof": [
    "Drop a perpendicular from the right angle to the hypotenuse. It splits the triangle into two smaller triangles, each similar to the original. Writing the proportions out and adding gives a² + b² = c². Short and algebraic, but it rests on the theory of similarity, which Euclid only develops in Book VI — so logically it depends on more machinery than I.47, even though it reads more simply."
   ],
   "mistakes": "",
   "technique": "analytic",
   "author": "unknown",
   "author_note": "Standard proof; no single traceable author.",
   "date": "unknown",
   "publication_reference": [
    "MN-SRC-000002"
   ],
   "source_url": [
    "https://webspace.ship.edu/mrcohe/inside-out/vu1/d_joyce/elements/bookI/propI47.html"
   ],
   "formalisation": null,
   "verification_status": "not_attempted",
   "human_review_status": "unreviewed",
   "status": "PROVED",
   "evidence": {
    "established_proof_in_literature": {
     "value": "present",
     "evidence_ref": "MN-SRC-000002",
     "note": "Established in recognised literature: present (standard proof). Independent reproduction: present. A clear case where the simpler-looking route has the deeper logical ancestry."
    },
    "peer_reviewed_publication": {
     "value": "absent",
     "evidence_ref": null,
     "note": "Textbook literature, not a journal publication."
    },
    "formal_lean_verification": {
     "value": "absent",
     "evidence_ref": null,
     "note": "No separate formalisation of this route recorded; the theorem's main proof is formally verified (MN-VRF-000004)."
    },
    "independent_reproduction": {
     "value": "present",
     "evidence_ref": "MN-PRF-000010",
     "note": "Independent of Euclid's windmill route."
    },
    "ai_contribution": {
     "value": "absent",
     "evidence_ref": null,
     "note": "None."
    }
   },
   "ai_contribution": {
    "ai_discovery": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "Absent."
    },
    "ai_formalisation": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "None recorded."
    },
    "ai_verification": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "None recorded."
    }
   },
   "ancestry_logical": [
    {
     "title": "Definition of similar triangles",
     "kind": "text",
     "desc": "Euclid's Book VI theory of similarity. NOTE: Book VI similarity theory is NOT a record in the collection — it is an unmodelled dependency. See model README gap note."
    },
    {
     "title": "Altitude to the hypotenuse",
     "kind": "text",
     "desc": "Drops a perpendicular from the right angle."
    },
    {
     "title": "Two similarity relations",
     "kind": "text",
     "desc": "Each smaller triangle is similar to the original."
    },
    {
     "title": "Add the relations",
     "kind": "text",
     "desc": "Writing the proportions out and adding."
    },
    {
     "title": "Theorem — a² + b² = c²",
     "kind": "theorem",
     "theorem_id": "MN-THM-000004",
     "desc": "The conclusion."
    }
   ],
   "ancestry_historical": [
    {
     "when": "unknown",
     "title": "Similar-triangles proof",
     "desc": "Standard proof; date of first use unknown."
    }
   ],
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1). Formerly prose in the prototype's alternatives list; now a first-class proof record. Its reliance on Book VI similarity theory is flagged as an unmodelled dependency.",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-PRF-000013",
   "theorem_id": "MN-THM-000005",
   "title": "Gauss's proof (Disquisitiones §16) — the main proof",
   "route_class": "main",
   "proof": [
    "<strong>Every whole number can be broken into primes.</strong> That part is easy: keep splitting a number into smaller factors until nothing splits any more — what is left must be prime.",
    "<strong>The hard part is showing there is only one way.</strong> Gauss himself warns that uniqueness is usually just assumed without proof — <span class='math'>'perperam plerumque supponitur tacite'</span> (wrongly taken for granted in silence).",
    "<strong>Suppose a number A had two different prime factorisations.</strong> No new prime can appear in the second one: any prime dividing A must already divide it by the first factorisation (Euclid IX.14). And no prime from the first can be missing from the second, or A would not be divisible by it at all.",
    "<strong>So the two factorisations can only differ in how many times some prime appears.</strong> Say the prime p appears m times in one and n times in the other, with m &gt; n. Cancel p n times from both sides.",
    "<strong>Now one side still contains p and the other does not.</strong> But both sides equal the same number A divided by p<sup>n</sup> — and a number either is divisible by p or it is not. Contradiction. So the two factorisations were the same all along. ∎"
   ],
   "mistakes": "The classic slip is treating uniqueness as obvious — it is the whole theorem. Existence (a number CAN be factored into primes) is straightforward; uniqueness needs Euclid's lemma (VII.30), and Gauss's proof is the first to spell that out.",
   "technique": "contradiction",
   "author": [
    "MN-CON-000005"
   ],
   "author_note": "Gauss's proof, Disquisitiones Arithmeticae §16 (1801), building on Euclid's lemma (Elements VII.30) and IX.14. Euclid proved the pieces; Gauss assembled the first explicit full proof of uniqueness.",
   "date": "1801",
   "publication_reference": [
    "MN-SRC-000016"
   ],
   "source_url": [
    "https://ancientlibrary.net/carl-friedrich-gauss-disquisitiones-arithmeticae-sectiones-iii/2/"
   ],
   "formalisation": "MN-FML-000006",
   "verification_status": "verified",
   "human_review_status": "unreviewed",
   "status": "PROVED",
   "evidence": {
    "established_proof_in_literature": {
     "value": "present",
     "evidence_ref": "MN-SRC-000016",
     "note": "Gauss, Disquisitiones Arithmeticae §16 (1801) — the first explicit full proof of uniqueness, in the original Latin text."
    },
    "peer_reviewed_publication": {
     "value": "absent",
     "evidence_ref": null,
     "note": "A book, not a journal article — it predates the modern journal system, so there is no peer-reviewed journal publication. Its authority is the literature record itself."
    },
    "formal_lean_verification": {
     "value": "present",
     "evidence_ref": "MN-VRF-000007",
     "note": "Formalised in Mathlib as Nat.primeFactorsList_unique (Mathlib/Data/Nat/Factors.lean:168). Local MATHNET replay: VerifyClassics.lean type-checked it against the Mathlib v4.36.0 pre-built cache, exit 0, standard axioms only (propext, Classical.choice, Quot.sound); upstream proofs not recompiled from source. Separate from the core-Lean demonstration run shown in the Lean Centre."
    },
    "independent_reproduction": {
     "value": "present",
     "evidence_ref": "MN-SRC-000018",
     "note": "Euclid's Elements IX.14 (c. 300 BCE) proves the same uniqueness for least multiples, by a different route — an independent ancient reproduction of the result, two thousand years before Gauss."
    },
    "ai_contribution": {
     "value": "absent",
     "evidence_ref": null,
     "note": "None in the discovery — this is a human proof from 1801, built on Euclid. AI formalisation of a classic like this would be translation work, not a new discovery, and none is claimed here."
    }
   },
   "ai_contribution": {
    "ai_discovery": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "Absent — human discovery, 1801 (Euclid's pieces c. 300 BCE)."
    },
    "ai_formalisation": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "Formalised versions exist in Lean/Mathlib — translation of an existing proof, not a new discovery."
    },
    "ai_verification": {
     "value": "evidenced",
     "agent_id": "MN-AGT-000001",
     "evidence_ref": "MN-VRF-000007",
     "note": "The local MATHNET Lean replay (VerifyClassics.lean, 6 Dec 2026) was executed by a Muse AI subagent (Banzai) — an AI-run check of existing Mathlib formalisations, not an AI discovery and not an independent human review."
    }
   },
   "ancestry_logical": [
    {
     "title": "Definition — prime number",
     "kind": "concept",
     "concept_id": "c-prime",
     "desc": "A whole number greater than 1 whose only divisors are 1 and itself."
    },
    {
     "title": "Definition — divisibility",
     "kind": "concept",
     "concept_id": "c-div",
     "desc": "What it means for one number to divide another exactly, with nothing left over."
    },
    {
     "title": "Lemma — Euclid's lemma (Elements VII.30)",
     "kind": "theorem",
     "desc": "If a prime divides a product, it divides one of the factors. Admitted as a theorem record in this model in Cycle 14 (MN-THM-000006) — the lemma behind FTA's uniqueness proof.",
     "theorem_id": "MN-THM-000006"
    },
    {
     "title": "Method — proof by contradiction",
     "kind": "concept",
     "concept_id": "c-contra",
     "desc": "Assume two different factorisations exist and show the assumption destroys itself."
    },
    {
     "title": "Theorem — Fundamental Theorem of Arithmetic",
     "kind": "theorem",
     "theorem_id": "MN-THM-000005",
     "desc": "The conclusion: every whole number factors into primes in exactly one way, up to order."
    }
   ],
   "ancestry_historical": [
    {
     "when": "c. 300 BCE",
     "title": "Euclid, Elements VII.30 and IX.14",
     "desc": "Euclid proves the lemma (a prime dividing a product divides a factor) and uniqueness for least multiples — the pieces of the theorem."
    },
    {
     "when": "1801",
     "title": "Gauss, Disquisitiones Arithmeticae §16",
     "desc": "Gauss gives the first explicit full statement and proof of uniqueness for every composite number."
    },
    {
     "when": "Modern era",
     "title": "Standard textbook theorem",
     "desc": "The fundamental theorem of arithmetic becomes the opening theorem of every number theory course."
    }
   ],
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 13: admitted with FTA (MN-THM-000005) — Gauss §16, the main proof.",
     "changes": "Created."
    },
    {
     "version": 2,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 14: admit Euclid's Lemma (MN-THM-000006) as theorem #6 + FTA data fixes per Gemini Cycle 14 verdict (a)1-(a)2 (VRF-000007 duration 13.3->18.1; THM-000005 dependents []->[MN-THM-000002]) + T13f prerequisites/dependents symmetry check",
     "changes": "Changed field(s): ancestry_logical"
    }
   ]
  },
  {
   "id": "MN-PRF-000014",
   "theorem_id": "MN-THM-000006",
   "title": "Euclid's proof (Elements VII.30) — the main proof",
   "route_class": "main",
   "proof": [
    "<strong>Start with two numbers multiplied together.</strong> Say A times B makes C. Now suppose a prime number D measures the product C — D divides C exactly.",
    "<strong>Suppose D does not measure A.</strong> Then D and A have nothing in common but the unit: a prime that doesn't divide a number is relatively prime to it (VII.29).",
    "<strong>Count how many times D measures C, and call that E.</strong> So D times E makes C, and A times B also makes C — the two products are equal. That means D is to A as B is to E (VII.19).",
    "<strong>But D and A are relatively prime, and relatively prime numbers are the smallest in their ratio (VII.21).</strong> And the smallest numbers measure the numbers in the same ratio the same number of times (VII.20) — so D measures B.",
    "<strong>The same argument works the other way round.</strong> If D does not measure B, it must measure A. So D measures one of A or B. ∎"
   ],
   "mistakes": "The classic slip is thinking the lemma works for any number — it doesn't. 6 divides 4 × 9 = 36, but 6 divides neither 4 nor 9. Primality is doing all the work: a prime has no divisors to hide behind, so if it divides a product it has to show up in one of the factors.",
   "technique": "case analysis",
   "author": [
    "MN-CON-000001"
   ],
   "author_note": "Euclid, Elements Book VII, Proposition 30 (c. 300 BCE), Heath translation (ed. D. E. Joyce, Clark University). The lemma is named after Euclid; it is the key step in the uniqueness proof of the fundamental theorem of arithmetic.",
   "date": "c. 300 BCE",
   "publication_reference": [
    "MN-SRC-000017"
   ],
   "source_url": [
    "http://aleph0.clarku.edu/~djoyce/elements/bookVII/propVII30.html"
   ],
   "formalisation": "MN-FML-000007",
   "verification_status": "verified",
   "human_review_status": "unreviewed",
   "status": "PROVED",
   "evidence": {
    "established_proof_in_literature": {
     "value": "present",
     "evidence_ref": "MN-SRC-000017",
     "note": "Euclid, Elements Book VII, Proposition 30 (c. 300 BCE) — the statement and proof verbatim in the Heath translation (Joyce, Clark University)."
    },
    "peer_reviewed_publication": {
     "value": "absent",
     "evidence_ref": null,
     "note": "An ancient text, not a journal article — it predates the modern journal system by two thousand years, so there is no peer-reviewed journal publication. Its authority is the literature record itself."
    },
    "formal_lean_verification": {
     "value": "present",
     "evidence_ref": "MN-VRF-000008",
     "note": "Formalised in Mathlib as Nat.Prime.dvd_mul (Mathlib/Data/Nat/Prime/Defs.lean:424). Local MATHNET replay: VerifyClassics.lean type-checked it against the Mathlib v4.36.0 pre-built cache, exit 0, standard axioms only (propext, Classical.choice, Quot.sound); upstream proofs not recompiled from source. Separate from the core-Lean demonstration run shown in the Lean Centre."
    },
    "independent_reproduction": {
     "value": "present",
     "evidence_ref": "MN-SRC-000020",
     "note": "ProofWiki's Euclid's Lemma, Proof 2, proves the same lemma by a different route — Bézout's identity (if p does not divide a, then gcd(p,a) = 1) — instead of Euclid's proportion argument (VII.19–21)."
    },
    "ai_contribution": {
     "value": "absent",
     "evidence_ref": null,
     "note": "None in the discovery — this is Euclid's proof from c. 300 BCE. AI formalisation of a classic like this would be translation work, not a new discovery, and none is claimed here."
    }
   },
   "ai_contribution": {
    "ai_discovery": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "Absent — human discovery, c. 300 BCE."
    },
    "ai_formalisation": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "Formalised versions exist in Lean/Mathlib — translation of an existing proof, not a new discovery."
    },
    "ai_verification": {
     "value": "evidenced",
     "agent_id": "MN-AGT-000001",
     "evidence_ref": "MN-VRF-000008",
     "note": "The local MATHNET Lean replay (VerifyClassics.lean, 6 Dec 2026) was executed by a Muse AI subagent (Banzai) — an AI-run check of existing Mathlib formalisations, not an AI discovery and not an independent human review."
    }
   },
   "ancestry_logical": [
    {
     "title": "Definition — prime number",
     "kind": "concept",
     "concept_id": "c-prime",
     "desc": "A whole number greater than 1 whose only divisors are 1 and itself."
    },
    {
     "title": "Definition — divisibility",
     "kind": "concept",
     "concept_id": "c-div",
     "desc": "What it means for one number to divide another exactly, with nothing left over."
    },
    {
     "title": "VII.29 — relative primality",
     "kind": "text",
     "desc": "Any prime is relatively prime to any number it does not measure. This is the step that turns 'D does not measure A' into 'D and A are relatively prime'."
    },
    {
     "title": "VII.19 — proportions",
     "kind": "text",
     "desc": "If D×E = A×B, then D is to A as B is to E. The product equality becomes a proportion."
    },
    {
     "title": "VII.20–21 — least ratios",
     "kind": "text",
     "desc": "Relatively prime numbers are the least in their ratio, and the least measure the numbers in the same ratio the same number of times — so D measures B."
    },
    {
     "title": "Theorem — Euclid's lemma",
     "kind": "theorem",
     "theorem_id": "MN-THM-000006",
     "desc": "The conclusion: a prime dividing a product divides one of the factors."
    }
   ],
   "ancestry_historical": [
    {
     "when": "c. 300 BCE",
     "title": "Euclid, Elements VII.30",
     "desc": "The earliest surviving statement and proof, in Alexandria."
    },
    {
     "when": "Modern era",
     "title": "Bézout's identity proof",
     "desc": "The same lemma proved by a different route — if p does not divide a, then gcd(p,a) = 1, so Bézout's identity gives xp + ya = 1, and multiplying by b shows p divides b. Recorded in ProofWiki's Euclid's Lemma (Proof 2)."
    },
    {
     "when": "Modern era",
     "title": "Standard textbook lemma",
     "desc": "Euclid's lemma becomes the opening lemma of every number theory course — the key step in proving unique prime factorisation."
    }
   ],
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 14: admitted with Euclid's Lemma (MN-THM-000006) — Euclid VII.30, the main proof.",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-PRF-000015",
   "theorem_id": "MN-THM-000007",
   "title": "The extended Euclidean algorithm — the main proof",
   "route_class": "main",
   "proof": [
    "<strong>Run Euclid's algorithm on the two numbers.</strong> Take 69 and 15. Divide: 69 = 4 × 15 + 9. Then divide 15 by the remainder 9: 15 = 1 × 9 + 6. Then 9 = 1 × 6 + 3. Then 6 = 2 × 3 + 0. The last non-zero remainder, 3, is the greatest common divisor — Euclid's algorithm guarantees it.",
    "<strong>Now work backwards, turning each remainder into a mix of the two original numbers.</strong> From the third line: 3 = 9 − 1 × 6. From the second line, 6 = 15 − 1 × 9, so 3 = 9 − (15 − 9) = 2 × 9 − 15. From the first line, 9 = 69 − 4 × 15, so 3 = 2 × (69 − 4 × 15) − 15 = 2 × 69 − 9 × 15.",
    "<strong>Every remainder is a mix of 69 and 15, because each step only adds or subtracts multiples of earlier remainders</strong> — and the earlier remainders are themselves mixes of 69 and 15. So the last non-zero remainder, the gcd, is a mix too: 3 = 69 × 2 + 15 × (−9).",
    "<strong>The same argument works for any two integers.</strong> Euclid's algorithm always stops (the remainders keep shrinking), and working backwards always expresses the last remainder — the gcd — as a combination of the two starting numbers. ∎"
   ],
   "mistakes": "The classic slip is thinking the two numbers x and y are unique — they aren't. If 3 = 69 × 2 + 15 × (−9), then also 3 = 69 × (2 + 5k) + 15 × (−9 − 23k) for any whole number k, because 69 × 5 = 15 × 23. Another slip is thinking the identity only works when the two numbers have nothing in common — it works for any two integers; the coprime case (gcd = 1) is just the special case where the mix equals 1.",
   "technique": "constructive algorithm",
   "author": [
    "MN-CON-000006",
    "MN-CON-000007"
   ],
   "author_note": "Bachet de Méziriac first noticed the identity for integers (1624); Bézout generalised it to polynomials (1779). The extended Euclidean algorithm proof is the standard textbook route (Southampton MATH1001, Theorem 3.16, and ProofWiki's Euclidean-algorithm-backwards proof).",
   "date": "1624 / 1779",
   "publication_reference": [
    "MN-SRC-000022"
   ],
   "source_url": [
    "https://www.southampton.ac.uk/~wright/1001/bezouts-identity.html"
   ],
   "formalisation": "MN-FML-000008",
   "verification_status": "verified",
   "human_review_status": "unreviewed",
   "status": "PROVED",
   "evidence": {
    "established_proof_in_literature": {
     "value": "present",
     "evidence_ref": "MN-SRC-000022",
     "note": "University of Southampton MATH1001, Theorem 3.16 — Bézout's Identity stated verbatim and proved (ideal proof via Lemmas 3.18/3.19), with the extended Euclidean algorithm computation and worked examples."
    },
    "peer_reviewed_publication": {
     "value": "absent",
     "evidence_ref": null,
     "note": "A textbook result taught in university courses and reference works, not a journal article — there is no single peer-reviewed journal publication to cite. Its authority is the literature record itself."
    },
    "formal_lean_verification": {
     "value": "present",
     "evidence_ref": "MN-VRF-000009",
     "note": "Formalised in Mathlib as Int.gcd_eq_gcd_ab (Mathlib/Data/Int/GCD.lean:172, doc comment '**Bézout's lemma**'). Local MATHNET replay: VerifyClassics.lean type-checked it against the Mathlib v4.36.0 pre-built cache, exit 0, standard axioms only (propext, Quot.sound); upstream proofs not recompiled from source. Separate from the core-Lean demonstration run shown in the Lean Centre."
    },
    "independent_reproduction": {
     "value": "present",
     "evidence_ref": "MN-SRC-000021",
     "note": "ProofWiki's Bézout's Identity gives six different proofs of the same identity — Euclidean-algorithm-backwards, smallest element, induction, ideal, coprime, Euclidean domain — several of them different routes from Southampton's ideal proof."
    },
    "ai_contribution": {
     "value": "absent",
     "evidence_ref": null,
     "note": "None in the discovery — this is a 17th/18th century result. AI formalisation of a classic like this would be translation work, not a new discovery, and none is claimed here."
    }
   },
   "ai_contribution": {
    "ai_discovery": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "Absent — human discovery, 1624 / 1779."
    },
    "ai_formalisation": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "Formalised versions exist in Lean/Mathlib — translation of an existing result, not a new discovery."
    },
    "ai_verification": {
     "value": "evidenced",
     "agent_id": "MN-AGT-000001",
     "evidence_ref": "MN-VRF-000009",
     "note": "The local MATHNET Lean replay (VerifyClassics.lean, 6 Dec 2026) was executed by a Muse AI subagent (Banzai) — an AI-run check of existing Mathlib formalisations, not an AI discovery and not an independent human review."
    }
   },
   "ancestry_logical": [
    {
     "title": "Definition — divisibility",
     "kind": "concept",
     "concept_id": "c-div",
     "desc": "What it means for one number to divide another exactly, with nothing left over."
    },
    {
     "title": "Definition — greatest common divisor",
     "kind": "text",
     "desc": "The largest whole number that divides both numbers exactly. Euclid's algorithm finds it by repeated division with remainder."
    },
    {
     "title": "Euclid's algorithm",
     "kind": "text",
     "desc": "Repeated division with remainder: the remainders keep shrinking, so the algorithm always stops, and the last non-zero remainder is the gcd."
    },
    {
     "title": "Working backwards",
     "kind": "text",
     "desc": "Each remainder is a mix of the two starting numbers, because each step only adds or subtracts multiples of earlier remainders — so the gcd is a mix too."
    },
    {
     "title": "Theorem — Bézout's identity",
     "kind": "theorem",
     "theorem_id": "MN-THM-000007",
     "desc": "The conclusion: the gcd of any two integers is an integer combination of them."
    }
   ],
   "ancestry_historical": [
    {
     "when": "1624",
     "title": "Bachet de Méziriac",
     "desc": "First noticed the identity for integers, in Problèmes plaisants et délectables."
    },
    {
     "when": "1779",
     "title": "Bézout generalises it",
     "desc": "Étienne Bézout extends the identity to polynomials, in Théorie générale des équations algébriques — hence the name."
    },
    {
     "when": "Modern era",
     "title": "The standard textbook lemma",
     "desc": "Bézout's identity becomes the opening lemma of every number theory course — the key step in proving Euclid's lemma and solving linear Diophantine equations."
    }
   ],
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 15: admitted with Bézout's Identity (MN-THM-000007) — extended Euclidean algorithm, the main proof.",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-PRF-000016",
   "theorem_id": "MN-THM-000008",
   "title": "The permutation proof — the main proof",
   "route_class": "main",
   "proof": [
    "<strong>Take a prime p and a number a that p does not divide — say p = 7 and a = 2.</strong> Look at the numbers 1, 2, 3, 4, 5, 6 (everything below 7), and multiply each by 2, taking remainders mod 7: you get 2, 4, 6, 1, 3, 5 — the same six numbers, just shuffled.",
    "<strong>They must be a shuffle.</strong> If two of them agreed mod 7, say 2x ≡ 2y, then 7 would divide 2(x−y) — and since 7 is prime and does not divide 2, Euclid's lemma forces 7 to divide (x−y), so x = y. None of them is 0 mod 7 either, for the same reason.",
    "<strong>Multiply both lists together:</strong> 1 × 2 × 3 × 4 × 5 × 6 ≡ 2^6 × (1 × 2 × 3 × 4 × 5 × 6) mod 7. The product 6! is not divisible by 7, so it can be cancelled from both sides — leaving 2^6 ≡ 1 mod 7. And 64 = 9 × 7 + 1, so it checks out.",
    "<strong>The same argument works for any prime p and any a not divisible by p:</strong> multiplying the residues 1..p−1 by a shuffles them, the products match, cancelling (p−1)! leaves a^(p−1) ≡ 1 mod p. ∎"
   ],
   "mistakes": "The classic slip is thinking the theorem says a^p ≡ 1 — it says a^(p−1) ≡ 1 (and a^p ≡ a). Another is forgetting the condition: if p divides a, then a^(p−1) ≡ 0, not 1. And the cancellation step only works because (p−1)! shares no factor with p — cancelling a factor the prime divides would be invalid.",
   "technique": "permutation / counting",
   "author": [
    "MN-CON-000008",
    "MN-CON-000003"
   ],
   "author_note": "Fermat stated the theorem in 1640 without proof; Euler gave the first published proof in 1736 (an induction on a). The permutation proof is the standard textbook route (Conrad's notes, Theorem 1.2, after Ivory 1806; ProofWiki Proof 1).",
   "date": "1640 / 1736",
   "publication_reference": [
    "MN-SRC-000026"
   ],
   "source_url": [
    "https://kconrad.math.uconn.edu/blurbs/ugradnumthy/fermatlittletheorem.pdf"
   ],
   "formalisation": "MN-FML-000009",
   "verification_status": "verified",
   "human_review_status": "unreviewed",
   "status": "PROVED",
   "evidence": {
    "established_proof_in_literature": {
     "value": "present",
     "evidence_ref": "MN-SRC-000026",
     "note": "Keith Conrad (UConn), 'Fermat's Little Theorem', Theorem 1.2 — Fermat's little theorem stated verbatim and proved by the Ivory (1806) permutation argument, with Euler's 1736 induction proof described."
    },
    "peer_reviewed_publication": {
     "value": "absent",
     "evidence_ref": null,
     "note": "A textbook result taught in university courses and reference works, not a journal article — there is no single peer-reviewed journal publication to cite. Its authority is the literature record itself."
    },
    "formal_lean_verification": {
     "value": "present",
     "evidence_ref": "MN-VRF-000010",
     "note": "Formalised in Mathlib as ZMod.pow_card_sub_one_eq_one (Mathlib/FieldTheory/Finite/Basic.lean:579, doc comment '**Fermat's Little Theorem**'). Local MATHNET replay: VerifyClassics.lean type-checked it against the Mathlib v4.36.0 pre-built cache, exit 0, standard axioms only (propext, Classical.choice, Quot.sound); upstream proofs not recompiled from source. Separate from the core-Lean demonstration run shown in the Lean Centre."
    },
    "independent_reproduction": {
     "value": "present",
     "evidence_ref": "MN-SRC-000024",
     "note": "ProofWiki's Fermat's Little Theorem gives five different proofs of the same theorem — permutation/product, Euler's theorem, group theory (Lagrange), induction (binomial theorem), group action (Burnside's lemma) — several of them different routes from Conrad's permutation proof."
    },
    "ai_contribution": {
     "value": "absent",
     "evidence_ref": null,
     "note": "None in the discovery — this is a 17th/18th century result. AI formalisation of a classic like this would be translation work, not a new discovery, and none is claimed here."
    }
   },
   "ai_contribution": {
    "ai_discovery": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "Absent — human discovery, 1640 / 1736."
    },
    "ai_formalisation": {
     "value": "none",
     "agent_id": null,
     "evidence_ref": null,
     "note": "Formalised versions exist in Lean/Mathlib — translation of an existing result, not a new discovery."
    },
    "ai_verification": {
     "value": "evidenced",
     "agent_id": "MN-AGT-000001",
     "evidence_ref": "MN-VRF-000010",
     "note": "The local MATHNET Lean replay (VerifyClassics.lean, 6 Dec 2026) was executed by a Muse AI subagent (Banzai) — an AI-run check of existing Mathlib formalisations, not an AI discovery and not an independent human review."
    }
   },
   "ancestry_logical": [
    {
     "title": "Definition — divisibility",
     "kind": "concept",
     "concept_id": "c-div",
     "desc": "What it means for one number to divide another exactly, with nothing left over."
    },
    {
     "title": "Definition — prime number",
     "kind": "concept",
     "concept_id": "c-prime",
     "desc": "A whole number greater than 1 whose only divisors are 1 and itself."
    },
    {
     "title": "Residues mod p",
     "kind": "text",
     "desc": "The numbers 1..p−1, each standing for its remainder when divided by p."
    },
    {
     "title": "Multiplying by a shuffles the residues",
     "kind": "text",
     "desc": "If 2x ≡ 2y mod 7 then 7 divides 2(x−y); Euclid's lemma (p ∤ 2) forces 7 to divide (x−y), so x = y. The multiplied residues are all different — a shuffle, not a repeat."
    },
    {
     "title": "Multiply the two lists and cancel",
     "kind": "text",
     "desc": "Both lists have the same product, so (p−1)! ≡ a^(p−1) × (p−1)! mod p; (p−1)! shares no factor with p, so it cancels, leaving a^(p−1) ≡ 1."
    },
    {
     "title": "Theorem — Fermat's little theorem",
     "kind": "theorem",
     "theorem_id": "MN-THM-000008",
     "desc": "The conclusion: for prime p and a not divisible by p, a^(p−1) ≡ 1 (mod p)."
    }
   ],
   "ancestry_historical": [
    {
     "when": "1640",
     "title": "Fermat states it",
     "desc": "Pierre de Fermat writes to Frénicle de Bessy (18 Oct 1640) that p divides a^(p−1) − 1 whenever p is prime and a is coprime to p — and says he has a proof, but sends none. No proof from Fermat survives."
    },
    {
     "when": "1736",
     "title": "Euler's first published proof",
     "desc": "Leonhard Euler publishes the first proof, by induction on a, in 'Theorematum Quorundam ad Numeros Primos Spectantium Demonstratio' (Commentarii 8, pp. 141–146). Leibniz had virtually the same proof in an unpublished manuscript from before 1683."
    },
    {
     "when": "1768",
     "title": "Lagrange's alternative proof",
     "desc": "Joseph-Louis Lagrange gives an alternative proof — the group-theoretic route that later becomes the standard one (the non-zero residues form a group of order p−1; Lagrange's theorem does the work)."
    },
    {
     "when": "Modern era",
     "title": "The primality test",
     "desc": "Fermat's little theorem becomes the basis of the Fermat primality test — if a^(p−1) ≢ 1 mod p, the number is definitely composite — and a cornerstone of elementary number theory."
    }
   ],
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 16: admitted with Fermat's Little Theorem (MN-THM-000008) — permutation proof, the main proof.",
     "changes": "Created."
    }
   ]
  }
 ],
 "formal_proofs": [
  {
   "id": "MN-FML-000001",
   "proof_id": "MN-PRF-000001",
   "lean_source": "example : { p : ℕ | Nat.Prime p }.Infinite := Nat.infinite_setOfPred_prime",
   "mathlib_declaration": "Nat.infinite_setOfPred_prime",
   "mathlib_file": "Mathlib/Data/Nat/PrimeFin.lean",
   "mathlib_line": 27,
   "mathlib_line_note": "Nat.infinite_setOf_prime is a deprecated alias of it, line 30, since 2026-07-09.",
   "lean_version": "4.36.0",
   "mathlib_version": "v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)",
   "dependencies": [
    "Mathlib v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)"
   ],
   "verification_logs": [
    "MN-VRF-000001"
   ],
   "verification_status": "verified",
   "axioms_used": [
    "propext",
    "Classical.choice",
    "Quot.sound"
   ],
   "author": [
    "MN-AGT-000001"
   ],
   "author_note": "Formalisation written by a Muse AI subagent (Banzai) as an exact application of the named Mathlib declaration — translation of an existing result, not a discovery.",
   "date": "2026-12-05",
   "status": "FORMALLY VERIFIED",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1).",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-FML-000002",
   "proof_id": "MN-PRF-000005",
   "lean_source": "example : Irrational (Real.sqrt 2) := irrational_sqrt_two",
   "mathlib_declaration": "irrational_sqrt_two",
   "mathlib_file": "Mathlib/NumberTheory/Real/Irrational.lean",
   "mathlib_line": 139,
   "lean_version": "4.36.0",
   "mathlib_version": "v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)",
   "dependencies": [
    "Mathlib v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)"
   ],
   "verification_logs": [
    "MN-VRF-000002"
   ],
   "verification_status": "verified",
   "axioms_used": [
    "propext",
    "Classical.choice",
    "Quot.sound"
   ],
   "author": [
    "MN-AGT-000001"
   ],
   "date": "2026-12-05",
   "status": "FORMALLY VERIFIED",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1).",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-FML-000003",
   "proof_id": "MN-PRF-000007",
   "lean_source": "example (n : ℕ) : (∑ i ∈ Finset.range (n + 1), i) = (n + 1) * n / 2 := Finset.sum_range_id (n + 1)",
   "mathlib_declaration": "Finset.sum_range_id",
   "mathlib_file": "Mathlib/Algebra/BigOperators/Intervals.lean",
   "mathlib_line": 185,
   "mathlib_line_note": "The doubled form Finset.sum_range_id_mul_two is the same file, line 175; it states (∑ i ∈ range n, i) * 2 = n * (n - 1) and is NOT the /2 form.",
   "lean_version": "4.36.0",
   "mathlib_version": "v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)",
   "dependencies": [
    "Mathlib v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)"
   ],
   "verification_logs": [
    "MN-VRF-000003"
   ],
   "verification_status": "verified",
   "axioms_used": [
    "propext",
    "Classical.choice",
    "Quot.sound"
   ],
   "author": [
    "MN-AGT-000001"
   ],
   "date": "2026-12-05",
   "status": "FORMALLY VERIFIED",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1).",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-FML-000004",
   "proof_id": "MN-PRF-000010",
   "lean_source": "example {V P : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V] [MetricSpace P] [NormedAddTorsor V P] (p₁ p₂ p₃ : P) : dist p₁ p₃ * dist p₁ p₃ = dist p₁ p₂ * dist p₁ p₂ + dist p₃ p₂ * dist p₃ p₂ ↔ EuclideanGeometry.angle p₁ p₂ p₃ = Real.pi / 2 := EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two p₁ p₂ p₃",
   "mathlib_declaration": "EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two",
   "mathlib_file": "Mathlib/Geometry/Euclidean/Angle/Unoriented/RightAngle.lean",
   "mathlib_line": 326,
   "lean_version": "4.36.0",
   "mathlib_version": "v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)",
   "dependencies": [
    "Mathlib v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)"
   ],
   "verification_logs": [
    "MN-VRF-000004"
   ],
   "verification_status": "verified",
   "axioms_used": [
    "propext",
    "Classical.choice",
    "Quot.sound"
   ],
   "author": [
    "MN-AGT-000001"
   ],
   "date": "2026-12-05",
   "status": "FORMALLY VERIFIED",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1). Geometry iff form; real Euclidean space, not just a plane.",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-FML-000005",
   "proof_id": "MN-PRF-000010",
   "lean_source": "example {𝕜 E : Type*} [RCLike 𝕜] [SeminormedAddCommGroup E] [InnerProductSpace 𝕜 E] (x y : E) (h : inner 𝕜 x y = 0) : ‖x + y‖ * ‖x + y‖ = ‖x‖ * ‖x‖ + ‖y‖ * ‖y‖ := norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero x y h",
   "mathlib_declaration": "norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero",
   "mathlib_file": "Mathlib/Analysis/InnerProductSpace/Basic.lean",
   "mathlib_line": 579,
   "mathlib_line_note": "Mathlib doc comment: 'Pythagorean theorem, vector inner product form.' Hypothesis written as inner 𝕜 x y = 0 because the ⟨x, y⟩ notation is scoped.",
   "lean_version": "4.36.0",
   "mathlib_version": "v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)",
   "dependencies": [
    "Mathlib v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)"
   ],
   "verification_logs": [
    "MN-VRF-000005"
   ],
   "verification_status": "verified",
   "axioms_used": [
    "propext",
    "Classical.choice",
    "Quot.sound"
   ],
   "author": [
    "MN-AGT-000001"
   ],
   "date": "2026-12-05",
   "status": "FORMALLY VERIFIED",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1). Vector inner-product form, kept alongside the geometry iff form.",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-FML-000006",
   "proof_id": "MN-PRF-000013",
   "lean_source": "example {n : ℕ} {l : List ℕ} (h₁ : List.prod l = n) (h₂ : ∀ p ∈ l, Nat.Prime p) : List.Perm l (Nat.primeFactorsList n) := Nat.primeFactorsList_unique h₁ h₂",
   "mathlib_declaration": "Nat.primeFactorsList_unique",
   "mathlib_file": "Mathlib/Data/Nat/Factors.lean",
   "mathlib_line": 168,
   "mathlib_line_note": "Doc comment directly above it reads \"**Fundamental theorem of arithmetic**\".",
   "lean_version": "4.36.0",
   "mathlib_version": "v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)",
   "dependencies": [
    "Mathlib v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)"
   ],
   "verification_logs": [
    "MN-VRF-000007"
   ],
   "verification_status": "verified",
   "axioms_used": [
    "propext",
    "Classical.choice",
    "Quot.sound"
   ],
   "author": [
    "MN-AGT-000001"
   ],
   "author_note": "Formalisation written by a Muse AI subagent (Banzai) as an exact application of the named Mathlib declaration — translation of an existing result, not a discovery.",
   "date": "2026-12-06",
   "status": "FORMALLY VERIFIED",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 13: admitted with FTA (MN-THM-000005) — exact application of Nat.primeFactorsList_unique.",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-FML-000007",
   "proof_id": "MN-PRF-000014",
   "lean_source": "example {p m n : ℕ} (pp : Nat.Prime p) (h : p ∣ m * n) : p ∣ m ∨ p ∣ n := (Nat.Prime.dvd_mul pp).1 h",
   "mathlib_declaration": "Nat.Prime.dvd_mul",
   "mathlib_file": "Mathlib/Data/Nat/Prime/Defs.lean",
   "mathlib_line": 424,
   "mathlib_line_note": "No doc comment directly above it — the theorem follows Prime.coprime_iff_not_dvd with a blank line.",
   "lean_version": "4.36.0",
   "mathlib_version": "v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)",
   "dependencies": [
    "Mathlib v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)"
   ],
   "verification_logs": [
    "MN-VRF-000008"
   ],
   "verification_status": "verified",
   "axioms_used": [
    "propext",
    "Classical.choice",
    "Quot.sound"
   ],
   "author": [
    "MN-AGT-000001"
   ],
   "author_note": "Formalisation written by a Muse AI subagent (Banzai) as an exact application of the named Mathlib declaration — translation of an existing result, not a discovery.",
   "date": "2026-12-06",
   "status": "FORMALLY VERIFIED",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 14: admitted with Euclid's Lemma (MN-THM-000006) — exact application of Nat.Prime.dvd_mul.",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-FML-000008",
   "proof_id": "MN-PRF-000015",
   "lean_source": "example (x y : ℤ) : (Int.gcd x y : ℤ) = x * Int.gcdA x y + y * Int.gcdB x y := Int.gcd_eq_gcd_ab x y",
   "mathlib_declaration": "Int.gcd_eq_gcd_ab",
   "mathlib_file": "Mathlib/Data/Int/GCD.lean",
   "mathlib_line": 172,
   "mathlib_line_note": "The doc comment directly above it reads '**Bézout's lemma**'. The Nat form, Nat.gcd_eq_gcd_ab, is the same file line 124 — NOT the declaration used here; the ℤ form at line 172 is Int.gcd_eq_gcd_ab.",
   "lean_version": "4.36.0",
   "mathlib_version": "v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)",
   "dependencies": [
    "Mathlib v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)"
   ],
   "verification_logs": [
    "MN-VRF-000009"
   ],
   "verification_status": "verified",
   "axioms_used": [
    "propext",
    "Quot.sound"
   ],
   "author": [
    "MN-AGT-000001"
   ],
   "author_note": "Formalisation written by a Muse AI subagent (Banzai) as an exact application of the named Mathlib declaration — translation of an existing result, not a discovery.",
   "date": "2026-12-06",
   "status": "FORMALLY VERIFIED",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 15: admitted with Bézout's Identity (MN-THM-000007) — exact application of Int.gcd_eq_gcd_ab.",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-FML-000009",
   "proof_id": "MN-PRF-000016",
   "lean_source": "example (p : ℕ) [Fact p.Prime] (a : ZMod p) (ha : a ≠ 0) : a ^ (p - 1) = 1 := ZMod.pow_card_sub_one_eq_one ha",
   "mathlib_declaration": "ZMod.pow_card_sub_one_eq_one",
   "mathlib_file": "Mathlib/FieldTheory/Finite/Basic.lean",
   "mathlib_line": 579,
   "mathlib_line_note": "The doc comment directly above it reads '**Fermat's Little Theorem**'. The companion ZMod.pow_card, same file line 556, is the corollary form x^p = x ('A variation on Fermat's little theorem') — NOT the declaration used; and FiniteField.pow_card_sub_one_eq_one, same file line 218, is the general finite-field version, not the ZMod statement.",
   "lean_version": "4.36.0",
   "mathlib_version": "v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)",
   "dependencies": [
    "Mathlib v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)"
   ],
   "verification_logs": [
    "MN-VRF-000010"
   ],
   "verification_status": "verified",
   "axioms_used": [
    "propext",
    "Classical.choice",
    "Quot.sound"
   ],
   "author": [
    "MN-AGT-000001"
   ],
   "author_note": "Formalisation written by a Muse AI subagent (Banzai) as an exact application of the named Mathlib declaration — translation of an existing result, not a discovery.",
   "date": "2026-12-06",
   "status": "FORMALLY VERIFIED",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 16: admitted with Fermat's Little Theorem (MN-THM-000008) — exact application of ZMod.pow_card_sub_one_eq_one.",
     "changes": "Created."
    }
   ]
  }
 ],
 "verification_runs": [
  {
   "id": "MN-VRF-000001",
   "formal_proof_id": "MN-FML-000001",
   "formal_proof_version": 1,
   "environment": {
    "lean_toolchain": "4.36.0",
    "mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
    "manifest": "VerifyClassics.lean, SHA-256 ad407d7b1531ed2e4e88b365fbf8bd045268c0411b3363822bcaeaa8ae1c8bbf",
    "worker": "local MATHNET replay, Muse AI subagent (Banzai)"
   },
   "build_result": "success",
   "axioms": [
    "propext",
    "Classical.choice",
    "Quot.sound"
   ],
   "assumptions": [],
   "log": "lake env lean Leantest/VerifyClassics.lean, exit 0 (~17:46 UTC 5 Dec 2026); lake build Leantest.VerifyClassics, exit 0, 4,709 jobs (~17:47 UTC). Full logs in 03-lean-test.md §6.3–§6.4. Boundary: type-checked against the Mathlib v4.36.0 pre-built .olean cache; upstream proofs not recompiled from source.",
   "log_hash": "not recorded as a separate hash — see 03-lean-test.md §6 for the full logs",
   "timestamp": "2026-12-05T17:46:00Z",
   "worker_id": "muse-subagent-banzai",
   "duration_seconds": 55.8,
   "status": "FORMALLY VERIFIED",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1). Revision history added Cycle 6: MN-VRF records previously carried none, contrary to spec §3.1.",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-VRF-000002",
   "formal_proof_id": "MN-FML-000002",
   "formal_proof_version": 1,
   "environment": {
    "lean_toolchain": "4.36.0",
    "mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
    "manifest": "VerifyClassics.lean, SHA-256 ad407d7b1531ed2e4e88b365fbf8bd045268c0411b3363822bcaeaa8ae1c8bbf",
    "worker": "local MATHNET replay, Muse AI subagent (Banzai)"
   },
   "build_result": "success",
   "axioms": [
    "propext",
    "Classical.choice",
    "Quot.sound"
   ],
   "assumptions": [],
   "log": "Same run as MN-VRF-000001 (all five declarations type-checked in one VerifyClassics.lean run).",
   "log_hash": "not recorded as a separate hash — see 03-lean-test.md §6",
   "timestamp": "2026-12-05T17:46:00Z",
   "worker_id": "muse-subagent-banzai",
   "duration_seconds": 55.8,
   "status": "FORMALLY VERIFIED",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1). Revision history added Cycle 6: MN-VRF records previously carried none, contrary to spec §3.1.",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-VRF-000003",
   "formal_proof_id": "MN-FML-000003",
   "formal_proof_version": 1,
   "environment": {
    "lean_toolchain": "4.36.0",
    "mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
    "manifest": "VerifyClassics.lean, SHA-256 ad407d7b1531ed2e4e88b365fbf8bd045268c0411b3363822bcaeaa8ae1c8bbf",
    "worker": "local MATHNET replay, Muse AI subagent (Banzai)"
   },
   "build_result": "success",
   "axioms": [
    "propext",
    "Classical.choice",
    "Quot.sound"
   ],
   "assumptions": [],
   "log": "Same run as MN-VRF-000001 (all five declarations type-checked in one VerifyClassics.lean run).",
   "log_hash": "not recorded as a separate hash — see 03-lean-test.md §6",
   "timestamp": "2026-12-05T17:46:00Z",
   "worker_id": "muse-subagent-banzai",
   "duration_seconds": 55.8,
   "status": "FORMALLY VERIFIED",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1). Revision history added Cycle 6: MN-VRF records previously carried none, contrary to spec §3.1.",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-VRF-000004",
   "formal_proof_id": "MN-FML-000004",
   "formal_proof_version": 1,
   "environment": {
    "lean_toolchain": "4.36.0",
    "mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
    "manifest": "VerifyClassics.lean, SHA-256 ad407d7b1531ed2e4e88b365fbf8bd045268c0411b3363822bcaeaa8ae1c8bbf",
    "worker": "local MATHNET replay, Muse AI subagent (Banzai)"
   },
   "build_result": "success",
   "axioms": [
    "propext",
    "Classical.choice",
    "Quot.sound"
   ],
   "assumptions": [],
   "log": "Same run as MN-VRF-000001 (all five declarations type-checked in one VerifyClassics.lean run).",
   "log_hash": "not recorded as a separate hash — see 03-lean-test.md §6",
   "timestamp": "2026-12-05T17:46:00Z",
   "worker_id": "muse-subagent-banzai",
   "duration_seconds": 55.8,
   "status": "FORMALLY VERIFIED",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1). Revision history added Cycle 6: MN-VRF records previously carried none, contrary to spec §3.1.",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-VRF-000005",
   "formal_proof_id": "MN-FML-000005",
   "formal_proof_version": 1,
   "environment": {
    "lean_toolchain": "4.36.0",
    "mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
    "manifest": "VerifyClassics.lean, SHA-256 ad407d7b1531ed2e4e88b365fbf8bd045268c0411b3363822bcaeaa8ae1c8bbf",
    "worker": "local MATHNET replay, Muse AI subagent (Banzai)"
   },
   "build_result": "success",
   "axioms": [
    "propext",
    "Classical.choice",
    "Quot.sound"
   ],
   "assumptions": [],
   "log": "Same run as MN-VRF-000001 (all five declarations type-checked in one VerifyClassics.lean run).",
   "log_hash": "not recorded as a separate hash — see 03-lean-test.md §6",
   "timestamp": "2026-12-05T17:46:00Z",
   "worker_id": "muse-subagent-banzai",
   "duration_seconds": 55.8,
   "status": "FORMALLY VERIFIED",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1). Revision history added Cycle 6: MN-VRF records previously carried none, contrary to spec §3.1.",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-VRF-000006",
   "formal_proof_id": null,
   "formal_proof_version": 0,
   "environment": {
    "lean_toolchain": "4.36.0",
    "mathlib_rev": "none — core Lean only, no Mathlib",
    "manifest": "Test.lean (four trivial core-Lean smoke-test theorems)",
    "worker": "local run, Muse AI subagent (Banzai)"
   },
   "build_result": "success",
   "axioms": [],
   "assumptions": [],
   "log": "lean Test.lean, exit 0, 5 Dec 2026 16:35:58 UTC; lake build 11/11 jobs, exit 0. Full record in 03-lean-test.md §2. This run proves only the four smoke-test lemmas (2+2=4, 3 ∣ 12, a+b=b+a, 1+2+3=6) — it is NOT a verification of any collection theorem.",
   "log_hash": "not recorded as a separate hash — see 03-lean-test.md §2",
   "timestamp": "2026-12-05T16:35:58Z",
   "worker_id": "muse-subagent-banzai",
   "duration_seconds": 0,
   "status": "FORMALLY VERIFIED",
   "note": "Kept as a separate run record so the smoke test is never confused with the VerifyClassics runs (MN-VRF-000001–000005).",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1). Revision history added Cycle 6: MN-VRF records previously carried none, contrary to spec §3.1.",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-VRF-000007",
   "formal_proof_id": "MN-FML-000006",
   "formal_proof_version": 1,
   "environment": {
    "lean_toolchain": "4.36.0",
    "mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
    "manifest": "VerifyClassics.lean, SHA-256 e18b33fa31ab27e0162a549c56f7dc7d0bf00e65575cd6caa962c800303e7c04",
    "worker": "local MATHNET replay, Muse AI subagent (Banzai)"
   },
   "build_result": "success",
   "axioms": [
    "propext",
    "Classical.choice",
    "Quot.sound"
   ],
   "assumptions": [],
   "log": "Cycle 13 pipeline run run-20261206T003638496123Z.json (SHA-256 ff1ecfaa2ba0…): PASS, 23 checks, 0 failures. VerifyClassics.lean exit 0 in 18.1s; all six declarations type-checked against the Mathlib v4.36.0 pre-built .olean cache, including the new Nat.primeFactorsList_unique (FTA) with axioms [propext, Classical.choice, Quot.sound] only. Upstream proofs not recompiled from source. Run record in lean-test/runs/run-20261206T003638496123Z.json (+ latest.json, byte-identical).",
   "log_hash": "not recorded as a separate hash — see lean-test/runs/run-20261206T003638496123Z.json",
   "timestamp": "2026-12-06T00:36:38Z",
   "worker_id": "muse-subagent-banzai",
   "duration_seconds": 18.1,
   "status": "FORMALLY VERIFIED",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 13: minted from the pipeline PASS run run-20261206T003638496123Z.json — the material event that admitted FTA (MN-THM-000005). Manual operator mint: the pipeline never mints and never edits the model (Cycle 6 structural gap, recorded honestly).",
     "changes": "Created."
    },
    {
     "version": 2,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 14: admit Euclid's Lemma (MN-THM-000006) as theorem #6 + FTA data fixes per Gemini Cycle 14 verdict (a)1-(a)2 (VRF-000007 duration 13.3->18.1; THM-000005 dependents []->[MN-THM-000002]) + T13f prerequisites/dependents symmetry check",
     "changes": "Changed field(s): duration_seconds, log"
    }
   ]
  },
  {
   "id": "MN-VRF-000008",
   "formal_proof_id": "MN-FML-000007",
   "formal_proof_version": 1,
   "environment": {
    "lean_toolchain": "4.36.0",
    "mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
    "manifest": "VerifyClassics.lean, SHA-256 5206aed6ffbc8cf47df78440c712d747c03746336f8f2dd3971ea00ba96d7bbe",
    "worker": "local MATHNET replay, Muse AI subagent (Banzai)"
   },
   "build_result": "success",
   "axioms": [
    "propext",
    "Classical.choice",
    "Quot.sound"
   ],
   "assumptions": [],
   "log": "Cycle 14 pipeline run run-20261206T010428165672Z.json (SHA-256 a826954c331e…): PASS, 24 checks, 0 failures. VerifyClassics.lean exit 0 in 26.6s; all seven declarations type-checked against the Mathlib v4.36.0 pre-built cache, including the new Nat.Prime.dvd_mul (Euclid's lemma) with axioms [propext, Classical.choice, Quot.sound] only. Upstream proofs not recompiled from source. Run record in lean-test/runs/run-20261206T010428165672Z.json (+ latest.json, byte-identical).",
   "log_hash": "not recorded as a separate hash — see lean-test/runs/run-20261206T010428165672Z.json",
   "timestamp": "2026-12-06T01:04:28.165522+00:00",
   "worker_id": "muse-subagent-banzai",
   "duration_seconds": 26.6,
   "status": "FORMALLY VERIFIED",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 14: minted from the pipeline PASS run run-20261206T010428165672Z.json — the material event that admitted Euclid's Lemma (MN-THM-000006). Manual operator mint: the pipeline never mints and never edits the model (Cycle 6 structural gap, recorded honestly).",
     "changes": "Created."
    },
    {
     "version": 2,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 15: Gemini Cycle 15 verdict fixes (VRF-000008 log 23->24 checks) + Bézout's Identity admitted as theorem #7 (MN-THM-000007) with MN-VRF-000009 minted from pipeline PASS run run-20261206T013649514264Z.json",
     "changes": "Changed field(s): log"
    }
   ]
  },
  {
   "id": "MN-VRF-000009",
   "formal_proof_id": "MN-FML-000008",
   "formal_proof_version": 1,
   "environment": {
    "lean_toolchain": "4.36.0",
    "mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
    "manifest": "VerifyClassics.lean, SHA-256 976d2c9c27959f5206672653b511c920b36f74e50cae7f34fb6bb90822f6b2b9",
    "worker": "local MATHNET replay, Muse AI subagent (Banzai)"
   },
   "build_result": "success",
   "axioms": [
    "propext",
    "Quot.sound"
   ],
   "assumptions": [],
   "log": "Cycle 15 pipeline run run-20261206T013649514264Z.json (SHA-256 644a0392492b…): PASS, 25 checks, 0 failures. VerifyClassics.lean exit 0 in 9.5s; all eight declarations type-checked against the Mathlib v4.36.0 pre-built cache, including the new Int.gcd_eq_gcd_ab (Bézout's identity) with axioms [propext, Quot.sound] only. Upstream proofs not recompiled from source. Run record in lean-test/runs/run-20261206T013649514264Z.json (+ latest.json, byte-identical).",
   "log_hash": "not recorded as a separate hash — see lean-test/runs/run-20261206T013649514264Z.json",
   "timestamp": "2026-12-06T01:36:49.514136+00:00",
   "worker_id": "muse-subagent-banzai",
   "duration_seconds": 9.5,
   "status": "FORMALLY VERIFIED",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 15: minted from the pipeline PASS run run-20261206T013649514264Z.json — the material event that admitted Bézout's Identity (MN-THM-000007). Manual operator mint: the pipeline never mints and never edits the model (Cycle 6 structural gap, recorded honestly).",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-VRF-000010",
   "formal_proof_id": "MN-FML-000009",
   "formal_proof_version": 1,
   "environment": {
    "lean_toolchain": "4.36.0",
    "mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
    "manifest": "VerifyClassics.lean, SHA-256 faa1d8386c586427c9b9666b87f60744d43327e5fc4e3804783da64d676f0605",
    "worker": "local MATHNET replay, Muse AI subagent (Banzai)"
   },
   "build_result": "success",
   "axioms": [
    "propext",
    "Classical.choice",
    "Quot.sound"
   ],
   "assumptions": [],
   "log": "Cycle 16 pipeline run run-20261206T021246938187Z.json (SHA-256 12753283bbd7…): PASS, 26 checks, 0 failures. VerifyClassics.lean exit 0 in 104.2s; all nine declarations type-checked against the Mathlib v4.36.0 pre-built cache, including the new ZMod.pow_card_sub_one_eq_one (Fermat's little theorem) with axioms [propext, Classical.choice, Quot.sound] only. Upstream proofs not recompiled from source. Run record in lean-test/runs/run-20261206T021246938187Z.json (+ latest.json, byte-identical).",
   "log_hash": "not recorded as a separate hash — see lean-test/runs/run-20261206T021246938187Z.json",
   "timestamp": "2026-12-06T02:12:46.938060+00:00",
   "worker_id": "muse-subagent-banzai",
   "duration_seconds": 104.2,
   "status": "FORMALLY VERIFIED",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 16: minted from the pipeline PASS run run-20261206T021246938187Z.json — the material event that admitted Fermat's Little Theorem (MN-THM-000008). Manual operator mint: the pipeline never mints and never edits the model (Cycle 6 structural gap, recorded honestly).",
     "changes": "Created."
    }
   ]
  }
 ],
 "dependencies": [
  {
   "id": "MN-DEP-000001",
   "from_id": "MN-THM-000001",
   "from_kind": "theorem",
   "to_id": "c-prime",
   "to_kind": "concept",
   "relationship": "depends_on",
   "date_established": "c. 300 BCE",
   "author": [
    "MN-CON-000001"
   ],
   "source": "MN-SRC-000001",
   "confidence": "traced",
   "notes": "The proof's first step defines a prime; the definition is in Elements Book VII material, used here via IX.20.",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "MN-DEP-000002",
   "from_id": "MN-THM-000001",
   "from_kind": "theorem",
   "to_id": "c-div",
   "to_kind": "concept",
   "relationship": "uses_definition",
   "date_established": "c. 300 BCE",
   "author": [
    "MN-CON-000001"
   ],
   "source": "MN-SRC-000001",
   "confidence": "traced",
   "notes": "Divisibility is used throughout the construction (q divides the product, q divides N, so q divides 1).",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "MN-DEP-000003",
   "from_id": "MN-THM-000002",
   "from_kind": "theorem",
   "to_id": "c-div",
   "to_kind": "concept",
   "relationship": "uses_definition",
   "date_established": "c. 350 BCE",
   "author": "unknown",
   "source": "MN-SRC-000004",
   "confidence": "traced",
   "notes": "The parity argument (p² even forces p even; lowest terms) is the whole proof.",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "MN-DEP-000004",
   "from_id": "MN-THM-000002",
   "from_kind": "theorem",
   "to_id": "c-contra",
   "to_kind": "concept",
   "relationship": "proves_using",
   "date_established": "c. 350 BCE",
   "author": "unknown",
   "source": "MN-SRC-000004",
   "confidence": "traced",
   "notes": "Aristotle I.23 describes this proof as the example of arguing per impossibile (from impossibility).",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "MN-DEP-000005",
   "from_id": "MN-THM-000001",
   "from_kind": "theorem",
   "to_id": "c-contra",
   "to_kind": "concept",
   "relationship": "proves_using",
   "date_established": "unknown",
   "author": "unknown",
   "source": "MN-SRC-000010",
   "confidence": "inferred_from_source",
   "notes": "Applies to the modern contradiction telling (MN-PRF-000004), which re-dresses Euclid's construction as a proof by contradiction. Confidence is inferred, not traced, because the contradiction framing is a modern textbook re-dressing, not Euclid's own wording.",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "MN-DEP-000006",
   "from_id": "MN-THM-000003",
   "from_kind": "theorem",
   "to_id": "c-induct",
   "to_kind": "concept",
   "relationship": "proves_using",
   "date_established": "unknown",
   "author": "unknown",
   "source": "MN-SRC-000009",
   "confidence": "traced",
   "notes": "The induction principle (base case + step) is the method of the main proof.",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "MN-DEP-000007",
   "from_id": "MN-THM-000004",
   "from_kind": "theorem",
   "to_id": "c-right",
   "to_kind": "concept",
   "relationship": "depends_on",
   "date_established": "c. 300 BCE",
   "author": [
    "MN-CON-000001"
   ],
   "source": "MN-SRC-000002",
   "confidence": "traced",
   "notes": "Right angle, square and area definitions from Book I, plus the earlier Book I congruence and area results (I.4, I.35–I.41).",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "MN-DEP-000008",
   "from_id": "MN-THM-000002",
   "from_kind": "theorem",
   "to_id": "MN-THM-000004",
   "to_kind": "theorem",
   "relationship": "depends_on",
   "date_established": "c. 350 BCE",
   "author": "unknown",
   "source": "MN-SRC-000012",
   "confidence": "traced",
   "notes": "THEOREM-TO-THEOREM EDGE (first in the graph). The preserved √2 proof's step AC² = 2AB² — the diagonal of a unit square is √2 — is justified by appeal to Proposition I.47, i.e. the Pythagorean theorem (Heath, as noted in Corry's footnote on Aristotle I.23; second source MN-SRC-000004). Nuance, stated plainly: the arithmetic parity argument itself does not use Pythagoras; the geometric framing — that the diagonal of a unit square measures √2 and is incommensurable with the side — does. This edge is about the geometric statement of the result, not the parity proof in isolation.",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1, 5 Dec 2026); revision_history v1 added Cycle 8 (5 Dec 2026) to bring this record under spec §3.1 — no content change.",
     "changes": "Added revision_history v1 (no content change)."
    }
   ]
  },
  {
   "id": "MN-DEP-000009",
   "from_id": "MN-THM-000005",
   "from_kind": "theorem",
   "to_id": "c-prime",
   "to_kind": "concept",
   "relationship": "depends_on",
   "date_established": "1801",
   "author": [
    "MN-CON-000005"
   ],
   "source": "MN-SRC-000016",
   "confidence": "traced",
   "notes": "FTA is a statement about prime numbers: every whole number's prime factors are unique. Depends on the prime concept (Gauss §16; Euclid IX.14).",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 13: admitted with FTA (MN-THM-000005).",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-DEP-000010",
   "from_id": "MN-THM-000005",
   "from_kind": "theorem",
   "to_id": "c-div",
   "to_kind": "concept",
   "relationship": "uses_definition",
   "date_established": "1801",
   "author": [
    "MN-CON-000005"
   ],
   "source": "MN-SRC-000016",
   "confidence": "traced",
   "notes": "FTA is stated in terms of divisibility: a number's prime factors are the primes that divide it.",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 13: admitted with FTA (MN-THM-000005).",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-DEP-000011",
   "from_id": "MN-THM-000002",
   "from_kind": "theorem",
   "to_id": "MN-THM-000005",
   "to_kind": "theorem",
   "relationship": "depends_on",
   "date_established": "unknown",
   "author": "unknown",
   "source": "MN-SRC-000005",
   "confidence": "traced",
   "notes": "THEOREM-TO-THEOREM EDGE (second in the graph). The √2 independent route (MN-PRF-000006, unique prime factorisation) leans on FTA: counting the factor 2 in p² = 2q² only works because a number has exactly one prime factorisation. This edge closes the unmodelled dependency flagged in MN-PRF-000006's ancestry (Cycle 13).",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 13: admitted with FTA (MN-THM-000005) — closes the unmodelled unique-factorisation dependency.",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-DEP-000012",
   "from_id": "MN-THM-000005",
   "from_kind": "theorem",
   "to_id": "MN-THM-000006",
   "to_kind": "theorem",
   "relationship": "depends_on",
   "date_established": "unknown",
   "author": "unknown",
   "source": "MN-SRC-000017",
   "confidence": "traced",
   "notes": "THEOREM-TO-THEOREM EDGE (third in the graph). FTA's proof leans on Euclid's lemma: Gauss's uniqueness argument (Disquisitiones §16) and Euclid IX.14 before it both need the fact that a prime dividing a product divides a factor. This edge records the lemma behind the theorem.",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 14: admitted with Euclid's Lemma (MN-THM-000006) — FTA depends on the lemma.",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-DEP-000013",
   "from_id": "MN-THM-000006",
   "from_kind": "theorem",
   "to_id": "MN-THM-000007",
   "to_kind": "theorem",
   "relationship": "proves_using",
   "date_established": "unknown",
   "author": "unknown",
   "source": "MN-SRC-000021",
   "confidence": "traced",
   "notes": "THEOREM-TO-THEOREM EDGE (fourth in the graph; first with a non-depends_on relationship). The Bézout route proves Euclid's lemma: if a prime p does not divide a, then gcd(p,a) = 1, so Bézout's identity gives xp + ya = 1, and multiplying by b shows p divides b (ProofWiki, Euclid's Lemma Proof 2; Wikipedia: 'Many other theorems in elementary number theory, such as Euclid's lemma or the Chinese remainder theorem, can be formally deduced from Bézout's identity'). Euclid's lemma therefore depends on Bézout's identity — from_id is the dependent, to_id the prerequisite, same convention as MN-DEP-000012.",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 15: admitted with Bézout's Identity (MN-THM-000007) — Euclid's lemma is proved via Bézout.",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-DEP-000014",
   "from_id": "MN-THM-000007",
   "from_kind": "theorem",
   "to_id": "c-div",
   "to_kind": "concept",
   "relationship": "uses_definition",
   "date_established": "1624",
   "author": [
    "MN-CON-000006",
    "MN-CON-000007"
   ],
   "source": "MN-SRC-000022",
   "confidence": "traced",
   "notes": "Bézout's identity is stated in terms of divisibility: the greatest common divisor is the largest number that divides both integers. Same pattern as MN-DEP-000002 / MN-DEP-000003 / MN-DEP-000010 (theorem -> c-div).",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 15: admitted with Bézout's Identity (MN-THM-000007).",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-DEP-000015",
   "from_id": "MN-THM-000008",
   "from_kind": "theorem",
   "to_id": "MN-THM-000006",
   "to_kind": "theorem",
   "relationship": "proves_using",
   "date_established": "unknown",
   "author": "unknown",
   "source": "MN-SRC-000026",
   "confidence": "traced",
   "notes": "THEOREM-TO-THEOREM EDGE (fifth in the graph). The permutation proof of Fermat's little theorem uses Euclid's lemma: if p | a(x−y) and p ∤ a, then p | (x−y) — that is the step that makes the multiplied residues all different (Conrad, Theorem 1.2 proof; ProofWiki Proof 1). Fermat's little theorem therefore depends on Euclid's lemma — from_id is the dependent, to_id the prerequisite, same convention as MN-DEP-000013.",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 16: admitted with Fermat's Little Theorem (MN-THM-000008) — the permutation proof uses Euclid's lemma.",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-DEP-000016",
   "from_id": "MN-THM-000008",
   "from_kind": "theorem",
   "to_id": "c-prime",
   "to_kind": "concept",
   "relationship": "depends_on",
   "date_established": "1640",
   "author": [
    "MN-CON-000008",
    "MN-CON-000003"
   ],
   "source": "MN-SRC-000025",
   "confidence": "traced",
   "notes": "Fermat's little theorem is a statement about primes: p must be prime, or the conclusion fails. Same pattern as MN-DEP-000001 / MN-DEP-000009 (theorem -> c-prime).",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 16: admitted with Fermat's Little Theorem (MN-THM-000008).",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-DEP-000017",
   "from_id": "MN-THM-000008",
   "from_kind": "theorem",
   "to_id": "c-div",
   "to_kind": "concept",
   "relationship": "uses_definition",
   "date_established": "1640",
   "author": [
    "MN-CON-000008",
    "MN-CON-000003"
   ],
   "source": "MN-SRC-000026",
   "confidence": "traced",
   "notes": "Fermat's little theorem is stated as a congruence: a^(p−1) ≡ 1 (mod p) means p divides a^(p−1) − 1. Same pattern as MN-DEP-000002 / MN-DEP-000003 / MN-DEP-000010 / MN-DEP-000014 (theorem -> c-div).",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 16: admitted with Fermat's Little Theorem (MN-THM-000008).",
     "changes": "Created."
    }
   ]
  }
 ],
 "pathways": [
  {
   "id": "MN-PTH-000001",
   "title": "Level 1 — Mathematical Foundations",
   "discipline": "geometry",
   "level": 1,
   "steps": [
    "MN-THM-000004"
   ],
   "prerequisites": [],
   "author": [
    "MN-CON-000001"
   ],
   "status": "PROVED",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1).",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-PTH-000002",
   "title": "Level 2 — First-Principles Reasoning",
   "discipline": "number theory",
   "level": 2,
   "steps": [
    "MN-THM-000001",
    "MN-THM-000002"
   ],
   "prerequisites": [
    "MN-PTH-000001"
   ],
   "author": [
    "MN-CON-000001"
   ],
   "status": "PROVED",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1).",
     "changes": "Created."
    }
   ]
  },
  {
   "id": "MN-PTH-000003",
   "title": "Level 3 — Intermediate Proof Techniques",
   "discipline": "algebra",
   "level": 3,
   "steps": [
    "MN-THM-000002",
    "MN-THM-000007",
    "MN-THM-000006",
    "MN-THM-000008",
    "MN-THM-000005",
    "MN-THM-000003"
   ],
   "prerequisites": [
    "MN-PTH-000002"
   ],
   "author": [
    "MN-CON-000001"
   ],
   "status": "PROVED",
   "revision_history": [
    {
     "version": 1,
     "date": "2026-12-05",
     "by": "MN-AGT-000001",
     "reason": "Initial entry in the relational model (Step 1). Levels 4–6 do not exist yet — no pathway may point at unadmitted material.",
     "changes": "Created."
    },
    {
     "version": 2,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 13: admit FTA (MN-THM-000005) as theorem #5 and mint MN-VRF-000007 from the pipeline PASS run run-20261206T003638496123Z.json (23 checks, 0 failures) — closes the unmodelled unique-factorisation dependency of MN-PRF-000006 (theorem-to-theorem edge sqrt2 -> fta). Single regeneration: the two-phase staging is folded into one anchored step so the anchor's prev_* fields pin the Cycle 12 base.",
     "changes": "Changed field(s): steps"
    },
    {
     "version": 3,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 14: admit Euclid's Lemma (MN-THM-000006) as theorem #6 + FTA data fixes per Gemini Cycle 14 verdict (a)1-(a)2 (VRF-000007 duration 13.3->18.1; THM-000005 dependents []->[MN-THM-000002]) + T13f prerequisites/dependents symmetry check",
     "changes": "Changed field(s): steps"
    },
    {
     "version": 4,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 15: Gemini Cycle 15 verdict fixes (VRF-000008 log 23->24 checks) + Bézout's Identity admitted as theorem #7 (MN-THM-000007) with MN-VRF-000009 minted from pipeline PASS run run-20261206T013649514264Z.json",
     "changes": "Changed field(s): steps"
    },
    {
     "version": 5,
     "date": "2026-12-06",
     "by": "MN-AGT-000001",
     "reason": "Cycle 16: Fermat's Little Theorem admitted as theorem #8 (MN-THM-000008) with MN-VRF-000010 minted from pipeline PASS run run-20261206T021246938187Z.json; pre-upload fix per Gemini Cycle 17 verdict: duplicate Euler contributor record deduplicated - Leonhard Euler reuses the existing contributor record",
     "changes": "Changed field(s): steps"
    }
   ]
  }
 ],
 "record_manifest": {
  "theorems": {
   "count": 8,
   "first_id": "MN-THM-000001",
   "last_id": "MN-THM-000008",
   "ids": [
    "MN-THM-000001",
    "MN-THM-000002",
    "MN-THM-000003",
    "MN-THM-000004",
    "MN-THM-000005",
    "MN-THM-000006",
    "MN-THM-000007",
    "MN-THM-000008"
   ],
   "contiguous_from_1": true
  },
  "proofs": {
   "count": 16,
   "first_id": "MN-PRF-000001",
   "last_id": "MN-PRF-000016",
   "ids": [
    "MN-PRF-000001",
    "MN-PRF-000002",
    "MN-PRF-000003",
    "MN-PRF-000004",
    "MN-PRF-000005",
    "MN-PRF-000006",
    "MN-PRF-000007",
    "MN-PRF-000008",
    "MN-PRF-000009",
    "MN-PRF-000010",
    "MN-PRF-000011",
    "MN-PRF-000012",
    "MN-PRF-000013",
    "MN-PRF-000014",
    "MN-PRF-000015",
    "MN-PRF-000016"
   ],
   "contiguous_from_1": true
  },
  "formal_proofs": {
   "count": 9,
   "first_id": "MN-FML-000001",
   "last_id": "MN-FML-000009",
   "ids": [
    "MN-FML-000001",
    "MN-FML-000002",
    "MN-FML-000003",
    "MN-FML-000004",
    "MN-FML-000005",
    "MN-FML-000006",
    "MN-FML-000007",
    "MN-FML-000008",
    "MN-FML-000009"
   ],
   "contiguous_from_1": true
  },
  "verification_runs": {
   "count": 10,
   "first_id": "MN-VRF-000001",
   "last_id": "MN-VRF-000010",
   "ids": [
    "MN-VRF-000001",
    "MN-VRF-000002",
    "MN-VRF-000003",
    "MN-VRF-000004",
    "MN-VRF-000005",
    "MN-VRF-000006",
    "MN-VRF-000007",
    "MN-VRF-000008",
    "MN-VRF-000009",
    "MN-VRF-000010"
   ],
   "contiguous_from_1": true
  },
  "sources": {
   "count": 26,
   "first_id": "MN-SRC-000001",
   "last_id": "MN-SRC-000026",
   "ids": [
    "MN-SRC-000001",
    "MN-SRC-000002",
    "MN-SRC-000003",
    "MN-SRC-000004",
    "MN-SRC-000005",
    "MN-SRC-000006",
    "MN-SRC-000007",
    "MN-SRC-000008",
    "MN-SRC-000009",
    "MN-SRC-000010",
    "MN-SRC-000011",
    "MN-SRC-000012",
    "MN-SRC-000013",
    "MN-SRC-000014",
    "MN-SRC-000015",
    "MN-SRC-000016",
    "MN-SRC-000017",
    "MN-SRC-000018",
    "MN-SRC-000019",
    "MN-SRC-000020",
    "MN-SRC-000021",
    "MN-SRC-000022",
    "MN-SRC-000023",
    "MN-SRC-000024",
    "MN-SRC-000025",
    "MN-SRC-000026"
   ],
   "contiguous_from_1": true
  },
  "dependencies": {
   "count": 17,
   "first_id": "MN-DEP-000001",
   "last_id": "MN-DEP-000017",
   "ids": [
    "MN-DEP-000001",
    "MN-DEP-000002",
    "MN-DEP-000003",
    "MN-DEP-000004",
    "MN-DEP-000005",
    "MN-DEP-000006",
    "MN-DEP-000007",
    "MN-DEP-000008",
    "MN-DEP-000009",
    "MN-DEP-000010",
    "MN-DEP-000011",
    "MN-DEP-000012",
    "MN-DEP-000013",
    "MN-DEP-000014",
    "MN-DEP-000015",
    "MN-DEP-000016",
    "MN-DEP-000017"
   ],
   "contiguous_from_1": true
  },
  "contributors": {
   "count": 8,
   "first_id": "MN-CON-000001",
   "last_id": "MN-CON-000008",
   "ids": [
    "MN-CON-000001",
    "MN-CON-000002",
    "MN-CON-000003",
    "MN-CON-000004",
    "MN-CON-000005",
    "MN-CON-000006",
    "MN-CON-000007",
    "MN-CON-000008"
   ],
   "contiguous_from_1": true
  },
  "pathways": {
   "count": 3,
   "first_id": "MN-PTH-000001",
   "last_id": "MN-PTH-000003",
   "ids": [
    "MN-PTH-000001",
    "MN-PTH-000002",
    "MN-PTH-000003"
   ],
   "contiguous_from_1": true
  },
  "concepts": {
   "count": 5,
   "first_id": "c-contra",
   "last_id": "c-right",
   "ids": [
    "c-contra",
    "c-div",
    "c-induct",
    "c-prime",
    "c-right"
   ],
   "contiguous_from_1": false
  },
  "ai_agents": {
   "count": 1,
   "first_id": "MN-AGT-000001",
   "last_id": "MN-AGT-000001",
   "ids": [
    "MN-AGT-000001"
   ],
   "contiguous_from_1": true
  }
 },
 "tombstones": [
  {
   "record": "NQE Theorem 8.7",
   "removed_date": "2026-12-05",
   "removed_by": "Jake Riley",
   "reason": "Pulled from the MATHNET collection pending human review; its only evidence was SymPy (computer algebra), not a formal Lean verification and not human-refereed.",
   "status": "withdrawn-pending-human-review",
   "note": "No MN- record was ever minted for it, so nothing was deleted from the model — it was never admitted. This tombstone exists so the removal is on the record."
  }
 ],
 "revision_chain": [
  {
   "record_id": "MN-THM-000001",
   "version": 1,
   "prev_revision_sha256": "0000000000000000000000000000000000000000000000000000000000000000",
   "record_sha256": "a16f58e508dbcc6951a80cb992e01ce7ccaf388431b57ea7907997c15c0cd6c8"
  },
  {
   "record_id": "MN-THM-000002",
   "version": 5,
   "prev_revision_sha256": "a16f58e508dbcc6951a80cb992e01ce7ccaf388431b57ea7907997c15c0cd6c8",
   "record_sha256": "88bac89769e1b65fcf6589a2ad7f402bc6e1788f27ebe8eb255c99aa0a5df948"
  },
  {
   "record_id": "MN-THM-000003",
   "version": 2,
   "prev_revision_sha256": "88bac89769e1b65fcf6589a2ad7f402bc6e1788f27ebe8eb255c99aa0a5df948",
   "record_sha256": "76cbd9b716ba968dc33d8db8e27b9c44a6eed59853b5d9cbc0449361b81457af"
  },
  {
   "record_id": "MN-THM-000004",
   "version": 2,
   "prev_revision_sha256": "76cbd9b716ba968dc33d8db8e27b9c44a6eed59853b5d9cbc0449361b81457af",
   "record_sha256": "00316853fa9a1d5207dd11fecc99bed450857f201e3f3d247ce6a9b28fb9d58f"
  },
  {
   "record_id": "MN-THM-000005",
   "version": 2,
   "prev_revision_sha256": "00316853fa9a1d5207dd11fecc99bed450857f201e3f3d247ce6a9b28fb9d58f",
   "record_sha256": "c9b03e241cc170bd1a0a6c968ca3c197198e8fffa41a63d1d106099c483054f8"
  },
  {
   "record_id": "MN-THM-000006",
   "version": 3,
   "prev_revision_sha256": "c9b03e241cc170bd1a0a6c968ca3c197198e8fffa41a63d1d106099c483054f8",
   "record_sha256": "233ae09db1ed32c76a2d9ba8846c5946ecfffae41861ff4e49fa3b6f983b19f0"
  },
  {
   "record_id": "MN-THM-000007",
   "version": 1,
   "prev_revision_sha256": "233ae09db1ed32c76a2d9ba8846c5946ecfffae41861ff4e49fa3b6f983b19f0",
   "record_sha256": "7e70cd41a877fd31e58e259fbabd58f3d5aae7600cb8d64a7a9425aecd951ca2"
  },
  {
   "record_id": "MN-THM-000008",
   "version": 1,
   "prev_revision_sha256": "7e70cd41a877fd31e58e259fbabd58f3d5aae7600cb8d64a7a9425aecd951ca2",
   "record_sha256": "91f36c0c292b0b8aba7f5af5e7e6c48ba68a9a4af2e6aaed5d26f5283fd9c7b0"
  },
  {
   "record_id": "MN-PRF-000001",
   "version": 1,
   "prev_revision_sha256": "91f36c0c292b0b8aba7f5af5e7e6c48ba68a9a4af2e6aaed5d26f5283fd9c7b0",
   "record_sha256": "8e61b22ee23239a3d2644dd065d378429f4523ec3c90068fbd9b9b1d1ddd962f"
  },
  {
   "record_id": "MN-PRF-000002",
   "version": 1,
   "prev_revision_sha256": "8e61b22ee23239a3d2644dd065d378429f4523ec3c90068fbd9b9b1d1ddd962f",
   "record_sha256": "afe7fbffc37cb4cead20127ad5cf0c5f613f41a9acdbbd4d879afa3178487c46"
  },
  {
   "record_id": "MN-PRF-000003",
   "version": 1,
   "prev_revision_sha256": "afe7fbffc37cb4cead20127ad5cf0c5f613f41a9acdbbd4d879afa3178487c46",
   "record_sha256": "d4f675ad08ab86a67bed1713504de5b42208de0a1ecb7730ce960d65d4b744e1"
  },
  {
   "record_id": "MN-PRF-000004",
   "version": 1,
   "prev_revision_sha256": "d4f675ad08ab86a67bed1713504de5b42208de0a1ecb7730ce960d65d4b744e1",
   "record_sha256": "008bc23085d9d0b234948f7fb3bc7acdcfffdbc3357936f7757ebe05a542fd20"
  },
  {
   "record_id": "MN-PRF-000005",
   "version": 1,
   "prev_revision_sha256": "008bc23085d9d0b234948f7fb3bc7acdcfffdbc3357936f7757ebe05a542fd20",
   "record_sha256": "8587654a4fc4c4269e416c73e35ec570f25baa06b091382901623a4bc8aa7f7e"
  },
  {
   "record_id": "MN-PRF-000006",
   "version": 2,
   "prev_revision_sha256": "8587654a4fc4c4269e416c73e35ec570f25baa06b091382901623a4bc8aa7f7e",
   "record_sha256": "8fe4395751c645da8b20aa233db7f04564ec46b06ed9fb2600fa78dd2636ceb4"
  },
  {
   "record_id": "MN-PRF-000007",
   "version": 1,
   "prev_revision_sha256": "8fe4395751c645da8b20aa233db7f04564ec46b06ed9fb2600fa78dd2636ceb4",
   "record_sha256": "b93d8751e21553acab3d0a86110d0122d345d5fa2fbe67a6647174c3eba9f869"
  },
  {
   "record_id": "MN-PRF-000008",
   "version": 1,
   "prev_revision_sha256": "b93d8751e21553acab3d0a86110d0122d345d5fa2fbe67a6647174c3eba9f869",
   "record_sha256": "7f339dc007ef3559edacdd627f8bd06b456f809336dc11fc1bcee10d598f9088"
  },
  {
   "record_id": "MN-PRF-000009",
   "version": 1,
   "prev_revision_sha256": "7f339dc007ef3559edacdd627f8bd06b456f809336dc11fc1bcee10d598f9088",
   "record_sha256": "8a44942edbb2a0e3367689a63d6bff9ee8c7e4b82d9542a93563146493800dac"
  },
  {
   "record_id": "MN-PRF-000010",
   "version": 1,
   "prev_revision_sha256": "8a44942edbb2a0e3367689a63d6bff9ee8c7e4b82d9542a93563146493800dac",
   "record_sha256": "98d79e457ca4ca124aa1bb0ec9b4cfb1aa233fc8d53fe37f641a64fcd3890ac2"
  },
  {
   "record_id": "MN-PRF-000011",
   "version": 1,
   "prev_revision_sha256": "98d79e457ca4ca124aa1bb0ec9b4cfb1aa233fc8d53fe37f641a64fcd3890ac2",
   "record_sha256": "dbb947fbcff6ede92457efb889fdde2fafaeb76fb7a2a7bb56e14ff8ea4a9c50"
  },
  {
   "record_id": "MN-PRF-000012",
   "version": 1,
   "prev_revision_sha256": "dbb947fbcff6ede92457efb889fdde2fafaeb76fb7a2a7bb56e14ff8ea4a9c50",
   "record_sha256": "38ad5c1c52e9c30da0983d7796a6fe416abe0ba046eac8e331996513d4c0c720"
  },
  {
   "record_id": "MN-PRF-000013",
   "version": 2,
   "prev_revision_sha256": "38ad5c1c52e9c30da0983d7796a6fe416abe0ba046eac8e331996513d4c0c720",
   "record_sha256": "4c2201c60483ba1f2d7773002f9749a27b337376ebe225a813f29d3ebf136237"
  },
  {
   "record_id": "MN-PRF-000014",
   "version": 1,
   "prev_revision_sha256": "4c2201c60483ba1f2d7773002f9749a27b337376ebe225a813f29d3ebf136237",
   "record_sha256": "51b54b156bf28f4156bc1c76eea88921492384aab3cb51c4609fc73005afa8ac"
  },
  {
   "record_id": "MN-PRF-000015",
   "version": 1,
   "prev_revision_sha256": "51b54b156bf28f4156bc1c76eea88921492384aab3cb51c4609fc73005afa8ac",
   "record_sha256": "a5b56b259c61173957dca10a7fd7c375c3d02eafc5d2ef5c946df070d2370cea"
  },
  {
   "record_id": "MN-PRF-000016",
   "version": 1,
   "prev_revision_sha256": "a5b56b259c61173957dca10a7fd7c375c3d02eafc5d2ef5c946df070d2370cea",
   "record_sha256": "890587ba5640f12fb6e01f3175a2ea8df09e657b5f41367be50b657d61e17267"
  },
  {
   "record_id": "MN-FML-000001",
   "version": 1,
   "prev_revision_sha256": "890587ba5640f12fb6e01f3175a2ea8df09e657b5f41367be50b657d61e17267",
   "record_sha256": "e057ac3e583860de1c42f21367c005fbc2031f183bf73efc4ce1ef4f43d0dc7b"
  },
  {
   "record_id": "MN-FML-000002",
   "version": 1,
   "prev_revision_sha256": "e057ac3e583860de1c42f21367c005fbc2031f183bf73efc4ce1ef4f43d0dc7b",
   "record_sha256": "3f0a254e94bc01536937705ca3a4a6ec81239852bd88f4a867f135725fc49888"
  },
  {
   "record_id": "MN-FML-000003",
   "version": 1,
   "prev_revision_sha256": "3f0a254e94bc01536937705ca3a4a6ec81239852bd88f4a867f135725fc49888",
   "record_sha256": "a847e152cc23ec2ce916a9ec09881d2f0222032fe5bbcf1ed79b2cbdf8dc9afd"
  },
  {
   "record_id": "MN-FML-000004",
   "version": 1,
   "prev_revision_sha256": "a847e152cc23ec2ce916a9ec09881d2f0222032fe5bbcf1ed79b2cbdf8dc9afd",
   "record_sha256": "78a933c30ca509620c11fe1d05d6a14d9e2e29629cbca419dddca332ccb4af9c"
  },
  {
   "record_id": "MN-FML-000005",
   "version": 1,
   "prev_revision_sha256": "78a933c30ca509620c11fe1d05d6a14d9e2e29629cbca419dddca332ccb4af9c",
   "record_sha256": "cca09dd47b32e5cfe6a4e3d2c7a0c57fcb29e1d3ed61450a05bbd609fb82dee7"
  },
  {
   "record_id": "MN-FML-000006",
   "version": 1,
   "prev_revision_sha256": "cca09dd47b32e5cfe6a4e3d2c7a0c57fcb29e1d3ed61450a05bbd609fb82dee7",
   "record_sha256": "cab6d3e7918f256bd6fcb120188b1c876b5e4fb800059cbfe78fd480588d6012"
  },
  {
   "record_id": "MN-FML-000007",
   "version": 1,
   "prev_revision_sha256": "cab6d3e7918f256bd6fcb120188b1c876b5e4fb800059cbfe78fd480588d6012",
   "record_sha256": "bca6cdc68d72108442e464449eba8d820d9c51cd1c79b9628e161735ec55faba"
  },
  {
   "record_id": "MN-FML-000008",
   "version": 1,
   "prev_revision_sha256": "bca6cdc68d72108442e464449eba8d820d9c51cd1c79b9628e161735ec55faba",
   "record_sha256": "188accfc54bfc3e224b3b0f8974abab6ab49ab1a1099cb37586a1007b5f22ba3"
  },
  {
   "record_id": "MN-FML-000009",
   "version": 1,
   "prev_revision_sha256": "188accfc54bfc3e224b3b0f8974abab6ab49ab1a1099cb37586a1007b5f22ba3",
   "record_sha256": "d7edaa0f85d465cc97cece32a582459c358c7d53f05885ee5fa42fa72a7e5977"
  },
  {
   "record_id": "MN-VRF-000001",
   "version": 1,
   "prev_revision_sha256": "d7edaa0f85d465cc97cece32a582459c358c7d53f05885ee5fa42fa72a7e5977",
   "record_sha256": "95e9881e981e7ba36414fac7813290e574853fe2c2d1a64c1c2572d47cd77fd7"
  },
  {
   "record_id": "MN-VRF-000002",
   "version": 1,
   "prev_revision_sha256": "95e9881e981e7ba36414fac7813290e574853fe2c2d1a64c1c2572d47cd77fd7",
   "record_sha256": "f0772daad5cb53b5d4a2aea7af2f1c11a173874e97f692f75ed5640765439c00"
  },
  {
   "record_id": "MN-VRF-000003",
   "version": 1,
   "prev_revision_sha256": "f0772daad5cb53b5d4a2aea7af2f1c11a173874e97f692f75ed5640765439c00",
   "record_sha256": "e260fb0882f479e23d4c1bd181ae2f7f55d420c5aa9c0950fe658c3f43f34872"
  },
  {
   "record_id": "MN-VRF-000004",
   "version": 1,
   "prev_revision_sha256": "e260fb0882f479e23d4c1bd181ae2f7f55d420c5aa9c0950fe658c3f43f34872",
   "record_sha256": "9307434f4b339292562a8bec6daf542feea4bcd36f9f3060ec43db9eedcdd2dd"
  },
  {
   "record_id": "MN-VRF-000005",
   "version": 1,
   "prev_revision_sha256": "9307434f4b339292562a8bec6daf542feea4bcd36f9f3060ec43db9eedcdd2dd",
   "record_sha256": "fcb19ec94bd1f6a57efd75d18f5d29e09e895f84c79168b6ed220ab285e41a4d"
  },
  {
   "record_id": "MN-VRF-000006",
   "version": 1,
   "prev_revision_sha256": "fcb19ec94bd1f6a57efd75d18f5d29e09e895f84c79168b6ed220ab285e41a4d",
   "record_sha256": "1819a080410a75bacd36df2a5a44c15395d17dbca273ffef65fdfd4c76d2c944"
  },
  {
   "record_id": "MN-VRF-000007",
   "version": 2,
   "prev_revision_sha256": "1819a080410a75bacd36df2a5a44c15395d17dbca273ffef65fdfd4c76d2c944",
   "record_sha256": "9942d0d1f4db8562975d11841ff97a9b38c155e97bffde80487708314f1e170d"
  },
  {
   "record_id": "MN-VRF-000008",
   "version": 2,
   "prev_revision_sha256": "9942d0d1f4db8562975d11841ff97a9b38c155e97bffde80487708314f1e170d",
   "record_sha256": "c8694d952bbc0ce1e06aa0506ab93be6cbaded0ed28452087a11b8ce5bc26148"
  },
  {
   "record_id": "MN-VRF-000009",
   "version": 1,
   "prev_revision_sha256": "c8694d952bbc0ce1e06aa0506ab93be6cbaded0ed28452087a11b8ce5bc26148",
   "record_sha256": "f83262abbb50dacc741fe6f643204e8fb38acb29c77f67d9c85e295fd091400a"
  },
  {
   "record_id": "MN-VRF-000010",
   "version": 1,
   "prev_revision_sha256": "f83262abbb50dacc741fe6f643204e8fb38acb29c77f67d9c85e295fd091400a",
   "record_sha256": "b8ed31f29ca1e05b82256973377c3868b5473403c002edff2edcb6afaf47cd2b"
  },
  {
   "record_id": "MN-SRC-000001",
   "version": 1,
   "prev_revision_sha256": "b8ed31f29ca1e05b82256973377c3868b5473403c002edff2edcb6afaf47cd2b",
   "record_sha256": "1573097c592c4a1d080aa71d4086293ddc1e8e0f38258e1e9c9696bbfa5feac1"
  },
  {
   "record_id": "MN-SRC-000002",
   "version": 1,
   "prev_revision_sha256": "1573097c592c4a1d080aa71d4086293ddc1e8e0f38258e1e9c9696bbfa5feac1",
   "record_sha256": "069510a46c8e4515f9fce89d8662f3a7cbfeffcd6370508d0369438277ad8a61"
  },
  {
   "record_id": "MN-SRC-000003",
   "version": 1,
   "prev_revision_sha256": "069510a46c8e4515f9fce89d8662f3a7cbfeffcd6370508d0369438277ad8a61",
   "record_sha256": "fb81ef418e68f2845e760b33676f79dc1dcce0d6ad8e369f61160b413e377f50"
  },
  {
   "record_id": "MN-SRC-000004",
   "version": 1,
   "prev_revision_sha256": "fb81ef418e68f2845e760b33676f79dc1dcce0d6ad8e369f61160b413e377f50",
   "record_sha256": "8ab3002cb58d241cb13966e252b0c719209d6448f80d88c3dd0de651778035f6"
  },
  {
   "record_id": "MN-SRC-000005",
   "version": 1,
   "prev_revision_sha256": "8ab3002cb58d241cb13966e252b0c719209d6448f80d88c3dd0de651778035f6",
   "record_sha256": "c7136ed306c07fe96acdbf3c38fa0ab0403dc450634a308d736e6fc3e6da5353"
  },
  {
   "record_id": "MN-SRC-000006",
   "version": 1,
   "prev_revision_sha256": "c7136ed306c07fe96acdbf3c38fa0ab0403dc450634a308d736e6fc3e6da5353",
   "record_sha256": "5a4905472a05abe8cb27b4e7afa41e212edda5f0c981222e167c2de6c3b65a0c"
  },
  {
   "record_id": "MN-SRC-000007",
   "version": 1,
   "prev_revision_sha256": "5a4905472a05abe8cb27b4e7afa41e212edda5f0c981222e167c2de6c3b65a0c",
   "record_sha256": "13231b6c1c9d8b6f4a547cb9b4b2ae3bad025adb586a38b891f12f2b9f6ddb77"
  },
  {
   "record_id": "MN-SRC-000008",
   "version": 5,
   "prev_revision_sha256": "13231b6c1c9d8b6f4a547cb9b4b2ae3bad025adb586a38b891f12f2b9f6ddb77",
   "record_sha256": "dbada4383f5458c132147f701384d627840a58e5bfb4e1c6c4690d43ea502697"
  },
  {
   "record_id": "MN-SRC-000009",
   "version": 1,
   "prev_revision_sha256": "dbada4383f5458c132147f701384d627840a58e5bfb4e1c6c4690d43ea502697",
   "record_sha256": "3581bf76dbf3b3e9aec031ad84c925e725e31078914bc3c6345eb277022cb4bd"
  },
  {
   "record_id": "MN-SRC-000010",
   "version": 1,
   "prev_revision_sha256": "3581bf76dbf3b3e9aec031ad84c925e725e31078914bc3c6345eb277022cb4bd",
   "record_sha256": "9b26534561214ace99ba62d86de2b0aa8fc8f1558844fa286269e3012a683cca"
  },
  {
   "record_id": "MN-SRC-000011",
   "version": 1,
   "prev_revision_sha256": "9b26534561214ace99ba62d86de2b0aa8fc8f1558844fa286269e3012a683cca",
   "record_sha256": "7e4c32c4e7935d4665b32b5e8a4171daacc90c7ac69b744c1b46f4b0dd515942"
  },
  {
   "record_id": "MN-SRC-000012",
   "version": 1,
   "prev_revision_sha256": "7e4c32c4e7935d4665b32b5e8a4171daacc90c7ac69b744c1b46f4b0dd515942",
   "record_sha256": "a536215bd1b909e81a8351f6d5481d0e71f06387f13bda1a7990b567b940ca31"
  },
  {
   "record_id": "MN-SRC-000013",
   "version": 1,
   "prev_revision_sha256": "a536215bd1b909e81a8351f6d5481d0e71f06387f13bda1a7990b567b940ca31",
   "record_sha256": "b265aea191e1fd900f5ba6d3aa973a1a98c1dbd2d624ae816e2ec8a4eca8c32b"
  },
  {
   "record_id": "MN-SRC-000014",
   "version": 1,
   "prev_revision_sha256": "b265aea191e1fd900f5ba6d3aa973a1a98c1dbd2d624ae816e2ec8a4eca8c32b",
   "record_sha256": "f93e31322500b2c583cd4406acc95be82377ee22aed4dffae7a7a84175c42c0c"
  },
  {
   "record_id": "MN-SRC-000015",
   "version": 1,
   "prev_revision_sha256": "f93e31322500b2c583cd4406acc95be82377ee22aed4dffae7a7a84175c42c0c",
   "record_sha256": "eccbdf4d515a658647ff1c46656677059fef9944c4e81d6f64a61e138e25d4b0"
  },
  {
   "record_id": "MN-SRC-000016",
   "version": 1,
   "prev_revision_sha256": "eccbdf4d515a658647ff1c46656677059fef9944c4e81d6f64a61e138e25d4b0",
   "record_sha256": "01d20a9f3da585db8e58e0e3f61835b8b9facfd03f14d3001c4ec9de2a72eb9f"
  },
  {
   "record_id": "MN-SRC-000017",
   "version": 2,
   "prev_revision_sha256": "01d20a9f3da585db8e58e0e3f61835b8b9facfd03f14d3001c4ec9de2a72eb9f",
   "record_sha256": "b6a097bba8100d61fabfa97192ee470fafffe51bc795814754b2f334a8031f70"
  },
  {
   "record_id": "MN-SRC-000018",
   "version": 1,
   "prev_revision_sha256": "b6a097bba8100d61fabfa97192ee470fafffe51bc795814754b2f334a8031f70",
   "record_sha256": "1aad5f990aaa0d4a070df25033618a783b8aec0a2bb78f03a855fc54cf1ca413"
  },
  {
   "record_id": "MN-SRC-000019",
   "version": 1,
   "prev_revision_sha256": "1aad5f990aaa0d4a070df25033618a783b8aec0a2bb78f03a855fc54cf1ca413",
   "record_sha256": "a785d481dbf509c35b44d98bf19e3921553864d73ece18c9089f7ea823bb141f"
  },
  {
   "record_id": "MN-SRC-000020",
   "version": 1,
   "prev_revision_sha256": "a785d481dbf509c35b44d98bf19e3921553864d73ece18c9089f7ea823bb141f",
   "record_sha256": "2d6cb77eb79581551420a7f99d19e214c80c5a70db49406701d68e0ab253fe39"
  },
  {
   "record_id": "MN-SRC-000021",
   "version": 1,
   "prev_revision_sha256": "2d6cb77eb79581551420a7f99d19e214c80c5a70db49406701d68e0ab253fe39",
   "record_sha256": "b1e04379c3ecbdfba841631c5324ded7df4d6b76fccc0a8635acc36708dfdca0"
  },
  {
   "record_id": "MN-SRC-000022",
   "version": 1,
   "prev_revision_sha256": "b1e04379c3ecbdfba841631c5324ded7df4d6b76fccc0a8635acc36708dfdca0",
   "record_sha256": "ab187bbed0eb92901bc4ecd4a765c8a140883ff18e6c949d4307dac56819de7a"
  },
  {
   "record_id": "MN-SRC-000023",
   "version": 1,
   "prev_revision_sha256": "ab187bbed0eb92901bc4ecd4a765c8a140883ff18e6c949d4307dac56819de7a",
   "record_sha256": "f63f5abd2dfa6e19c12fc46c629b4c752ac001dc0d216077154c39a6c6f285d4"
  },
  {
   "record_id": "MN-SRC-000024",
   "version": 1,
   "prev_revision_sha256": "f63f5abd2dfa6e19c12fc46c629b4c752ac001dc0d216077154c39a6c6f285d4",
   "record_sha256": "f9f7a5242748b698ef7fcf346c7082cfd4e61117ebb586d4d85a6859c881719f"
  },
  {
   "record_id": "MN-SRC-000025",
   "version": 1,
   "prev_revision_sha256": "f9f7a5242748b698ef7fcf346c7082cfd4e61117ebb586d4d85a6859c881719f",
   "record_sha256": "056821fd969beb69b5e2b0ffa5ad42a1627e23291ee8caecf60e4c1a50c5622e"
  },
  {
   "record_id": "MN-SRC-000026",
   "version": 1,
   "prev_revision_sha256": "056821fd969beb69b5e2b0ffa5ad42a1627e23291ee8caecf60e4c1a50c5622e",
   "record_sha256": "a16a24937e8505d363798a50d88bf10cff6ad7019b2d4d0c77789fa2a68e1db8"
  },
  {
   "record_id": "MN-DEP-000001",
   "version": 1,
   "prev_revision_sha256": "a16a24937e8505d363798a50d88bf10cff6ad7019b2d4d0c77789fa2a68e1db8",
   "record_sha256": "f4a77e158d3508d1ed1d3d8a9c2541d83df7185c34a5054a815ab335ce7ebf7f"
  },
  {
   "record_id": "MN-DEP-000002",
   "version": 1,
   "prev_revision_sha256": "f4a77e158d3508d1ed1d3d8a9c2541d83df7185c34a5054a815ab335ce7ebf7f",
   "record_sha256": "8adeed5f8c3c9eecd28461b261274eeaee7e85c95d7f428b5dfe3ea06aa68bab"
  },
  {
   "record_id": "MN-DEP-000003",
   "version": 1,
   "prev_revision_sha256": "8adeed5f8c3c9eecd28461b261274eeaee7e85c95d7f428b5dfe3ea06aa68bab",
   "record_sha256": "ec9b9efaa86f3d27387cc563dcc2d403525951edaff0fcbbafcc4c7714289f60"
  },
  {
   "record_id": "MN-DEP-000004",
   "version": 1,
   "prev_revision_sha256": "ec9b9efaa86f3d27387cc563dcc2d403525951edaff0fcbbafcc4c7714289f60",
   "record_sha256": "485df89a40dcc7d054abd53766703b3b2ce40cbd2c386a1d780157dd35b08a83"
  },
  {
   "record_id": "MN-DEP-000005",
   "version": 1,
   "prev_revision_sha256": "485df89a40dcc7d054abd53766703b3b2ce40cbd2c386a1d780157dd35b08a83",
   "record_sha256": "f85eac8bd23be9d10d984f9a408073f09aac11e6c371a010518116968c741bfb"
  },
  {
   "record_id": "MN-DEP-000006",
   "version": 1,
   "prev_revision_sha256": "f85eac8bd23be9d10d984f9a408073f09aac11e6c371a010518116968c741bfb",
   "record_sha256": "b364aab1870b02309577a06a5b869f2625290af456b4cdcdd19ea1336af58547"
  },
  {
   "record_id": "MN-DEP-000007",
   "version": 1,
   "prev_revision_sha256": "b364aab1870b02309577a06a5b869f2625290af456b4cdcdd19ea1336af58547",
   "record_sha256": "23f9d093140b7c84dabdbea5bbb47a5f62a90222fb7f293c4f8e13d435924c7c"
  },
  {
   "record_id": "MN-DEP-000008",
   "version": 1,
   "prev_revision_sha256": "23f9d093140b7c84dabdbea5bbb47a5f62a90222fb7f293c4f8e13d435924c7c",
   "record_sha256": "cdd6ee1236f9e0d6cc8d772a9d67d5b5ac4c057d53159b6f7749d9da526d550a"
  },
  {
   "record_id": "MN-DEP-000009",
   "version": 1,
   "prev_revision_sha256": "cdd6ee1236f9e0d6cc8d772a9d67d5b5ac4c057d53159b6f7749d9da526d550a",
   "record_sha256": "ea12ace0d54a9cc4ca45338ee71ed6f59aaf670435b2c73d5e9526134237e2c5"
  },
  {
   "record_id": "MN-DEP-000010",
   "version": 1,
   "prev_revision_sha256": "ea12ace0d54a9cc4ca45338ee71ed6f59aaf670435b2c73d5e9526134237e2c5",
   "record_sha256": "a60c2c42f0639c80cf897c6d82ccabb7457aac72d197bc46c6e226380971b8a0"
  },
  {
   "record_id": "MN-DEP-000011",
   "version": 1,
   "prev_revision_sha256": "a60c2c42f0639c80cf897c6d82ccabb7457aac72d197bc46c6e226380971b8a0",
   "record_sha256": "432cf74ebdccd33de44bc0d68112fef35586f81c9cbd5a165ad02bc9f9f1550b"
  },
  {
   "record_id": "MN-DEP-000012",
   "version": 1,
   "prev_revision_sha256": "432cf74ebdccd33de44bc0d68112fef35586f81c9cbd5a165ad02bc9f9f1550b",
   "record_sha256": "cffb1143a9ad25c7d08c2bff2e65c4fcd647133f6d7400aee9f8dfbf4de89ab0"
  },
  {
   "record_id": "MN-DEP-000013",
   "version": 1,
   "prev_revision_sha256": "cffb1143a9ad25c7d08c2bff2e65c4fcd647133f6d7400aee9f8dfbf4de89ab0",
   "record_sha256": "0ac5619228fa385178da2aa7b5605c27503a62236fe74596b59ede85400d72c8"
  },
  {
   "record_id": "MN-DEP-000014",
   "version": 1,
   "prev_revision_sha256": "0ac5619228fa385178da2aa7b5605c27503a62236fe74596b59ede85400d72c8",
   "record_sha256": "e160484369f92a5b504b64bf20801ef14c626e65eaa12da31100620e76ee53c3"
  },
  {
   "record_id": "MN-DEP-000015",
   "version": 1,
   "prev_revision_sha256": "e160484369f92a5b504b64bf20801ef14c626e65eaa12da31100620e76ee53c3",
   "record_sha256": "7d9394343fa9f603e0583a29bbf5d2454347a4961ea70aea39c909fad8e3254c"
  },
  {
   "record_id": "MN-DEP-000016",
   "version": 1,
   "prev_revision_sha256": "7d9394343fa9f603e0583a29bbf5d2454347a4961ea70aea39c909fad8e3254c",
   "record_sha256": "d33befb4129066c417cbc38021c5f8f1b80d40c45ea98d2077af429e550fd4a7"
  },
  {
   "record_id": "MN-DEP-000017",
   "version": 1,
   "prev_revision_sha256": "d33befb4129066c417cbc38021c5f8f1b80d40c45ea98d2077af429e550fd4a7",
   "record_sha256": "c7f8ddfb728f17dee0af6069980d2cfd3576913de80d5b8c7c219618ffd94ccb"
  },
  {
   "record_id": "MN-CON-000001",
   "version": 1,
   "prev_revision_sha256": "c7f8ddfb728f17dee0af6069980d2cfd3576913de80d5b8c7c219618ffd94ccb",
   "record_sha256": "81afe4aa9891bfe42ba83df16c48b5ee3611ff1cb50c7c8a7b7e8a97e415c79b"
  },
  {
   "record_id": "MN-CON-000002",
   "version": 1,
   "prev_revision_sha256": "81afe4aa9891bfe42ba83df16c48b5ee3611ff1cb50c7c8a7b7e8a97e415c79b",
   "record_sha256": "9e285b06b38c35e0fa57539ec764779097dd9ad27bbf55c03c75ab3772b7e8d0"
  },
  {
   "record_id": "MN-CON-000003",
   "version": 1,
   "prev_revision_sha256": "9e285b06b38c35e0fa57539ec764779097dd9ad27bbf55c03c75ab3772b7e8d0",
   "record_sha256": "bc13d507c631ddb192b634bac0b4171ebc6cf9fbb841ebc30658b95f155f1137"
  },
  {
   "record_id": "MN-CON-000004",
   "version": 1,
   "prev_revision_sha256": "bc13d507c631ddb192b634bac0b4171ebc6cf9fbb841ebc30658b95f155f1137",
   "record_sha256": "06c65ca248350f05eb47a993845746a8d5df72928796abde7b45ca426558113b"
  },
  {
   "record_id": "MN-CON-000005",
   "version": 1,
   "prev_revision_sha256": "06c65ca248350f05eb47a993845746a8d5df72928796abde7b45ca426558113b",
   "record_sha256": "0a1965424c98d16af3ea60aa16da09376531e80a2a8f1bd2a4f07dd78cc143f7"
  },
  {
   "record_id": "MN-CON-000006",
   "version": 1,
   "prev_revision_sha256": "0a1965424c98d16af3ea60aa16da09376531e80a2a8f1bd2a4f07dd78cc143f7",
   "record_sha256": "85169f7811ead6a6bc25b98d57f78294796afa5e7b5dd3f69eaccd3e1366311c"
  },
  {
   "record_id": "MN-CON-000007",
   "version": 1,
   "prev_revision_sha256": "85169f7811ead6a6bc25b98d57f78294796afa5e7b5dd3f69eaccd3e1366311c",
   "record_sha256": "6e4a0dfef7b60725ef4efcacac3a091f6b16fcbd6bcd4fa19e7d209cce967050"
  },
  {
   "record_id": "MN-CON-000008",
   "version": 1,
   "prev_revision_sha256": "6e4a0dfef7b60725ef4efcacac3a091f6b16fcbd6bcd4fa19e7d209cce967050",
   "record_sha256": "c4cafabfbba598f3ff2f2d0b0e02f97bc6085c83d52dfc4f6ba97414229544f6"
  },
  {
   "record_id": "MN-PTH-000001",
   "version": 1,
   "prev_revision_sha256": "c4cafabfbba598f3ff2f2d0b0e02f97bc6085c83d52dfc4f6ba97414229544f6",
   "record_sha256": "2f6c86cf469f0608b2a5bb37f42c22e97506d0abb0e471e3735454eb1413c99a"
  },
  {
   "record_id": "MN-PTH-000002",
   "version": 1,
   "prev_revision_sha256": "2f6c86cf469f0608b2a5bb37f42c22e97506d0abb0e471e3735454eb1413c99a",
   "record_sha256": "1c43d7a65d31d75c097ff8b347ed0be93574bd87ff7d61078bd88b34b7c958e0"
  },
  {
   "record_id": "MN-PTH-000003",
   "version": 5,
   "prev_revision_sha256": "1c43d7a65d31d75c097ff8b347ed0be93574bd87ff7d61078bd88b34b7c958e0",
   "record_sha256": "cbe5813fa9945986daef75af836ab5294f96462f19d9f9d96118d92a43925ac8"
  },
  {
   "record_id": "c-prime",
   "version": 1,
   "prev_revision_sha256": "cbe5813fa9945986daef75af836ab5294f96462f19d9f9d96118d92a43925ac8",
   "record_sha256": "360ee331a2f6ae048c26addc23403c1d97c2804153df00e9376d24a4a78bca00"
  },
  {
   "record_id": "c-div",
   "version": 2,
   "prev_revision_sha256": "360ee331a2f6ae048c26addc23403c1d97c2804153df00e9376d24a4a78bca00",
   "record_sha256": "65f584f923c97e5ba1f619b1f71ee4b7ce971a4698d405d0ac338f1c1755e935"
  },
  {
   "record_id": "c-contra",
   "version": 2,
   "prev_revision_sha256": "65f584f923c97e5ba1f619b1f71ee4b7ce971a4698d405d0ac338f1c1755e935",
   "record_sha256": "a65c5df3e0fb7390c5d9d8af4cb58c23ab1f6514d4407913ee219d0bee75548e"
  },
  {
   "record_id": "c-induct",
   "version": 1,
   "prev_revision_sha256": "a65c5df3e0fb7390c5d9d8af4cb58c23ab1f6514d4407913ee219d0bee75548e",
   "record_sha256": "016a2e84abc7bf7192c67214ba6e28f907100e9f66a6f0fc26e3d2868289c2c4"
  },
  {
   "record_id": "c-right",
   "version": 1,
   "prev_revision_sha256": "016a2e84abc7bf7192c67214ba6e28f907100e9f66a6f0fc26e3d2868289c2c4",
   "record_sha256": "1fbe6f615805eab5f2c4b685b8dbe0c284c221911ffd757b051ab7e72b631631"
  },
  {
   "record_id": "MN-AGT-000001",
   "version": 1,
   "prev_revision_sha256": "1fbe6f615805eab5f2c4b685b8dbe0c284c221911ffd757b051ab7e72b631631",
   "record_sha256": "5dda97330319b8711de0d80b378ef7975b80f09ee52f820607c41a799f9a6aab"
  }
 ]
}
```
## PART 2 — Chain anchor (chain-anchor.json) — CHANGED, in full
Re-anchored in one step from the Cycle 15 base (103 entries; 104 at build time, before the pre-upload dedup fix).
- SHA-256: `61307bb5f7f342842eceb30e16a4637578882fdaaeb91defe4e47b06763140c8`
- Size: 1745 bytes.
## PART 2 (continued) — model/chain-anchor.json in full

```json
{
 "anchor_version": 1,
 "model_file": "model/mathnet-model-v1.json",
 "model_sha256": "3249ed3d180e817dcb792bc57461c42da66a12b1cb04e98dd2662d706db20976",
 "chain_tip_record_id": "MN-AGT-000001",
 "chain_tip_sha256": "5dda97330319b8711de0d80b378ef7975b80f09ee52f820607c41a799f9a6aab",
 "chain_cumulative_sha256": "18f05a21e96c47dd50c53d05775a098d52da97955cb7ce4dabc06f958e1d1fba",
 "chain_length": 103,
 "manifest_counts": {
  "theorems": 8,
  "proofs": 16,
  "formal_proofs": 9,
  "verification_runs": 10,
  "sources": 26,
  "dependencies": 17,
  "contributors": 8,
  "pathways": 3,
  "concepts": 5,
  "ai_agents": 1
 },
 "prev_chain_tip_sha256": "5dda97330319b8711de0d80b378ef7975b80f09ee52f820607c41a799f9a6aab",
 "prev_chain_cumulative_sha256": "1030610da35ecb5da2671fff73df2aff6808afc94341516dfa41ef55483844fd",
 "prev_chain_length": 92,
 "tombstones_sha256": "3f7472b17ed6b2a126b620f2a385c752c673dcd3884312423954c8d50187b478",
 "environment_sha256": "0086cad2083eb3bebcd26467ae51461d278ec2f035d79449a9b6c267a6434b93",
 "tombstone_count": 1,
 "tombstone_hashes": [
  "64ef62fe1cc5779b67b9c23605ceb4110d6adcd94ca72f96b8fbb1aaf3366424"
 ],
 "prev_tombstones_sha256": "3f7472b17ed6b2a126b620f2a385c752c673dcd3884312423954c8d50187b478",
 "prev_environment_sha256": "3b7a930ee2be092108cfd9aa51b517d1f03523db1cee204e598745bb77e2219e",
 "anchored_utc": "2026-12-06T02:48:33.119043+00:00",
 "anchored_by": "MN-AGT-000001",
 "anchor_reason": "Cycle 16: Fermat's Little Theorem admitted as theorem #8 (MN-THM-000008) with MN-VRF-000010 minted from pipeline PASS run run-20261206T021246938187Z.json; pre-upload fix per Gemini Cycle 17 verdict: duplicate Euler contributor record deduplicated - Leonhard Euler reuses the existing contributor record"
}
```
## PART 4 — Generated-HTML test suite (test_prototype.py) — CHANGED, in full
New R12 (hero + Lean Centre copy derived from the model), R13 (graph geometry at default zoom, conservative char-width estimates, no PIL), R14 (graph interactivity present). Default HTML v16.
- SHA-256: `cd05089c2dfcb80cc2f964662a2563e7aa907c89979aeb3c72ea9c72ef7c9978`
- Size: 44857 bytes.
## PART 4 (continued) — model/test_prototype.py in full

```python
#!/usr/bin/env python3
"""MATHNET generated-HTML code/data test suite — MN-BL-02 (Cycle 4, Step 3a).

Checks the GENERATED HTML FILE's data and code presence — it is NOT a
browser/rendered-page check: it cannot see 390px layout, scroll
restoration behaviour, or how the page renders (that is MN-BL-03,
blocked — it needs a browser task). R5/R6/R6b are code-presence
checks, honestly labelled as such. Run against a generated prototype:

  python3 test_prototype.py [generated-prototype-v16.html] [mathnet-model-v1.json]

Exit 0 only if every check passes; exit 1 otherwise, with the failing
check named. No model file, prototype HTML or GitHub state is changed
by this script — it only reads them. The suite never crashes: a
malformed input fails with a named check, never a traceback.

Checks (backlog MN-BL-02):
  R1  Theorem count matches the model, with MN- IDs matching the model.
  R2  0 "NQE" / "Theorem 8.7" / "Jensen" strings in the page
      (case-insensitive).
  R3  Dependency edges: count derived from the model, every endpoint
      resolving to a theorem (legacy id) or concept id; the
      theorem->theorem edge sqrt2 -> pythagoras is present.
  R4  Evidence "tables" have 5 rows per proof: each PROOFS entry's
      evidence array is exactly the 5 dimension labels, values in
      {present, absent, unknown}, and the values match the model
      main proof's evidence for that theorem.
  R5  Back-nav + scroll-restoration CODE present (detailOrigin,
      openDetail(id, origin), dynamic back label, showView
      (detailOrigin), detailReturnScroll / detailReturnLevel /
      backFromDetail) — code-presence only, not a rendering check.
  R6  Wrapping CSS code present: `.term pre` wraps
      (white-space:pre-wrap, overflow-wrap:anywhere,
      word-break:break-word) and `td.note` wraps
      (overflow-wrap:anywhere, word-break:break-word) —
      code-presence only, not a rendering check.
  R7  Footer model counts match the model (theorems, proof records,
      dependency edges + theorem->theorem count, formal proofs,
      verification runs).
  R8  LEVELS visit arrays and POS (actually parsed, not substring
      search) contain all theorem legacy ids; no duplicate MN- IDs
      or proof ids in PROOFS. POS is parsed with extract_js_array
      (real json.loads) — Cycle 15: the Cycle 14 regex only masked
      the unquoted-key generator bug; a regex can "see" a key that
      JavaScript cannot parse.
  R9  Footer surfaces the latest Lean verification re-run from
      lean-test/runs/latest.json — result, run file, run_finished_utc
      and verify_file_sha256 prefix must match latest.json EXACTLY.
      If the latest run is ERROR, the page must also carry the
      prominent top-of-page banner with the wording "verification
      status unconfirmed" (and must not carry one when the latest run
      is PASS). If the latest run is FAIL, the page must carry the
      banner with the wording "verification FAILED" — and a FAIL
      banner is only lawful when NO formal proof in the model still
      claims verification_status == "verified" AND no proof with a
      formalisation still shows dimension 3 as "present" (the
      generator refuses a FAIL build otherwise — see
      build_prototype.py step 12b, Cycle 8 fail-closed build,
      Cycle 10 dim3 refinement). The banner's result group must
      equal the run result and its timestamp group must equal
      run_finished_utc (Cycle 10 — the Cycle 8 tightening claimed
      this but only ever checked the wording group). The footer
      qualification note must be present iff the latest run is not
      PASS. In the FAIL state the banner and the footer note must
      say the per-proof "Formal Lean verification" rows read
      "absent" and must NOT claim "present" rows exist (Cycle 12 —
      there are none: the generator refuses a FAIL build until every
      formalised proof's dimension 3 is "absent"). If latest.json
      is missing, malformed or SHA-mismatched, R9 FAILS (the
      generator refuses to ship in that case — see
      build_prototype.py step 12b).
  R12 Hero + Lean Centre copy derived from the model (counts, the
      VerifyClassics examples from the Lean file, the axiom audit
      from the latest run, the run-date ver-box) — the v15 page said
      "Four records" / "four classical theorems" / "the five checks"
      beside a footer claiming 7 theorems and 8 formal proofs.
  R13 Graph geometry at default zoom, with a conservative char-width
      estimate (no PIL in the suite): every label box inside the
      900x520 viewBox, no label-box overlap, no label on another
      node's circle, every edge label inside the viewBox and clear of
      node labels/circles. (Edge-line crossings are not asserted:
      the one remaining crossing is a known accepted residual.)
  R14 Graph interactivity present: hover-preview data (proofCount)
      + div, edge source + relationship on every EDGES entry,
      drag/highlight handlers. Code/data presence only — the
      interaction logic is exercised by the node test in
      cycle16-break-scripts/break_interactivity.py.
  R10 checkTag matches the model (Cycle 10): a PROOFS entry's
      checkTag is "lean" iff its main proof's dimension 3
      ("Formal Lean verification") is "present", else "none" —
      the generator derives it, never hardcodes it.
  R11 emitted JavaScript parses (Cycle 15): node --check on the
      page's <script> block when node is on PATH, and always a
      real JSON parse of every emitted data block (PROOFS,
      CONCEPTS, EDGES, POS, SHORT_LABEL). Either mechanism failing
      fails R11, and the generator refuses to ship (step 13).
      v14 shipped an unquoted `euclid-lemma` key — a JS
      SyntaxError that broke the whole app UI — because no check
      ever parsed the emitted JavaScript.
"""
import json
import re
import sys
from pathlib import Path

_HERE = Path(__file__).resolve().parent
# Cycle 12 (CI observation, runs #1–#4): the defaults used to be
# bare relative paths, so the suite only worked when run from
# model/ — CI runs `python3 model/test_prototype.py` from the repo
# root and died with "cannot read html/model". The defaults are now
# resolved from this file's own location, so the suite works from
# ANY working directory.
HTML = sys.argv[1] if len(sys.argv) > 1 else str(_HERE / "generated-prototype-v16.html")
MODEL = sys.argv[2] if len(sys.argv) > 2 else str(_HERE / "mathnet-model-v1.json")

DIM_LABELS = [
    "Established literature proof",
    "Peer-reviewed publication",
    "Formal Lean verification",
    "Independent reproduction",
    "AI contribution",
]
DIM_KEYS = [
    "established_proof_in_literature",
    "peer_reviewed_publication",
    "formal_lean_verification",
    "independent_reproduction",
    "ai_contribution",
]
VALUES = {"present", "absent", "unknown"}

fails = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (f" — {detail}" if detail else ""))
    if not ok:
        fails.append(name)


def extract_js_array(html, var):
    """Return the parsed JSON value of `var NAME = [...];` in the HTML.

    Returns None if the declaration is absent or unparseable — the
    caller fails a named check instead of crashing.
    """
    m = re.search(r"var " + re.escape(var) + r" = (\[.*?\]|\{.*?\});",
                  html, re.S)
    if not m:
        return None
    try:
        return json.loads(m.group(1))
    except (ValueError, json.JSONDecodeError):
        return None


print(f"MATHNET generated-HTML code/data test suite — MN-BL-02 (Cycle 4)")
print(f"  html={HTML} model={MODEL}")

try:
    html = open(HTML, encoding="utf-8").read()
except OSError as e:
    print(f"FAIL cannot read html: {e}")
    sys.exit(1)
try:
    model = json.load(open(MODEL, encoding="utf-8"))
except (OSError, ValueError) as e:
    print(f"FAIL cannot read model: {e}")
    sys.exit(1)

try:
    proofs = extract_js_array(html, "PROOFS")
    concepts = extract_js_array(html, "CONCEPTS")
    edges = extract_js_array(html, "EDGES")
    check("R0 PROOFS/CONCEPTS/EDGES parse as JSON",
          isinstance(proofs, list) and isinstance(concepts, list)
          and isinstance(edges, list),
          f"proofs={type(proofs).__name__} concepts={type(concepts).__name__} "
          f"edges={type(edges).__name__}")
    if not isinstance(proofs, list):
        proofs = []
    if not isinstance(concepts, list):
        concepts = []
    if not isinstance(edges, list):
        edges = []

    model_thm_ids = [t["id"] for t in model["theorems"]]
    legacy = {t["id"]: t["legacy_id"] for t in model["theorems"]}
    legacy_ids = set(legacy.values())
    concept_ids = {c["id"] for c in concepts if isinstance(c, dict)}

    # --- R1: theorem count matches the model, MN- IDs match the model ---
    # Cycle 12: the count is derived from the model, never hardcoded
    # (the old `len(proofs) == 4` would break the suite the day
    # theorem #5 is admitted).
    mn_ids = [p.get("mnId") if isinstance(p, dict) else None for p in proofs]
    check("R1 theorem count matches the model, MN- IDs match the model",
          len(proofs) == len(model["theorems"])
          and sorted(mn_ids) == sorted(model_thm_ids),
          f"{len(proofs)} proofs, mnIds={mn_ids}, model={model_thm_ids}")

    # --- R2: forbidden strings absent (case-insensitive) ---
    low = html.lower()
    bad = {s: low.count(s.lower()) for s in ("NQE", "Theorem 8.7", "Jensen")}
    check("R2 0 forbidden strings (NQE / Theorem 8.7 / Jensen, case-insensitive)",
          all(v == 0 for v in bad.values()), f"counts={bad}")

    # --- R3: edges resolve, count derived from the model ---
    tt_model = [d for d in model["dependencies"]
                if d["from_kind"] == "theorem" and d["to_kind"] == "theorem"]

    def edge_endpoints(e):
        """(source, target) of an edge, None for any missing element.

        A short or non-list edge must fail R3 as unresolved — never
        crash the suite with IndexError (Cycle 4 break test caught
        the first fix missing this: the unresolved comprehension
        itself indexed e[1]).
        """
        if isinstance(e, (list, tuple)):
            return (e[0] if len(e) > 0 else None,
                    e[1] if len(e) > 1 else None)
        return (None, None)

    unresolved = []
    for e in edges:
        a, b = edge_endpoints(e)
        if a not in legacy_ids | concept_ids or b not in legacy_ids | concept_ids:
            unresolved.append((a, b))
    tt_present = any(isinstance(e, (list, tuple)) and len(e) >= 2
                     and e[0] == "sqrt2" and e[1] == "pythagoras"
                     for e in edges)
    check("R3 edges count matches model, all endpoints resolve",
          len(edges) == len(model["dependencies"]) and not unresolved,
          f"{len(edges)} edges in page, {len(model['dependencies'])} in model, "
          f"unresolved={unresolved}")
    # Cycle 13, Gemini Cycle 13 (d)1: the count was `== 1` until
    # Cycle 13 — but admitting FTA adds a second theorem→theorem
    # edge (sqrt2 -> fta), so the count is now 2 and the old
    # equality would fail the suite on a lawful admission. The
    # Cycle 12 log §1 Finding 6 wrongly claimed this had already
    # been changed to >= 1; the file still had == 1 — the log was
    # wrong, the file is the truth, and this is the correction.
    check("R3b theorem->theorem edge sqrt2 -> pythagoras present",
          tt_present and len(tt_model) >= 1,
          f"model theorem->theorem edges={len(tt_model)}")

    # --- R4: evidence 5 rows per proof, labels + values match the model ---
    main_proof = {}
    for t in model["theorems"]:
        main = next((p for p in model["proofs"]
                     if p["theorem_id"] == t["id"]
                     and p["route_class"] == "main"), None)
        if main is None:
            check("R4 model main proof exists for every theorem", False,
                  f"no main proof for {t['id']}")
        else:
            main_proof[t["id"]] = main
    r4_ok = True
    r4_detail = []
    for p in proofs:
        if not isinstance(p, dict):
            r4_ok = False
            r4_detail.append(f"non-object PROOFS entry: {p!r}")
            continue
        ev = p.get("evidence")
        if not isinstance(ev, list) or len(ev) != 5:
            r4_ok = False
            r4_detail.append(f"{p.get('mnId')}: {len(ev) if isinstance(ev, list) else 'not-a-list'} rows")
            continue
        labels = [row[0] for row in ev if isinstance(row, list) and len(row) >= 2]
        values = [row[1] for row in ev if isinstance(row, list) and len(row) >= 2]
        if labels != DIM_LABELS or any(v not in VALUES for v in values):
            r4_ok = False
            r4_detail.append(f"{p.get('mnId')}: labels/values wrong: {labels} {values}")
            continue
        # values must match the model main proof's evidence, in DIM_KEYS order
        if p.get("mnId") not in main_proof:
            r4_ok = False
            r4_detail.append(f"{p.get('mnId')}: no such theorem in the model")
            continue
        expected = [main_proof[p["mnId"]]["evidence"][k]["value"] for k in DIM_KEYS]
        if values != expected:
            r4_ok = False
            r4_detail.append(f"{p.get('mnId')}: page values {values} != model {expected}")
    check("R4 evidence 5 rows per proof, labels + values match model",
          r4_ok and len(proofs) == len(model["theorems"]),
          "; ".join(r4_detail) if r4_detail else
          f"{len(proofs)} proofs x 5 rows, values match model")

    # --- R5: back-nav + scroll-restoration CODE present (code-presence only) ---
    needles = [
        "var detailOrigin = 'explore';",
        "function openDetail(id, origin){",
        "detailOrigin = origin || 'explore';",
        "showView(detailOrigin)",
        "backFromDetail",
        "detailReturnScroll = window.scrollY;",
        "detailReturnLevel = L.n;",
        "window.scrollTo({top:detailReturnScroll});",
        "Back to Graph",
        "Back to Proof Journey",
        "Back to Explore",
    ]
    missing = [n for n in needles if n not in html]
    check("R5 back-nav + scroll-restoration code present (code-presence only, not a rendering check)",
          not missing, f"missing={missing}" if missing else f"{len(needles)} needles present")

    # --- R6: wrapping CSS code present (code-presence only) ---
    term = re.search(r"\.term pre\{([^}]*)\}", html)
    note = re.search(r"table\.evidence td\.note\{([^}]*)\}", html)
    term_ok = bool(term) and all(s in term.group(1) for s in
                                 ("white-space:pre-wrap", "overflow-wrap:anywhere",
                                  "word-break:break-word"))
    note_ok = bool(note) and all(s in note.group(1) for s in
                                 ("overflow-wrap:anywhere", "word-break:break-word"))
    check("R6 lean code-block wrapping CSS present (.term pre) (code-presence only)",
          term_ok, f"rule={'found' if term else 'MISSING'}")
    check("R6b evidence-cell wrapping CSS present (td.note) (code-presence only)",
          note_ok, f"rule={'found' if note else 'MISSING'}")

    # --- R7: footer model counts match the model ---
    fm = re.search(
        r"Data model:.*?(\d+) theorems, (\d+) proof records, "
        r"(\d+) dependency edges \((\d+) theorem→theorem\), "
        r"(\d+) formal proofs, (\d+) verification runs\.", html)
    expected = (len(model["theorems"]), len(model["proofs"]),
                len(model["dependencies"]), len(tt_model),
                len(model["formal_proofs"]), len(model["verification_runs"]))
    # Cycle 15 (own finding): the template's original Data model
    # paragraph (stale "4 theorems…") used to survive alongside the
    # derived one, so the page showed two contradictory counts. The
    # generator now removes it — exactly one "Data model:" paragraph
    # may remain.
    _dm_count = html.count("Data model:")
    check("R7 footer model counts match the model",
          bool(fm) and tuple(int(x) for x in fm.groups()) == expected
          and _dm_count == 1,
          f"footer={fm.groups() if fm else 'NOT FOUND'} expected={expected}; "
          f"'Data model:' paragraphs={_dm_count} (must be 1)")

    # --- R8: LEVELS visit arrays + POS actually parsed (no substring search) ---
    # Cycle 15, Gemini Cycle 15 (c): the Cycle 14 regex
    # ([\w-]+):\{x: only masked the generator bug — it could "see"
    # the hyphenated key but never checked the JavaScript was valid.
    # POS is now parsed with extract_js_array (real json.loads):
    # unquoted keys (euclid-lemma:{...}) fail to parse, so R8 fails
    # on the exact bug that shipped in v14.
    pos_obj = extract_js_array(html, "POS")
    pos_ids = set(pos_obj.keys()) if isinstance(pos_obj, dict) else set()
    pos_ok = isinstance(pos_obj, dict) and pos_ids == legacy_ids
    levels_m = re.search(r"var LEVELS = \[(.*?)\n\];", html, re.S)
    visit_ids = set()
    levels_ok = False
    if levels_m:
        for visit in re.findall(r"visit:\[([^\]]*)\]", levels_m.group(1)):
            visit_ids |= set(re.findall(r'"([^"]+)"', visit))
        levels_ok = legacy_ids <= visit_ids
    check("R8 LEVELS visit arrays + POS (parsed) contain all theorem legacy ids",
          levels_ok and pos_ok,
          f"POS ids={sorted(pos_ids)} visit ids={sorted(visit_ids)} "
          f"legacy={sorted(legacy_ids)}")
    check("R8b no duplicate MN- IDs or proof ids",
          len(mn_ids) == len(set(mn_ids)) and
          len({p.get("id") if isinstance(p, dict) else None for p in proofs}) == len(proofs),
          f"mnIds={mn_ids}")

    # --- R9: footer surfaces the latest Lean verification re-run ---
    # Exact equality with latest.json: result, run file,
    # run_finished_utc and verify_file_sha256 prefix. Banner
    # presence AND wording must match the result (Cycle 8): ERROR
    # -> banner "verification status unconfirmed"; FAIL -> banner
    # "verification FAILED", lawful only when no formal proof still
    # claims verified; PASS -> no banner. The footer qualification
    # note must be present iff the latest run is not PASS. Missing /
    # malformed / SHA-mismatched latest.json FAILS R9 (the generator
    # refuses to ship in that case, so a committed page that fails R9
    # here is stale or hand-edited).
    latest_path = (Path(MODEL).resolve().parent.parent / "lean-test"
                   / "runs" / "latest.json")
    r9_ok = False
    r9_detail = ""
    try:
        latest = json.loads(latest_path.read_text(encoding="utf-8"))
        run_result = latest.get("result")
        run_file = latest.get("run_file")
        run_when = latest.get("run_finished_utc")
        lat_env = latest.get("environment", {})
        lat_sha = str(lat_env.get("verify_file_sha256", ""))
        model_env = model.get("environment", {})
        disk_sha = ""
        for _field, _rel in (("verify_file_sha256",
                              model_env.get("verify_file")),
                             ("test_file_sha256",
                              model_env.get("test_file"))):
            if _rel:
                import hashlib as _hl
                disk_sha = _hl.sha256(
                    (Path(MODEL).resolve().parent.parent / _rel
                     ).read_bytes()).hexdigest()
                if not (lat_env.get(_field) == model_env.get(_field)
                        == disk_sha):
                    raise ValueError(
                        f"latest.json {_field} mismatch: latest="
                        f"{str(lat_env.get(_field))[:12]} model="
                        f"{str(model_env.get(_field))[:12]} "
                        f"disk={disk_sha[:12]}")
        fm9 = re.search(
            r"Latest Lean verification re-run: <strong>(PASS|FAIL|ERROR)</strong>"
            r" — (\S+) \([^;]+; run_finished_utc ([^;]+); "
            r"verify_file_sha256 ([0-9a-f]{12})",
            html)
        banner_m = re.search(
            r'<div id="lean-check-banner"[^>]*>.*?Latest automated Lean '
            r"check: <strong>(PASS|FAIL|ERROR)</strong> \(([^)]+)\)"
            r" — (verification status unconfirmed|verification FAILED)\.",
            html, re.S)
        # Banner group(1) must equal the run result; group(2) must
        # equal run_finished_utc; the wording must match the result.
        # Cycle 10, Gemini Cycle 9 (c) Gap 3 / (a): the Cycle 8
        # code only ever checked group(3) — a banner claiming the
        # wrong result or the wrong timestamp passed. All three
        # groups are asserted now.
        expected_wording = {"ERROR": "verification status unconfirmed",
                            "FAIL": "verification FAILED"}.get(run_result)
        # PASS expects no banner at all, so there is no wording to
        # check; ERROR/FAIL require the banner with the exact wording.
        banner_wording_ok = (True if run_result == "PASS" else
                             bool(banner_m) and bool(expected_wording)
                             and banner_m.group(1) == run_result
                             and banner_m.group(2) == run_when
                             and banner_m.group(3) == expected_wording)
        # A FAIL banner is only lawful when no formal proof still
        # claims verified (Cycle 8 fail-closed build) AND no proof
        # with a formalisation still shows dimension 3 as "present"
        # (Cycle 10, Gemini Cycle 9 (c) Gap 2 — the generator
        # refuses a FAIL build on either condition, so R9 must
        # mirror both).
        still_verified = [f["id"] for f in model.get("formal_proofs", [])
                          if f.get("verification_status") == "verified"]
        dim3_present = [p["id"] for p in model.get("proofs", [])
                        if p.get("formalisation")
                        and p.get("evidence", {}).get(
                            "formal_lean_verification", {}).get("value")
                        == "present"]
        fail_banner_lawful = (run_result != "FAIL"
                              or (not still_verified
                                  and not dim3_present))
        banner_ok = ((run_result in ("FAIL", "ERROR")) == bool(banner_m)
                     and banner_wording_ok and fail_banner_lawful)
        # Footer qualification note present iff result != PASS.
        note_m = re.search(
            r"Note: the latest re-run (did not pass|FAILED) —",
            html)
        note_ok = (run_result != "PASS") == bool(note_m)
        if note_m and run_result != "PASS":
            note_ok = note_ok and (
                (run_result == "ERROR"
                 and note_m.group(1) == "did not pass")
                or (run_result == "FAIL"
                    and note_m.group(1) == "FAILED"))
        # Cycle 12, Gemini Cycle 11 (c) Defect 2: in the FAIL state
        # the banner and the footer note must say the per-proof
        # "Formal Lean verification" rows read "absent" and must NOT
        # claim "present" rows exist — there are none (the generator
        # refuses a FAIL build until every formalised proof's
        # dimension 3 is "absent"). The ERROR wording keeps its
        # "present" rows claim: in the ERROR state the proofs still
        # claim verified and the rows really are on the page.
        fail_text_ok = True
        fail_text_detail = ""
        if run_result == "FAIL":
            banner_full_m = re.search(
                r'<div id="lean-check-banner"[^>]*>(.*?)</div>',
                html, re.S)
            banner_full = banner_full_m.group(1) if banner_full_m else ""
            note_full_m = re.search(
                r"Note: the latest re-run FAILED —(.*?)</em>",
                html, re.S)
            note_full = note_full_m.group(0) if note_full_m else ""
            fail_text_ok = ("absent" in banner_full
                            and "present" not in banner_full
                            and "absent" in note_full
                            and "present" not in note_full)
            fail_text_detail = (f"FAIL banner text={'OK' if ('absent' in banner_full and 'present' not in banner_full) else 'WRONG'}; "
                                f"FAIL footer note text={'OK' if ('absent' in note_full and 'present' not in note_full) else 'WRONG'}")
        if (fm9 and fm9.group(1) == run_result
                and fm9.group(2) == run_file
                and fm9.group(3) == run_when
                and lat_sha.startswith(fm9.group(4))
                and banner_ok and note_ok and fail_text_ok):
            r9_ok = True
            r9_detail = (f"footer shows {run_result} — {run_file} "
                         f"({run_when}, sha {fm9.group(4)}…); "
                         f"banner {'present' if banner_m else 'absent'} "
                         f"with result wording; footer note "
                         f"{'present' if note_m else 'absent'} "
                         f"as required for {run_result}")
        else:
            r9_detail = (f"latest.json result={run_result} file={run_file} "
                         f"when={run_when} sha={lat_sha[:12]}; footer="
                         f"{fm9.groups() if fm9 else 'NOT FOUND'}; "
                         f"banner={'present' if banner_m else 'absent'} "
                         f"(required iff FAIL/ERROR, result + timestamp "
                         f"+ wording must match latest.json); banner "
                         f"groups={banner_m.groups() if banner_m else 'NONE'}; "
                         f"footer note={'present' if note_m else 'absent'} "
                         f"(required iff not PASS); still-verified proofs="
                         f"{still_verified}; dim3 still present="
                         f"{dim3_present}"
                         + (f"; {fail_text_detail}" if fail_text_detail else ""))
    except (OSError, ValueError) as e:
        r9_detail = f"latest.json unreadable or mismatched ({latest_path}): {e}"
    check("R9 footer latest Lean re-run matches latest.json exactly "
          "(result + run file + run_finished_utc + sha prefix; banner "
          "iff FAIL/ERROR with result + timestamp + wording; FAIL banner "
          "only when no proof still claims verified and no formalised "
          "proof's dim3 is still present; footer note iff not PASS)",
          r9_ok, r9_detail)

    # --- R10: checkTag matches the model (Cycle 10, (c) Gap 2) ---
    # The generator derives checkTag from the main proof's dimension
    # 3: "lean" iff "Formal Lean verification" is "present", else
    # "none". A hardcoded "lean" would keep a flipped proof under
    # the page's Lean filter.
    r10_ok = True
    r10_detail = []
    for p in proofs:
        if not isinstance(p, dict):
            continue
        main = main_proof.get(p.get("mnId"))
        if main is None:
            continue
        expected_tag = ("lean" if main["evidence"]
                        ["formal_lean_verification"]["value"] == "present"
                        else "none")
        if p.get("checkTag") != expected_tag:
            r10_ok = False
            r10_detail.append(
                f"{p.get('mnId')}: checkTag={p.get('checkTag')!r} "
                f"expected {expected_tag!r} (dim3="
                f"{main['evidence']['formal_lean_verification']['value']})")
    check("R10 checkTag matches the model (lean iff formal Lean "
          "verification present, else none)",
          r10_ok and len(proofs) == len(model["theorems"]),
          "; ".join(r10_detail) if r10_detail else
          f"{len(proofs)} proofs, checkTag derived from dim3")

    # --- R11: emitted JavaScript parses (Cycle 15, Gemini Cycle 15 (c)) ---
    # v14 shipped `euclid-lemma:{x:775,y:430}` — a JS SyntaxError
    # that broke the entire app UI in a browser — because no check
    # ever parsed the emitted JavaScript; the R8 regex only masked
    # it. Two mechanisms, both recorded in the detail:
    #   (1) if `node` is on PATH, node --check on the page's whole
    #       <script> block — a real JS parse of everything the
    #       browser will execute;
    #   (2) ALWAYS: json.loads of every emitted JSON data block
    #       (PROOFS, CONCEPTS, EDGES, POS, SHORT_LABEL) via
    #       extract_js_array — the data blocks are JSON by
    #       construction, so an unquoted key or a truncated block
    #       fails here even where node is unavailable (e.g. a minimal
    #       CI image). Either mechanism failing fails R11, and the
    #       generator refuses to ship (step 13 runs this suite).
    import shutil as _shutil
    import subprocess as _subprocess
    import tempfile as _tempfile
    r11_detail = []
    r11_ok = True
    _script_ms = re.findall(r"<script>(.*?)</script>", html, re.S)
    _node = _shutil.which("node")
    _tf_path = None
    if _node:
        try:
            with _tempfile.NamedTemporaryFile("w", suffix=".js",
                                              delete=False,
                                              encoding="utf-8") as _tf:
                _tf.write("\n".join(_script_ms))
                _tf_path = _tf.name
            _node_run = _subprocess.run([_node, "--check", _tf_path],
                                        capture_output=True, text=True)
            if _node_run.returncode != 0:
                r11_ok = False
                _err_lines = _node_run.stderr.strip().splitlines()
                r11_detail.append("node --check FAILED: "
                                  + (_err_lines[0] if _err_lines else ""))
            else:
                r11_detail.append(f"node --check OK "
                                  f"({len(_script_ms)} script block(s))")
        except OSError as _e:
            r11_ok = False
            r11_detail.append(f"node --check could not run: {_e}")
        finally:
            if _tf_path:
                try:
                    Path(_tf_path).unlink()
                except OSError:
                    pass
    else:
        r11_detail.append("node not on PATH — JS syntax check falls "
                          "back to JSON data-block parse only")
    for _var in ("PROOFS", "CONCEPTS", "EDGES", "POS", "SHORT_LABEL"):
        if extract_js_array(html, _var) is None:
            r11_ok = False
            r11_detail.append(f"{_var} block does not parse as JSON")
    check("R11 emitted JavaScript parses (node --check on <script> "
          "+ JSON parse of data blocks)",
          r11_ok and len(_script_ms) >= 1,
          "; ".join(r11_detail) if r11_detail else "no script block found")

    # --- R12: hero + Lean Centre copy derived from the model (Cycle 16,
    #       live-page fixes #1 and #2) ---
    # v15 shipped a hero saying "Four records" / "4 established proven
    # results" and a Lean Centre saying "the four classical theorems" /
    # "the five checks" beside a footer claiming 7 theorems and 8
    # formal proofs. The generator now derives all of it: hero counts
    # from len(theorems), Lean Centre counts from the formalised
    # theorems / formal proofs, the VerifyClassics examples from the
    # Lean file, the axiom audit from the latest run record. Assert the
    # derived strings are present and the four known-stale strings are
    # gone; the old v15 HTML fails this check.
    import datetime as _dt
    _NUMWORDS = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five",
                 6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten",
                 11: "eleven", 12: "twelve"}
    _nw = lambda n: _NUMWORDS.get(n, str(n))
    _n_thm = len(model["theorems"])
    _n_form = len({p["theorem_id"] for p in model["proofs"]
                   if p.get("formalisation")})
    _n_fml = len(model["formal_proofs"])
    r12_detail = []
    r12_ok = True
    if f"{_nw(_n_thm).capitalize()} records here are established results" not in html:
        r12_ok = False
        r12_detail.append("hero tagline does not carry the model theorem count")
    if f"<b>{_n_thm}</b>&nbsp; established proven results" not in html:
        r12_ok = False
        r12_detail.append("hero pill does not carry the model theorem count")
    if f"the {_nw(_n_form)} classical theorems" not in html:
        r12_ok = False
        r12_detail.append("Lean section-sub does not carry the formalised-theorem count")
    if f"VerifyClassics.lean — the {_nw(_n_fml)} checks" not in html:
        r12_ok = False
        r12_detail.append("VerifyClassics heading does not carry the formal-proof count")
    for _stale in ("four classical theorems", "the five checks",
                   "four results exists", "four theorems were type-checked",
                   "Four records here are established results",
                   "<b>4</b>&nbsp; established proven results"):
        if _stale in html:
            r12_ok = False
            r12_detail.append(f"stale copy still present: {_stale!r}")
    # The VerifyClassics <pre> must show every formal proof's
    # declaration, and the axiom audit <pre> every declaration's axiom
    # line — both derived from the Lean file / latest run, not from a
    # stale 5-example excerpt.
    _vc_m = re.search(r"VerifyClassics\.lean — the .*? checks</span></div>\s*<pre>(.*?)</pre>",
                      html, re.S)
    _ax_m = re.search(r"Axiom audit — #print axioms.*?</span></div>\s*<pre>(.*?)</pre>",
                      html, re.S)
    _decls = [f["mathlib_declaration"] for f in model["formal_proofs"]]
    if not _vc_m:
        r12_ok = False
        r12_detail.append("VerifyClassics code block not found")
    else:
        for _d in _decls:
            if _d not in _vc_m.group(1):
                r12_ok = False
                r12_detail.append(f"VerifyClassics block missing declaration {_d}")
    if not _ax_m:
        r12_ok = False
        r12_detail.append("axiom audit block not found")
    else:
        for _d in _decls:
            if f"'{_d}' depends on axioms:" not in _ax_m.group(1):
                r12_ok = False
                r12_detail.append(f"axiom audit missing declaration {_d}")
    # Run-date ver-box carries the latest run's date (same source as R9).
    try:
        _latest12 = json.loads(latest_path.read_text(encoding="utf-8"))
        _run_date12 = _dt.datetime.fromisoformat(
            _latest12.get("run_finished_utc", "")).strftime("%-d %b %Y")
        if f"{_run_date12} · two runs" not in html:
            r12_ok = False
            r12_detail.append(f"Run-date ver-box does not say {_run_date12}")
    except (OSError, ValueError) as _e:
        r12_ok = False
        r12_detail.append(f"latest.json unreadable for run date: {_e}")
    check("R12 hero + Lean Centre copy derived from the model "
          "(counts, VerifyClassics examples, axiom audit, run date)",
          r12_ok,
          "; ".join(r12_detail) if r12_detail else
          f"{_n_thm} theorems, {_n_form} formalised, {_n_fml} formal proofs")

    # --- R13: graph geometry at default zoom (Cycle 16, live-page
    #       fix #3) ---
    # The v15 layout had the sqrt2 label + sub sitting on the bezout
    # node circle. The suite cannot use PIL (CI runs on ubuntu-latest
    # with no font files guaranteed), so widths are estimated with
    # font-realistic margins: 7.0px/char for 12.5px proportional sans
    # (the widest label measures 6.74px/char in DejaVu Sans 13px);
    # 6.1px/char for 10px mono and 6.7px/char for 10.5px mono —
    # monospace advance is 0.6em by definition (DejaVu Sans Mono
    # measures 6.02px at 10px, 6.62px at 11px). (The first R13 draft
    # used 6.5px/char for both mono sizes and false-positived on a
    # 0.75 x 0.5px corner graze between the euclid-lemma->bezout
    # "proved by" label and the sum sub — the PIL checker measures a
    # real 2.6px gap there.) The offline checker (cycle16-work/
    # verify_layout.py) measured the same layout with real DejaVu
    # metrics and found 0 problems. Assert: every label box inside
    # the 900x520 viewBox, no two label boxes from different nodes
    # overlap, no label box on another node's circle, every edge label
    # inside the viewBox and clear of node labels/circles. Edge-line
    # crossings are NOT asserted here: the one remaining crossing
    # (sqrt2->fta through bezout) is a known accepted residual — the
    # line is drawn before the nodes, so the bezout circle covers it.
    _pos = extract_js_array(html, "POS")
    _short = extract_js_array(html, "SHORT_LABEL") or {}
    _r13_detail = []
    _r13_ok = True
    if not isinstance(_pos, dict) or not _pos:
        _r13_ok = False
        _r13_detail.append("POS block missing or not a dict")
    else:
        _W_LBL, _W_SUB, _W_EDGE = 7.0, 6.1, 6.7
        _boxes = []  # (kind, id, x0, y0, x1, y1, text)
        _circs = []  # (id, x, y, r)
        for _p in proofs:
            if not isinstance(_p, dict):
                continue
            _pid = _p["id"]
            _pt = _pos.get(_pid)
            if _pt is None:
                _r13_ok = False
                _r13_detail.append(f"POS missing theorem {_pid}")
                continue
            _lab = _short.get(_pid) or _p["title"].split(" — ")[0]
            _lw = len(_lab) * _W_LBL
            _boxes.append(("thm-label", _pid, _pt["x"] - _lw / 2, _pt["y"] + 41,
                           _pt["x"] + _lw / 2, _pt["y"] + 55, _lab))
            _sw = len(_p.get("field", "")) * _W_SUB
            _boxes.append(("thm-sub", _pid, _pt["x"] - _sw / 2, _pt["y"] + 57,
                           _pt["x"] + _sw / 2, _pt["y"] + 69, _p.get("field", "")))
            _circs.append((_pid, _pt["x"], _pt["y"], 30))
        for _c in concepts:
            if not isinstance(_c, dict):
                continue
            _lw = len(_c.get("label", "")) * _W_LBL
            _boxes.append(("cpt-label", _c["id"], _c["x"] - _lw / 2, _c["y"] + 23,
                           _c["x"] + _lw / 2, _c["y"] + 37, _c.get("label", "")))
            _sw = len(_c.get("sub", "")) * _W_SUB
            _boxes.append(("cpt-sub", _c["id"], _c["x"] - _sw / 2, _c["y"] + 38,
                           _c["x"] + _sw / 2, _c["y"] + 50, _c.get("sub", "")))
            _circs.append((_c["id"], _c["x"], _c["y"], 11))
        for _b in _boxes:
            if _b[2] < 0 or _b[4] > 900 or _b[3] < 0 or _b[5] > 520:
                _r13_ok = False
                _r13_detail.append(f"label out of viewBox: {_b[0]} {_b[1]} {_b[6]!r} "
                                   f"x[{_b[2]:.0f},{_b[4]:.0f}] y[{_b[3]:.0f},{_b[5]:.0f}]")
        for _i in range(len(_boxes)):
            for _j in range(_i + 1, len(_boxes)):
                _a, _b = _boxes[_i], _boxes[_j]
                if _a[1] == _b[1]:
                    continue
                if _a[2] < _b[4] and _b[2] < _a[4] and _a[3] < _b[5] and _b[3] < _a[5]:
                    _r13_ok = False
                    _r13_detail.append(f"label overlap: {_a[0]} {_a[1]} {_a[6]!r} vs "
                                       f"{_b[0]} {_b[1]} {_b[6]!r}")
        def _box_circle(_b, _c):
            _cx = max(_b[2], min(_c[1], _b[4]))
            _cy = max(_b[3], min(_c[2], _b[5]))
            return (_cx - _c[1]) ** 2 + (_cy - _c[2]) ** 2 < _c[3] ** 2
        for _b in _boxes:
            for _c in _circs:
                if _c[0] == _b[1]:
                    continue
                if _box_circle(_b, _c):
                    _r13_ok = False
                    _r13_detail.append(f"label on node: {_b[0]} {_b[1]} {_b[6]!r} "
                                       f"overlaps node {_c[0]} r={_c[3]}")
        # Edge labels: position from POS + e[3..5] with the renderer's
        # defaults (frac 0.5, ox 0, oy -6); label text is e[2].
        def _node_xy(_eid):
            for _c in concepts:
                if isinstance(_c, dict) and _c["id"] == _eid:
                    return _c["x"], _c["y"]
            _pt = _pos.get(_eid)
            return (_pt["x"], _pt["y"]) if _pt else None
        for _e in edges:
            if not isinstance(_e, list) or len(_e) < 6:
                continue
            _a_xy = _node_xy(_e[0])
            _b_xy = _node_xy(_e[1])
            if _a_xy is None or _b_xy is None:
                continue
            _frac = _e[3] if isinstance(_e[3], (int, float)) else 0.5
            _ox = _e[4] or 0
            _oy = _e[5] if isinstance(_e[5], (int, float)) else -6
            _lx = _a_xy[0] + (_b_xy[0] - _a_xy[0]) * _frac + _ox
            _ly = _a_xy[1] + (_b_xy[1] - _a_xy[1]) * _frac + _oy
            _lw = len(str(_e[2])) * _W_EDGE
            _eb = (_lx - _lw / 2, _ly - 6, _lx + _lw / 2, _ly + 6)
            if _eb[0] < 0 or _eb[2] > 900 or _eb[1] < 0 or _eb[3] > 520:
                _r13_ok = False
                _r13_detail.append(f"edge label out of viewBox: {_e[2]!r} at ({_lx:.0f},{_ly:.0f})")
            for _b in _boxes:
                if _eb[0] < _b[4] and _b[2] < _eb[2] and _eb[1] < _b[5] and _b[3] < _eb[3]:
                    _r13_ok = False
                    _r13_detail.append(f"edge label {_e[2]!r} overlaps {_b[0]} {_b[1]} {_b[6]!r}")
            for _c in _circs:
                if _c[0] in (_e[0], _e[1]):
                    continue
                if _box_circle((None, None, _eb[0], _eb[1], _eb[2], _eb[3], None), _c):
                    _r13_ok = False
                    _r13_detail.append(f"edge label {_e[2]!r} on node {_c[0]} r={_c[3]}")
    check("R13 graph geometry at default zoom (labels in viewBox, no "
          "label overlap, no label on node, edge labels clear)",
          _r13_ok,
          "; ".join(_r13_detail) if _r13_detail else
          f"{len(_boxes) if isinstance(_pos, dict) and _pos else 0} label boxes, "
          f"{len(edges) if isinstance(edges, list) else 0} edge labels")

    # --- R14: graph interactivity present (Cycle 16, Jake's ask) ---
    # The old v15 HTML has none of these features, so it fails R14:
    # hover preview data + div, edge relationship labels + sources,
    # drag/highlight handlers. This is a code/data-presence check, not
    # a DOM interaction test — no headless browser exists on the
    # build VM, so the interaction logic itself is exercised by the
    # node test in cycle16-break-scripts/break_interactivity.py,
    # which runs the emitted dependencyChain against the real emitted
    # EDGES/PROOFS data.
    _TT_RELS = {"depends_on", "uses_definition", "proves_using",
                "generalises", "specialises", "enables"}
    r14_detail = []
    r14_ok = True
    for _frag in ('id="node-preview"', 'id="npv-title"', 'id="npv-plain"',
                  'id="npv-count"', 'id="edge-info"', 'id="ei-title"',
                  'id="ei-rel"', 'id="ei-src"',
                  "function dependencyChain", "function showNodePreview",
                  "function showEdgeInfo", "function startNodeDrag",
                  "function onNodeClick", "function clearHighlight",
                  "function hideNodePreview", "function hideEdgeInfo",
                  "edge-hit", "getScreenCTM", "suppressClick",
                  "mouseenter", "highlightChain"):
        if _frag not in html:
            r14_ok = False
            r14_detail.append(f"missing: {_frag}")
    for _p in proofs:
        if not isinstance(_p, dict):
            continue
        _pc = _p.get("proofCount")
        if not isinstance(_pc, int) or _pc < 1:
            r14_ok = False
            r14_detail.append(f"{_p.get('id')}: proofCount missing or < 1")
    _pyth = [p for p in proofs if isinstance(p, dict) and p.get("id") == "pythagoras"]
    if _pyth and _pyth[0].get("proofCount") != 3:
        r14_ok = False
        r14_detail.append(f"pythagoras proofCount={_pyth[0].get('proofCount')!r}, expected 3")
    for _e in edges:
        if not isinstance(_e, list) or len(_e) != 8:
            r14_ok = False
            r14_detail.append(f"edge {_e} does not carry source + relationship (8 elements)")
            continue
        if not _e[6]:
            r14_ok = False
            r14_detail.append(f"edge {_e[0]}->{_e[1]}: source title empty")
        if _e[7] not in _TT_RELS:
            r14_ok = False
            r14_detail.append(f"edge {_e[0]}->{_e[1]}: relationship {_e[7]!r} not in §3.2.6 set")
    check("R14 graph interactivity present (hover preview data + div, "
          "edge source + relationship, drag/highlight handlers)",
          r14_ok,
          "; ".join(r14_detail) if r14_detail else
          f"{len(proofs)} PROOFS with proofCount, {len(edges)} EDGES with source + relationship")
except Exception as exc:  # the suite fails with a named check, never crashes
    check("suite_error", False, f"{type(exc).__name__}: {exc}")

print()
if fails:
    print(f"RESULT: {len(fails)} FAILING CHECK(S): {fails}")
    sys.exit(1)
print("RESULT: ALL CHECKS PASS")
```
## PART 5 — Prototype generator (build_prototype.py) — CHANGED, in full
Step 14: hero tagline + pill and the whole Lean Centre derived from the model / Lean files (live-page fixes #1 and #2). Step 15: graph interactivity — hover preview (proofCount on PROOFS), dependency-path highlight (dependencyChain), edge click (EDGES source + relationship as elements 6/7, hit-lines), drag nodes (getScreenCTM), pan-suppression. EDGE_POS retunes + 4 new entries (live-page fix #3). OUT v16 + docstring.
- SHA-256: `d5ac2d21752f3cc4709942fbba3ed1f9b0050269443e18040a0aaf2061443dff`
- Size: 56310 bytes.
## PART 5 (continued) — model/build_prototype.py in full

```python
#!/usr/bin/env python3
"""MATHNET Step 1 — build_prototype.py.

Generates the prototype HTML from the relational model
(mathnet-model-v1.json) using the on-disk export
(workspace/your_files/mathnet-mathematical-intelligence-network/mathnet-mathematical-intelligence-network.html)
as the template.

  python3 build_prototype.py

Writes: generated-prototype-v16.html (next to this file)
Rules:
  * The model is the source of truth for PROOFS / CONCEPTS / EDGES / POS /
    SHORT_LABEL / LEVELS. The template HTML is never hand-edited.
  * Re-applies the §19.1 (build v4) back-nav fix, which lives in the
    artifact only — the v3 export does NOT contain it.
  * Every patch must match exactly once, or the build FAILS.
  * Cycle 4: the footer surfaces the latest Lean verification re-run
    from lean-test/runs/latest.json (spec §4.5), and step 13 writes
    to a temp file first — a failed suite never leaves a broken
    output on disk as if shipped.
  * Cycle 6: the latest-run line is load-bearing (spec §3.6/§4.5,
    error-state policy). If latest.json is missing, malformed or
    SHA-mismatched the build FAILS LOUDLY and ships nothing. If the
    latest run is ERROR/FAIL the page renders a prominent top-of-page
    banner and qualifies the footer verification-runs count, so no
    per-proof "Formal Lean verification: present" row stands
    unqualified beside a non-PASS latest run.
  * Cycle 8: ERROR and FAIL are different policies (spec §3.6/§4.5).
    ERROR keeps the banner + qualified footer. FAIL REFUSES the build
    (exit 1, ships nothing) while any formal proof still claims
    verification_status == "verified" in the model — a FAIL build is
    only possible once every affected proof has already been flipped
    to failed, so a refuted proof can never be shipped beside a
    "verified" label. The FAIL banner (reachable only in that
    already-flipped state) reads "verification FAILED", not
    "verification status unconfirmed".
  * Cycle 10: the FAIL refusal (step 12b) also fires when any
    proof with a formalisation still shows dimension 3
    ("Formal Lean verification") as "present" — flipping the
    formal proof's status alone is not enough; the dimension the
    page actually displays must be flipped to "absent" with it.
    And proof_js() derives "checkTag" from dimension 3 ("lean"
    iff present, else "none") instead of hardcoding "lean", so a
    flipped proof no longer appears under the page's Lean filter
    or with a Lean badge.
  * Cycle 12: all data paths resolve from this file's own location
    (CWD-independent — CI runs the generator from the repo root,
    and the bare relative paths used to die there); the footer
    model counts are derived from the model, never hardcoded, so
    admitting theorem #5 does not break the build; and the FAIL
    banner / footer note no longer claim "Formal Lean
    verification: present" rows exist — in the FAIL state there
    are none (step 12b refuses to build until every formalised
    proof's dimension 3 reads "absent"), so the wording now says
    the rows read "absent".
  * Cycle 13: the LEVELS visit arrays are derived from the model's
    pathways (no more hand-edited template for a new theorem), new
    dependency edges fall back to a centred label position, and the
    output is v14 (Euclid's lemma admitted — six theorems).
  * Cycle 15: POS keys are emitted with json.dumps (quoted strings) —
    the old unquoted emission shipped `euclid-lemma:{...}`, invalid
    JavaScript that broke the whole app UI in a browser; and the
    output is v16 (Fermat's Little Theorem admitted — eight theorems).
"""
import datetime
import hashlib
import json
import os
import re
import sys
from pathlib import Path

_HERE = Path(__file__).resolve().parent
# Cycle 12 (CI observation, runs #1–#4): MODEL / TEMPLATE / OUT used
# to be bare relative paths, so the generator only worked when run
# from model/. They are now resolved from this file's own location,
# so the generator works from ANY working directory.
MODEL = str(_HERE / "mathnet-model-v1.json")
TEMPLATE = str((_HERE / "../../../your_files/mathnet-mathematical-intelligence-network/mathnet-mathematical-intelligence-network.html").resolve())
OUT = "generated-prototype-v16.html"

m = json.load(open(MODEL))
html = open(TEMPLATE).read()

LEGACY = {}  # MN id -> legacy id (prototype keys)
for t in m["theorems"]:
    LEGACY[t["id"]] = t["legacy_id"]

DIM_LABELS = {
    "established_proof_in_literature": "Established literature proof",
    "peer_reviewed_publication": "Peer-reviewed publication",
    "formal_lean_verification": "Formal Lean verification",
    "independent_reproduction": "Independent reproduction",
    "ai_contribution": "AI contribution",
}


def proof_js(t):
    """One prototype PROOFS entry, from the main proof record."""
    main = next(p for p in m["proofs"] if p["theorem_id"] == t["id"] and p["route_class"] == "main")
    alts = [p for p in m["proofs"] if p["theorem_id"] == t["id"] and p["route_class"] != "main"]
    ev = main["evidence"]
    evidence = [[DIM_LABELS[k], v["value"], v["note"]] for k, v in ev.items()]
    logical = [[a["title"], a["kind"], a["desc"]] for a in main["ancestry_logical"]]
    historical = [[a["when"], a["title"], a["desc"]] for a in main["ancestry_historical"]]
    alternatives = []
    for a in alts:
        anc = " → ".join(x["title"] for x in a["ancestry_logical"])
        dims = "; ".join(f"{DIM_LABELS[k]}: {v['value']}" for k, v in a["evidence"].items())
        alternatives.append({
            "name": a["title"],
            "desc": a["proof"][0] if a["proof"] else "",
            "ancestry": anc,
            "evidenceNote": dims,
        })
    ai = main["ai_contribution"]
    ai_detail = {
        "discovery": ai["ai_discovery"]["note"],
        "formalisation": ai["ai_formalisation"]["note"],
        "verification": ai["ai_verification"]["note"],
    }
    contrib = {c["id"]: c["name"] for c in m["contributors"]}
    src_titles = {s["id"]: s["title"] for s in m["sources"]}
    # Cycle 10, Gemini Cycle 9 (c) Gap 2: checkTag is derived from
    # the main proof's dimension 3 ("Formal Lean verification"),
    # never hardcoded. A proof whose formal verification was
    # flipped to "absent" (genuine FAIL lifecycle) gets "none", so
    # it no longer appears under the page's "Has a Lean
    # formalisation" filter. "ai" is a template value for
    # AI-verified-only proofs; no model record carries it today.
    _dim3 = main["evidence"]["formal_lean_verification"]["value"]
    _check_tag = "lean" if _dim3 == "present" else "none"
    if isinstance(t["author"], list):
        author = ", ".join(contrib.get(a, a) for a in t["author"])
    else:
        author = "Unknown" if t["author"] == "unknown" else str(t["author"])
    source = src_titles.get(t["publication_reference"][0], "") if t.get("publication_reference") else ""
    # Cycle 16 (interactivity): how many proof records this theorem
    # has — the hover preview shows it. Data-driven from the model:
    # 1 (the main proof) + every alternative proof record.
    _proof_count = 1 + len(alts)
    obj = {
        "id": t["legacy_id"],
        "mnId": t["id"],
        "title": t["title"],
        "proofCount": _proof_count,
        "field": t["field"],  # display field — must match the filter <option> values exactly ("Number theory", "Geometry", "Algebra & series"); t["discipline"] is the lowercase taxonomy value and would break filtering
        "level": t["level"],
        "statement": t["informal_statement"],
        "plain": t["plain"],
        "technique": main["technique"],
        "source": source,
        "author": author,
        "when": t["date"],
        "badges": t["badges"],
        "badgeLabels": t["badgeLabels"],
        "checkTag": _check_tag,
        "evidence": evidence,
        "logical": logical,
        "historical": historical,
        "alternatives": alternatives,
        "proofSteps": main["proof"],
        "mistakes": main["mistakes"],
        "aiDetail": ai_detail,
    }
    return "  " + json.dumps(obj, ensure_ascii=False) + ","


def _counts_paragraph():
    """The footer Data model paragraph, with counts derived from the
    model — never hardcoded (Cycle 12, Gemini Cycle 11 (e)2). The
    old text said "4 theorems, 12 proof records, 8 dependency edges
    (1 theorem→theorem), 5 formal proofs, 6 verification runs" in
    three places; admitting theorem #5 would have broken the build
    (step 12b asserts the paragraph is present) and the suite (R7
    already derives its expected counts from the model)."""
    _tt = len([d for d in m["dependencies"]
               if d["from_kind"] == "theorem" and d["to_kind"] == "theorem"])
    return (f"<p>Data model: <strong>mathnet-model-v1.json</strong> — "
            f"{len(m['theorems'])} theorems, {len(m['proofs'])} proof records, "
            f"{len(m['dependencies'])} dependency edges ({_tt} theorem→theorem), "
            f"{len(m['formal_proofs'])} formal proofs, "
            f"{len(m['verification_runs'])} verification runs. The model is the source "
            f"of truth; this page is generated from it.</p>")


def patch_once(old, new, label):
    global html
    n = html.count(old)
    assert n == 1, f"PATCH FAIL [{label}]: expected exactly 1 match, found {n} for: {old[:80]!r}"
    html = html.replace(old, new)


def patch_once_idempotent(old, new, label):
    """Apply patch_once, but skip cleanly if the new text is already present
    (re-running the generator against its own earlier output, e.g. the v5
    export as template — steps 5/8/9 were already applied there)."""
    global html
    if new in html:
        assert html.count(new) == 1, f"PATCH CHECK [{label}]: new text present {html.count(new)} times, expected 1"
        print(f"  [skip {label}: already applied]")
        return
    patch_once(old, new, label)


def patch_block(start_re, end_marker, new_text, label):
    """Replace from the regex match of start_re up to (not incl.) end_marker."""
    global html
    mo = re.search(start_re, html)
    assert mo, f"PATCH FAIL [{label}]: start pattern not found: {start_re}"
    end = html.index(end_marker, mo.start())
    html = html[:mo.start()] + new_text + html[end:]


# ---- 1. PROOFS (from the model, main proof + alternatives as records) ----
proofs_js = "var PROOFS = [\n" + "\n".join(proof_js(t) for t in m["theorems"])[:-1] + "\n];"
patch_block(r"var PROOFS = \[", "/* ================= GRAPH ================= */", proofs_js + "\n\n", "PROOFS")

# ---- 2. CONCEPTS ----
concepts_js = "var CONCEPTS = [\n" + ",\n".join(
    "  " + json.dumps({"id": c["id"], "label": c["label"], "sub": c["sub"], "x": c["x"], "y": c["y"]}, ensure_ascii=False)
    for c in m["concepts"]) + "\n];"
patch_block(r"var CONCEPTS = \[", "var EDGES =", concepts_js + "\n", "CONCEPTS")

# ---- 3. EDGES ----
# The model stores dependencies theorem→concept (the theorem depends on the
# concept). The graph renderer needs edges concept→theorem: concept visibility
# is computed as EDGES.some(e => e[0]===concept && visible[e[1]]), so a
# theorem→concept edge would hide the concept node. Flip them on emission.
# The theorem→theorem edge keeps its direction (sqrt2 depends on pythagoras).
EDGE_LABEL = {"depends_on": "depends on", "uses_definition": "uses", "proves_using": "proved by"}
# Label positions carried over from the v3 export (tuned by hand there);
# keyed by (from, to) in emitted direction.
EDGE_POS = {
    ("c-prime", "primes"): (0.5, -4, -10),
    ("c-div", "primes"): (0.45, -32, -6),
    ("c-div", "sqrt2"): (0.62, 34, -8),
    ("c-contra", "sqrt2"): (0.7, 46, -4),  # Cycle 16: retuned — was
    # (0.5, 46, -4); label sat on the primes node in the new layout
    ("c-contra", "primes"): (0.65, 0, -14),  # Cycle 16: retuned —
    # was (0.40, 0, -14); label sat on the primes node
    ("c-induct", "sum"): (0.5, 40, -6),
    ("c-right", "pythagoras"): (0.5, 20, -10),
    ("sqrt2", "pythagoras"): (0.5, 0, -12),
    # Cycle 16: four new tuned entries — each was on the (0.5, 0, -10)
    # default and its label sat on the bezout node/label in the new
    # layout. Verified 0 problems by the edge-label checker.
    ("c-div", "fta"): (0.35, 0, -10),
    ("sqrt2", "fta"): (0.85, 0, -10),
    ("euclid-lemma", "bezout"): (0.35, 0, -10),
    ("fermat", "euclid-lemma"): (0.75, 0, -10),
}
# Cycle 16 (interactivity): each emitted edge also carries its source
# title (element 6) and its spec §3.2.6 relationship value (element 7),
# so an edge click can show what the link is and where it comes from.
# The renderer only indexes e[0..5]; the extra elements are pure
# additions and change no existing behaviour.
_src_titles = {s["id"]: s["title"] for s in m["sources"]}
edge_lines = []
for d in m["dependencies"]:
    frm = LEGACY.get(d["from_id"], d["from_id"])
    to = LEGACY.get(d["to_id"], d["to_id"])
    if d["from_kind"] == "theorem" and d["to_kind"] == "concept":
        frm, to = to, frm  # flip so the concept is the edge source
    # Cycle 15 (own finding, same class as Cycle 13 EDGE_POS): a
    # future edge with a valid spec §3.2.6 relationship outside this
    # map (generalises / specialises / enables) would raise KeyError
    # and break the build on admission. Fall back to the relationship
    # name itself, which is a readable label.
    label = EDGE_LABEL.get(d["relationship"], d["relationship"])
    if d["id"] == "MN-DEP-000005":
        label = "modern telling uses"  # modern re-dressing, not Euclid's wording
    # Cycle 13, Gemini Cycle 13 (d)2: a new dependency edge has no
    # tuned position — .get() falls back to the centred default
    # (0.5, 0, -10) instead of raising KeyError, so admitting a
    # theorem can never break the build here.
    frac, ox, oy = EDGE_POS.get((frm, to), (0.5, 0, -10))
    _src = _src_titles.get(d.get("source", ""), "unknown")
    edge_lines.append(f'  ["{frm}","{to}","{label}",{frac},{ox},{oy},'
                      f'{json.dumps(_src, ensure_ascii=False)},'
                      f'{json.dumps(d.get("relationship", ""), ensure_ascii=False)}],')
edges_js = "var EDGES = [\n" + "\n".join(edge_lines)[:-1] + "\n];"
patch_block(r"var EDGES = \[", "var POS =", edges_js + "\n", "EDGES")

# ---- 4. POS (object form {x,y} — the renderer reads POS[id].x / .y) ----
# Cycle 15, Gemini Cycle 15 (c) — CRITICAL FIX: the old code emitted
# unquoted JS object keys (f'{LEGACY[t["id"]]}:{{x:...,y:...}}'), so
# "euclid-lemma" shipped as euclid-lemma:{x:775,y:430} — invalid
# JavaScript (a hyphen is subtraction in an unquoted key) and the
# whole <script> block failed to parse in a browser, breaking the
# entire app UI. Keys are now emitted with json.dumps, i.e. quoted
# strings, valid JSON/JS for ANY identifier shape (hyphens included).
# test_prototype.py R8 now parses POS with extract_js_array (real
# json.loads) and R11 runs a real JS syntax check, so an unparseable
# emission can never ship again.
pos_obj = {LEGACY[t["id"]]: {"x": m["graph_positions"][t["id"]]["x"],
                             "y": m["graph_positions"][t["id"]]["y"]}
           for t in m["theorems"]}
pos_js = "var POS = " + json.dumps(pos_obj, ensure_ascii=False) + ";"
patch_block(r"var POS = \{", "var SHORT_LABEL", pos_js + "\n", "POS")

# ---- 5. SHORT_LABEL ----
# The v3 prototype only overrides one graph label (the sum theorem's title is
# long); the rest fall back to the title. Derive it from the model title.
short = {}
for t in m["theorems"]:
    if ", by " in t["title"]:
        short[t["legacy_id"]] = t["title"].split(", by ")[0]
short_js = "var SHORT_LABEL = " + json.dumps(short, ensure_ascii=False) + ";"
# SHORT_LABEL is a single line — replace that line only (a block patch to the
# next section header would delete the whole graph-logic section).
# Idempotent: the v5 export already carries the model-generated form.
patch_once_idempotent('var SHORT_LABEL = { sum:"Sum of the First n Numbers" };', short_js, "SHORT_LABEL")

# ---- 6. LEVELS visit lists: derived from model["pathways"] ----
# The template's LEVELS entries carry pedagogical copy (name/lede/
# skills/scaffold) that is NOT in the model — only the visit arrays
# are derived: pathway.steps (MN-THM ids, in order) -> legacy ids,
# matched to the LEVELS entry with the same n. Admitting a theorem
# into a pathway updates the page with no template edit.
# Cycle 13, Gemini Cycle 13 (d)3: the old step only asserted the
# legacy ids were present, so a new theorem needed a hand-edited
# template (the Cycle 12 dummy-5th-theorem break test had to patch
# the scratch template's visit array by hand). A pathway level with
# no LEVELS entry in the template fails loudly here — a genuinely
# new level needs template copy (name/lede/skills/scaffold), which
# is a template concern, not a silent omission.
for _pth in sorted(m["pathways"], key=lambda p: p["level"]):
    _visit = [LEGACY[s] for s in _pth["steps"]]
    _pat = re.compile(r"(\{ n:%d,.*?visit:)\[[^\]]*\]"
                       % _pth["level"], re.S)
    html, _n = _pat.subn(
        lambda _mo: _mo.group(1) + json.dumps(_visit, ensure_ascii=False,
                                              separators=(",", ":")),
        html, count=1)
    assert _n == 1, (f"LEVELS entry n={_pth['level']} not found exactly "
                     f"once in the template")
# Cross-check: every theorem legacy id now appears in some visit array
# (the R8 suite check asserts the same from the built page).
for legacy in LEGACY.values():
    assert f'"{legacy}"' in html, f"LEVELS missing legacy id {legacy}"

# ---- 7. Back-nav fix (§19.1, build v4) ----
# NOTE: the v3 export on disk ALREADY contains the full fix — the summary's
# claim that it does not was wrong. Verify it is present; do not re-apply.
# (openDetail(id, origin), detailOrigin, dynamic backLabel, graph/journey/
# explore call sites, showView 'graph'→'universe' alias.)
def assert_present(needle, label):
    assert needle in html, f"BACK-NAV CHECK FAIL [{label}]: missing from template: {needle[:70]!r}"


assert_present("var detailOrigin = 'explore';", "detailOrigin declaration")
assert_present("function openDetail(id, origin){", "openDetail signature")
assert_present("detailOrigin = origin || 'explore';", "origin stored")
assert_present("var backLabel = detailOrigin === 'graph' ? '← Back to Graph' : (detailOrigin === 'journey' ? '← Back to Proof Journey' : '← Back to Explore');", "dynamic back label")
assert_present("showView(detailOrigin)", "back handler uses detailOrigin")
assert_present("if (name === 'graph') name = 'universe';", "showView graph alias")
assert_present("openDetail(p.id, 'explore')", "explore call site")
assert_present("openDetail(b.getAttribute('data-proof'), 'journey')", "journey call site")
assert_present("btn.onclick=function(){ openDetail(id, 'graph'); };", "graph call site")
print("Back-nav fix (§19.1) confirmed present in template — not re-applied.")

# ---- 8. MN- ID display in cards and detail pages ----
# Idempotent: already applied in the v5 export.
patch_once_idempotent(
    "'<p class=\"meta\">'+p.source+'<br>Author: '+p.author+' · '+p.when+'</p>'+",
    "'<p class=\"meta\">'+p.mnId+' · '+p.source+'<br>Author: '+p.author+' · '+p.when+'</p>'+",
    "card MN id")
patch_once_idempotent(
    "'+p.field+' · Proof Journey Level '+p.level+'</p>'+",
    "'+p.mnId+' · '+p.field+' · Proof Journey Level '+p.level+'</p>'+",
    "detail MN id")

# ---- 9. Footer: model provenance note ----
# Idempotent: already applied in the v5 export.
patch_once_idempotent(
    "<p>Access to browse the proven collection is free — <strong>£0</strong>. No paid tier is on sale in this prototype, and no price is quoted anywhere until pricing is properly researched.</p>",
    "<p>Access to browse the proven collection is free — <strong>£0</strong>. No paid tier is on sale in this prototype, and no price is quoted anywhere until pricing is properly researched.</p>\n    " + _counts_paragraph(),
    "footer model note")

# ---- 10. Scroll restoration on Back (§19.3 fix, build v6) ----
# Defect 1 (live v5 click-through, Q3 FAIL): Back from a detail page always
# returned to the TOP of the list page (Journey Level 3 -> detail -> Back
# landed at Level 1; same for Graph). Cause: showView() scrolls to top on
# every non-detail return. Fix per §19.3: record window.scrollY (and the
# originating Journey level) before openDetail() and restore it on Back.
# Tab clicks still scroll to top — only the Back button restores position.
patch_once_idempotent(
    "var detailOrigin = 'explore';",
    "var detailOrigin = 'explore';\nvar detailReturnScroll = 0;\nvar detailReturnLevel = null;\nvar backFromDetail = false;",
    "scroll-restore state vars")
patch_once_idempotent(
    "  detailOrigin = origin || 'explore';",
    "  detailOrigin = origin || 'explore';\n  detailReturnScroll = window.scrollY;",
    "record scrollY in openDetail")
patch_once_idempotent(
    "b.addEventListener('click',function(){ openDetail(b.getAttribute('data-proof'), 'journey'); });",
    "b.addEventListener('click',function(){ detailReturnLevel = L.n; openDetail(b.getAttribute('data-proof'), 'journey'); });",
    "record originating Journey level")
patch_once_idempotent(
    "document.getElementById('back-btn').addEventListener('click',function(){ showView(detailOrigin); });",
    "document.getElementById('back-btn').addEventListener('click',function(){ backFromDetail = true; showView(detailOrigin); });",
    "Back button sets restore flag")
patch_once_idempotent(
    '  if (name!=="detail") window.scrollTo({top:0});',
    '  if (name!=="detail") { if (backFromDetail) { backFromDetail = false; window.scrollTo({top:detailReturnScroll}); } else { window.scrollTo({top:0}); } }',
    "showView restores scroll on Back only")

# ---- 11. Evidence-cell wrapping at narrow width (§21, build v6) ----
# Defect 2 (live v5 click-through, Q5): on the Pythagoras detail page at
# narrow width the "Formal Lean verification" evidence cell was clipped at
# the right edge — long unbroken Lean identifiers (e.g.
# EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two,
# Mathlib/Geometry/Euclidean/Angle/Unoriented/RightAngle.lean:326) ran off
# the card/viewport. The note cell had no wrapping rule. Fix: long
# identifiers wrap/break inside the evidence cell. Ancestry timeline
# untouched (it was fine).
patch_once_idempotent(
    "  table.evidence td.note{color:var(--ink-dim)}",
    "  table.evidence td.note{color:var(--ink-dim);overflow-wrap:anywhere;word-break:break-word}",
    "evidence note cell wraps long identifiers")

# ---- 12. Lean code-block wrapping at narrow width (§22, build v7) ----
# Defect (live v6 re-test, 5 Dec 2026): in the Lean Verification Centre the
# Test.lean <pre> block is cut at the card's right edge at narrow width
# ("theorem three_dvd_twelve : 3 ∣ 12 := by d…"). Cause: .term pre relied
# on overflow-x:auto alone — the lines scroll sideways inside the block but
# the visible text is truncated at the card edge with no wrap, unlike the
# evidence cell which §21 made wrap. Fix: same pattern as the §21 evidence
# fix — long lines wrap inside the block at all widths. Applies to every
# .term pre (Test.lean, terminal transcript, VerifyClassics.lean, axiom
# audit): the VerifyClassics lines are far longer than Test.lean's, so the
# same latent cut applies to them at narrow width. overflow-x:auto is kept
# as a fallback for any single unbreakable token wider than the card.
patch_once_idempotent(
    "  .term pre{margin:0;padding:16px;overflow-x:auto;font-family:var(--mono);font-size:.84rem;line-height:1.65;color:#cfe6e9}",
    "  .term pre{margin:0;padding:16px;overflow-x:auto;font-family:var(--mono);font-size:.84rem;line-height:1.65;color:#cfe6e9;white-space:pre-wrap;overflow-wrap:anywhere;word-break:break-word}",
    "lean code block wraps at narrow width")

# Post-generation assertions: both v6 fixes must be present in the output.
for needle, label in [
    ("detailReturnScroll = window.scrollY;", "scroll recorded in openDetail"),
    ("detailReturnLevel = L.n;", "originating level recorded"),
    ("backFromDetail = true; showView(detailOrigin);", "Back sets restore flag"),
    ("window.scrollTo({top:detailReturnScroll});", "scroll restored on Back"),
    ("table.evidence td.note{color:var(--ink-dim);overflow-wrap:anywhere;word-break:break-word}", "evidence cell wrap rule"),
    ("  .term pre{margin:0;padding:16px;overflow-x:auto;font-family:var(--mono);font-size:.84rem;line-height:1.65;color:#cfe6e9;white-space:pre-wrap;overflow-wrap:anywhere;word-break:break-word}", "lean code block wrap rule"),
]:
    assert needle in html, f"V6 FIX CHECK FAIL [{label}]: missing from generated output: {needle[:70]!r}"
print("v6 fixes confirmed in generated output (scroll restoration + evidence wrap).")
print("v7 fix confirmed in generated output (lean code block wrap).")

# ---- 12b. Footer: latest Lean verification re-run (Cycle 4, spec §4.5;
#       Cycle 6 error-state policy, spec §3.6/§4.5; Cycle 8 ERROR/FAIL split) ----
# A page must never show a green "verified" indicator on the strength of
# a stale successful run while the latest re-run is FAIL or ERROR. The
# footer therefore surfaces the latest run from
# lean-test/runs/latest.json (result + run file + run_finished_utc +
# verify_file_sha256 prefix). The latest-run line is LOAD-BEARING:
# if latest.json is missing, malformed, or its SHAs do not match the
# model pins and the Lean files on disk, the build FAILS LOUDLY and
# ships nothing — a build must never silently carry a stale or
# unverifiable latest-run line. ERROR and FAIL are DIFFERENT policies
# (Cycle 8, spec §3.6/§4.5): an ERROR latest run renders a prominent
# top-of-page banner and qualifies the footer verification-runs count,
# so the per-proof "Formal Lean verification: present" rows (which
# record the MN-VRF history) and the footer count do not stand
# unqualified beside a non-PASS latest run; a FAIL latest run REFUSES
# the build while any formal proof still claims verification_status ==
# "verified" in the model — a FAIL build is only possible once every
# affected proof has already been flipped to failed. Idempotent: any
# previous latest-run paragraph is removed first, then the current one
# is inserted after the Data model paragraph. If no run record exists,
# the build fails (it does not imply a run).
_latest_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "..", "lean-test", "runs", "latest.json")
try:
    _latest = json.load(open(_latest_path))
    _res = _latest.get("result")
    _file = _latest.get("run_file")
    _when = _latest.get("run_finished_utc", "")
    _lat_env = _latest.get("environment", {})
    if _res not in ("PASS", "FAIL", "ERROR"):
        raise ValueError(f"latest.json result is {_res!r}, not PASS/FAIL/ERROR")
    if not _file:
        raise ValueError("latest.json has no run_file")
    if not _when:
        raise ValueError("latest.json has no run_finished_utc")
    # SHA cross-check: latest.json environment SHAs must equal the
    # model pins AND the Lean files on disk (same rule as T12).
    _env = m.get("environment", {})
    for _field, _rel in (("verify_file_sha256", _env.get("verify_file")),
                         ("test_file_sha256", _env.get("test_file"))):
        _disk_sha = hashlib.sha256(
            open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                              "..", _rel), "rb").read()).hexdigest()
        if not (_lat_env.get(_field) == _env.get(_field) == _disk_sha):
            raise ValueError(
                f"latest.json {_field} mismatch: latest="
                f"{str(_lat_env.get(_field))[:12]} model="
                f"{str(_env.get(_field))[:12]} disk={_disk_sha[:12]}")
    try:
        _date = datetime.datetime.fromisoformat(_when).strftime("%-d %b %Y, %H:%M UTC")
    except (ValueError, TypeError):
        raise ValueError(f"latest.json run_finished_utc is not ISO: {_when!r}")
    _sha_prefix = str(_lat_env.get("verify_file_sha256", ""))[:12]
    _latest_line = (f"<p>Latest Lean verification re-run: <strong>{_res}</strong> — "
                    f"{_file} ({_date}; run_finished_utc {_when}; "
                    f"verify_file_sha256 {_sha_prefix}…). Routine re-runs are "
                    f"logged in <code>lean-test/runs/</code>; formal MN-VRF "
                    f"records are minted only for material events (spec §3.6).</p>")
except (OSError, ValueError) as _exc:
    print(f"GENERATOR FAIL: latest Lean run line is not verifiable: {_exc}",
          file=sys.stderr)
    print("Refusing to ship a build with a stale or unverifiable "
          "latest-run line (spec §3.6/§4.5, Cycle 6 error-state policy).",
          file=sys.stderr)
    sys.exit(1)
if _res == "FAIL":
    # Cycle 8 fail-closed build (c): a FAIL latest run is a refutation.
    # Refuse to ship while ANY formal proof still claims verified —
    # otherwise the page would show "verified" beside a refuted run.
    # The operator must flip the affected proof(s) to failed first
    # (minting an MN-VRF, spec §4.5); only then can a FAIL build
    # proceed, with the FAIL banner below.
    # Cycle 10, Gemini Cycle 9 (c) Gap 2: flipping the formal
    # proof's status alone is NOT enough — the refusal also fires
    # while any proof WITH a formalisation still shows dimension 3
    # ("Formal Lean verification") as "present". That dimension is
    # what the page actually displays per proof; a FAIL build must
    # never ship a "present" row beside a refuted run. The flip
    # (status -> failed AND dimension 3 -> absent) is the one
    # atomic operator step the §4.5 lifecycle requires.
    _still_verified = [f["id"] for f in m.get("formal_proofs", [])
                       if f.get("verification_status") == "verified"]
    _dim3_present = [p["id"] for p in m.get("proofs", [])
                     if p.get("formalisation")
                     and p.get("evidence", {}).get(
                         "formal_lean_verification", {}).get("value")
                     == "present"]
    if _still_verified or _dim3_present:
        print("GENERATOR FAIL: latest Lean run is FAIL but formal "
              f"proof(s) {_still_verified} still claim verified and/or "
              f"formalised proof(s) {_dim3_present} still show Formal "
              "Lean verification as 'present' — refusing to ship a "
              "refuted proof beside a 'verified' label (spec "
              "§3.6/§4.5, Cycle 8 fail-closed build, Cycle 10 dim3 "
              "refinement). Flip the affected proof(s) to failed "
              "(mint an MN-VRF) AND their dimension 3 to 'absent' "
              "first.", file=sys.stderr)
        sys.exit(1)
html = re.sub(r"\n    <p>Latest Lean verification re-run:.*?</p>", "", html,
              flags=re.S)
_data_model_p = _counts_paragraph()
assert _data_model_p in html, "footer Data model paragraph missing — cannot add latest-run line"
if _res != "PASS":
    # Per-result wording (Cycle 8): ERROR is "unconfirmed" (the check
    # did not complete); FAIL is "FAILED" (the proof is refuted) and is
    # only reachable here once every affected formal proof has already
    # been flipped to failed (see the refusal above).
    # Cycle 12, Gemini Cycle 11 (c) Defect 2: the FAIL banner and
    # footer note used to say the per-proof "Formal Lean
    # verification: present" rows record the MN-VRF history — false
    # in the FAIL state, because step 12b refuses to build until
    # every formalised proof's dimension 3 reads "absent", so there
    # ARE no "present" rows on the page. The FAIL wording now says
    # the rows read "absent". The ERROR wording is unchanged — in
    # the ERROR state the proofs still claim verified and the
    # "present" rows really are on the page.
    _n_vrf = len(m['verification_runs'])
    if _res == "FAIL":
        _banner_status = "verification FAILED"
        _banner_tail = (" The per-proof “Formal Lean verification” rows "
                        "below now read “absent” — every affected formal "
                        "proof has already been flipped to failed.")
        _footer_note = (f" <em>Note: the latest re-run FAILED — the {_n_vrf} "
                        "verification runs above are the recorded MN-VRF "
                        "records, not the latest re-run outcome; every "
                        "affected formal proof has already been flipped "
                        "to failed, and the per-proof “Formal Lean "
                        "verification” rows below now read “absent”.</em></p>")
    else:  # ERROR
        _banner_status = "verification status unconfirmed"
        _banner_tail = (" The per-proof “Formal Lean verification: present” "
                        "rows below record the MN-VRF history, not this "
                        "latest re-run.")
        _footer_note = (f" <em>Note: the latest re-run did not pass — the {_n_vrf} "
                        "verification runs above are the recorded MN-VRF "
                        "records, not the latest re-run outcome; per-proof "
                        "“Formal Lean verification: present” rows record "
                        "that same MN-VRF history.</em></p>")
    # Qualify the footer count: the verification runs are the
    # recorded MN-VRF records, not the latest re-run's outcome.
    _data_model_p = _data_model_p.replace("</p>", _footer_note, 1)
    _banner = (f'<div id="lean-check-banner" style="background:#8a1f1f;color:#fff;'
               f'padding:14px 18px;font-weight:bold;font-size:1.05rem;">'
               f"Latest automated Lean check: <strong>{_res}</strong> ({_when}) "
               f"— {_banner_status}.{_banner_tail}</div>")
    assert html.count("<body>") == 1, "expected exactly one <body> tag"
    html = html.replace("<body>", "<body>\n    " + _banner, 1)
# Insert the (possibly qualified) Data model paragraph + latest-run line.
_plain_p = _counts_paragraph()
assert _plain_p in html, "footer Data model paragraph missing — cannot add latest-run line"
html = html.replace(_plain_p, _data_model_p + "\n    " + _latest_line, 1)

# Cycle 15 (own finding): the template's footer carries TWO stale
# hardcoded counts the generator never touched. Step 9 above inserts
# the derived Data model paragraph after "Access to browse", but the
# template's ORIGINAL Data model paragraph (still saying "4 theorems,
# 12 proof records…") stayed in the footer below it — so every shipped
# build from v8 to v14 showed two contradictory Data model lines.
# The template also hardcodes the collection size in two more places:
# the section-sub "Four records: four established proven results"
# and the footer "Credibility first" sentence ("four established
# proven results"). Remove the template-original Data model paragraph
# and derive all three sentences from the model; the shipped page
# must carry exactly one "Data model:" paragraph (asserted in
# test_prototype.py R7).
_STALE_DM = ("<p>Data model: <strong>mathnet-model-v1.json</strong> — "
             "4 theorems, 12 proof records, 8 dependency edges "
             "(1 theorem→theorem), 5 formal proofs, 6 verification "
             "runs. The model is the source of truth; this page is "
             "generated from it.</p>")
assert html.count(_STALE_DM) == 1, (
    "template-original Data model paragraph not found exactly once — "
    "the template changed; update this removal")
html = html.replace(_STALE_DM, "", 1)
_CRED = "Four records: four established proven results"
assert html.count(_CRED) == 1, (
    "section-sub collection-size sentence not found exactly once — "
    "the template changed; update this patch")
html = html.replace(_CRED,
                    f"{len(m['theorems'])} records: "
                    f"{len(m['theorems'])} established proven results", 1)
_CRED2 = "deliberately small: four established proven results"
assert html.count(_CRED2) == 1, (
    "Credibility-first sentence not found exactly once — the template "
    "changed; update this patch")
html = html.replace(_CRED2,
                    f"deliberately small: {len(m['theorems'])} "
                    f"established proven results", 1)
assert html.count("Data model:") == 1, (
    "more than one Data model paragraph remains")

# ---- 14. Hero + Lean Centre: derive stale hardcoded copy from the
#       model / Lean files (Cycle 16, live-page fixes #1 and #2) ----
# The template hardcodes the collection size in the hero (tagline +
# scope-strip pill) and in the Lean Centre (section-sub, replay
# paragraph, "VerifyClassics.lean — the five checks" headings, "What
# this means" paragraph, Run-date ver-box, Axiom-audit headings +
# code). Cycle 15 fixed the footer + two section-subs but MISSED
# these, so the live v15 page said "Four records" / "4 established
# proven results" / "four classical theorems" / "the five checks"
# beside a footer claiming 7 theorems and 8 formal proofs. All of it
# is now derived: counts from the model, the VerifyClassics examples
# from the actual Lean file on disk, the axiom audit from the latest
# run record (_latest, read in step 12b). Nothing here is invented:
# the per-theorem wording stays exactly what the Lean file says.
_n_thm = len(m["theorems"])
_n_formalised = len({p["theorem_id"] for p in m["proofs"]
                     if p.get("formalisation")})
_n_formal = len(m["formal_proofs"])
_NUMWORDS = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five",
             6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten",
             11: "eleven", 12: "twelve"}


def _nw(n):
    return _NUMWORDS.get(n, str(n))


_lean_ver = _env.get("lean_toolchain", "").split(":v")[-1]
_mathlib_rev = _env.get("mathlib_rev", "")
_run_date = datetime.datetime.fromisoformat(_when).strftime("%-d %b %Y")
# Hero: tagline + scope-strip pill.
patch_once("Four records here are established results with traceable proofs.",
           f"{_nw(_n_thm).capitalize()} records here are established "
           "results with traceable proofs.", "HERO-TAGLINE")
patch_once("<span><b>4</b>&nbsp; established proven results</span>",
           f"<span><b>{_n_thm}</b>&nbsp; established proven results</span>",
           "HERO-PILL")
# Lean Centre: section-sub + replay paragraph. The replay date is
# dropped (the footer carries the current run date) and the tense is
# present — the file is re-run every cycle, so a pinned 5 Dec 2026
# date was stale the moment Cycle 13 ran.
patch_once("type-checks the four classical theorems against the Mathlib library.",
           f"type-checks the {_nw(_n_formalised)} classical theorems "
           "against the Mathlib library.", "LEAN-SUB")
patch_once("each of the four results exists as a formalised theorem in Mathlib",
           f"each of the {_nw(_n_formalised)} results exists as a "
           "formalised theorem in Mathlib", "LEAN-REPLAY-COUNT")
patch_once("on 5 Dec 2026 MATHNET's own file VerifyClassics.lean was type-checked "
           f"locally against the Mathlib v4.36.0 pre-built library (revision "
           "fc4f59e577feb1a4956671bc04ac18aaaf8cd842), Lean 4.36.0, and it passed "
           "with exit code 0.",
           "MATHNET's own file VerifyClassics.lean is type-checked locally "
           f"against the Mathlib v{_lean_ver} pre-built library (revision "
           f"{_mathlib_rev}), Lean {_lean_ver}, and it passes with exit "
           "code 0 — the latest re-run is recorded in the footer below.",
           "LEAN-REPLAY-DATE")
patch_once("the four theorems were type-checked locally against Mathlib "
           "v4.36.0 (fc4f59e) pre-built .olean cache with exit 0 and "
           "standard axiom closure; upstream proofs not recompiled from source.",
           f"the {_nw(_n_formalised)} theorems were type-checked locally "
           f"against Mathlib v{_lean_ver} ({_mathlib_rev[:7]}) pre-built "
           ".olean cache with exit 0 and standard axiom closure; upstream "
           "proofs not recompiled from source.", "LEAN-MEANS")
# Run-date ver-box (the two demonstrations shown are still Test.lean
# + VerifyClassics.lean; only the date was stale).
patch_once('<div class="vv">5 Dec 2026 · two runs</div>',
           f'<div class="vv">{_run_date} · two runs</div>', "LEAN-RUNDATE")
# VerifyClassics examples, read from the actual Lean file on disk.
# An example statement is the lines from "example" to the next blank
# line, joined — the proof term may sit on a continuation line (the
# sum example ends ":=\\n  Finset.sum_range_id (n + 1)"), so a
# "stop at :=" rule would truncate it.
_verify_rel = _env.get("verify_file")
_verify_disk = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "..", _verify_rel)
_verify_lines = open(_verify_disk).read().splitlines()
_examples = []
_cur = None
for _ln in _verify_lines:
    if _ln.startswith("example"):
        _cur = [_ln]
    elif _cur is not None and _ln.strip() == "":
        _examples.append(" ".join(" ".join(_cur).split()))
        _cur = None
    elif _cur is not None:
        _cur.append(_ln)
if _cur is not None:
    _examples.append(" ".join(" ".join(_cur).split()))
_n_checks = len(_examples)
assert _n_checks == _n_formal, (
    f"VerifyClassics.lean has {_n_checks} examples but the model has "
    f"{_n_formal} formal proofs — file and model disagree")
_decl_names = [f["mathlib_declaration"] for f in m["formal_proofs"]]
for _d in _decl_names:
    assert any(_d in _ex for _ex in _examples), (
        f"formal proof declaration {_d} not found in VerifyClassics.lean")
# Axiom audit, from the latest run record (same source as the footer).
_axioms = _latest.get("verifyclassics", {}).get("axioms", {})
assert set(_axioms) == set(_decl_names), (
    "latest run axiom declarations do not match the model formal proofs")
_axiom_lines = [f"'{d}' depends on axioms: [{', '.join(_axioms[d])}]"
                for d in _decl_names]
# Headings (each appears twice: section heading + terminal head).
assert html.count("VerifyClassics.lean — the five checks") == 2, (
    "VerifyClassics checks heading not found twice — template changed")
html = html.replace("VerifyClassics.lean — the five checks",
                    f"VerifyClassics.lean — the {_nw(_n_checks)} checks")
assert html.count("Axiom audit — #print axioms, run 5 Dec 2026 ~17:46 UTC, "
                  "exit code 0") == 2, (
    "Axiom audit heading not found twice — template changed")
html = html.replace("Axiom audit — #print axioms, run 5 Dec 2026 ~17:46 UTC, "
                    "exit code 0",
                    f"Axiom audit — #print axioms, latest re-run {_run_date}, "
                    "exit code 0")
# Code blocks (patch_block replaces from the match up to </pre>).
patch_block(r"<pre>example : \{ p : ℕ", "</pre>",
            "<pre>" + "\n".join(_examples), "VERIFYCLASSICS-PRE")
patch_block(r"<pre>'Nat\.infinite_setOfPred_prime' depends on axioms:",
            "</pre>", "<pre>" + "\n".join(_axiom_lines), "AXIOM-PRE")

# ---- 15. Graph interactivity (Cycle 16, Jake's ask ~02:03am) ----
# Node hover preview, dependency-path highlight, edge click, drag
# nodes. All data-driven from the emitted PROOFS / CONCEPTS / EDGES /
# POS — the generator only patches the template; no data, copy or
# spec changes. No sound, no autoplay, nothing moves on its own.
# CSS: preview card + edge-info panel + invisible edge hit-lines.
patch_once("  .node.dim{opacity:.18}",
           "  .node.dim{opacity:.18}\n"
           "  .edge-hit{stroke:rgba(0,0,0,0);stroke-width:14;pointer-events:stroke;cursor:pointer}\n"
           "  #node-preview{position:absolute;z-index:5;width:280px;background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:10px 12px;box-shadow:0 6px 24px rgba(0,0,0,.45);pointer-events:none}\n"
           "  #node-preview .npv-title{font-family:var(--serif);font-weight:500;font-size:1rem;line-height:1.25}\n"
           "  #node-preview .npv-plain{color:var(--ink-dim);font-size:.85rem;margin-top:4px}\n"
           "  #node-preview .npv-count{color:var(--ink-faint);font-family:var(--mono);font-size:.68rem;letter-spacing:.1em;text-transform:uppercase;margin-top:6px}\n"
           "  #edge-info{margin-top:14px;border-top:1px solid var(--line);padding-top:12px}\n"
           "  #edge-info .ei-title{font-family:var(--serif);font-size:1rem;line-height:1.3}\n"
           "  #edge-info .ei-rel,#edge-info .ei-src{color:var(--ink-dim);font-size:.85rem;margin-top:4px}",
           "INTERACT-CSS")
# HTML: preview card inside the graph stage; edge-info in the side panel.
patch_once('          <svg id="graph-svg" viewBox="0 0 900 520" role="img" aria-label="Knowledge graph of proven theorems and the concepts they depend on"></svg>',
           '          <svg id="graph-svg" viewBox="0 0 900 520" role="img" aria-label="Knowledge graph of proven theorems and the concepts they depend on"></svg>\n'
           '          <div id="node-preview" class="hidden"><div class="npv-title" id="npv-title"></div><div class="npv-plain" id="npv-plain"></div><div class="npv-count" id="npv-count"></div></div>',
           "INTERACT-PREVIEW-DIV")
patch_once('        <button class="btn hidden" id="np-open">Open full proof page →</button>',
           '        <button class="btn hidden" id="np-open">Open full proof page →</button>\n'
           '        <div id="edge-info" class="hidden"><div class="ei-title" id="ei-title"></div><div class="ei-rel" id="ei-rel"></div><div class="ei-src" id="ei-src"></div></div>',
           "INTERACT-EDGE-DIV")
# renderGraph: apply the highlight (chain computed once per render).
patch_once("  var visible = {};",
           "  highlightChain = highlightId ? dependencyChain(highlightId) : null;\n"
           "  var visible = {};", "INTERACT-HIGHLIGHT-CHAIN")
patch_once('    if (fCheck!=="all" && p.checkTag!==fCheck) return false;',
           '    if (fCheck!=="all" && p.checkTag!==fCheck) return false;\n'
           '    if (highlightChain && highlightChain.indexOf(p.id) === -1) return false;',
           "INTERACT-PROOFVISIBLE")
# Edge hit-lines (the visible line is stroke-width 1 — too thin to
# click reliably). Appended after the label, so a click on the label
# itself also lands on the hit-line; node groups are drawn after the
# edges, so a node label on top of a line still wins the click.
patch_once("    t.textContent=e[2]; g.appendChild(t);",
           "    t.textContent=e[2]; g.appendChild(t);\n"
           "    var hit=document.createElementNS(NS,\"line\");\n"
           "    hit.setAttribute(\"x1\",a.x); hit.setAttribute(\"y1\",a.y);\n"
           "    hit.setAttribute(\"x2\",b.x); hit.setAttribute(\"y2\",b.y);\n"
           "    hit.setAttribute(\"class\",\"edge-hit\");\n"
           "    hit.addEventListener(\"click\",function(ev){ ev.stopPropagation(); showEdgeInfo(e); });\n"
           "    g.appendChild(hit);",
           "INTERACT-EDGE-HIT")
# Node listeners: click becomes the highlight toggle; theorems gain
# hover preview + drag (mousedown stops propagation so the stage pan
# never starts on a node drag).
patch_once('    grp.addEventListener("click",function(ev){ ev.stopPropagation(); if(isTheorem) selectProof(id); });',
           '    grp.addEventListener("click",function(ev){ ev.stopPropagation(); onNodeClick(id, isTheorem); });\n'
           '    if (isTheorem){\n'
           '      grp.addEventListener("mouseenter",function(){ showNodePreview(id, grp); });\n'
           '      grp.addEventListener("mouseleave",function(){ hideNodePreview(); });\n'
           '      grp.addEventListener("mousedown",function(ev){ ev.stopPropagation(); startNodeDrag(ev, id); });\n'
           '    }',
           "INTERACT-NODE-LISTENERS")
# Stage pan: record the press point so a click after a pan does not
# clear the highlight (a plain click on empty space does clear it).
patch_once("  stage.addEventListener('mousedown',function(e){ drag={s:pt(e),v:{x:view.x,y:view.y}}; });",
           "  stage.addEventListener('mousedown',function(e){ drag={s:pt(e),v:{x:view.x,y:view.y}}; stage._downPt=pt(e); });",
           "INTERACT-PAN-DOWN")
patch_once("  stage.addEventListener('touchstart',function(e){ drag={s:pt(e),v:{x:view.x,y:view.y}}; },{passive:true});",
           "  stage.addEventListener('touchstart',function(e){ drag={s:pt(e),v:{x:view.x,y:view.y}}; stage._downPt=pt(e); },{passive:true});",
           "INTERACT-PAN-TOUCHSTART")
patch_once("  window.addEventListener('mouseup',function(){ drag=null; });",
           "  window.addEventListener('mouseup',function(e){ if(drag && stage._downPt){ var p=pt(e), dx=p.x-stage._downPt.x, dy=p.y-stage._downPt.y; if(dx*dx+dy*dy>25) svg._panned=true; } drag=null; });",
           "INTERACT-PAN-UP")
patch_once("  window.addEventListener('touchend',function(){ drag=null; });",
           "  window.addEventListener('touchend',function(e){ if(drag && stage._downPt && e.changedTouches && e.changedTouches[0]){ var dx=e.changedTouches[0].clientX-stage._downPt.x, dy=e.changedTouches[0].clientY-stage._downPt.y; if(dx*dx+dy*dy>25) svg._panned=true; } drag=null; });",
           "INTERACT-PAN-TOUCHEND")
# The interactivity functions themselves, before the first renderGraph() call.
_INTERACT_JS = '''
/* ================= GRAPH INTERACTIVITY (Cycle 16) ================= */
/* Hover preview, dependency-path highlight, edge click, drag nodes.
   All data-driven from the emitted PROOFS / CONCEPTS / EDGES / POS.
   No sound, no autoplay, nothing moves on its own. */
var highlightId = null;      /* theorem whose dependency chain is highlighted */
var highlightChain = null;   /* array of theorem ids in the chain, or null */
var dragState = null;        /* {id, startX, startY, origX, origY, moved} */
var suppressClick = false;   /* set when a drag ends, consumed by the next click */
function dependencyChain(id){
  var thmIds = {};
  PROOFS.forEach(function(p){ thmIds[p.id] = true; });
  var out = {}; out[id] = true;
  function walk(start, dir){
    var st = [start];
    while (st.length){
      var cur = st.pop();
      for (var i = 0; i < EDGES.length; i++){
        var e = EDGES[i], nxt = null;
        if (dir === 'pre' && e[0] === cur && thmIds[e[1]]) nxt = e[1];
        if (dir === 'dep' && e[1] === cur && thmIds[e[0]]) nxt = e[0];
        if (nxt && !out[nxt]){ out[nxt] = true; st.push(nxt); }
      }
    }
  }
  walk(id, 'pre'); walk(id, 'dep');
  var arr = []; for (var k in out) arr.push(k); return arr;
}
function nodeTitle(id){
  var t = null;
  PROOFS.forEach(function(p){ if (p.id === id) t = p.title; });
  if (t) return t;
  CONCEPTS.forEach(function(c){ if (c.id === id) t = c.label; });
  return id;
}
function showNodePreview(id, grp){
  if (dragState) return;
  var p = null; PROOFS.forEach(function(q){ if (q.id === id) p = q; });
  if (!p) return;
  var el = document.getElementById('node-preview');
  document.getElementById('npv-title').textContent = p.title;
  document.getElementById('npv-plain').textContent = p.plain;
  var n = p.proofCount || 1;
  document.getElementById('npv-count').textContent =
    n + (n === 1 ? ' proof record' : ' proof records');
  var r = grp.getBoundingClientRect();
  var st = document.getElementById('graph-stage').getBoundingClientRect();
  var left = r.left - st.left + 24, top = r.top - st.top - 8;
  if (left + 280 > st.width) left = r.left - st.left - 280 - 24;
  if (top + 130 > st.height) top = st.height - 130;
  if (top < 0) top = 0;
  el.style.left = left + 'px'; el.style.top = top + 'px';
  el.classList.remove('hidden');
}
function hideNodePreview(){
  document.getElementById('node-preview').classList.add('hidden');
}
function showEdgeInfo(e){
  var el = document.getElementById('edge-info');
  document.getElementById('ei-title').textContent =
    nodeTitle(e[0]) + ' \\u2014 ' + e[2] + ' \\u2014 ' + nodeTitle(e[1]);
  document.getElementById('ei-rel').textContent =
    'Relationship: ' + e[2] + ' (' + (e[7] || e[2]) + ')';
  document.getElementById('ei-src').textContent =
    'Source: ' + (e[6] || 'unknown');
  el.classList.remove('hidden');
}
function hideEdgeInfo(){
  document.getElementById('edge-info').classList.add('hidden');
}
function clearHighlight(){
  highlightId = null; hideEdgeInfo(); renderGraph();
}
function onNodeClick(id, isTheorem){
  if (!isTheorem) return;
  if (suppressClick){ suppressClick = false; return; }
  hideNodePreview();
  highlightId = (highlightId === id) ? null : id;
  hideEdgeInfo();
  selectProof(id);
}
function startNodeDrag(ev, id){
  var pt0 = POS[id]; if (!pt0) return;
  dragState = {id: id, startX: ev.clientX, startY: ev.clientY,
               origX: pt0.x, origY: pt0.y, moved: false};
  hideNodePreview();
  ev.preventDefault();
}
window.addEventListener('mousemove', function(ev){
  if (!dragState) return;
  var dx = ev.clientX - dragState.startX, dy = ev.clientY - dragState.startY;
  if (Math.abs(dx) + Math.abs(dy) > 4) dragState.moved = true;
  if (!dragState.moved) return;
  /* client px -> graph units: the svg scales 900 viewBox units across
     its displayed width, and the inner <g> adds the zoom factor. */
  var ctm = svg.getScreenCTM(), scale = 0;
  if (ctm && ctm.a) scale = ctm.a * view.k;
  if (!scale){
    var r = svg.getBoundingClientRect();
    if (r.width) scale = (r.width / 900) * view.k;
  }
  if (!scale) return;
  var nx = Math.max(20, Math.min(880, dragState.origX + dx / scale));
  var ny = Math.max(20, Math.min(500, dragState.origY + dy / scale));
  POS[dragState.id] = {x: Math.round(nx), y: Math.round(ny)};
  renderGraph();
});
window.addEventListener('mouseup', function(){
  if (dragState && dragState.moved) suppressClick = true;
  dragState = null;
});
svg.addEventListener('click', function(ev){
  if (svg._panned){ svg._panned = false; return; }
  if (suppressClick){ suppressClick = false; return; }
  if (ev.target === svg) clearHighlight();
});
'''
patch_once("renderGraph();\n\n/* ================= EXPLORE CARDS ================= */",
           _INTERACT_JS + "\nrenderGraph();\n\n/* ================= EXPLORE CARDS ================= */",
           "INTERACT-JS")

open(_HERE / (OUT + ".tmp"), "w").write(html)
print(f"WROTE {OUT}.tmp ({len(html.encode('utf-8'))} bytes; {len(html)} chars)")
print("Checks:")
print("  MN ids present:", sum(1 for t in m['theorems'] if t['id'] in html), f"/ {len(m['theorems'])}")
print("  theorem->theorem edge present:", '["sqrt2","pythagoras","depends on"' in html)
print("  'NQE' mentions:", html.count("NQE"), "| 'Theorem 8.7' mentions:", html.count("Theorem 8.7"))
print("  back-nav fix present:", "detailOrigin" in html and "Back to Graph" in html)
print("  detailOrigin occurrences:", html.count("detailOrigin"))

# ---- 13. Generated-HTML test suite (MN-BL-02, Cycle 4) ----
# A generator regression in the HTML users actually see must fail the
# build, not ship silently. Run test_prototype.py on the just-written
# TEMP output; only on PASS is it moved into place as the shipped
# output. A failure leaves the previous shipped output untouched and
# removes the broken temp file — a broken build never sits on disk
# as if shipped. (CI / pre-commit wiring is a future item, MN-BL-13,
# not claimed done.)
import subprocess as _subprocess
# Cycle 12: run the suite from this file's directory, so the
# generator works from ANY working directory (CI runs it from the
# repo root, where a bare "test_prototype.py" would not resolve).
_suite = _subprocess.run([sys.executable, "test_prototype.py", OUT + ".tmp"],
                         capture_output=True, text=True, cwd=str(_HERE))
print(_suite.stdout, end="")
if _suite.returncode != 0:
    print(_suite.stderr, end="", file=sys.stderr)
    try:
        os.remove(_HERE / (OUT + ".tmp"))
    except OSError:
        pass
    print("GENERATOR FAIL: generated-HTML test suite (MN-BL-02) failed — broken output NOT shipped; previous output untouched.")
    sys.exit(1)
os.replace(_HERE / (OUT + ".tmp"), _HERE / OUT)
print(f"SHIPPED {OUT}")
print("Generated-HTML test suite (MN-BL-02) PASS on generated output.")
```
## PART 6 — Committed-HTML freshness (check_committed_html.py) — CHANGED, in full
Default HTML v16 + docstring.
- SHA-256: `ddfe832a89e55b48485e3406cdeafcb08a83b96157fc07d73fd006f502b2c285`
- Size: 3269 bytes.
## PART 6 (continued) — model/check_committed_html.py in full

```python
#!/usr/bin/env python3
"""MATHNET committed-HTML freshness check (Cycle 6, MN-BL-13 precursor;
Cycle 8: default output is v10, and the banner wording rule is now
per-result — R9 in test_prototype.py. Cycle 10: default output is
v11; R9 now also asserts the banner result/timestamp groups and
the dim3 lawfulness of a FAIL banner. Cycle 12: default output is
v12. Cycle 14: default output is v14 (Euclid's lemma admitted).

Checks that the COMMITTED generated prototype HTML on disk is fresh:
its footer latest-Lean-run line matches lean-test/runs/latest.json
exactly (result + run file + run_finished_utc + SHA prefix, banner
iff FAIL/ERROR with the result wording — R9 in test_prototype.py)
and the whole generated suite passes on it.

  python3 check_committed_html.py [generated-prototype-v16.html]

Exit 0 only if fresh; exit 1 otherwise, with the failing check
named. Pre-commit / CI-ready: a hook or workflow can run this
script before a commit or push. CI runs this script on every push
(backlog item MN-BL-13, live since Cycle 8, first green run #9 on
6 Dec 2026).

No model file, prototype HTML or GitHub state is changed by this
script — it only reads them and runs test_prototype.py.
"""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
HTML = sys.argv[1] if len(sys.argv) > 1 else "generated-prototype-v16.html"

# A path given on the command line is taken as given (relative to the
# caller's working directory, exactly as typed — the workflow passes
# "model/generated-prototype-v12.html" from the repo root). A bare
# filename with no directory part falls back to this script's own
# directory, so a bare `python3 check_committed_html.py` still finds
# the committed prototype. (Cycle 12 shipped HERE / HTML
# unconditionally, which doubled the directory — model/model/... —
# and failed CI run #8 while the local FRESH check, run without the
# argument, passed.)
_given = Path(HTML)
# Resolve to an ABSOLUTE path: the generated suite below is run with
# cwd=model/, so a relative path would be re-resolved against model/
# and break (that is what CI run #8 hit inside test_prototype.py even
# after this script found the file).
html_path = (_given.resolve() if _given.is_file()
             else (HERE / HTML).resolve())
if not html_path.is_file():
    print(f"FAIL committed HTML not found: {html_path}")
    sys.exit(1)

latest_path = HERE.parent / "lean-test" / "runs" / "latest.json"
try:
    latest = json.loads(latest_path.read_text(encoding="utf-8"))
except (OSError, ValueError) as exc:
    print(f"FAIL latest.json unreadable ({latest_path}): {exc}")
    sys.exit(1)
print(f"latest.json: {latest.get('result')} — "
      f"{latest.get('run_file')} "
      f"({latest.get('run_finished_utc')})")

suite = subprocess.run([sys.executable, "test_prototype.py", str(html_path)],
                       capture_output=True, text=True, cwd=str(HERE))
print(suite.stdout, end="")
if suite.returncode != 0:
    print(suite.stderr, end="", file=sys.stderr)
    print("RESULT: STALE — committed HTML fails the generated suite; "
          "regenerate with build_prototype.py before committing.")
    sys.exit(1)
print(f"RESULT: FRESH — {HTML} matches the model and latest.json.")
```
## PART 7 — Model README (model/README.md) — CHANGED, in full
Cycle 16 section appended (Fermat admission, live-page fixes, graph re-space, interactivity, MN-BL-16, no-upload rule).
- SHA-256: `db667b39f413a5e459b4d3d1bf8e05b44fe499b0eda20f8640c3293ed674ce33`
- Size: 14703 bytes.
## PART 7 (continued) — model/README.md in full

````markdown
# MATHNET Relational Data Model — v1

Single source of truth for the prototype's collection data. Created 5 Dec 2026
(MATHNET Step 1 — Gemini Brief 002 top-ranked next step). The prototype HTML
is **generated from this model**; do not hand-edit the prototype data after
this. Frozen spec: `../02-technical-specification.md` (§3.1–§3.2) — NOT amended.

## Files

| File | What it is |
|---|---|
| `mathnet-model-v1.json` | The model. 6 theorems, 14 proofs, 7 formal proofs, 8 verification runs, 12 dependencies, 20 sources, 5 contributors, 1 AI agent, 5 concepts, 3 pathways. |
| `build_prototype.py` | Generator. Reads the model, uses the on-disk export (`workspace/your_files/mathnet-mathematical-intelligence-network/mathnet-mathematical-intelligence-network.html`, currently v5 content) as template, writes `generated-prototype-v8.html`. Most patches are idempotent (skip if already applied) so the generator can be re-run against its own earlier output; the data-block patches regenerate from the model every run. Every non-idempotent patch must match exactly once or the build FAILS. |
| `generated-prototype-v8.html` | Generated prototype (75,028 bytes, SHA-256 `aa1d74c80819fdd8d0ca5e11af86fba88f2ce5a96d429b16967cb3f26ef50db4`). JS syntax-checked; data-level runtime checks pass (see below). Build v8: footer surfaces the latest Lean verification re-run from `lean-test/runs/latest.json` (spec §4.5, Cycle 4). Diff v7→v8 is the footer latest-run line only. |
| `generated-prototype-v7.html` | Previous generated prototype (74,724 bytes, SHA-256 `69b97e71…c8c0a10`), kept for the v7→v8 diff. |
| `generated-prototype-v6.html` | Previous generated prototype (74,658 bytes, SHA-256 `22134c0b…51f5aa1b7`), kept for the v6→v7 diff. |
| `query_model.py` | Gemini evidence (1): lists all theorems with MN- IDs and all dependency edges with sources. Exit 0 only if complete. |
| `test_model.py` | Gemini evidence (2) + (3) + Two-Person, Two-Source Rule + referential integrity + formal-proof/axiom checks + NQE exclusion. Exit 1 if any test fails. |

## What the model holds

- **Theorems** `MN-THM-000001–000006`: primes, √2, sum, Pythagoras, FTA,
  Euclid's lemma. Status PROVED.
  Each carries `status_sources` — the sources backing its PROVED label.
- **Proofs** `MN-PRF-000001–000014`: one `main` per theorem plus
  `independent_route` / `variant` records, each with its own ancestry
  (logical + historical) and its own five evidence dimensions.
- **Formal proofs** `MN-FML-000001–000007`: the six classical theorems
  (Pythagoras twice — geometry iff form + vector inner-product form —
  plus FTA and Euclid's lemma),
  each an exact application of a named Mathlib declaration, verified by
  `lake env lean` / `lake build` exit 0 with only the standard axioms
  (propext, Classical.choice, Quot.sound). No sorryAx.
- **Verification runs** `MN-VRF-000001–000008`: the seven VerifyClassics runs
  plus the core-Lean Test.lean smoke-test run kept as a separate record so
  it is never confused with a theorem verification.
- **Dependencies** `MN-DEP-000001–000012`: 9 concept edges (as stored:
  theorem→concept) + **3 theorem→theorem edges** — MN-THM-000002 (√2)
  depends on MN-THM-000004 (Pythagoras), traced to Heath via Corry's
  footnote on Aristotle I.23: the preserved √2 proof's step AC² = 2AB²
  rests on Elements I.47. Nuance recorded in the edge: the arithmetic
  parity argument itself does not use Pythagoras; the geometric framing does.
  MN-THM-000002 (√2) also depends on MN-THM-000005 (FTA, unique
  factorisation — MN-DEP-000011), and MN-THM-000005 (FTA) depends on
  MN-THM-000006 (Euclid's lemma — MN-DEP-000012).
- **Sources** `MN-SRC-000001–000020`: live-verified URLs/DOIs where a stable
  recognised edition exists. No DOIs invented. The Pollack DOI (10.4171/EM/268)
  is for Pollack 2015 discussing Euler's proof, NOT Euler's original paper —
  recorded as such. Mathlib is cited by file path + pinned rev fc4f59e +
  line (verified locally by grep); public per-file mathlib4_docs URLs were
  not returned by search — open gap, noted in the model.
- **Pathways** `MN-PTH-000001–000003`: Levels 1–3 Proof Journey. Levels 4–6
  do not exist yet — no pathway may point at unadmitted material.

## Two-Person, Two-Source Rule (Gemini)

Every theorem's PROVED label must have ≥2 independent sources
(distinct `source_party` values in `status_sources`). Enforced by
`test_model.py` T3 — the build fails if any label has fewer.
Current counts: primes 5 parties, √2 4, sum 4 (Cycle 4: Levin §4.3
+ OpenStax §5.1 added, both verified live — was 2, "only just"),
Pythagoras 3, FTA 3, Euclid's lemma 4.

## Known gaps / debts (recorded in the model, not hidden)

- Concept nodes (c-prime, c-div, c-contra, c-induct, c-right) are
  definition/method nodes, NOT spec §3.1 entities — the frozen spec has
  no concept type. Recorded as a gap.
- Unmodelled dependencies flagged in the model: Book VI similarity
  theory (MN-PRF-000012) is NOT a record in the collection. Unique
  factorisation (MN-PRF-000006) was unmodelled until Cycle 13, when
  FTA was admitted as MN-THM-000005 and the dependency became the
  theorem→theorem edge MN-DEP-000011 (sqrt2 -> fta) — closed.
  Euclid's lemma (MN-PRF-000013 ancestry) was a cited lemma, not a
  record, until Cycle 14, when it was admitted as MN-THM-000006 and
  the dependency became the theorem→theorem edge MN-DEP-000012
  (fta -> euclid-lemma) — closed.
- MN-DEP-000005 (primes ↔ proof by contradiction) is
  `inferred_from_source`, not `traced` — the contradiction framing is a
  modern textbook re-dressing, not Euclid's wording.
- The Aristotle / Euclid X Appendix 27 claims were Gemini-sourced,
  not independently re-verified against a primary source (§18.6) —
  RESOLVED Cycle 4: Joyce I.47/I.48 + Jenkinson I.23 verified live
  verbatim against the canonical editions; Appendix 27 remains
  SECONDARY-SOURCE-ONLY (Heath Vol. 3 not read verbatim; Joyce Book
  X fetch inconclusive on X.115) — see cycle-04-log.md.
- Sum's second source is thin (2 parties only) — see the Two-Source Rule note.
  RESOLVED Cycle 4: sum now has 4 parties (Levin + OpenStax added).

## Verification (5 Dec 2026)

- `python3 query_model.py` — QUERY OK: 6 theorems, 12 edges, 3 theorem→theorem.
- `python3 test_model.py` — ALL TESTS PASS (T1–T8, incl. two-source rule,
  referential integrity, axiom audit, NQE exclusion).
- Generator output: JS syntax valid (`node --check`); Node data-level
  checks pass — all 8 edge endpoints resolve via `nodePos`, all LEVELS
  visit ids resolve, fields match the filter options exactly
  ("Number theory", "Geometry", "Algebra & series").
- 0 "NQE" / "Theorem 8.7" / "Jensen" strings in the generated HTML.
- Back-nav fix (§19.1) confirmed present in the template — the v3 export
  on disk already contains it (correcting the earlier summary claim that
  it did not). The generator asserts its presence and does not re-apply it.
- Build v8 (5 Dec 2026 ~21:17 UTC, Cycle 4): footer surfaces the latest
  Lean verification re-run from `lean-test/runs/latest.json` (spec §4.5
  — a page must never show a green "verified" on a stale successful
  run while the latest re-run is FAIL/ERROR). Latest run at build time:
  PASS, run-20261205T211733519042Z.json (pipeline v3, 20 checks).
  Diff v7→v8 is the footer latest-run line only. Generated v8:
  75,028 bytes, SHA-256
  `aa1d74c80819fdd8d0ca5e11af86fba88f2ce5a96d429b16967cb3f26ef50db4`.
  Suite on v8: ALL CHECKS PASS (R0–R9, incl. new R9 latest-run
  surfacing); deliberate-break tests B1–B5 all fail cleanly with
  named checks, no traceback.
- Build v7 (5 Dec 2026 ~19:10 UTC): Lean code-block wrapping
  (`.term pre`: `white-space:pre-wrap; overflow-wrap:anywhere;
  word-break:break-word`, `overflow-x:auto` kept as fallback). Fixes the
  defect found in the live v6 re-test (§22: Test.lean `<pre>` cut at the
  card's right edge at narrow width). Same wrapping pattern as the §21
  evidence-cell fix. Applies to all four Lean `<pre>` blocks in the
  Verification Centre — the VerifyClassics lines are far longer than
  Test.lean's, so the same latent cut applied to them. Diff v6→v7 is
  exactly 1 line, the fix only. Generated v7: 74,724 bytes, SHA-256
  `69b97e71a51bb2ad64db25753668a2843848e8cd54afa282919a250abc8c0a10`.
- Build v6 (5 Dec 2026 ~19:00 UTC): scroll restoration on Back (§19.3 fix —
  `detailReturnScroll` / `detailReturnLevel` / `backFromDetail`, tab clicks
  still scroll to top) and evidence-cell wrapping
  (`table.evidence td.note`: `overflow-wrap:anywhere; word-break:break-word`).
  Fixes for the two defects found in the live v5 click-through (audit §21:
  Q3 FAIL, Q5 clipped Lean cell). Live re-test on v6 performed 5 Dec 2026
  (audit §22) — found one further defect (Lean `<pre>` cut), fixed in v7.
- Generator note: the printed size is now the UTF-8 **byte** count (74,658),
  not `len(html)` characters (73,993) — the chars-vs-bytes confusion behind
  the §20.4 "73,671 bytes" stale figure.

## How to regenerate

```bash
cd workspace/commercial/mathnet/model
python3 build_prototype.py        # writes generated-prototype-v8.html
python3 query_model.py            # evidence (1)
python3 test_model.py             # evidence (2), (3), two-source rule
```

Then rebuild the artifact with `artifact.edit` on slug
`mathnet-mathematical-intelligence-network`, pointing the builder at
`generated-prototype-v8.html`. Do NOT push to GitHub without explicit
plain-words confirmation from Jake (recorded as pending in audit §20).

## Cycle 15 (6 Dec 2026) — Bézout's Identity admitted (theorem #7)

- **var POS fix (Gemini Cycle 15 (c), CRITICAL):** the generator used
  to emit unquoted JS object keys, so `euclid-lemma` shipped as
  `euclid-lemma:{x:775,y:430}` — invalid JavaScript that broke the
  whole app UI in a browser. Keys are now emitted with `json.dumps`
  (quoted strings); `test_prototype.py` R8 parses POS with
  `extract_js_array` (real `json.loads`), and new R11 runs a real JS
  syntax check (`node --check` on the page's `<script>` block when
  node is on PATH, plus a JSON parse of every emitted data block) —
  the generator refuses to ship (exit 1) when the emitted JS does not
  parse.
- **T13f strengthened (Gemini Cycle 15 (b)):** covers ALL valid
  spec §3.2.6 theorem→theorem relationships (not just `depends_on`),
  and rejects cycles (incl. self-loops) and duplicate
  `(from_id, to_id)` edges. The new Bézout edge MN-DEP-000013 is the
  first `proves_using` theorem→theorem edge.
- **Stale footer counts (own finding):** the template's original
  "Data model" paragraph (still "4 theorems, 12 proof records…")
  survived alongside the derived one, so every build from v8 to v14
  showed two contradictory Data model lines; the template also
  hardcoded "four established proven results" in two sentences. The
  generator now removes the template original and derives all three
  from the model; R7 asserts exactly one "Data model:" paragraph.
- **Bézout's Identity (MN-THM-000007):** `Int.gcd_eq_gcd_ab`
  (Mathlib/Data/Int/GCD.lean:172), pipeline PASS (25 checks),
  MN-VRF-000009 minted. Counts now: 7 theorems, 15 proofs,
  8 formal proofs, 9 verification runs, 14 dependencies, 23 sources.
- **No-upload rule (Jake, 6 Dec 2026 ~01:25am):** NOTHING is pushed
  until Gemini has verified the evidence pack. Cycle 15 is on disk
  only; the workflow file update (v14→v15 refs) is a pending upload,
  recorded in cycle-15-log.md — it is NOT yet pushed, and no CI run
  exists for this cycle yet.

## Cycle 16 (6 Dec 2026) — Fermat's Little Theorem + live-page fixes + interactivity
- **Fermat's Little Theorem (MN-THM-000008):** `ZMod.pow_card_sub_one_eq_one`
  (Mathlib/FieldTheory/Finite/Basic.lean:579), pipeline PASS (26 checks),
  MN-VRF-000010 minted. Counts now: 8 theorems, 16 proofs,
  9 formal proofs, 10 verification runs, 17 dependencies (5 theorem→theorem),
  26 sources, 9 contributors. Chain 92 -> 104.
  (Pre-upload fix per Gemini Cycle 17 verdict, 6 Dec 2026 ~02:47am:
  MN-CON-000009 deduplicated to MN-CON-000003 — 8 contributors,
  chain 92 -> 103, test_model 313 PASS.)
- **Live-page fixes (the v15 page said "Four records" / "four classical
  theorems" / "the five checks" beside a 7-theorem footer):** the hero
  tagline + pill and the whole Lean Centre (section-sub, replay paragraph,
  "VerifyClassics.lean — the N checks" headings, "What this means",
  Run-date ver-box, Axiom-audit headings + code) are now derived in the
  generator — counts from the model, the VerifyClassics examples from the
  Lean file on disk, the axiom audit from the latest run record. New R12
  asserts it (old v15 fails R12).
- **Graph re-spaced:** the v15 layout had the sqrt2 label + sub sitting
  on the bezout node circle (2 label problems) and 3 edge-label problems.
  New layout (rows 170/300/430, 8 theorems) + 6 EDGE_POS retunes/new
  entries. Verified 0 label problems and 0 edge-label overlaps with
  real font metrics (cycle16-work/verify_layout.py) and by new R13
  (conservative char-width estimates, no PIL). Known accepted residual:
  the sqrt2->fta line still passes through the bezout circle — the line
  is drawn before the nodes, so the circle covers it.
- **Interactivity (Jake's ask):** node hover preview (name, plain-English
  summary, proof-record count from a new `proofCount` on PROOFS), click
  highlights the full dependency chain (prerequisites + dependents,
  transitive, via a standalone `dependencyChain` function) and dims the
  rest, edge click shows the relationship + source (EDGES entries now
  carry source title + relationship value as elements 6/7), theorem
  nodes draggable (layout holds until reload). New R14 asserts the
  data/handlers are present; cycle16-break-scripts/break_interactivity.py
  runs the emitted dependencyChain in node against the real emitted
  EDGES/PROOFS data (6 chains exact). No headless browser exists on
  this VM, so no DOM interaction test was possible — recorded honestly.
- **Gemini Cycle 16 verdict notes (Step 1):** T13f validates
  `relationship` on theorem→theorem edges only — recorded as new
  backlog item MN-BL-16 (todo), not silently expanded. R11's
  node-absent fallback is documented honestly in the code (acceptable,
  no change).
- **No-upload rule (Jake, 6 Dec 2026 ~01:25am):** NOTHING is pushed
  until Gemini has verified the evidence pack. Cycle 16 is on disk
  only; the workflow file update (v15→v16 refs) is a pending upload,
  recorded in cycle-16-log.md — it is NOT yet pushed, and no CI run
  exists for this cycle yet.
````
## PART 8 — Lean verification pipeline (verify_pipeline.py) — CHANGED, in full
EXPECTED_DECLS + ZMod.pow_card_sub_one_eq_one (9 declarations); Cycle 15 self-label -> Cycle 16.
- SHA-256: `6929a3f8f03747ecb0a82ce550ee3231cce9d796e51f7c66f5426c6391059f05`
- Size: 57590 bytes.
## PART 8 (continued) — lean-test/verify_pipeline.py in full

```python
#!/usr/bin/env python3
"""MATHNET Cycle 16 — Automated Lean verification pipeline (Step 2, v6).

Re-runs the Lean verification that underpins MATHNET Dimension 3 and
records the run as a machine-readable log, so "Formally Verified" is
never a hand-typed claim again.

Cycle 10 changes (Gemini Cycle 9 challenge, implemented 5 Dec 2026):
  - Axiom-gate hardening (d): test_axioms_within_max() no longer
    vacuously passes on an empty axiom map — an empty dict is a
    failure, not a pass. And step 4 no longer silently defaults an
    unknown declaration to the full ALLOWED_AXIOMS via
    VERIFY_MAX_AXIOMS.get(d, sorted(ALLOWED_AXIOMS)): every
    declaration in expected_decls must have an EXPLICIT max bound
    (explicit_max_bounds()), or the run fails by name — a new
    formal proof added to the model without a pipeline max bound
    can no longer pass on the global allowed set.

Cycle 8 changes (Gemini Cycle 7 challenge, implemented 5 Dec 2026):
  - Per-declaration upper-bound axiom gates (d): the global subset
    gate test_axioms_within_allowed() is REMOVED — it was redundant
    with parse_axioms() and too permissive (a Classical.choice /
    Quot.sound regression into two_plus_two passed silently while
    TEST_AXIOM_REASONS still claimed "no axioms"). The gate is now
    test_axioms_within_max(): set(got) <= set(TEST_MAX_AXIOMS[decl])
    — two_plus_two, add_comm_example and sum_first_three have max
    [], three_dvd_twelve has max ["propext"], so a future
    constructive Nat.instDecidableDvd that drops [propext] still
    passes ([] <= {"propext"}) while any classical-axiom regression
    fails. The same per-declaration <= upper-bound rule now applies
    to VerifyClassics.lean (VERIFY_MAX_AXIOMS), replacing the exact
    equality that would have failed a future constructive Mathlib
    proof dropping an axiom. TEST_AXIOM_REASONS is documentation
    only and is labelled so in the run record.
  - ERROR/FAIL split hardened (b): stderr is now scanned for sorry /
    sorryAx even when a Lean run does not complete — TimeoutExpired
    stderr/stdout are captured (run_captured), and test_stderr from
    the Test.lean step (previously captured and never checked) is
    scanned too. A sorry printed before a timeout/kill is a genuine
    FAIL, never ERROR. Missing pinned Lean files are a genuine FAIL
    (presence checks in step 0), not an infrastructure ERROR.
  - Consecutive-error escalation (b): escalation now fires on
    _consec_errors >= 3 as well as >=3 consecutive timeouts, and
    consecutive_error_count() counts only the TRAILING run of
    timeouts — a non-timeout ERROR resets the timeout count, so a
    mixed streak [timeout, oom, timeout, timeout] no longer counts
    3 timeouts.
  - Contradictions fixed: mint_decision() now returns
    mint_required False when no formal proof is currently
    "verified" (its second FAIL branch used to return True,
    contradicting its own docstring and the spec); and the pipeline
    now genuinely resolves verify_file / test_file from the model
    (the Cycle 4 docstring claimed this while main() still hashed
    and executed the hardcoded VERIFY_FILE / TEST_FILE constants —
    those constants are deleted).
  - Model<->Lean declaration binding (e): EXPECTED_DECLS is derived
    from the model's formal_proofs[*].mathlib_declaration (check
    formal_proofs_carry_lean_declarations), so the pipeline verifies
    exactly the declarations the model claims — verified one set
    while claiming another is now impossible.

Re-runs the Lean verification that underpins MATHNET Dimension 3 and
records the run as a machine-readable log, so "Formally Verified" is
never a hand-typed claim again.

Cycle 6 changes (Gemini Cycle 5 challenge, implemented 5 Dec 2026):
  - Negative return codes and 137/143 (OOM / SIGKILL / VM
    interruption) are classified as infrastructure ERROR, not FAIL
    (classify_subprocess_exit); a missing .olean cache is detected
    upfront and treated as ERROR, and the Lean invocations are
    skipped rather than run into a known-broken cache.
  - FAIL keeps precedence over ERROR for sorry/sorryAx and SHA
    mismatch: those are genuine checks, never downgraded; axiom
    parsing is skipped (not failed) when the Lean run itself did
    not complete, so a timeout is never misread as a parse failure.
  - latest.json is written atomically (tmp + os.replace), so a kill
    mid-write cannot leave a stale PASS or a corrupt file; the run
    record file is written atomically the same way.
  - Consecutive ERRORs are counted (consecutive_errors /
    consecutive_timeouts in the record); >=3 consecutive timeouts
    on the same pinned SHA escalates as a logged BLOCKER — a
    genuinely broken proof hiding as a timeout must surface.
  - mint_decision is computed in code from the result and the
    formal proofs' current verification_status: only a genuine
    FAIL on a currently-verified proof requires a mint (transition
    verified -> failed). The pipeline still never mints an MN-VRF
    itself and never edits the model — that remains an operator
    step — but the decision is now asserted by code and unit-tested,
    not just claimed in prose. The remaining structural gap is
    recorded in cycle-06-log.md: nothing in code can force the
    operator to actually mint when mint_required is true.
  - Test.lean axiom gate is subset-only (D): the exact-match check
    (test_axioms_match_expected) is REMOVED — a future constructive
    Nat.instDecidableDvd that drops [propext] must not fail the
    pipeline. TEST_EXPECTED_AXIOMS is now documentation only; the
    gate is test_axioms_within_allowed() with per-decl reasons.

Cycle 4 changes (Gemini Cycle 3 challenge, implemented 5 Dec 2026):
  - Failure vs infrastructure error are now split (spec §3.6/§4.5,
    amended Cycle 4): a genuine verification failure records result
    FAIL (and would mint an MN-VRF on status transition); a transient
    infrastructure error (timeout, missing .olean cache, missing
    toolchain binary, VM interruption) records result ERROR, changes
    no verification_status and mints nothing. The run record carries
    `result_kind`: pass / verification_failure / infrastructure_error
    / pipeline_error, plus the `infra_failures` list.
  - Test.lean axiom comment corrected: [propext] on three_dvd_twelve
    comes from Nat's Decidable instance for (∣) used by `decide` —
    NOT from of_decide_eq_true (probe-verified Cycle 4:
    of_decide_eq_true is axiom-free, decide on a plain Nat equality
    is axiom-free, decide on 3 ∣ 12 pulls in [propext]). Each
    Test.lean declaration now carries a per-declaration reason
    (TEST_AXIOM_REASONS) and is checked against its own upper-bound
    max (TEST_MAX_AXIOMS, Cycle 8).
  - The model environment now pins both Lean files by repo-relative
    path (verify_file + test_file, Cycle 3 challenge item (c)); the
    pipeline verifies both paths resolve and reads them from the
    model instead of hardcoding them.

Cycle 2 changes (Gemini Cycle 1 challenge, implemented 5 Dec 2026):
  - parse_axioms() is a pure function: rejects duplicate declarations,
    parses the zero-axiom form ("'Decl' does not depend on any axioms")
    as [], checks axiom sets order-independently against the allowed
    set, forbids sorryAx / Lean.ofReduceBool / Lean.trustCompiler /
    any custom axiom, asserts the parsed declaration set equals the
    expected set, and fails on sorry/error text in stderr.
  - strip_comments() handles Lean block comments (/- ... -/, nested)
    and "--" inside string literals; the old line-split version did
    neither.
  - lean-toolchain, mathlib_rev and test_file_sha256 are pinned
    against the model environment; the BOUNDARY string is derived
    from the model's verification_boundary (Lean version no longer
    hardcoded).
  - Test.lean is checked the same way as VerifyClassics.lean
    (sorry/sorryAx, #print axioms on a temp copy, stdout/stderr
    recorded). The Test.lean step is a LOCAL re-run, not an
    independent one — the old "independent re-run" wording is gone.
  - Startup and subprocess errors write a FAIL run record instead of
    crashing with no record; --timeout applies to Test.lean too;
    run filenames use microsecond resolution plus a collision counter.
  - MN-VRF policy (frozen spec §3.6/§4.5 tension, see cycle-02-log):
    routine re-runs are logged as standalone run records and pointed
    to by lean-test/runs/latest.json; MN-VRF minting is reserved for
    material events (new theorem, changed Lean file SHA, toolchain /
    Mathlib upgrade, independent re-run). No MN-VRF is minted per
    routine run, and this script never edits the model.

Boundary (from the model environment.verification_boundary): this
type-checks locally against the Mathlib pre-built .olean cache;
upstream Mathlib proofs are NOT recompiled from source. The run
record states that boundary verbatim — it never claims a
from-source recompile.

Exit 0 only if every check passes; exit 1 otherwise, with the failing
check named. No model file, prototype HTML or GitHub state is changed
by this script — it only reads them and writes its own run log plus
latest.json.

Usage:
  python3 verify_pipeline.py [--timeout 900]
"""
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
LEANTEST = HERE / "leantest"
MODEL = HERE.parent / "model" / "mathnet-model-v1.json"
# NOTE (Cycle 8): there are deliberately NO hardcoded VERIFY_FILE /
# TEST_FILE constants any more. The Lean file paths are resolved from
# the model environment (verify_file / test_file) in main() — the
# Cycle 4 docstring claimed this while main() still hashed and ran
# the constants. Resolving from the model is what makes the claim
# true; a model that points elsewhere is honoured, not overridden.
RUNS_DIR = HERE / "runs"

ALLOWED_AXIOMS = frozenset({"propext", "Classical.choice", "Quot.sound"})
FORBIDDEN_AXIOMS = frozenset(
    {"sorryAx", "Lean.ofReduceBool", "Lean.trustCompiler"}
)
EXPECTED_DECLS = [
    "Nat.infinite_setOfPred_prime",
    "irrational_sqrt_two",
    "Finset.sum_range_id",
    "EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two",
    "norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero",
    "Nat.primeFactorsList_unique",
    "Nat.Prime.dvd_mul",
    "Int.gcd_eq_gcd_ab",
    "ZMod.pow_card_sub_one_eq_one",
]
TEST_DECLS = [
    "two_plus_two",
    "three_dvd_twelve",
    "add_comm_example",
    "sum_first_three",
]
# Test.lean theorems are core-Lean only. Three depend on no axioms;
# three_dvd_twelve depends on [propext] — the `decide` tactic's proof
# pulls propext in through Nat's Decidable instance for (∣)
# (decidable_of_iff), NOT through of_decide_eq_true: probe-verified
# Cycle 4 (5 Dec 2026) that of_decide_eq_true is axiom-free, that
# `decide` on a plain Nat equality is axiom-free, and that `decide`
# on 3 ∣ 12 reports [propext]. Cycle 2's comment blamed
# of_decide_eq_true — that was wrong; the [propext] expectation
# itself was and remains correct (the hardened parser caught the
# original "all four axiom-free" assumption honestly).
TEST_EXPECTED_AXIOMS = {
    "two_plus_two": [],
    "three_dvd_twelve": ["propext"],
    "add_comm_example": [],
    "sum_first_three": [],
}
# Why each Test.lean declaration has the axioms it has — recorded in
# the run record so a future change is explained, not just flagged.
# DOCUMENTATION ONLY: the enforced gate is TEST_MAX_AXIOMS below, not
# these reasons. A reason string is never evidence by itself (Cycle 8,
# Gemini Cycle 7 (d)).
TEST_AXIOM_REASONS = {
    "two_plus_two": "rfl on a closed Nat equality — no axioms.",
    "three_dvd_twelve": "`by decide` on 3 ∣ 12: propext enters via "
        "Nat's Decidable instance for (∣) (decidable_of_iff), not via "
        "of_decide_eq_true (probe-verified axiom-free, Cycle 4).",
    "add_comm_example": "Nat.add_comm is a core-Lean theorem — no axioms.",
    "sum_first_three": "rfl on a closed Nat equality — no axioms.",
}
# Per-declaration UPPER-BOUND axiom gates (Cycle 8, Gemini Cycle 7
# (d)). The gate is set(got) <= set(MAX[decl]): a declaration may use
# FEWER axioms than its max (a future constructive proof that drops
# [propext] passes), but never more, and never an axiom outside the
# allowed set (parse_axioms enforces that first). The old global
# subset gate allowed Classical.choice / Quot.sound to creep into
# any Test.lean declaration unnoticed.
TEST_MAX_AXIOMS = {
    "two_plus_two": [],
    "three_dvd_twelve": ["propext"],
    "add_comm_example": [],
    "sum_first_three": [],
}
# VerifyClassics.lean: today every declaration uses all three standard
# axioms, so each max is the full allowed set — the SAME per-declaration
# <= rule, which (unlike the old exact equality) lets a future
# constructive Mathlib proof drop an axiom without failing the run.
VERIFY_MAX_AXIOMS = {decl: sorted(ALLOWED_AXIOMS)
                     for decl in EXPECTED_DECLS}

ELAN_BIN = Path.home() / ".elan" / "bin"


def env_with_elan():
    env = dict(os.environ)
    if ELAN_BIN.is_dir():
        env["PATH"] = str(ELAN_BIN) + os.pathsep + env.get("PATH", "")
    return env


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def sha256_text(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def strip_comments(text):
    """Remove Lean comments, honouring string literals and nesting.

    - Line comments: -- to end of line.
    - Block comments: /- ... -/, nestable in Lean.
    - String literals "..." (with \\ escapes) are preserved verbatim,
      so "--" or "/-" inside a string is NOT treated as a comment.
    Newlines are preserved so line numbers survive stripping.
    """
    out = []
    i, n = 0, len(text)
    block_depth = 0
    while i < n:
        if block_depth:
            if text.startswith("/-", i):
                block_depth += 1
                i += 2
            elif text.startswith("-/", i):
                block_depth -= 1
                i += 2
            else:
                if text[i] == "\n":
                    out.append("\n")
                i += 1
            continue
        if text.startswith("/-", i):
            block_depth = 1
            i += 2
        elif text.startswith("--", i):
            j = text.find("\n", i)
            if j == -1:
                break
            out.append("\n")
            i = j + 1
        elif text[i] == '"':
            j = i + 1
            while j < n:
                if text[j] == "\\":
                    j += 2
                    continue
                if text[j] == '"':
                    j += 1
                    break
                j += 1
            out.append(text[i:j])
            i = j
        else:
            out.append(text[i])
            i += 1
    return "".join(out)


def parse_axioms(stdout, stderr="", expected=EXPECTED_DECLS,
                 allowed=ALLOWED_AXIOMS):
    """Parse Lean `#print axioms` output into {declaration: [axioms]}.

    Pure function — no I/O. Raises ValueError on any of:
      - sorry/error text in stderr,
      - a declaration reported twice (duplicate),
      - a declaration outside `expected` (extra) or missing from it,
      - an axiom outside `allowed` (includes sorryAx,
        Lean.ofReduceBool, Lean.trustCompiler and any custom axiom).

    Understands both Lean 4 forms:
      'Decl' depends on axioms: [a, b, c]
      'Decl' does not depend on any axioms   -> []
    Long lines may wrap mid-list: the output is whitespace-normalised
    before parsing, so wrapping cannot split a declaration's list.
    """
    if stderr:
        m = re.search(r"\bsorry\b", stderr, re.IGNORECASE)
        if m:
            raise ValueError(f"stderr contains sorry text: {stderr.strip()[:200]!r}")
        m = re.search(r"\berror\b", stderr, re.IGNORECASE)
        if m:
            raise ValueError(f"stderr contains error text: {stderr.strip()[:200]!r}")
    flat = re.sub(r"\s+", " ", stdout or "")
    axioms = {}
    for pattern, is_zero in (
        (r"'([^']+)' depends on axioms: \[([^\]]*)\]", False),
        (r"'([^']+)' does not depend on any axioms", True),
    ):
        for m in re.finditer(pattern, flat):
            decl = m.group(1)
            if decl in axioms:
                raise ValueError(f"duplicate axiom report for {decl!r}")
            if is_zero:
                axioms[decl] = []
            else:
                axioms[decl] = [a.strip() for a in m.group(2).split(",")
                                if a.strip()]
    missing = sorted(set(expected) - set(axioms))
    extra = sorted(set(axioms) - set(expected))
    if missing or extra:
        raise ValueError(
            f"axiom declarations do not match expected set: "
            f"missing={missing} extra={extra}"
        )
    for decl, ax_list in axioms.items():
        bad = sorted(set(ax_list) - set(allowed))
        if bad:
            raise ValueError(
                f"forbidden/custom axioms for {decl!r}: {bad} "
                f"(allowed: {sorted(allowed)})"
            )
        forbidden = sorted(set(ax_list) & FORBIDDEN_AXIOMS)
        if forbidden:
            raise ValueError(
                f"forbidden axioms for {decl!r}: {forbidden}"
            )
    return axioms


def classify_subprocess_exit(exit_code, timed_out=False):
    """Classify a subprocess outcome as pass / infra / genuine.

    Pure function — no I/O.
      - timed out, negative return code (killed by a signal, e.g.
        -9 SIGKILL), or 137/143 (OOM-kill / SIGTERM under a
        supervisor, the exit-code form of a VM interruption) are
        infrastructure errors, never verification failures.
      - any other non-zero exit code is a genuine verification
        failure (the proof did not type-check).
      - 0 is a pass.
    """
    if timed_out:
        return "infra"
    if exit_code is None:
        return "infra"
    if exit_code == 0:
        return "pass"
    if exit_code < 0 or exit_code in (137, 143):
        return "infra"
    return "genuine"


def test_axioms_within_max(axioms, max_map):
    """Per-declaration upper-bound axiom gate (Cycle 8, D).

    Returns (ok, violations): True iff every declaration's axiom
    list is a subset of ITS OWN max (not of the global allowed set).
    A declaration may use fewer axioms than its max — a future
    constructive Nat.instDecidableDvd that drops [propext] from
    three_dvd_twelve passes — but never more, and never an axiom
    outside its max. Deliberately NOT an exact match and NOT a
    global subset: the global subset gate (Cycle 6) let a
    Classical.choice / Quot.sound regression into two_plus_two pass
    silently. Pure function — no I/O.

    Cycle 10, Gemini Cycle 9 (d): an EMPTY axiom map is a failure,
    not a pass. The old code iterated over (axioms or {}).items(),
    so test_axioms_within_max({}, max_map) returned (True, {}) —
    a vacuous pass. parse_axioms() would have raised first in the
    pipeline flow, but the gate itself must not be vacuous.
    """
    if not axioms:
        return False, {"__empty__": [
            "no declarations parsed — an empty axiom map cannot "
            "pass the gate (Cycle 10)"]}
    violations = {}
    for decl, ax_list in axioms.items():
        allowed = set((max_map or {}).get(decl, []))
        extra = sorted(set(ax_list or []) - allowed)
        if extra:
            violations[decl] = extra
    # A declaration missing from the map has max [] — anything it
    # uses is a violation; a declaration with no axioms never is.
    return (not violations), violations


def explicit_max_bounds(expected_decls):
    """Explicit per-declaration max bounds for step 4 (Cycle 10).

    Returns ({decl: max}, [decls with NO explicit bound]).
    A declaration with no explicit entry in VERIFY_MAX_AXIOMS must
    NEVER silently default to the full ALLOWED_AXIOMS: the old
    .get() default let a new formal proof added to the model pass
    on the global allowed set — the Cycle 6 hole, reintroduced for
    unknown declarations. An unknown declaration is a failure (it
    must be given an explicit max bound in the pipeline), not a
    pass. Pure function — no I/O."""
    missing = [d for d in expected_decls if d not in VERIFY_MAX_AXIOMS]
    return ({d: VERIFY_MAX_AXIOMS[d] for d in expected_decls
             if d in VERIFY_MAX_AXIOMS}, missing)


def stderr_sorry_match(stderr):
    """Return the sorry/sorryAx word found in stderr, or None.

    Used to catch a sorry that only appears in stderr when a Lean
    run did not complete (timeout / kill / non-zero exit), where
    parse_axioms() never runs. A sorry printed before a timeout is
    a genuine verification failure, never an infrastructure error
    (Cycle 8, Gemini Cycle 7 (b)). Accepts str or bytes (timeout
    exceptions hand stderr back as bytes). Pure function — no I/O.
    """
    if isinstance(stderr, bytes):
        stderr = stderr.decode("utf-8", "replace")
    if not stderr:
        return None
    m = re.search(r"\bsorry(Ax)?\b", stderr, re.IGNORECASE)
    return m.group(0) if m else None


def mint_decision(result, result_kind, formal_statuses):
    """Decide, in code, whether this run requires an MN-VRF mint.

    Returns {"mint_required": bool, "reason": str}. Only a genuine
    verification FAIL on a formal proof that is currently
    "verified" requires a mint (the status transition
    verified -> failed, spec §3.6/§4.5). PASS and ERROR never
    require one. A genuine FAIL when NO formal proof is currently
    "verified" requires NO mint — there is no status transition to
    record (Cycle 8 fix, Gemini Cycle 7: the old second branch
    returned mint_required True here, contradicting this docstring
    and the spec). The failure run record itself is the evidence;
    the operator must still investigate. The pipeline never mints
    itself and never edits the model, so the mint remains an
    operator step.
    Pure function — no I/O.
    """
    if result == "FAIL" and result_kind == "verification_failure":
        if "verified" in (formal_statuses or []):
            return {"mint_required": True,
                    "reason": "genuine verification failure on a "
                    "currently-verified formal proof: status "
                    "transition verified -> failed (spec §3.6/§4.5); "
                    "operator must mint an MN-VRF — this script "
                    "never mints one itself."}
        return {"mint_required": False,
                "reason": "genuine verification failure, but no formal "
                "proof is currently 'verified' — no status transition "
                "to mint (spec §3.6/§4.5); the failure run record "
                "itself is the evidence; the operator must still "
                "investigate."}
    return {"mint_required": False,
            "reason": f"result {result} ({result_kind}) is not a "
            "status-changing verification failure; no mint."}


def consecutive_error_count(runs_dir, pinned_sha=None):
    """Count trailing ERROR run records (and trailing timeouts).

    Scans run-*.json in runs_dir in filename order (microsecond
    stamps, so filename order is time order) and counts the
    trailing run of result == "ERROR" records, restricted to the
    same pinned verify_file SHA when pinned_sha is given and the
    record carries it. Returns (error_count, timeout_count):
    timeout_count counts only the TRAILING run of timeout-ERRORs —
    a non-timeout ERROR resets it (Cycle 8, Gemini Cycle 7 (b)):
    a mixed streak [timeout, oom, timeout, timeout] (oldest to
    newest) has timeout_count 2, not 3. Pure function apart from
    reads.
    """
    runs_dir = Path(runs_dir)
    if not runs_dir.is_dir():
        return 0, 0
    files = sorted(p for p in runs_dir.glob("run-*.json"))
    errors = timeouts = 0
    timeouts_broken = False
    for path in reversed(files):
        try:
            rec = json.loads(path.read_text())
        except (OSError, ValueError):
            break
        if rec.get("result") != "ERROR":
            break
        if pinned_sha:
            env = rec.get("environment", {}) or {}
            sha = env.get("verify_file_sha256") or env.get("pinned_sha256")
            if sha and sha != pinned_sha:
                break
        errors += 1
        blob = json.dumps(rec.get("infra_failures", [])) + " " + \
            json.dumps(rec.get("checks", []))
        if timeouts_broken:
            pass
        elif "timeout" in blob.lower():
            timeouts += 1
        else:
            timeouts_broken = True
    return errors, timeouts


def classify_result(failures, infra_failures):
    """Classify a run's result from its failure lists (spec §3.6/§4.5).

    Returns (result, result_kind):
      - a genuine verification failure -> ("FAIL", "verification_failure")
      - infrastructure-only failures  -> ("ERROR", "infrastructure_error")
      - a pipeline_error only         -> ("ERROR", "pipeline_error")
      - no failures                  -> ("PASS", "pass")
    A genuine failure outranks an infrastructure error, so a run that
    both timed out and failed a check is FAIL, not ERROR.
    Pure function — no I/O.
    """
    genuine = [f for f in failures if f not in infra_failures
               and f != "pipeline_error"]
    if genuine:
        return "FAIL", "verification_failure"
    if infra_failures:
        return "ERROR", "infrastructure_error"
    if "pipeline_error" in failures:
        return "ERROR", "pipeline_error"
    return "PASS", "pass"


def boundary_from_model(environment):
    """Derive the run-record boundary from the pinned model environment.

    Uses environment.verification_boundary verbatim when present; the
    Lean/Mathlib version is never hardcoded in this script.
    """
    boundary = (environment or {}).get("verification_boundary")
    if boundary:
        return boundary
    lean = (environment or {}).get("lean_toolchain", "unknown")
    mathlib = (environment or {}).get("mathlib_version", "unknown")
    return (
        f"Type-checked locally against Mathlib {mathlib} "
        f"(Lean {lean}) pre-built .olean cache, "
        f"upstream proofs not recompiled from source."
    )


def run(cmd, cwd, timeout):
    start = time.monotonic()
    proc = subprocess.run(
        cmd, cwd=str(cwd), env=env_with_elan(),
        capture_output=True, text=True, timeout=timeout,
    )
    return proc, time.monotonic() - start


def run_captured(cmd, cwd, timeout):
    """Run a Lean step, capturing timeout output (Cycle 8, (b)).

    Like run(), but a timeout does NOT raise: it returns
    (None, timeout_seconds, exc) with exc.stdout / exc.stderr
    captured, so a sorry printed to stderr before the timeout can
    still be scanned and classified as a genuine FAIL instead of
    being lost. NOTE: CPython hands TimeoutExpired.stderr back as
    BYTES even with text=True, so the exception's output is decoded
    to str here — a caller must never assume its type.
    FileNotFoundError / OSError (missing binary) still raise, as in
    run(). Returns (proc, duration, timeout_exc) where exactly one
    of proc / timeout_exc is not None.
    """
    try:
        proc, dur = run(cmd, cwd, timeout)
        return proc, dur, None
    except subprocess.TimeoutExpired as exc:
        for attr in ("stdout", "stderr"):
            value = getattr(exc, attr, None)
            if isinstance(value, bytes):
                setattr(exc, attr,
                        value.decode("utf-8", "replace"))
        return None, float(timeout), exc


def unique_run_path():
    """Collision-safe run-record path (microsecond stamp + counter)."""
    RUNS_DIR.mkdir(exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    candidate = RUNS_DIR / f"run-{stamp}.json"
    counter = 1
    while candidate.exists():
        candidate = RUNS_DIR / f"run-{stamp}-{counter}.json"
        counter += 1
    return candidate


def _atomic_write(path, text):
    """Write text to path atomically (tmp file in the same directory
    + os.replace), so a kill mid-write cannot leave a stale PASS or
    a corrupt file. Pure helper — no pipeline logic."""
    path = Path(path)
    tmp = path.with_name(f".{path.name}.tmp-{os.getpid()}")
    tmp.write_text(text)
    os.replace(tmp, path)


def write_record(record):
    """Write a run record, update latest.json, return (path, sha256).

    Both files are written atomically (tmp + os.replace). The run
    file name is injected into the record as `run_file` BEFORE
    serialising, so the stored record and latest.json both carry
    it (Cycle 4 fix — the Cycle 3 version added `run_record_file`
    to the in-memory dict only after writing, so the stored file
    had no file name at all). `run_record_sha256` is a post-write
    value (the hash of the stored file) and is NOT inside the file
    itself — it is returned for the caller to log.
    """
    RUNS_DIR.mkdir(exist_ok=True)
    out = unique_run_path()
    record = dict(record)
    record["run_file"] = out.name
    text = json.dumps(record, indent=2) + "\n"
    _atomic_write(out, text)
    _atomic_write(RUNS_DIR / "latest.json", text)
    return out, sha256_text(text)


def main():
    timeout = 900
    if "--timeout" in sys.argv:
        timeout = int(sys.argv[sys.argv.index("--timeout") + 1])

    checks = []
    failures = []
    # Transient infrastructure errors (timeout, missing cache/binary,
    # VM interruption) are tracked separately from genuine verification
    # failures — see spec §3.6/§4.5 (Cycle 4). A name lands in
    # infra_failures only via check_infra().
    infra_failures = []

    def check(name, ok, detail=""):
        checks.append({"name": name, "ok": bool(ok), "detail": str(detail)})
        if not ok:
            failures.append(name)
        print(f"  {'PASS' if ok else 'FAIL'} {name} {detail}")

    def check_infra(name, detail=""):
        """Record a transient infrastructure error (result ERROR)."""
        checks.append({"name": name, "ok": False, "detail": str(detail)})
        failures.append(name)
        infra_failures.append(name)
        print(f"  ERROR {name} {detail}")

    print("MATHNET Lean verification pipeline — Cycle 16 (Step 2, v6)")
    started = datetime.now(timezone.utc).isoformat()

    # Defaults so a startup failure still produces a complete record.
    boundary = "unknown (model could not be read)"
    environment_record = {}
    formal_statuses = []
    olean_ok = True
    axioms = {}
    test_axioms = {}
    verify_stdout, verify_stderr = "", ""
    test_stdout, test_stderr = "", ""
    test_axiom_stdout, test_axiom_stderr = "", ""
    verify_exit, verify_dur = None, 0.0
    test_exit, test_dur = None, 0.0
    test_axiom_exit = None
    # Resolved from the model environment in step 0 (Cycle 8: no
    # hardcoded Lean paths anywhere in this script).
    verify_path = None
    test_path = None
    expected_decls = list(EXPECTED_DECLS)

    try:
        # --- 0. Load model pins (toolchain / Mathlib / file SHAs) ---
        model = json.loads(MODEL.read_text())
        env = model.get("environment", {})
        boundary = boundary_from_model(env)
        pinned_verify_sha = env.get("verify_file_sha256")
        pinned_toolchain = env.get("lean_toolchain")
        pinned_mathlib_rev = env.get("mathlib_rev")
        pinned_test_sha = env.get("test_file_sha256")
        if pinned_test_sha is None:
            check("test_file_sha256_pinned_in_model", False,
                  "environment.test_file_sha256 absent from model")
        if pinned_verify_sha is None:
            check("verify_file_sha256_pinned_in_model", False,
                  "environment.verify_file_sha256 absent from model")

        # Both Lean files are pinned by repo-relative path in the model
        # environment (Cycle 3 challenge item (c)); the model is the
        # single source of truth. Cycle 8: the paths are RESOLVED from
        # the model and USED for hashing and execution — the old code
        # only checked they resolved, then hashed and ran hardcoded
        # constants. A missing pinned file is a genuine FAIL, never
        # an infrastructure ERROR (Cycle 8, Gemini Cycle 7 (b)): the
        # hash is computed only when the file is present, so a
        # deletion cannot raise FileNotFoundError into the outer
        # except and be misclassified.
        verify_rel = env.get("verify_file")
        test_rel = env.get("test_file")
        repo_root = HERE.parent
        verify_path = (repo_root / verify_rel) if verify_rel else None
        test_path = (repo_root / test_rel) if test_rel else None
        check("verify_file_path_resolves",
              bool(verify_path) and verify_path.is_file(),
              f"{verify_rel!r} (repo-relative)")
        check("test_file_path_resolves",
              bool(test_path) and test_path.is_file(),
              f"{test_rel!r} (repo-relative)")
        actual_verify_sha = (sha256(verify_path)
                             if verify_path and verify_path.is_file()
                             else "")
        actual_test_sha = (sha256(test_path)
                           if test_path and test_path.is_file() else "")

        # Model<->Lean declaration binding (Cycle 8, Gemini Cycle 7
        # (e)): the declarations the pipeline verifies are the ones
        # the model's formal_proofs records claim, read from
        # formal_proofs[*].mathlib_declaration. A model that does
        # not carry them fails this check by name; the run continues
        # with the module fallback so the remaining checks still
        # execute and report.
        _fml_decls = [f.get("mathlib_declaration")
                      for f in model.get("formal_proofs", [])]
        check("formal_proofs_carry_lean_declarations",
              bool(_fml_decls) and all(_fml_decls)
              and len(_fml_decls) == len(set(_fml_decls)),
              f"mathlib_declaration values: {_fml_decls}")
        if _fml_decls and all(_fml_decls):
            expected_decls = list(_fml_decls)

        check("verify_file_sha256_matches_model",
              bool(actual_verify_sha)
              and actual_verify_sha == pinned_verify_sha,
              f"{actual_verify_sha[:12]}… vs pinned "
              f"{str(pinned_verify_sha)[:12]}…")

        # --- 1. Lean toolchain / Mathlib rev pinned against the model ---
        toolchain = (LEANTEST / "lean-toolchain").read_text().strip()
        expected_toolchain = f"leanprover/lean4:v{pinned_toolchain}"
        check("lean_toolchain_matches_model", toolchain == expected_toolchain,
              f"{toolchain!r} vs pinned {expected_toolchain!r}")
        manifest = json.loads((LEANTEST / "lake-manifest.json").read_text())
        mathlib_rev = next(
            (p["rev"] for p in manifest.get("packages", [])
             if p.get("name") == "mathlib"), "unknown")
        check("mathlib_rev_matches_model", mathlib_rev == pinned_mathlib_rev,
              f"{mathlib_rev[:12]}… vs pinned {pinned_mathlib_rev[:12]}…")
        if pinned_test_sha is not None:
            check("test_file_sha256_matches_model",
                  actual_test_sha == pinned_test_sha,
                  f"{actual_test_sha[:12]}… vs pinned {pinned_test_sha[:12]}…")

        environment_record = {
            "lean_toolchain": toolchain,
            "pinned_lean_toolchain": pinned_toolchain,
            "mathlib_rev": mathlib_rev,
            "pinned_mathlib_rev": pinned_mathlib_rev,
            "verify_file": verify_rel,
            "verify_file_sha256": actual_verify_sha,
            "pinned_sha256": pinned_verify_sha,
            "test_file": test_rel,
            "test_file_sha256": actual_test_sha,
            "pinned_test_file_sha256": pinned_test_sha,
        }
        # Formal proofs' current statuses — needed for the in-code
        # mint decision (Cycle 6): only a genuine FAIL on a
        # currently-verified proof requires a mint.
        formal_statuses = [f.get("verification_status")
                           for f in model.get("formal_proofs", [])]

        # --- 1b. .olean cache present? (Cycle 6) ---
        # A missing pre-built cache is an infrastructure error, not
        # a verification failure — detect it upfront and skip the
        # Lean invocations instead of running into a known-broken
        # cache and misreading the result.
        olean_paths = [
            LEANTEST / ".lake" / "build" / "lib" / "lean" / "Leantest"
            / "VerifyClassics.olean",
            LEANTEST / ".lake" / "packages" / "mathlib" / ".lake"
            / "build" / "lib" / "lean" / "Mathlib" / "Data" / "Nat"
            / "PrimeFin.olean",
        ]
        missing_olean = [str(p) for p in olean_paths if not p.is_file()]
        olean_ok = not missing_olean
        if not olean_ok:
            check_infra("olean_cache_present",
                        f"missing: {missing_olean} — infrastructure "
                        "error; Lean runs skipped, not failed")
        else:
            check("olean_cache_present", True,
                  f"{len(olean_paths)} expected .olean files present")

        # --- 2. No sorry in code (block comments / strings honoured) ---
        if verify_path and verify_path.is_file():
            code = strip_comments(verify_path.read_text())
            sorry_hits = re.findall(r"\bsorry\b|\bsorryAx\b", code)
            check("no_sorry_in_verify_file", not sorry_hits,
                  f"hits={sorry_hits}")
        else:
            print("  SKIP no_sorry_in_verify_file "
                  "(file missing — see step 0)")
        if test_path and test_path.is_file():
            test_code = strip_comments(test_path.read_text())
            test_sorry = re.findall(r"\bsorry\b|\bsorryAx\b", test_code)
            check("no_sorry_in_test_file", not test_sorry,
                  f"hits={test_sorry}")
        else:
            print("  SKIP no_sorry_in_test_file "
                  "(file missing — see step 0)")

        # --- 3. Run VerifyClassics.lean ---
        # Exit-code classification (Cycle 6): a negative code or
        # 137/143 (OOM / SIGKILL / VM interruption) is infrastructure
        # ERROR, not a verification FAIL. A missing binary is the
        # same. Only a plain non-zero exit is a genuine failure.
        # FAIL keeps precedence over ERROR for sorry / SHA mismatch
        # — those are genuine checks above/below and are never
        # downgraded by this classification. Cycle 8: the Lean file
        # path comes from the model (verify_path), and a timeout
        # captures stderr via run_captured so a sorry printed before
        # the timeout is still scanned (see the sorry scan below).
        if not olean_ok:
            print("  SKIP verifyclassics (no .olean cache — see ERROR above)")
        elif not (verify_path and verify_path.is_file()):
            print("  SKIP verifyclassics (file missing — see step 0)")
        else:
            try:
                _verify_arg = str(verify_path.relative_to(LEANTEST))
                proc, verify_dur, _texc = run_captured(
                    ["lake", "env", "lean", _verify_arg],
                    LEANTEST, timeout)
                if _texc is not None:
                    verify_exit = None
                    verify_stdout = _texc.stdout or ""
                    verify_stderr = _texc.stderr or ""
                    check_infra("verifyclassics_exit_0",
                                f"timeout after {timeout}s — infrastructure "
                                "error, not a verification failure "
                                "(spec §3.6/§4.5)")
                else:
                    verify_exit = proc.returncode
                    verify_stdout = proc.stdout or ""
                    verify_stderr = proc.stderr or ""
                    kind = classify_subprocess_exit(verify_exit)
                    if kind == "pass":
                        check("verifyclassics_exit_0", True,
                              f"exit=0 duration={verify_dur:.1f}s")
                    elif kind == "infra":
                        check_infra("verifyclassics_exit_0",
                                    f"exit={verify_exit} (killed/interrupted) "
                                    f"duration={verify_dur:.1f}s — infrastructure "
                                    "error, not a verification failure")
                    else:
                        check("verifyclassics_exit_0", False,
                              f"exit={verify_exit} duration={verify_dur:.1f}s")
            except (FileNotFoundError, OSError) as exc:
                check_infra("verifyclassics_exit_0",
                            f"could not start Lean: {type(exc).__name__}: "
                            f"{exc} — infrastructure error")
            # Sorry scan on any non-completed run (Cycle 8, (b)):
            # parse_axioms() below only runs on exit 0, so without
            # this a sorry printed to stderr before a timeout/kill
            # would be classified ERROR. A sorry here is genuine.
            if verify_exit != 0:
                _sorry = stderr_sorry_match(verify_stderr)
                if _sorry:
                    check("verifyclassics_no_sorry_in_stderr", False,
                          f"stderr contains {_sorry!r} before a "
                          f"non-completed run — genuine verification "
                          f"failure, not infrastructure error")

        # --- 4. Parse #print axioms lines (pure function) ---
        # Only parsed when the Lean run completed (exit 0). If it
        # timed out or was killed, parsing empty output would add a
        # spurious genuine failure and misread a timeout as a parse
        # failure — so the parse is skipped, not failed. The sorry
        # scan above already covers the timeout/kill case.
        if verify_exit == 0:
            try:
                axioms = parse_axioms(verify_stdout, verify_stderr,
                                      expected=expected_decls)
                check("axioms_parse", True, f"parsed {len(axioms)} declarations")
                # Per-declaration upper-bound gate (Cycle 8, (d);
                # Cycle 10: explicit bounds only — see
                # explicit_max_bounds()): set(got) <=
                # set(VERIFY_MAX_AXIOMS[decl]). The old exact equality
                # would fail a future constructive Mathlib proof that
                # drops an axiom; the max for each declaration today
                # is the full standard set. A declaration with NO
                # explicit bound fails the run by name — it must
                # never silently default to the full allowed set.
                _verify_max, _missing_bounds = explicit_max_bounds(
                    expected_decls)
                check("axioms_every_declaration_has_explicit_max_bound",
                      not _missing_bounds,
                      f"declarations without an explicit max bound: "
                      f"{_missing_bounds} — add them to "
                      f"VERIFY_MAX_AXIOMS in verify_pipeline.py"
                      if _missing_bounds else
                      f"{len(expected_decls)} declarations, all with "
                      f"explicit max bounds")
                for decl in expected_decls:
                    if decl not in _verify_max:
                        continue  # already failed by the check above
                    got = axioms.get(decl)
                    check(f"axioms_{decl}_within_max",
                          set(got or []) <= set(_verify_max[decl]),
                          f"got={got} max={_verify_max[decl]}")
                check("axioms_all_expected_present",
                      len(axioms) == len(expected_decls),
                      f"found={len(axioms)} expected={len(expected_decls)}")
            except ValueError as exc:
                check("axioms_parse", False, str(exc))
                axioms = {}
        elif verify_exit is not None:
            print("  SKIP axioms_parse (VerifyClassics did not complete)")

        # --- 5. Core-Lean smoke test (Test.lean, LOCAL re-run) ---
        if not olean_ok:
            print("  SKIP test_lean (no .olean cache — see ERROR above)")
        elif not (test_path and test_path.is_file()):
            print("  SKIP test_lean (file missing — see step 0)")
        else:
            try:
                _test_arg = str(test_path.relative_to(HERE))
                tproc, test_dur, _texc = run_captured(
                    ["lean", _test_arg], HERE, timeout)
                if _texc is not None:
                    test_exit = None
                    test_stdout = _texc.stdout or ""
                    test_stderr = _texc.stderr or ""
                    check_infra("test_lean_exit_0",
                                f"timeout after {timeout}s — infrastructure "
                                "error, not a verification failure "
                                "(spec §3.6/§4.5)")
                else:
                    test_exit = tproc.returncode
                    test_stdout = tproc.stdout or ""
                    test_stderr = tproc.stderr or ""
                    kind = classify_subprocess_exit(test_exit)
                    if kind == "pass":
                        check("test_lean_exit_0", True,
                              f"exit=0 duration={test_dur:.1f}s")
                    elif kind == "infra":
                        check_infra("test_lean_exit_0",
                                    f"exit={test_exit} (killed/interrupted) "
                                    f"duration={test_dur:.1f}s — infrastructure "
                                    "error, not a verification failure")
                    else:
                        check("test_lean_exit_0", False,
                              f"exit={test_exit} duration={test_dur:.1f}s")
            except (FileNotFoundError, OSError) as exc:
                check_infra("test_lean_exit_0",
                            f"could not start Lean: {type(exc).__name__}: "
                            f"{exc} — infrastructure error")
            # Sorry scan (Cycle 8, (b)): test_stderr was captured and
            # NEVER checked in v4. A sorry here is genuine, whatever
            # the exit was.
            if test_exit != 0:
                _sorry = stderr_sorry_match(test_stderr)
                if _sorry:
                    check("test_lean_no_sorry_in_stderr", False,
                          f"stderr contains {_sorry!r} before a "
                          f"non-completed run — genuine verification "
                          f"failure, not infrastructure error")

        # --- 6. Test.lean axioms: run a temp copy with #print axioms ---
        # Only probed when Test.lean itself completed (exit 0); a
        # timeout/kill skips the probe instead of failing it.
        # Gate is PER-DECLARATION UPPER BOUND (Cycle 8, (d)): the old
        # global subset check is removed, so a Classical.choice /
        # Quot.sound regression into two_plus_two fails, while a
        # future constructive Nat.instDecidableDvd that drops
        # [propext] from three_dvd_twelve passes.
        if test_exit != 0:
            print("  SKIP test_axioms probe (Test.lean did not complete)")
        else:
            try:
                with tempfile.NamedTemporaryFile(
                        mode="w", suffix=".lean", delete=False,
                        prefix="mathnet-test-axioms-") as tmp:
                    tmp.write(test_path.read_text())
                    tmp.write("\n")
                    for decl in TEST_DECLS:
                        tmp.write(f"#print axioms {decl}\n")
                    tmp_path = Path(tmp.name)
                try:
                    aproc, _adur, _atexc = run_captured(
                        ["lean", str(tmp_path)], HERE, timeout)
                    if _atexc is not None:
                        test_axiom_exit = None
                        test_axiom_stdout = _atexc.stdout or ""
                        test_axiom_stderr = _atexc.stderr or ""
                        check_infra("test_axioms_parse",
                                    f"timeout after {timeout}s — "
                                    "infrastructure error, not a "
                                    "verification failure (spec §3.6/§4.5)")
                    else:
                        test_axiom_exit = aproc.returncode
                        test_axiom_stdout = aproc.stdout or ""
                        test_axiom_stderr = aproc.stderr or ""
                        kind = classify_subprocess_exit(test_axiom_exit)
                        if kind == "infra":
                            check_infra("test_axioms_parse",
                                        f"axiom probe exit={test_axiom_exit} "
                                        "(killed/interrupted) — infrastructure error")
                        elif test_axiom_exit != 0:
                            check("test_axioms_parse", False,
                                  f"axiom probe exit={test_axiom_exit}")
                        else:
                            test_axioms = parse_axioms(
                                test_axiom_stdout, test_axiom_stderr,
                                expected=TEST_DECLS, allowed=ALLOWED_AXIOMS)
                            check("test_axioms_parse", True,
                                  f"parsed {len(test_axioms)} declarations")
                            # Per-declaration upper-bound gate (Cycle 8,
                            # (d)): every declaration's axioms must lie
                            # inside ITS OWN max. TEST_EXPECTED_AXIOMS
                            # is documentation only — it is NOT a gate.
                            within, violations = test_axioms_within_max(
                                test_axioms, TEST_MAX_AXIOMS)
                            check("test_axioms_within_max", within,
                                  f"axioms={test_axioms} "
                                  f"violations={violations} "
                                  f"max_bounds={TEST_MAX_AXIOMS} "
                                  f"(documented expectations, not a gate: "
                                  f"{TEST_EXPECTED_AXIOMS})")
                    # Sorry scan on the probe stderr too (Cycle 8, (b)).
                    if test_axiom_exit != 0:
                        _sorry = stderr_sorry_match(test_axiom_stderr)
                        if _sorry:
                            check("test_axioms_probe_no_sorry_in_stderr",
                                  False,
                                  f"stderr contains {_sorry!r} before a "
                                  f"non-completed probe — genuine "
                                  f"verification failure")
                finally:
                    tmp_path.unlink(missing_ok=True)
            except ValueError as exc:
                check("test_axioms_parse", False, str(exc))
                test_axioms = {}
            except (FileNotFoundError, OSError) as exc:
                check_infra("test_axioms_parse",
                            f"could not start Lean: {type(exc).__name__}: "
                            f"{exc} — infrastructure error")
    except Exception as exc:  # startup / unexpected failure: record, don't crash
        if isinstance(exc, (subprocess.TimeoutExpired, FileNotFoundError,
                            OSError)):
            check_infra("pipeline_error", f"{type(exc).__name__}: {exc}")
        else:
            check("pipeline_error", f"{type(exc).__name__}: {exc}")

    # Result classification (spec §3.6/§4.5, Cycle 4): a genuine
    # verification failure outranks an infrastructure error; an
    # infrastructure-only run is ERROR, never FAIL, and mints no MN-VRF.
    result, result_kind = classify_result(failures, infra_failures)
    passed = result == "PASS"
    # Consecutive-error escalation (Cycle 6, hardened Cycle 8): count
    # the trailing ERROR records on this pinned SHA, including this
    # run if it is one. >=3 consecutive ERRORs of ANY kind — or >=3
    # consecutive timeouts — is a logged BLOCKER. Cycle 6 escalated
    # only on timeouts, so three (or fifty) consecutive OOM kills,
    # SIGKILLs or missing-cache ERRORs logged ERROR forever with
    # escalation null (Gemini Cycle 7 (b)).
    _prev_errors, _prev_timeouts = consecutive_error_count(
        RUNS_DIR, pinned_sha=environment_record.get("pinned_sha256"))
    if result == "ERROR":
        _is_timeout = any("timeout" in str(c).lower() for c in checks
                          if not c["ok"]) or \
            "timeout" in json.dumps(infra_failures).lower()
        _consec_errors = _prev_errors + 1
        _consec_timeouts = _prev_timeouts + (1 if _is_timeout else 0)
    else:
        # A PASS (or FAIL) breaks the ERROR streak — the count is
        # consecutive errors, not cumulative ones.
        _consec_errors = 0
        _consec_timeouts = 0
    escalation = None
    if _consec_errors >= 3:
        escalation = (f"BLOCKER: >={_consec_errors} consecutive ERRORs "
                      f"on pinned verify_file SHA "
                      f"{str(environment_record.get('pinned_sha256'))[:12]}… "
                      "— investigate now; a genuinely broken proof may be "
                      "hiding as an infrastructure error. Do not keep "
                      "logging ERROR.")
    elif _consec_timeouts >= 3:
        escalation = (f"BLOCKER: >={_consec_timeouts} consecutive "
                      f"timeouts on pinned verify_file SHA "
                      f"{str(environment_record.get('pinned_sha256'))[:12]}… "
                      "— investigate now; a genuinely broken proof may be "
                      "hiding as a timeout. Do not keep logging ERROR.")
    if escalation:
        print(f"\n{escalation}")
    _mint = mint_decision(result, result_kind, formal_statuses)
    record = {
        "pipeline": "MATHNET Cycle 16 — automated Lean verification (Step 2, v6)",
        "run_started_utc": started,
        "run_finished_utc": datetime.now(timezone.utc).isoformat(),
        "result": result,
        "result_kind": result_kind,
        "consecutive_errors": _consec_errors,
        "consecutive_timeouts": _consec_timeouts,
        "escalation": escalation,
        "mint_decision": _mint,
        "boundary": boundary,
        "environment": environment_record,
        "verifyclassics": {
            "exit_code": verify_exit,
            "duration_seconds": round(verify_dur, 1),
            "axioms": axioms,
            "stdout": verify_stdout,
            "stderr": verify_stderr,
        },
        "test_lean": {
            "exit_code": test_exit,
            "duration_seconds": round(test_dur, 1),
            "stdout": test_stdout,
            "stderr": test_stderr,
            "axioms_probe_exit_code": test_axiom_exit,
            "axioms": test_axioms,
            "axiom_reasons": TEST_AXIOM_REASONS,
            "axiom_reasons_note": ("Documentation only — the enforced "
                "gate is the per-declaration upper bound "
                "axiom_max_bounds (Cycle 8); a reason string is never "
                "evidence by itself."),
            "axiom_max_bounds": TEST_MAX_AXIOMS,
            "axioms_probe_stdout": test_axiom_stdout,
            "axioms_probe_stderr": test_axiom_stderr,
        },
        "checks": checks,
        "failures": failures,
        "infra_failures": infra_failures,
    }

    try:
        out, record_sha = write_record(record)
        record["run_record_sha256"] = record_sha
        print(f"\nRun record: {out} (sha256 {record_sha[:12]}…) "
              f"+ latest.json")
    except Exception as exc:
        print(f"\nWARNING: could not write run record: {exc}",
              file=sys.stderr)
    print(f"RESULT: {result} ({result_kind}) — {len(checks)} checks, "
          f"{len(failures)} failures: {failures}")
    return 0 if passed else 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:  # last-resort ERROR record, never silent
        try:
            RUNS_DIR.mkdir(exist_ok=True)
            record = {
                "pipeline": "MATHNET Cycle 16 — automated Lean verification (Step 2, v6)",
                "run_started_utc": datetime.now(timezone.utc).isoformat(),
                "run_finished_utc": datetime.now(timezone.utc).isoformat(),
                "result": "ERROR",
                "result_kind": "pipeline_error",
                "boundary": "unknown (pipeline crashed before model load)",
                "environment": {},
                "error": f"{type(exc).__name__}: {exc}",
                "checks": [{"name": "pipeline_crash", "ok": False,
                            "detail": str(exc)}],
                "failures": ["pipeline_crash"],
                "infra_failures": [],
            }
            out, _sha = write_record(record)
            print(f"ERROR record written: {out}", file=sys.stderr)
        except Exception:
            pass
        print(f"pipeline crashed: {exc}", file=sys.stderr)
        sys.exit(1)
```
## PART 9 — Pipeline unit tests (test_verify_pipeline.py) — CHANGED, in full
Fermat fixture line ('ZMod.pow_card_sub_one_eq_one' depends on axioms: [propext, Classical.choice, Quot.sound]).
- SHA-256: `537279739ff8c56034ef547f88137103d966e48f37a992f0b9b6f534956f4ee0`
- Size: 26370 bytes.
## PART 9 (continued) — lean-test/test_verify_pipeline.py in full

```python
#!/usr/bin/env python3
"""Unit tests for MATHNET verify_pipeline.py (Cycles 4–10, Gemini challenges).

Pure-function tests only — no Lean invocation, no file writes outside
the pipeline's own helpers. Run: python3 test_verify_pipeline.py
"""
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import verify_pipeline as vp  # noqa: E402
from verify_pipeline import (  # noqa: E402
    ALLOWED_AXIOMS,
    EXPECTED_DECLS,
    TEST_AXIOM_REASONS,
    TEST_DECLS,
    TEST_EXPECTED_AXIOMS,
    TEST_MAX_AXIOMS,
    boundary_from_model,
    classify_result,
    classify_subprocess_exit,
    consecutive_error_count,
    explicit_max_bounds,
    mint_decision,
    parse_axioms,
    run_captured,
    stderr_sorry_match,
    strip_comments,
    test_axioms_within_max,
    unique_run_path,
    write_record,
)


def full_output(axiom_map):
    """Build a #print axioms stdout from {decl: [axioms] or None}.

    None means the zero-axiom form ('does not depend on any axioms').
    """
    lines = []
    for decl in EXPECTED_DECLS:
        ax = axiom_map.get(decl, ["propext", "Classical.choice", "Quot.sound"])
        if ax is None:
            lines.append(f"'{decl}' does not depend on any axioms")
        else:
            lines.append(f"'{decl}' depends on axioms: [{', '.join(ax)}]")
    return "\n".join(lines) + "\n"


class TestParseAxioms(unittest.TestCase):
    def test_wrapped_output(self):
        # Long lines wrap mid-list in Lean 4.36.0 output.
        out = (
            "'Nat.infinite_setOfPred_prime' depends on axioms: [propext,\n"
            "Classical.choice, Quot.sound]\n"
            "'irrational_sqrt_two' depends on axioms: [propext, Classical.choice,\n"
            "Quot.sound]\n"
            "'Finset.sum_range_id' depends on axioms: [propext, Classical.choice, "
            "Quot.sound]\n"
            "'EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two' "
            "depends on axioms: [propext,\nClassical.choice, Quot.sound]\n"
            "'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero' depends on "
            "axioms: [propext, Classical.choice, Quot.sound]\n"
            "'Nat.primeFactorsList_unique' depends on axioms: [propext,\n"
            "Classical.choice, Quot.sound]\n"
            "'Nat.Prime.dvd_mul' depends on axioms: [propext, Classical.choice,\n"
            "Quot.sound]\n"
            "'Int.gcd_eq_gcd_ab' depends on axioms: [propext, Quot.sound]\n"
            "'ZMod.pow_card_sub_one_eq_one' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
        )
        result = parse_axioms(out)
        self.assertEqual(set(result), set(EXPECTED_DECLS))
        for decl in EXPECTED_DECLS:
            # Cycle 15: subset, not equality — a declaration may use
            # FEWER axioms than the allowed set (Int.gcd_eq_gcd_ab
            # genuinely depends only on [propext, Quot.sound], verified
            # by the live type-check). The production gate is the same
            # <= rule (test_axioms_within_max); an exact-equality
            # assertion would fail every honest declaration that does
            # not use all three axioms.
            self.assertTrue(set(result[decl]) <= set(ALLOWED_AXIOMS),
                            f"{decl}: {result[decl]} not within allowed")

    def test_reordered_axiom_lists(self):
        out = full_output({
            decl: ["Quot.sound", "propext", "Classical.choice"]
            for decl in EXPECTED_DECLS
        })
        result = parse_axioms(out)
        for decl in EXPECTED_DECLS:
            # Order-independent: the set is what matters.
            self.assertEqual(set(result[decl]), set(ALLOWED_AXIOMS))

    def test_zero_axiom_form(self):
        ax_map = {decl: ["propext", "Classical.choice", "Quot.sound"]
                  for decl in EXPECTED_DECLS}
        ax_map["Finset.sum_range_id"] = None
        result = parse_axioms(full_output(ax_map))
        self.assertEqual(result["Finset.sum_range_id"], [])
        self.assertEqual(set(result["Finset.sum_range_id"]),
                         set())

    def test_sorry_ax_rejected(self):
        ax_map = {decl: ["propext", "Classical.choice", "Quot.sound"]
                  for decl in EXPECTED_DECLS}
        ax_map["irrational_sqrt_two"] = ["propext", "sorryAx"]
        with self.assertRaises(ValueError):
            parse_axioms(full_output(ax_map))

    def test_custom_axiom_rejected(self):
        ax_map = {decl: ["propext", "Classical.choice", "Quot.sound"]
                  for decl in EXPECTED_DECLS}
        ax_map["irrational_sqrt_two"] = [
            "propext", "Classical.choice", "Quot.sound", "MyCustomAxiom"]
        with self.assertRaises(ValueError):
            parse_axioms(full_output(ax_map))

    def test_of_reduce_bool_and_trust_compiler_rejected(self):
        for bad in ("Lean.ofReduceBool", "Lean.trustCompiler"):
            ax_map = {decl: ["propext", "Classical.choice", "Quot.sound"]
                      for decl in EXPECTED_DECLS}
            ax_map["Nat.infinite_setOfPred_prime"] = ["propext", bad]
            with self.assertRaises(ValueError, msg=bad):
                parse_axioms(full_output(ax_map))

    def test_duplicate_declaration_rejected(self):
        out = full_output({}) + (
            "'irrational_sqrt_two' depends on axioms: "
            "[propext, Classical.choice, Quot.sound]\n")
        with self.assertRaises(ValueError):
            parse_axioms(out)

    def test_duplicate_across_forms_rejected(self):
        out = full_output({}) + (
            "'irrational_sqrt_two' does not depend on any axioms\n")
        with self.assertRaises(ValueError):
            parse_axioms(out)

    def test_extra_declaration_rejected(self):
        out = full_output({}) + (
            "'SomeOther.theorem' depends on axioms: [propext]\n")
        with self.assertRaises(ValueError):
            parse_axioms(out)

    def test_missing_declaration_rejected(self):
        lines = full_output({}).splitlines()[:-1]
        with self.assertRaises(ValueError):
            parse_axioms("\n".join(lines) + "\n")

    def test_stderr_sorry_rejected(self):
        with self.assertRaises(ValueError):
            parse_axioms(full_output({}), stderr="warning: declaration uses 'sorry'\n")

    def test_stderr_error_rejected(self):
        with self.assertRaises(ValueError):
            parse_axioms(full_output({}), stderr="error: unknown identifier 'foo'\n")

    def test_empty_stdout_rejected(self):
        with self.assertRaises(ValueError):
            parse_axioms("")

    def test_test_lean_expected_axioms(self):
        # Ground truth, verified live 5 Dec 2026: `decide` makes
        # three_dvd_twelve depend on [propext]; the other three
        # depend on no axioms. Cycle 2 first assumed all four were
        # axiom-free; the parser caught that error.
        out = (
            "'two_plus_two' does not depend on any axioms\n"
            "'three_dvd_twelve' depends on axioms: [propext]\n"
            "'add_comm_example' does not depend on any axioms\n"
            "'sum_first_three' does not depend on any axioms\n"
        )
        result = parse_axioms(out, expected=TEST_DECLS,
                              allowed=ALLOWED_AXIOMS)
        for decl, expected in TEST_EXPECTED_AXIOMS.items():
            self.assertEqual(set(result[decl]), set(expected))


class TestStripComments(unittest.TestCase):
    def test_line_comment_with_sorry_removed(self):
        src = "theorem foo : True := trivial -- sorry here\n"
        self.assertNotIn("sorry", strip_comments(src))
        self.assertIn("theorem foo", strip_comments(src))

    def test_block_comment_with_sorry_removed(self):
        src = "/- sorryAx inside a block comment -/\ntheorem foo : True := trivial\n"
        self.assertNotIn("sorry", strip_comments(src))
        self.assertIn("theorem foo", strip_comments(src))

    def test_nested_block_comments(self):
        src = ("/- outer /- inner sorry -/ still comment -/\n"
               "theorem foo : True := trivial\n")
        self.assertNotIn("sorry", strip_comments(src))
        self.assertIn("theorem foo", strip_comments(src))

    def test_dashes_inside_string_preserved(self):
        src = 'def s := "a -- b /- c -/"\ntheorem foo : True := trivial\n'
        stripped = strip_comments(src)
        self.assertIn('"a -- b /- c -/"', stripped)

    def test_block_comment_markers_inside_string_preserved(self):
        src = 'def s := "/- not a comment -/"\n'
        self.assertIn('"/- not a comment -/"', strip_comments(src))

    def test_line_numbers_preserved(self):
        src = "line one\n-- comment\nline three\n"
        stripped = strip_comments(src)
        self.assertEqual(stripped.count("\n"), src.count("\n"))


class TestBoundaryAndPaths(unittest.TestCase):
    def test_boundary_from_model_verbatim(self):
        env = {"verification_boundary": "Model boundary text.",
               "lean_toolchain": "4.36.0", "mathlib_version": "v4.36.0"}
        self.assertEqual(boundary_from_model(env), "Model boundary text.")

    def test_boundary_derived_without_hardcoded_version(self):
        env = {"lean_toolchain": "9.99.9", "mathlib_version": "v9.99.9"}
        boundary = boundary_from_model(env)
        self.assertIn("9.99.9", boundary)
        self.assertNotIn("4.36.0", boundary)

    def test_unique_run_paths_do_not_collide(self):
        first = unique_run_path()
        second = unique_run_path()
        self.assertNotEqual(first, second)


class TestClassifyResult(unittest.TestCase):
    def test_no_failures_is_pass(self):
        self.assertEqual(classify_result([], []), ("PASS", "pass"))

    def test_genuine_failure_is_fail(self):
        self.assertEqual(
            classify_result(["verifyclassics_exit_0"], []),
            ("FAIL", "verification_failure"))

    def test_infra_only_is_error_not_fail(self):
        self.assertEqual(
            classify_result(["verifyclassics_exit_0"],
                            ["verifyclassics_exit_0"]),
            ("ERROR", "infrastructure_error"))

    def test_genuine_failure_outranks_infra_error(self):
        # A run that both timed out and failed a check is FAIL, not ERROR.
        self.assertEqual(
            classify_result(["test_lean_exit_0", "axioms_parse"],
                            ["test_lean_exit_0"]),
            ("FAIL", "verification_failure"))

    def test_sorry_is_never_downgraded_to_error(self):
        # FAIL precedence (Cycle 6, B): a sorry present alongside a
        # timeout is still FAIL — a sorry must never be downgraded
        # to ERROR by the infrastructure split.
        self.assertEqual(
            classify_result(["no_sorry_in_test_file",
                             "verifyclassics_exit_0"],
                            ["verifyclassics_exit_0"]),
            ("FAIL", "verification_failure"))

    def test_sha_mismatch_is_never_downgraded_to_error(self):
        self.assertEqual(
            classify_result(["verify_file_sha256_matches_model",
                             "test_lean_exit_0"],
                            ["test_lean_exit_0"]),
            ("FAIL", "verification_failure"))

    def test_pipeline_error_only_is_error(self):
        self.assertEqual(
            classify_result(["pipeline_error"], []),
            ("ERROR", "pipeline_error"))

    def test_axiom_reasons_cover_every_test_decl(self):
        self.assertEqual(set(TEST_AXIOM_REASONS), set(TEST_DECLS))
        for decl, reason in TEST_AXIOM_REASONS.items():
            self.assertTrue(reason.strip(), decl)


class TestClassifySubprocessExit(unittest.TestCase):
    """Cycle 6 (B): negative codes and 137/143 are infra, not FAIL."""

    def test_exit_0_is_pass(self):
        self.assertEqual(classify_subprocess_exit(0), "pass")

    def test_exit_1_is_genuine(self):
        self.assertEqual(classify_subprocess_exit(1), "genuine")

    def test_negative_return_code_is_infra(self):
        # subprocess returns -N when the child dies by signal N.
        self.assertEqual(classify_subprocess_exit(-9), "infra")
        self.assertEqual(classify_subprocess_exit(-15), "infra")

    def test_137_and_143_are_infra(self):
        # 137 = OOM-kill (128+9), 143 = SIGTERM under a supervisor.
        self.assertEqual(classify_subprocess_exit(137), "infra")
        self.assertEqual(classify_subprocess_exit(143), "infra")

    def test_timeout_is_infra(self):
        self.assertEqual(classify_subprocess_exit(1, timed_out=True),
                         "infra")

    def test_none_exit_is_infra(self):
        self.assertEqual(classify_subprocess_exit(None), "infra")


class TestPerDeclMaxAxiomGate(unittest.TestCase):
    """Cycle 8 (d): the Test.lean gate is a per-declaration upper
    bound, not a global subset and not an exact match."""

    def test_current_map_passes_max_gate(self):
        ok, violations = test_axioms_within_max(TEST_EXPECTED_AXIOMS,
                                                TEST_MAX_AXIOMS)
        self.assertTrue(ok)
        self.assertEqual(violations, {})

    def test_future_propext_free_map_passes(self):
        # A future constructive Nat.instDecidableDvd that drops
        # [propext] from three_dvd_twelve must PASS, not fail.
        future = dict(TEST_EXPECTED_AXIOMS)
        future["three_dvd_twelve"] = []
        ok, _ = test_axioms_within_max(future, TEST_MAX_AXIOMS)
        self.assertTrue(ok)

    def test_forbidden_axiom_fails_max_gate(self):
        bad = dict(TEST_EXPECTED_AXIOMS)
        bad["three_dvd_twelve"] = ["propext", "sorryAx"]
        ok, violations = test_axioms_within_max(bad, TEST_MAX_AXIOMS)
        self.assertFalse(ok)
        self.assertEqual(violations, {"three_dvd_twelve": ["sorryAx"]})

    def test_classical_axiom_regression_into_rfl_decl_fails(self):
        # The Cycle 6 global subset gate let this pass silently:
        # Classical.choice creeping into two_plus_two (rfl).
        bad = dict(TEST_EXPECTED_AXIOMS)
        bad["two_plus_two"] = ["Classical.choice"]
        ok, violations = test_axioms_within_max(bad, TEST_MAX_AXIOMS)
        self.assertFalse(ok)
        self.assertEqual(violations,
                         {"two_plus_two": ["Classical.choice"]})

    def test_quot_sound_regression_into_add_comm_fails(self):
        bad = dict(TEST_EXPECTED_AXIOMS)
        bad["add_comm_example"] = ["Quot.sound"]
        ok, _ = test_axioms_within_max(bad, TEST_MAX_AXIOMS)
        self.assertFalse(ok)

    def test_propext_regression_into_sum_first_three_fails(self):
        bad = dict(TEST_EXPECTED_AXIOMS)
        bad["sum_first_three"] = ["propext"]
        ok, _ = test_axioms_within_max(bad, TEST_MAX_AXIOMS)
        self.assertFalse(ok)

    def test_exact_match_is_not_a_gate(self):
        # Deliberately: the pipeline no longer contains a
        # test_axioms_match_expected CHECK call (the name still
        # appears once in the module docstring, explaining its
        # removal — that is documentation, not a gate).
        src = Path(vp.__file__).read_text()
        self.assertNotIn('check("test_axioms_match_expected"', src)
        self.assertNotIn("test_axioms_match_expected\", match", src)

    def test_empty_axiom_map_fails_max_gate(self):
        # Cycle 10, Gemini Cycle 9 (d): the old gate iterated over
        # an empty dict and returned (True, {}) — a vacuous pass.
        ok, violations = test_axioms_within_max({}, TEST_MAX_AXIOMS)
        self.assertFalse(ok)
        self.assertIn("__empty__", violations)

    def test_empty_max_map_with_axioms_fails(self):
        # A declaration with axioms and no max bound at all fails.
        ok, violations = test_axioms_within_max(
            {"two_plus_two": ["propext"]}, {})
        self.assertFalse(ok)
        self.assertEqual(violations,
                         {"two_plus_two": ["propext"]})

    def test_unknown_declaration_has_no_silent_default_max(self):
        # Cycle 10, Gemini Cycle 9 (d): a declaration with no
        # explicit entry in VERIFY_MAX_AXIOMS must be reported
        # missing — never silently given the full allowed set.
        max_map, missing = explicit_max_bounds(
            ["Nat.infinite_setOfPred_prime", "Some.New.Decl"])
        self.assertEqual(missing, ["Some.New.Decl"])
        self.assertNotIn("Some.New.Decl", max_map)
        self.assertEqual(
            max_map["Nat.infinite_setOfPred_prime"],
            sorted(ALLOWED_AXIOMS))

    def test_known_declarations_all_have_explicit_bounds(self):
        max_map, missing = explicit_max_bounds(EXPECTED_DECLS)
        self.assertEqual(missing, [])
        self.assertEqual(set(max_map), set(EXPECTED_DECLS))

    def test_no_silent_default_max_in_step_4(self):
        # The old VERIFY_MAX_AXIOMS.get(d, sorted(ALLOWED_AXIOMS))
        # default must not appear in the pipeline CODE (mirrors the
        # Cycle 8 test_global_subset_gate_is_gone). The module
        # docstring legitimately names it once as removed, so the
        # docstring is excluded from the check.
        src = Path(vp.__file__).read_text()
        body = src.split('"""', 2)[-1]
        self.assertNotIn("VERIFY_MAX_AXIOMS.get(", body)

    def test_global_subset_gate_is_gone(self):
        # The Cycle 6 function must not exist any more, and must not
        # be called anywhere outside the module docstring (which
        # legitimately names it once, as removed).
        self.assertFalse(hasattr(vp, "test_axioms_within_allowed"))
        src = Path(vp.__file__).read_text()
        doc_end = src.index('"""', src.index('"""') + 3) + 3
        self.assertNotIn("test_axioms_within_allowed", src[doc_end:])


class TestStderrSorryScan(unittest.TestCase):
    """Cycle 8 (b): a sorry that only appears in stderr must be
    caught even when the Lean run did not complete."""

    def test_sorry_in_stderr_found(self):
        self.assertEqual(
            stderr_sorry_match("error: declaration uses 'sorry'\n"),
            "sorry")

    def test_sorry_ax_in_stderr_found(self):
        self.assertEqual(
            stderr_sorry_match("depends on sorryAx\n"), "sorryAx")

    def test_clean_stderr_is_none(self):
        self.assertIsNone(stderr_sorry_match("exit 0\n"))
        self.assertIsNone(stderr_sorry_match(""))
        self.assertIsNone(stderr_sorry_match(None))

    def test_run_captured_keeps_timeout_stderr(self):
        # A sorry printed to stderr before a timeout must survive
        # the timeout: run_captured returns the exception with its
        # stderr, where run() would have raised and lost it.
        proc, _dur, exc = run_captured(
            ["sh", "-c", "echo sorry >&2; sleep 5"], HERE, timeout=1)
        self.assertIsNone(proc)
        self.assertIsNotNone(exc)
        self.assertEqual(stderr_sorry_match(exc.stderr), "sorry")

    def test_run_captured_pass_returns_proc_no_exc(self):
        proc, _dur, exc = run_captured(["true"], HERE, timeout=5)
        self.assertIsNotNone(proc)
        self.assertIsNone(exc)
        self.assertEqual(proc.returncode, 0)


class TestMintDecision(unittest.TestCase):
    """Cycle 6 (B): the mint decision is asserted by code, not prose."""

    def test_fail_on_verified_proof_requires_mint(self):
        d = mint_decision("FAIL", "verification_failure", ["verified"])
        self.assertTrue(d["mint_required"])

    def test_error_never_requires_mint(self):
        d = mint_decision("ERROR", "infrastructure_error", ["verified"])
        self.assertFalse(d["mint_required"])

    def test_pass_never_requires_mint(self):
        d = mint_decision("PASS", "pass", ["verified"])
        self.assertFalse(d["mint_required"])

    def test_fail_with_nothing_verified_requires_no_mint(self):
        # Cycle 8 fix (Gemini Cycle 7): the old second branch
        # returned mint_required True here, contradicting the
        # docstring and the spec — no verified proof means no
        # status transition to mint.
        d = mint_decision("FAIL", "verification_failure", ["failed"])
        self.assertFalse(d["mint_required"])
        self.assertIn("no status transition", d["reason"])


class TestConsecutiveErrors(unittest.TestCase):
    def _write_run(self, d, name, result, sha, timeout=False):
        rec = {"result": result,
               "environment": {"verify_file_sha256": sha},
               "infra_failures": ["verifyclassics_exit_0"] if timeout else [],
               "checks": [{"name": "verifyclassics_exit_0", "ok": False,
                           "detail": "timeout after 900s"}] if timeout else []}
        (Path(d) / name).write_text(json.dumps(rec))

    def test_counts_trailing_errors_on_same_sha(self):
        with tempfile.TemporaryDirectory() as d:
            self._write_run(d, "run-1.json", "PASS", "aaa")
            self._write_run(d, "run-2.json", "ERROR", "aaa", timeout=True)
            self._write_run(d, "run-3.json", "ERROR", "aaa", timeout=True)
            self.assertEqual(consecutive_error_count(d, "aaa"), (2, 2))

    def test_pass_breaks_the_streak(self):
        with tempfile.TemporaryDirectory() as d:
            self._write_run(d, "run-1.json", "ERROR", "aaa", timeout=True)
            self._write_run(d, "run-2.json", "PASS", "aaa")
            self.assertEqual(consecutive_error_count(d, "aaa"), (0, 0))

    def test_different_sha_breaks_the_streak(self):
        with tempfile.TemporaryDirectory() as d:
            self._write_run(d, "run-1.json", "ERROR", "bbb", timeout=True)
            self._write_run(d, "run-2.json", "ERROR", "aaa", timeout=True)
            self.assertEqual(consecutive_error_count(d, "aaa"), (1, 1))

    def test_mixed_streak_timeouts_reset_on_non_timeout_error(self):
        # Cycle 8 (b): [timeout, oom, timeout, timeout] (oldest to
        # newest) has trailing timeouts 2, not 3 — the oom ERROR
        # breaks the timeout run even though the ERROR streak is 4.
        with tempfile.TemporaryDirectory() as d:
            self._write_run(d, "run-1.json", "ERROR", "aaa", timeout=True)
            self._write_run(d, "run-2.json", "ERROR", "aaa", timeout=False)
            self._write_run(d, "run-3.json", "ERROR", "aaa", timeout=True)
            self._write_run(d, "run-4.json", "ERROR", "aaa", timeout=True)
            self.assertEqual(consecutive_error_count(d, "aaa"), (4, 2))

    def test_non_timeout_errors_count_toward_error_streak(self):
        # Three consecutive non-timeout ERRORs count as 3 errors
        # with 0 timeouts — the Cycle 8 escalation trigger.
        with tempfile.TemporaryDirectory() as d:
            for i in (1, 2, 3):
                self._write_run(d, f"run-{i}.json", "ERROR", "aaa",
                                timeout=False)
            self.assertEqual(consecutive_error_count(d, "aaa"), (3, 0))


class TestRealSubprocessClassification(unittest.TestCase):
    """Cycle 6 (B): classification proved with real subprocesses,
    not just mocked result strings."""

    def test_sleep_with_short_timeout_raises(self):
        with self.assertRaises(subprocess.TimeoutExpired):
            vp.run(["sleep", "5"], HERE, timeout=1)

    def test_nonexistent_binary_raises_file_not_found(self):
        with self.assertRaises(FileNotFoundError):
            vp.run(["mathnet-no-such-binary-xyz"], HERE, timeout=5)

    def test_sigkill_gives_negative_return_code(self):
        proc, _dur = vp.run(["sh", "-c", "kill -9 $$"], HERE, timeout=5)
        self.assertEqual(proc.returncode, -9)
        self.assertEqual(classify_subprocess_exit(proc.returncode),
                         "infra")

    def test_true_exit_0_is_pass(self):
        proc, _dur = vp.run(["true"], HERE, timeout=5)
        self.assertEqual(classify_subprocess_exit(proc.returncode), "pass")

    def test_false_exit_1_is_genuine(self):
        proc, _dur = vp.run(["false"], HERE, timeout=5)
        self.assertEqual(classify_subprocess_exit(proc.returncode),
                         "genuine")


class TestAtomicWriteAndNoMint(unittest.TestCase):
    """Cycle 6 (B): latest.json is written atomically, and the
    no-mint / no-status-change invariant is asserted by a test."""

    def test_write_record_is_atomic_and_valid(self):
        with tempfile.TemporaryDirectory() as d:
            old_runs = vp.RUNS_DIR
            vp.RUNS_DIR = Path(d)
            try:
                record = {"pipeline": "test", "result": "PASS",
                          "result_kind": "pass", "environment": {}}
                out, sha = write_record(record)
                self.assertTrue(out.is_file())
                latest = json.loads((Path(d) / "latest.json").read_text())
                self.assertEqual(latest["result"], "PASS")
                self.assertEqual(latest["run_file"], out.name)
                self.assertEqual(
                    hashlib.sha256(out.read_bytes()).hexdigest(), sha)
                # No temp files left behind.
                self.assertEqual([p.name for p in Path(d).glob(".*.tmp-*")],
                                 [])
            finally:
                vp.RUNS_DIR = old_runs

    def test_write_record_does_not_touch_the_model(self):
        model = HERE.parent / "model" / "mathnet-model-v1.json"
        before = hashlib.sha256(model.read_bytes()).hexdigest()
        with tempfile.TemporaryDirectory() as d:
            old_runs = vp.RUNS_DIR
            vp.RUNS_DIR = Path(d)
            try:
                write_record({"pipeline": "test", "result": "ERROR",
                              "result_kind": "infrastructure_error",
                              "environment": {},
                              "mint_decision": mint_decision(
                                  "ERROR", "infrastructure_error",
                                  ["verified"])})
                latest = json.loads((Path(d) / "latest.json").read_text())
            finally:
                vp.RUNS_DIR = old_runs
        after = hashlib.sha256(model.read_bytes()).hexdigest()
        self.assertEqual(before, after)
        # An ERROR record carries no mint and no status change.
        self.assertFalse(latest["mint_decision"]["mint_required"])
        self.assertNotIn("verification_status", latest)


if __name__ == "__main__":
    unittest.main(verbosity=2)
```
## PART 10 — Lean verification file (VerifyClassics.lean) — CHANGED, in full
Fermat example + import Mathlib.FieldTheory.Finite.Basic + #print axioms ZMod.pow_card_sub_one_eq_one; header eight theorems. New SHA faa1d8386c586427c9b9666b87f60744d43327e5fc4e3804783da64d676f0605.
- SHA-256: `faa1d8386c586427c9b9666b87f60744d43327e5fc4e3804783da64d676f0605`
- Size: 8337 bytes.
## PART 10 (continued) — lean-test/leantest/Leantest/VerifyClassics.lean in full

```lean
-- MATHNET Dimension 3 (strong path): Lean verification of eight classical theorems
-- Project: leantest, Mathlib v4.36.0 (rev fc4f59e577feb1a4956671bc04ac18aaaf8cd842)
-- Each `example` below is proved by `exact` applied to the exact Mathlib
-- declaration named in the comment, so the Lean kernel must resolve and
-- type-check that declaration for the file to compile.
-- Boundary (recorded 5 Dec 2026, Gemini cross-check): this run type-checks
-- locally against the Mathlib v4.36.0 pre-built .olean cache (exit 0). It
-- does NOT recompile Mathlib proofs from source. Axiom cleanliness is
-- checked below with `#print axioms` (expected: only the standard axioms
-- propext, Classical.choice, Quot.sound).

-- Narrow imports: only the modules that declare the theorems used
-- (plus their transitive dependencies). `import Mathlib` was tried first
-- but loading the whole library's oleans on this VM was too slow
-- (>14 min, still loading); the verification below is identical in
-- strength — the kernel still checks each `example` against the exact
-- Mathlib declaration named in its comment.
import Mathlib.Data.Nat.PrimeFin
import Mathlib.Data.Nat.Prime.Defs
import Mathlib.Data.Nat.Factors
import Mathlib.Data.Int.GCD
import Mathlib.FieldTheory.Finite.Basic
import Mathlib.NumberTheory.Real.Irrational
import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Geometry.Euclidean.Angle.Unoriented.RightAngle

open Finset

/-- 1. Infinitely many primes.
    Mathlib declaration: `Nat.infinite_setOfPred_prime`
    Source: Mathlib/Data/Nat/PrimeFin.lean, line 27 (verified 5 Dec 2026
    against rev fc4f59e; `Nat.infinite_setOf_prime` is a deprecated alias
    of it, line 30, since 2026-07-09.) -/
example : { p : ℕ | Nat.Prime p }.Infinite := Nat.infinite_setOfPred_prime

/-- 2. Irrationality of √2.
    Mathlib declaration: `irrational_sqrt_two`
    Source: Mathlib/NumberTheory/Real/Irrational.lean, line 139 (verified
    5 Dec 2026 against rev fc4f59e). -/
example : Irrational (Real.sqrt 2) := irrational_sqrt_two

/-- 3. Gauss sum, 1 + 2 + ... + n = n * (n + 1) / 2, direct form.
    Mathlib declaration: `Finset.sum_range_id`
    Source: Mathlib/Algebra/BigOperators/Intervals.lean, line 185 (verified
    5 Dec 2026 against rev fc4f59e). Applied at (n + 1) this is exactly
    ∑ i ∈ range (n+1), i = (n+1) * n / 2.
    (The doubled form `Finset.sum_range_id_mul_two`, same file line 175,
    states (∑ i ∈ range n, i) * 2 = n * (n - 1); it is NOT the /2 form.) -/
example (n : ℕ) : (∑ i ∈ Finset.range (n + 1), i) = (n + 1) * n / 2 :=
  Finset.sum_range_id (n + 1)

/-- 4a. Pythagoras, geometric iff form: for three points in a real
    Euclidean affine space, the squared distance from p₁ to p₃ equals the
    sum of the squared distances p₁–p₂ and p₃–p₂ exactly when the angle
    at p₂ is a right angle (π/2).
    Mathlib declaration:
    `EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two`
    Source: Mathlib/Geometry/Euclidean/Angle/Unoriented/RightAngle.lean,
    line 326 (verified 5 Dec 2026 against rev fc4f59e). -/
example {V P : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    [MetricSpace P] [NormedAddTorsor V P] (p₁ p₂ p₃ : P) :
    dist p₁ p₃ * dist p₁ p₃ = dist p₁ p₂ * dist p₁ p₂ + dist p₃ p₂ * dist p₃ p₂ ↔
      EuclideanGeometry.angle p₁ p₂ p₃ = Real.pi / 2 :=
  EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two p₁ p₂ p₃

/-- 4b. Pythagoras, vector inner-product form (one-way): for orthogonal
    vectors x y, ‖x + y‖² = ‖x‖² + ‖y‖².
    Mathlib declaration: `norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero`
    Source: Mathlib/Analysis/InnerProductSpace/Basic.lean, line 579
    (verified 5 Dec 2026 against rev fc4f59e; doc comment in Mathlib:
    "Pythagorean theorem, vector inner product form.")
    (Note: Mathlib states the hypothesis with the scoped notation `⟪x, y⟫`;
    that notation is scoped to Real/Complex inner-product spaces, so the
    hypothesis is written here as `inner 𝕜 x y = 0`, the same term.) -/
example {𝕜 E : Type*} [RCLike 𝕜] [SeminormedAddCommGroup E] [InnerProductSpace 𝕜 E]
    (x y : E) (h : inner 𝕜 x y = 0) :
    ‖x + y‖ * ‖x + y‖ = ‖x‖ * ‖x‖ + ‖y‖ * ‖y‖ :=
  norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero x y h

/-- 5. Fundamental theorem of arithmetic (unique prime factorisation):
    any list of primes multiplying to n is a permutation of n's own
    prime-factor list — so every whole number factors into primes in
    exactly one way, up to order.
    Mathlib declaration: `Nat.primeFactorsList_unique`
    Source: Mathlib/Data/Nat/Factors.lean, line 168 (verified
    6 Dec 2026 against rev fc4f59e; the doc comment above it reads
    "**Fundamental theorem of arithmetic**").
    (The statement is written with `List.Perm` spelled out: `~` is
    the same relation, but the explicit form leaves no notation
    to resolve.) -/
example {n : ℕ} {l : List ℕ} (h₁ : List.prod l = n)
    (h₂ : ∀ p ∈ l, Nat.Prime p) :
    List.Perm l (Nat.primeFactorsList n) :=
  Nat.primeFactorsList_unique h₁ h₂

/-- 6. Euclid's lemma (Elements VII.30): if a prime divides a product,
    it divides one of the factors — the key step in the uniqueness
    proof of the fundamental theorem of arithmetic.
    Mathlib declaration: `Nat.Prime.dvd_mul`
    Source: Mathlib/Data/Nat/Prime/Defs.lean, line 424 (verified
    6 Dec 2026 against rev fc4f59e; no doc comment directly above it —
    the theorem follows `Prime.coprime_iff_not_dvd` with a blank line).
    (The declaration is an iff; `.1` is the forward direction — the
    lemma as Euclid states it.) -/
example {p m n : ℕ} (pp : Nat.Prime p) (h : p ∣ m * n) :
    p ∣ m ∨ p ∣ n :=
  (Nat.Prime.dvd_mul pp).1 h

/-- 7. Bézout's identity: for any two integers, their greatest common
    divisor is an integer combination of them — there are integers x
    and y with a*x + b*y = gcd(a, b). The key step in the Bézout
    proof of Euclid's lemma (if p does not divide a, then gcd(p,a)=1,
    so Bézout gives xp + ya = 1, and multiplying by b shows p divides
    b); also the classical route to solving linear Diophantine
    equations.
    Mathlib declaration: `Int.gcd_eq_gcd_ab`
    Source: Mathlib/Data/Int/GCD.lean, line 172 (verified
    6 Dec 2026 against rev fc4f59e; the doc comment above it reads
    "**Bézout's lemma**"). The declaration is stated for all integers
    (∀ x y : ℤ); the Nat form is `Nat.gcd_eq_gcd_ab`, same file
    line 124. -/
example (x y : ℤ) : (Int.gcd x y : ℤ) = x * Int.gcdA x y + y * Int.gcdB x y :=
  Int.gcd_eq_gcd_ab x y

/-- 8. Fermat's little theorem: for a prime p and a nonzero a : ZMod p,
    a^(p - 1) = 1 — the residues 1..p-1 permuted by multiplication by a,
    so their product is (p-1)! on both sides and cancelling (p-1)!
    (coprime to p) leaves a^(p-1) = 1. The key step is that the
    residues are distinct mod p, which uses Euclid's lemma
    (MN-THM-000006): p ∣ a(x−y) with p ∤ a forces p ∣ (x−y).
    Mathlib declaration: `ZMod.pow_card_sub_one_eq_one`
    Source: Mathlib/FieldTheory/Finite/Basic.lean, line 579 (verified
    6 Dec 2026 against rev fc4f59e; the doc comment above it reads
    "**Fermat's Little Theorem**"). The companion `ZMod.pow_card`,
    same file line 556, is the corollary form x^p = x ("A variation
    on Fermat's little theorem") — NOT the declaration used; and
    `FiniteField.pow_card_sub_one_eq_one`, same file line 218, is the
    general finite-field version, not the ZMod statement. -/
example (p : ℕ) [Fact p.Prime] (a : ZMod p) (ha : a ≠ 0) : a ^ (p - 1) = 1 :=
  ZMod.pow_card_sub_one_eq_one ha

-- Axiom cleanliness audit (each must report only standard axioms, no sorryAx).
#print axioms Nat.infinite_setOfPred_prime
#print axioms irrational_sqrt_two
#print axioms Finset.sum_range_id
#print axioms EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two
#print axioms norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero
#print axioms Nat.primeFactorsList_unique
#print axioms Nat.Prime.dvd_mul
#print axioms Int.gcd_eq_gcd_ab
#print axioms ZMod.pow_card_sub_one_eq_one
```
## PART 11 — Pipeline run record (run-20261206T021246938187Z.json) — CHANGED, in full
NEW — pipeline PASS, 26 checks, 0 failures; VerifyClassics exit 0 in 104.2s; ZMod.pow_card_sub_one_eq_one axioms [propext, Classical.choice, Quot.sound].
- SHA-256: `12753283bbd7fbb1c5fa36596225662a19b9f5d372495c0e7f92ec5bbb970bce`
- Size: 9741 bytes.
## PART 11 (continued) — lean-test/runs/run-20261206T021246938187Z.json in full

```json
{
  "pipeline": "MATHNET Cycle 16 \u2014 automated Lean verification (Step 2, v6)",
  "run_started_utc": "2026-12-06T02:11:00.516544+00:00",
  "run_finished_utc": "2026-12-06T02:12:46.938060+00:00",
  "result": "PASS",
  "result_kind": "pass",
  "consecutive_errors": 0,
  "consecutive_timeouts": 0,
  "escalation": null,
  "mint_decision": {
    "mint_required": false,
    "reason": "result PASS (pass) is not a status-changing verification failure; no mint."
  },
  "boundary": "Type-checked locally against Mathlib v4.36.0 (fc4f59e) pre-built .olean cache with exit 0 and standard axiom closure (propext, Classical.choice, Quot.sound); upstream proofs not recompiled from source.",
  "environment": {
    "lean_toolchain": "leanprover/lean4:v4.36.0",
    "pinned_lean_toolchain": "4.36.0",
    "mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
    "pinned_mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
    "verify_file": "lean-test/leantest/Leantest/VerifyClassics.lean",
    "verify_file_sha256": "faa1d8386c586427c9b9666b87f60744d43327e5fc4e3804783da64d676f0605",
    "pinned_sha256": "faa1d8386c586427c9b9666b87f60744d43327e5fc4e3804783da64d676f0605",
    "test_file": "lean-test/Test.lean",
    "test_file_sha256": "6aba60dad63505614c2eb0abfdb2f24d1fb4f2edda94a11206a6536cb3c71e9a",
    "pinned_test_file_sha256": "6aba60dad63505614c2eb0abfdb2f24d1fb4f2edda94a11206a6536cb3c71e9a"
  },
  "verifyclassics": {
    "exit_code": 0,
    "duration_seconds": 104.2,
    "axioms": {
      "Nat.infinite_setOfPred_prime": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "irrational_sqrt_two": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "Finset.sum_range_id": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "Nat.primeFactorsList_unique": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "Nat.Prime.dvd_mul": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "Int.gcd_eq_gcd_ab": [
        "propext",
        "Quot.sound"
      ],
      "ZMod.pow_card_sub_one_eq_one": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ]
    },
    "stdout": "'Nat.infinite_setOfPred_prime' depends on axioms: [propext, Classical.choice, Quot.sound]\n'irrational_sqrt_two' depends on axioms: [propext, Classical.choice, Quot.sound]\n'Finset.sum_range_id' depends on axioms: [propext, Classical.choice, Quot.sound]\n'EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two' depends on axioms: [propext,\n Classical.choice,\n Quot.sound]\n'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero' depends on axioms: [propext, Classical.choice, Quot.sound]\n'Nat.primeFactorsList_unique' depends on axioms: [propext, Classical.choice, Quot.sound]\n'Nat.Prime.dvd_mul' depends on axioms: [propext, Classical.choice, Quot.sound]\n'Int.gcd_eq_gcd_ab' depends on axioms: [propext, Quot.sound]\n'ZMod.pow_card_sub_one_eq_one' depends on axioms: [propext, Classical.choice, Quot.sound]\n",
    "stderr": ""
  },
  "test_lean": {
    "exit_code": 0,
    "duration_seconds": 1.1,
    "stdout": "two_plus_two : 2 + 2 = 4\nthree_dvd_twelve : 3 \u2223 12\n",
    "stderr": "",
    "axioms_probe_exit_code": 0,
    "axioms": {
      "three_dvd_twelve": [
        "propext"
      ],
      "two_plus_two": [],
      "add_comm_example": [],
      "sum_first_three": []
    },
    "axiom_reasons": {
      "two_plus_two": "rfl on a closed Nat equality \u2014 no axioms.",
      "three_dvd_twelve": "`by decide` on 3 \u2223 12: propext enters via Nat's Decidable instance for (\u2223) (decidable_of_iff), not via of_decide_eq_true (probe-verified axiom-free, Cycle 4).",
      "add_comm_example": "Nat.add_comm is a core-Lean theorem \u2014 no axioms.",
      "sum_first_three": "rfl on a closed Nat equality \u2014 no axioms."
    },
    "axiom_reasons_note": "Documentation only \u2014 the enforced gate is the per-declaration upper bound axiom_max_bounds (Cycle 8); a reason string is never evidence by itself.",
    "axiom_max_bounds": {
      "two_plus_two": [],
      "three_dvd_twelve": [
        "propext"
      ],
      "add_comm_example": [],
      "sum_first_three": []
    },
    "axioms_probe_stdout": "two_plus_two : 2 + 2 = 4\nthree_dvd_twelve : 3 \u2223 12\n'two_plus_two' does not depend on any axioms\n'three_dvd_twelve' depends on axioms: [propext]\n'add_comm_example' does not depend on any axioms\n'sum_first_three' does not depend on any axioms\n",
    "axioms_probe_stderr": ""
  },
  "checks": [
    {
      "name": "verify_file_path_resolves",
      "ok": true,
      "detail": "'lean-test/leantest/Leantest/VerifyClassics.lean' (repo-relative)"
    },
    {
      "name": "test_file_path_resolves",
      "ok": true,
      "detail": "'lean-test/Test.lean' (repo-relative)"
    },
    {
      "name": "formal_proofs_carry_lean_declarations",
      "ok": true,
      "detail": "mathlib_declaration values: ['Nat.infinite_setOfPred_prime', 'irrational_sqrt_two', 'Finset.sum_range_id', 'EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two', 'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero', 'Nat.primeFactorsList_unique', 'Nat.Prime.dvd_mul', 'Int.gcd_eq_gcd_ab', 'ZMod.pow_card_sub_one_eq_one']"
    },
    {
      "name": "verify_file_sha256_matches_model",
      "ok": true,
      "detail": "faa1d8386c58\u2026 vs pinned faa1d8386c58\u2026"
    },
    {
      "name": "lean_toolchain_matches_model",
      "ok": true,
      "detail": "'leanprover/lean4:v4.36.0' vs pinned 'leanprover/lean4:v4.36.0'"
    },
    {
      "name": "mathlib_rev_matches_model",
      "ok": true,
      "detail": "fc4f59e577fe\u2026 vs pinned fc4f59e577fe\u2026"
    },
    {
      "name": "test_file_sha256_matches_model",
      "ok": true,
      "detail": "6aba60dad635\u2026 vs pinned 6aba60dad635\u2026"
    },
    {
      "name": "olean_cache_present",
      "ok": true,
      "detail": "2 expected .olean files present"
    },
    {
      "name": "no_sorry_in_verify_file",
      "ok": true,
      "detail": "hits=[]"
    },
    {
      "name": "no_sorry_in_test_file",
      "ok": true,
      "detail": "hits=[]"
    },
    {
      "name": "verifyclassics_exit_0",
      "ok": true,
      "detail": "exit=0 duration=104.2s"
    },
    {
      "name": "axioms_parse",
      "ok": true,
      "detail": "parsed 9 declarations"
    },
    {
      "name": "axioms_every_declaration_has_explicit_max_bound",
      "ok": true,
      "detail": "9 declarations, all with explicit max bounds"
    },
    {
      "name": "axioms_Nat.infinite_setOfPred_prime_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['Classical.choice', 'Quot.sound', 'propext']"
    },
    {
      "name": "axioms_irrational_sqrt_two_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['Classical.choice', 'Quot.sound', 'propext']"
    },
    {
      "name": "axioms_Finset.sum_range_id_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['Classical.choice', 'Quot.sound', 'propext']"
    },
    {
      "name": "axioms_EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['Classical.choice', 'Quot.sound', 'propext']"
    },
    {
      "name": "axioms_norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['Classical.choice', 'Quot.sound', 'propext']"
    },
    {
      "name": "axioms_Nat.primeFactorsList_unique_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['Classical.choice', 'Quot.sound', 'propext']"
    },
    {
      "name": "axioms_Nat.Prime.dvd_mul_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['Classical.choice', 'Quot.sound', 'propext']"
    },
    {
      "name": "axioms_Int.gcd_eq_gcd_ab_within_max",
      "ok": true,
      "detail": "got=['propext', 'Quot.sound'] max=['Classical.choice', 'Quot.sound', 'propext']"
    },
    {
      "name": "axioms_ZMod.pow_card_sub_one_eq_one_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['Classical.choice', 'Quot.sound', 'propext']"
    },
    {
      "name": "axioms_all_expected_present",
      "ok": true,
      "detail": "found=9 expected=9"
    },
    {
      "name": "test_lean_exit_0",
      "ok": true,
      "detail": "exit=0 duration=1.1s"
    },
    {
      "name": "test_axioms_parse",
      "ok": true,
      "detail": "parsed 4 declarations"
    },
    {
      "name": "test_axioms_within_max",
      "ok": true,
      "detail": "axioms={'three_dvd_twelve': ['propext'], 'two_plus_two': [], 'add_comm_example': [], 'sum_first_three': []} violations={} max_bounds={'two_plus_two': [], 'three_dvd_twelve': ['propext'], 'add_comm_example': [], 'sum_first_three': []} (documented expectations, not a gate: {'two_plus_two': [], 'three_dvd_twelve': ['propext'], 'add_comm_example': [], 'sum_first_three': []})"
    }
  ],
  "failures": [],
  "infra_failures": [],
  "run_file": "run-20261206T021246938187Z.json"
}
```
## PART 13 — Backlog (backlog.md) — CHANGED, in full
MN-BL-07 Fermat's Little Theorem closed (Book VI similarity still open); MN-BL-09 Cycle 16 note (Fermat admitted, next candidate per the Cycle 9 list in the shared Doc); MN-BL-15 Cycle 16 note (test_model.py 313 PASS — 314 at build time, pre-upload dedup fix); new MN-BL-16 (T13f theorem→concept relationship validation, todo).
- SHA-256: `37c072087e98007df7d29047c2fed66f217b4024253313f7229c6b593bd36fe0`
- Size: 44194 bytes.
## PART 13 (continued) — backlog.md in full

````markdown
# MATHNET — Ranked Improvement Backlog (permanent)

Created Cycle 1, 5 Dec 2026. Ranked by mathematical value, reliability,
usefulness and implementation cost, per Directive v2.0 (authorised by
Jake 5 Dec 2026 ~9:11pm; supersedes the v1 Autonomous Evolution
Directive). Verification infrastructure outranks superficial expansion
and collection growth (Gemini Brief 002 challenge — pipeline/tests
before a 5th theorem).

Cycle 2 (5 Dec 2026): MN-BL-01 hardened (pipeline v2 + 23 unit tests —
the backlog's earlier "22" was a count error; `grep -c "def test_"`
= 23, counted on disk); MN-BL-11 added (independent-party
re-run, blocked — moved out of Rejected, Cycle 2 correction);
MN-BL-12 added (parser unit tests, done in Cycle 2); MN-BL-09
candidate list corrected (see below).

Cycle 4 (5 Dec 2026, first cycle under Directive v2.0): MN-BL-04 and
MN-BL-05 done (sources verified live, see below); pipeline v3 +
generated-HTML suite hardened per Gemini's Cycle 3 challenge;
MN-BL-13 added (CI / pre-commit wiring, future).

Cycle 6 (5 Dec 2026, Directive v2.0): Gemini Cycle 5 challenge
implemented — test-suite blind spots closed (T9–T13, MN-BL-15,
done); pipeline v4 (ERROR/FAIL hardening, atomic latest.json,
subset-only Test.lean gate, 55 unit tests); R9 error-state policy
with banner + fail-loud generator, prototype v9; MN-BL-05 re-marked
done (partial) with Appendix 27 split out as MN-BL-14 (blocked —
Heath Vol. 3 NOT ACCESSIBLE); check_committed_html.py added as the
MN-BL-13 precursor (CI itself still todo). Cycle 4's self-reports
were NOT certified by Gemini (files not in evidence in its chat) —
Cycle 6 ships a pasteable evidence pack (cycle-06-evidence-pack.md)
so Cycle 7 can certify from the actual files.

Cycle 14 (6 Dec 2026): Euclid's Lemma admitted as theorem #6
(MN-THM-000006, Wave 1 second, per Jake's Growth Directive) via the
full Admission Checklist; T13f prerequisites/dependents symmetry
check added to test_model.py (Gemini Cycle 14 verdict (b)); FTA data
fixes (VRF-000007 duration 13.3 → 18.1, THM-000005 dependents [] →
[MN-THM-000002]); R8 POS regex fixed for hyphenated legacy ids
(`\w+` → `[\w-]+`); CI runs #9 and #12 observed GREEN, so MN-BL-13
is now done (workflow v14 refs pending the parent web-UI push).

Frozen spec: `02-technical-specification.md` — amended only as
recorded in its §0 scope-change log (Cycle 3: §§3.6/4.5 MN-VRF reserve
policy, Jake authorised ~8:43pm; Cycle 4: §§3.2.5/3.6/4.5 failure-vs-
infrastructure-error split, under the Directive as a correction to a
just-made amendment). No other spec rule is amended by any backlog
item. Proven, checkable world proofs only; every proof credited by
name or 'unknown' plainly; five evidence dimensions never conflated;
discovery order ≠ dependency order; alternative proofs preserved.
NQE 8.7 stays QUARANTINED (pulled by Jake 5 Dec ~5:10pm, SymPy-only,
awaiting human review) — 0 mentions in prototype HTML and
theorem/proof records; 1 exclusion notice in model.scope_note (which
names NQE 8.7 only to say it is EXCLUDED).

Baseline at backlog creation: build v7 live, 74,724 bytes,
SHA-256 `69b97e71a51bb2ad64db25753668a2843848e8cd54afa282919a250abc8c0a10`;
model v1 valid (`test_model.py` ALL TESTS PASS, T1–T8); private repo
`JRiley90/mathnet` head `3df75fc3` (v7 confirmation, 5 Dec 2026 7:12pm);
VerifyClassics.lean SHA-256
`ad407d7b1531ed2e4e88b365fbf8bd045268c0411b3363822bcaeaa8ae1c8bbf`,
axioms [propext, Classical.choice, Quot.sound] only, no sorryAx.

Status values: `todo` / `in_progress` / `done` / `blocked` / `deferred` /
`rejected`. (These are backlog-item statuses, distinct from Directive
v2.0's mathematical acceptance statuses — UNREVIEWED / SOURCE
IDENTIFIED / FORMALISATION IN PROGRESS / VERIFICATION FAILED /
VERIFICATION BLOCKED / VERIFIED / INDEPENDENTLY REPRODUCED /
SUPERSEDED / WITHDRAWN — which describe collection records, and from
its evidence labels — VERIFIED / EXACTLY VERIFIED / DERIVED /
REPORTED / PROPOSED / BLOCKED / NOT ACCESSIBLE / FAILED — which
describe how strongly each claim in a cycle log is evidenced. Cycle
logs use the v2.0 labels; nothing in this backlog certifies itself.)

---

## MN-BL-01 — Automated Lean verification pipeline (Gemini Brief 002, Step 2)
- **Status:** done (Cycle 1, 5 Dec 2026 ~8:14pm UTC — see `cycle-01-log.md`)
- **Outcome:** `lean-test/verify_pipeline.py` built; run 2 PASS, 11/11
  checks (VerifyClassics exit 0, 8.2s; all five axioms exactly
  [propext, Classical.choice, Quot.sound]; Test.lean exit 0). Run 1
  FAIL kept on record (axiom parser bug, fixed). Run records in
  `lean-test/runs/`.
- **Cycle 2 update (5 Dec 2026):** pipeline hardened to v2 per
  Gemini's Cycle 1 challenge — pure `parse_axioms()` (duplicates,
  zero-axiom form, order-independent allowed-set check, forbidden
  axioms), `strip_comments()` handling nested block comments and
  strings, toolchain/Mathlib/Test.lean SHAs pinned against the model,
  boundary derived from the model, Test.lean axiom probe, FAIL
  records on startup errors, microsecond run filenames,
  `lean-test/runs/latest.json` pointer. 23 unit tests in
  `lean-test/test_verify_pipeline.py`, all passing (the "22" in the
  first Cycle 2 note was a count error). MN-VRF policy
  resolved: routine re-runs log standalone records + latest.json;
  MN-VRF minting reserved for material events (see cycle-02-log §6 —
  RESOLVED Cycle 3, 5 Dec 2026 ~8:45pm: spec §§3.6/4.5 amended in
  place, §0 scope-change entry added, Jake authorised via "do what
  you suggest best").
- **Cycle 6 update (5 Dec 2026, Directive v2.0):**
  pipeline v4 per Gemini's Cycle 5 challenge — negative return
  codes and 137/143 are infrastructure ERROR, not FAIL; missing
  `.olean` cache detected upfront (ERROR, Lean runs skipped);
  FAIL keeps precedence over ERROR for sorry/sorryAx and SHA
  mismatch (unit-tested); axiom parsing skipped, not failed, when
  a Lean run does not complete; latest.json written atomically
  (tmp + os.replace); consecutive ERRORs counted, >=3 consecutive
  timeouts on the same pinned SHA escalates as a logged BLOCKER;
  mint_decision computed in code (only a genuine FAIL on a
  currently-verified proof requires a mint — the pipeline still
  never mints and never edits the model; the operator mint remains
  an open control gap, recorded in cycle-06-log.md); Test.lean
  axiom gate is subset-only (exact-match check REMOVED). 55 unit
  tests, all passing (29 in Cycle 4 + 26 new Cycle 6, incl. real-
  subprocess timeout / missing-binary / SIGKILL tests and the
  atomic-write + no-model-touch invariant test). Full pipeline
  re-run PASS, 20 checks, run-20261205T214403561977Z.json.
- **Cycle 4 update (5 Dec 2026, first cycle under Directive v2.0):**
  pipeline v3 per Gemini's Cycle 3 challenge — failure vs
  infrastructure error split (genuine failure: result FAIL, mints
  MN-VRF on status transition; transient infra error: result ERROR,
  no status change, no mint; pure `classify_result()` with 6 unit
  tests); Test.lean axiom comment corrected ([propext] on
  three_dvd_twelve comes from Nat's Decidable instance for (∣),
  NOT of_decide_eq_true — probe-verified; per-declaration reasons
  recorded; subset gate added alongside the exact-match check);
  model environment pins both Lean files by repo-relative path
  (verify_file + test_file) and the pipeline verifies both paths
  resolve. 29 unit tests, all passing.
- **Problem:** Dimension 3 ("Formally Verified") rests on hand-run Lean
  commands recorded in prose (`03-lean-test.md` §6). Nothing re-runs the
  check automatically, so a stale or overstated claim can sit unnoticed
  (audit §18.2/§18.3 already caught exactly this: stale callout, verdict
  overstating a cached-.olean run).
- **Proposed improvement:** a script (`lean-test/verify_pipeline.py`)
  that re-runs `lake env lean Leantest/VerifyClassics.lean` + the core
  `lean Test.lean` smoke test, checks the file SHA against the model,
  checks for `sorry`, parses the five `#print axioms` lines (must be
  exactly [propext, Classical.choice, Quot.sound]), and writes a
  timestamped run record JSON to `lean-test/runs/`. Exit 0 only on full
  pass. Boundary stated verbatim in every record: type-checked locally
  against Mathlib v4.36.0 pre-built .olean cache; upstream proofs not
  recompiled from source.
- **Expected benefit:** "Formally Verified" becomes re-checkable by one
  command; regressions (file drift, axiom change, Lean failure) fail
  loudly instead of silently.
- **Evidence:** audit §§17.5, 18.1–18.3; model `environment.verify_file_sha256`.
- **Effort:** low–medium (one script + one run). **Risk:** low — read-only
  except its own run log; no model/prototype change. **Dependencies:**
  Lean toolchain at `~/.elan/bin` (not on PATH by default), pre-built
  `.lake` cache present.
- **Test procedure:** run the script; require exit 0, all checks PASS,
  run-record JSON written with matching SHAs and axiom lists; re-run
  `test_model.py` (still ALL PASS).

## MN-BL-02 — Automated generated-HTML code/data test suite (Gemini Brief 002, Step 3a)
- **Status:** done (Cycle 3, 5 Dec 2026 — see `cycle-03-log.md`)
- **Outcome:** `model/test_prototype.py` built (stdlib only); 13
  checks (R0–R8b) ALL PASS on v7; deliberate-break tests confirm
  it fails cleanly — MN id deleted in a temp copy fails R1 + R4,
  wrapping rule removed fails R6, both exit 1 (a first-version
  `KeyError` crash in R4 on an unknown mnId was caught by the
  break test and fixed). Wired into `build_prototype.py` (step
  13): the generator runs the suite on its output and exits
  non-zero on failure; a full generator re-run produced a
  byte-identical v7 (SHA-256 `69b97e71…c8c0a10`), so no v8.
- **Cycle 6 update (5 Dec 2026, Directive v2.0):**
  R9 hardened per Gemini's Cycle 5 challenge — footer latest-run
  line must match latest.json EXACTLY (result + run file +
  run_finished_utc + verify_file_sha256 prefix); banner presence
  must match the result (present iff FAIL/ERROR); missing /
  malformed / SHA-mismatched latest.json FAILS R9, and the
  generator FAILS LOUDLY and ships nothing in that case (exit 1,
  proven by break test). ERROR-latest break test proven: banner
  rendered, footer count qualified, R9 PASS. Prototype v9
  (75,126 bytes, SHA-256 d47f6ad570fa3d1971903be82e7f0e3ea76c26e6ebf7226353fcf6c882d82bfd),
  R0–R9 ALL PASS. Standalone committed-HTML freshness check
  added (`model/check_committed_html.py`, pre-commit/CI-ready;
  CI itself is still MN-BL-13, not claimed done). Live artifact
  is still v7 — v7 has no latest-run line and is pre-latest-
  run-line; v8/v9 are generated on disk only, NOT deployed.
- **Cycle 4 update (5 Dec 2026, first cycle under Directive v2.0):**
  relabelled accurately — this is a generated-HTML **code/data**
  suite, NOT a rendered-page suite (it cannot see 390px layout or
  browser rendering; that is MN-BL-03, blocked). R8 fixed to
  actually parse POS and LEVELS visit arrays (the old substring
  check was a false-pass); R3 no longer hardcodes 8 edges (count
  derived from the model) and is guarded against short edges;
  R2 case-insensitive; R5/R6/R6b relabelled as code-presence
  checks; JSONDecodeError / missing-mnId / StopIteration crash
  paths now fail with a named check, never a traceback; step-13
  wiring writes to a temp file and only ships on PASS; new R9
  checks the footer surfaces the latest Lean re-run from
  `lean-test/runs/latest.json` (result + run file).
- **Problem:** No automated test suite exists for the rendered page
  (audit §20.6/§22.4). Model data is tested (`test_model.py` T1–T8);
  the HTML that users actually see is checked only by generator
  assertions and live click-throughs. A generator regression (e.g. the
  §20.3 lowercase-`field` filter bug, caught by hand) could ship.
- **Proposed improvement:** a Node/Python suite run against
  `generated-prototype-v*.html` asserting: exactly 4 theorems with
  MN- IDs, 0 "NQE"/"Theorem 8.7"/"Jensen" strings, 8 edges resolve,
  evidence tables have 5 rows per proof, back-nav + scroll-restore code
  present, wrapping CSS present (`.term pre`, `td.note`), footer model
  counts match the model. Wire it into the generator run.
- **Expected benefit:** catches data→page regressions before any
  artifact rebuild, without a browser.
- **Evidence:** §20.3 defects caught by hand; §21/§22 defects found
  only by live click-through. **Effort:** medium. **Risk:** low.
  **Dependencies:** MN-BL-01 (same "test before ship" discipline).
- **Test procedure:** suite exits 0 on v7; deliberately break one
  assertion (e.g. delete an MN id) and confirm it exits non-zero.

## MN-BL-03 — Exact 390px live verification of build v7
- **Status:** blocked — needs parent browser task (subagent cannot run a
  live browser; browser could not resize to 390px before, only 886px
  screenshots)
- **Problem:** The v7 fix (Lean `<pre>` wrapping) and the v6 fixes
  (scroll restoration Q3/Q2, evidence-cell wrap Q5) are verified in code
  and generated output only. No live 390px detail-page screenshot
  exists; audit §22.2 says a browser task must re-run the acceptance
  steps live on v7.
- **Proposed improvement:** parent browser task on the live v7 artifact:
  Lean Verification Centre at 390px (Test.lean block fully readable,
  `theorem three_dvd_twelve : 3 ∣ 12 := by decide` in full), Journey
  Level 3 → detail → Back lands at Level 3, Graph Back, Pythagoras
  detail at 390px. Screenshot at each step.
- **Expected benefit:** closes the last unverified claim about the
  shipped build; without it, "390px" must never be claimed.
- **Evidence:** audit §§19.2, 21.1, 22.1–22.2. **Effort:** low (one
  browser run). **Risk:** low. **Dependencies:** live v7 artifact link.
- **Test procedure:** the browser handoff itself is the evidence —
  screenshots + verbatim Q1–Q6 results.
- **Cycle 2 note:** Gemini suggested combining this live check with
  the MN-BL-02 rendered-page suite in one pass where possible
  (correct pair: MN-BL-02 + MN-BL-03 — not MN-BL-03 + MN-BL-06,
  which was an item-number error in Gemini's reply).

## MN-BL-04 — Strengthen the sum theorem's second source (thin, 2 parties)
- **Status:** done (Cycle 4, 5 Dec 2026 — see `cycle-04-log.md`)
- **Outcome:** MN-THM-000003 (sum 1..n) now has **4 parties** —
  UT Austin course text (MN-SRC-000009) + Mathlib (MN-SRC-000008)
  + Oscar Levin, Discrete Mathematics: An Open Introduction, 4th
  edition, §4.3 (MN-SRC-000013, **VERIFIED** — fetched live,
  reverse-and-add proof of T_n = n(n+1)/2 verified verbatim) +
  Strang & Herman, Calculus Volume 1 (OpenStax, 2016), §5.1
  (MN-SRC-000014, **VERIFIED** — fetched live, sum formula stated
  verbatim as a rule; statement only, not a proof). `test_model.py`
  T3 passes with sum at 4 parties; theorem revision_history v2.
  Evidence labels per Directive v2.0: Levin + OpenStax = VERIFIED;
  author/edition attributions = REPORTED (as cited in the Cycle 4
  brief, not shown on the fetched page excerpts).
- **Problem:** MN-THM-000003 (sum 1..n) passes the Two-Source Rule with
  only 2 independent parties — Mathlib (MN-SRC-000008, a repo link, not
  a publication) + UT Austin course text (MN-SRC-000009). It is the
  thinnest PROVED label in the collection (primes 5, √2 4, Pythagoras 3).
- **Proposed improvement:** find and cite a second established,
  independent source for the sum result (e.g. a recognised textbook /
  Euclid-adjacent source), verify its URL live, add it as a source
  record and to the theorem's `status_sources`, re-run `test_model.py`.
- **Expected benefit:** the weakest PROVED label becomes robust; a
  single source going dead no longer drops the theorem below the bar.
- **Evidence:** `test_model.py` T3 output (sum: 2 parties); model README
  "Known gaps". **Effort:** low–medium (research + verification).
  **Risk:** low — additive, sourced only; no invented citations.
  **Dependencies:** web research; no spec change.
- **Test procedure:** `test_model.py` T3 shows sum ≥3 parties; new
  source URL resolves live to the cited text.
- **Blocks MN-BL-09:** the 5th theorem must not be admitted while
  the collection's weakest PROVED label is still thin (Cycle 2).

## MN-BL-05 — Independently re-verify Gemini-sourced history claims
- **Status:** done (partial) — RE-MARKED Cycle 6, 5 Dec 2026 (see `cycle-06-log.md`). It was marked "done" in Cycle 4 while Appendix 27 remained secondary-source-only (Heath Vol. 3 NOT ACCESSIBLE). That was an overstatement: the I.47/I.48 and Aristotle I.23 parts are done and verified; the Appendix 27 part is NOT done and is now its own tracked item, MN-BL-14, with its blocker stated. MN-BL-05 returns to fully done only when MN-BL-14 is verified.
- **Cycle 4 status (superseded by the Cycle 6 re-mark above):** done (Cycle 4, 5 Dec 2026 — see `cycle-04-log.md`)
- **Outcome:** all three history claims re-verified live against
  recognised editions. Joyce I.47 + I.48 (MN-SRC-000002/000003)
  moved to the canonical aleph0.clarku.edu URLs and verified
  verbatim (**VERIFIED**); the Proclus nuance ("often called the
  Pythagorean theorem, called so by Proclus and others centuries
  after Pythagoras"; per Proclus the Elements proof is Euclid's
  own) and the Old Babylonian ca. 1900–1600 BCE note are recorded
  in MN-THM-000004's author note (revision v2). Aristotle
  Prior Analytics I.23 (Jenkinson translation, MN-SRC-000015)
  fetched live and verified verbatim (**VERIFIED** — diagonal
  incommensurate, odd numbers equal to evens if commensurate
  supposed); the witness-vs-author nuance is recorded
  (Aristotle is the earliest surviving textual witness, NOT the
  discoverer; c. 350 BCE is a scholarly estimate, not stated in
  the text). Book X Appendix 27 stays **REPORTED**
  (secondary-source-only): Sangalli 2009 / arXiv:2501.08708 report
  Heiberg's relegation, but Heath Vol. 3 was NOT read verbatim
  (**NOT ACCESSIBLE** — Internet Archive could not be browsed
  directly) and a live fetch of Joyce's Book X contents page could
  not confirm X.115 (**FAILED** — fetch inconclusive, not a
  refutation). Bekker numbers 41a23–30 were not displayed on the
  fetched Jenkinson page — not claimed as verified from that fetch.
  Evidence labels per Directive v2.0; audit §26 records the limits.
- **Problem:** The √2 credit (Aristotle, Prior Analytics I.23, c. 350 BCE;
  proof as a later interpolation in Elements Book X, Appendix 27) and
  the Pythagoras I.47+I.48 credit are Gemini-sourced and were NOT
  independently re-verified against a primary source (audit §18.6,
  model README). A wrong historical claim is a credibility risk.
- **Proposed improvement:** check each claim against a primary /
  recognised edition (Heath/Joyce Elements, Loeb Aristotle) and record
  the verification (or correct the record) in the model + audit.
- **Expected benefit:** removes the largest known unverified factual
  claim in the collection. **Effort:** medium. **Risk:** low.
  **Dependencies:** access to the cited editions (public web).
- **Test procedure:** cited passage found verbatim in the named edition;
  audit note updated with the check.
- **Blocks MN-BL-09:** the 5th theorem must not be admitted while
  the collection's largest unverified factual claim is still
  Gemini-sourced only (Cycle 2).

## MN-BL-06 — Per-source Mathlib doc URLs / DOI coverage
- **Status:** todo
- **Problem:** Mathlib is cited by file path + pinned rev + line
  (verified locally by grep), but public per-file mathlib4_docs URLs
  were not returned by search — open gap (model README). Generated v7
  contains 0 "doi" strings and 0 mathlib4_docs links; 12 sources, some
  with bare repo links.
- **Proposed improvement:** resolve and verify stable per-file
  documentation URLs for the six Mathlib declarations used, and add
  DOIs where a cited source actually has one; record any that cannot
  be resolved as an explicit gap, never invent one.
- **Expected benefit:** every Dimension-3 claim becomes click-checkable
  by a reader, not just grep-checkable on Jake's machine.
  **Effort:** low–medium. **Risk:** low. **Dependencies:** web search.
- **Test procedure:** each added URL returns the cited declaration/page
  live; `test_model.py` still passes.

## MN-BL-07 — Model the unmodelled dependencies (or flag them properly)
- **Status:** done (partial) — Cycle 13: unique factorisation CLOSED
  (FTA admitted as MN-THM-000005; the dependency is now the traced
  theorem→theorem edge MN-DEP-000011, sqrt2 -> fta). **Cycle 14:
  Euclid's lemma CLOSED** (admitted as MN-THM-000006; the dependency
  is now the traced theorem→theorem edge MN-DEP-000012, fta ->
  euclid-lemma; MN-PRF-000013's ancestry entry upgraded kind "text"
  -> "theorem" with theorem_id). Book VI similarity theory
  (MN-PRF-000012, Pythagoras) is STILL unmodelled — that half of
  this item remains open. Concept nodes are still not spec §3.1
  entities (frozen spec has no concept type).
  **Cycle 15 (6 Dec 2026): Bézout's Identity CLOSED** (admitted as
  MN-THM-000007; the Bézout route behind Euclid's lemma is now the
  traced theorem→theorem edge MN-DEP-000013, euclid-lemma ->
  bezout, relationship "proves_using" — the first non-depends_on
  theorem→theorem edge in the graph, and the reason T13f was
  strengthened in Cycle 15 to cover ALL valid §3.2.6 relationships
  instead of depends_on only). MN-PRF-000014's ancestry entry
  "Modern era — Bézout's identity proof" is now backed by a theorem
  record instead of a text note. Book VI similarity theory is still
  the only open half of this item.
  **Cycle 16 (6 Dec 2026): Fermat's Little Theorem CLOSED** (admitted
  as MN-THM-000008; the distinctness step in its permutation proof
  uses Euclid's lemma, now the traced theorem→theorem edge
  MN-DEP-000015, fermat -> euclid-lemma, relationship
  "proves_using"). Book VI similarity theory is still the only open
  half of this item.
- **Problem:** Two dependencies are flagged in the model but are NOT
  records: unique factorisation (used by MN-PRF-000006, √2) and Book VI
  similarity theory (used by MN-PRF-000012, Pythagoras). The ancestry
  timelines therefore have known holes. Concept nodes are also not spec
  §3.1 entities (frozen spec has no concept type).
- **Proposed improvement:** either add them as proper theorem records
  (only if they independently meet the admission bar, with sources) or
  make the gap explicit on the affected proof pages ("depends on unique
  factorisation — not yet a record in this collection"). Do NOT invent
  records or change the frozen spec to add a concept type.
- **Expected benefit:** ancestry timelines stop silently omitting known
  dependencies. **Effort:** medium. **Risk:** medium — adding records
  touches the model + generator + prototype; the flag-only variant is
  low risk and may be the right first step.
  **Dependencies:** MN-BL-04/05 (source discipline first).
- **Test procedure:** `test_model.py` passes; affected proof pages show
  the dependency or the explicit gap note — never neither.

## MN-BL-08 — Accessibility audit (Gemini Brief 002, Step 3b)
- **Status:** todo
- **Problem:** No accessibility check has been run. Generated v7 has 21
  `aria-` attributes and 0 `alt=` attributes (no images, so alt is
  N/A — but keyboard navigation, focus order, contrast and screen-reader
  labels for the SVG graph have never been checked).
- **Proposed improvement:** audit keyboard-only navigation (Explore →
  detail → Back), focus visibility, colour contrast of the
  black/charcoal theme, and SVG graph labelling; fix what fails, record
  what cannot be fixed at £0.
- **Expected benefit:** MATHNET usable by more readers; a "best app"
  claim cannot survive an inaccessible graph. **Effort:** medium.
  **Risk:** low. **Dependencies:** MN-BL-03 (browser run — combine
  with the 390px check where possible).
- **Test procedure:** keyboard-only pass through all views with no
  trapped focus; contrast ratios recorded; fixes re-tested.

## MN-BL-09 — Add a 5th theorem to the collection
- **Status:** done — Cycle 13: Fundamental Theorem of Arithmetic
  admitted as MN-THM-000005 (Wave 1, FTA first, per Jake's Growth
  Directive), via the full Admission Checklist: ≥2 independent source
  parties verified live (Gauss §16, Euclid VII.30 + IX.14, Mathlib),
  Mathlib declaration Nat.primeFactorsList_unique (Factors.lean:168)
  at the pinned rev, Lean pipeline PASS (23 checks), MN-VRF-000007
  minted. Honest limit, unchanged from the other four theorems:
  human_review_status is "unreviewed" — no human specialist has
  reviewed the admission; the bar met is established literature +
  Lean verification + two-source rule, per the Directive.
- **Cycle 14 update (6 Dec 2026):** Wave 1 continues — Euclid's
  Lemma admitted as theorem #6 (MN-THM-000006) via the same
  Checklist: 4 independent source parties verified live (Joyce
  VII.30, Perseus/Heath Vol. 2 p. 331, ProofWiki Bézout proof,
  Mathlib Nat.Prime.dvd_mul, Defs.lean:424, pinned rev fc4f59e),
  Lean pipeline PASS (24 checks), MN-VRF-000008 minted. Same honest
  limit: human_review_status "unreviewed".
- **Cycle 15 update (6 Dec 2026):** Wave 1 continues — Bézout's
  Identity admitted as theorem #7 (MN-THM-000007) via the same
  Checklist: 4 independent source parties verified live (ProofWiki
  Bézout's Identity, Southampton MATH1001 Theorem 3.16, Wikipedia
  Bézout's identity, Mathlib Int.gcd_eq_gcd_ab, GCD.lean:172,
  pinned rev fc4f59e), Lean pipeline PASS (25 checks),
  MN-VRF-000009 minted. Same honest limit: human_review_status
  "unreviewed". Next Wave 1 candidate per the Cycle 9 list:
  Fermat's Little Theorem (#4).
- **Cycle 16 update (6 Dec 2026):** Wave 1 continues — Fermat's
  Little Theorem admitted as theorem #8 (MN-THM-000008) via the same
  Checklist: 4 independent source parties verified live (ProofWiki
  Fermat's Little Theorem, Wikipedia Fermat's little theorem,
  Keith Conrad (UConn) Theorem 1.2, Mathlib
  ZMod.pow_card_sub_one_eq_one, FieldTheory/Finite/Basic.lean:579,
  pinned rev fc4f59e), Lean pipeline PASS (26 checks),
  MN-VRF-000010 minted. Same honest limit: human_review_status
  "unreviewed". Next Wave 1 candidate per the Cycle 9 list: see the
  shared Doc (Cycle 9 verdict's candidate list) — read it back
  before Cycle 17.
- **(Previous status, kept for the record:** deferred — Gemini Brief
  002 challenge: pipeline/tests first (MN-BL-01/02), then growth)
- **Problem:** 4 theorems is small next to ProofWiki's thousands; but
  small-and-fully-traceable is the stated advantage, and every new
  record must independently meet the admission bar (established
  literature + human review, two-source rule, Lean check where claimed).
- **Proposed improvement:** when MN-BL-01/02 are done, admit ONE new
  classical theorem through the full admission process.
  **PRIMARY candidate: Fundamental Theorem of Arithmetic** (unique
  prime factorisation). It is the primary candidate because it
  directly closes the unmodelled dependency flagged in MN-BL-07:
  unique factorisation is used by MN-PRF-000006 (√2) but is not a
  record in the collection; admitting it as MN-THM-000005 turns that
  flagged dependency into a traced one. (Cycle 2 correction: the
  earlier candidate "Euclid's proof of the infinitude of primes in
  a second form" is REMOVED — infinitude of primes is already
  MN-THM-000001 / Nat.infinite_setOfPred_prime; a second proof of
  it would be a new MN-PRF record, not a new MN-THM.)
- **Blockers update (Cycle 4):** MN-BL-04 and MN-BL-05 are now DONE,
  so the source-discipline blockers are cleared. The 5th theorem
  still needs **human review** before admission (Directive v2.0
  acceptance policy — Muse/Gemini cannot admit a theorem on their
  own say-so), and MN-BL-07's unmodelled-dependency question still
  stands. Do NOT treat MN-BL-04/05 completion as admission.
- **Expected benefit:** proves the ingestion pipeline works for a new
  record, not just the seed four. **Effort:** high. **Risk:** medium —
  the credibility trap (wrong statement, misattribution, overstated
  Lean claim) is highest here. **Dependencies:** MN-BL-01, MN-BL-02,
  human review. **Blockers:** MN-BL-04 (sum theorem thin source)
  and MN-BL-05 (Gemini-sourced history claims) — both must be done
  first (Cycle 2).
- **Test procedure:** `test_model.py` passes with 5 theorems;
  two-source rule holds for the new label; Lean run recorded if claimed.

## MN-BL-10 — Levels 4–6 learning pathways
- **Status:** todo — unblocked by MN-BL-09 in Cycle 13 (FTA admitted),
  not started. FTA is Level 3, so no Level 4–6 material exists yet.
- **Cycle 14 note (Gemini Cycle 14 verdict (c), Wave 2 gate —
  do NOT act now):** admitting a Level 4+ theorem (e.g.
  Intermediate Value Theorem) will INTENTIONALLY fail generator
  step 6 until Level 4+ pedagogical copy (name/lede/skills/
  scaffold) is added to the template — the LEVELS entries carry
  copy that is not in the model, so a genuinely new level needs a
  template edit, not a silent omission. Recorded here as a known
  Wave 2 gate; no Level 4+ copy is built in Cycle 14.
- **(Previous status, kept for the record:** blocked — no admitted
  Level 4–6 material exists yet)
- **Problem:** Pathways exist only for Levels 1–3 (MN-PTH-000001–
  000003). Levels 4–6 are in the frozen spec (§7) but have no content,
  and no pathway may point at unadmitted material.
- **Proposed improvement:** build Levels 4–6 only after collection
  growth (MN-BL-09) supplies admitted advanced material; until then,
  the prototype must not imply they exist.
- **Expected benefit:** completes the learning system as specified.
  **Effort:** high. **Risk:** low (blocked, not attempted).
  **Dependencies:** MN-BL-09.
- **Test procedure:** each pathway step is an admitted theorem; every
  prerequisite appears earlier in the pathway (spec §7 rule, tested).

## MN-BL-11 — Independent-party Lean re-run
- **Status:** blocked — needs a genuinely independent party (not just
  a re-run on this machine); moved out of Rejected in Cycle 2
  (it was never rejected on merit — it was blocked on who can run it)
- **Problem:** Every Lean run so far was run by Muse on this machine.
  MN-BL-01 re-runs Test.lean as part of its pipeline, and the
  `.git` hooks blocker no longer applies (Cycle 1 re-check: only
  `*.sample` files in `lean-test/leantest/.git/hooks/`; global
  `core.hooksPath` unset; all 9 `.lake/packages/*/.git/hooks/`
  hold 0 non-sample hooks — verified Cycle 2), but that is still
  Muse re-running its own work, not independent verification.
- **Proposed improvement:** a second party (Gemini on its own
  machine, or a human) re-runs `lake env lean
  Leantest/VerifyClassics.lean` + `lean Test.lean` from the pinned
  environment and confirms exit 0 + the same five axiom lists.
- **Expected benefit:** closes the last "AI agreeing with AI is not
  independent verification" gap (directive §4 / Phase E).
  **Effort:** low (one run elsewhere). **Risk:** low.
  **Dependencies:** MN-BL-01 (pipeline defines the exact commands).
- **Test procedure:** the independent party's run log (exit codes,
  axiom lists, SHAs) matches the Cycle 1/2 records.

## MN-BL-12 — Parser unit tests for the Lean pipeline
- **Status:** done (Cycle 2, 5 Dec 2026 — Gemini noted their absence
  in the Cycle 1 challenge)
- **Outcome:** `lean-test/test_verify_pipeline.py`, 23 tests in
  Cycle 2, all passing (the "22" in earlier notes was a count
  error — counted on disk, 23): wrapped output, reordered/empty
  axiom lists, sorryAx, custom axioms, Lean.ofReduceBool /
  Lean.trustCompiler, duplicates (both forms), extra/missing
  declarations, stderr sorry/error, block-comment and string
  handling, boundary derivation, run-filename uniqueness.
- **Cycle 4 update:** 6 more tests for `classify_result()`
  (failure-vs-infrastructure-error split) + axiom-reason coverage
  — 29 tests total, all passing.
- **Problem:** Cycle 1 shipped `parse_axioms` inline with no unit
  tests; its first failure mode (wrong `#print axioms` format) was
  caught only by a full 200s Lean run.
- **Proposed improvement:** a `unittest` suite over the pure
  functions (`parse_axioms`, `strip_comments`,
  `boundary_from_model`, `unique_run_path`) with fixtures for every
  failure mode above.
- **Expected benefit:** parser regressions fail in milliseconds
  instead of after a full Lean run.
- **Test procedure:** `python3 test_verify_pipeline.py` exits 0.

## MN-BL-14 — Verify Heath Vol. 3, Book X Appendix 27, locally
- **Status:** blocked — Heath Vol. 3 NOT ACCESSIBLE (split out of
  MN-BL-05, Cycle 6, 5 Dec 2026 — see `cycle-06-log.md`)
- **Problem:** The √2 record's Appendix 27 claim (Euclid, Elements,
  Book X, Appendix 27, formerly Proposition 117, a later
  interpolation relegated by Heiberg) rests on secondary sources
  only: Sangalli, *Pythagoras' Revenge* (2009) and arXiv:2501.08708
  report Heiberg's relegation, but Heath Vol. 3 was NOT read
  verbatim (Internet Archive bookreader could not be browsed
  directly) and a live fetch of Joyce's Book X contents page could
  not confirm that Book X ends at Prop. X.115. The model records
  this honestly (MN-SRC-000005 publication_reference says
  SECONDARY-SOURCE-ONLY), but the claim must not be presented as
  primary-source-verified until Vol. 3 is checked.
- **Proposed improvement:** obtain Heath Vol. 3 (Internet Archive
  download, library copy, or another verifiable edition) and read
  the Appendix 27 passage verbatim; record the exact wording,
  page, and edition in MN-SRC-000005, and only then remove the
  secondary-source-only note. If Vol. 3 cannot be obtained, record
  the best available alternative edition explicitly — do not
  upgrade the claim on secondary evidence.
- **Expected benefit:** closes the last known secondary-only claim
  in the collection; MN-BL-05 returns to fully done.
- **Effort:** low–medium. **Risk:** low. **Dependencies:** access
  to Heath Vol. 3 or an equivalent verifiable edition.
- **Test procedure:** verbatim passage quoted from the named
  edition with page/edition recorded; model + audit updated.

## MN-BL-15 — Model integrity tests T9–T13 (test-suite blind spots)
- **Status:** done (Cycle 6, 5 Dec 2026 — see `cycle-06-log.md`)
- **Outcome:** `model/test_model.py` extended with T9–T13, ALL
  TESTS PASS, each proven by a deliberate-break test (wrong-party
  source swap, dropped proof 12→11, raw-URL / MN-SRC-999999 /
  Mathlib-repo publication references, dummy 64-hex SHAs, missing
  latest.json): T9 source↔theorem binding via
  `supports_theorems` (new per-source field) + verified formal
  proofs must have a passing MN-VRF; T10 append-only integrity
  (record_manifest counts, contiguous MN-PRF/MN-VRF ids,
  revision_history 1..n, revision_chain hash chain recomputation,
  dated NQE 8.7 tombstone); T11 publication-reference integrity
  (MN-SRC key + canonical URL; "present" peer review needs
  source_type peer_reviewed_journal / published_monograph /
  critical_edition — new per-source field); T12 latest-run
  freshness (latest.json result/SHAs vs model AND on-disk files);
  T13 statement/author/date integrity + dependency endpoints.
  Model data added: `supports_theorems` + `source_type` on all 15
  sources, `record_manifest`, `tombstones`, `revision_chain`
  (27 entries). Gap found and fixed in the cycle: the six MN-VRF
  records carried no `revision_history` at all (spec §3.1 says
  every record carries one) — v1 entries added, chain recomputed.
  Open gaps recorded, not claimed done: the revision chain covers
  record versions, not full prior-version content (a tampered
  earlier version is caught only via the manifest/counts, not via
  a stored prior hash); dependency `date_established` is not
  validated against ancestor dates.
- **Cycle 14 update (6 Dec 2026):** T13f added (Gemini Cycle 14
  verdict (b)) — per-theorem prerequisites/dependents must match
  the theorem→theorem MN-DEP edges, in both directions (12 checks
  for 6 theorems). Proven by break test: the literal Cycle 13 drift
  (MN-THM-000005 dependents=[]) and a spurious prerequisite both
  FAIL T13f naming the drifted theorem. test_model.py now 249 PASS,
  0 FAIL.
- **Cycle 15 update (6 Dec 2026):** T13f strengthened (Gemini Cycle
  15 verdict (b)) — covers ALL valid spec §3.2.6 theorem→theorem
  relationships (not just depends_on) and rejects cycles (incl.
  self-loops) and duplicate (from_id, to_id) edges. test_model.py
  now 282 PASS, 0 FAIL.
- **Cycle 16 update (6 Dec 2026):** test_model.py now 313 PASS,
  0 FAIL (T13f = 16 checks for 8 theorems: prerequisites +
  dependents each). (314 at build time; pre-upload fix per Gemini
  Cycle 17 verdict dropped the duplicate MN-CON-000009 — exactly one
  fewer PASS line, the removed contributor's per-record T10c line.)
  No T13f change this cycle — the Fermat
  admission passed it as written (MN-DEP-000015 fermat ->
  euclid-lemma, proves_using, is covered by the Cycle 15
  strengthening).
- **Problem:** Gemini Cycle 5 challenge: T1–T8 left blind spots —
  a wrong-party source, a silently dropped revision/proof, a bad
  publication reference, or a format-only SHA could all pass.
- **Expected benefit:** model corruption now fails loudly with a
  named check instead of passing silently.
- **Effort:** medium. **Risk:** low — tests only, plus additive
  model fields. **Dependencies:** MN-BL-01/02 (same discipline).

## MN-BL-13 — CI / pre-commit wiring for the test suites
- **Status:** done (Cycle 14, 6 Dec 2026 — first live Actions runs
  observed GREEN, runs #9 and #12; was done (partial) since Cycle 8
  pending a live green run)
- **Cycle 8 outcome (kept for the record):** `.github/workflows/mathnet-ci.yml` is committed: on every push/PR it runs test_model.py, test_verify_pipeline.py, test_prototype.py on the committed v10 HTML, check_committed_html.py, and model/check_anchor_history.py (anchor pinned against the previous commit). `.githooks/pre-commit` is committed (install with `git config core.hooksPath .githooks` — NOT installed by default, by design). Every CI step was run locally and passes on this tree. HONEST LIMIT (as of Cycle 8): the first GitHub Actions run has NOT yet been observed — do NOT claim CI runs in GitHub until a workflow run is seen passing there. Also, the workflow does NOT run the live Lean pipeline (no pre-built Mathlib .olean cache on GitHub runners; a from-source build is impractical) — the live run stays an operator step, and its run record is what R9 checks against.
- **Cycle 10 hardening (Gemini Cycle 9 challenge), 5 Dec 2026 ~11:30pm–12:00am:** the workflow now checks out with fetch-depth: 0 (was 2 — a shallow checkout silently disabled the anchor-history gate on any multi-commit push: the base SHA was not in the clone, git show failed, and the tool skipped every history rule as a "first anchor commit"); check_anchor_history.py FAILS LOUDLY when its base ref is missing from git history instead of skipping; the workflow runs test_prototype.py / check_committed_html.py on the committed v11 HTML and the R0–R10 suite; the run-*.json file latest.json points at is now committed with it (T12c/T12f need it on disk in CI — this was the Cycle 9 pack discrepancy 2 blocker). The workflow file itself goes in via the GitHub web UI (the connector cannot create .github/workflows/* files — GitHub Apps lack the workflows permission). MN-BL-13 stays done (partial) until the first live Actions run is observed and passes.
- **Cycle 14 update (6 Dec 2026):** first live GitHub Actions runs
  OBSERVED GREEN — run #9 (commit ed61bf558,
  https://github.com/JRiley90/mathnet/actions/runs/47587038933,
  first green run ever) and run #12 (commit 1fb72b1,
  https://github.com/JRiley90/mathnet/actions/runs/47589704243,
  second green, first on the v13 workflow with FTA). MN-BL-13 is
  now **done** (was done (partial) pending a live green run).
  Workflow v13→v14 reference change (generated-prototype-v13.html
  → -v14.html, two steps + header comment) is reported for the
  parent to push via the GitHub web UI — the connector cannot create
  `.github/workflows/*` files. **Status: done** (Cycle 14).
- **Cycle 6 precursor:** `model/check_committed_html.py` exists and
  passes on v9 (pre-commit/CI-ready: runs test_prototype.py on the
  committed HTML and checks the footer latest-run line against
  latest.json). It is a script, not a hook or workflow — no commit
  or push is blocked by anything yet. MN-BL-13 stays todo until a
  hook or CI workflow actually runs it.
- **Problem:** The three test suites (`test_model.py`,
  `test_verify_pipeline.py`, `test_prototype.py`) and the Lean
  pipeline only run when a human or agent remembers to run them.
  The generator's step-13 wiring catches prototype regressions
  at build time, but nothing enforces the model/pipeline suites
  before a commit.
- **Proposed improvement:** a pre-commit hook or CI workflow that
  runs all three suites (and the pipeline on a schedule) before a
  push; a failing suite blocks the push. Keep it £0 (local hooks
  and/or GitHub Actions free tier).
- **Expected benefit:** regressions fail at commit time, not after.
  **Effort:** low–medium. **Risk:** low. **Dependencies:** MN-BL-01,
  MN-BL-02 (the suites it wires up).
- **Test procedure:** a deliberately broken suite fails the hook;
  a clean tree passes it.

---

## Rejected / not in the top 10

- **From-source recompile of Mathlib (independent Lean re-run):**
  rejected as impractical at £0 on this VM — a full `lake build`
  was killed at 18,270/27,379 jobs compiling C objects (audit §17.5);
  the VM is CPU-throttled. The bounded claim (pre-built .olean cache,
  exit 0, standard axioms) is the honest one and is now re-checked by
  MN-BL-01. Revisit only if a stronger machine is available.
- **Independent Lean re-run of Test.lean by an independent party:**
  MOVED to MN-BL-11 (blocked) in Cycle 2 — it was never rejected on
  merit. The `.git` hooks blocker no longer applies to running Lean
  itself (only `*.sample` hooks; see MN-BL-11); what is outstanding
  is a genuinely independent *party*.
- **Content-aware mathematical search** (search by symbol / MN-ID /
  formula): useful, but text search already exists and the collection
  is 6 theorems — premature at this size. Revisit when the collection
  grows further.
- **Contribution / review process for new proofs:** needed before any
  public launch, premature while the repo is private and Jake is the
  only editor. Revisit with any public-launch decision (Jake's approval
  required).

## MN-BL-16 — Extend T13f relationship validation to theorem→concept edges
- **Status:** todo (recorded Cycle 16, 6 Dec 2026 — Gemini Cycle 16
  verdict non-blocking note 1, verified on disk in Cycle 16 Step 1)
- **Problem:** T13f validates the `relationship` value on
  theorem→theorem edges only (model/test_model.py: the `_tt` list is
  kind-filtered to theorem→theorem, `_TT_RELATIONSHIPS` =
  depends_on / generalises / specialises / uses_definition /
  proves_using / enables). Theorem→concept edges DO carry
  relationships (10 edges in the Cycle 16 model: depends_on,
  proves_using, uses_definition) and nothing validates those values
  against spec §3.2.6. A typo'd relationship on a theorem→concept
  edge (e.g. "depend_on") would pass the whole suite today.
- **Decision (Cycle 16):** NOT in Cycle 16 scope — recorded as a
  backlog item, not silently expanded. The Fermat admission and the
  live-page/interactivity fixes were the cycle; this is a small,
  well-bounded test hardening for a later cycle.
- **Proposed improvement:** extend the T13f relationship check (or
  add T13g) to assert every theorem→concept MN-DEP edge's
  `relationship` is in `_TT_RELATIONSHIPS`, and prove it with a
  deliberate-break test (a typo'd relationship must FAIL naming the
  edge). **Effort:** low. **Risk:** low — tests only.
````
## PART 3 — Model test suite (test_model.py) — UNCHANGED in Cycle 16
test_model.py was NOT modified in Cycle 16 (no T-test change was needed: the Fermat admission passed T13f as written, and the strengthened T13f from Cycle 15 already covers the new proves_using edge). It is held in full in the Cycle 15 pack, PART 3 — byte-identical, verified by SHA below — and is NOT re-pasted here.
- SHA-256: `52f62483ed544afdb59f3f98114efeb5cd7648acd97564bf756d6c1d2696ed85`
- Size: 36954 bytes.
- Held in full: Cycle 15 pack, PART 3.
- Suite result on the Cycle 16 model (FIXED state): 313 PASS, 0 FAIL (see PART 18). 314 at build time; the pre-upload dedup fix removed exactly one PASS line, the dropped contributor's per-record T10c line.
## PART 12 — PENDING WORKFLOW DIFF (v15 → v16) — NOT YET PUSHED
Per Gemini Cycle 15 (a) Pack discrepancy 1, this part does NOT paste a workflow file: the workflow file change lives in the web-UI push, not in this cycle's disk state. What follows is the EXACT pending diff against the repo file at commit `650e475` (full SHA `650e4753e0c5aa61f95ac83467d35d4fd8b97e29`, blob SHA `a5d254cd53a9d1f4d5443790994f53a35b19d206`, read live via the GitHub connector), to be applied via the GitHub web UI AFTER Gemini verifies this pack. It is NOT yet pushed — nothing in this cycle has been uploaded.
The local disk copy `.github/workflows/mathnet-ci.yml` is synced to v15 (identical to the repo file except a trailing newline: repo 3,739 bytes, no trailing newline; local 3,740 bytes, trailing newline — that is why their blob SHAs differ). Apply this diff to the REPO file, not the local copy.
**No-arg change (Gemini Cycle 17 verdict (e)1, verified TRUE on disk — see the log, §13.3):** the two suite calls no longer pass a filename, so the workflow file never changes per cycle again. `test_prototype.py` defaults to the current `generated-prototype-vN.html` (line 113) and `check_committed_html.py` defaults to it too (line 32, CWD-independent bare-filename fallback); both were run with NO argument from the repo root against v16 and PASS.
```diff
--- a/.github/workflows/mathnet-ci.yml
+++ b/.github/workflows/mathnet-ci.yml
@@ -1,7 +1,7 @@
 # MATHNET CI gate (Cycle 8, backlog MN-BL-13; Cycle 10 hardening;
 # Cycle 12: suites are CWD-independent and the committed prototype
-# is v15 — Bézout's Identity admitted as theorem #7 in Cycle 15).
+# is v16 — Fermat's Little Theorem admitted as theorem #8 in Cycle 16).
 #
 # Runs on every push and every pull request:
 #   1. test_model.py            — model integrity (T1–T14), incl. the
 #                                revision-chain + external anchor checks
 #   2. test_verify_pipeline.py  — pipeline unit tests (71 in Cycle 10)
-#   3. test_prototype.py        — generated-HTML suite (R0–R11) on the
+#   3. test_prototype.py        — generated-HTML suite (R0–R14) on the
 #                                committed prototype
 #   4. check_committed_html.py  — committed HTML is fresh vs latest.json
 #   5. check_anchor_history.py  — the revision-chain anchor is pinned
@@ -68,8 +68,8 @@ jobs:
-      - name: Generated-HTML suite (R0–R11)
-        run: python3 model/test_prototype.py model/generated-prototype-v15.html
+      - name: Generated-HTML suite
+        run: python3 model/test_prototype.py
       - name: Committed HTML freshness
-        run: python3 model/check_committed_html.py model/generated-prototype-v15.html
+        run: python3 model/check_committed_html.py
```
(The step NAME is made generic ("Generated-HTML suite" — the R-range dropped) so future cycles never touch this file for a suite rename. The step-3 comment is updated R0–R11 → R0–R14. The exact new workflow file text is saved at `/tmp/workflow-v16-noarg.txt` (3,739 bytes, built from the repo file at 650e475).)
## PART 14 — Generated prototype v16 (generated-prototype-v16.html)
Built by `build_prototype.py` only (never hand-edited). NOT pasted in full: it is reproducible from the model in PART 1 + the template by running the generator in PART 5. NOT deployed — live artifact stays v15.
- SHA-256: `c14ee7d9d95ce834988f7cc5eceb857559f671e1bc133cca100f73ed4aba08de`
- Size: 107613 bytes.
- Footer counts: (8, 16, 17, 5, 9, 10). Exactly one 'Data model:' paragraph (R7). Hero: 'Eight records here are established results…' and pill '<b>8</b> established proven results' (R12). Lean Centre: 'the eight classical theorems', 'VerifyClassics.lean — the nine checks' with all 9 examples, axiom audit with all 9 lines, Run date '6 Dec 2026 · two runs' (R12).
- POS line: `var POS = {"primes": {"x": 290, "y": 170}, "sqrt2": {"x": 545, "y": 170}, "sum": {"x": 775, "y": 300}, "pythagoras": {"x": 290, "y": 430}, "fta": {"x": 545, "y": 430}, "euclid-lemma": {"x": 775, "y": 430}, "bezout": {"x": 545, "y": 300}, "fermat": {"x": 290, "y": 300}};`
- Direct real JS parse: the extracted `<script>` block (1 block) passes `node --check` (node v24.22.1); R11 in PART 18 records the same check inside the suite.
## PART 15 — latest.json — CHANGED
Points at the Cycle 16 PASS run. Byte-identical to the run file held in full in PART 11 (T12f).
- SHA-256: `12753283bbd7fbb1c5fa36596225662a19b9f5d372495c0e7f92ec5bbb970bce`
- SHA-256: `12753283bbd7fbb1c5fa36596225662a19b9f5d372495c0e7f92ec5bbb970bce` (run file — identical)
- Result: PASS, run_finished_utc 2026-12-06T02:12:46.938060+00:00.
- Environment: leanprover/lean4:v4.36.0, Mathlib rev fc4f59e577feb1a4956671bc04ac18aaaf8cd842.
## PART 16 — Unchanged-file inventory
These files were NOT modified in Cycle 16. Each is listed with its SHA-256 and the earlier pack part that holds it in full (byte-identical, verified by SHA below). test_model.py is NOT listed here — it is PART 3 above (unchanged, held in full in the Cycle 15 pack, PART 3).
- `model/check_anchor_history.py` — SHA `78aad29c3688cf792e02b549dd162f63beb31123ba3822ea786504b05c59ba1e`, 14922 bytes — Cycle 13 pack, PART 5
- `model/regenerate_chain.py` — SHA `bddf3bca8697fda8e966e51db2f3714b5fbb4007d49d58c3f3bef8aca4471e89`, 22278 bytes — Cycle 12 pack, PART 8
- `model/query_model.py` — SHA `a2f88b58f8058fbcaaa87488945195797f1b4ecc6313123aa3d68024a237ed36`, 2933 bytes — Cycle 12 pack, PART 9
- `lean-test/Test.lean` — SHA `6aba60dad63505614c2eb0abfdb2f24d1fb4f2edda94a11206a6536cb3c71e9a`, 502 bytes — Cycle 12 pack, PART 13
- `02-technical-specification.md` — SHA `258d64f849399879210c2d73d6ece9d269fa4d03df78f6070dfc99c559b20bdb`, 71547 bytes — Cycle 10 pack (frozen spec; no Cycle 16 amendment)
- `.githooks/pre-commit` — SHA `8f4e330a94f761475e73a90baacf42705d09fb147de93e81ae9cbcd6626873d7`, 1080 bytes — Cycle 8 pack (pre-commit hook; unchanged since Cycle 8)
- `model/generated-prototype-v15.html` — SHA `a8e4146215588e68807c0e5d1994f71d336998fea1049cd51dc236980630d402`, 91908 bytes — Cycle 15 pack, PART 14 (SHA + size; v15 stays in the repo)
- `model/generated-prototype-v14.html` — SHA `fd7cfcbf4df90f4ad02d581ba7f9d89e5c97b704e1185d80f58b11c79572e199`, 86222 bytes — Cycle 14 pack, PART 14 (SHA + size; v14 stays in the repo)
- `lean-test/runs/run-20261206T013649514264Z.json` — SHA `644a0392492ba6df4fe1214033b42d25e0ae90fbbf5e667fe7807e88e82e50bf`, 9284 bytes — Cycle 15 pack, PART 11 (Cycle 15 v6 PASS run)
- `lean-test/runs/run-20261206T010428165672Z.json` — SHA `a826954c331e8192852c3c3f9c354c4d20422e423be3ed6fe9a9f9f7bfc180c8`, 8943 bytes — Cycle 14 pack, PART 11 (Cycle 14 v6 PASS run)
- `lean-test/runs/run-20261206T003638496123Z.json` — SHA `ff1ecfaa2ba0c39efbc7457a271db255b156eb53c6bbd68f9f0169af5977476f`, 8534 bytes — Cycle 13 pack, PART 11 (Cycle 13 v6 PASS run)
- `lean-test/runs/run-20261205T233640059712Z.json` — SHA `bbc2f1a38f9308ce09008e0c39838937b8a06db20ca820ccb45ec9d2513d6f13`, 8087 bytes — Cycle 10 pack, PARTS 15a/15b (Cycle 10 v6 PASS run)
- `model/generated-prototype-v13.html` — SHA `843531a2f38fd5ebb0a09ef60e14f98d085eff9e895c4324b79aa2b95474dc91`, 80925 bytes — Cycle 13 pack, PART 14 (SHA + size; v13 stays in the repo)
- `model/generated-prototype-v12.html` — SHA `5e383c6436bda67711cb2a59907fd3ab43d433a4dcb87cedea48600aeef9820f`, 75126 bytes — Cycle 12 pack, PART 11 (SHA + size; v12 stays in the repo)
## PART 17 — Cycle 16 log (cycle-16-log.md, as of pack time)
The log is complete as written at pack time. Its §10 pending-upload section lists the content paths and the exact workflow diff to be pushed AFTER Gemini verifies this pack; no commit SHAs exist yet because nothing has been pushed.
- SHA-256: `e3985dabd38631569d4e09a81f60a31ef7cc8c5d32bde19b1741747b2aca1ddb`
## PART 17 (continued) — log in full

````markdown
# MATHNET — Cycle 16 Log

**Date:** 6 Dec 2026, ~01:53–02:30am (implementation agent).
**Scope:** Gemini's Cycle 16 verdict (all PASS, no fixes required) +
admit Fermat's Little Theorem as theorem #8 (Wave 1, fourth theorem)
+ the three live-page fixes found on the deployed v15 page (~02:00am)
+ Jake's interactivity ask (~02:03am: "make the app more interactive
especially the mathematical universe, the app seems boring").
**Rule in force:** Jake's no-upload-before-verification rule (6 Dec 2026
~01:25am) — **NOTHING was pushed. No GitHub push, no workflow push, no
upload of any kind. Everything in this cycle is on disk only.** The
parent uploads ONCE after Gemini verifies the evidence pack. Repo head
stays 650e475 through this cycle. **No CI run exists for this cycle
yet — do NOT claim CI passes.**
**Pre-upload fix (6 Dec 2026 ~02:43–02:50am, §13):** Gemini's Cycle 17
verdict required ONE fix before upload — deduplicate MN-CON-000009
(Leonhard Euler, duplicate of MN-CON-000003) → reuse MN-CON-000003.
Applied on disk only, re-chained once from the Cycle 15 base, all
suites re-run. Final state: contributors 9 → 8, chain 92 → **103**,
cumulative `18f05a21e96c`, model SHA `3249ed3d180e…`, test_model
**313 PASS** (one fewer than Cycle 16's 314 — exactly the removed
contributor's per-record T10c line). §3.5/§5/§10/§12 below state the
FIXED figures; the Cycle 16 build-time figures they replace are kept
in §13 for the audit trail.
**Live artifact:** still v15 (deployed 6 Dec 2026 ~01:57am on Jake's
approval; v16 is on disk only, NOT deployed). The original task brief's
"live stays v7" was superseded by that v15 deployment.

## 1. Finding-by-finding verification (Cycle 16 verdict, Step 1)

Gemini's Cycle 16 verdict was ALL PASS — Cycle 15 was cleared for
upload with NO fixes required. Its two non-blocking notes were verified
against disk before any work (neither is a blocker; both are recorded):

1. **T13f validates `relationship` on theorem→theorem edges only —
   TRUE.** `model/test_model.py` ~line 584–660: the `_tt` list is
   kind-filtered to theorem→theorem edges, and `_TT_RELATIONSHIPS` =
   depends_on / generalises / specialises / uses_definition /
   proves_using / enables. Theorem→concept edges DO carry
   relationships (10 edges in the Cycle 16 model: depends_on,
   proves_using, uses_definition) and nothing validates those values
   against spec §3.2.6. Decision: NOT in Cycle 16 scope — recorded as
   new backlog item **MN-BL-16 (todo)**, not silently expanded. A
   typo'd relationship on a theorem→concept edge would pass the whole
   suite today; the fix (extend T13f or add T13g + a break test) is a
   small, well-bounded job for a later cycle.
2. **R11's node-absent fallback checks only the 5 JSON data blocks —
   TRUE, and documented honestly.** `model/test_prototype.py`
   ~line 533–546: the code comment states both mechanisms, and the
   detail string says "node not on PATH — JS syntax check falls back
   to JSON data-block parse only". Acceptable, no change (Gemini said
   the same; GitHub's ubuntu-latest runner includes node, so the
   fallback is a documentation path, not a live gap).

## 2. Fixes applied

### 2.1 Live-page fix #1 — hero count (template, generator step 14)
The live v15 page's hero said "Four records here are established
results with traceable proofs" and the pill said "4 established proven
results", while the graph, Explore Proofs list and footer all said 7.
Cycle 15 fixed the footer + two section-subs but MISSED the hero
(template lines 221 + 223). Both are now derived from
`len(m['theorems'])` in the generator (same pattern as the Cycle 15
footer derivation). New R12 asserts the hero tagline + pill match the
model's theorem count; the old v15 HTML fails R12 on both (§8).

### 2.2 Live-page fix #2 — Lean Verification Centre copy (step 14)
The v15 Lean Centre said "type-checks the four classical theorems",
"each of the four results exists as a formalised theorem in Mathlib",
"the four theorems were type-checked", and "the five checks" (×2) —
while the footer claimed 8 formal proofs. All of it is now derived:
- counts from the model (formalised theorems = theorems with a
  formalisation; formal proofs = len(formal_proofs));
- the Lean/Mathlib versions from the model environment
  (lean_toolchain / mathlib_rev);
- the VerifyClassics examples from the actual Lean file on disk
  (the generator extracts the 9 `example` statements — an example is
  the lines from "example" to the next blank line, joined; a "stop at
  :=" rule would have truncated the sum example, whose proof term sits
  on a continuation line) and asserts the count equals
  len(formal_proofs) and every formal proof's mathlib_declaration
  appears in them;
- the axiom audit from the latest run record (same source as the
  footer), asserting the declaration set matches the model's formal
  proofs;
- the Run-date ver-box from the latest run's date ("6 Dec 2026 ·
  two runs" — the two demonstrations shown are still Test.lean +
  VerifyClassics.lean; only the date was stale);
- the replay paragraph's pinned date dropped (the footer carries the
  current run date) and the tense made present — the file is re-run
  every cycle, so a pinned "5 Dec 2026" was stale the moment Cycle 13
  ran.
The Test.lean demo + terminal transcript are untouched: they are dated
historical records of the original demo run, still accurate. New R12
asserts the derived strings are present, the four known-stale strings
are gone, every formal proof's declaration appears in the
VerifyClassics block and its axiom line in the audit block, and the
Run-date ver-box matches latest.json. The old v15 HTML fails R12 on
all of them (§8).

### 2.3 Live-page fix #3 — graph label clipping / overlap (model + step 3)
Measured, not assumed. The inspector's "20 labels truncated, up to
78px overflow (FTA 78px, Sum 60px, Infinitude 42px)" did NOT reproduce
under viewBox geometry with measured font metrics (PIL + DejaVu Sans
13px conservative, DejaVu Sans Mono 10/11px): no label exceeds the
900×520 viewBox — the widest label (FTA) spans x 427–663 of 900. The
figures are recorded here as not reproduced; the likely explanation is
that the inspector counted edge-label overlaps (labels drawn under
node circles read as clipped). What DID reproduce, with real metrics:
- **2 node-label problems:** the sqrt2 label + sub sat on the bezout
  node's halo circle (bezout (545,265) was only 40px below sqrt2
  (545,225); a label block extends to y+69).
- **3 edge-label problems:** the c-prime→fta label on the primes node;
  the sqrt2→fta label on the bezout label + sub (×2 checks).
- **1 edge crossing (v15):** sqrt2→fta passes 0px through bezout.
  (An earlier note said v15 had 2 crossings with c-prime→fta passing
  9px from primes — that figure did NOT reproduce on the actual v15
  base model + positions: the checker measures 52.8px from the primes
  centre, 22.8px clear of the halo. The checker's numbers below are
  the ones that reproduce.)
Fix (programmatic layout search, 288 candidates, score = 100×label
problems + 10×edge crossings; best score 10 = 0 label problems + 1
crossing; zero crossings was not achievable in the searched grid +
concept space):
- Theorem rows 170 / 300 / 430 (≥100px apart — a label block extends
  to y+69 and the next node's halo top is y−30, so same-column rows
  need >99px): primes (290,170), sqrt2 (545,170), sum (775,300),
  bezout (545,300), fermat (290,300), pythagoras (290,430),
  fta (545,430), euclid-lemma (775,430). Concepts: c-prime (105,95)
  unchanged, c-div (300,55)→(450,55), c-contra (545,55)→(650,55),
  c-induct (775,95) unchanged, c-right (105,350) unchanged.
- 6 EDGE_POS retunes/new entries in the generator (data, NOT model
  data): ("c-contra","sqrt2") (0.5,46,-4)→(0.7,46,-4);
  ("c-contra","primes") (0.40,0,-14)→(0.65,0,-14);
  ("c-div","fta") NEW (0.35,0,-10); ("sqrt2","fta") NEW (0.85,0,-10);
  ("euclid-lemma","bezout") NEW (0.35,0,-10);
  ("fermat","euclid-lemma") NEW (0.75,0,-10).
Verification (cycle16-work/verify_layout.py, reads EDGE_POS +
EDGE_LABEL straight from build_prototype.py so it tests the real
generator data, not a copy): **0 label problems (26 label boxes, 13
nodes), 0 edge-label overlaps, 1 edge crossing** — the known accepted
residual MN-DEP-000011 sqrt2→fta through bezout (the line is drawn
BEFORE the nodes, so the bezout circle covers it; the LABEL was moved
off bezout, so no label is clipped or overlapped). v15 baseline on the
same checker: 2 label problems. New R13 asserts the same geometry
with conservative char-width estimates (no PIL in the suite; 7.0px/char
for 12.5px labels, 6.1px/char for 10px mono, 6.7px/char for 10.5px
mono — monospace advance is 0.6em by definition, DejaVu Sans Mono
measures 6.02px at 10px and 6.62px at 11px). The old v15 HTML fails
R13 with 5 problems: 2 node-label + 3 edge-label (§8).
R13 first-run false positive, recorded honestly: the first draft used
6.5px/char for both mono sizes and flagged a 0.75×0.5px corner graze
between the euclid-lemma→bezout "proved by" label and the sum sub —
the PIL checker measures a real 2.6px gap there. 6.5px/char overstates
a 10px monospace advance (true 6.02px), so the estimates were
corrected to 6.1/6.7px with the reasoning documented in the code.
The layout itself was NOT changed to satisfy the test.

### 2.4 Interactivity — Jake's ask (generator step 15)
All in the generator template only (never hand-edited HTML),
data-driven from the model; everything that already worked is kept
(filters, zoom/reset, tabs, proof pages, zero console errors, no
mobile overflow). No sound, no autoplay, nothing moves on its own.
1. **Node hover preview:** hovering a theorem node shows a card with
   the theorem's name, its one-line plain-English summary (from the
   model), and how many proof records it has — without leaving the
   graph. Data: PROOFS entries now carry `proofCount` (1 + len(alts);
   primes has 4, sqrt2 2, sum 3, pythagoras 3, the rest 1). Implementation: `#node-preview` div
   in the graph stage, positioned from the node group's bounding rect
   vs the stage (robust to the view transform), hidden while dragging
   and on click.
2. **Dependency-path highlight:** clicking a theorem node highlights
   its full dependency chain (prerequisites AND dependents,
   transitively, via the theorem→theorem EDGES) and dims everything
   else (reusing the existing `.node.dim` / `.edge.dim` CSS); clicking
   the same node again, or empty space, clears it. The closure is a
   standalone function `dependencyChain(id)` (concept edges excluded:
   both endpoints must be theorem ids). Clicking a node still calls
   `selectProof(id)` as before — the highlight ADDS to selection.
   A click after a pan does NOT clear the highlight (the pan IIFE now
   records the press point and sets `svg._panned` when the pointer
   moved >5px); a plain click on empty space does.
3. **Edge click:** clicking a dependency line shows what the link is
   (the §3.2.6 relationship, e.g. "proved by (proves_using)") and its
   source. EDGES entries now carry a 7th element (source title) and
   8th element (relationship value) — pure additions, the renderer
   indexes e[0..5] unchanged. Each edge gains a wide invisible
   hit-line (transparent stroke, width 14, `pointer-events: stroke`)
   carrying the click handler; the info shows in a dedicated
   `#edge-info` div in the side panel. Node groups are drawn after
   the edges, so a node label on top of a line still wins the click.
4. **Drag nodes:** theorem nodes are draggable (pointerdown on a node
   group stops propagation so the stage pan never starts; window
   mousemove/mouseup; client→graph units via `svg.getScreenCTM()`
   with a bounding-rect fallback; in-memory POS only, re-render on
   move; layout holds until reload — no saving, the page is static).
   A drag >4px suppresses the following click (`suppressClick` flag),
   so dragging never accidentally selects.
Tests: new R14 asserts the emitted HTML carries the hover-preview
data + div, the edge source + relationship on every EDGES entry, and
the drag/highlight handlers (function names present in the emitted
script). R11 (node --check) still passes on the emitted script.
**Honest limit:** no headless Chromium/Firefox exists on this VM
(checked 6 Dec 2026 ~02:03am: no chromium/chrome/firefox binaries;
node v24.22.1 present, no global npm packages) — a full browser
interaction test was NOT feasible here. What WAS checked: node
--check on the whole emitted script (R11), R14 code/data presence,
and a node test that runs the ACTUAL emitted `dependencyChain`
function (extracted verbatim from the HTML) against the real emitted
EDGES/PROOFS data — 6 chains exact (§8). The parent agent owns any
live-browser check. The old v15 HTML fails R14 on every item (§8).

## 3. Fermat's Little Theorem admission (Wave 1, fourth theorem)

Per the Admission Checklist in the shared Doc (read there; no steps
invented).

### 3.1 Sources verified live (≥2 independent parties — three + Mathlib)
1. **ProofWiki** — https://proofwiki.org/wiki/Fermat's_Little_Theorem
   — theorem verbatim ("Let p be a prime number. Let n ∈ ℤ>0 be a
   positive integer such that p is not a divisor of n. Then:
   n^(p−1) ≡ 1 (mod p)"), five proofs (permutation/product, Euler's
   theorem, group theory/Lagrange, induction/binomial, group
   action/Burnside), Corollary 1 n^p ≡ n (mod p) → MN-SRC-000024.
2. **Wikipedia** — https://en.wikipedia.org/wiki/Fermat%27s_little_theorem
   — statement verbatim; history: Fermat's letter 18 Oct 1640 to
   Frénicle de Bessy; Euler first published proof 1736, "Theorematum
   Quorundam ad Numeros Primos Spectantium Demonstratio",
   Commentarii Academiae Scientiarum Imperialis Petropolitanae 8:
   141–146; Leibniz had virtually the same proof in an unpublished
   manuscript before 1683 → MN-SRC-000025.
3. **Keith Conrad (UConn)** —
   https://kconrad.math.uconn.edu/blurbs/ugradnumthy/fermatlittletheorem.pdf
   — Theorem 1.2 (Fermat) verbatim, Ivory (1806) permutation proof,
   Euler's 1736 induction proof described, earliest printed use of
   the name 1913 (Hensel) → MN-SRC-000026.
4. **Mathlib** → MN-SRC-000008 (already in the model;
   supports_theorems += MN-THM-000008).
Hardy & Wright was NOT recorded (theorem number unverified).

### 3.2 Mathlib declaration (pinned rev fc4f59e577feb1a4956671bc04ac18aaaf8cd842)
**`ZMod.pow_card_sub_one_eq_one`**, `Mathlib/FieldTheory/Finite/Basic.lean`
**line 579**, doc comment "**Fermat's Little Theorem**: for all nonzero
`a: ZMod p`, we have `a ^ (p - 1) = 1`." — the exact classic statement.
Namespace ZMod, variables {p: ℕ} [Fact p.Prime]. Traps recorded in the
model record: `ZMod.pow_card` line 556 is the corollary form x^p = x
("A variation on Fermat's little theorem") — NOT used;
`FiniteField.pow_card_sub_one_eq_one` line 218 is the general
finite-field version — NOT used; `Int.ModEq.pow_card_sub_one_eq_one`
exists (used in FermatPsp.lean:241) — NOT used.

### 3.3 Lean verification (live, 6 Dec 2026)
`VerifyClassics.lean` edited: header "seven" → "eight", added
`import Mathlib.FieldTheory.Finite.Basic`, added example 8 + `#print
axioms ZMod.pow_card_sub_one_eq_one` (`example (p: ℕ) [Fact p.Prime]
(a: ZMod p) (ha: a ≠ 0): a ^ (p - 1) = 1 :=
ZMod.pow_card_sub_one_eq_one ha`). Direct type-check (`lake env lean
Leantest/VerifyClassics.lean`, `~/.elan/bin` prepended): **exit 0 in
~4m40s**; all 9 declarations type-checked;
`ZMod.pow_card_sub_one_eq_one` axioms **[propext, Classical.choice,
Quot.sound]** only (no sorryAx). Log: `/tmp/cycle16-direct-lean.log`.
Pipeline files updated: `lean-test/verify_pipeline.py` —
EXPECTED_DECLS += `ZMod.pow_card_sub_one_eq_one` (9th entry;
VERIFY_MAX_AXIOMS derives automatically from EXPECTED_DECLS), Cycle 15
→ Cycle 16 self-labels; `lean-test/test_verify_pipeline.py` — fixture
line `'ZMod.pow_card_sub_one_eq_one' depends on axioms: [propext,
Classical.choice, Quot.sound]`; `model/build_prototype.py` /
`model/test_prototype.py` / `model/check_committed_html.py` — v15 →
v16 refs.

### 3.4 Pipeline run + mint (material event)
Pipeline run `lean-test/runs/run-20261206T021246938187Z.json`
(SHA-256 `12753283bbd7…`): **PASS, 26 checks, 0 failures**
(VerifyClassics exit 0 in 104.2s; all 9 declarations within their
explicit max axiom bounds; Test.lean exit 0 in 1.1s).
`latest.json` is byte-identical to the run file.
**MN-VRF-000010 minted** from that run file (duration 104.2s,
"PASS, 26 checks" — duration and check count read FROM the run file
by the mint script, never hardcoded; the Cycle 14 lesson).

### 3.5 Model records (ONE regeneration only)
Staging script `cycle16-work/apply_model_edits.py` (STAGE + MINT,
mirroring Cycle 15's script). Base snapshots taken first:
`cycle16-work/base-model-cycle15.json` + `base-anchor-cycle15.json`
(model SHA `8c0f03ee…`, chain 92). New records:
- MN-THM-000008 (legacy_id "fermat", level 3, difficulty
  intermediate, prerequisites ["MN-THM-000006"], dependents [],
  author [MN-CON-000008, MN-CON-000009], date "1640 / 1736",
  formal_statement "∀ (p: ℕ) [Fact p.Prime] {a: ZMod p}, a ≠ 0 →
  a ^ (p - 1) = 1")
- MN-PRF-000016 (permutation proof, main — worked example p=7, a=2:
  residues 1..6 ×2 mod 7 = 2,4,6,1,3,5; distinctness via Euclid's
  lemma; product 6! cancels → 2^6 ≡ 1 mod 7; 64 = 9×7+1; evidence:
  literature Conrad MN-SRC-000026, peer-reviewed absent, formal Lean
  MN-VRF-000010, independent reproduction ProofWiki 5 proofs, ai
  absent; ancestry logical: divisibility, prime, residues mod p,
  shuffle, multiply+cancel, theorem; ancestry historical: 1640 Fermat
  letter, 1736 Euler first published proof, 1768 Lagrange alternative
  proof, modern era Fermat primality test)
- MN-FML-000009 (ZMod.pow_card_sub_one_eq_one, Basic.lean:579,
  axioms [propext, Classical.choice, Quot.sound])
- MN-VRF-000010 (see §3.4)
- MN-SRC-000024 (ProofWiki), MN-SRC-000025 (Wikipedia),
  MN-SRC-000026 (Conrad, UConn)
- MN-CON-000008 (Pierre de Fermat, France 1607–1665),
  MN-CON-000009 (Leonhard Euler, Switzerland 1707–1783)
- MN-DEP-000015 (fermat → euclid-lemma, **proves_using** — the
  distinctness step in the permutation proof uses Euclid's lemma,
  it is not a plain depends_on), MN-DEP-000016 (fermat → c-prime,
  depends_on), MN-DEP-000017 (fermat → c-div, uses_definition)
Edits: MN-THM-000006 dependents ["MN-THM-000005"] →
["MN-THM-000005", "MN-THM-000008"]; MN-PTH-000003 steps [sqrt2,
bezout, euclid-lemma, fta, sum] → [sqrt2, bezout, euclid-lemma,
fermat, fta, sum]; MN-SRC-000008 supports += MN-THM-000008;
environment.verify_file_sha256 → new VerifyClassics SHA
(faa1d8386c58…); scope_note "Seven" → "Eight"; graph positions (§2.3).
Single `regenerate_chain.py --previous-model
cycle16-work/base-model-cycle15.json` — chain **92 → 104**,
cumulative `1030610da35e` → `a706c9ca36af`, model SHA
`42e6eb60e0d9…`. (Build-time figures — SUPERSEDED by the pre-upload
fix, §13: the fix re-chained once from the same Cycle 15 base with
the dedup applied, giving chain **92 → 103**, cumulative
`1030610da35e` → `18f05a21e96c`, model SHA `3249ed3d180e…`. The
figures below in §5/§10/§12 are the FIXED figures.) Record diff vs previous model: changed =
[MN-PTH-000003, MN-SRC-000008, MN-THM-000006, c-contra, c-div],
added = [MN-CON-000008, MN-CON-000009, MN-DEP-000015, MN-DEP-000016,
MN-DEP-000017, MN-FML-000009, MN-PRF-000016, MN-SRC-000024,
MN-SRC-000025, MN-SRC-000026, MN-THM-000008, MN-VRF-000010],
removed = []. (Theorem graph_positions are a top-level dict, not a
chained collection — the same as Cycle 15; the anchor's model SHA
pins the whole model.)
**Counts now (FIXED — see §13): 8 theorems, 16 proofs, 9 formal proofs, 10 verification
runs, 17 dependencies (5 theorem→theorem), 26 sources, 8 contributors.**
(Cycle 16 build-time count was 9 contributors; the fix dropped the
duplicate MN-CON-000009.)
Honest limit, unchanged: all theorems' `human_review_status` is
"unreviewed".

## 4. Prototype v16
Built by `build_prototype.py` ONLY (never hand-edited):
`model/generated-prototype-v16.html`, **107,613 bytes**,
SHA-256 `c14ee7d9d95ce834988f7cc5eceb857559f671e1bc133cca100f73ed4aba08de`.
Footer: (8, 16, 17, 5, 9, 10) — one "Data model:" paragraph.
Hero: "Eight records here are established results…", pill "8
established proven results". Lean Centre: "the eight classical
theorems", "VerifyClassics.lean — the nine checks" (all 9 examples
shown), axiom audit (all 9 lines), Run date "6 Dec 2026 · two runs".
Graph: new positions (§2.3). Interactivity: all four features (§2.4).
NOT deployed — live artifact stays v15.

## 5. Pipeline status
- Live pipeline: PASS, 26 checks (see §3.4).
- `test_verify_pipeline.py`: **71 tests OK** (2.044s).
- `test_model.py`: **313 PASS, 0 FAIL** (T13f = 16 checks for 8
  theorems: prerequisites + dependents each). (Cycle 16 build time:
  314 PASS — the fix removed exactly one PASS line, the dropped
  contributor's per-record T10c line; see §13.)
- `test_prototype.py`: **15 PASS (R0–R14)** on v16, incl. node
  --check OK (1 script block) and JSON parse of all 5 data blocks.
- `query_model.py`: QUERY OK — 8 theorems, 17 edges, 5
  theorem→theorem.
- `check_committed_html.py`: FRESH — v16 matches the model and
  latest.json.
- `regenerate_chain.py --verify-only`: chain OK (103 entries),
  anchor OK (tip 5dda97330319, cumulative 18f05a21e96c,
  tombstones 3f7472b17ed6, env 0086cad2083e, tombstone_count 1).
- `check_anchor_history.py --base-model cycle16-work/base-model-cycle15.json
  --base-anchor cycle16-work/base-anchor-cycle15.json`:
  ANCHOR HISTORY OK — chain_length 92→103. (No-arg invocation fails
  locally as expected — the workspace is not a git checkout; CI runs
  the git path against HEAD~1.)

## 6. Full final verification (real tree, 6 Dec 2026 ~02:22am)
All suites above were re-run on the final disk state after every
change (build at 02:22am). No suite was run against a stale tree.
Direct `node --check` on the extracted `<script>` block: PASS (also
inside R11). `node --check` on the emitted `dependencyChain`
extraction: PASS (§8).

**Post-fix re-verification (6 Dec 2026 ~02:47am, §13):** every suite
above was re-run on the fixed disk state after the dedup + rebuild —
test_model 313 PASS, test_prototype 15 PASS (R0–R14) on the rebuilt
v16, test_verify_pipeline 71 OK, query_model QUERY OK,
check_committed_html FRESH, regenerate_chain --verify-only chain OK
(103) + anchor OK, check_anchor_history 92→103 OK. The rebuilt v16
is byte-identical to the pre-fix v16 (SHA c14ee7d9…, 107,613 bytes).

## 7. Spec
No spec change in Cycle 16. (The interactivity work adds behaviour,
not data, copy or spec — the frozen spec is untouched. The hero/Lean
Centre derivation fixes the page to match the model; it does not
change what the model claims.)

## 8. Deliberate-break tests
All in `cycle16-break-scripts/` (NOT in the repo). All three scripts
exit 0 (all variants CAUGHT).
1. **break_fermat.py — Fermat admission gates (Cycle 14/15 pattern).**
   Control: unmutated copy passes T14 + T6b. Variant A (FML-000009
   declaration → "ZMod.pow_card_sub_one_eq_one_fake"): T14 FAILs
   naming the fake declaration. Variant B (axioms_used += sorryAx):
   T6b FAILs naming MN-FML-000009. Variant C (pipeline gate,
   function level): fabricated axiom map with sorryAx →
   (False, violations naming ZMod.pow_card_sub_one_eq_one); real
   axioms pass the gate. ALL CAUGHT.
2. **break_r12_r13_r14.py — old v15 fails the new checks.**
   v15 (91,908 bytes, SHA a8e41462…): R12 FAIL (hero tagline + pill,
   Lean section-sub, VerifyClassics heading, all four stale strings
   present, 4 declarations missing from the VerifyClassics block and
   the axiom audit, Run-date ver-box wrong); R13 FAIL (5 problems:
   sqrt2 label + sub on bezout, c-prime→fta label on primes node,
   sqrt2→fta label on bezout label + sub); R14 FAIL (every
   interactivity fragment missing, no proofCount, all 14 EDGES with
   6 elements). v16 passes all three. ALL CAUGHT.
3. **break_interactivity.py — emitted dependencyChain in node.**
   Extracts the literal function source from v16 + the real emitted
   EDGES/PROOFS, runs 6 chains in node: fermat {fermat,
   euclid-lemma, bezout}; sqrt2 {sqrt2, pythagoras, fta,
   euclid-lemma, bezout}; bezout {bezout, euclid-lemma, fta, fermat,
   sqrt2}; primes {primes}; fta {fta, euclid-lemma, bezout, sqrt2};
   sum {sum}. ALL CHAINS EXACT. (One correction during the test, my
   error not the code's: I first expected fta's chain to include
   fermat — it does not. Fermat depends on Euclid's lemma, not on
   FTA, and the walk from FTA reaches Euclid's lemma only in the
   prerequisite direction. The emitted function was right; the
   expectation was fixed and the reasoning is recorded in the script.)

## 9. Process notes (honest record)
- **ONE regeneration, no traps.** The Cycle 13 two-step anchor trap
  and the Cycle 14 manual-bump duplicate were not repeated: all model
  edits (Fermat + graph positions + VRF mint) were staged BEFORE the
  single regenerate_chain call; revision_history was never touched by
  hand; the anchor was never hand-edited. The only regenerate_chain
  refusal was my own first invocation without `--reason` (the tool
  requires one) — re-run with the reason, no state harmed.
- **Cycle 16 verdict notes:** see §1 (MN-BL-16 recorded; R11 fallback
  verified honest).
- **R13 calibration fix:** see §2.3 (6.5 → 6.1/6.7px/char; layout
  unchanged).
- **Inspector's "20 labels / 78px" claim:** did not reproduce (§2.3);
  recorded as not reproduced with the likely explanation, not
  silently dropped.
- **Earlier "2 crossings" figure for v15:** did not reproduce on the
  actual v15 base model (§2.3); the checker says 1 crossing for both
  v15 and v16 (the same MN-DEP-000011 line). The label defects are
  what the cycle fixed; the line crossing is unchanged and accepted.
- **No DOM interaction test was possible** (§2.4) — no headless
  browser on this VM. The strongest available checks were done
  (node --check, R14, the emitted-function node test) and the limit is
  stated plainly. The parent agent owns any live-browser check.
- **Repo workflow file read live** (see §10.2): the repo file at
  650e475 matches the local v15 file byte-for-byte EXCEPT one
  trailing newline (repo 3,739 bytes, no trailing newline; local
  3,740 bytes, trailing newline) — that is why their blob SHAs differ
  (repo a5d254cd…, local c1db5ab3…). The v15→v16 diff in §10.2 is
  computed against the REPO file.
- **Minor nit observed, not fixed (scope discipline):**
  `model/check_committed_html.py`'s docstring still says "Cycle 14:
  default output is v14" while the code default is v16 (updated in
  this cycle's v15→v16 refs). Docstring-only; the file works
  (FRESH on v16). Leave for a later cycle's tidy-up.
- **test_model.py is UNCHANGED in Cycle 16** (verified by diff
  against the Cycle 15 pack's full copy) — it is therefore NOT in the
  §10.1 push list. `check_committed_html.py` IS changed (v15 → v16
  default + usage line) and IS in the list.
- **Working files not pushed:** `cycle16-work/` (staging script,
  layout checkers, base snapshots, repo-workflow read) and
  `cycle16-break-scripts/` stay local-only, as in Cycles 13–15.
  The break-test scratch dir was removed after the runs.

## 10. Pending upload (NOT yet pushed — Gemini verifies first)

**Nothing in this section has been uploaded.** Per Jake's
no-upload-before-verification rule, the parent uploads ONCE after
Gemini verifies the evidence pack. Repo head stays 650e475 until
then. The workflow file goes via the GitHub web UI (GitHub Apps
cannot create `.github/workflows/*` files — 403, Cycle 8 lesson);
everything else goes via the connector push-files route.

### 10.1 Content paths to push (after verification)
- `model/mathnet-model-v1.json` (8 theorems; chain 103; 8 contributors)
- `model/chain-anchor.json`
- `model/generated-prototype-v16.html`
- `model/build_prototype.py` (proofCount, EDGES source +
  relationship, EDGE_POS retunes, steps 14 + 15, v16 refs)
- `model/test_prototype.py` (R12/R13/R14, v16 refs)
- `model/check_committed_html.py` (v16 default)
- `model/README.md` (Cycle 16 section)
- `lean-test/verify_pipeline.py` (EXPECTED_DECLS +=
  ZMod.pow_card_sub_one_eq_one, Cycle 16 self-label)
- `lean-test/test_verify_pipeline.py` (Fermat fixture line)
- `lean-test/leantest/Leantest/VerifyClassics.lean` (import
  Mathlib.FieldTheory.Finite.Basic, Fermat example + #print axioms,
  header "eight")
- `lean-test/runs/run-20261206T021246938187Z.json` (pipeline PASS
  run — MUST be committed with latest.json; T12c/T12f require the
  run record file on disk)
- `lean-test/runs/latest.json` (byte-identical to the run file)
- `backlog.md` (MN-BL-07 + MN-BL-09 + MN-BL-15 Cycle 16 updates,
  new MN-BL-16)
- `cycle-16-log.md` (this file)
- `cycle-16-evidence-pack.md` (the pack for Gemini's verification)

### 10.2 Workflow diff (v15 → v16) — pending, NOT yet pushed
Exact diff against the repo file at commit
650e4753e0c5aa61f95ac83467d35d4fd8b97e29 ("MATHNET Cycle 15:
committed prototype v15 (MN-BL-13)", 2026-12-06T01:52:03Z), read live
via the GitHub connector (blob SHA a5d254cd53a9d1f4d5443790994f53a35b19d206;
3,739 bytes — the local copy is identical except a trailing newline,
see §9). Apply this diff to the REPO file via the web UI, not to the
local copy.
**No-arg change (Gemini Cycle 17 verdict (e)1, verified TRUE on disk
— see §13.3):** the two suite calls no longer pass a filename, so the
workflow file never changes per cycle again. `test_prototype.py`
defaults to the current `generated-prototype-vN.html` (line 113) and
`check_committed_html.py` defaults to it too (line 32, CWD-independent
bare-filename fallback). Both were run with NO argument from the repo
root against v16 and PASS (test_prototype ALL CHECKS PASS;
check_committed_html FRESH).
```diff
--- a/.github/workflows/mathnet-ci.yml
+++ b/.github/workflows/mathnet-ci.yml
@@ -1,7 +1,7 @@
 # MATHNET CI gate (Cycle 8, backlog MN-BL-13; Cycle 10 hardening;
 # Cycle 12: suites are CWD-independent and the committed prototype
-# is v15 — Bézout's Identity admitted as theorem #7 in Cycle 15).
+# is v16 — Fermat's Little Theorem admitted as theorem #8 in Cycle 16).
 #
 # Runs on every push and every pull request:
 #   1. test_model.py            — model integrity (T1–T14), incl. the
 #                                revision-chain + external anchor checks
 #   2. test_verify_pipeline.py  — pipeline unit tests (71 in Cycle 10)
-#   3. test_prototype.py        — generated-HTML suite (R0–R11) on the
+#   3. test_prototype.py        — generated-HTML suite (R0–R14) on the
 #                                committed prototype
 #   4. check_committed_html.py  — committed HTML is fresh vs latest.json
 #   5. check_anchor_history.py  — the revision-chain anchor is pinned
@@ -65,8 +65,8 @@ jobs:
       - name: Set up Python 3.12
         uses: actions/setup-python@v5
         with:
           python-version: "3.12"

-      - name: Generated-HTML suite (R0–R11)
-        run: python3 model/test_prototype.py model/generated-prototype-v15.html
+      - name: Generated-HTML suite
+        run: python3 model/test_prototype.py

       - name: Committed HTML freshness
-        run: python3 model/check_committed_html.py model/generated-prototype-v15.html
+        run: python3 model/check_committed_html.py
```
(The step NAME is made generic ("Generated-HTML suite" — the R-range
dropped) so future cycles never touch this file for a suite rename.
The step-3 comment is updated R0–R11 → R0–R14. The exact new workflow
file text is saved at `/tmp/workflow-v16-noarg.txt` (3,739 bytes, built
from the repo file at 650e475). The full new workflow file is also in
the pack, PART 12.)
## 11. Open / blocked (unchanged unless noted)
- **MN-BL-16 (new, todo):** extend T13f relationship validation to
  theorem→concept edges (§1.1).
- **MN-BL-10 (todo):** Wave 2 gate — admitting a Level 4+ theorem
  will intentionally fail generator step 6 until Level 4+ pedagogical
  copy is added to the template. Do NOT build Level 4+ copy until
  Wave 2.
- **MN-BL-11 (blocked):** independent-party Lean re-run (who runs it).
- **MN-BL-14 (blocked):** Heath Vol. 3 Appendix 27, NOT ACCESSIBLE.
- **MN-BL-07 (done, partial):** only Book VI similarity theory
  (MN-PRF-000012, Pythagoras) remains unmodelled.
- **MN-BL-03 (blocked, 390px), MN-BL-08 (todo, accessibility,
  depends MN-BL-03), MN-BL-06 (todo, Mathlib doc URLs/DOI):**
  unchanged.
- **No DOM interaction test** for the Cycle 16 interactivity (§2.4)
  — parent agent owns any live-browser check.
- **Next Wave 1 candidate after Fermat:** per the Cycle 9 candidate
  list in the shared Doc — read it back before Cycle 17 (the next
  candidate is named there, not guessed here).
- **check_committed_html.py docstring nit** (§9) — leave for a later
  cycle's tidy-up.

## 12. Files changed in Cycle 16 (summary)
- `model/mathnet-model-v1.json` — Fermat admission + graph re-space;
  chain 92 → 103 (FIXED — was 104 at build time, §13); model SHA 3249ed3d180e…
- `model/chain-anchor.json` — new anchor (cumulative 18f05a21e96c; FIXED — was a706c9ca36af, §13)
- `model/generated-prototype-v16.html` — new, 107,613 bytes,
  SHA c14ee7d9d95ce834988f7cc5eceb857559f671e1bc133cca100f73ed4aba08de
- `model/build_prototype.py` — steps 14 + 15, proofCount, EDGES 7th/8th,
  EDGE_POS retunes, v16 refs
- `model/test_prototype.py` — R12/R13/R14, v16 refs
- `model/check_committed_html.py` — v16 default
- `model/README.md` — Cycle 16 section
- `lean-test/verify_pipeline.py` — 9th EXPECTED_DECLS entry, Cycle 16
  self-label
- `lean-test/test_verify_pipeline.py` — Fermat fixture line
- `lean-test/leantest/Leantest/VerifyClassics.lean` — Fermat example +
  #print axioms, header "eight"
- `lean-test/runs/run-20261206T021246938187Z.json` — new, PASS 26 checks
- `lean-test/runs/latest.json` — updated (byte-identical to the run file)
- `backlog.md` — MN-BL-07/09/15 updates + MN-BL-16
- `cycle-16-log.md` — this file
- `cycle-16-evidence-pack.md` — the pack for Gemini's verification
- `cycle16-work/` — staging script, layout checkers, base snapshots
  (local only, NOT pushed)
- `cycle16-break-scripts/` — 3 break scripts (local only, NOT pushed)

## 13. Pre-upload fix (Gemini Cycle 17 verdict, 6 Dec 2026 ~02:43–02:50am)

Gemini's Cycle 17 verdict (shared Doc, 6 Dec 2026 ~02:40am, fuller
second paste operative) required ONE fix BEFORE upload. Both pack
discrepancies were verified TRUE on disk first; neither was assumed.
NOTHING was pushed during this fix — repo head stays 650e475, no CI
run exists for Cycle 16, live artifact stays v15.

### 13.1 Discrepancy 1 — duplicate contributor: TRUE, fixed
The model added MN-CON-000009 ("Leonhard Euler", Switzerland,
1707–1783) when MN-CON-000003 ("Leonhard Euler", St. Petersburg
Academy) already existed from Step 1. References to MN-CON-000009
(grep of the model): MN-THM-000008 author, MN-PRF-000016 author,
MN-DEP-000016, MN-DEP-000017 — each `author` a LIST
`['MN-CON-000008', 'MN-CON-000009']` (Fermat + Euler co-authors).
Fix per the verdict's operative instruction (fuller paste, (a)
"Change requested before upload"): deduplicate MN-CON-000009 →
reuse MN-CON-000003. (The shorter paste's "do not delete, fix in a
future cycle" is superseded — nothing had been uploaded yet, so the
disk state could still be corrected before upload. The append-only
rule applies to UPLOADED records, not to unpushed disk state.)
Procedure (script `cycle16-work/fix_dedup.py`): rebuild the working
model as "Cycle 15 base + Cycle 16 edits, with the dedup applied",
restore the Cycle 15 chain (92 entries) / manifest / anchor, and
regenerate ONCE from the Cycle 15 base. The script repoints the 4
author lists to MN-CON-000003, drops the MN-CON-000009 record, and
strips the Cycle 16 history entries from the 5 changed records
(MN-PTH-000003 v5, MN-SRC-000008 v5, MN-THM-000006 v3, c-div v2,
c-contra v2 — verified each last entry's reason starts with
"Cycle 16:"). No tombstone needed: MN-CON-000009 never existed in
the Cycle 15 base, so the diff's removed=[]. Snapshots kept at
`cycle16-work/base-model-cycle16-prefix.json` +
`base-anchor-cycle16.json` (pre-fix model SHA `42e6eb60e0d9…`,
chain cumulative `a706c9ca36af`).
Why not a naive in-place edit + regenerate from the pre-fix model:
it would FAIL the CI anchor-history gate twice — Rule 3 (anchor
prev_* would point at the pre-fix chain `a706c9ca36af`, not the base
commit 650e475's `1030610da35e`) and Rule 4 (manifest counts are
high-water marks, so a contributor decrease 9→8 fails). The
rebuild-from-base + single-regeneration procedure is the only
gate-passing one.
Trap hit and recovered: the first regeneration's reason string named
"MN-CON-000009" and T4b walks EVERY string in the model (including
revision_history reasons), so T4b failed with missing MN-CON-000009.
Recovered by restoring model + anchor from the snapshots and
re-chaining once with a clean reason (no dangling record ids).
LESSON: a regeneration reason string must never name a record id
that does not exist in the model — T4b scans revision_history
reasons too.
Final regeneration: diff changed=[MN-PTH-000003, MN-SRC-000008,
MN-THM-000006, c-contra, c-div], added=[11 records], removed=[];
chain 92 → 103 entries, cumulative `1030610da35e` → `18f05a21e96c`,
model SHA `3249ed3d180e…`; anchor prev_* all equal the Cycle 15 base
anchor values (Rule 3 continuity verified); chain verify OK; anchor
OK. Counts now: 8 theorems, 16 proofs, 9 formal proofs, 10
verification runs, 17 dependencies (5 theorem→theorem), 26 sources,
**8 contributors**. 0 occurrences of MN-CON-000009 in the model.

### 13.2 Discrepancy 2 — log prose (§2.4 proofCount): TRUE, fixed
§2.4 said "Pythagoras 3, the rest 1" — actual model proofCounts:
primes 4, sqrt2 2, sum 3, pythagoras 3, rest 1. Fixed in the log prose
only (not the model, not the generator — `build_prototype.py`
(1 + len(alts)) computes the right counts dynamically).

### 13.3 Gemini (e)1 — no-arg CI workflow claim: TRUE, verified
Claim: `model/test_prototype.py` and `model/check_committed_html.py`
ALREADY default to the current `generated-prototype-vN.html` when
called with NO filename argument. Verified on disk + by running:
`test_prototype.py` line 113 defaults to
`_HERE / "generated-prototype-v16.html"`;
`check_committed_html.py` line 32 defaults to
`"generated-prototype-v16.html"` with a bare-filename fallback to the
script's own directory (CWD-independent). `python3
model/test_prototype.py` (no args, from the repo root) = ALL CHECKS
PASS; `python3 model/check_committed_html.py` (no args, from the repo
root) = FRESH. Exact new workflow text built at
`/tmp/workflow-v16-noarg.txt` (from the repo file at 650e475, read
live, 3,739 bytes — matches `cycle16-work/repo-workflow-v15.yml`
exactly; the local file differs only by one trailing newline):
header v15→v16 + 3-line note that suite calls are no-arg so the file
no longer changes per cycle; step-3 comment R0–R11→R0–R14; step name
"Generated-HTML suite (R0–R11)" → "Generated-HTML suite" (generic —
future cycles never touch it); both `run:` lines now no-arg
(`python3 model/test_prototype.py`,
`python3 model/check_committed_html.py`). The exact diff is in §10.2
and in the pack, PART 12.

### 13.4 Rebuild + re-verification (6 Dec 2026 ~02:47am)
Prototype rebuilt via `build_prototype.py` ONLY (never hand-edited):
rebuilt v16 is **BYTE-IDENTICAL** to the pre-fix v16 (SHA
`c14ee7d9d95ce834988f7cc5eceb857559f671e1bc133cca100f73ed4aba08de`,
107,613 bytes) — both contributor records are "Leonhard Euler", so
nothing visible changed; byte-diff vs pre-fix v16 = none.
- `test_model.py`: **313 PASS, 0 FAIL** (was 314 in Cycle 16 — the
  delta is exactly the removed contributor's per-record T10c line;
  no new tests added in this fix).
- `test_prototype.py`: **15 PASS (R0–R14)** on the rebuilt v16,
  incl. node --check OK.
- `test_verify_pipeline.py`: **71 OK**.
- `query_model.py`: QUERY OK (8 theorems, 17 edges, 5 tt).
- `check_committed_html.py`: FRESH.
- `regenerate_chain.py --verify-only`: chain OK (103) + anchor OK.
- `check_anchor_history.py` vs explicit Cycle 15 base: ANCHOR
  HISTORY OK (92→103, no count decreased).

### 13.5 Deliberate-break tests (dedup)
Reproduction script: `cycle16-work/break_dedup.py` (scratch copies
under /tmp, NOT in the repo; exit 0 = both cases held as expected).
- **Break A — dangling reference** (MN-THM-000008 author set back to
  include the dropped MN-CON-000009, re-chained): exactly 2 FAILs —
  T4b (missing MN-CON-000009) + T13b (author doesn't resolve). The
  dedup is load-bearing: any lingering reference to the dropped id
  fails the suite. PROVEN.
- **Break B — duplicate re-added** (a second "Leonhard Euler"
  contributor, id MN-CON-000009, re-added and Fermat's author
  repointed to it, properly re-chained): ALL TESTS PASS (314 PASS).
  PROVES the duplicate-name gap Gemini identified: no current test
  catches a duplicate contributor NAME (different id, same name).
  The duplicate-name guard is Cycle 17 scope, non-blocking per the
  verdict — NOT added in this fix.

### 13.6 Scope held
NOT added in this fix (Cycle 17 scope, non-blocking per the verdict):
the R12 zero-axiom guard, the R14 derived-proofCount guard, the
duplicate-contributor-name test. `test_model.py` is STILL unchanged
in Cycle 16, so it is still NOT in the §10.1 content list. The
pack was updated in place for the fix (PART 1 model, PART 2 anchor,
PART 12 pending workflow diff — now the no-arg version, PART 17 log,
PART 18 fresh suite outputs); PART 14 is unchanged (rebuilt v16 is
byte-identical). New pack SHA recorded in the pack assembly output.
NOTHING was pushed. No CI run exists for Cycle 16 yet.
````
## PART 18 — SUITE OUTPUTS (verbatim, fresh at pack time)
All run from the workspace root on 6 Dec 2026 ~02:55am GMT, after the pre-upload dedup fix's single regeneration + v16 rebuild. (The pipeline run's own stdout was captured at run time to cycle16-work/pipeline-16-stdout.txt; its tail is quoted below. The pipeline is NOT re-run for the pack — re-running would mint a new run file and move latest.json. The standalone pre-pipeline direct Lean check's log file was lost when /tmp was cleaned between sessions; the pipeline's own type-check of the same file — exit 0 in 104.2s, all 9 declarations, standard axioms only — is recorded in PART 11 and quoted below from the run record, not re-run.)
## PART 18 — test_model.py (T1–T14)

```
PASS T4a no duplicate IDs — 103 ids, 103 unique
PASS T4b every MN- reference resolves — missing: []
PASS T1 every edge has a resolvable source — 17 edges, 0 without a source
PASS T2 at least one theorem→theorem edge — 5 found: ['MN-DEP-000008', 'MN-DEP-000011', 'MN-DEP-000012', 'MN-DEP-000013', 'MN-DEP-000015']
PASS T3 two-source rule MN-THM-000001 (PROVED) — 5 independent parties: ['Euclid / Heath-Joyce edition', 'Euler / St. Petersburg Academy', 'Fürstenberg / American Mathematical Monthly', 'Mathlib community', 'ProofWiki community']
PASS T3 two-source rule MN-THM-000002 (PROVED) — 5 independent parties: ['Aristotle / Jenkinson translation', 'Aristotle / Loeb-Thomas edition', 'Corry / Tel Aviv University', 'Euclidean tradition / Heiberg edition', 'Mathlib community']
PASS T3 two-source rule MN-THM-000003 (PROVED) — 4 independent parties: ['Mathlib community', 'OpenStax / Strang & Herman', 'Oscar Levin / OpenMathBooks', 'UT Austin course text']
PASS T3 two-source rule MN-THM-000004 (PROVED) — 3 independent parties: ['Euclid / Heath-Joyce edition', 'Mathlib community', 'Todhunter edition (independent edition from Heath-Joyce)']
PASS T3 two-source rule MN-THM-000005 (PROVED) — 3 independent parties: ['Euclid / Heath-Joyce edition', 'Gauss', 'Mathlib community']
PASS T3 two-source rule MN-THM-000006 (PROVED) — 4 independent parties: ['Euclid / Heath-Joyce edition', 'Euclid / Heath-Perseus edition', 'Mathlib community', 'ProofWiki community']
PASS T3 two-source rule MN-THM-000007 (PROVED) — 4 independent parties: ['Mathlib community', 'ProofWiki community', 'University of Southampton (course material)', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000008 (PROVED) — 4 independent parties: ['Keith Conrad, University of Connecticut (course material)', 'Mathlib community', 'ProofWiki community', 'Wikipedia community']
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
PASS T5c no orphan proofs — orphans: []
PASS T6a MN-PRF-000001 dim3 present has a successful run, standard axioms — run MN-VRF-000001
PASS T6a MN-PRF-000005 dim3 present has a successful run, standard axioms — run MN-VRF-000002
PASS T6a MN-PRF-000007 dim3 present has a successful run, standard axioms — run MN-VRF-000003
PASS T6a MN-PRF-000010 dim3 present has a successful run, standard axioms — run MN-VRF-000004
PASS T6a MN-PRF-000013 dim3 present has a successful run, standard axioms — run MN-VRF-000007
PASS T6a MN-PRF-000014 dim3 present has a successful run, standard axioms — run MN-VRF-000008
PASS T6a MN-PRF-000015 dim3 present has a successful run, standard axioms — run MN-VRF-000009
PASS T6a MN-PRF-000016 dim3 present has a successful run, standard axioms — run MN-VRF-000010
PASS T6b MN-FML-000001 (proof MN-PRF-000001) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000002 (proof MN-PRF-000005) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000003 (proof MN-PRF-000007) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000004 (proof MN-PRF-000010) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000005 (proof MN-PRF-000010) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000006 (proof MN-PRF-000013) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000007 (proof MN-PRF-000014) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000008 (proof MN-PRF-000015) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000009 (proof MN-PRF-000016) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T7 no NQE / Theorem 8.7 as content — scope_note exclusion mention only
PASS T7b no theorem/proof record for NQE
PASS T8 AI-discovery claims require human review — bad: []
PASS T9a every status_source of MN-THM-000001 actually supports it — 5 sources all support MN-THM-000001
PASS T9a every status_source of MN-THM-000002 actually supports it — 5 sources all support MN-THM-000002
PASS T9a every status_source of MN-THM-000003 actually supports it — 4 sources all support MN-THM-000003
PASS T9a every status_source of MN-THM-000004 actually supports it — 4 sources all support MN-THM-000004
PASS T9a every status_source of MN-THM-000005 actually supports it — 4 sources all support MN-THM-000005
PASS T9a every status_source of MN-THM-000006 actually supports it — 4 sources all support MN-THM-000006
PASS T9a every status_source of MN-THM-000007 actually supports it — 4 sources all support MN-THM-000007
PASS T9a every status_source of MN-THM-000008 actually supports it — 4 sources all support MN-THM-000008
PASS T9a2 source MN-SRC-000001 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000002 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000003 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000004 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000005 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000006 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000007 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000008 supports_theorems reciprocated by each theorem's status_sources — 8 theorem(s) reciprocate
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
PASS T9b verified formal proof MN-FML-000001 has a passing MN-VRF — logs=['MN-VRF-000001'] latest=success
PASS T9b verified formal proof MN-FML-000002 has a passing MN-VRF — logs=['MN-VRF-000002'] latest=success
PASS T9b verified formal proof MN-FML-000003 has a passing MN-VRF — logs=['MN-VRF-000003'] latest=success
PASS T9b verified formal proof MN-FML-000004 has a passing MN-VRF — logs=['MN-VRF-000004'] latest=success
PASS T9b verified formal proof MN-FML-000005 has a passing MN-VRF — logs=['MN-VRF-000005'] latest=success
PASS T9b verified formal proof MN-FML-000006 has a passing MN-VRF — logs=['MN-VRF-000007'] latest=success
PASS T9b verified formal proof MN-FML-000007 has a passing MN-VRF — logs=['MN-VRF-000008'] latest=success
PASS T9b verified formal proof MN-FML-000008 has a passing MN-VRF — logs=['MN-VRF-000009'] latest=success
PASS T9b verified formal proof MN-FML-000009 has a passing MN-VRF — logs=['MN-VRF-000010'] latest=success
PASS T9c MN-PRF-000001 formalisation belongs to this proof — formal proof MN-FML-000001 proof_id=MN-PRF-000001
PASS T9c MN-PRF-000005 formalisation belongs to this proof — formal proof MN-FML-000002 proof_id=MN-PRF-000005
PASS T9c MN-PRF-000007 formalisation belongs to this proof — formal proof MN-FML-000003 proof_id=MN-PRF-000007
PASS T9c MN-PRF-000010 formalisation belongs to this proof — formal proof MN-FML-000004 proof_id=MN-PRF-000010
PASS T9c MN-PRF-000013 formalisation belongs to this proof — formal proof MN-FML-000006 proof_id=MN-PRF-000013
PASS T9c MN-PRF-000014 formalisation belongs to this proof — formal proof MN-FML-000007 proof_id=MN-PRF-000014
PASS T9c MN-PRF-000015 formalisation belongs to this proof — formal proof MN-FML-000008 proof_id=MN-PRF-000015
PASS T9c MN-PRF-000016 formalisation belongs to this proof — formal proof MN-FML-000009 proof_id=MN-PRF-000016
PASS T10a manifest count matches theorems — manifest=8 actual=8
PASS T10b theorems ids contiguous from 1 (deletion breaks this) — ids=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008']
PASS T10a manifest count matches proofs — manifest=16 actual=16
PASS T10b proofs ids contiguous from 1 (deletion breaks this) — ids=['MN-PRF-000001', 'MN-PRF-000002', 'MN-PRF-000003', 'MN-PRF-000004', 'MN-PRF-000005', 'MN-PRF-000006', 'MN-PRF-000007', 'MN-PRF-000008', 'MN-PRF-000009', 'MN-PRF-000010', 'MN-PRF-000011', 'MN-PRF-000012', 'MN-PRF-000013', 'MN-PRF-000014', 'MN-PRF-000015', 'MN-PRF-000016']
PASS T10a manifest count matches formal_proofs — manifest=9 actual=9
PASS T10b formal_proofs ids contiguous from 1 (deletion breaks this) — ids=['MN-FML-000001', 'MN-FML-000002', 'MN-FML-000003', 'MN-FML-000004', 'MN-FML-000005', 'MN-FML-000006', 'MN-FML-000007', 'MN-FML-000008', 'MN-FML-000009']
PASS T10a manifest count matches verification_runs — manifest=10 actual=10
PASS T10b verification_runs ids contiguous from 1 (deletion breaks this) — ids=['MN-VRF-000001', 'MN-VRF-000002', 'MN-VRF-000003', 'MN-VRF-000004', 'MN-VRF-000005', 'MN-VRF-000006', 'MN-VRF-000007', 'MN-VRF-000008', 'MN-VRF-000009', 'MN-VRF-000010']
PASS T10a manifest count matches sources — manifest=26 actual=26
PASS T10b sources ids contiguous from 1 (deletion breaks this) — ids=['MN-SRC-000001', 'MN-SRC-000002', 'MN-SRC-000003', 'MN-SRC-000004', 'MN-SRC-000005', 'MN-SRC-000006', 'MN-SRC-000007', 'MN-SRC-000008', 'MN-SRC-000009', 'MN-SRC-000010', 'MN-SRC-000011', 'MN-SRC-000012', 'MN-SRC-000013', 'MN-SRC-000014', 'MN-SRC-000015', 'MN-SRC-000016', 'MN-SRC-000017', 'MN-SRC-000018', 'MN-SRC-000019', 'MN-SRC-000020', 'MN-SRC-000021', 'MN-SRC-000022', 'MN-SRC-000023', 'MN-SRC-000024', 'MN-SRC-000025', 'MN-SRC-000026']
PASS T10a manifest count matches dependencies — manifest=17 actual=17
PASS T10b dependencies ids contiguous from 1 (deletion breaks this) — ids=['MN-DEP-000001', 'MN-DEP-000002', 'MN-DEP-000003', 'MN-DEP-000004', 'MN-DEP-000005', 'MN-DEP-000006', 'MN-DEP-000007', 'MN-DEP-000008', 'MN-DEP-000009', 'MN-DEP-000010', 'MN-DEP-000011', 'MN-DEP-000012', 'MN-DEP-000013', 'MN-DEP-000014', 'MN-DEP-000015', 'MN-DEP-000016', 'MN-DEP-000017']
PASS T10a manifest count matches contributors — manifest=8 actual=8
PASS T10b contributors ids contiguous from 1 (deletion breaks this) — ids=['MN-CON-000001', 'MN-CON-000002', 'MN-CON-000003', 'MN-CON-000004', 'MN-CON-000005', 'MN-CON-000006', 'MN-CON-000007', 'MN-CON-000008']
PASS T10a manifest count matches pathways — manifest=3 actual=3
PASS T10b pathways ids contiguous from 1 (deletion breaks this) — ids=['MN-PTH-000001', 'MN-PTH-000002', 'MN-PTH-000003']
PASS T10a manifest count matches concepts — manifest=5 actual=5
PASS T10a manifest count matches ai_agents — manifest=1 actual=1
PASS T10b ai_agents ids contiguous from 1 (deletion breaks this) — ids=['MN-AGT-000001']
PASS T10c revision_history of MN-THM-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000002 contiguous from 1 — versions=[1, 2, 3, 4, 5]
PASS T10c revision_history of MN-THM-000003 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-THM-000004 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-THM-000005 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-THM-000006 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-THM-000007 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000008 contiguous from 1 — versions=[1]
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
PASS T10c revision_history of MN-PRF-000012 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000013 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-PRF-000014 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000015 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000016 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000006 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000007 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000008 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000009 contiguous from 1 — versions=[1]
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
PASS T10c revision_history of MN-SRC-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000006 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000007 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000008 contiguous from 1 — versions=[1, 2, 3, 4, 5]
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
PASS T10c revision_history of MN-CON-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000006 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000007 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000008 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PTH-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PTH-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PTH-000003 contiguous from 1 — versions=[1, 2, 3, 4, 5]
PASS T10c revision_history of c-prime contiguous from 1 — versions=[1]
PASS T10c revision_history of c-div contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of c-contra contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of c-induct contiguous from 1 — versions=[1]
PASS T10c revision_history of c-right contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-AGT-000001 contiguous from 1 — versions=[1]
PASS T10d revision_chain recomputes (hash chain over current versions) — 103 entries, 103 records
PASS T10f chain anchor matches the model (tip + cumulative tip + length + model SHA + manifest counts) — anchor tip=5dda97330319 model tip=5dda97330319 anchor cumulative=18f05a21e96c current=18f05a21e96c anchor model sha=3249ed3d180e current=3249ed3d180e
PASS T10e dated tombstone for the intentional NQE 8.7 removal — 1 tombstone(s)
PASS T10g anchor pins tombstones + environment hashes, tombstone count and per-tombstone hashes — anchor tombstones=3f7472b17ed6 current=3f7472b17ed6 anchor env=0086cad2083e current=0086cad2083e anchor count=1 actual=1 anchor tombstone_hashes=['64ef62fe'] current=['64ef62fe']
PASS T11a publication_reference of MN-THM-000001 resolves to MN-SRC keys with URLs — ['MN-SRC-000001']
PASS T11a publication_reference of MN-THM-000002 resolves to MN-SRC keys with URLs — ['MN-SRC-000004', 'MN-SRC-000005', 'MN-SRC-000015']
PASS T11a publication_reference of MN-THM-000003 resolves to MN-SRC keys with URLs — ['MN-SRC-000009', 'MN-SRC-000013', 'MN-SRC-000014']
PASS T11a publication_reference of MN-THM-000004 resolves to MN-SRC keys with URLs — ['MN-SRC-000002', 'MN-SRC-000003']
PASS T11a publication_reference of MN-THM-000005 resolves to MN-SRC keys with URLs — ['MN-SRC-000016', 'MN-SRC-000017', 'MN-SRC-000018']
PASS T11a publication_reference of MN-THM-000006 resolves to MN-SRC keys with URLs — ['MN-SRC-000017', 'MN-SRC-000019']
PASS T11a publication_reference of MN-THM-000007 resolves to MN-SRC keys with URLs — ['MN-SRC-000021', 'MN-SRC-000022', 'MN-SRC-000023']
PASS T11a publication_reference of MN-THM-000008 resolves to MN-SRC keys with URLs — ['MN-SRC-000024', 'MN-SRC-000025', 'MN-SRC-000026']
PASS T11b MN-PRF-000003 peer-reviewed 'present' backed by a qualifying source — ref=MN-SRC-000007 source_type=peer_reviewed_journal
PASS T12a latest.json exists and parses
PASS T12b latest.json result is PASS/FAIL/ERROR — result=PASS
PASS T12c latest.json run_file exists in runs/ — run_file=run-20261206T021246938187Z.json
PASS T12d latest.json run_finished_utc is a valid ISO timestamp — run_finished_utc=2026-12-06T02:12:46.938060+00:00
PASS T12e latest.json verify_file_sha256 == model pin == on-disk file hash — latest=faa1d8386c58 model=faa1d8386c58 disk=faa1d8386c58
PASS T12e latest.json test_file_sha256 == model pin == on-disk file hash — latest=6aba60dad635 model=6aba60dad635 disk=6aba60dad635
PASS T12f latest.json is byte-identical to runs/<run_file> on disk — run file sha=12753283bbd7 latest sha=12753283bbd7
PASS T12g latest.json OBSERVED lean_toolchain / mathlib_rev match the model pins — observed toolchain=leanprover/lean4:v4.36.0 mathlib=fc4f59e577fe pinned toolchain=4.36.0 model toolchain=4.36.0 model mathlib=fc4f59e577fe
PASS T13a theorem statements non-empty and distinct — 8 statements, 8 distinct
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
PASS T13f theorem→theorem MN-DEP relationships are valid spec §3.2.6 values — 5 theorem→theorem edges, relationships valid
PASS T13f no duplicate theorem→theorem (from_id, to_id) edges — 5 edges, all distinct
PASS T13f theorem→theorem dependency graph is acyclic (no A -> B -> A, no self-loop A -> A) — 5 edges, acyclic
PASS T13f MN-THM-000001 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000001 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000002 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000004', 'MN-THM-000005'] edges=['MN-THM-000004', 'MN-THM-000005']
PASS T13f MN-THM-000002 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000003 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000003 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000004 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000004 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000002'] edges=['MN-THM-000002']
PASS T13f MN-THM-000005 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000006'] edges=['MN-THM-000006']
PASS T13f MN-THM-000005 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000002'] edges=['MN-THM-000002']
PASS T13f MN-THM-000006 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000007'] edges=['MN-THM-000007']
PASS T13f MN-THM-000006 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000005', 'MN-THM-000008'] edges=['MN-THM-000005', 'MN-THM-000008']
PASS T13f MN-THM-000007 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000007 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000006'] edges=['MN-THM-000006']
PASS T13f MN-THM-000008 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000006'] edges=['MN-THM-000006']
PASS T13f MN-THM-000008 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T14 formal_proofs mathlib_declaration == VerifyClassics.lean #print axioms declarations — lean=['EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two', 'Finset.sum_range_id', 'Int.gcd_eq_gcd_ab', 'Nat.Prime.dvd_mul', 'Nat.infinite_setOfPred_prime', 'Nat.primeFactorsList_unique', 'ZMod.pow_card_sub_one_eq_one', 'irrational_sqrt_two', 'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero'] model=['EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two', 'Finset.sum_range_id', 'Int.gcd_eq_gcd_ab', 'Nat.Prime.dvd_mul', 'Nat.infinite_setOfPred_prime', 'Nat.primeFactorsList_unique', 'ZMod.pow_card_sub_one_eq_one', 'irrational_sqrt_two', 'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero']

RESULT: ALL TESTS PASS
```
## PART 18 — build_prototype.py (v16 build, incl. internal suite)

```
  [skip SHORT_LABEL: already applied]
Back-nav fix (§19.1) confirmed present in template — not re-applied.
  [skip card MN id: already applied]
  [skip detail MN id: already applied]
v6 fixes confirmed in generated output (scroll restoration + evidence wrap).
v7 fix confirmed in generated output (lean code block wrap).
WROTE generated-prototype-v16.html.tmp (107613 bytes; 106515 chars)
Checks:
  MN ids present: 8 / 8
  theorem->theorem edge present: True
  'NQE' mentions: 0 | 'Theorem 8.7' mentions: 0
  back-nav fix present: True
  detailOrigin occurrences: 5
MATHNET generated-HTML code/data test suite — MN-BL-02 (Cycle 4)
  html=generated-prototype-v16.html.tmp model=/home/hatch/workspace/commercial/mathnet/model/mathnet-model-v1.json
PASS R0 PROOFS/CONCEPTS/EDGES parse as JSON — proofs=list concepts=list edges=list
PASS R1 theorem count matches the model, MN- IDs match the model — 8 proofs, mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008'], model=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008']
PASS R2 0 forbidden strings (NQE / Theorem 8.7 / Jensen, case-insensitive) — counts={'NQE': 0, 'Theorem 8.7': 0, 'Jensen': 0}
PASS R3 edges count matches model, all endpoints resolve — 17 edges in page, 17 in model, unresolved=[]
PASS R3b theorem->theorem edge sqrt2 -> pythagoras present — model theorem->theorem edges=5
PASS R4 evidence 5 rows per proof, labels + values match model — 8 proofs x 5 rows, values match model
PASS R5 back-nav + scroll-restoration code present (code-presence only, not a rendering check) — 11 needles present
PASS R6 lean code-block wrapping CSS present (.term pre) (code-presence only) — rule=found
PASS R6b evidence-cell wrapping CSS present (td.note) (code-presence only) — rule=found
PASS R7 footer model counts match the model — footer=('8', '16', '17', '5', '9', '10') expected=(8, 16, 17, 5, 9, 10); 'Data model:' paragraphs=1 (must be 1)
PASS R8 LEVELS visit arrays + POS (parsed) contain all theorem legacy ids — POS ids=['bezout', 'euclid-lemma', 'fermat', 'fta', 'primes', 'pythagoras', 'sqrt2', 'sum'] visit ids=['bezout', 'euclid-lemma', 'fermat', 'fta', 'primes', 'pythagoras', 'sqrt2', 'sum'] legacy=['bezout', 'euclid-lemma', 'fermat', 'fta', 'primes', 'pythagoras', 'sqrt2', 'sum']
PASS R8b no duplicate MN- IDs or proof ids — mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008']
PASS R9 footer latest Lean re-run matches latest.json exactly (result + run file + run_finished_utc + sha prefix; banner iff FAIL/ERROR with result + timestamp + wording; FAIL banner only when no proof still claims verified and no formalised proof's dim3 is still present; footer note iff not PASS) — footer shows PASS — run-20261206T021246938187Z.json (2026-12-06T02:12:46.938060+00:00, sha faa1d8386c58…); banner absent with result wording; footer note absent as required for PASS
PASS R10 checkTag matches the model (lean iff formal Lean verification present, else none) — 8 proofs, checkTag derived from dim3
PASS R11 emitted JavaScript parses (node --check on <script> + JSON parse of data blocks) — node --check OK (1 script block(s))
PASS R12 hero + Lean Centre copy derived from the model (counts, VerifyClassics examples, axiom audit, run date) — 8 theorems, 8 formalised, 9 formal proofs
PASS R13 graph geometry at default zoom (labels in viewBox, no label overlap, no label on node, edge labels clear) — 26 label boxes, 17 edge labels
PASS R14 graph interactivity present (hover preview data + div, edge source + relationship, drag/highlight handlers) — 8 PROOFS with proofCount, 17 EDGES with source + relationship

RESULT: ALL CHECKS PASS
SHIPPED generated-prototype-v16.html
Generated-HTML test suite (MN-BL-02) PASS on generated output.
```
## PART 18 — test_prototype.py (R0–R14, v16)

```
MATHNET generated-HTML code/data test suite — MN-BL-02 (Cycle 4)
  html=model/generated-prototype-v16.html model=/home/hatch/workspace/commercial/mathnet/model/mathnet-model-v1.json
PASS R0 PROOFS/CONCEPTS/EDGES parse as JSON — proofs=list concepts=list edges=list
PASS R1 theorem count matches the model, MN- IDs match the model — 8 proofs, mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008'], model=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008']
PASS R2 0 forbidden strings (NQE / Theorem 8.7 / Jensen, case-insensitive) — counts={'NQE': 0, 'Theorem 8.7': 0, 'Jensen': 0}
PASS R3 edges count matches model, all endpoints resolve — 17 edges in page, 17 in model, unresolved=[]
PASS R3b theorem->theorem edge sqrt2 -> pythagoras present — model theorem->theorem edges=5
PASS R4 evidence 5 rows per proof, labels + values match model — 8 proofs x 5 rows, values match model
PASS R5 back-nav + scroll-restoration code present (code-presence only, not a rendering check) — 11 needles present
PASS R6 lean code-block wrapping CSS present (.term pre) (code-presence only) — rule=found
PASS R6b evidence-cell wrapping CSS present (td.note) (code-presence only) — rule=found
PASS R7 footer model counts match the model — footer=('8', '16', '17', '5', '9', '10') expected=(8, 16, 17, 5, 9, 10); 'Data model:' paragraphs=1 (must be 1)
PASS R8 LEVELS visit arrays + POS (parsed) contain all theorem legacy ids — POS ids=['bezout', 'euclid-lemma', 'fermat', 'fta', 'primes', 'pythagoras', 'sqrt2', 'sum'] visit ids=['bezout', 'euclid-lemma', 'fermat', 'fta', 'primes', 'pythagoras', 'sqrt2', 'sum'] legacy=['bezout', 'euclid-lemma', 'fermat', 'fta', 'primes', 'pythagoras', 'sqrt2', 'sum']
PASS R8b no duplicate MN- IDs or proof ids — mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008']
PASS R9 footer latest Lean re-run matches latest.json exactly (result + run file + run_finished_utc + sha prefix; banner iff FAIL/ERROR with result + timestamp + wording; FAIL banner only when no proof still claims verified and no formalised proof's dim3 is still present; footer note iff not PASS) — footer shows PASS — run-20261206T021246938187Z.json (2026-12-06T02:12:46.938060+00:00, sha faa1d8386c58…); banner absent with result wording; footer note absent as required for PASS
PASS R10 checkTag matches the model (lean iff formal Lean verification present, else none) — 8 proofs, checkTag derived from dim3
PASS R11 emitted JavaScript parses (node --check on <script> + JSON parse of data blocks) — node --check OK (1 script block(s))
PASS R12 hero + Lean Centre copy derived from the model (counts, VerifyClassics examples, axiom audit, run date) — 8 theorems, 8 formalised, 9 formal proofs
PASS R13 graph geometry at default zoom (labels in viewBox, no label overlap, no label on node, edge labels clear) — 26 label boxes, 17 edge labels
PASS R14 graph interactivity present (hover preview data + div, edge source + relationship, drag/highlight handlers) — 8 PROOFS with proofCount, 17 EDGES with source + relationship

RESULT: ALL CHECKS PASS
```
## PART 18 — query_model.py

```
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

Totals: 8 theorems, 17 edges, 5 theorem→theorem edge(s)
QUERY OK: complete correct list for all 8 theorems and all 17 edges.
```
## PART 18 — check_committed_html.py (v16)

```
latest.json: PASS — run-20261206T021246938187Z.json (2026-12-06T02:12:46.938060+00:00)
MATHNET generated-HTML code/data test suite — MN-BL-02 (Cycle 4)
  html=/home/hatch/workspace/commercial/mathnet/model/generated-prototype-v16.html model=/home/hatch/workspace/commercial/mathnet/model/mathnet-model-v1.json
PASS R0 PROOFS/CONCEPTS/EDGES parse as JSON — proofs=list concepts=list edges=list
PASS R1 theorem count matches the model, MN- IDs match the model — 8 proofs, mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008'], model=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008']
PASS R2 0 forbidden strings (NQE / Theorem 8.7 / Jensen, case-insensitive) — counts={'NQE': 0, 'Theorem 8.7': 0, 'Jensen': 0}
PASS R3 edges count matches model, all endpoints resolve — 17 edges in page, 17 in model, unresolved=[]
PASS R3b theorem->theorem edge sqrt2 -> pythagoras present — model theorem->theorem edges=5
PASS R4 evidence 5 rows per proof, labels + values match model — 8 proofs x 5 rows, values match model
PASS R5 back-nav + scroll-restoration code present (code-presence only, not a rendering check) — 11 needles present
PASS R6 lean code-block wrapping CSS present (.term pre) (code-presence only) — rule=found
PASS R6b evidence-cell wrapping CSS present (td.note) (code-presence only) — rule=found
PASS R7 footer model counts match the model — footer=('8', '16', '17', '5', '9', '10') expected=(8, 16, 17, 5, 9, 10); 'Data model:' paragraphs=1 (must be 1)
PASS R8 LEVELS visit arrays + POS (parsed) contain all theorem legacy ids — POS ids=['bezout', 'euclid-lemma', 'fermat', 'fta', 'primes', 'pythagoras', 'sqrt2', 'sum'] visit ids=['bezout', 'euclid-lemma', 'fermat', 'fta', 'primes', 'pythagoras', 'sqrt2', 'sum'] legacy=['bezout', 'euclid-lemma', 'fermat', 'fta', 'primes', 'pythagoras', 'sqrt2', 'sum']
PASS R8b no duplicate MN- IDs or proof ids — mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008']
PASS R9 footer latest Lean re-run matches latest.json exactly (result + run file + run_finished_utc + sha prefix; banner iff FAIL/ERROR with result + timestamp + wording; FAIL banner only when no proof still claims verified and no formalised proof's dim3 is still present; footer note iff not PASS) — footer shows PASS — run-20261206T021246938187Z.json (2026-12-06T02:12:46.938060+00:00, sha faa1d8386c58…); banner absent with result wording; footer note absent as required for PASS
PASS R10 checkTag matches the model (lean iff formal Lean verification present, else none) — 8 proofs, checkTag derived from dim3
PASS R11 emitted JavaScript parses (node --check on <script> + JSON parse of data blocks) — node --check OK (1 script block(s))
PASS R12 hero + Lean Centre copy derived from the model (counts, VerifyClassics examples, axiom audit, run date) — 8 theorems, 8 formalised, 9 formal proofs
PASS R13 graph geometry at default zoom (labels in viewBox, no label overlap, no label on node, edge labels clear) — 26 label boxes, 17 edge labels
PASS R14 graph interactivity present (hover preview data + div, edge source + relationship, drag/highlight handlers) — 8 PROOFS with proofCount, 17 EDGES with source + relationship

RESULT: ALL CHECKS PASS
RESULT: FRESH — model/generated-prototype-v16.html matches the model and latest.json.
```
## PART 18 — regenerate_chain.py --verify-only

```
chain (Cycle 8 (10 collections)): OK — 103 entries verify
anchor: OK — tip=5dda97330319 model tip=5dda97330319 cumulative=18f05a21e96c model cumulative=18f05a21e96c tombstones=3f7472b17ed6 env=0086cad2083e tombstone_count=1
```
## PART 18 — check_anchor_history.py (no-arg, local — expected FAIL)

```
FAIL base ref 'HEAD~1' is not in this clone's git history — the checkout is too shallow to verify anchor history (use fetch-depth: 0 in CI, or pass --base-model/--base-anchor explicitly). History rules NOT skipped silently.
```
## PART 18 — check_anchor_history.py (--base-model/--base-anchor, Cycle 15 base)

```
base=HEAD~1 model_changed=True anchor_changed=True chain_length=92->103
RESULT: ANCHOR HISTORY OK — anchor pins the HEAD model, continuity holds, no count decreased
```
## PART 18 — test_verify_pipeline.py (71 tests; unittest writes to stderr)

```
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
test_classical_axiom_regression_into_rfl_decl_fails (__main__.TestPerDeclMaxAxiomGate.test_classical_axiom_regression_into_rfl_decl_fails) ... ok
test_current_map_passes_max_gate (__main__.TestPerDeclMaxAxiomGate.test_current_map_passes_max_gate) ... ok
test_empty_axiom_map_fails_max_gate (__main__.TestPerDeclMaxAxiomGate.test_empty_axiom_map_fails_max_gate) ... ok
test_empty_max_map_with_axioms_fails (__main__.TestPerDeclMaxAxiomGate.test_empty_max_map_with_axioms_fails) ... ok
test_exact_match_is_not_a_gate (__main__.TestPerDeclMaxAxiomGate.test_exact_match_is_not_a_gate) ... ok
test_forbidden_axiom_fails_max_gate (__main__.TestPerDeclMaxAxiomGate.test_forbidden_axiom_fails_max_gate) ... ok
test_future_propext_free_map_passes (__main__.TestPerDeclMaxAxiomGate.test_future_propext_free_map_passes) ... ok
test_global_subset_gate_is_gone (__main__.TestPerDeclMaxAxiomGate.test_global_subset_gate_is_gone) ... ok
test_known_declarations_all_have_explicit_bounds (__main__.TestPerDeclMaxAxiomGate.test_known_declarations_all_have_explicit_bounds) ... ok
test_no_silent_default_max_in_step_4 (__main__.TestPerDeclMaxAxiomGate.test_no_silent_default_max_in_step_4) ... ok
test_propext_regression_into_sum_first_three_fails (__main__.TestPerDeclMaxAxiomGate.test_propext_regression_into_sum_first_three_fails) ... ok
test_quot_sound_regression_into_add_comm_fails (__main__.TestPerDeclMaxAxiomGate.test_quot_sound_regression_into_add_comm_fails) ... ok
test_unknown_declaration_has_no_silent_default_max (__main__.TestPerDeclMaxAxiomGate.test_unknown_declaration_has_no_silent_default_max) ... ok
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
Ran 71 tests in 2.043s

OK
```
## PART 18 — Lean pipeline run (verify_pipeline.py stdout, tail)

```
MATHNET Lean verification pipeline — Cycle 16 (Step 2, v6)
  PASS verify_file_path_resolves 'lean-test/leantest/Leantest/VerifyClassics.lean' (repo-relative)
  PASS test_file_path_resolves 'lean-test/Test.lean' (repo-relative)
  PASS formal_proofs_carry_lean_declarations mathlib_declaration values: ['Nat.infinite_setOfPred_prime', 'irrational_sqrt_two', 'Finset.sum_range_id', 'EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two', 'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero', 'Nat.primeFactorsList_unique', 'Nat.Prime.dvd_mul', 'Int.gcd_eq_gcd_ab', 'ZMod.pow_card_sub_one_eq_one']
  PASS verify_file_sha256_matches_model faa1d8386c58… vs pinned faa1d8386c58…
  PASS lean_toolchain_matches_model 'leanprover/lean4:v4.36.0' vs pinned 'leanprover/lean4:v4.36.0'
  PASS mathlib_rev_matches_model fc4f59e577fe… vs pinned fc4f59e577fe…
  PASS test_file_sha256_matches_model 6aba60dad635… vs pinned 6aba60dad635…
  PASS olean_cache_present 2 expected .olean files present
  PASS no_sorry_in_verify_file hits=[]
  PASS no_sorry_in_test_file hits=[]
  PASS verifyclassics_exit_0 exit=0 duration=104.2s
  PASS axioms_parse parsed 9 declarations
  PASS axioms_every_declaration_has_explicit_max_bound 9 declarations, all with explicit max bounds
  PASS axioms_Nat.infinite_setOfPred_prime_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['Classical.choice', 'Quot.sound', 'propext']
  PASS axioms_irrational_sqrt_two_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['Classical.choice', 'Quot.sound', 'propext']
  PASS axioms_Finset.sum_range_id_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['Classical.choice', 'Quot.sound', 'propext']
  PASS axioms_EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['Classical.choice', 'Quot.sound', 'propext']
  PASS axioms_norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['Classical.choice', 'Quot.sound', 'propext']
  PASS axioms_Nat.primeFactorsList_unique_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['Classical.choice', 'Quot.sound', 'propext']
  PASS axioms_Nat.Prime.dvd_mul_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['Classical.choice', 'Quot.sound', 'propext']
  PASS axioms_Int.gcd_eq_gcd_ab_within_max got=['propext', 'Quot.sound'] max=['Classical.choice', 'Quot.sound', 'propext']
  PASS axioms_ZMod.pow_card_sub_one_eq_one_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['Classical.choice', 'Quot.sound', 'propext']
  PASS axioms_all_expected_present found=9 expected=9
  PASS test_lean_exit_0 exit=0 duration=1.1s
  PASS test_axioms_parse parsed 4 declarations
  PASS test_axioms_within_max axioms={'three_dvd_twelve': ['propext'], 'two_plus_two': [], 'add_comm_example': [], 'sum_first_three': []} violations={} max_bounds={'two_plus_two': [], 'three_dvd_twelve': ['propext'], 'add_comm_example': [], 'sum_first_three': []} (documented expectations, not a gate: {'two_plus_two': [], 'three_dvd_twelve': ['propext'], 'add_comm_example': [], 'sum_first_three': []})

Run record: /home/hatch/workspace/commercial/mathnet/lean-test/runs/run-20261206T021246938187Z.json (sha256 12753283bbd7…) + latest.json
RESULT: PASS (pass) — 26 checks, 0 failures: []
```
## PART 18 — Direct Lean type-check (recorded #print axioms output from the pipeline run record — exit 0 in 104.2s)

```
'Nat.infinite_setOfPred_prime' depends on axioms: [propext, Classical.choice, Quot.sound]
'irrational_sqrt_two' depends on axioms: [propext, Classical.choice, Quot.sound]
'Finset.sum_range_id' depends on axioms: [propext, Classical.choice, Quot.sound]
'EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'Nat.primeFactorsList_unique' depends on axioms: [propext, Classical.choice, Quot.sound]
'Nat.Prime.dvd_mul' depends on axioms: [propext, Classical.choice, Quot.sound]
'Int.gcd_eq_gcd_ab' depends on axioms: [propext, Quot.sound]
'ZMod.pow_card_sub_one_eq_one' depends on axioms: [propext, Classical.choice, Quot.sound]
```
## PART 18 — Graph layout verification (cycle16-work/verify_layout.py — PIL + DejaVu metrics, real generator data)

```
TOTAL: 0 problems (26 label boxes, 13 nodes)
  EDGE-CROSS MN-DEP-000011 sqrt2->fta passes 0px from node bezout (r=30) at (545,300)
EDGE-CROSSINGS: 1
EDGE-LABEL-OVERLAPS: 0
KNOWN RESIDUAL (accepted): EDGE-CROSS MN-DEP-000011 sqrt2->fta passes 0px from node bezout (r=30) at (545,300)
GRAND TOTAL (excl. known residual): 0 problems
```
## PART 19 — DELIBERATE-BREAK TEST SCRIPTS (in full)
## PART 19 — break_fermat.py

```python
#!/usr/bin/env python3
"""MATHNET Cycle 16 break test 1 — Fermat's Little Theorem admission.

Proves the Fermat admission (MN-THM-000008 / MN-FML-000009 /
MN-VRF-000010) is genuinely gated, the same way Cycles 14/15 proved
Euclid's Lemma and Bézout's Identity: a wrong-declaration or
wrong-axiom variant must FAIL. Three variants (the real model and
the real Lean file are never touched):

  Variant A (wrong declaration): FML-000009 mathlib_declaration ->
             "ZMod.pow_card_sub_one_eq_one_fake". Expected: T14 FAILs
             (the model declaration is not among the declarations
             VerifyClassics.lean prints axioms for).
  Variant B (wrong axiom): FML-000009 axioms_used += "sorryAx".
             Expected: T6b FAILs naming MN-FML-000009 (axioms must be
             a subset of the standard axioms).
  Variant C (pipeline gate, function level): feed
             verify_pipeline.test_axioms_within_max a fabricated axiom
             map in which ZMod.pow_card_sub_one_eq_one reports
             sorryAx. Expected: (False, violations naming the
             declaration). Positive control: the real parsed axioms
             pass the gate.

Exit 0 = all three variants CAUGHT. Exit 1 = a variant slipped
through. A T10 chain-hash failure on the mutated record is an
EXPECTED side effect (the revision chain pins record hashes).
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
REAL_MODEL = HERE / "model" / "mathnet-model-v1.json"
TEST_MODEL = HERE / "model" / "test_model.py"
SCRATCH = HERE / "cycle16-break-scratch-admission"


def fresh_tree():
    if SCRATCH.exists():
        shutil.rmtree(SCRATCH)
    (SCRATCH / "model").mkdir(parents=True)
    (SCRATCH / "lean-test").symlink_to(HERE / "lean-test",
                                       target_is_directory=True)
    (SCRATCH / "model" / "chain-anchor.json").symlink_to(
        HERE / "model" / "chain-anchor.json")
    return SCRATCH / "model" / "mathnet-model-v1.json"


def run_suite(model_path):
    out = subprocess.run(
        [sys.executable, str(TEST_MODEL), str(model_path)],
        capture_output=True, text=True, cwd=str(HERE))
    fails = [ln[5:] for ln in out.stdout.splitlines()
             if ln.startswith("FAIL ")]
    passes = [ln[5:] for ln in out.stdout.splitlines()
              if ln.startswith("PASS ")]
    return fails, passes


def main():
    ok = True

    # Positive control: the unmutated copy passes T14 and T6b.
    p = fresh_tree()
    shutil.copyfile(REAL_MODEL, p)
    fails, _ = run_suite(p)
    t14 = [f for f in fails if f.startswith("T14 ")]
    t6b = [f for f in fails if "T6b" in f]
    print(f"control: T14 fails={t14} T6b fails={t6b}")
    if t14 or t6b:
        print("CONTROL FAILED — the real model already fails T14/T6b")
        ok = False

    # Variant A: wrong declaration.
    p = fresh_tree()
    m = json.loads(REAL_MODEL.read_text())
    fml = [f for f in m["formal_proofs"] if f["id"] == "MN-FML-000009"][0]
    fml["mathlib_declaration"] = "ZMod.pow_card_sub_one_eq_one_fake"
    p.write_text(json.dumps(m, indent=2))
    fails, _ = run_suite(p)
    hit = [f for f in fails if f.startswith("T14 ")]
    print(f"Variant A (wrong declaration): T14 fails={hit}")
    if not hit:
        print("NOT CAUGHT — wrong declaration passed T14")
        ok = False

    # Variant B: sorryAx in the axioms.
    p = fresh_tree()
    m = json.loads(REAL_MODEL.read_text())
    fml = [f for f in m["formal_proofs"] if f["id"] == "MN-FML-000009"][0]
    fml["axioms_used"] = sorted(set(fml["axioms_used"]) | {"sorryAx"})
    p.write_text(json.dumps(m, indent=2))
    fails, _ = run_suite(p)
    hit = [f for f in fails if "T6b" in f and "MN-FML-000009" in f]
    print(f"Variant B (sorryAx): T6b fails={hit}")
    if not hit:
        print("NOT CAUGHT — sorryAx passed T6b")
        ok = False

    # Variant C: pipeline gate, function level.
    sys.path.insert(0, str(HERE / "lean-test"))
    import verify_pipeline as vp
    got = {"ZMod.pow_card_sub_one_eq_one": ["propext", "Classical.choice",
                                            "Quot.sound", "sorryAx"]}
    res, viol = vp.test_axioms_within_max(got, vp.VERIFY_MAX_AXIOMS)
    print(f"Variant C (pipeline gate, sorryAx): ok={res} violations={viol}")
    if res or "ZMod.pow_card_sub_one_eq_one" not in viol:
        print("NOT CAUGHT — sorryAx passed the pipeline gate")
        ok = False
    # Positive control for the gate: the real axioms pass.
    good = {"ZMod.pow_card_sub_one_eq_one": ["propext", "Classical.choice",
                                             "Quot.sound"]}
    res2, viol2 = vp.test_axioms_within_max(good, vp.VERIFY_MAX_AXIOMS)
    print(f"Variant C control (real axioms): ok={res2} violations={viol2}")
    if not res2 or viol2:
        print("CONTROL FAILED — real axioms do not pass the pipeline gate")
        ok = False

    print("BREAK RESULT:", "ALL CAUGHT" if ok else "A VARIANT SLIPPED THROUGH")
    shutil.rmtree(SCRATCH, ignore_errors=True)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
```
## PART 19 — break_r12_r13_r14.py

```python
#!/usr/bin/env python3
"""MATHNET Cycle 16 break test 2 — the old v15 HTML fails R12/R13/R14.

Each new Cycle 16 check must catch the defect it was written for.
The old v15 build (model/generated-prototype-v15.html, 91,908 bytes,
SHA a8e41462…, the build that was deployed live) is run through the
NEW suite (test_prototype.py with R12/R13/R14). Expected: R12 FAIL
(hero "Four records" / Lean Centre "four classical theorems" /
"the five checks" beside a 7-theorem footer), R13 FAIL (sqrt2 label
+ sub on the bezout node circle), R14 FAIL (no hover preview, no
proofCount, no edge source/relationship, no drag/highlight
handlers). Positive control: the v16 build passes all three.

Note: the new suite reads the CURRENT (v16) model, so the v15 run
also fails other checks (R1 count, R7 footer, R9 latest run) — those
are expected consequences of the model having moved on, not the
point of this test. This script asserts only R12/R13/R14.
"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
SUITE = HERE / "model" / "test_prototype.py"
V15 = HERE / "model" / "generated-prototype-v15.html"
V16 = HERE / "model" / "generated-prototype-v16.html"
MODEL = HERE / "model" / "mathnet-model-v1.json"


def run(html_path):
    out = subprocess.run(
        [sys.executable, str(SUITE), str(html_path), str(MODEL)],
        capture_output=True, text=True, cwd=str(HERE))
    fails = [ln[5:] for ln in out.stdout.splitlines()
             if ln.startswith("FAIL ")]
    passes = [ln[5:] for ln in out.stdout.splitlines()
              if ln.startswith("PASS ")]
    return fails, passes


def main():
    ok = True
    fails15, _ = run(V15)
    for want in ("R12 ", "R13 ", "R14 "):
        hit = [f for f in fails15 if f.startswith(want)]
        print(f"v15: {want.strip()} fails={hit}")
        if not hit:
            print(f"NOT CAUGHT — v15 passed {want.strip()}")
            ok = False
    fails16, passes16 = run(V16)
    for want in ("R12 ", "R13 ", "R14 "):
        hit = [p for p in passes16 if p.startswith(want)]
        bad = [f for f in fails16 if f.startswith(want)]
        print(f"v16: {want.strip()} passes={bool(hit)} fails={bad}")
        if not hit or bad:
            print(f"CONTROL FAILED — v16 does not pass {want.strip()}")
            ok = False
    print("BREAK RESULT:", "ALL CAUGHT" if ok else "A VARIANT SLIPPED THROUGH")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
```
## PART 19 — break_interactivity.py

```python
#!/usr/bin/env python3
"""MATHNET Cycle 16 break test 3 — the emitted dependencyChain logic.

R14 is a code/data-presence check (no headless browser exists on
this VM, so the interaction cannot be DOM-tested here). This script
exercises the ACTUAL emitted function instead: it extracts the
literal `function dependencyChain` source from the generated v16
HTML, runs it in node against the REAL emitted EDGES/PROOFS data,
and asserts the full dependency chains. A wrong implementation
(one-directional walk, concept edges leaking in, a missed
transitive link) fails here.

Expected chains (theorem->theorem edges only; from = dependent,
to = prerequisite; concept edges are excluded):
  fermat  -> {fermat, euclid-lemma, bezout}
             (prerequisites, transitive: fermat -> euclid-lemma -> bezout;
              no dependents yet)
  sqrt2   -> {sqrt2, pythagoras, fta, euclid-lemma, bezout}
             (prerequisites: pythagoras, fta; fta -> euclid-lemma -> bezout)
  bezout  -> {bezout, euclid-lemma, fta, fermat, sqrt2}
             (dependents, transitive: euclid-lemma <- fta <- sqrt2 and
              euclid-lemma <- fermat; no prerequisites)
  primes  -> {primes}   (no theorem->theorem edges either way)
  fta     -> {fta, euclid-lemma, bezout, sqrt2}
             (prerequisites euclid-lemma, bezout; dependent sqrt2.
              Fermat is NOT in this chain: Fermat depends on
              Euclid's lemma, not on FTA, and the walk from FTA
              reaches Euclid's lemma only in the prerequisite
              direction — Fermat is a dependent of Euclid's lemma,
              which is not reachable from FTA in either direction.)
  sum     -> {sum}      (no theorem->theorem edges either way)
Exit 0 = every chain exact. Exit 1 = a chain is wrong.
"""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
HTML = HERE / "model" / "generated-prototype-v16.html"


def extract_js_array(html, var):
    m = re.search(r"var " + re.escape(var) + r" = (\[.*?\]|\{.*?\});",
                  html, re.S)
    return json.loads(m.group(1))


def main():
    html = HTML.read_text(encoding="utf-8")
    proofs = extract_js_array(html, "PROOFS")
    edges = extract_js_array(html, "EDGES")
    m = re.search(r"(function dependencyChain\(id\)\{.*?\n\})\nfunction nodeTitle",
                  html, re.S)
    if not m:
        print("NOT FOUND — dependencyChain not in the emitted HTML")
        return 1
    func_src = m.group(1)
    cases = {
        "fermat": ["fermat", "euclid-lemma", "bezout"],
        "sqrt2": ["sqrt2", "pythagoras", "fta", "euclid-lemma", "bezout"],
        "bezout": ["bezout", "euclid-lemma", "fta", "fermat", "sqrt2"],
        "primes": ["primes"],
        "fta": ["fta", "euclid-lemma", "bezout", "sqrt2"],
        "sum": ["sum"],
    }
    lines = [
        "var PROOFS = " + json.dumps(proofs) + ";",
        "var EDGES = " + json.dumps(edges) + ";",
        func_src,
        "function eq(a, b){ a = a.slice().sort(); b = b.slice().sort(); "
        "return JSON.stringify(a) === JSON.stringify(b); }",
        "var cases = " + json.dumps(cases) + ";",
        "var bad = [];",
        "for (var k in cases){ var got = dependencyChain(k); "
        "if (!eq(got, cases[k])) bad.push(k + ': got ' + JSON.stringify(got.sort()) "
        "+ ' expected ' + JSON.stringify(cases[k].slice().sort())); "
        "else console.log('PASS chain(' + k + ') = ' + JSON.stringify(got.sort())); }",
        "if (bad.length){ console.log('FAIL ' + bad.join(' | ')); process.exit(1); }",
        "console.log('ALL CHAINS EXACT');",
    ]
    with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False,
                                    encoding="utf-8") as tf:
        tf.write("\n".join(lines))
        path = tf.name
    try:
        run = subprocess.run(["node", path], capture_output=True, text=True)
        print(run.stdout, end="")
        if run.stderr:
            print(run.stderr, end="", file=sys.stderr)
        print("BREAK RESULT:",
              "ALL CHAINS EXACT" if run.returncode == 0 else "A CHAIN IS WRONG")
        return run.returncode
    finally:
        Path(path).unlink(missing_ok=True)


if __name__ == "__main__":
    sys.exit(main())
```
## PART 20 — DELIBERATE-BREAK TEST OUTPUTS (verbatim, fresh at pack time)
## PART 20 — break_fermat.py (exit 0)

```
control: T14 fails=[] T6b fails=[]
Variant A (wrong declaration): T14 fails=["T14 formal_proofs mathlib_declaration == VerifyClassics.lean #print axioms declarations — lean=['EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two', 'Finset.sum_range_id', 'Int.gcd_eq_gcd_ab', 'Nat.Prime.dvd_mul', 'Nat.infinite_setOfPred_prime', 'Nat.primeFactorsList_unique', 'ZMod.pow_card_sub_one_eq_one', 'irrational_sqrt_two', 'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero'] model=['EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two', 'Finset.sum_range_id', 'Int.gcd_eq_gcd_ab', 'Nat.Prime.dvd_mul', 'Nat.infinite_setOfPred_prime', 'Nat.primeFactorsList_unique', 'ZMod.pow_card_sub_one_eq_one_fake', 'irrational_sqrt_two', 'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero']"]
Variant B (sorryAx): T6b fails=['T6b MN-FML-000009 (proof MN-PRF-000016) verified, standard axioms — status=verified latest=PASS dim3=present']
Variant C (pipeline gate, sorryAx): ok=False violations={'ZMod.pow_card_sub_one_eq_one': ['sorryAx']}
Variant C control (real axioms): ok=True violations={}
BREAK RESULT: ALL CAUGHT
```
## PART 20 — break_r12_r13_r14.py (exit 0)

```
v15: R12 fails=["R12 hero + Lean Centre copy derived from the model (counts, VerifyClassics examples, axiom audit, run date) — hero tagline does not carry the model theorem count; hero pill does not carry the model theorem count; Lean section-sub does not carry the formalised-theorem count; VerifyClassics heading does not carry the formal-proof count; stale copy still present: 'four classical theorems'; stale copy still present: 'the five checks'; stale copy still present: 'four results exists'; stale copy still present: 'four theorems were type-checked'; stale copy still present: 'Four records here are established results'; stale copy still present: '<b>4</b>&nbsp; established proven results'; VerifyClassics block missing declaration Nat.primeFactorsList_unique; VerifyClassics block missing declaration Nat.Prime.dvd_mul; VerifyClassics block missing declaration Int.gcd_eq_gcd_ab; VerifyClassics block missing declaration ZMod.pow_card_sub_one_eq_one; axiom audit missing declaration Nat.primeFactorsList_unique; axiom audit missing declaration Nat.Prime.dvd_mul; axiom audit missing declaration Int.gcd_eq_gcd_ab; axiom audit missing declaration ZMod.pow_card_sub_one_eq_one; Run-date ver-box does not say 6 Dec 2026"]
v15: R13 fails=['R13 graph geometry at default zoom (labels in viewBox, no label overlap, no label on node, edge labels clear) — label on node: thm-label sqrt2 \'Irrationality of √2\' overlaps node bezout r=30; label on node: thm-sub sqrt2 \'Number theory\' overlaps node bezout r=30; edge label \'depends on\' on node primes r=30; edge label \'depends on\' overlaps thm-label bezout "Bézout\'s Identity"; edge label \'depends on\' overlaps thm-sub bezout \'Number theory\'']
v15: R14 fails=['R14 graph interactivity present (hover preview data + div, edge source + relationship, drag/highlight handlers) — missing: id="node-preview"; missing: id="npv-title"; missing: id="npv-plain"; missing: id="npv-count"; missing: id="edge-info"; missing: id="ei-title"; missing: id="ei-rel"; missing: id="ei-src"; missing: function dependencyChain; missing: function showNodePreview; missing: function showEdgeInfo; missing: function startNodeDrag; missing: function onNodeClick; missing: function clearHighlight; missing: function hideNodePreview; missing: function hideEdgeInfo; missing: edge-hit; missing: getScreenCTM; missing: suppressClick; missing: mouseenter; missing: highlightChain; primes: proofCount missing or < 1; sqrt2: proofCount missing or < 1; sum: proofCount missing or < 1; pythagoras: proofCount missing or < 1; fta: proofCount missing or < 1; euclid-lemma: proofCount missing or < 1; bezout: proofCount missing or < 1; pythagoras proofCount=None, expected 3; edge [\'c-prime\', \'primes\', \'depends on\', 0.5, -4, -10] does not carry source + relationship (8 elements); edge [\'c-div\', \'primes\', \'uses\', 0.45, -32, -6] does not carry source + relationship (8 elements); edge [\'c-div\', \'sqrt2\', \'uses\', 0.62, 34, -8] does not carry source + relationship (8 elements); edge [\'c-contra\', \'sqrt2\', \'proved by\', 0.5, 46, -4] does not carry source + relationship (8 elements); edge [\'c-contra\', \'primes\', \'modern telling uses\', 0.4, 0, -14] does not carry source + relationship (8 elements); edge [\'c-induct\', \'sum\', \'proved by\', 0.5, 40, -6] does not carry source + relationship (8 elements); edge [\'c-right\', \'pythagoras\', \'depends on\', 0.5, 20, -10] does not carry source + relationship (8 elements); edge [\'sqrt2\', \'pythagoras\', \'depends on\', 0.5, 0, -12] does not carry source + relationship (8 elements); edge [\'c-prime\', \'fta\', \'depends on\', 0.5, 0, -10] does not carry source + relationship (8 elements); edge [\'c-div\', \'fta\', \'uses\', 0.5, 0, -10] does not carry source + relationship (8 elements); edge [\'sqrt2\', \'fta\', \'depends on\', 0.5, 0, -10] does not carry source + relationship (8 elements); edge [\'fta\', \'euclid-lemma\', \'depends on\', 0.5, 0, -10] does not carry source + relationship (8 elements); edge [\'euclid-lemma\', \'bezout\', \'proved by\', 0.5, 0, -10] does not carry source + relationship (8 elements); edge [\'c-div\', \'bezout\', \'uses\', 0.5, 0, -10] does not carry source + relationship (8 elements)']
v16: R12 passes=True fails=[]
v16: R13 passes=True fails=[]
v16: R14 passes=True fails=[]
BREAK RESULT: ALL CAUGHT
```
## PART 20 — break_interactivity.py (exit 0)

```
PASS chain(fermat) = ["bezout","euclid-lemma","fermat"]
PASS chain(sqrt2) = ["bezout","euclid-lemma","fta","pythagoras","sqrt2"]
PASS chain(bezout) = ["bezout","euclid-lemma","fermat","fta","sqrt2"]
PASS chain(primes) = ["primes"]
PASS chain(fta) = ["bezout","euclid-lemma","fta","sqrt2"]
PASS chain(sum) = ["sum"]
ALL CHAINS EXACT
BREAK RESULT: ALL CHAINS EXACT
```
## PART 20 — old v15 HTML vs new R12/R13/R14 (expected FAIL)

```
FAIL R12 hero + Lean Centre copy derived from the model (counts, VerifyClassics examples, axiom audit, run date) — hero tagline does not carry the model theorem count; hero pill does not carry the model theorem count; Lean section-sub does not carry the formalised-theorem count; VerifyClassics heading does not carry the formal-proof count; stale copy still present: 'four classical theorems'; stale copy still present: 'the five checks'; stale copy still present: 'four results exists'; stale copy still present: 'four theorems were type-checked'; stale copy still present: 'Four records here are established results'; stale copy still present: '<b>4</b>&nbsp; established proven results'; VerifyClassics block missing declaration Nat.primeFactorsList_unique; VerifyClassics block missing declaration Nat.Prime.dvd_mul; VerifyClassics block missing declaration Int.gcd_eq_gcd_ab; VerifyClassics block missing declaration ZMod.pow_card_sub_one_eq_one; axiom audit missing declaration Nat.primeFactorsList_unique; axiom audit missing declaration Nat.Prime.dvd_mul; axiom audit missing declaration Int.gcd_eq_gcd_ab; axiom audit missing declaration ZMod.pow_card_sub_one_eq_one; Run-date ver-box does not say 6 Dec 2026
FAIL R13 graph geometry at default zoom (labels in viewBox, no label overlap, no label on node, edge labels clear) — label on node: thm-label sqrt2 'Irrationality of √2' overlaps node bezout r=30; label on node: thm-sub sqrt2 'Number theory' overlaps node bezout r=30; edge label 'depends on' on node primes r=30; edge label 'depends on' overlaps thm-label bezout "Bézout's Identity"; edge label 'depends on' overlaps thm-sub bezout 'Number theory'
FAIL R14 graph interactivity present (hover preview data + div, edge source + relationship, drag/highlight handlers) — missing: id="node-preview"; missing: id="npv-title"; missing: id="npv-plain"; missing: id="npv-count"; missing: id="edge-info"; missing: id="ei-title"; missing: id="ei-rel"; missing: id="ei-src"; missing: function dependencyChain; missing: function showNodePreview; missing: function showEdgeInfo; missing: function startNodeDrag; missing: function onNodeClick; missing: function clearHighlight; missing: function hideNodePreview; missing: function hideEdgeInfo; missing: edge-hit; missing: getScreenCTM; missing: suppressClick; missing: mouseenter; missing: highlightChain; primes: proofCount missing or < 1; sqrt2: proofCount missing or < 1; sum: proofCount missing or < 1; pythagoras: proofCount missing or < 1; fta: proofCount missing or < 1; euclid-lemma: proofCount missing or < 1; bezout: proofCount missing or < 1; pythagoras proofCount=None, expected 3; edge ['c-prime', 'primes', 'depends on', 0.5, -4, -10] does not carry source + relationship (8 elements); edge ['c-div', 'primes', 'uses', 0.45, -32, -6] does not carry source + relationship (8 elements); edge ['c-div', 'sqrt2', 'uses', 0.62, 34, -8] does not carry source + relationship (8 elements); edge ['c-contra', 'sqrt2', 'proved by', 0.5, 46, -4] does not carry source + relationship (8 elements); edge ['c-contra', 'primes', 'modern telling uses', 0.4, 0, -14] does not carry source + relationship (8 elements); edge ['c-induct', 'sum', 'proved by', 0.5, 40, -6] does not carry source + relationship (8 elements); edge ['c-right', 'pythagoras', 'depends on', 0.5, 20, -10] does not carry source + relationship (8 elements); edge ['sqrt2', 'pythagoras', 'depends on', 0.5, 0, -12] does not carry source + relationship (8 elements); edge ['c-prime', 'fta', 'depends on', 0.5, 0, -10] does not carry source + relationship (8 elements); edge ['c-div', 'fta', 'uses', 0.5, 0, -10] does not carry source + relationship (8 elements); edge ['sqrt2', 'fta', 'depends on', 0.5, 0, -10] does not carry source + relationship (8 elements); edge ['fta', 'euclid-lemma', 'depends on', 0.5, 0, -10] does not carry source + relationship (8 elements); edge ['euclid-lemma', 'bezout', 'proved by', 0.5, 0, -10] does not carry source + relationship (8 elements); edge ['c-div', 'bezout', 'uses', 0.5, 0, -10] does not carry source + relationship (8 elements)
```
--- END OF PACK ---
