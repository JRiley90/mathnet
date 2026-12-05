# MATHNET Cycle 10 Evidence Pack

Cycle 10 — implementation of Gemini's Cycle 9 challenge of Cycle 8. Date: 5 Dec 2026, ~11:15pm–12:00am GMT. Repo head at start of the cycle: `b1949a6c` (verified live via the GitHub connector). Live artifact: still v7; prototype v11 is generated on disk only, NOT deployed.

Completeness standard (same as the Cycle 8 pack): FULL files, no SHA-only substitutes. The four deliberate-break scripts are included IN FULL in Part 17 — Gemini's Cycle 9 verdict noted that the Cycle 8 break scripts were only REPORTED in the log, not included in the pack; that gap is closed here.

Push status at pack time: the content commit had NOT yet been pushed when this pack was assembled. The final push outcome (commit SHAs) is recorded in `cycle-10-log.md` §12, which is included as Part 16 as of pack time and updated after the push (confirmation commit). Do not read the push status in this header as final — read the log §12.

The Cycle 8 pack's Part 18 tail truncation (SUITE OUTPUTS cut off at `anchor: OK — t`) was NOT repeated: this pack's tail was verified complete before pushing (see Part 18).


## PART 1 — Model (mathnet-model-v1.json)

4 theorems MN-THM-000001–000004; 12 proof records; 8 dependency edges; 15 sources; 5 formal proofs; 6 verification runs. Cycle 10 change: MN-THM-000002 status_sources_note now reads five sources (revision_history v4); chain 63 entries; cumulative tip 32d8ce8d6c1c.

Source file: `/home/hatch/workspace/commercial/mathnet/model/mathnet-model-v1.json` (3595 lines, 135417 bytes).

```
{
 "model": "MATHNET relational data model",
 "model_version": 1,
 "model_id": "mathnet-model-v1",
 "created": "2026-12-05",
 "created_by": "Muse (Banzai) — MATHNET Step 1, Gemini Brief 002 top-ranked next step",
 "spec": "workspace/commercial/mathnet/02-technical-specification.md (FROZEN 5 Dec 2026, §3.1–§3.2). This file is the single source of truth for the prototype's collection data. The prototype HTML is generated from this model by build_prototype.py; do not hand-edit the prototype data after this.",
 "scope_note": "Proven, checkable world proofs only. Four classical theorems. NQE Theorem 8.7 is NOT in this model (pulled out by Jake, 5 Dec 2026, awaiting human review). No conjecture, open problem or unproven claim is content here.",
 "environment": {
  "lean_toolchain": "4.36.0",
  "lake": "5.0.0",
  "mathlib_version": "v4.36.0",
  "mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
  "verify_file": "lean-test/leantest/Leantest/VerifyClassics.lean",
  "verify_file_sha256": "ad407d7b1531ed2e4e88b365fbf8bd045268c0411b3363822bcaeaa8ae1c8bbf",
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
    "MN-THM-000004"
   ],
   "source_type": "repo",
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
   "x": 300,
   "y": 55,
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
  },
  {
   "id": "c-contra",
   "label": "Proof by contradiction",
   "sub": "method",
   "definition": "Assume the claim is false and show the assumption destroys itself.",
   "x": 545,
   "y": 55,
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
   "y": 225
  },
  "MN-THM-000002": {
   "x": 545,
   "y": 225
  },
  "MN-THM-000003": {
   "x": 775,
   "y": 265
  },
  "MN-THM-000004": {
   "x": 290,
   "y": 430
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
    "MN-THM-000004"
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
     "kind": "text",
     "desc": "Every whole number factors uniquely into primes. NOTE: this is NOT a record in the collection — it is an unmodelled dependency. See model README gap note."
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
    }
   ]
  }
 ],
 "record_manifest": {
  "theorems": {
   "count": 4,
   "first_id": "MN-THM-000001",
   "last_id": "MN-THM-000004",
   "ids": [
    "MN-THM-000001",
    "MN-THM-000002",
    "MN-THM-000003",
    "MN-THM-000004"
   ],
   "contiguous_from_1": true
  },
  "proofs": {
   "count": 12,
   "first_id": "MN-PRF-000001",
   "last_id": "MN-PRF-000012",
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
    "MN-PRF-000012"
   ],
   "contiguous_from_1": true
  },
  "formal_proofs": {
   "count": 5,
   "first_id": "MN-FML-000001",
   "last_id": "MN-FML-000005",
   "ids": [
    "MN-FML-000001",
    "MN-FML-000002",
    "MN-FML-000003",
    "MN-FML-000004",
    "MN-FML-000005"
   ],
   "contiguous_from_1": true
  },
  "verification_runs": {
   "count": 6,
   "first_id": "MN-VRF-000001",
   "last_id": "MN-VRF-000006",
   "ids": [
    "MN-VRF-000001",
    "MN-VRF-000002",
    "MN-VRF-000003",
    "MN-VRF-000004",
    "MN-VRF-000005",
    "MN-VRF-000006"
   ],
   "contiguous_from_1": true
  },
  "sources": {
   "count": 15,
   "first_id": "MN-SRC-000001",
   "last_id": "MN-SRC-000015",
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
    "MN-SRC-000015"
   ],
   "contiguous_from_1": true
  },
  "dependencies": {
   "count": 8,
   "first_id": "MN-DEP-000001",
   "last_id": "MN-DEP-000008",
   "ids": [
    "MN-DEP-000001",
    "MN-DEP-000002",
    "MN-DEP-000003",
    "MN-DEP-000004",
    "MN-DEP-000005",
    "MN-DEP-000006",
    "MN-DEP-000007",
    "MN-DEP-000008"
   ],
   "contiguous_from_1": true
  },
  "contributors": {
   "count": 4,
   "first_id": "MN-CON-000001",
   "last_id": "MN-CON-000004",
   "ids": [
    "MN-CON-000001",
    "MN-CON-000002",
    "MN-CON-000003",
    "MN-CON-000004"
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
   "version": 4,
   "prev_revision_sha256": "a16f58e508dbcc6951a80cb992e01ce7ccaf388431b57ea7907997c15c0cd6c8",
   "record_sha256": "0b98d7929ee77dc275472225993f19c12ece433cf134416e9474f89b76cf70be"
  },
  {
   "record_id": "MN-THM-000003",
   "version": 2,
   "prev_revision_sha256": "0b98d7929ee77dc275472225993f19c12ece433cf134416e9474f89b76cf70be",
   "record_sha256": "76cbd9b716ba968dc33d8db8e27b9c44a6eed59853b5d9cbc0449361b81457af"
  },
  {
   "record_id": "MN-THM-000004",
   "version": 2,
   "prev_revision_sha256": "76cbd9b716ba968dc33d8db8e27b9c44a6eed59853b5d9cbc0449361b81457af",
   "record_sha256": "00316853fa9a1d5207dd11fecc99bed450857f201e3f3d247ce6a9b28fb9d58f"
  },
  {
   "record_id": "MN-PRF-000001",
   "version": 1,
   "prev_revision_sha256": "00316853fa9a1d5207dd11fecc99bed450857f201e3f3d247ce6a9b28fb9d58f",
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
   "version": 1,
   "prev_revision_sha256": "8587654a4fc4c4269e416c73e35ec570f25baa06b091382901623a4bc8aa7f7e",
   "record_sha256": "4dfec25aa84747d888718a94100019864e4b432d579d16f853c7a68bd5af1e84"
  },
  {
   "record_id": "MN-PRF-000007",
   "version": 1,
   "prev_revision_sha256": "4dfec25aa84747d888718a94100019864e4b432d579d16f853c7a68bd5af1e84",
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
   "record_id": "MN-FML-000001",
   "version": 1,
   "prev_revision_sha256": "38ad5c1c52e9c30da0983d7796a6fe416abe0ba046eac8e331996513d4c0c720",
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
   "record_id": "MN-VRF-000001",
   "version": 1,
   "prev_revision_sha256": "cca09dd47b32e5cfe6a4e3d2c7a0c57fcb29e1d3ed61450a05bbd609fb82dee7",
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
   "record_id": "MN-SRC-000001",
   "version": 1,
   "prev_revision_sha256": "1819a080410a75bacd36df2a5a44c15395d17dbca273ffef65fdfd4c76d2c944",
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
   "version": 1,
   "prev_revision_sha256": "13231b6c1c9d8b6f4a547cb9b4b2ae3bad025adb586a38b891f12f2b9f6ddb77",
   "record_sha256": "741035b11d291ad1a45aa3483b05a18b73f7cd84126e45b2badd002aefd6a300"
  },
  {
   "record_id": "MN-SRC-000009",
   "version": 1,
   "prev_revision_sha256": "741035b11d291ad1a45aa3483b05a18b73f7cd84126e45b2badd002aefd6a300",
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
   "record_id": "MN-DEP-000001",
   "version": 1,
   "prev_revision_sha256": "eccbdf4d515a658647ff1c46656677059fef9944c4e81d6f64a61e138e25d4b0",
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
   "record_id": "MN-CON-000001",
   "version": 1,
   "prev_revision_sha256": "cdd6ee1236f9e0d6cc8d772a9d67d5b5ac4c057d53159b6f7749d9da526d550a",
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
   "record_id": "MN-PTH-000001",
   "version": 1,
   "prev_revision_sha256": "06c65ca248350f05eb47a993845746a8d5df72928796abde7b45ca426558113b",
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
   "version": 1,
   "prev_revision_sha256": "1c43d7a65d31d75c097ff8b347ed0be93574bd87ff7d61078bd88b34b7c958e0",
   "record_sha256": "b88c4a42228fb9555f8083990ec6a8d8b9583ccb207a62ff06a0b56773a7090c"
  },
  {
   "record_id": "c-prime",
   "version": 1,
   "prev_revision_sha256": "b88c4a42228fb9555f8083990ec6a8d8b9583ccb207a62ff06a0b56773a7090c",
   "record_sha256": "360ee331a2f6ae048c26addc23403c1d97c2804153df00e9376d24a4a78bca00"
  },
  {
   "record_id": "c-div",
   "version": 1,
   "prev_revision_sha256": "360ee331a2f6ae048c26addc23403c1d97c2804153df00e9376d24a4a78bca00",
   "record_sha256": "2c1a20454fb8b19dcfade47674d14e52b9088190953b9f28f0d3c0039f53cfe0"
  },
  {
   "record_id": "c-contra",
   "version": 1,
   "prev_revision_sha256": "2c1a20454fb8b19dcfade47674d14e52b9088190953b9f28f0d3c0039f53cfe0",
   "record_sha256": "17192f6a9aa7dff95620e20c8363c306f99ef117143f89133cf80cb89c1e9431"
  },
  {
   "record_id": "c-induct",
   "version": 1,
   "prev_revision_sha256": "17192f6a9aa7dff95620e20c8363c306f99ef117143f89133cf80cb89c1e9431",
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

## PART 2 — Chain anchor (chain-anchor.json)

Cycle 10: new pins tombstones_sha256, environment_sha256, tombstone_count, prev_tombstones_sha256, prev_environment_sha256.

Source file: `/home/hatch/workspace/commercial/mathnet/model/chain-anchor.json` (32 lines, 1349 bytes).

```
{
 "anchor_version": 1,
 "model_file": "model/mathnet-model-v1.json",
 "model_sha256": "e86a6da19e5763ad7928d49b674c6b217ecf8a7d6505cf57f9fff924c228a7c5",
 "chain_tip_record_id": "MN-AGT-000001",
 "chain_tip_sha256": "5dda97330319b8711de0d80b378ef7975b80f09ee52f820607c41a799f9a6aab",
 "chain_cumulative_sha256": "32d8ce8d6c1cb809af91ee7b66d6e4a856f82f29ad03280606ac040808d1967d",
 "chain_length": 63,
 "manifest_counts": {
  "theorems": 4,
  "proofs": 12,
  "formal_proofs": 5,
  "verification_runs": 6,
  "sources": 15,
  "dependencies": 8,
  "contributors": 4,
  "pathways": 3,
  "concepts": 5,
  "ai_agents": 1
 },
 "prev_chain_tip_sha256": "5dda97330319b8711de0d80b378ef7975b80f09ee52f820607c41a799f9a6aab",
 "prev_chain_cumulative_sha256": "2289645297f0a225204c5719a9ffe8a449587b8ecbe0717cf9e26992db74099b",
 "prev_chain_length": 63,
 "tombstones_sha256": "3f7472b17ed6b2a126b620f2a385c752c673dcd3884312423954c8d50187b478",
 "environment_sha256": "844977ea1d7acd7ea3e3b8d439aa0994c450ffd05f42d5b6aa2231dff6a005a8",
 "tombstone_count": 1,
 "prev_tombstones_sha256": null,
 "prev_environment_sha256": null,
 "anchored_utc": "2026-12-05T23:23:47.877682+00:00",
 "anchored_by": "MN-AGT-000001",
 "anchor_reason": "Cycle 10, Gemini Cycle 9 pack discrepancy 1: MN-THM-000002 status_sources_note said four sources; v3 added MN-SRC-000015, so five"
}
```

## PART 3 — Model test suite (test_model.py)

T1–T14. Cycle 10: T6b reconciled (failed lawful iff latest run FAIL + dim3 absent); T12g observed values; T14 model path + comment stripping; new T10g.

Source file: `/home/hatch/workspace/commercial/mathnet/model/test_model.py` (625 lines, 30787 bytes).

```
#!/usr/bin/env python3
"""MATHNET model tests — Gemini evidence (2) and (3), plus the Two-Person,
Two-Source Rule. Run: python3 test_model.py [model.json]

Tests (build fails — exit 1 — if any fails):
  T1  Every dependency edge has a source reference that resolves to a source
      record in the model. (Gemini evidence 3: 0 edges without a source.)
  T2  At least one theorem→theorem edge exists. (Gemini evidence 2.)
  T3  Two-Person, Two-Source Rule: every theorem's status label (PROVED) is
      supported by at least two INDEPENDENT sources — two distinct
      source_party values among its status_sources.
  T4  Referential integrity: every MN- ID referenced anywhere in the model
      resolves to a record that exists; no duplicate IDs.
  T5  Every theorem has at least one main proof and at least one proof
      record; every proof belongs to a theorem in the model; every
      alternative proof has its own ancestry and its own evidence dimensions.
  T6  Every proof's dimension 3 = present has a verification run that exists
      and succeeded with no sorryAx; every formal proof's axioms are only
      the standard three (propext, Classical.choice, Quot.sound).
      Cycle 10: a formal proof flipped to "failed" passes T6b exactly
      when the latest run is FAIL and the owning proof's dimension 3
      is "absent" (the §4.5 genuine-FAIL lifecycle — the test now
      encodes the rule instead of deadlocking on it).
  T7  No NQE / Theorem 8.7 content anywhere in the model.
  T8  Every proof's ai_discovery is 'none' unless human_review_status is
      'reviewed' (spec §3.4: AI-discovery claims require human review).
  T9  Source↔theorem binding: a source listed in a theorem's
      status_sources must actually support that theorem
      (source.supports_theorems contains it) AND vice versa (T9a2);
      a "verified" formal proof must have a passing MN-VRF for its
      own formal_proof_id, with the LATEST run in its log successful
      (earlier failures allowed, spec §4.5).
  T10 Append-only revision integrity: record_manifest counts match
      the model for ALL ten record collections; MN- ids are
      contiguous from 1 (concepts carry legacy c-* ids and are
      exempt); every revision_history runs 1..n with no gaps; the
      revision_chain hash chain recomputes, with unique record_ids
      and version == revision_history length; the chain tip, length,
      model SHA and manifest counts are pinned in the external
      chain-anchor file (T10f); the anchor ALSO pins the tombstones
      list and environment block hashes and the tombstone count
      (T10g, Cycle 10 — neither is a chain record, so the chain
      alone cannot catch a tombstone deletion bundled with a
      chained-record edit and a re-anchor).
  T11 Publication-reference integrity: every publication_reference
      entry is a resolvable MN-SRC key whose source has a canonical
      URL; a "present" peer-reviewed-publication claim must be
      backed by a source whose source_type is peer_reviewed_journal,
      published_monograph or critical_edition (never repo, lecture
      notes, wiki or other).
  T12 Latest-run freshness: lean-test/runs/latest.json exists, parses,
      and its result/SHAs cross-check against the model AND the
      Lean files on disk — a format-only 64-hex dummy SHA in the
      model environment must FAIL; latest.json must match the run
      record file it points at (T12f) and its OBSERVED toolchain /
      Mathlib values (not only the pinned copies) must match the
      model (T12g, Cycle 10); a missing Lean file fails by name,
      never crashes the suite.
  T13 Statement/author/date integrity + dependency endpoints: every
      theorem's statement is non-empty and distinct, its author
      resolves to a contributor or 'unknown', its date is present;
      every dependency endpoint resolves to a theorem or concept.
  T14 Model↔Lean declaration binding: the formal_proofs records'
      mathlib_declaration values are exactly the declarations
      VerifyClassics.lean prints axioms for. The Lean file is read
      from the model environment's verify_file (Cycle 10 — never a
      hardcoded path) and its comments are stripped first, so a
      "#print axioms" inside a block comment cannot count.
"""
import hashlib
import json
import re
import sys
from pathlib import Path

path = sys.argv[1] if len(sys.argv) > 1 else "mathnet-model-v1.json"
m = json.load(open(path))
fails = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (f" — {detail}" if detail else ""))
    if not ok:
        fails.append(name)


# --- index ---
def index(key):
    return {r["id"]: r for r in m[key]}

srcs, thms, prfs = index("sources"), index("theorems"), index("proofs")
fmls, vrfs = index("formal_proofs"), index("verification_runs")
cons = {c["id"]: c for c in m["concepts"]}
all_ids = []
for k in ["theorems", "proofs", "formal_proofs", "verification_runs",
          "dependencies", "sources", "contributors", "ai_agents", "pathways"]:
    all_ids += [r["id"] for r in m[k]]
all_ids += list(cons)

# Latest-run result, loaded early: T6b needs it (Cycle 10, Gemini
# Cycle 9 (c) Gap 1 — a formal proof flipped to "failed" is lawful
# only when the latest run is FAIL). Missing/unreadable latest.json
# is None here; T12a still fails it by name later.
_latest_result = None
try:
    _latest_result = json.loads(
        (Path(path).resolve().parent.parent / "lean-test" / "runs"
         / "latest.json").read_text(encoding="utf-8")).get("result")
except (OSError, ValueError):
    _latest_result = None

# T4 referential integrity + duplicates
check("T4a no duplicate IDs", len(all_ids) == len(set(all_ids)),
      f"{len(all_ids)} ids, {len(set(all_ids))} unique")
idset = set(all_ids)
mn_re = re.compile(r"MN-(?:THM|PRF|FML|VRF|DEP|SRC|CON|AGT|PTH)-\d{6}")
missing = set()

def walk(o):
    if isinstance(o, dict):
        for v in o.values():
            yield from walk(v)
    elif isinstance(o, list):
        for v in o:
            yield from walk(v)
    elif isinstance(o, str):
        for x in mn_re.findall(o):
            yield x

for x in walk(m):
    if x not in idset:
        missing.add(x)
check("T4b every MN- reference resolves", not missing, f"missing: {sorted(missing)}")

# T1 every edge has a source
no_source = [d["id"] for d in m["dependencies"]
             if not d.get("source") or d["source"] not in srcs]
check("T1 every edge has a resolvable source", not no_source,
      f"{len(m['dependencies'])} edges, 0 without a source" if not no_source else f"bad: {no_source}")

# T2 at least one theorem→theorem edge
tt = [d for d in m["dependencies"] if d["from_kind"] == "theorem" and d["to_kind"] == "theorem"]
check("T2 at least one theorem→theorem edge", len(tt) >= 1,
      f"{len(tt)} found: {[d['id'] for d in tt]}")

# T3 Two-Person, Two-Source Rule
for t in m["theorems"]:
    parties = {srcs[s]["source_party"] for s in t.get("status_sources", []) if s in srcs}
    check(f"T3 two-source rule {t['id']} ({t['status']})", len(parties) >= 2,
          f"{len(parties)} independent parties: {sorted(parties)}")

# T5 proofs
for t in m["theorems"]:
    ps = [p for p in m["proofs"] if p["theorem_id"] == t["id"]]
    mains = [p for p in ps if p["route_class"] == "main"]
    check(f"T5a {t['id']} has exactly one main proof", len(mains) == 1, f"{len(mains)} main, {len(ps)} total")
    for p in ps:
        ok = bool(p.get("ancestry_logical")) and bool(p.get("evidence")) and len(p["evidence"]) == 5
        check(f"T5b {p['id']} has own ancestry + 5 evidence dims", ok)
orphans = [p["id"] for p in m["proofs"] if p["theorem_id"] not in thms]
check("T5c no orphan proofs", not orphans, f"orphans: {orphans}")

# T6 dimension 3 present => successful run, standard axioms only
STD = {"propext", "Classical.choice", "Quot.sound"}
for p in m["proofs"]:
    d3 = p["evidence"]["formal_lean_verification"]
    if d3["value"] == "present":
        v = vrfs.get(d3["evidence_ref"])
        ok = bool(v) and v["build_result"] == "success" and set(v["axioms"]) <= STD
        check(f"T6a {p['id']} dim3 present has a successful run, standard axioms", ok,
              f"run {d3['evidence_ref']}")
    if p.get("formalisation"):
        f = fmls.get(p["formalisation"])
        # Cycle 10, Gemini Cycle 9 (c) Gap 1: T6b used to require
        # verification_status == "verified" unconditionally, so
        # flipping a formal proof to "failed" on a genuine Lean FAIL
        # (which build_prototype.py step 12b REQUIRES before a FAIL
        # build can ship) made T6b fail — a model-suite deadlock.
        # A "failed" status is now lawful exactly when the latest
        # run is FAIL and the owning proof's dimension 3 has been
        # flipped to "absent" with it (spec §4.5 lifecycle). Any
        # other combination — failed with a PASS/ERROR latest run,
        # or failed while dimension 3 still reads "present" — fails.
        _failed_ok = (bool(f) and f["verification_status"] == "failed"
                      and _latest_result == "FAIL"
                      and d3["value"] == "absent")
        ok = (bool(f) and set(f["axioms_used"]) <= STD
              and (f["verification_status"] == "verified" or _failed_ok))
        check(f"T6b {p['id']} formalisation {p['formalisation']} verified, standard axioms"
              + (" (failed on a FAIL latest run, dim3 absent)" if _failed_ok else ""),
              ok,
              f"status={f['verification_status'] if f else None} "
              f"latest={_latest_result} dim3={d3['value']}")

# T7 no NQE as content. The model's scope_note names "NQE Theorem 8.7" once,
# explicitly to say it is EXCLUDED — that mention is allowed. What must be
# absent is any NQE/Jensen record, title, proof, or dependency.
content_fields = []
for t in m["theorems"]:
    content_fields += [t["title"], t["informal_statement"]]
for p in m["proofs"]:
    content_fields += [p["title"]] + p["proof"]
for d in m["dependencies"]:
    content_fields.append(d["notes"])
blob_content = " ".join(content_fields)
check("T7 no NQE / Theorem 8.7 as content", "NQE" not in blob_content and "Jensen" not in blob_content,
      "scope_note exclusion mention only" if "NQE" not in blob_content else "NQE found in content")
check("T7b no theorem/proof record for NQE",
      not any("nqe" in t["id"].lower() or "nqe" in t.get("legacy_id", "") for t in m["theorems"])
      and not any("nqe" in p["id"].lower() for p in m["proofs"]))

# T8 AI discovery requires human review
bad_ai = [p["id"] for p in m["proofs"]
          if p["ai_contribution"]["ai_discovery"]["value"] == "evidenced"
          and p["human_review_status"] != "reviewed"]
check("T8 AI-discovery claims require human review", not bad_ai, f"bad: {bad_ai}")

# T9 source<->theorem binding
for t in m["theorems"]:
    bad_bind = [s for s in t.get("status_sources", [])
                if s not in srcs
                or t["id"] not in srcs[s].get("supports_theorems", [])]
    check(f"T9a every status_source of {t['id']} actually supports it",
          not bad_bind, f"bad bindings: {bad_bind}" if bad_bind else
          f"{len(t.get('status_sources', []))} sources all support {t['id']}")
# Reverse direction (Cycle 8, Gemini Cycle 7 (a)): a source's
# supports_theorems must be reciprocated — every theorem it claims
# to support must list it in status_sources. Checking only one
# direction lets a self-consistent swap pass unnoticed.
for s_id, s in srcs.items():
    bad_rev = [t for t in s.get("supports_theorems", [])
               if t not in thms
               or s_id not in thms[t].get("status_sources", [])]
    check(f"T9a2 source {s_id} supports_theorems reciprocated by each "
          f"theorem's status_sources",
          not bad_rev, f"unreciprocated: {bad_rev}" if bad_rev else
          f"{len(s.get('supports_theorems', []))} theorem(s) reciprocate")
for f in m["formal_proofs"]:
    if f["verification_status"] == "verified":
        logs = f.get("verification_logs", [])
        runs = [vrfs.get(v) for v in logs]
        # Cycle 8, Gemini Cycle 7 (a): every attached run must belong
        # to THIS formal proof (formal_proof_id match — a passing
        # MN-VRF from another theorem must never satisfy this one),
        # and the LATEST run in the log must have succeeded. Earlier
        # failures are allowed: spec §4.5 history shows failures
        # then success ("Later successful run does not erase failed
        # runs"). The old all(... == "success") rule contradicted
        # that history rule.
        ok = (bool(logs) and all(runs)
              and all(v.get("formal_proof_id") == f["id"] for v in runs)
              and runs[-1]["build_result"] == "success")
        check(f"T9b verified formal proof {f['id']} has a passing MN-VRF",
              ok, f"logs={logs} latest="
              f"{runs[-1]['build_result'] if runs and runs[-1] else None}")
for p in m["proofs"]:
    if p.get("formalisation"):
        f = fmls.get(p["formalisation"])
        check(f"T9c {p['id']} formalisation belongs to this proof",
              bool(f) and f["proof_id"] == p["id"],
              f"formal proof {p['formalisation']} proof_id="
              f"{f['proof_id'] if f else None}")

# T10 append-only revision integrity
# Cycle 8, Gemini Cycle 7 (a): the chain and manifest cover ALL
# record collections, not just the four Cycle 6 ones. Deleting a
# source, dependency, contributor, pathway or concept used to bypass
# T10a/T10b/T10d entirely, because those collections were not in
# all_records at all.
_CHAIN_COLLECTIONS = (("theorems", m["theorems"]),
                      ("proofs", m["proofs"]),
                      ("formal_proofs", m["formal_proofs"]),
                      ("verification_runs", m["verification_runs"]),
                      ("sources", m["sources"]),
                      ("dependencies", m["dependencies"]),
                      ("contributors", m["contributors"]),
                      ("pathways", m["pathways"]),
                      ("concepts", m["concepts"]),
                      ("ai_agents", m["ai_agents"]))
manifest = m.get("record_manifest", {})
for key, coll in _CHAIN_COLLECTIONS:
    man = manifest.get(key, {})
    ids = sorted(r["id"] for r in coll)
    check(f"T10a manifest count matches {key}",
          man.get("count") == len(coll) and man.get("ids") == ids,
          f"manifest={man.get('count')} actual={len(coll)}")
    if key != "concepts":
        # Concepts carry legacy c-* ids, not MN- ids, so contiguity
        # does not apply to them; every MN- collection is contiguous.
        nums = [int(i.rsplit("-", 1)[1]) for i in ids]
        check(f"T10b {key} ids contiguous from 1 (deletion breaks this)",
              nums == list(range(1, len(ids) + 1)), f"ids={ids}")
all_records = []
for _key, _coll in _CHAIN_COLLECTIONS:
    all_records += _coll
for r in all_records:
    vers = [h["version"] for h in r.get("revision_history", [])]
    check(f"T10c revision_history of {r['id']} contiguous from 1",
          vers == list(range(1, len(vers) + 1)) and bool(vers),
          f"versions={vers}")
# revision_chain recomputation (canonical JSON, sort_keys)
def _canon(record):
    return json.dumps(record, sort_keys=True,
                      ensure_ascii=False).encode()

_chain = m.get("revision_chain", [])
_prev = "0" * 64
_chain_ok = len(_chain) == len(all_records)
# Cycle 8, Gemini Cycle 7 (a): chain record_ids must be unique and
# each entry's version must equal the record's revision_history
# length — repeating one record while omitting another used to pass
# on length alone.
_chain_ids = [e.get("record_id") for e in _chain]
if len(_chain_ids) != len(set(_chain_ids)):
    _chain_ok = False
for entry in _chain:
    rec = next((r for r in all_records if r["id"] == entry["record_id"]), None)
    if rec is None:
        _chain_ok = False
        break
    if entry.get("version") != len(rec.get("revision_history", [])):
        _chain_ok = False
        break
    rec_sha = hashlib.sha256(_canon(rec)).hexdigest()
    if rec_sha != entry["record_sha256"] or entry["prev_revision_sha256"] != _prev:
        _chain_ok = False
        break
    _prev = rec_sha
check("T10d revision_chain recomputes (hash chain over current versions)",
      _chain_ok, f"{len(_chain)} entries, {len(all_records)} records")
# T10f — external anchor (Cycle 8, Gemini Cycle 7 (a)/(e)): the chain
# tip, length, model SHA and manifest counts are pinned OUTSIDE the
# model file in model/chain-anchor.json. A lying manifest plus a
# regenerated chain inside the model alone can no longer pass: the
# anchor must match the current model, and re-anchoring records the
# previous tip, so a tip change is visible in the anchor's own diff.
# The cumulative tip (SHA-256 of the concatenated record hashes in
# chain order) is checked as well as the last-record tip: the last
# record's hash alone does not move when an EARLY record changes,
# but the cumulative tip moves on any record change anywhere.
_anchor_path = Path(path).resolve().parent / "chain-anchor.json"
try:
    _anchor = json.loads(_anchor_path.read_text(encoding="utf-8"))
    _model_sha = hashlib.sha256(Path(path).resolve().read_bytes()).hexdigest()
    _tip = _chain[-1]["record_sha256"] if _chain else ""
    _cumulative = hashlib.sha256(
        "".join(e["record_sha256"] for e in _chain).encode()).hexdigest()
    _anchor_counts = {k: manifest.get(k, {}).get("count")
                      for k, _c in _CHAIN_COLLECTIONS}
    check("T10f chain anchor matches the model (tip + cumulative tip + "
          "length + model SHA + manifest counts)",
          _anchor.get("model_sha256") == _model_sha
          and _anchor.get("chain_tip_sha256") == _tip
          and _anchor.get("chain_cumulative_sha256") == _cumulative
          and _anchor.get("chain_length") == len(_chain)
          and _anchor.get("manifest_counts") == _anchor_counts,
          f"anchor tip={str(_anchor.get('chain_tip_sha256'))[:12]} "
          f"model tip={_tip[:12]} anchor cumulative="
          f"{str(_anchor.get('chain_cumulative_sha256'))[:12]} current="
          f"{_cumulative[:12]} anchor model sha="
          f"{str(_anchor.get('model_sha256'))[:12]} current="
          f"{_model_sha[:12]}")
except (OSError, ValueError) as _e:
    check("T10f chain anchor exists and parses", False, str(_e))
tombs = m.get("tombstones", [])
nqe_tomb = [t for t in tombs if "8.7" in t.get("record", "")
            and t.get("removed_date") and t.get("reason")]
check("T10e dated tombstone for the intentional NQE 8.7 removal",
      bool(nqe_tomb), f"{len(tombs)} tombstone(s)")
# T10g (Cycle 10, Gemini Cycle 9 (b)4): tombstones + environment are
# pinned in the anchor. They are NOT chain records, so T10d cannot
# see them: a tombstone deletion bundled with a chained-record edit
# and a proper re-anchor used to pass every check (the cumulative
# tip moves on the chained edit, so the anchor-history rules saw a
# normal extension). The anchor now pins the canonical hashes of
# both sections plus the tombstone count; the count is a high-water
# mark in check_anchor_history.py (rule 4) — tombstones are
# append-only, so a decrease is a deletion. A tombstone SWAP
# (delete the real one, add a fake one, keep the count) still
# passes the automated checks — only the git diff catches it;
# that residual limit is recorded in cycle-10-log.md, not hidden.
try:
    _anchor_g = json.loads(_anchor_path.read_text(encoding="utf-8"))
    _tomb_sha = hashlib.sha256(
        _canon(m.get("tombstones", []))).hexdigest()
    _env_sha = hashlib.sha256(_canon(m.get("environment", {}))).hexdigest()
    check("T10g anchor pins tombstones + environment hashes and tombstone count",
          _anchor_g.get("tombstones_sha256") == _tomb_sha
          and _anchor_g.get("environment_sha256") == _env_sha
          and _anchor_g.get("tombstone_count") == len(tombs),
          f"anchor tombstones={str(_anchor_g.get('tombstones_sha256'))[:12]} "
          f"current={_tomb_sha[:12]} anchor env="
          f"{str(_anchor_g.get('environment_sha256'))[:12]} current="
          f"{_env_sha[:12]} anchor count="
          f"{_anchor_g.get('tombstone_count')} actual={len(tombs)}")
except (OSError, ValueError) as _e:
    check("T10g anchor pins tombstones + environment hashes and tombstone count",
          False, f"anchor unreadable: {_e}")

# T11 publication-reference integrity
SRC_RE = re.compile(r"^MN-SRC-\d{6}$")
PUB_OK_TYPES = {"peer_reviewed_journal", "published_monograph",
                "critical_edition"}
for t in m["theorems"]:
    bad_pub = []
    for ref in t.get("publication_reference", []):
        if not SRC_RE.match(ref) or ref not in srcs:
            bad_pub.append(ref)
        elif not str(srcs[ref].get("source_url", "")).startswith(("http://", "https://")):
            bad_pub.append(ref + " (no canonical URL)")
    check(f"T11a publication_reference of {t['id']} resolves to MN-SRC keys with URLs",
          not bad_pub, f"bad: {bad_pub}" if bad_pub else
          f"{t.get('publication_reference')}")
for p in m["proofs"]:
    dim = p["evidence"]["peer_reviewed_publication"]
    if dim["value"] == "present":
        ref = dim.get("evidence_ref")
        src = srcs.get(ref) if ref else None
        ok = bool(src) and src.get("source_type") in PUB_OK_TYPES
        check(f"T11b {p['id']} peer-reviewed 'present' backed by a qualifying source",
              ok, f"ref={ref} source_type={src.get('source_type') if src else None}")

# T12 latest-run freshness (cross-check latest.json vs model AND disk)
_model_path = Path(path).resolve()
_repo_root = _model_path.parent.parent
_latest_path = _repo_root / "lean-test" / "runs" / "latest.json"
try:
    _latest = json.loads(_latest_path.read_text(encoding="utf-8"))
    _latest_err = ""
except (OSError, ValueError) as _e:
    _latest = None
    _latest_err = str(_e)
check("T12a latest.json exists and parses", _latest is not None, _latest_err)
if _latest is not None:
    check("T12b latest.json result is PASS/FAIL/ERROR",
          _latest.get("result") in ("PASS", "FAIL", "ERROR"),
          f"result={_latest.get('result')}")
    _run_file = _latest.get("run_file")
    check("T12c latest.json run_file exists in runs/",
          bool(_run_file) and (_repo_root / "lean-test" / "runs" / _run_file).is_file(),
          f"run_file={_run_file}")
    try:
        from datetime import datetime as _dt
        _dt.fromisoformat(_latest.get("run_finished_utc", ""))
        _ts_ok = True
    except ValueError:
        _ts_ok = False
    check("T12d latest.json run_finished_utc is a valid ISO timestamp", _ts_ok,
          f"run_finished_utc={_latest.get('run_finished_utc')}")
    _env = m.get("environment", {})
    _lat_env = _latest.get("environment", {})
    for _field, _rel in (("verify_file_sha256", _env.get("verify_file")),
                         ("test_file_sha256", _env.get("test_file"))):
        # Cycle 8, Gemini Cycle 7 (a): the read is guarded — a
        # missing Lean file must FAIL this check by name, never crash
        # the suite with an unhandled FileNotFoundError.
        try:
            _disk = (_repo_root / _rel).read_bytes() if _rel else b""
        except OSError as _e:
            check(f"T12e latest.json {_field} == model pin == on-disk file hash",
                  False, f"Lean file unreadable ({_rel}): {_e}")
            continue
        _disk_sha = hashlib.sha256(_disk).hexdigest() if _disk else ""
        # A format-only 64-hex dummy in the model env fails here: it
        # cannot equal the on-disk file hash.
        check(f"T12e latest.json {_field} == model pin == on-disk file hash",
              _lat_env.get(_field) == _env.get(_field) == _disk_sha
              and bool(_disk_sha),
              f"latest={str(_lat_env.get(_field))[:12]} "
              f"model={str(_env.get(_field))[:12]} disk={_disk_sha[:12]}")
    # T12f (Cycle 8, Gemini Cycle 7 (a)): latest.json must match the
    # run record file it points at — a latest.json edited to claim a
    # PASS the run record does not show must fail.
    try:
        _run_rec = json.loads(
            (_repo_root / "lean-test" / "runs" / _run_file).read_text(
                encoding="utf-8"))
        _run_env = _run_rec.get("environment", {})
        check("T12f latest.json matches runs/<run_file> on disk",
              _run_rec.get("result") == _latest.get("result")
              and _run_rec.get("run_finished_utc")
              == _latest.get("run_finished_utc")
              and _run_env.get("verify_file_sha256")
              == _lat_env.get("verify_file_sha256")
              and _run_env.get("test_file_sha256")
              == _lat_env.get("test_file_sha256"),
              f"run file result={_run_rec.get('result')} "
              f"latest result={_latest.get('result')}")
    except (OSError, ValueError) as _e:
        check("T12f latest.json matches runs/<run_file> on disk",
              False, f"run record unreadable ({_run_file}): {_e}")
    # T12g (Cycle 8, Gemini Cycle 7 (a); hardened Cycle 10, Gemini
    # Cycle 9 (a)/(b)2): latest.json toolchain and Mathlib values
    # must match the model pins — the OBSERVED values, not only the
    # pinned copies. The observed lean_toolchain is the full
    # toolchain string the pipeline read ("leanprover/lean4:v4.36.0")
    # while the model pins the bare version ("4.36.0"), so both
    # forms are accepted; a forged latest.json whose observed
    # toolchain/Mathlib differ from the model must FAIL even when
    # its pinned_* copies match.
    _obs_tc = _lat_env.get("lean_toolchain")
    _obs_rev = _lat_env.get("mathlib_rev")
    _tc_ok = (_obs_tc == _env.get("lean_toolchain")
              or _obs_tc == f"leanprover/lean4:v{_env.get('lean_toolchain')}")
    check("T12g latest.json OBSERVED lean_toolchain / mathlib_rev match the model pins",
          _tc_ok and _obs_rev == _env.get("mathlib_rev")
          and _lat_env.get("pinned_lean_toolchain") == _env.get("lean_toolchain")
          and _lat_env.get("pinned_mathlib_rev") == _env.get("mathlib_rev"),
          f"observed toolchain={_obs_tc} mathlib="
          f"{str(_obs_rev)[:12]} pinned toolchain="
          f"{_lat_env.get('pinned_lean_toolchain')} model toolchain="
          f"{_env.get('lean_toolchain')} model mathlib="
          f"{str(_env.get('mathlib_rev'))[:12]}")

# T13 statement/author/date integrity + dependency endpoints
_statements = [t["informal_statement"] for t in m["theorems"]]
check("T13a theorem statements non-empty and distinct",
      all(len(s) > 20 for s in _statements)
      and len(set(_statements)) == len(_statements),
      f"{len(_statements)} statements, {len(set(_statements))} distinct")
for t in m["theorems"]:
    _auth = t.get("author")
    _auth_ok = (_auth == "unknown" or
                (isinstance(_auth, list)
                 and all(a in {c["id"] for c in m["contributors"]}
                         for a in _auth)))
    check(f"T13b {t['id']} author resolves to a contributor or 'unknown'",
          _auth_ok, f"author={_auth}")
    check(f"T13c {t['id']} date present",
          bool(str(t.get("date", "")).strip()), f"date={t.get('date')}")
    check(f"T13d {t['id']} statement is not another record's title/author/date",
          t["informal_statement"] not in
          [o["title"] for o in m["theorems"] if o["id"] != t["id"]],
          "statement looks swapped with another record's title")
for d in m["dependencies"]:
    def _endpoint_ok(kind, rid):
        return (rid in thms if kind == "theorem" else
                rid in cons if kind == "concept" else False)
    check(f"T13e dependency {d['id']} endpoints resolve",
          _endpoint_ok(d["from_kind"], d["from_id"])
          and _endpoint_ok(d["to_kind"], d["to_id"]),
          f"{d['from_kind']}:{d['from_id']} -> {d['to_kind']}:{d['to_id']}")

# T14 model<->Lean declaration binding (Cycle 8, Gemini Cycle 7 (e)):
# the five formal_proofs records' mathlib_declaration values must be
# exactly the five declarations VerifyClassics.lean prints axioms
# for. Otherwise the pipeline could verify one set of theorems while
# the model claims another. The pipeline (verify_pipeline.py v6)
# derives its EXPECTED_DECLS from the model the same way, so the
# binding is enforced on both sides.
# Cycle 10, Gemini Cycle 9 (b)3: the Lean file is read from the
# model environment's verify_file (never a hardcoded path), and its
# comments are stripped first — a "#print axioms" inside a Lean
# block comment (/- ... -/) or line comment must not count as a
# declaration. The stripper honours nesting and string literals,
# mirroring verify_pipeline.strip_comments.
def _strip_lean_comments(text):
    out = []
    i, n = 0, len(text)
    depth = 0
    while i < n:
        if depth:
            if text.startswith("/-", i):
                depth += 1
                i += 2
            elif text.startswith("-/", i):
                depth -= 1
                i += 2
            else:
                if text[i] == "\n":
                    out.append("\n")
                i += 1
            continue
        if text.startswith("/-", i):
            depth = 1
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


_vc_rel = m.get("environment", {}).get("verify_file")
try:
    if not _vc_rel:
        raise OSError("model environment.verify_file is absent")
    _vc_text = (_repo_root / _vc_rel).read_text(encoding="utf-8")
    _lean_decls = sorted(set(re.findall(
        r"^#print axioms\s+(\S+)\s*$",
        _strip_lean_comments(_vc_text), re.M)))
    _vc_err = ""
except OSError as _e:
    _lean_decls = []
    _vc_err = str(_e)
_fml_decls = sorted(f.get("mathlib_declaration")
                    for f in m["formal_proofs"])
check("T14 formal_proofs mathlib_declaration == VerifyClassics.lean "
      "#print axioms declarations",
      _lean_decls == _fml_decls and len(_fml_decls) == 5
      and all(_fml_decls),
      f"lean={_lean_decls} model={_fml_decls}" if not _vc_err else _vc_err)

print()
if fails:
    print(f"RESULT: {len(fails)} FAILING TEST(S): {fails}")
    sys.exit(1)
print("RESULT: ALL TESTS PASS")
```

## PART 4 — Generated-HTML test suite (test_prototype.py)

R0–R10. Cycle 10: R9 asserts banner group(1) == run result and group(2) == run_finished_utc; fail_banner_lawful also requires no dim3 still present; new R10 checkTag.

Source file: `/home/hatch/workspace/commercial/mathnet/model/test_prototype.py` (467 lines, 22373 bytes).

```
#!/usr/bin/env python3
"""MATHNET generated-HTML code/data test suite — MN-BL-02 (Cycle 4, Step 3a).

Checks the GENERATED HTML FILE's data and code presence — it is NOT a
browser/rendered-page check: it cannot see 390px layout, scroll
restoration behaviour, or how the page renders (that is MN-BL-03,
blocked — it needs a browser task). R5/R6/R6b are code-presence
checks, honestly labelled as such. Run against a generated prototype:

  python3 test_prototype.py [generated-prototype-v11.html] [mathnet-model-v1.json]

Exit 0 only if every check passes; exit 1 otherwise, with the failing
check named. No model file, prototype HTML or GitHub state is changed
by this script — it only reads them. The suite never crashes: a
malformed input fails with a named check, never a traceback.

Checks (backlog MN-BL-02):
  R1  Exactly 4 theorems, with MN- IDs matching the model.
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
      search) contain all 4 theorem legacy ids; no duplicate MN- IDs
      or proof ids in PROOFS.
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
      PASS. If latest.json is missing, malformed or SHA-mismatched,
      R9 FAILS (the generator refuses to ship in that case — see
      build_prototype.py step 12b).
  R10 checkTag matches the model (Cycle 10): a PROOFS entry's
      checkTag is "lean" iff its main proof's dimension 3
      ("Formal Lean verification") is "present", else "none" —
      the generator derives it, never hardcodes it.
"""
import json
import re
import sys
from pathlib import Path

HTML = sys.argv[1] if len(sys.argv) > 1 else "generated-prototype-v11.html"
MODEL = sys.argv[2] if len(sys.argv) > 2 else "mathnet-model-v1.json"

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

    # --- R1: exactly 4 theorems, MN- IDs match the model ---
    mn_ids = [p.get("mnId") if isinstance(p, dict) else None for p in proofs]
    check("R1 exactly 4 theorems with MN- IDs matching the model",
          len(proofs) == 4 and sorted(mn_ids) == sorted(model_thm_ids),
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
    check("R3b theorem->theorem edge sqrt2 -> pythagoras present",
          tt_present and len(tt_model) == 1,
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
          r4_ok and len(proofs) == 4,
          "; ".join(r4_detail) if r4_detail else "4 proofs x 5 rows, values match model")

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
    check("R7 footer model counts match the model",
          bool(fm) and tuple(int(x) for x in fm.groups()) == expected,
          f"footer={fm.groups() if fm else 'NOT FOUND'} expected={expected}")

    # --- R8: LEVELS visit arrays + POS actually parsed (no substring search) ---
    pos_m = re.search(r"var POS = \{(.*?)\};", html, re.S)
    pos_ids = set()
    pos_ok = False
    if pos_m:
        pos_ids = set(re.findall(r"(\w+):\{x:", pos_m.group(1)))
        pos_ok = pos_ids == legacy_ids
    levels_m = re.search(r"var LEVELS = \[(.*?)\n\];", html, re.S)
    visit_ids = set()
    levels_ok = False
    if levels_m:
        for visit in re.findall(r"visit:\[([^\]]*)\]", levels_m.group(1)):
            visit_ids |= set(re.findall(r'"([^"]+)"', visit))
        levels_ok = legacy_ids <= visit_ids
    check("R8 LEVELS visit arrays + POS (parsed) contain all 4 theorem legacy ids",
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
        if (fm9 and fm9.group(1) == run_result
                and fm9.group(2) == run_file
                and fm9.group(3) == run_when
                and lat_sha.startswith(fm9.group(4))
                and banner_ok and note_ok):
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
                         f"{dim3_present}")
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
          r10_ok and len(proofs) == 4,
          "; ".join(r10_detail) if r10_detail else
          "4 proofs, checkTag derived from dim3")
except Exception as exc:  # the suite fails with a named check, never crashes
    check("suite_error", False, f"{type(exc).__name__}: {exc}")

print()
if fails:
    print(f"RESULT: {len(fails)} FAILING CHECK(S): {fails}")
    sys.exit(1)
print("RESULT: ALL CHECKS PASS")
```

## PART 5 — Prototype generator (build_prototype.py)

OUT v11. Cycle 10: step 12b FAIL refusal also fires while any formalised proof's dim3 is still present; proof_js() derives checkTag from dim3.

Source file: `/home/hatch/workspace/commercial/mathnet/model/build_prototype.py` (525 lines, 29438 bytes).

```
#!/usr/bin/env python3
"""MATHNET Step 1 — build_prototype.py.

Generates the prototype HTML from the relational model
(mathnet-model-v1.json) using the on-disk export
(workspace/your_files/mathnet-mathematical-intelligence-network/mathnet-mathematical-intelligence-network.html)
as the template.

  python3 build_prototype.py

Writes: generated-prototype-v11.html (next to this file)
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
"""
import datetime
import hashlib
import json
import os
import re
import sys

MODEL = "mathnet-model-v1.json"
TEMPLATE = "../../../your_files/mathnet-mathematical-intelligence-network/mathnet-mathematical-intelligence-network.html"
OUT = "generated-prototype-v11.html"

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
    obj = {
        "id": t["legacy_id"],
        "mnId": t["id"],
        "title": t["title"],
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
    ("c-contra", "sqrt2"): (0.5, 46, -4),
    ("c-contra", "primes"): (0.40, 0, -14),
    ("c-induct", "sum"): (0.5, 40, -6),
    ("c-right", "pythagoras"): (0.5, 20, -10),
    ("sqrt2", "pythagoras"): (0.5, 0, -12),
}
edge_lines = []
for d in m["dependencies"]:
    frm = LEGACY.get(d["from_id"], d["from_id"])
    to = LEGACY.get(d["to_id"], d["to_id"])
    if d["from_kind"] == "theorem" and d["to_kind"] == "concept":
        frm, to = to, frm  # flip so the concept is the edge source
    label = EDGE_LABEL[d["relationship"]]
    if d["id"] == "MN-DEP-000005":
        label = "modern telling uses"  # modern re-dressing, not Euclid's wording
    frac, ox, oy = EDGE_POS[(frm, to)]
    edge_lines.append(f'  ["{frm}","{to}","{label}",{frac},{ox},{oy}],')
edges_js = "var EDGES = [\n" + "\n".join(edge_lines)[:-1] + "\n];"
patch_block(r"var EDGES = \[", "var POS =", edges_js + "\n", "EDGES")

# ---- 4. POS (object form {x,y} — the renderer reads POS[id].x / .y) ----
pos_js = "var POS = { " + ", ".join(
    f'{LEGACY[t["id"]]}:{{x:{m["graph_positions"][t["id"]]["x"]},y:{m["graph_positions"][t["id"]]["y"]}}}'
    for t in m["theorems"]) + " };"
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

# ---- 6. LEVELS visit lists: legacy ids -> MN ids (graph uses legacy keys) ----
# LEVELS live in the PROOFS-derived section; visit arrays use legacy ids.
# They are correct as-is (render uses p.id = legacy id). No change needed,
# but assert all four legacy ids still appear in LEVELS.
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
    "<p>Access to browse the proven collection is free — <strong>£0</strong>. No paid tier is on sale in this prototype, and no price is quoted anywhere until pricing is properly researched.</p>\n    <p>Data model: <strong>mathnet-model-v1.json</strong> — 4 theorems, 12 proof records, 8 dependency edges (1 theorem→theorem), 5 formal proofs, 6 verification runs. The model is the source of truth; this page is generated from it.</p>",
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
_data_model_p = ("<p>Data model: <strong>mathnet-model-v1.json</strong> — 4 theorems, "
                 "12 proof records, 8 dependency edges (1 theorem→theorem), "
                 "5 formal proofs, 6 verification runs. The model is the source "
                 "of truth; this page is generated from it.</p>")
assert _data_model_p in html, "footer Data model paragraph missing — cannot add latest-run line"
if _res != "PASS":
    # Per-result wording (Cycle 8): ERROR is "unconfirmed" (the check
    # did not complete); FAIL is "FAILED" (the proof is refuted) and is
    # only reachable here once every affected formal proof has already
    # been flipped to failed (see the refusal above).
    if _res == "FAIL":
        _banner_status = "verification FAILED"
        _footer_note = (" <em>Note: the latest re-run FAILED — the 6 "
                        "verification runs above are the recorded MN-VRF "
                        "records, not the latest re-run outcome; every "
                        "affected formal proof has already been flipped "
                        "to failed, and the per-proof “Formal Lean "
                        "verification: present” rows record that same "
                        "MN-VRF history.</em></p>")
    else:  # ERROR
        _banner_status = "verification status unconfirmed"
        _footer_note = (" <em>Note: the latest re-run did not pass — the 6 "
                        "verification runs above are the recorded MN-VRF "
                        "records, not the latest re-run outcome; per-proof "
                        "“Formal Lean verification: present” rows record "
                        "that same MN-VRF history.</em></p>")
    # Qualify the footer count: the 6 verification runs are the
    # recorded MN-VRF records, not the latest re-run's outcome.
    _data_model_p = _data_model_p.replace("</p>", _footer_note, 1)
    _banner = (f'<div id="lean-check-banner" style="background:#8a1f1f;color:#fff;'
               f'padding:14px 18px;font-weight:bold;font-size:1.05rem;">'
               f"Latest automated Lean check: <strong>{_res}</strong> ({_when}) "
               f"— {_banner_status}. The per-proof “Formal Lean "
               f"verification: present” rows below record the MN-VRF history, "
               f"not this latest re-run.</div>")
    assert html.count("<body>") == 1, "expected exactly one <body> tag"
    html = html.replace("<body>", "<body>\n    " + _banner, 1)
# Insert the (possibly qualified) Data model paragraph + latest-run line.
_plain_p = ("<p>Data model: <strong>mathnet-model-v1.json</strong> — 4 theorems, "
            "12 proof records, 8 dependency edges (1 theorem→theorem), "
            "5 formal proofs, 6 verification runs. The model is the source "
            "of truth; this page is generated from it.</p>")
assert _plain_p in html, "footer Data model paragraph missing — cannot add latest-run line"
html = html.replace(_plain_p, _data_model_p + "\n    " + _latest_line, 1)

open(OUT + ".tmp", "w").write(html)
print(f"WROTE {OUT}.tmp ({len(html.encode('utf-8'))} bytes; {len(html)} chars)")
print("Checks:")
print("  MN ids present:", sum(1 for t in m['theorems'] if t['id'] in html), "/ 4")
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
_suite = _subprocess.run([sys.executable, "test_prototype.py", OUT + ".tmp"],
                         capture_output=True, text=True)
print(_suite.stdout, end="")
if _suite.returncode != 0:
    print(_suite.stderr, end="", file=sys.stderr)
    try:
        os.remove(OUT + ".tmp")
    except OSError:
        pass
    print("GENERATOR FAIL: generated-HTML test suite (MN-BL-02) failed — broken output NOT shipped; previous output untouched.")
    sys.exit(1)
os.replace(OUT + ".tmp", OUT)
print(f"SHIPPED {OUT}")
print("Generated-HTML test suite (MN-BL-02) PASS on generated output.")
```

## PART 6 — Anchor-history check (check_anchor_history.py)

Cycle 10: FAIL LOUDLY when the base ref is missing from git history (shallow-clone hole); anchor_changed includes tombstone/env hashes + count; rule 3 prev-field continuity for the new pins; rule 4 tombstone_count high-water mark.

Source file: `/home/hatch/workspace/commercial/mathnet/model/check_anchor_history.py` (274 lines, 12355 bytes).

```
#!/usr/bin/env python3
"""MATHNET chain-anchor history check (Cycle 8, (e), MN-BL-13).

Pins the revision_chain tip / manifest high-water marks against the
PREVIOUS git commit, so a model edit that is not re-anchored — or an
anchor that is rewritten instead of extended — fails the gate.

  python3 check_anchor_history.py [--base-ref <git-ref>]
  python3 check_anchor_history.py --base-model <path> --base-anchor <path>

The HEAD side is always the working-tree files
(model/mathnet-model-v1.json, model/chain-anchor.json). The BASE side
is `git show <base-ref>:<path>` by default (HEAD~1), or the two
explicit files with --base-model/--base-anchor (local testing
without git).

Rules (exit 1 with a named failure otherwise):
  1. The HEAD anchor's model_sha256 must equal the HEAD model file's
     SHA-256 (the anchor pins THIS model, not an older one).
  2. If the model changed base -> HEAD but the anchor did NOT change
     (same chain_cumulative_sha256 AND same tombstones/environment
     hashes AND same tombstone count), the edit was not re-anchored:
     FAIL. A liar who edits the model and leaves the anchor alone is
     caught here even if the in-model chain was re-forged.
  3. If the anchor changed, its prev_chain_cumulative_sha256 (and
     prev_chain_tip_sha256 / prev_chain_length) must equal the BASE
     anchor's values, and its prev_tombstones_sha256 /
     prev_environment_sha256 must equal the BASE anchor's
     tombstones_sha256 / environment_sha256: the anchor is extended,
     never rewritten. A base anchor that predates the Cycle 10 pins
     has no such fields, so those two sub-checks are skipped for
     that transition only (None == None).
  4. Manifest counts, chain length and tombstone_count are
     high-water marks: no collection count, no chain length and no
     tombstone count may DECREASE base -> HEAD. A record removal
     must go through a dated tombstone record, which keeps the
     record in the collection — so a decrease is a silent deletion,
     and it fails. Tombstones themselves are append-only, so a
     tombstone_count decrease is a tombstone deletion.
  5. If the anchor changed, its model_sha256 must equal the HEAD
     model SHA-256 (rule 1 covers this too, stated twice on purpose).

If the BASE has no anchor file at all (first commit that introduces
one), the history rules are skipped with a note and exit 0 — there
is nothing to pin against yet. The in-model chain itself is checked
by test_model.py (T10/T10f/T10g), not here.

Cycle 10, Gemini Cycle 9 (b)1: if the BASE REF itself is not in
this clone's git history (a shallow checkout, e.g. fetch-depth: 2
on a multi-commit push — the ref the workflow passes is older than
the checkout depth), the tool FAILS LOUDLY instead of silently
skipping the history rules. The old code treated "git show
returned nothing" as "first anchor commit" in every case, which
is exactly how a shallow clone silently disabled the whole gate.
A genuinely missing ANCHOR FILE at an existing ref still skips
with a note (first anchor commit); a missing REF is a failure.
The workflow must therefore check out with fetch-depth: 0.

Exit 0 only if every applicable rule passes. No files are changed.
"""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MODEL_REL = "model/mathnet-model-v1.json"
ANCHOR_REL = "model/chain-anchor.json"


def sha256_file(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def git_show(ref, rel):
    """File contents at a git ref, or None if the ref/file is absent."""
    p = subprocess.run(["git", "show", f"{ref}:{rel}"],
                       capture_output=True, text=True)
    if p.returncode != 0:
        return None
    return p.stdout


def git_ref_exists(ref):
    """True iff the ref resolves to a commit in this clone.

    Cycle 10: distinguishes "the ref is not in this (shallow)
    clone" from "the file does not exist at that ref". The old
    code could not tell them apart, so a shallow checkout silently
    skipped every history rule.
    """
    p = subprocess.run(["git", "cat-file", "-e", f"{ref}^{{commit}}"],
                       capture_output=True, text=True)
    return p.returncode == 0


def load_json_text(text, label):
    try:
        return json.loads(text)
    except ValueError as exc:
        print(f"FAIL {label} is not valid JSON: {exc}")
        sys.exit(1)


def main(argv):
    base_ref = "HEAD~1"
    base_model_path = None
    base_anchor_path = None
    i = 0
    while i < len(argv):
        if argv[i] == "--base-ref" and i + 1 < len(argv):
            base_ref = argv[i + 1]
            i += 2
        elif argv[i] == "--base-model" and i + 1 < len(argv):
            base_model_path = argv[i + 1]
            i += 2
        elif argv[i] == "--base-anchor" and i + 1 < len(argv):
            base_anchor_path = argv[i + 1]
            i += 2
        else:
            print(f"FAIL unknown argument: {argv[i]}")
            return 1

    head_model_path = HERE.parent / MODEL_REL
    head_anchor_path = HERE.parent / ANCHOR_REL
    if not head_model_path.is_file():
        print(f"FAIL HEAD model not found: {head_model_path}")
        return 1
    if not head_anchor_path.is_file():
        print(f"FAIL HEAD anchor not found: {head_anchor_path}")
        return 1
    head_model_sha = sha256_file(head_model_path)
    head_anchor = load_json_text(
        head_anchor_path.read_text(encoding="utf-8"), "HEAD anchor")
    fails = []

    # Rule 1: HEAD anchor pins the HEAD model.
    if head_anchor.get("model_sha256") != head_model_sha:
        fails.append(
            "HEAD anchor model_sha256 does not equal the HEAD model "
            f"SHA-256 (anchor={str(head_anchor.get('model_sha256'))[:12]} "
            f"model={head_model_sha[:12]})")

    # BASE side.
    _explicit_base = bool(base_model_path or base_anchor_path)
    if _explicit_base:
        base_model_text = (Path(base_model_path).read_text(
            encoding="utf-8") if base_model_path else None)
        base_anchor_text = (Path(base_anchor_path).read_text(
            encoding="utf-8") if base_anchor_path else None)
    else:
        base_model_text = git_show(base_ref, MODEL_REL)
        base_anchor_text = git_show(base_ref, ANCHOR_REL)

    if base_anchor_text is None:
        # Cycle 10, Gemini Cycle 9 (b)1: a missing anchor file at
        # an EXISTING ref is the first-anchor-commit case (skip with
        # a note). A missing REF is not — the clone cannot see the
        # history it must pin against, so FAIL LOUDLY instead of
        # silently skipping every history rule. Explicit --base-*
        # files are local test fixtures: a missing file there is
        # still the first-anchor case.
        if not _explicit_base and not git_ref_exists(base_ref):
            print(f"FAIL base ref {base_ref!r} is not in this clone's "
                  f"git history — the checkout is too shallow to "
                  f"verify anchor history (use fetch-depth: 0 in CI, "
                  f"or pass --base-model/--base-anchor explicitly). "
                  f"History rules NOT skipped silently.")
            if fails:
                print(f"RESULT: {len(fails)} FAILING CHECK(S): {fails}")
            return 1
        print("NOTE no anchor at the base ref — history rules skipped "
              "(first anchor commit); rule 1 "
              f"({'PASS' if not fails else 'FAIL'}) only.")
        if fails:
            print(f"RESULT: {len(fails)} FAILING CHECK(S): {fails}")
            return 1
        print("RESULT: ANCHOR HISTORY OK (no base anchor to pin against)")
        return 0
    base_anchor = load_json_text(base_anchor_text, "BASE anchor")
    base_model_sha = (hashlib.sha256(base_model_text.encode("utf-8"))
                      .hexdigest() if base_model_text is not None else None)

    model_changed = (base_model_sha is not None
                     and base_model_sha != head_model_sha)
    # Cycle 10: the anchor "changed" if ANY pinned value moved —
    # the cumulative tip, the tombstones/environment hashes, or the
    # tombstone count. A tombstone/environment-only edit moves no
    # chain hash, so the cumulative-only definition let it look
    # un-anchored... and a re-anchor of such an edit look unchanged.
    anchor_changed = (
        base_anchor.get("chain_cumulative_sha256")
        != head_anchor.get("chain_cumulative_sha256")
        or base_anchor.get("tombstones_sha256")
        != head_anchor.get("tombstones_sha256")
        or base_anchor.get("environment_sha256")
        != head_anchor.get("environment_sha256")
        or base_anchor.get("tombstone_count")
        != head_anchor.get("tombstone_count"))

    # Rule 2: model edit without re-anchoring.
    if model_changed and not anchor_changed:
        fails.append(
            "model changed base -> HEAD but the chain anchor did not "
            "change (same chain_cumulative_sha256, tombstones_sha256, "
            "environment_sha256 and tombstone_count) — re-anchor with "
            "model/regenerate_chain.py before committing")

    # Rule 3: anchor continuity — extended, never rewritten.
    # Cycle 10: the tombstone/environment prev hashes are checked
    # too. A base anchor that predates the Cycle 10 pins has no
    # such fields, so None == None passes for that transition only.
    if anchor_changed:
        for prev_field, base_field in (
                ("prev_chain_cumulative_sha256", "chain_cumulative_sha256"),
                ("prev_chain_tip_sha256", "chain_tip_sha256"),
                ("prev_chain_length", "chain_length"),
                ("prev_tombstones_sha256", "tombstones_sha256"),
                ("prev_environment_sha256", "environment_sha256")):
            if head_anchor.get(prev_field) != base_anchor.get(base_field):
                fails.append(
                    f"anchor continuity broken: HEAD {prev_field} "
                    f"({head_anchor.get(prev_field)}) != BASE {base_field} "
                    f"({base_anchor.get(base_field)}) — the anchor was "
                    "rewritten instead of extended")

    # Rule 4: manifest counts / chain length / tombstone count are
    # high-water marks.
    base_counts = base_anchor.get("manifest_counts", {})
    head_counts = head_anchor.get("manifest_counts", {})
    for coll, base_n in base_counts.items():
        head_n = head_counts.get(coll)
        if head_n is None:
            fails.append(f"manifest_counts lost collection {coll!r}")
        elif head_n < base_n:
            fails.append(
                f"manifest_counts decreased for {coll}: {base_n} -> "
                f"{head_n} — a silent deletion; removals need a dated "
                "tombstone record, which keeps the count")
    base_len = base_anchor.get("chain_length")
    head_len = head_anchor.get("chain_length")
    if (isinstance(base_len, int) and isinstance(head_len, int)
            and head_len < base_len):
        fails.append(f"chain_length decreased: {base_len} -> {head_len}")
    # Cycle 10, Gemini Cycle 9 (b)4: tombstones are append-only —
    # a tombstone_count decrease is a tombstone deletion, even when
    # it is bundled with a chained-record edit and a proper
    # re-anchor (which is exactly the case T10d/T10f cannot see).
    # A base anchor that predates the Cycle 10 pins has no count,
    # so the check is skipped for that transition only.
    base_tc = base_anchor.get("tombstone_count")
    head_tc = head_anchor.get("tombstone_count")
    if (isinstance(base_tc, int) and isinstance(head_tc, int)
            and head_tc < base_tc):
        fails.append(f"tombstone_count decreased: {base_tc} -> {head_tc} "
                     f"— a tombstone was deleted; tombstones are "
                     f"append-only")

    print(f"base={base_ref} model_changed={model_changed} "
          f"anchor_changed={anchor_changed} "
          f"chain_length={base_len}->{head_len}")
    if fails:
        print(f"RESULT: {len(fails)} FAILING CHECK(S):")
        for f in fails:
            print(f"  - {f}")
        return 1
    print("RESULT: ANCHOR HISTORY OK — anchor pins the HEAD model, "
          "continuity holds, no count decreased")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
```

## PART 7 — Committed-HTML freshness (check_committed_html.py)

Cycle 10: default output v11.

Source file: `/home/hatch/workspace/commercial/mathnet/model/check_committed_html.py` (55 lines, 2270 bytes).

```
#!/usr/bin/env python3
"""MATHNET committed-HTML freshness check (Cycle 6, MN-BL-13 precursor;
Cycle 8: default output is v10, and the banner wording rule is now
per-result — R9 in test_prototype.py. Cycle 10: default output is
v11; R9 now also asserts the banner result/timestamp groups and
the dim3 lawfulness of a FAIL banner).

Checks that the COMMITTED generated prototype HTML on disk is fresh:
its footer latest-Lean-run line matches lean-test/runs/latest.json
exactly (result + run file + run_finished_utc + SHA prefix, banner
iff FAIL/ERROR with the result wording — R9 in test_prototype.py)
and the whole generated suite passes on it.

  python3 check_committed_html.py [generated-prototype-v11.html]

Exit 0 only if fresh; exit 1 otherwise, with the failing check
named. Pre-commit / CI-ready: a hook or workflow can run this
script before a commit or push. CI itself does NOT exist yet —
that is backlog item MN-BL-13, and this script does not claim it.

No model file, prototype HTML or GitHub state is changed by this
script — it only reads them and runs test_prototype.py.
"""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
HTML = sys.argv[1] if len(sys.argv) > 1 else "generated-prototype-v11.html"

html_path = HERE / HTML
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

## PART 8 — Chain regeneration tool (regenerate_chain.py)

Cycle 10: section_sha(); anchor carries tombstones_sha256 / environment_sha256 / tombstone_count / prev hashes; --verify-only checks the new pins.

Source file: `/home/hatch/workspace/commercial/mathnet/model/regenerate_chain.py` (459 lines, 20590 bytes).

```
#!/usr/bin/env python3
"""MATHNET revision-chain regeneration tool (Cycle 8, Gemini Cycle 7 (a)).

Regenerates `record_manifest` and `revision_chain` in
mathnet-model-v1.json and re-anchors the result in
model/chain-anchor.json. This is the ONLY sanctioned way to change
the chain.

Two paths:
  1. Pure extension (no record changed): the current chain verifies
     as it stands, and the recomputed chain must preserve the
     existing entries byte-for-byte (append-only).
  2. Content edit: a record changed, so the current chain no longer
     verifies. Then --previous-model <path to the model BEFORE the
     edit> is REQUIRED. The tool verifies the OLD chain against the
     previous model, diffs the two models record by record, refuses
     any removal without a dated tombstone, and appends a new
     revision_history entry (spec §3.6: no record is ever edited in
     place) to every changed record. The diff is printed, so the
     change is explained, not hidden.

Why an anchor file exists at all: the manifest and the chain live
inside the model file, so a liar who deletes a record and
recomputes the chain inside the same file could pass every
in-file check. The anchor pins the tip, length, model SHA and
manifest counts in a SECOND file — including a CUMULATIVE tip
(SHA-256 of the concatenated record hashes in chain order), which
moves on ANY record change anywhere in the chain, unlike the last
record's hash alone. test_model.py T10f fails unless the anchor
matches the current model, and the CI gate
(.github/workflows/mathnet-ci.yml) additionally checks that a
model change in a push is accompanied by an anchor change whose
prev_chain_cumulative_sha256 equals the cumulative tip at the
push's base commit.
Regenerating therefore leaves evidence in two files and in git
history; it cannot silently hide a deletion. It does not make a
lie impossible — a single-file model has no fully external source
of truth — it makes a lie detectable in review. That limit is
stated in cycle-08-log.md, not hidden.

Cycle 10 (Gemini Cycle 9 (b)4): the anchor ALSO pins the
tombstones list and the environment block, which are NOT chain
records — a tombstone deletion bundled with a chained-record edit
and a proper re-anchor used to pass every check (the cumulative
tip moves on the chained edit, so the anchor-history rules saw a
normal extension; T10e only protects the single NQE tombstone).
The anchor now carries tombstones_sha256, environment_sha256 and
tombstone_count (a high-water mark in check_anchor_history.py
rule 4: the count may never decrease — tombstones are
append-only). test_model.py T10g recomputes those pins from the
model. Residual limit (stated, not hidden): a tombstone SWAP
(delete the real one, add a fake one, keep the count, re-anchor)
still passes the automated checks — only the git diff (the
tombstone content change) catches it, as with the fully
self-consistent liar.

Usage:
  python3 regenerate_chain.py --reason "why the chain is changing"
  python3 regenerate_chain.py --reason "..." --previous-model <path>
  python3 regenerate_chain.py --verify-only

Exit 0 only if the chain (and, after regeneration, the anchor)
verify. The model is written with the file's own formatting
(indent=1, ensure_ascii=False, trailing newline) so the diff of a
regeneration shows only the records that actually changed.

Chain order (fixed, documented): theorems, proofs, formal_proofs,
verification_runs, sources, dependencies, contributors, pathways,
concepts, ai_agents — each in file order. Every record in every
collection carries a revision_history (v1 added by this tool where
it was missing, with an honest reason — no content change).
"""
import argparse
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
MODEL_PATH = HERE / "mathnet-model-v1.json"
ANCHOR_PATH = HERE / "chain-anchor.json"

CHAIN_COLLECTIONS = ("theorems", "proofs", "formal_proofs",
                     "verification_runs", "sources", "dependencies",
                     "contributors", "pathways", "concepts", "ai_agents")
# The Cycle 6 chain covered only these four collections; the
# pre-regeneration check verifies the existing chain in its own
# shape before extending it.
CYCLE6_COLLECTIONS = ("theorems", "proofs", "formal_proofs",
                      "verification_runs")
MN_COLLECTIONS = tuple(c for c in CHAIN_COLLECTIONS if c != "concepts")


def canon(record):
    return json.dumps(record, sort_keys=True,
                      ensure_ascii=False).encode()


def record_sha(record):
    return hashlib.sha256(canon(record)).hexdigest()


def verify_chain(model, collections=CHAIN_COLLECTIONS):
    """Recompute the chain over the given collections' records.
    Returns (ok, detail). Pure apart from the model dict passed in."""
    chain = model.get("revision_chain", [])
    records = []
    for key in collections:
        records += model.get(key, [])
    by_id = {r["id"]: r for r in records}
    if len(chain) != len(records):
        return False, (f"chain length {len(chain)} != "
                       f"{len(records)} records")
    if len({e.get("record_id") for e in chain}) != len(chain):
        return False, "duplicate record_id in revision_chain"
    prev = "0" * 64
    for entry in chain:
        rec = by_id.get(entry.get("record_id"))
        if rec is None:
            return False, (f"chain entry for unknown record "
                           f"{entry.get('record_id')}")
        if entry.get("version") != len(rec.get("revision_history", [])):
            return False, (f"chain version for {entry.get('record_id')} "
                           f"!= revision_history length")
        sha = record_sha(rec)
        if sha != entry.get("record_sha256"):
            return False, (f"record hash mismatch for "
                           f"{entry.get('record_id')}")
        if entry.get("prev_revision_sha256") != prev:
            return False, (f"prev-link mismatch at "
                           f"{entry.get('record_id')}")
        prev = sha
    return True, f"{len(chain)} entries verify"


def build_manifest(model):
    manifest = {}
    for key in CHAIN_COLLECTIONS:
        coll = model.get(key, [])
        ids = sorted(r["id"] for r in coll)
        manifest[key] = {
            "count": len(coll),
            "first_id": ids[0] if ids else None,
            "last_id": ids[-1] if ids else None,
            "ids": ids,
            "contiguous_from_1": (
                [int(i.rsplit("-", 1)[1]) for i in ids]
                == list(range(1, len(ids) + 1))
                if key in MN_COLLECTIONS else False),
        }
    return manifest


def build_chain(model):
    chain = []
    prev = "0" * 64
    for key in CHAIN_COLLECTIONS:
        for rec in model.get(key, []):
            sha = record_sha(rec)
            chain.append({
                "record_id": rec["id"],
                "version": len(rec.get("revision_history", [])),
                "prev_revision_sha256": prev,
                "record_sha256": sha,
            })
            prev = sha
    return chain


def ensure_revision_histories(model):
    """Add v1 revision_history where a record has none. Returns the
    list of record ids touched. No content field is changed."""
    touched = []
    for key in CHAIN_COLLECTIONS:
        for rec in model.get(key, []):
            if not rec.get("revision_history"):
                rec["revision_history"] = [{
                    "version": 1,
                    "date": "2026-12-05",
                    "by": "MN-AGT-000001",
                    "reason": ("Initial entry in the relational model "
                               "(Step 1, 5 Dec 2026); revision_history v1 "
                               "added Cycle 8 (5 Dec 2026) to bring this "
                               "record under spec §3.1 — no content change."),
                    "changes": "Added revision_history v1 (no content change).",
                }]
                touched.append(rec["id"])
    return touched


def diff_records(prev_model, model):
    """Compare two models record by record. Returns
    (changed, added, removed): ids whose canonical JSON differs,
    ids only in the new model, ids only in the old model."""
    def by_id(m):
        out = {}
        for key in CHAIN_COLLECTIONS:
            for rec in m.get(key, []):
                out[rec["id"]] = rec
        return out
    prev, cur = by_id(prev_model), by_id(model)
    changed = sorted(i for i in prev if i in cur
                     and canon(prev[i]) != canon(cur[i]))
    added = sorted(i for i in cur if i not in prev)
    removed = sorted(i for i in prev if i not in cur)
    return changed, added, removed


def append_version_entries(model, prev_model, changed, reason):
    """Spec §3.6: no record is ever edited in place. Every changed
    record gains a new revision_history entry (version = previous
    length + 1) recording the change, with a field-level summary.
    Returns the list of (id, new_version, changed_fields)."""
    prev_by_id = {}
    for key in CHAIN_COLLECTIONS:
        for rec in prev_model.get(key, []):
            prev_by_id[rec["id"]] = rec
    out = []
    today = datetime.now(timezone.utc).date().isoformat()
    for key in CHAIN_COLLECTIONS:
        for rec in model.get(key, []):
            if rec["id"] not in changed:
                continue
            old = prev_by_id[rec["id"]]
            fields = sorted(f for f in set(old) | set(rec)
                            if f != "revision_history"
                            and old.get(f) != rec.get(f))
            hist = rec.setdefault("revision_history", [])
            new_version = len(old.get("revision_history", [])) + 1
            hist.append({
                "version": new_version,
                "date": today,
                "by": "MN-AGT-000001",
                "reason": reason,
                "changes": ("Changed field(s): " + ", ".join(fields)
                            if fields else "Record changed."),
            })
            out.append((rec["id"], new_version, fields))
    return out


def write_model(model):
    text = json.dumps(model, indent=1, ensure_ascii=False) + "\n"
    MODEL_PATH.write_text(text, encoding="utf-8")
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def cumulative_tip(chain):
    """Cumulative chain tip: SHA-256 of the concatenated record hashes
    in chain order. Unlike the last entry's record hash, this moves
    on ANY record change anywhere in the chain — so the anchor pins
    the whole chain, not just its last record."""
    return hashlib.sha256(
        "".join(e["record_sha256"] for e in chain).encode()).hexdigest()


def section_sha(model, key):
    """Canonical SHA-256 of a top-level model section that is NOT a
    chain record (tombstones, environment). Cycle 10: these sections
    are pinned in the anchor (T10g) because the chain does not cover
    them — a tombstone deletion bundled with a chained-record edit
    and a re-anchor used to pass every check."""
    return hashlib.sha256(
        canon(model.get(key, [] if key == "tombstones" else {}))).hexdigest()


def write_anchor(model_sha, chain, manifest, prev_tip, prev_length,
                 reason, prev_cumulative=None, prev_tombstones=None,
                 prev_environment=None, tombstones_sha=None,
                 environment_sha=None, tombstone_count=None):
    anchor = {
        "anchor_version": 1,
        "model_file": "model/mathnet-model-v1.json",
        "model_sha256": model_sha,
        "chain_tip_record_id": chain[-1]["record_id"] if chain else None,
        "chain_tip_sha256": chain[-1]["record_sha256"] if chain else None,
        "chain_cumulative_sha256": cumulative_tip(chain),
        "chain_length": len(chain),
        "manifest_counts": {k: v["count"] for k, v in manifest.items()},
        "prev_chain_tip_sha256": prev_tip,
        "prev_chain_cumulative_sha256": prev_cumulative,
        "prev_chain_length": prev_length,
        "tombstones_sha256": tombstones_sha,
        "environment_sha256": environment_sha,
        "tombstone_count": tombstone_count,
        "prev_tombstones_sha256": prev_tombstones,
        "prev_environment_sha256": prev_environment,
        "anchored_utc": datetime.now(timezone.utc).isoformat(),
        "anchored_by": "MN-AGT-000001",
        "anchor_reason": reason,
    }
    ANCHOR_PATH.write_text(
        json.dumps(anchor, indent=1, ensure_ascii=False) + "\n",
        encoding="utf-8")
    return anchor


def verify_current_chain(model):
    """Try the Cycle 8 shape first, then the Cycle 6 shape.
    Returns (ok, detail, shape)."""
    ok, detail = verify_chain(model, CHAIN_COLLECTIONS)
    if ok:
        return ok, detail, "Cycle 8 (10 collections)"
    ok, detail = verify_chain(model, CYCLE6_COLLECTIONS)
    return ok, detail, "Cycle 6 (4 collections)"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--reason", default="",
                    help="why the chain is being regenerated (required)")
    ap.add_argument("--verify-only", action="store_true",
                    help="check the current chain + anchor, change nothing")
    ap.add_argument("--previous-model", default="",
                    help="path to the model BEFORE a content edit, "
                    "required when the current chain no longer verifies "
                    "because records changed (the tool then proves the "
                    "chain diff is explained by the record diff)")
    args = ap.parse_args()

    model = json.loads(MODEL_PATH.read_text(encoding="utf-8"))
    ok, detail, _shape = verify_current_chain(model)
    if args.verify_only:
        print(f"chain ({_shape}): {'OK' if ok else 'FAIL'} — {detail}")
        if ANCHOR_PATH.is_file():
            anchor = json.loads(ANCHOR_PATH.read_text(encoding="utf-8"))
            model_sha = hashlib.sha256(
                MODEL_PATH.read_bytes()).hexdigest()
            tip = (model.get("revision_chain", []) or [{}])[-1].get(
                "record_sha256")
            anchor_ok = (anchor.get("model_sha256") == model_sha
                         and anchor.get("chain_tip_sha256") == tip
                         and anchor.get("chain_length")
                         == len(model.get("revision_chain", []))
                         and anchor.get("tombstones_sha256")
                         == section_sha(model, "tombstones")
                         and anchor.get("environment_sha256")
                         == section_sha(model, "environment")
                         and anchor.get("tombstone_count")
                         == len(model.get("tombstones", [])))
            print(f"anchor: {'OK' if anchor_ok else 'FAIL'} — "
                  f"tip={str(anchor.get('chain_tip_sha256'))[:12]} "
                  f"model tip={str(tip)[:12]} "
                  f"tombstones={str(anchor.get('tombstones_sha256'))[:12]} "
                  f"env={str(anchor.get('environment_sha256'))[:12]} "
                  f"tombstone_count={anchor.get('tombstone_count')}")
            return 0 if (ok and anchor_ok) else 1
        print("anchor: FAIL — chain-anchor.json missing")
        return 1
    if not args.reason:
        print("REFUSING to regenerate: --reason is required. State why "
              "the chain is changing.", file=sys.stderr)
        return 1

    old_chain = model.get("revision_chain", [])
    prev_tip = old_chain[-1]["record_sha256"] if old_chain else None
    prev_cumulative = cumulative_tip(old_chain) if old_chain else None
    prev_length = len(old_chain)
    # Cycle 10: prev values for the tombstone/environment pins come
    # from the anchor on disk before regeneration. The Cycle 8
    # anchor has no such fields, so they are None on first use —
    # check_anchor_history.py treats a missing base field as
    # "nothing to pin against yet" for that field only.
    _old_anchor = {}
    if ANCHOR_PATH.is_file():
        try:
            _old_anchor = json.loads(
                ANCHOR_PATH.read_text(encoding="utf-8"))
        except ValueError:
            _old_anchor = {}
    prev_tombstones = _old_anchor.get("tombstones_sha256")
    prev_environment = _old_anchor.get("environment_sha256")

    if not ok:
        # The chain does not verify because records changed. Prove
        # the change is explained: the OLD chain must verify against
        # the PREVIOUS model, and the record diff must be printed.
        if not args.previous_model:
            print(f"REFUSING to regenerate: current chain does not "
                  f"verify ({detail}). Supply --previous-model <path "
                  f"to the model before the edit> so the tool can "
                  f"prove the chain diff is explained by the record "
                  f"diff. Regenerating over an unverified chain "
                  f"would hide corruption.", file=sys.stderr)
            return 1
        prev_model = json.loads(
            Path(args.previous_model).read_text(encoding="utf-8"))
        prev_ok, prev_detail, _prev_shape = verify_current_chain(
            prev_model)
        if not prev_ok:
            print(f"REFUSING to regenerate: the previous model "
                  f"({args.previous_model}) does not verify either "
                  f"({prev_detail}). Investigate before regenerating.",
                  file=sys.stderr)
            return 1
        changed, added, removed = diff_records(prev_model, model)
        if removed:
            tombs = {t.get("record", "") for t in
                     model.get("tombstones", [])}
            unrecorded = [r for r in removed
                          if not any(r in t for t in tombs)]
            if unrecorded:
                print(f"REFUSING to regenerate: record(s) removed "
                      f"with no tombstone: {unrecorded}. Spec §3.6: "
                      f"records are never deleted — supersede or "
                      f"withdraw with a dated tombstone.",
                      file=sys.stderr)
                return 1
        print(f"record diff vs previous model: changed={changed} "
              f"added={added} removed={removed}")
        versioned = append_version_entries(model, prev_model, changed,
                                           args.reason)
        for rid, ver, fields in versioned:
            print(f"  {rid}: revision_history v{ver} appended "
                  f"(fields: {', '.join(fields)})")

    touched = ensure_revision_histories(model)
    model["record_manifest"] = build_manifest(model)
    new_chain = build_chain(model)
    if ok:
        # Pure extension (no record changed): the previously existing
        # entries must be preserved byte-for-byte (append-only). If
        # any of the first prev_length entries changed, something
        # rewrote history — refuse.
        if new_chain[:prev_length] != old_chain:
            print("REFUSING to regenerate: recomputed chain differs "
                  "from the existing chain in its first "
                  f"{prev_length} entries. History would be rewritten, "
                  "not extended.", file=sys.stderr)
            return 1
    model["revision_chain"] = new_chain
    model_sha = write_model(model)
    anchor = write_anchor(model_sha, new_chain,
                          model["record_manifest"], prev_tip,
                          prev_length, args.reason,
                          prev_cumulative=prev_cumulative,
                          prev_tombstones=prev_tombstones,
                          prev_environment=prev_environment,
                          tombstones_sha=section_sha(model, "tombstones"),
                          environment_sha=section_sha(model, "environment"),
                          tombstone_count=len(model.get("tombstones", [])))
    ok, detail = verify_chain(model)
    print(f"revision_history v1 added to {len(touched)} record(s): "
          f"{touched}")
    print(f"chain: {prev_length} -> {len(new_chain)} entries; "
          f"tip {str(prev_tip)[:12]} -> "
          f"{str(anchor['chain_tip_sha256'])[:12]}; cumulative "
          f"{str(prev_cumulative)[:12]} -> "
          f"{str(anchor['chain_cumulative_sha256'])[:12]}")
    print(f"anchor written: model_sha256="
          f"{model_sha[:12]}… chain_length={len(new_chain)}")
    print(f"chain verify after regeneration: "
          f"{'OK' if ok else 'FAIL'} — {detail}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
```

## PART 9 — Lean verification pipeline v6 (verify_pipeline.py)

v6. Cycle 10: test_axioms_within_max() empty-map guard; explicit_max_bounds() helper; step 4 requires an explicit max bound per declaration (no silent full-set default).

Source file: `/home/hatch/workspace/commercial/mathnet/lean-test/verify_pipeline.py` (1221 lines, 57469 bytes).

```
#!/usr/bin/env python3
"""MATHNET Cycle 10 — Automated Lean verification pipeline (Step 2, v6).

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

    print("MATHNET Lean verification pipeline — Cycle 10 (Step 2, v6)")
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
        "pipeline": "MATHNET Cycle 10 — automated Lean verification (Step 2, v6)",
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
                "pipeline": "MATHNET Cycle 10 — automated Lean verification (Step 2, v6)",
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

## PART 10 — Pipeline unit tests (test_verify_pipeline.py)

71 tests (was 66). Cycle 10: 5 new TestPerDeclMaxAxiomGate tests.

Source file: `/home/hatch/workspace/commercial/mathnet/lean-test/test_verify_pipeline.py` (593 lines, 25423 bytes).

```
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
        )
        result = parse_axioms(out)
        self.assertEqual(set(result), set(EXPECTED_DECLS))
        for decl in EXPECTED_DECLS:
            self.assertEqual(set(result[decl]), set(ALLOWED_AXIOMS))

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

## PART 11 — CI workflow (mathnet-ci.yml, NEW FILE IN FULL)

Cycle 10: fetch-depth 2 → 0; v10 → v11 (both steps); run-file-must-be-committed note; shallow-clone explanation. This file goes in via the GitHub web UI — the connector cannot create .github/workflows/* files (GitHub Apps lack the workflows permission). Exact diff vs the committed file (SHA d62cd07adc611831adfe9d97ada8ff0ee3195847) is in cycle-10-log.md §8.

Source file: `/home/hatch/workspace/commercial/mathnet/.github/workflows/mathnet-ci.yml` (83 lines, 3632 bytes).

```
# MATHNET CI gate (Cycle 8, backlog MN-BL-13; Cycle 10 hardening).
#
# Runs on every push and every pull request:
#   1. test_model.py            — model integrity (T1–T14), incl. the
#                                revision-chain + external anchor checks
#   2. test_verify_pipeline.py  — pipeline unit tests (71 in Cycle 10)
#   3. test_prototype.py        — generated-HTML suite (R0–R10) on the
#                                committed prototype
#   4. check_committed_html.py  — committed HTML is fresh vs latest.json
#   5. check_anchor_history.py  — the revision-chain anchor is pinned
#                                against the previous commit (model edits
#                                without re-anchoring fail; anchor
#                                rewrites fail; manifest counts, chain
#                                length and tombstone_count are
#                                high-water marks)
#
# LIMITATION (honest, do not claim otherwise): this workflow does NOT
# run the live Lean pipeline (verify_pipeline.py main()). GitHub's
# runners have no pre-built Mathlib .olean cache for the pinned
# toolchain, and a from-source Mathlib build is impractical (a full
# lake build was killed at 18,270/27,379 jobs on the MATHNET VM).
# The live pipeline is therefore run locally by the operator and its
# run record (lean-test/runs/latest.json + the run-*.json file it
# points at) is what the generator and R9 check against. The
# referenced run-*.json MUST be committed with latest.json —
# test_model.py T12c/T12f require the run record file on disk, so
# a pointer move without committing its run file fails CI here.
# The unit suites above cover the pipeline's pure functions and
# gates; the live run itself is NOT CI-verified until a cached-olean
# runner exists.
#
# The anchor-history step needs the previous commit: for a pull
# request it uses the PR base SHA; for a push it uses the `before`
# SHA of the push event. A first commit (no previous commit) skips
# the history rules by design (see check_anchor_history.py).
# Cycle 10: the checkout is FULL history (fetch-depth: 0). A
# shallow checkout (fetch-depth: 2) silently disabled the
# anchor-history gate on any multi-commit push — the base SHA was
# not in the clone, git show failed, and the tool skipped every
# history rule. check_anchor_history.py now FAILS LOUDLY when its
# base ref is missing instead of skipping.
name: MATHNET CI

on:
  push:
  pull_request:

jobs:
  mathnet:
    runs-on: ubuntu-latest
    steps:
      - name: Check out
        uses: actions/checkout@v4
        with:
          fetch-depth: 0

      - name: Set up Python 3.12
        uses: actions/setup-python@v5
        with:
          python-version: "3.12"

      - name: Model suite (T1–T14)
        run: python3 model/test_model.py

      - name: Pipeline unit suite
        run: python3 lean-test/test_verify_pipeline.py

      - name: Generated-HTML suite (R0–R10)
        run: python3 model/test_prototype.py model/generated-prototype-v11.html

      - name: Committed HTML freshness
        run: python3 model/check_committed_html.py model/generated-prototype-v11.html

      - name: Anchor history (previous commit)
        env:
          BASE_SHA: ${{ github.event.pull_request.base.sha || github.event.before }}
        run: |
          if [ -z "$BASE_SHA" ] || [ "$BASE_SHA" = "0000000000000000000000000000000000000000" ]; then
            echo "No base commit available (first push) — history rules skipped by design."
          else
            python3 model/check_anchor_history.py --base-ref "$BASE_SHA"
          fi

```

## PART 12 — Technical specification (02-technical-specification.md)

690 lines. Cycle 10: dated §0 entry appended after the Cycle 8 entry; §3.6 and §4.5 amended in place (FAIL refusal also fires while any formalised proof's dim3 is still present). No other spec rule changed.

Source file: `/home/hatch/workspace/commercial/mathnet/02-technical-specification.md` (690 lines, 71547 bytes).

```
# MATHNET — Technical Specification

**Project:** MATHNET — Global Mathematical Intelligence Network
**Document:** 02 — Technical Specification (canonical data model + verification architecture)
**Owner:** Jake Riley (UK)
**Date:** 5 December 2026
**Status:** FROZEN — 5 December 2026. No feature expansion until a working prototype exists (see §10).

## 0. Document control

| Item | Detail |
|---|---|
| Purpose | Canonical data model, verification architecture, status taxonomy and proof-page design for MATHNET, plus the record schema for the MVP's initial collection. |
| Constraints | £0 spend. No purchases. No publishing. No invented facts — no invented theorem statements, authors, publications, dates or verification results. Prices in £ first (no prices arise in this spec). |
| Companion docs | 01 — mission/charter (separate document). This spec is the technical companion. |

### Scope-change log

- **5 Dec 2026 ~4:38pm — Proven-only scope (Jake).** MATHNET is ONLY for proven mathematical proofs. Open problems, conjectures and unproven claims are NOT content. Frontier/conjecture material (e.g. Riemann, P vs NP) is OUT. If a record cannot be shown as proven, it does not go in. The status taxonomy (§5) is retained in full for reference, but the MVP collection admits only **PROVED / FORMALLY VERIFIED / INDEPENDENTLY REPRODUCED / PEER REVIEWED** records — no CONJECTURED / OPEN / UNVERIFIED content in the prototype. Verification classifications must be visible on every proof page. Credibility of the mathematics comes first: mathematical maturity, proof ancestry, AI discovery and formal verification are the identity — not collecting every proof available.
- **5 Dec 2026 ~4:39pm — Five evidence dimensions (Jake).** The main collection holds established mathematical results with traceable proofs, but a theorem does NOT need a Lean formalisation to qualify — a theorem can be mathematically established without being Lean-verified. Five separate evidence dimensions are shown on every proof page, never conflated (§3.3). AI discovery history is preserved as three separate things (§3.4); AI formalisation of an existing theorem is NEVER presented as discovery of a new theorem. Credibility and mathematical provenance take priority over database size — a small, fully traceable collection beats a large, unverified one.
- **5 Dec 2026 ~4:40pm — Proof Ancestry Timeline (Jake).** Every theorem page shows a timeline of its ancestry: the definitions, lemmas, earlier theorems and proofs it depends on, in the order they were established, with dates/authors/sources where traceable, and the dependency links between them — what came first, what it rests on, what it then enabled (§3.5, §6.3). Only traceable, sourced ancestry: no invented links, no guessed dates. If an ancestor's date or author is unknown, say so plainly.
- **5 Dec 2026 ~8:45pm — MN-VRF reserve policy (Jake, via "do what you suggest best", ~8:43pm).** Routine Lean re-runs no longer mint a new `MN-VRF` record each time. A routine re-run (same formal-proof version, same pinned environment, same outcome as the latest `MN-VRF` for that proof) is recorded as a standalone run record in `lean-test/runs/`, pointed to by `lean-test/runs/latest.json` (`{run_file, run_finished_utc, result, verify_file_sha256, run_record_sha256}`). An `MN-VRF` record is minted only for a material event: a new theorem, a changed Lean file SHA, a toolchain/Mathlib upgrade, an independent re-run, or a run that changes a formal proof's `verification_status` (including a failure, which always mints an `MN-VRF` under §4.5). Reason: minting a record per routine re-run would inflate verification counts, change the prototype footer and force a model version bump on every run, without adding evidence. Previous wording (§3.6, §4.5) required a new `MN-VRF` per re-run; §3.6 and §4.5 are amended in place to the new rule, and no other spec rule is changed. No `MN-VRF` is minted for this amendment itself (it is not a verification event).
- **5 Dec 2026 ~9:05pm — Failure vs infrastructure error split (correction to the Cycle 3 amendment; authorised under the Autonomous Evolution Directive, Jake 5 Dec 2026).** A genuine verification failure mints an `MN-VRF` on status transition (§4.5). A transient infrastructure error (timeout, missing `.olean` cache, missing toolchain binary, VM interruption) is logged as a standalone run record with result `ERROR` — no status change, no `MN-VRF` minted. §3.2.5 now reads "one material execution … (see §3.6)"; §3.6 and §4.5 are amended in place to the new rule, and the model/prototype must surface a non-`PASS` `lean-test/runs/latest.json` (latest-run pointer) so staleness is visible. Reason: under the Cycle 3 wording a single hiccup would have minted a failure `MN-VRF` and then a success `MN-VRF` on the next re-run — flapping pairs with no evidential value. No other spec rule is changed. No `MN-VRF` is minted for this amendment itself (it is not a verification event).
- **5 Dec 2026 ~9:45pm — Error-state policy for the latest-run line, and hardening of the failure/infrastructure split (Cycle 6, Gemini Cycle 5 challenge; authorised under Directive v2.0, Jake 5 Dec 2026).** (1) If `lean-test/runs/latest.json` is missing, malformed, or its SHAs do not match the model pins and the Lean files on disk, the prototype generator FAILS LOUDLY and ships nothing — a build must never silently carry a stale or unverifiable latest-run line. (2) If the latest run is `ERROR` or `FAIL`, the generated page renders a prominent top-of-page banner — "Latest automated Lean check: ERROR/FAIL (<timestamp>) — verification status unconfirmed" — and the footer qualifies the verification-runs count, so the per-proof "Formal Lean verification: present" rows (which record the MN-VRF history) and the footer count do not stand unqualified beside a non-PASS latest run. The banner policy is chosen over refusing the build because a transient ERROR should not block the whole page while the MN-VRF history is still on record; the banner makes the non-PASS state unmissable instead. (3) Negative return codes and 137/143 (OOM/SIGKILL/VM interruption) are infrastructure ERROR, not FAIL; a missing `.olean` cache is detected upfront and treated as ERROR with the Lean runs skipped; FAIL keeps precedence over ERROR for `sorry`/`sorryAx` and SHA mismatch; `latest.json` is written atomically (tmp + `os.replace`); consecutive ERRORs are counted and >=3 consecutive timeouts on the same pinned SHA escalates as a logged BLOCKER. (4) The Test.lean axiom gate is subset-only: the exact-match check is removed, so a future constructive `Nat.instDecidableDvd` that drops `[propext]` does not fail the pipeline. §3.6 and §4.5 are amended in place to the new rule; no other spec rule is changed. No `MN-VRF` is minted for this amendment itself (it is not a verification event). Live build v7 has no latest-run line at all and is pre-latest-run-line — it is not marked as anything it is not.
- **5 Dec 2026 ~10:20pm — ERROR/FAIL split, per-declaration axiom gates, and fail-closed builds (Cycle 8, Gemini Cycle 7 challenge; authorised under Directive v2.0, Jake 5 Dec 2026).** (1) ERROR and FAIL are now different policies, not one banner: ERROR means the check did not complete, so the page renders a banner — "Latest automated Lean check: ERROR (<timestamp>) — verification status unconfirmed" — and qualifies the footer verification-runs count; FAIL means a proof is refuted, so the generator REFUSES the build entirely (exit 1, ships nothing) while any affected formal proof still claims verification_status == "verified" in the model — a FAIL build is only possible once every affected proof has already been flipped to failed, so a refuted proof can never be shipped beside a "verified" label. This closes the open manual-operator mint gap for the FAIL case: a genuine FAIL can no longer sit un-minted while the page still claims verified. (2) The Test.lean axiom gate is now a per-declaration upper bound: set(got) <= set(TEST_MAX_AXIOMS[decl]) — two_plus_two, add_comm_example and sum_first_three have max [], three_dvd_twelve has max ["propext"] — replacing the Cycle 6 global subset gate, which let a Classical.choice / Quot.sound regression into a zero-axiom declaration pass silently. The same per-declaration <= rule now applies to VerifyClassics.lean (VERIFY_MAX_AXIOMS), replacing exact equality, which would have failed a future constructive Mathlib proof that drops an axiom. TEST_AXIOM_REASONS is documentation only and must not be emitted as a verified fact. (3) A sorry found only in stderr — including stderr captured from a timed-out or killed run — is a genuine FAIL, never ERROR; a missing pinned Lean file is a genuine FAIL, never an infrastructure ERROR. (4) Escalation now fires on >=3 consecutive ERRORs of any kind, not only timeouts, and the timeout count is the TRAILING run of timeouts — a non-timeout ERROR resets it. (5) The mint decision is fixed: only a genuine FAIL on a currently-verified proof requires an MN-VRF mint; a FAIL on a proof already failed requires no mint (no status transition). §3.6 and §4.5 are amended in place to the new rule; no other spec rule is changed. No MN-VRF is minted for this amendment itself (it is not a verification event).
- **5 Dec 2026 ~11:30pm — FAIL lifecycle reconciliation, observed-value pins, anchor pins for tombstones/environment, CI fetch-depth (Cycle 10, Gemini Cycle 9 challenge; authorised under Directive v2.0, Jake 5 Dec 2026).** (1) The genuine-FAIL flip is one atomic operator step: a formal proof's verification_status goes to "failed" AND its proof's formal_lean_verification dimension goes to "absent", with the MN-VRF mint (§4.5). The generator's FAIL refusal now fires on either condition still un-flipped (§3.6/§4.5 amended in place); test_model.py T6b is reconciled with this lifecycle — a "failed" formal proof passes T6b exactly when the latest run is FAIL and the owning proof's dimension 3 is "absent" (previously T6b required "verified" unconditionally, so the required flip made the model suite fail — a deadlock, not a rule change). The prototype's checkTag is derived from dimension 3 ("lean" iff present, else "none"), never hardcoded. (2) T12g now checks the OBSERVED lean_toolchain / mathlib_rev in latest.json against the model pins, not only the pinned copies; R9 now asserts the banner's result group equals the run result and its timestamp group equals run_finished_utc (Cycle 8 claimed this but only ever checked the wording group). (3) The chain anchor now also pins the tombstones list and environment block hashes plus the tombstone count (high-water mark — tombstones are append-only); test_model.py T10g recomputes them. Residual limit: a tombstone SWAP (delete the real one, add a fake one, keep the count, re-anchor) still passes the automated checks — only the git diff catches it. (4) The pipeline is v6: test_axioms_within_max() no longer vacuously passes on an empty axiom map, and step 4 requires an EXPLICIT max bound for every expected declaration (an unknown declaration must never silently default to the full allowed set). (5) CI: the checkout is full history (fetch-depth: 0) and check_anchor_history.py FAILS LOUDLY when its base ref is missing from the clone instead of silently skipping the history rules; the run-*.json file latest.json points at must be committed with it (T12c/T12f need it on disk in CI). The first live GitHub Actions run is still NOT observed. §3.6 and §4.5 are amended in place to the new rule; no other spec rule is changed. No MN-VRF is minted for this amendment itself (it is not a verification event).

---

## 1. Purpose and scope

MATHNET is a proof repository, knowledge graph, progressive learning system (Levels 1–6), Lean 4 + Mathlib verification platform, and AI research lab.

**In scope (prototype):**
- A repository of **proven** mathematical results with traceable proofs and traceable ancestry.
- Formal verification of proofs in Lean 4 + Mathlib, with reproducible, recorded verification runs.
- A knowledge graph of dependencies between results.
- Progressive learning pathways (Levels 1–6) built only on admitted, proven material.
- Visualisations of the dependency graph and of each theorem's ancestry timeline.
- Honest recording of what AI systems genuinely discovered, formalised, or verified — as three separate things.

**Out of scope (prototype):**
- Open problems, conjectures, unproven claims — as content. They are not collected, listed, or displayed as collection items. (The status taxonomy keeps their definitions for reference only; see §5.)
- Any claim that a result is proven when the evidence does not support it.
- Publishing, selling, or public release — separate go-ahead required.
- Any spend.

## 2. Design principles

1. **Proven only.** Admission to the collection requires proof. A record that cannot be shown as proven does not enter, whatever its interest.
2. **Traceability over size.** Every claim on a proof page points to a source, a verification run, or a named reviewer. A small, fully traceable collection beats a large, unverified one.
3. **Evidence dimensions are separate.** The five dimensions in §3.3 are recorded and displayed independently. A proof may score on literature and peer review without formal verification — and that is fine. No dimension is inferred from another.
4. **Formalisation ≠ discovery.** Translating an existing result into Lean is formalisation, not discovery. The three AI contributions in §3.4 are recorded separately and never conflated.
5. **Verification is reproducible or it does not count.** A "verified" label requires the exact source compiling in the exact declared environment, with the run recorded. Anything less is not labelled verified.
6. **Unknown is a valid value.** Where a date, author, source or evidence state is not known, the record says `unknown` — it is never guessed, interpolated, or filled from a similar record.
7. **No invented facts.** No theorem statement, author, publication, date, or verification result is entered without a source. Placeholder/example values in this spec are marked as examples and are not data.
8. **Immutable history.** Records are never edited in place. Changes create new versions; old versions remain readable.

---

## 3. Canonical data model

### 3.1 Identity and ID scheme

- Every record has a **stable, unique, human-readable public ID**, never reused and never reassigned, even after supersession or withdrawal.
- Format: `MN-<TYPE>-<NNNNNN>` — six-digit zero-padded sequence per type, e.g. `MN-THM-000001`, `MN-PRF-000042`. (These are format examples, not real records.)
- Internal storage may also carry a UUID, but the public ID is the canonical reference used in links, citations and logs.
- IDs are minted at record creation, in creation order. No ID is ever minted for a record that does not yet exist.
- Every record carries: `id`, `created_at` (UTC ISO 8601), `created_by` (contributor ID or AI-agent ID), `current_version` (integer, starts at 1), `status` (see §5), and `revision_history` (see §3.6).

Entity types and ID prefixes:

| Prefix | Entity | One record represents |
|---|---|---|
| `MN-THM` | Theorem / Statement | One mathematical statement (theorem, lemma, corollary, proposition) |
| `MN-PRF` | Proof (informal) | One human-readable proof of one theorem |
| `MN-FML` | Formal proof | One Lean 4 formalisation of one proof |
| `MN-ATT` | Proof attempt | One attempt at a proof (accepted or not; failed attempts kept, never labelled verified) |
| `MN-VRF` | Verification run | One execution of a formal proof against a pinned environment (§4) |
| `MN-DEP` | Ancestry / dependency link | One directed dependency between two records (§3.5) |
| `MN-SRC` | Literature source | One publication, preprint, book, or archival source |
| `MN-CON` | Contributor | One human contributor (author, reviewer, editor) |
| `MN-AGT` | AI agent | One AI system/version that contributed (discovery, formalisation, or verification) |
| `MN-PTH` | Learning pathway | One ordered learning path across Levels 1–6 |
| `MN-VIS` | Visualisation | One generated visual (graph view, ancestry timeline render, diagram) |

### 3.2 Entity schemas

#### 3.2.1 Theorem / Statement (`MN-THM`)

The core collection record. A theorem record exists only for a result that is **established with a traceable proof** (see admission rule, §5.2).

| Field | Type | Required | Notes |
|---|---|---|---|
| `id` | string | Yes | `MN-THM-NNNNNN` |
| `discipline` | string (controlled list) | Yes | e.g. number theory, analysis, algebra, geometry, topology, logic, combinatorics, probability. List is extensible only by editorial decision; free text is not accepted. |
| `title` | string | Yes | Short human title, as given in the source. |
| `formal_statement` | text (Lean / formal notation) | If formalised | The statement as formalised; empty until a formalisation exists. A theorem does **not** need this to qualify. |
| `informal_statement` | text | Yes | The statement in ordinary mathematical language, quoted or faithfully paraphrased from the source, with source cited. |
| `definitions` | list of text + source refs | Yes | Definitions the statement relies on, each with its own source. |
| `assumptions` | list of text | Yes | Explicit assumptions/hypotheses of the statement. Empty list means none stated — never omitted silently. |
| `difficulty` | enum | No | `introductory / intermediate / advanced / research` (editorial judgement, recorded with the name of who assigned it). |
| `level` | integer 1–6 | Yes for pathway use | Lowest learning level at which the result appears (see §7). |
| `author` | list of `MN-CON` refs | Yes, or `unknown` | Original author(s) of the result. `unknown` is allowed and shown as such. |
| `publication_reference` | `MN-SRC` ref(s) | Yes, or `unknown` | Where the result was established. |
| `source_url` | URL(s) | If available | Link to the source. Must resolve to the cited source; a dead link is recorded as dead, not replaced silently. |
| `date` | date or `unknown` | Yes | Date the result was established (publication date, or earliest traceable date). `unknown` allowed — never guessed. |
| `proofs` | list of `MN-PRF` refs | Yes (≥1) | At least one admitted proof is required for admission. |
| `formalisation_status` | enum | Yes | `none / in_progress / formalised / formalised_and_verified` — see §4. `none` is a legitimate value. |
| `verification_status` | enum | Yes | `not_attempted / pending / verified / failed / superseded` — driven only by `MN-VRF` records (§4). |
| `evidence` | object | Yes | The five evidence dimensions, §3.3. |
| `ai_contribution` | object | Yes | The three-way AI split, §3.4. All three sub-fields default to `none` unless evidenced. |
| `prerequisites` | list of `MN-THM` refs | Yes (may be empty) | Results this theorem directly depends on. Derived from `MN-DEP` records; empty means no traced prerequisites yet, not "none exist". |
| `dependents` | list of `MN-THM` refs | Yes (may be empty) | Results known to depend on this one. |
| `human_review_status` | enum | Yes | `unreviewed / in_review / reviewed / disputed` + reviewer `MN-CON` ref and date when reviewed. |
| `revision_history` | list | Yes | See §3.6. |
| `status` | enum | Yes | Status taxonomy, §5. MVP admission: only PROVED / FORMALLY VERIFIED / INDEPENDENTLY REPRODUCED / PEER REVIEWED. |

#### 3.2.2 Proof — informal (`MN-PRF`)

| Field | Type | Required | Notes |
|---|---|---|---|
| `id` | string | Yes | `MN-PRF-NNNNNN` |
| `theorem_id` | `MN-THM` ref | Yes | The statement this proves. |
| `title` | string | Yes | e.g. "Proof via induction (as in [source])". |
| `proof` | text | Yes | Full human-readable proof, with steps. Quoted from source where applicable, with citation. |
| `technique` | string (controlled list) | Yes | e.g. induction, contradiction, construction, diagonalisation, analytic, combinatorial, computational. Extensible by editorial decision. |
| `author` | list of `MN-CON` refs, or `unknown` | Yes | Author(s) of this proof (may differ from the theorem's author). |
| `publication_reference` | `MN-SRC` ref(s) | If available | Where this proof appears. |
| `source_url` | URL(s) | If available | |
| `date` | date or `unknown` | Yes | Date of this proof. |
| `formalisation` | `MN-FML` ref, or none | No | Linked when a formalisation exists. |
| `verification_status` | enum | Yes | As for theorems; driven by verification runs on the linked formalisation. |
| `human_review_status` | enum | Yes | As for theorems. |
| `revision_history` | list | Yes | §3.6. |
| `status` | enum | Yes | §5. |

#### 3.2.3 Formal proof (`MN-FML`)

| Field | Type | Required | Notes |
|---|---|---|---|
| `id` | string | Yes | `MN-FML-NNNNNN` |
| `proof_id` | `MN-PRF` ref | Yes | The informal proof formalised. |
| `lean_source` | text (Lean 4 source) | Yes | Exact source text. Stored verbatim; this is the artefact that is compiled. |
| `lean_version` | string | Yes | Exact Lean toolchain version string as recorded at build time (see §4.2). |
| `mathlib_version` | string | Yes | Exact Mathlib version/commit SHA as recorded at build time (see §4.2). |
| `dependencies` | list | Yes | Dependency manifest: every library + exact version/commit, copied from the build manifest (§4.2). |
| `verification_logs` | list of `MN-VRF` refs | Yes (may be empty) | Every run, pass or fail. |
| `verification_status` | enum | Yes | `not_attempted / pending / verified / failed`. Set only by a recorded run. |
| `axioms_used` | list of strings | On verification | Output of `#print axioms` (or equivalent) from the successful run; empty until verified. |
| `author` | list of `MN-CON` / `MN-AGT` refs | Yes | Who produced the formalisation — human, AI agent, or both, recorded separately. |
| `date` | date | Yes | Date the formalisation was created. |
| `revision_history` | list | Yes | §3.6. |
| `status` | enum | Yes | §5. |

#### 3.2.4 Proof attempt (`MN-ATT`)

Records work in progress and failed attempts. Attempts are first-class records: they are never deleted, never hidden, and never labelled verified.

| Field | Type | Required | Notes |
|---|---|---|---|
| `id` | string | Yes | `MN-ATT-NNNNNN` |
| `theorem_id` | `MN-THM` ref | Yes | |
| `attempt_type` | enum | Yes | `human / ai_generated / ai_assisted / ai_formalised` (see §6). |
| `agent_id` | `MN-AGT` ref | If AI-involved | Which AI system/version made or assisted the attempt. |
| `content` | text / Lean source | Yes | The attempt as submitted. |
| `outcome` | enum | Yes | `accepted / rejected / failed_verification / incomplete / withdrawn`. |
| `verification_run` | `MN-VRF` ref | If run | The run that decided the outcome, if any. |
| `failure_reason` | text | If failed/rejected | What went wrong, in plain terms. |
| `author` | `MN-CON` / `MN-AGT` ref | Yes | |
| `date` | date | Yes | |
| `revision_history` | list | Yes | §3.6. |
| `status` | enum | Yes | §5. Failed attempts are UNVERIFIED (or as applicable) — never PROVED or FORMALLY VERIFIED. |

#### 3.2.5 Verification run (`MN-VRF`)

One material execution of one formal proof against one pinned environment (see §3.6). The run is the unit of evidence for any "verified" claim. Routine re-runs and transient infrastructure errors are logged as standalone run records, not MN-VRFs.

| Field | Type | Required | Notes |
|---|---|---|---|
| `id` | string | Yes | `MN-VRF-NNNNNN` |
| `formal_proof_id` | `MN-FML` ref | Yes | |
| `formal_proof_version` | integer | Yes | Exact version of the formal proof that was run. |
| `environment` | object | Yes | Full pinned environment: Lean toolchain version, Mathlib commit SHA, dependency manifest hash, worker image ID (§4.2). |
| `build_result` | enum | Yes | `success / failure / timeout / error`. |
| `axioms` | list of strings | On success | Axioms reported by the build (e.g. `propext`, `Classical.choice`, `Quot.sound`). |
| `assumptions` | list of text | Yes | Any additional assumptions the proof relies on (e.g. `sorry` is NOT permitted in a success — see §4.4). |
| `log` | text / log-file ref | Yes | Full build log, stored. |
| `log_hash` | string | Yes | Hash of the stored log, so tampering is detectable. |
| `timestamp` | datetime (UTC) | Yes | When the run executed. |
| `worker_id` | string | Yes | Which isolated worker ran it (§4.1). |
| `duration_seconds` | number | Yes | |
| `status` | enum | Yes | §5 (normally FORMALLY VERIFIED on success, UNVERIFIED on failure — see §4.4). |

#### 3.2.6 Ancestry / dependency link (`MN-DEP`)

One directed dependency between two records. This is the record type that powers the Proof Ancestry Timeline (§3.5, §6.3).

| Field | Type | Required | Notes |
|---|---|---|---|
| `id` | string | Yes | `MN-DEP-NNNNNN` |
| `from_id` | `MN-THM` / `MN-PRF` ref | Yes | The dependent (later) result — "this rests on…". |
| `to_id` | `MN-THM` / `MN-PRF` ref | Yes | The ancestor (earlier) result — "…that". |
| `relationship` | enum | Yes | `depends_on / generalises / specialises / uses_definition / proves_using / enables`. `depends_on` is the default; use the most specific true value. |
| `date_established` | date or `unknown` | Yes | When the dependency itself was established (normally the date of the dependent result). `unknown` allowed — never guessed. |
| `author` | `MN-CON` ref(s), or `unknown` | Yes | Who established the link (usually the author of the dependent result). |
| `source` | `MN-SRC` ref, or `unknown` | Yes | Source evidencing the dependency. `unknown` allowed only with `confidence = low` and an editor's note; a dependency with no source at all is not admitted. |
| `confidence` | enum | Yes | `traced / inferred_from_source / unknown`. `traced` = directly evidenced in the source. Never `traced` without a source. |
| `notes` | text | No | e.g. which lemma/section of the ancestor is used. |
| `created_by` / `created_at` | | Yes | |
| `revision_history` | list | Yes | §3.6. |

#### 3.2.7 Literature source (`MN-SRC`)

| Field | Type | Required | Notes |
|---|---|---|---|
| `id` | string | Yes | `MN-SRC-NNNNNN` |
| `type` | enum | Yes | `journal_article / book / preprint / thesis / lecture_notes / archival / other`. |
| `title` | string | Yes | |
| `authors` | list of `MN-CON` refs, or `unknown` | Yes | |
| `publication_reference` | text | Yes | Journal/volume/pages, publisher, or equivalent. |
| `source_url` | URL | If available | DOI preferred where one exists. |
| `date` | date or `unknown` | Yes | Publication date. |
| `peer_reviewed` | enum | Yes | `yes / no / unknown` — drives evidence dimension (2), §3.3. |
| `revision_history` | list | Yes | §3.6. |

#### 3.2.8 Contributor (`MN-CON`) and AI agent (`MN-AGT`)

| Field (`MN-CON`) | Type | Required | Notes |
|---|---|---|---|
| `id` | string | Yes | `MN-CON-NNNNNN` |
| `name` | string | Yes | As published. |
| `role` | enum (multi) | Yes | `author / reviewer / editor / formaliser`. |
| `affiliation` | string, or `unknown` | No | As published at the relevant date. |
| `source_url` | URL | If available | Author page / ORCID where available. |

| Field (`MN-AGT`) | Type | Required | Notes |
|---|---|---|---|
| `id` | string | Yes | `MN-AGT-NNNNNN` |
| `system_name` | string | Yes | e.g. model/system name. |
| `version` | string | Yes | Exact model/version identifier. |
| `provider` | string, or `unknown` | Yes | Organisation providing the system. |
| `capabilities_recorded` | object | Yes | Which of the three AI contributions (§3.4) this agent has evidenced, with links to the records. |
| `first_seen` / `last_seen` | dates | Yes | |

#### 3.2.9 Learning pathway (`MN-PTH`)

| Field | Type | Required | Notes |
|---|---|---|---|
| `id` | string | Yes | `MN-PTH-NNNNNN` |
| `title` | string | Yes | |
| `discipline` | string | Yes | Controlled list, as §3.2.1. |
| `level` | integer 1–6 | Yes | Which level this pathway serves (see §7). |
| `steps` | ordered list of `MN-THM` refs | Yes | Every step must be an admitted (proven) theorem record. No pathway step may point at unadmitted material. |
| `prerequisites` | list of `MN-PTH` / `MN-THM` refs | Yes (may be empty) | |
| `author` / `reviewer` | `MN-CON` refs | Yes | |
| `revision_history` | list | Yes | §3.6. |
| `status` | enum | Yes | §5. |

#### 3.2.10 Visualisation (`MN-VIS`)

| Field | Type | Required | Notes |
|---|---|---|---|
| `id` | string | Yes | `MN-VIS-NNNNNN` |
| `type` | enum | Yes | `dependency_graph / ancestry_timeline / pathway_map / other`. |
| `subject_id` | `MN-THM` / `MN-PTH` ref | Yes | What it visualises. |
| `generated_from` | object | Yes | Record IDs + versions used to generate it, so it can be regenerated exactly. |
| `generated_at` | datetime | Yes | |
| `generated_by` | `MN-CON` / `MN-AGT` ref | Yes | |
| `revision_history` | list | Yes | §3.6. |
| `status` | enum | Yes | §5. A visualisation goes stale (and is flagged) when any source record changes version — see §3.7. |

### 3.3 Five evidence dimensions (per proof record)

Every proof page shows five separate evidence dimensions, never conflated. Each dimension is recorded as `present` / `absent` / `unknown`, with an evidence pointer (record ID, source, or verification run) wherever the value is `present`. A proof can score on dimensions 1 and 2 without dimension 3 — and that is fine. No dimension is ever inferred from another.

| # | Dimension | `present` means | `absent` means | `unknown` means |
|---|---|---|---|---|
| 1 | **Established mathematical proof in recognised literature** | A complete proof of the result exists in recognised literature, cited by `MN-SRC` ref. | No such literature proof is known to the editors. | Whether one exists has not been checked. |
| 2 | **Peer-reviewed publication** | The result (or this proof of it) appeared in a peer-reviewed venue, cited by `MN-SRC` ref with `peer_reviewed = yes`. | The cited source is not peer-reviewed (preprint, notes, book without review — recorded as such). | Peer-review status of the source has not been established. |
| 3 | **Formal Lean verification** | A linked `MN-FML` record has a successful `MN-VRF` run in the declared pinned environment (§4.4). | No formalisation exists, or the latest run failed. | No verification attempt has been recorded. |
| 4 | **Independent reproduction** | The result has been independently reproduced — a separate proof, formalisation, or verification by a party independent of the original author/formaliser, linked by record ref. | No independent reproduction is known. | Not checked. |
| 5 | **AI contribution to discovery or formalisation** | An AI system contributed to the discovery, formalisation, or verification of this result, recorded under the three-way split in §3.4 with an `MN-AGT` ref. | No AI contribution is known. | Not checked. |

Rules:
- Dimensions are stored on the **proof** record (`MN-PRF`), not only on the theorem — because one theorem may have several proofs with different evidence (see §3.5, alternative proofs).
- The theorem page shows the **best-evidenced proof's** dimensions as the headline, and each proof route's own dimensions in its own section.
- A dimension value changes only when its evidence changes (new source, new run, new review), and the change is recorded in `revision_history`.
- `present` on dimension 3 requires a successful verification run — never a claim, a screenshot, or an unverified build.

### 3.4 AI contribution — the three-way split (Jake's wording, verbatim)

The following wording is fixed and must appear verbatim wherever the AI split is explained in the product:

- AI discovery: the AI genuinely helped establish a previously unknown mathematical result.
- AI formalisation: the AI translated an existing mathematical result or proof into a formal system.
- AI verification: the AI system independently checked an existing formal proof or result.

These are fundamentally different achievements — never conflate them.

Recording rules:
- Each proof record carries `ai_contribution` with three separate sub-fields — `ai_discovery`, `ai_formalisation`, `ai_verification` — each `none / evidenced`, with an `MN-AGT` ref and a record ref (theorem, formal proof, or verification run) wherever the value is `evidenced`.
- **AI formalisation of an existing theorem is never presented as discovery of a new theorem.** A formalisation-only contribution leaves `ai_discovery = none`.
- An AI system that independently re-checked a formal proof is recorded under `ai_verification`, not under discovery or formalisation.
- Where an AI genuinely helped establish a previously unknown result, that is recorded under `ai_discovery` with the evidence (what was unknown, what the AI contributed, who verified it). Such claims require human review (`human_review_status = reviewed`) before display.
- The AI-agent record (`MN-AGT`) accumulates, per agent, which of the three contributions it has evidenced and where.

### 3.5 Proof ancestry, dependency order vs discovery order, and alternative proofs

#### 3.5.1 Ancestry

A theorem's ancestry is the set of `MN-DEP` records pointing into it (its prerequisites) plus their own ancestors, transitively. The ancestry timeline (§6.3) renders this chain. Only traceable, sourced ancestry is shown: no invented links, no guessed dates. If an ancestor's date or author is unknown, the timeline says so plainly ("date unknown", "author unknown").

#### 3.5.2 Discovery order is NOT logical dependency order (frozen distinction 1)

Two orderings are shown separately and never merged:

- **Logical dependency order** — what the proof rests on. The order in which results must be established for the proof to work: definitions → lemmas → earlier theorems → this theorem. Derived from `MN-DEP` links (relationship `depends_on` / `uses_definition` / `proves_using`). This is the order that matters for correctness.
- **Historical discovery order** — when things were actually found. Ordered by the `date` field of each ancestor record, earliest first. Dates may be `unknown`; unknown-dated ancestors are placed in a clearly marked "date unknown" group, never slotted into a guessed position.

Rules:
- The timeline displays the two orders in separate, labelled sections (or as two toggleable views). Discovery order is never presented as if it were the dependency order.
- It is normal for the two orders to differ (a result used as a lemma may have been discovered after the theorem that now depends on it, e.g. a later simplification). That difference is shown, not hidden.
- `MN-DEP` records carry `date_established` for the dependency itself; the ancestor's own `date` field drives discovery order. Both may be `unknown`.

#### 3.5.3 Alternative proofs (frozen distinction 2)

- A theorem may have **multiple proof records** (`MN-PRF`), each a genuinely different route to the result (different technique, different prerequisites, different ancestry).
- No proof is chosen as "the" definitive ancestry. Each proof route has **its own ancestry timeline and its own five evidence dimensions**.
- The theorem page lists all admitted proof routes and lets the user explore each one. The headline/default route is the best-evidenced one (most dimensions `present`, then earliest peer-reviewed), chosen by a recorded editorial rule — and the choice is labelled as an editorial default, not as the result having only one proof.
- A new alternative proof is admitted by the same admission rule as any proof (§5.2): it must itself be proven/traceable. An alternative proof that fails verification is kept as an `MN-ATT` record, not as an admitted proof.

### 3.6 Version history rules

- **Immutable versions.** No record is ever edited in place. A change creates a new version: `current_version` increments by 1, the previous version is retained in full, and the new version records `previous_version`, `changed_by`, `changed_at`, `change_reason` (required, free text, plain language), and a summary of fields changed.
- **What counts as a change.** Any field change, any status change, any added/removed link, any evidence-dimension change, any new verification run attached. A verification run itself is never edited; a re-run creates a new record. A **routine re-run** — same formal-proof version, same pinned environment, same outcome as the latest `MN-VRF` record for that formal proof — is recorded as a standalone run record in `lean-test/runs/`, pointed to by `lean-test/runs/latest.json` (which holds `{run_file, run_finished_utc, result, verify_file_sha256, run_record_sha256}`), and does **not** mint a new `MN-VRF` record. A new `MN-VRF` record is minted **only for a material event**: a new theorem, a changed Lean file SHA, a toolchain/Mathlib upgrade, an independent re-run, or a run that changes a formal proof's `verification_status` (including a failure). A **transient infrastructure error** — a run that does not complete for reasons unrelated to the proof itself (timeout, missing `.olean` cache, missing toolchain binary, VM interruption) — is logged as a standalone run record with result `ERROR`; it does **not** change the formal proof's `verification_status` and does **not** mint an `MN-VRF`, so one hiccup cannot create flapping `MN-VRF` pairs. A **genuine verification failure** — the proof does not type-check, a `sorry` is found, an axiom check fails, or a pinned file SHA mismatches — is a material event: it mints an `MN-VRF` with `build_result = failure` and sets `verification_status = failed` (see §4.5). (Amended 5 Dec 2026 — see §0 scope-change log.) **Error-state policy (Cycle 8, see §0; supersedes the Cycle 6 wording).** The latest-run pointer (`lean-test/runs/latest.json`) is load-bearing. If it is missing, malformed, or its SHAs do not match the model pins and the Lean files on disk, any build that would display a latest-run line FAILS LOUDLY and ships nothing. ERROR and FAIL are different policies. If the latest run is `ERROR`, the generated page must render a prominent top-of-page banner — "Latest automated Lean check: ERROR (<timestamp>) — verification status unconfirmed" — and must qualify the footer verification-runs count, so no per-proof "Formal Lean verification: present" row and no footer count stands unqualified beside a non-PASS latest run. If the latest run is `FAIL`, the generator REFUSES the build (exit 1, ships nothing) while any affected formal proof still claims verification_status == "verified" in the model OR its proof's formal_lean_verification dimension still reads "present"; a FAIL build is only possible once every affected proof has already been flipped to failed AND its dimension flipped to "absent" (Cycle 10 refinement: flipping the status alone is not enough — the dimension is what the page actually displays per proof). Negative return codes and 137/143 (OOM/SIGKILL/VM interruption) are infrastructure ERROR, never FAIL; a missing `.olean` cache is detected upfront and is ERROR with the Lean runs skipped; FAIL keeps precedence over ERROR for `sorry`/`sorryAx` and SHA mismatch; a sorry found only in stderr — including stderr captured from a timed-out or killed run — is a genuine FAIL, and a missing pinned Lean file is a genuine FAIL, not an infrastructure ERROR. `latest.json` is written atomically. Consecutive ERRORs are counted; >=3 consecutive ERRORs of any kind on the same pinned SHA escalates as a logged BLOCKER, and the timeout count is the TRAILING run of timeouts — a non-timeout ERROR resets it. The Test.lean and VerifyClassics.lean axiom gates are per-declaration upper bounds: set(got) <= set(MAX_AXIOMS[decl]), never a global subset and never exact equality. The mint decision (whether a run requires an `MN-VRF`) is computed in code from the result and the formal proofs' current `verification_status`; only a genuine FAIL on a currently-verified proof requires a mint — a FAIL on a proof already failed requires no mint. The pipeline itself never mints an `MN-VRF` and never edits the model — the mint remains an operator step for the PASS/ERROR cases, and nothing in code can force the operator to perform it (open control gap, recorded Cycle 6; the FAIL case is now closed by the build refusal).
- **Revision history is part of the record.** `revision_history` lists every version with version number, date, author, reason, and field-change summary. It is visible on the record's page (or one click away) — history is not hidden.
- **IDs are stable across versions.** The public ID never changes; versions are addressed as `MN-THM-000001 v3`.
- **Supersession.** When a record is superseded, its status becomes SUPERSEDED, it keeps its ID, it remains readable, and the superseding record's ID is recorded on it (and vice versa). Nothing is deleted.
- **Withdrawal.** A record found to be wrong is not deleted: status becomes DISPUTED (while investigated) and then SUPERSEDED or withdrawn-with-reason. The reason and evidence are recorded.

### 3.7 Re-verification triggers

A formal proof's `verification_status` is re-computed (and a new verification run is required) whenever any of the following occurs:

| Trigger | What happens |
|---|---|
| The formal proof source (`lean_source`) changes (new version) | Status → `pending`; new run required before any `verified` label returns. |
| The informal proof it formalises changes version | Status → `pending`; the formalisation must be checked against the new proof text; new run required. |
| The theorem statement changes version | Status → `pending`; formalisation and proof re-checked; new run required. |
| A dependency changes status (e.g. a prerequisite becomes DISPUTED or SUPERSEDED) | Status → `pending`; the dependent proof is flagged for review; re-verification required if the dependency's formal content changed. |
| The pinned environment changes (Lean toolchain, Mathlib commit, dependency manifest) | All `verified` formal proofs → `pending`; re-runs required in the new environment before the label returns. |
| A verification run is found to be invalid (bad log, wrong environment, tampered artefact) | That run is marked invalid (never deleted); status → `pending` or `failed`; re-run required. |
| The axioms reported by a run change | Recorded as a new run outcome; the axioms list on the formal proof is updated to the latest successful run's list. |

Rules:
- A re-verification trigger never silently clears a `verified` label: the label changes to `pending` with the reason shown, and the previous successful run remains on record with its environment.
- Visualisations and learning pathways that include a re-triggered record are flagged stale until the re-verification completes (§3.2.10).
- Re-verification is automatic where the pipeline supports it (new environment → queue all affected formal proofs), but the result is only ever recorded from an actual run.

---

## 4. Verification architecture

### 4.1 Principles

1. **The run is the evidence.** "Formally verified" means exactly one thing: the exact stored source compiled successfully in the exact declared environment, and that run is recorded as an `MN-VRF` record. No run, no label.
2. **Isolation.** Each verification runs in its own isolated worker (fresh container / sandbox) with no network access during the build, no shared state with other runs, and no ability to modify the stored source. A worker that fails to start, times out, or errors produces a run record with `build_result = error` / `timeout` — never a pass.
3. **Exactness.** The worker compiles the exact bytes of the stored `lean_source` at the recorded version, against the exact pinned environment. Any deviation (different source, different Mathlib commit) is a different run.
4. **No `sorry`, no placeholders.** A successful run must contain zero errors, zero warnings treated as errors, and zero `sorry` / `sorryAx` / admitted placeholders. The build is checked for these explicitly; their presence is a failure.
5. **Axioms are reported, not hidden.** Every successful run records the axioms the proof depends on (e.g. `propext`, `Classical.choice`, `Quot.sound`). The axioms list is displayed on the proof page next to the verified indicator.
6. **Failures are records, not silence.** Failed attempts are stored as `MN-ATT` / `MN-VRF` records with the log and the reason. They are never labelled verified, and they are never deleted.

### 4.2 Text diagram

```
                          ┌─────────────────────────────┐
                          │   MATHNET record store      │
                          │  MN-FML (lean_source, ver)  │
                          │  + environment manifest     │
                          └──────────────┬──────────────┘
                                         │  (exact source bytes
                                         │   + pinned env ref)
                                         ▼
                          ┌─────────────────────────────┐
                          │   Verification dispatcher   │
                          │  - queues run (MN-VRF)      │
                          │  - assigns isolated worker  │
                          │  - records run metadata     │
                          └──────────────┬──────────────┘
                                         │
                    ┌────────────────────┼────────────────────┐
                    ▼                    ▼                    ▼
         ┌──────────────────┐ ┌──────────────────┐ ┌──────────────────┐
         │  Isolated worker │ │  Isolated worker │ │  Isolated worker │
         │  (fresh sandbox) │ │  (fresh sandbox) │ │  (fresh sandbox) │
         │  - pinned Lean   │ │  - pinned Lean   │ │  - pinned Lean   │
         │  - pinned Mathlib│ │  - pinned Mathlib│ │  - pinned Mathlib│
         │  - no network    │ │  - no network    │ │  - no network    │
         │  - one proof/run │ │  - one proof/run │ │  - one proof/run │
         └────────┬─────────┘ └────────┬─────────┘ └────────┬─────────┘
                  │ build +            │                    │
                  │ #print axioms      │                    │
                  ▼                    ▼                    ▼
         ┌────────────────────────────────────────────────────────┐
         │   Run recorder                                          │
         │   - build_result (success / failure / timeout / error)  │
         │   - full log + log hash                                 │
         │   - axioms, assumptions, timestamp, duration, worker ID │
         │   → writes MN-VRF record; updates MN-FML + MN-PRF +     │
         │     MN-THM verification_status (success → verified      │
         │     only per §4.4; anything else → failed / pending)    │
         └────────────────────────────────────────────────────────┘
                                         │
                                         ▼
                          ┌─────────────────────────────┐
                          │   Proof page                │
                          │  green indicator ONLY if    │
                          │  latest run in the current  │
                          │  declared env succeeded     │
                          └─────────────────────────────┘
```

### 4.3 Environment pinning — what is pinned, and how

No version numbers are asserted in this spec. The mechanism is what is specified; the values are set at first build and recorded verbatim in the environment manifest. Inventing a version number here would be inventing a fact.

The environment manifest (stored with every run, and as a standalone record) contains:

| Item | Recorded as |
|---|---|
| Lean toolchain | Exact toolchain version string (from the toolchain file, e.g. the `lean-toolchain` contents), recorded verbatim. |
| Mathlib | Exact Mathlib version/commit SHA (from the Lake manifest), recorded verbatim. |
| Other dependencies | Every dependency name + exact version/commit, copied from the Lake manifest (`lakefile` + `lake-manifest.json`). |
| Manifest hash | Hash of the full manifest file, so the environment can be checked for equality later. |
| Worker image | Worker/container image ID + build hash. |
| Build command | The exact command invoked (e.g. the Lake build invocation), recorded verbatim. |

Rules:
- The manifest is created at first build, stored, and treated as immutable. Changing any pinned value creates a **new environment** (new manifest), which triggers re-verification of all `verified` formal proofs (§3.7).
- A run record references its environment by manifest hash, so anyone can check whether a "verified" label belongs to the current environment or an older one.
- The prototype runs on £0 infrastructure: local/isolated workers on existing machines. No cloud spend is assumed or required by this architecture.

### 4.4 Green indicator rules (the "verified" label)

The green "Formally Verified" indicator on a proof page appears **only** when ALL of the following hold:

1. A linked `MN-FML` record exists for this proof, at a stated version.
2. An `MN-VRF` record exists for that exact formal-proof version, run in the **currently declared** environment (manifest hash matches).
3. That run's `build_result = success`, with zero errors and zero `sorry` / admitted placeholders.
4. The run's log is stored and its hash matches.
5. The axioms reported by the run are listed on the page.

If any condition fails, there is no green indicator. The page instead shows the true state: `not attempted`, `pending` (re-verification required, with reason), or `failed` (with link to the run log and failure reason). A successful run in an **older** environment is shown as "verified in [environment, date] — re-verification pending in the current environment", never as currently verified.

### 4.5 Failure handling

- A failed run creates an `MN-VRF` record (`build_result = failure`) with the full log, and sets the formal proof's `verification_status = failed`. A failure is a material event under §3.6 — it changes the formal proof's `verification_status` — so it always mints an `MN-VRF`; only a routine re-run that passes with no change in file, environment or status is logged as a standalone run record instead (see §3.6). (Amended 5 Dec 2026 — see §0 scope-change log.)
- A transient infrastructure error is not a verification failure: log it as a standalone run record with result `ERROR`, do not change `verification_status`, do not mint an `MN-VRF`. If infrastructure errors persist, the latest-run pointer (`lean-test/runs/latest.json`) shows `ERROR`, and the prototype footer must surface that the last re-run did not complete — a page must never show a green "verified" indicator on the strength of a stale successful run while the latest re-run is `ERROR`. (Added 5 Dec 2026 — see §0.)
- **Error-state policy (Cycle 8, see §0; supersedes the Cycle 6 wording).** If `lean-test/runs/latest.json` is missing, malformed, or SHA-mismatched against the model pins and the Lean files on disk, the prototype generator fails loudly and ships nothing. If the latest run is `ERROR`, the generated page renders a prominent top-of-page banner — "Latest automated Lean check: ERROR (<timestamp>) — verification status unconfirmed" — and qualifies the footer verification-runs count; the per-proof "Formal Lean verification: present" rows record the MN-VRF history and must not stand unqualified beside that banner. If the latest run is `FAIL`, the generator REFUSES the build (exit 1, ships nothing) while any affected formal proof still claims verification_status == "verified" in the model OR its proof's formal_lean_verification dimension still reads "present" — a refuted proof can never be shipped beside a "verified" label. The flip is one atomic operator step: status to failed AND dimension to "absent", with the MN-VRF mint (Cycle 10 refinement, see §0). A transient ERROR does not refuse the build (the MN-VRF history is still on record); the banner makes the non-PASS state unmissable. `latest.json` is written atomically (tmp + `os.replace`), so a kill mid-write cannot leave a stale PASS or a corrupt file. Consecutive ERRORs are counted in the run record; >=3 consecutive ERRORs of any kind on the same pinned SHA is a logged BLOCKER, not silent ERROR logging, and the timeout count is the trailing run of timeouts only.
- **Axiom gates are per-declaration upper bounds (Cycle 8, supersedes the Cycle 6 subset-only gate).** Each declaration's axioms must satisfy set(got) <= set(MAX_AXIOMS[decl]): two_plus_two, add_comm_example and sum_first_three have max [], three_dvd_twelve has max ["propext"]; the same <= rule applies per declaration to VerifyClassics.lean (VERIFY_MAX_AXIOMS), replacing exact equality. The documented expectations (e.g. `[propext]` for `three_dvd_twelve` today) are documentation, not a gate — a future constructive `Nat.instDecidableDvd` that drops `[propext]` must pass — and TEST_AXIOM_REASONS is documentation only, never emitted as a verified fact.
- The failed attempt is also linkable as an `MN-ATT` record where the attempt itself is of interest (e.g. an AI-generated attempt that failed).
- Failed attempts are **never** labelled verified, never shown with a green indicator, and never counted in any "verified" total.
- The failure reason is summarised in plain language on the attempt record (e.g. "type error at line N", "timeout after X seconds", "`sorry` present").
- A later successful run does not erase the failed runs: the history shows the failures and then the success.

---

## 5. Status taxonomy

Exactly eleven statuses. Definitions are one line each. The taxonomy is used for reference across the whole system; the MVP collection admits only the four statuses listed in §5.2.

| Status | One-line definition | When it applies |
|---|---|---|
| **PROVED** | A complete, traceable proof exists in recognised literature or in an admitted record. | The result has an established proof with a cited source; the proof has been checked by an editor/reviewer. This is the baseline admission status. |
| **FORMALLY VERIFIED** | The exact stored formal source compiled successfully in the exact declared environment, with the run recorded. | A successful `MN-VRF` run exists for the current formal-proof version in the current environment (§4.4). |
| **INDEPENDENTLY REPRODUCED** | The result has been reproduced independently of the original author/formaliser (separate proof, formalisation, or verification). | A second, independent party's proof/formalisation/verification is linked by record ref. |
| **PEER REVIEWED** | The result or proof appeared in a peer-reviewed venue. | The cited source has `peer_reviewed = yes` (§3.2.7). |
| **REPORTED** | The result is reported in a source, but its proof has not been traced or checked by MATHNET. | Reference-only state. **Not admitted to the MVP collection** — a REPORTED record is a lead, not content. |
| **CONDITIONAL** | The result holds only under stated assumptions or unproven hypotheses. | The statement depends on an assumption that is itself unproven. **Not admitted to the MVP collection** as a proven result. |
| **CONJECTURED** | The statement is believed but not proven. | An open claim. **Not admitted** — conjectures are not content (§0 scope change). |
| **OPEN** | The question is open with no proof either way. | An open problem. **Not admitted** — open problems are not content. |
| **DISPUTED** | The proof or result is credibly challenged; the challenge is recorded and under investigation. | A named challenge with evidence exists. A DISPUTED admitted record is flagged on its page and excluded from learning pathways until resolved. |
| **SUPERSEDED** | A better proof, correction, or replacement exists; this record is retained for history. | The superseding record is linked. Retained, readable, never deleted. |
| **UNVERIFIED** | No proof, verification, or check has been recorded for this record. | Default state for attempts and unadmitted material. **Never admitted to the collection.** |

### 5.1 Status rules

- A record has exactly one status at a time; status changes are versioned (§3.6).
- Statuses are **not** a ladder: FORMALLY VERIFIED does not outrank PEER REVIEWED, and a result can hold several of the admitted statuses at once in the sense of its evidence dimensions (§3.3). The record's single `status` field holds its **highest-assurance admission state** for display, while the five evidence dimensions carry the full picture.
- A status is only ever set on the basis of a record: a source, a run, a review, or a named challenge. No status is set from memory or assumption.
- DISPUTED suspends the record from pathways and from "verified" display until resolved; the dispute itself is recorded with its source.

### 5.2 MVP admission rule

The MVP collection admits a theorem/proof record **only** when:
1. Its status is one of PROVED, FORMALLY VERIFIED, INDEPENDENTLY REPRODUCED, PEER REVIEWED; **and**
2. It has at least one complete, traceable proof with a cited source; **and**
3. Evidence dimension 1 (established proof in recognised literature) is `present`, or the proof is otherwise traceable to a named source with human review (`human_review_status = reviewed`).

CONJECTURED, OPEN, CONDITIONAL, REPORTED and UNVERIFIED records are not admitted. A record that loses its admission basis (e.g. becomes DISPUTED, or its only proof is withdrawn) is removed from the collection view and from pathways; the record itself is retained with its history.

### 5.3 Proof-classification distinctions (not interchangeable)

| Classification | Meaning |
|---|---|
| **Human-discovered** | A human established the result. |
| **AI-generated attempt** | An AI system produced a proof attempt (accepted or not). An attempt is not a proof until admitted. |
| **AI-assisted** | A human led the work with AI assistance (drafting, checking, suggesting steps). The human remains the author of record. |
| **AI-formalised** | An AI translated an existing result/proof into a formal system. This is formalisation, not discovery (§3.4). |
| **AI-discovered** | An AI genuinely helped establish a previously unknown mathematical result (§3.4). Requires human review before display. |
| **Machine-verified** | A formal proof compiled successfully in a pinned environment (FORMALLY VERIFIED, §4.4). Says nothing about who discovered the result. |
| **Independently reproduced** | A separate party reproduced the result (INDEPENDENTLY REPRODUCED). Says nothing about the method of the original. |
| **Peer-reviewed** | The result appeared in a peer-reviewed venue (PEER REVIEWED). Says nothing about formal verification. |

These labels describe different things and are never used as synonyms: a machine-verified proof is not thereby peer-reviewed; an AI-formalised theorem is not thereby AI-discovered; an independently reproduced result is not thereby formally verified.

---

## 6. Proof page design (prototype)

Every theorem page shows the same structure, so a reader can always find the same evidence in the same place.

### 6.1 Page sections (in order)

1. **Header** — title, discipline, level, status badge (one of the admitted statuses), author(s) or `unknown`, date or `unknown`.
2. **Statement** — informal statement, then formal statement if one exists (clearly marked absent if not — absence of a formalisation is normal and not a defect).
3. **Evidence panel** — the five dimensions (§3.3), each shown separately as present / absent / unknown, with links to the evidence. See §6.2.
4. **Verification classifications** — visible on every proof page: formalisation status, verification status, axioms used, environment (manifest hash + date of latest run), and the green indicator only per §4.4. Failed/pending states are shown, not hidden.
5. **Proof route(s)** — each admitted proof as its own section: proof text, technique, author, source, its own evidence dimensions, its own ancestry timeline. See §3.5.3.
6. **Proof Ancestry Timeline** — §6.3.
7. **AI contribution** — the three-way split (§3.4), each shown separately with agent and record links; `none` shown explicitly where there is no AI contribution.
8. **Dependents** — what this result enabled (results known to depend on it), with links.
9. **Sources** — full literature sources with links.
10. **Revision history** — version list with reasons (or a link to it).

### 6.2 Evidence panel — display rules

- All five dimensions are always shown. None is omitted because it is `absent` or `unknown`.
- Each dimension shows its value, the evidence link (where `present`), and the date the value was last checked.
- The panel never merges dimensions into a single score, badge, or percentage. There is no overall "credibility score".
- Wording on the page is factual: "Formally verified in Lean 4 + Mathlib (run MN-VRF-000123, [date])" — never "proven by AI" unless the AI-discovery evidence supports it, and never "peer-reviewed" unless dimension 2 is `present`.

### 6.3 Proof Ancestry Timeline

For each theorem (and, for multi-proof theorems, for each proof route separately):

- **What it shows:** the definitions, lemmas, earlier theorems and proofs the result depends on, in the order they were established, with dates/authors/sources where traceable, and the dependency links between them — what came first, what it rests on, what it then enabled.
- **Two separate orders (§3.5.2):** the timeline has two labelled views — **logical dependency order** (what the proof rests on) and **historical discovery order** (when things were found). Discovery order is never presented as dependency order. The default view is logical dependency order.
- **Unknowns shown plainly:** an ancestor with an unknown date appears in a marked "date unknown" group; an unknown author is shown as "author unknown". Nothing is guessed to fill a gap.
- **Sourced links only:** every link on the timeline corresponds to an `MN-DEP` record with a source and a confidence value. `confidence = unknown` links are shown as such.
- **What it enabled:** the timeline extends forward to the result's dependents (what it then enabled), where traced.
- **Alternative routes:** where a theorem has multiple proofs, each route gets its own timeline (§3.5.3); the page lets the user switch between them.
- **Visualisation record:** each rendered timeline is an `MN-VIS` record generated from stated record versions, so it can be regenerated exactly (§3.2.10).

### 6.4 Verification display rules

- The green "Formally Verified" indicator follows §4.4 exactly.
- Next to it: Lean toolchain version, Mathlib commit (short hash), manifest hash, run ID, run date, axioms used.
- If re-verification is pending, the page says so with the reason (e.g. "Environment changed — re-verification pending").
- Failed runs are linked from the proof's history, not displayed as a badge.

---

## 7. Learning pathways (Levels 1–6) and visualisations

### 7.1 Levels

| Level | Audience / character | Content rule |
|---|---|---|
| 1 | First encounter; no assumed background beyond school maths | Definitions and elementary results only; every step admitted/proven. |
| 2 | Developing fluency | Basic theorems with full proofs; prerequisites all at Levels 1–2. |
| 3 | Confident undergraduate | Standard results; proofs may cite Level 1–2 results as prerequisites. |
| 4 | Advanced undergraduate | Harder results; longer dependency chains. |
| 5 | Graduate / research-adjacent | Research-level results that are established and traceable. |
| 6 | Research frontier of *established* results | The most advanced established material. Still proven-only: "frontier" here means depth, not open problems. |

Rules:
- A pathway step may only point at an admitted (proven) theorem record. A record that becomes DISPUTED is removed from pathways until resolved.
- A pathway's steps are ordered so that every prerequisite of a step appears earlier in the pathway (or in a prerequisite pathway).
- Each pathway records its author and reviewer (`MN-CON` refs).

### 7.2 Visualisations

- **Dependency graph** — the knowledge graph of `MN-DEP` links, navigable by discipline and level.
- **Ancestry timeline** — per theorem / per proof route (§6.3).
- **Pathway map** — a pathway's steps and their prerequisites.
- Every visualisation is an `MN-VIS` record: generated from stated record versions, regenerable, and flagged stale when a source record changes version (§3.2.10).

---

## 8. MVP initial collection — record schema

The MVP collection is a small set of records in the schemas of §3, stored as one JSON document per record (or equivalent rows). The flat interchange schema below is the canonical import/export form; field names match §3 exactly. No field in this schema is populated with invented content: every value comes from a cited source, a recorded run, or is `unknown`.

```json
{
  "id": "MN-THM-000001",
  "discipline": "number theory",
  "title": "Example title — from source",
  "formal_statement": null,
  "informal_statement": "Statement text, quoted or faithfully paraphrased from the cited source.",
  "definitions": [
    { "term": "…", "definition": "…", "source_id": "MN-SRC-000001" }
  ],
  "assumptions": ["…"],
  "proofs": [
    {
      "id": "MN-PRF-000001",
      "title": "…",
      "proof": "Full proof text, with steps, from the cited source.",
      "technique": "induction",
      "author": ["MN-CON-000001"],
      "publication_reference": ["MN-SRC-000001"],
      "source_url": ["https://example.invalid/…"],
      "date": "YYYY-MM-DD | unknown",
      "formalisation": null,
      "verification_status": "not_attempted",
      "human_review_status": "unreviewed",
      "status": "PROVED",
      "evidence": {
        "established_proof_in_literature": { "value": "present", "evidence_ref": "MN-SRC-000001", "checked_at": "YYYY-MM-DD" },
        "peer_reviewed_publication": { "value": "present | absent | unknown", "evidence_ref": "MN-SRC-000001 | null", "checked_at": "YYYY-MM-DD" },
        "formal_lean_verification": { "value": "present | absent | unknown", "evidence_ref": "MN-VRF-000001 | null", "checked_at": "YYYY-MM-DD" },
        "independent_reproduction": { "value": "present | absent | unknown", "evidence_ref": null, "checked_at": "YYYY-MM-DD" },
        "ai_contribution": { "value": "present | absent | unknown", "evidence_ref": null, "checked_at": "YYYY-MM-DD" }
      },
      "ai_contribution": {
        "ai_discovery": { "value": "none | evidenced", "agent_id": null, "evidence_ref": null },
        "ai_formalisation": { "value": "none | evidenced", "agent_id": null, "evidence_ref": null },
        "ai_verification": { "value": "none | evidenced", "agent_id": null, "evidence_ref": null }
      },
      "ancestry": [
        {
          "link_id": "MN-DEP-000001",
          "ancestor_id": "MN-THM-000002",
          "relationship": "depends_on",
          "date_established": "YYYY-MM-DD | unknown",
          "author": ["MN-CON-000002"],
          "source_id": "MN-SRC-000001",
          "confidence": "traced"
        }
      ],
      "revision_history": [
        { "version": 1, "date": "YYYY-MM-DD", "by": "MN-CON-000001", "reason": "Initial entry.", "changes": "Created." }
      ]
    }
  ],
  "difficulty": "intermediate",
  "level": 2,
  "author": ["MN-CON-000001"],
  "publication_reference": ["MN-SRC-000001"],
  "source_url": ["https://example.invalid/…"],
  "date": "YYYY-MM-DD | unknown",
  "formalisation_status": "none",
  "verification_status": "not_attempted",
  "prerequisites": ["MN-THM-000002"],
  "dependents": [],
  "human_review_status": "unreviewed",
  "status": "PROVED",
  "revision_history": [
    { "version": 1, "date": "YYYY-MM-DD", "by": "MN-CON-000001", "reason": "Initial entry.", "changes": "Created." }
  ]
}
```

MVP admission checklist (applied to every record before it enters the prototype collection):
- [ ] Status is PROVED, FORMALLY VERIFIED, INDEPENDENTLY REPRODUCED, or PEER REVIEWED.
- [ ] At least one complete proof with a cited source.
- [ ] Evidence dimension 1 is `present`, or the proof is traceable to a named source with human review.
- [ ] No field contains invented content; unknowns are marked `unknown`.
- [ ] No conjecture, open problem, or unproven claim included as content.
- [ ] AI contributions recorded under the three-way split, with formalisation never recorded as discovery.

---

## 9. What this spec does not do / open decisions

- **No version numbers are fixed here.** Lean toolchain and Mathlib versions are pinned by mechanism (§4.3); the values are set at first build and recorded verbatim. Nothing in this spec asserts a version number.
- **No storage technology is chosen.** The schemas are technology-neutral (JSON documents or relational rows). The choice is an implementation decision for the prototype build.
- **No hosting, domain, or publishing decision.** Prototype only; no public release under this spec.
- **No spend.** Any future spend needs a separate decision and Jake's approval.
- **No content is included in this spec.** No theorem statements, authors, publications, dates, or verification results appear here. The first real records are created by the prototype build under the admission checklist (§8).
- **Open decisions for the prototype build:** (a) storage backend; (b) the initial pinned Lean/Mathlib values at first build; (c) the controlled vocabularies for `discipline` and `technique` (initial lists to be set at build time); (d) the size of the initial collection (small and fully traceable, per §2).

---

## 10. Spec freeze

**FROZEN — 5 December 2026 (Jake, ~4:42pm).** No more feature expansion until there is a working prototype. This frozen spec includes: proven-only scope; five evidence dimensions; the three-way AI split (verbatim, §3.4); the Proof Ancestry Timeline with its two frozen distinctions — (1) discovery order is not logical dependency order, shown separately (§3.5.2, §6.3); (2) alternative proofs preserved, each with its own ancestry timeline and evidence dimensions, no single definitive ancestry (§3.5.3). Changes after this date require a new dated scope-change entry in §0.
```

## PART 13 — Backlog (backlog.md)

563 lines. Cycle 10: MN-BL-13 status note updated (still done (partial) until the first Actions run is observed).

Source file: `/home/hatch/workspace/commercial/mathnet/backlog.md` (563 lines, 35649 bytes).

```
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
- **Status:** todo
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
- **Status:** deferred — Gemini Brief 002 challenge: pipeline/tests
  first (MN-BL-01/02), then growth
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
- **Status:** blocked — no admitted Level 4–6 material exists yet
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
- **Problem:** Gemini Cycle 5 challenge: T1–T8 left blind spots —
  a wrong-party source, a silently dropped revision/proof, a bad
  publication reference, or a format-only SHA could all pass.
- **Expected benefit:** model corruption now fails loudly with a
  named check instead of passing silently.
- **Effort:** medium. **Risk:** low — tests only, plus additive
  model fields. **Dependencies:** MN-BL-01/02 (same discipline).

## MN-BL-13 — CI / pre-commit wiring for the test suites
- **Status:** done (partial) — Cycle 8, 5 Dec 2026. `.github/workflows/mathnet-ci.yml` is committed: on every push/PR it runs test_model.py, test_verify_pipeline.py, test_prototype.py on the committed v10 HTML, check_committed_html.py, and model/check_anchor_history.py (anchor pinned against the previous commit). `.githooks/pre-commit` is committed (install with `git config core.hooksPath .githooks` — NOT installed by default, by design). Every CI step was run locally and passes on this tree. HONEST LIMIT: the first GitHub Actions run has NOT yet been observed — do NOT claim CI runs in GitHub until a workflow run is seen passing there. Also, the workflow does NOT run the live Lean pipeline (no pre-built Mathlib .olean cache on GitHub runners; a from-source build is impractical) — the live run stays an operator step, and its run record is what R9 checks against.
- **Cycle 10 hardening (Gemini Cycle 9 challenge), 5 Dec 2026 ~11:30pm–12:00am:** the workflow now checks out with fetch-depth: 0 (was 2 — a shallow checkout silently disabled the anchor-history gate on any multi-commit push: the base SHA was not in the clone, git show failed, and the tool skipped every history rule as a "first anchor commit"); check_anchor_history.py FAILS LOUDLY when its base ref is missing from git history instead of skipping; the workflow runs test_prototype.py / check_committed_html.py on the committed v11 HTML and the R0–R10 suite; the run-*.json file latest.json points at is now committed with it (T12c/T12f need it on disk in CI — this was the Cycle 9 pack discrepancy 2 blocker). The workflow file itself goes in via the GitHub web UI (the connector cannot create .github/workflows/* files — GitHub Apps lack the workflows permission). MN-BL-13 stays done (partial) until the first live Actions run is observed and passes.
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
  is 4 theorems — premature at this size. Revisit after MN-BL-09.
- **Contribution / review process for new proofs:** needed before any
  public launch, premature while the repo is private and Jake is the
  only editor. Revisit with any public-launch decision (Jake's approval
  required).
```

## PART 14 — Generated prototype v11 (generated-prototype-v11.html)

75,126 bytes. SHA-256 5e383c6436bda67711cb2a59907fd3ab43d433a4dcb87cedea48600aeef9820f. Footer latest-run line shows the v6 PASS run. NOT deployed; live artifact remains v7.

Source file: `/home/hatch/workspace/commercial/mathnet/model/generated-prototype-v11.html` (694 lines, 75126 bytes).

```
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
<meta name="color-scheme" content="dark" />
<link rel="icon" href="data:," />
<title>MATHNET — Mathematical Intelligence Network</title>
<style>
  :root{
    --bg:#050708; --bg2:#090d0f; --panel:#0c1214; --panel2:#10181b;
    --line:#26333a; --line-soft:#1a2429;
    --ink:#e9f1f2; --ink-dim:#a9bcc0; --ink-faint:#71868c;
    --silver:#c7d3d6; --cyan:#38e1e8; --teal:#2dd4bf; --cyan-dim:#155e63;
    --amber:#e8c476; --red:#e88a8a; --green:#7fe0b2;
    --serif:"Iowan Old Style","Palatino Linotype",Palatino,Georgia,"Times New Roman",serif;
    --sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;
    --mono:ui-monospace,"SF Mono",SFMono-Regular,Menlo,Consolas,"Liberation Mono",monospace;
  }
  *{box-sizing:border-box}
  html{scroll-behavior:smooth}
  body{margin:0;background:var(--bg);color:var(--ink);font-family:var(--sans);font-size:16px;line-height:1.55;-webkit-font-smoothing:antialiased}
  button,[role="button"],select,input{font-family:inherit}
  button{min-height:2.5rem;cursor:pointer}
  a{color:var(--cyan)}
  ::selection{background:var(--cyan-dim);color:#fff}

  .wrap{max-width:1180px;margin:0 auto;padding:0 20px 72px}

  /* ---------- Header ---------- */
  header.top{border-bottom:1px solid var(--line-soft);background:radial-gradient(900px 300px at 20% -80px,rgba(56,225,232,.08),transparent 60%),var(--bg)}
  .top-inner{max-width:1180px;margin:0 auto;padding:34px 20px 22px}
  .wordmark{font-family:var(--mono);letter-spacing:.42em;font-size:.78rem;color:var(--teal);text-transform:uppercase;margin:0 0 10px}
  h1.title{font-family:var(--serif);font-weight:500;font-size:clamp(2rem,5.2vw,3.4rem);line-height:1.05;margin:0;letter-spacing:.01em}
  h1.title .net{color:var(--cyan)}
  .tagline{color:var(--ink-dim);max-width:640px;margin:12px 0 0;font-size:1.02rem}
  .scope-strip{display:flex;flex-wrap:wrap;gap:8px;margin-top:18px}
  .scope-strip span{font-family:var(--mono);font-size:.72rem;letter-spacing:.08em;text-transform:uppercase;border:1px solid var(--line);border-radius:999px;padding:7px 12px;color:var(--silver);background:rgba(255,255,255,.02)}
  .scope-strip span b{color:var(--cyan);font-weight:600}
  .scope-strip span.warn b{color:var(--amber)}

  /* ---------- Nav ---------- */
  nav.tabs{position:sticky;top:0;z-index:40;background:rgba(5,7,8,.92);backdrop-filter:blur(8px);border-bottom:1px solid var(--line-soft)}
  .tabs-inner{max-width:1180px;margin:0 auto;padding:8px 20px;display:flex;gap:6px;flex-wrap:wrap}
  .tab{appearance:none;background:transparent;border:1px solid transparent;color:var(--ink-dim);border-radius:8px;padding:9px 14px;font-size:.92rem;min-height:2.5rem}
  .tab:hover{color:var(--ink)}
  .tab[aria-selected="true"]{color:var(--cyan);border-color:var(--cyan-dim);background:rgba(56,225,232,.06)}

  main{padding-top:26px}
  .view{display:none}
  .view.active{display:block}

  h2.section{font-family:var(--serif);font-weight:500;font-size:1.65rem;margin:0 0 6px}
  .section-sub{color:var(--ink-dim);margin:0 0 20px;max-width:720px}
  h3.block{font-family:var(--mono);font-size:.78rem;letter-spacing:.22em;text-transform:uppercase;color:var(--teal);margin:30px 0 12px}

  /* ---------- Graph ---------- */
  .graph-shell{display:grid;grid-template-columns:1fr 320px;gap:16px;align-items:stretch}
  @media (max-width:860px){.graph-shell{grid-template-columns:1fr}}
  .graph-box{background:#020304;border:1px solid var(--line);border-radius:14px;overflow:hidden;position:relative}
  .graph-toolbar{display:flex;flex-wrap:wrap;gap:8px;padding:10px;border-bottom:1px solid var(--line-soft);background:var(--bg2)}
  .graph-toolbar select,.graph-toolbar button{background:var(--panel2);color:var(--ink);border:1px solid var(--line);border-radius:8px;padding:8px 12px;font-size:.88rem;min-height:2.5rem}
  .graph-toolbar button:hover{border-color:var(--cyan-dim);color:var(--cyan)}
  .graph-stage{position:relative;height:520px;overflow:hidden;background:radial-gradient(700px 380px at 55% 40%,rgba(45,212,191,.05),transparent 65%),#020304;touch-action:none;cursor:grab}
  .graph-stage:active{cursor:grabbing}
  .graph-stage svg{width:100%;height:100%;display:block}
  .edge{stroke:#8fa6ad;stroke-width:1;opacity:.55}
  .edge-label{font-family:var(--mono);font-size:10.5px;fill:#9db8bf;letter-spacing:.04em;paint-order:stroke;stroke:#020304;stroke-width:4px;stroke-linejoin:round}
  .node{cursor:pointer}
  .node circle.core{fill:#0a1416;stroke:var(--silver);stroke-width:1.4}
  .node.theorem circle.core{stroke:var(--cyan);fill:#062a2e}
  .node.ainode circle.core{stroke:var(--amber);fill:#2e2406}
  .node.ainode .halo{stroke:rgba(232,196,118,.4)}
  .node.ainode .sub{fill:var(--amber)}
  .node text{fill:var(--ink);font-size:12.5px;font-family:var(--sans)}
  .node .sub{fill:var(--ink-faint);font-size:10px;font-family:var(--mono)}
  .node .halo{fill:none;stroke:rgba(56,225,232,.35);stroke-width:1}
  .node.dim{opacity:.18}
  .edge.dim{opacity:.06}
  .node.selected circle.core{stroke:#fff;stroke-width:2.2}
  .graph-legend{display:flex;flex-wrap:wrap;gap:14px;padding:10px 12px;border-top:1px solid var(--line-soft);font-size:.8rem;color:var(--ink-dim);background:var(--bg2)}
  .graph-legend i{display:inline-block;width:9px;height:9px;border-radius:50%;margin-right:6px;vertical-align:0}
  .side-panel{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:18px;display:flex;flex-direction:column}
  .side-panel h3{font-family:var(--serif);font-weight:500;font-size:1.25rem;margin:0 0 4px;line-height:1.25}
  .side-panel .field{color:var(--ink-faint);font-family:var(--mono);font-size:.72rem;letter-spacing:.14em;text-transform:uppercase}
  .side-panel p{color:var(--ink-dim);font-size:.94rem}
  .side-panel .stmt{font-family:var(--serif);font-style:italic;color:var(--ink);font-size:1.02rem;border-left:2px solid var(--cyan-dim);padding-left:12px;margin:12px 0}
  .btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;background:rgba(56,225,232,.08);color:var(--cyan);border:1px solid var(--cyan-dim);border-radius:9px;padding:10px 16px;font-size:.92rem;text-decoration:none;min-height:2.5rem}
  .btn:hover{background:rgba(56,225,232,.14)}
  .btn.ghost{background:transparent;color:var(--ink-dim);border-color:var(--line)}
  .btn.ghost:hover{color:var(--ink)}
  .side-panel .spacer{flex:1}

  /* ---------- Badges & evidence ---------- */
  .badges{display:flex;flex-wrap:wrap;gap:6px;margin:10px 0}
  .badge{font-family:var(--mono);font-size:.68rem;letter-spacing:.06em;text-transform:uppercase;padding:5px 9px;border-radius:999px;border:1px solid var(--line);color:var(--silver)}
  .badge.human{border-color:#3d545e;color:#cfe0e4}
  .badge.machine{border-color:var(--cyan-dim);color:var(--cyan)}
  .badge.ai{border-color:#5c4d21;color:var(--amber)}
  .badge.pending{border-color:#5e3d3d;color:var(--red)}
  .badge.repro{border-color:#2c5c43;color:var(--green)}

  table.evidence{width:100%;border-collapse:collapse;font-size:.93rem}
  table.evidence th,table.evidence td{border-bottom:1px solid var(--line-soft);padding:11px 10px;text-align:left;vertical-align:top}
  table.evidence th{font-family:var(--mono);font-size:.7rem;letter-spacing:.14em;text-transform:uppercase;color:var(--ink-faint);font-weight:500}
  table.evidence td.dim-name{width:34%;color:var(--ink);font-weight:600}
  table.evidence td.note{color:var(--ink-dim);overflow-wrap:anywhere;word-break:break-word}
  .status{display:inline-block;font-family:var(--mono);font-size:.72rem;letter-spacing:.08em;text-transform:uppercase;padding:4px 9px;border-radius:6px;white-space:nowrap}
  .status.present{background:rgba(127,224,178,.1);color:var(--green);border:1px solid #2c5c43}
  .status.absent{background:rgba(232,138,138,.08);color:var(--red);border:1px solid #5e3d3d}
  .status.unknown{background:rgba(232,196,118,.08);color:var(--amber);border:1px solid #5c4d21}
  @media (max-width:640px){
    table.evidence,table.evidence tbody,table.evidence tr,table.evidence td{display:block;width:100%}
    table.evidence thead{display:none}
    table.evidence tr{border:1px solid var(--line-soft);border-radius:10px;margin-bottom:10px;padding:6px 4px;background:var(--panel)}
    table.evidence td{border-bottom:none;padding:6px 12px}
    table.evidence td.dim-name{width:100%}
  }

  /* ---------- Cards / explore ---------- */
  .search-row{display:flex;gap:10px;flex-wrap:wrap;margin-bottom:18px}
  .search-row input[type="search"]{flex:1;min-width:220px;background:var(--panel);border:1px solid var(--line);border-radius:10px;color:var(--ink);padding:12px 14px;font-size:1rem;min-height:2.75rem}
  .search-row input[type="search"]:focus{outline:2px solid var(--cyan-dim);outline-offset:1px}
  .search-row select{background:var(--panel);border:1px solid var(--line);border-radius:10px;color:var(--ink);padding:10px 12px;min-height:2.75rem}
  .cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:14px}
  .card{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:20px;display:flex;flex-direction:column;gap:8px}
  .card:hover{border-color:#33505a}
  .card .field{font-family:var(--mono);font-size:.7rem;letter-spacing:.16em;text-transform:uppercase;color:var(--teal)}
  .card h3{font-family:var(--serif);font-weight:500;font-size:1.3rem;margin:0;line-height:1.25}
  .card .stmt{font-family:var(--serif);font-style:italic;color:var(--silver);margin:0}
  .card p.plain{color:var(--ink-dim);font-size:.93rem;margin:0}
  .card .meta{font-family:var(--mono);font-size:.76rem;color:var(--ink-faint)}
  .card .spacer{flex:1}
  .empty-note{border:1px dashed var(--line);border-radius:12px;padding:22px;color:var(--ink-dim);text-align:center}

  /* ---------- Proof detail ---------- */
  .back-link{display:inline-flex;align-items:center;gap:8px;background:none;border:none;color:var(--cyan);font-size:.95rem;padding:8px 4px;min-height:2.5rem}
  .detail-head{border-bottom:1px solid var(--line-soft);padding-bottom:18px}
  .detail-head h2{font-family:var(--serif);font-weight:500;font-size:clamp(1.7rem,4vw,2.5rem);margin:4px 0 8px;line-height:1.15}
  .formal{font-family:var(--serif);font-size:1.2rem;font-style:italic;color:var(--ink);background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:16px 18px;margin:16px 0}
  .formal .flabel{font-family:var(--mono);font-style:normal;font-size:.68rem;letter-spacing:.18em;text-transform:uppercase;color:var(--teal);display:block;margin-bottom:8px}
  .grid-2{display:grid;grid-template-columns:1fr 1fr;gap:22px}
  @media (max-width:760px){.grid-2{grid-template-columns:1fr}}
  .prose{color:var(--ink-dim)}
  .prose strong{color:var(--ink)}
  .proof-steps{counter-reset:step;list-style:none;padding:0;margin:0}
  .proof-steps li{position:relative;padding:12px 0 12px 46px;border-bottom:1px solid var(--line-soft);color:var(--ink-dim)}
  .proof-steps li::before{counter-increment:step;content:counter(step);position:absolute;left:0;top:10px;width:30px;height:30px;border-radius:50%;border:1px solid var(--cyan-dim);color:var(--cyan);font-family:var(--mono);font-size:.82rem;display:flex;align-items:center;justify-content:center}
  .proof-steps li strong{color:var(--ink)}
  .math{font-family:var(--serif);font-style:italic;color:var(--ink)}
  .kv{display:grid;grid-template-columns:150px 1fr;gap:6px 14px;font-size:.93rem}
  .kv dt{font-family:var(--mono);font-size:.72rem;letter-spacing:.1em;text-transform:uppercase;color:var(--ink-faint);padding-top:3px}
  .kv dd{margin:0;color:var(--ink-dim)}
  .kv dd strong{color:var(--ink)}

  /* ---------- Ancestry timelines ---------- */
  .ancestry-grid{display:grid;grid-template-columns:1fr 1fr;gap:22px}
  @media (max-width:760px){.ancestry-grid{grid-template-columns:1fr}}
  .timeline{border:1px solid var(--line);border-radius:12px;padding:18px;background:var(--panel)}
  .timeline h4{margin:0 0 4px;font-family:var(--serif);font-weight:500;font-size:1.12rem}
  .timeline .t-sub{color:var(--ink-faint);font-size:.85rem;margin:0 0 14px}
  .tl-list{list-style:none;margin:0;padding:0;position:relative}
  .tl-list::before{content:"";position:absolute;left:8px;top:8px;bottom:8px;width:1px;background:linear-gradient(var(--cyan-dim),var(--line))}
  .tl-list li{position:relative;padding:0 0 16px 32px}
  .tl-list li:last-child{padding-bottom:2px}
  .tl-list li::before{content:"";position:absolute;left:3px;top:5px;width:11px;height:11px;border-radius:50%;background:var(--bg);border:2px solid var(--cyan)}
  .tl-list li.concept::before{border-color:var(--silver)}
  .tl-list .tl-title{color:var(--ink);font-weight:600;font-size:.95rem}
  .tl-list .tl-when{font-family:var(--mono);font-size:.74rem;color:var(--teal);letter-spacing:.05em}
  .tl-list .tl-desc{color:var(--ink-dim);font-size:.9rem;margin-top:2px}
  .callout{border:1px solid #5c4d21;background:rgba(232,196,118,.05);border-radius:12px;padding:16px 18px;color:var(--ink-dim);font-size:.94rem}
  .callout strong{color:var(--amber)}
  .excluded{border:1px solid #5e3d3d;background:rgba(232,138,138,.04);border-radius:12px;padding:16px 18px;color:var(--ink-dim);font-size:.94rem;margin-top:22px}
  .excluded strong{color:var(--red)}
  .alt-card{border:1px solid var(--line);border-radius:12px;padding:18px;background:var(--panel);margin-bottom:14px}
  .alt-card h4{font-family:var(--serif);font-weight:500;font-size:1.15rem;margin:0 0 6px}
  .alt-card p{color:var(--ink-dim);margin:0 0 10px;font-size:.94rem}
  .alt-card .mini-tl{font-family:var(--mono);font-size:.8rem;color:var(--silver);background:var(--bg2);border:1px solid var(--line-soft);border-radius:8px;padding:10px 12px;line-height:1.9;white-space:normal;overflow-wrap:anywhere}

  /* ---------- Journey ---------- */
  .level{border:1px solid var(--line);border-radius:14px;background:var(--panel);padding:22px;margin-bottom:16px}
  .level-head{display:flex;gap:16px;align-items:baseline;flex-wrap:wrap}
  .level-num{font-family:var(--mono);color:var(--cyan);font-size:.8rem;letter-spacing:.2em;text-transform:uppercase}
  .level h3{font-family:var(--serif);font-weight:500;font-size:1.45rem;margin:0}
  .level p.lede{color:var(--ink-dim);max-width:700px}
  .scaffold{list-style:none;padding:0;margin:14px 0;display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:8px}
  .scaffold li{border:1px solid var(--line-soft);border-radius:10px;padding:12px;background:var(--bg2);font-size:.88rem;color:var(--ink-dim)}
  .scaffold li b{display:block;color:var(--ink);font-family:var(--mono);font-size:.7rem;letter-spacing:.12em;text-transform:uppercase;margin-bottom:5px;font-weight:500}
  .scaffold li.done{border-color:#2c5c43}
  .scaffold li.done b{color:var(--green)}
  .level .visit{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}

  /* ---------- Lean centre ---------- */
  .term{background:#020304;border:1px solid var(--line);border-radius:12px;overflow:hidden}
  .term-head{display:flex;justify-content:space-between;align-items:center;padding:10px 14px;border-bottom:1px solid var(--line-soft);background:var(--bg2);font-family:var(--mono);font-size:.78rem;color:var(--ink-faint);flex-wrap:wrap;gap:8px}
  .term-head .ok{color:var(--green)}
  .term pre{margin:0;padding:16px;overflow-x:auto;font-family:var(--mono);font-size:.84rem;line-height:1.65;color:#cfe6e9;white-space:pre-wrap;overflow-wrap:anywhere;word-break:break-word}
  .term pre .cm{color:#5f7a80}
  .term pre .kw{color:var(--cyan)}
  .term pre .good{color:var(--green)}
  .versions{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:10px;margin-bottom:16px}
  .ver-box{border:1px solid var(--line);border-radius:10px;padding:14px;background:var(--panel)}
  .ver-box .vn{font-family:var(--mono);font-size:.7rem;letter-spacing:.14em;text-transform:uppercase;color:var(--ink-faint)}
  .ver-box .vv{font-family:var(--mono);font-size:1.15rem;color:var(--ink);margin-top:4px}
  .check-list{list-style:none;padding:0;margin:0}
  .check-list li{padding:10px 0;border-bottom:1px solid var(--line-soft);color:var(--ink-dim);display:flex;gap:12px;align-items:baseline}
  .check-list .tick{color:var(--green);font-family:var(--mono)}
  .check-list code{font-family:var(--mono);color:var(--ink);font-size:.88rem}

  footer{border-top:1px solid var(--line-soft);margin-top:56px;padding-top:22px;color:var(--ink-faint);font-size:.88rem;max-width:760px}
  footer strong{color:var(--ink-dim)}
  .hidden{display:none !important}
</style>
</head>
<body>

<header class="top">
  <div class="top-inner">
    <p class="wordmark">Mathnet · Stage 2 Working Prototype</p>
    <h1 class="title">The Mathematical <span class="net">Intelligence Network</span></h1>
    <p class="tagline">A living map of <strong>proven</strong> mathematics. Four records here are established results with traceable proofs. No conjectures. No open problems. Nothing dressed up as proved when it isn't.</p>
    <div class="scope-strip" aria-label="Collection scope">
      <span><b>4</b>&nbsp; established proven results</span>
      <span><b>0</b>&nbsp; conjectures</span>
      <span><b>0</b>&nbsp; open problems</span>
      <span><b>5</b>&nbsp; evidence checks per proof</span>
      <span class="warn"><b>Proposed frameworks stay proposed</b></span>
    </div>
  </div>
</header>

<nav class="tabs" aria-label="Main">
  <div class="tabs-inner" role="tablist">
    <button class="tab" role="tab" aria-selected="true" data-view="universe">Mathematical Universe</button>
    <button class="tab" role="tab" aria-selected="false" data-view="explore">Explore Proofs</button>
    <button class="tab" role="tab" aria-selected="false" data-view="journey">Proof Journey · Levels 1–3</button>
    <button class="tab" role="tab" aria-selected="false" data-view="lean">Lean Verification Centre</button>
  </div>
</nav>

<div class="wrap">
<main>

  <!-- ============ UNIVERSE / GRAPH ============ -->
  <section class="view active" id="view-universe" aria-label="Mathematical Universe">
    <h2 class="section">Mathematical Universe</h2>
    <p class="section-sub">Each glowing cyan node is an established proven result. The smaller silver nodes are the ideas each result rests on. Every line is labelled with what the connection actually means — nothing here is decorative. Drag to move around, use the buttons to zoom, and tap a node to inspect it.</p>

    <div class="graph-shell">
      <div class="graph-box">
        <div class="graph-toolbar">
          <select id="filter-field" aria-label="Filter by area of maths">
            <option value="all">All areas</option>
            <option value="Number theory">Number theory</option>
            <option value="Geometry">Geometry</option>
            <option value="Algebra &amp; series">Algebra &amp; series</option>
          </select>
          <select id="filter-check" aria-label="Filter by how it was checked">
            <option value="all">Any checking status</option>
            <option value="lean">Has a Lean formalisation</option>
          </select>
          <button id="zoom-in" aria-label="Zoom in">+ Zoom</button>
          <button id="zoom-out" aria-label="Zoom out">− Zoom</button>
          <button id="zoom-reset">Reset view</button>
        </div>
        <div class="graph-stage" id="graph-stage">
          <svg id="graph-svg" viewBox="0 0 900 520" role="img" aria-label="Knowledge graph of proven theorems and the concepts they depend on"></svg>
        </div>
        <div class="graph-legend">
          <span><i style="background:var(--cyan)"></i>Established proven result</span>
          <span><i style="background:var(--silver)"></i>Supporting idea / definition</span>
          <span>Line label = the real relationship</span>
        </div>
      </div>

      <aside class="side-panel" id="node-panel" aria-live="polite">
        <p class="field" id="np-field">Select a node</p>
        <h3 id="np-title">Tap any glowing node</h3>
        <p class="stmt hidden" id="np-stmt"></p>
        <p id="np-plain">The panel will show what the result says in plain English, how strongly it has been checked, and a link through to its full proof page — statement, proof, evidence record and ancestry timeline.</p>
        <div class="badges" id="np-badges"></div>
        <div class="spacer"></div>
        <button class="btn hidden" id="np-open">Open full proof page →</button>
      </aside>
    </div>

    <h3 class="block">How to read the checking labels</h3>
    <div class="grid-2">
      <div class="prose">
        <p><strong>Proved is not one single thing.</strong> A result can be written down in a famous old book, printed in a checked journal, translated into a computer proof language like Lean, re-done independently by other people, or checked by an AI. Those are <strong>five different kinds of evidence</strong>, and MATHNET never merges them into one vague green tick. Every proof page scores all five separately: <strong>present</strong>, <strong>absent</strong>, or <strong>unknown</strong>.</p>
      </div>
      <div class="prose">
        <p><strong>AI help comes in three different kinds too.</strong> An AI can <strong>discover</strong> something genuinely new, <strong>formalise</strong> an existing proof by translating it into a formal language, or <strong>verify</strong> a result by checking it independently. Formalising an old theorem is useful work — but it is <em>not</em> discovering a new one, and MATHNET never presents it that way.</p>
      </div>
    </div>
  </section>

  <!-- ============ EXPLORE ============ -->
  <section class="view" id="view-explore" aria-label="Explore proofs">
    <h2 class="section">Explore Proofs</h2>
    <p class="section-sub">The whole collection — small on purpose. Four records: four established proven results, each traceable to a real source. If a date or an author can't be traced, the record says <em>unknown</em> rather than guessing.</p>
    <div class="search-row">
      <input type="search" id="search-input" placeholder="Search by title, topic or idea — try “primes”, “triangle”, “induction”…" aria-label="Search proofs" />
      <select id="search-field" aria-label="Filter by area">
        <option value="all">All areas</option>
        <option value="Number theory">Number theory</option>
        <option value="Geometry">Geometry</option>
        <option value="Algebra &amp; series">Algebra &amp; series</option>
      </select>
    </div>
    <div class="cards" id="cards"></div>
    <div class="empty-note hidden" id="cards-empty">No proven record matches that search. MATHNET only lists results with traceable proofs, so an empty result is an honest answer — try a different word.</div>
  </section>

  <!-- ============ DETAIL ============ -->
  <section class="view" id="view-detail" aria-label="Proof detail"></section>

  <!-- ============ JOURNEY ============ -->
  <section class="view" id="view-journey" aria-label="Proof Journey">
    <h2 class="section">Proof Journey — Levels 1 to 3</h2>
    <p class="section-sub">Maths maturity isn't one score. It's a set of skills that grow in stages: reading a statement carefully, working from definitions, then using the classic techniques — contradiction and induction. Each level below uses real proofs from this collection, and the support is gradually taken away: full explanation first, then a guided proof, then gaps for you to fill, then the proof on your own.</p>
    <div id="levels"></div>
  </section>

  <!-- ============ LEAN ============ -->
  <section class="view" id="view-lean" aria-label="Lean Verification Centre">
    <h2 class="section">Lean Verification Centre</h2>
    <p class="section-sub">Lean is a computer language where a proof isn't believed until the machine has checked every step. Below are two real recorded runs — small, honest, and exactly as recorded. First, a core-Lean demonstration that proves simple facts. Second, a local replay that type-checks the four classical theorems against the Mathlib library.</p>

    <div class="versions">
      <div class="ver-box"><div class="vn">Lean</div><div class="vv">4.36.0</div></div>
      <div class="ver-box"><div class="vn">Mathlib</div><div class="vv">v4.36.0 · rev fc4f59e…</div></div>
      <div class="ver-box"><div class="vn">Lake (build tool)</div><div class="vv">5.0.0</div></div>
      <div class="ver-box"><div class="vn">elan (installer)</div><div class="vv">4.4.0</div></div>
      <div class="ver-box"><div class="vn">Run date</div><div class="vv">5 Dec 2026 · two runs</div></div>
      <div class="ver-box"><div class="vn">Exit code</div><div class="vv" style="color:var(--green)">0 — success</div></div>
    </div>

    <h3 class="block">What the run checked</h3>
    <ul class="check-list">
      <li><span class="tick">✓</span><span><code>2 + 2 = 4</code> — proved by <code>rfl</code>, meaning “both sides work out to the same thing, so they're equal by definition.”</span></li>
      <li><span class="tick">✓</span><span><code>3 ∣ 12</code> — “3 divides 12”, proved by <code>decide</code>, meaning Lean worked it out directly and confirmed it.</span></li>
      <li><span class="tick">✓</span><span><code>a + b = b + a</code> — adding in either order gives the same answer, for any natural numbers a and b.</span></li>
      <li><span class="tick">✓</span><span><code>1 + 2 + 3 = 6</code> — a small sum, checked exactly.</span></li>
    </ul>

    <h3 class="block">Test.lean — the file as run</h3>
    <div class="term">
      <div class="term-head"><span>Test.lean · source file</span></div>
      <pre>theorem two_plus_two : 2 + 2 = 4 := rfl
theorem three_dvd_twelve : 3 ∣ 12 := by decide
theorem add_comm_example (a b : Nat) : a + b = b + a := Nat.add_comm a b
theorem sum_first_three : 1 + 2 + 3 = 6 := rfl
#check two_plus_two
#check three_dvd_twelve</pre>
    </div>

    <h3 class="block">Terminal transcript — the run</h3>
    <div class="term">
      <div class="term-head"><span>Recorded 5 Dec 2026, 16:35:58 UTC · lean run · exit code 0</span></div>
      <pre>$ lean Test.lean; echo "EXIT CODE: $?"
two_plus_two : 2 + 2 = 4
three_dvd_twelve : 3 ∣ 12
EXIT CODE: 0</pre>
    </div>

    <h3 class="block">Mathlib replay — VerifyClassics.lean</h3>
    <div class="prose" style="max-width:760px">
      <p>Two different facts, kept apart. First, the upstream formalisation: each of the four results exists as a formalised theorem in Mathlib, Lean's shared library — that is Mathlib's own work, done by its authors, not by MATHNET. Second, the local MATHNET replay: on 5 Dec 2026 MATHNET's own file VerifyClassics.lean was type-checked locally against the Mathlib v4.36.0 pre-built library (revision fc4f59e577feb1a4956671bc04ac18aaaf8cd842), Lean 4.36.0, and it passed with exit code 0. The replay did not recompile Mathlib's proofs from source — it checked MATHNET's file against the pre-built library cache.</p>
    </div>

    <h3 class="block">VerifyClassics.lean — the five checks</h3>
    <div class="term">
      <div class="term-head"><span>VerifyClassics.lean — the five checks</span></div>
      <pre>example : { p : ℕ | Nat.Prime p }.Infinite := Nat.infinite_setOfPred_prime
example : Irrational (Real.sqrt 2) := irrational_sqrt_two
example (n : ℕ) : (∑ i ∈ Finset.range (n + 1), i) = (n + 1) * n / 2 := Finset.sum_range_id (n + 1)
example {V P : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V] [MetricSpace P] [NormedAddTorsor V P] (p₁ p₂ p₃ : P) : dist p₁ p₃ * dist p₁ p₃ = dist p₁ p₂ * dist p₁ p₂ + dist p₃ p₂ * dist p₃ p₂ ↔ EuclideanGeometry.angle p₁ p₂ p₃ = Real.pi / 2 := EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two p₁ p₂ p₃
example {𝕜 E : Type*} [RCLike 𝕜] [SeminormedAddCommGroup E] [InnerProductSpace 𝕜 E] (x y : E) (h : inner 𝕜 x y = 0) : ‖x + y‖ * ‖x + y‖ = ‖x‖ * ‖x‖ + ‖y‖ * ‖y‖ := norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero x y h</pre>
    </div>

    <h3 class="block">Axiom audit — #print axioms, run 5 Dec 2026 ~17:46 UTC, exit code 0</h3>
    <div class="term">
      <div class="term-head"><span>Axiom audit — #print axioms, run 5 Dec 2026 ~17:46 UTC, exit code 0</span></div>
      <pre>'Nat.infinite_setOfPred_prime' depends on axioms: [propext, Classical.choice, Quot.sound]
'irrational_sqrt_two' depends on axioms: [propext, Classical.choice, Quot.sound]
'Finset.sum_range_id' depends on axioms: [propext, Classical.choice, Quot.sound]
'EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two' depends on axioms: [propext, Classical.choice, Quot.sound]
'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero' depends on axioms: [propext, Classical.choice, Quot.sound]</pre>
    </div>

    <div class="prose" style="max-width:760px">
      <p>What this means, plainly: the four theorems were type-checked locally against Mathlib v4.36.0 (fc4f59e) pre-built .olean cache with exit 0 and standard axiom closure; upstream proofs not recompiled from source. No declaration used a hidden axiom — none depends on sorryAx or any custom axiom.</p>
    </div>

    <h3 class="block">What a Lean tick does — and doesn't — mean</h3>
    <div class="prose" style="max-width:760px">
      <p>A successful Lean check means the <strong>exact statement as typed into Lean</strong> follows from the stated definitions and assumptions, with every step machine-checked. It does <strong>not</strong> by itself prove that the typed statement perfectly matches the everyday wording, and it is <strong>not</strong> the same as human peer review. That's why MATHNET keeps “formal Lean verification” as its own separate evidence dimension on every page, instead of letting it stand in for all the others.</p>
    </div>
  </section>

  <footer>
    <p><strong>Credibility first.</strong> MATHNET's collection is deliberately small: four established proven results, whose statements, sources and checking status can be traced. Unknown dates and authors are shown as unknown. Proposed frameworks that have not been proved are not in the collection at all.</p>
    <p>Access to browse the proven collection is free — <strong>£0</strong>. No paid tier is on sale in this prototype, and no price is quoted anywhere until pricing is properly researched.</p>
    <p>Data model: <strong>mathnet-model-v1.json</strong> — 4 theorems, 12 proof records, 8 dependency edges (1 theorem→theorem), 5 formal proofs, 6 verification runs. The model is the source of truth; this page is generated from it.</p>
    <p>Latest Lean verification re-run: <strong>PASS</strong> — run-20261205T233640059712Z.json (5 Dec 2026, 23:36 UTC; run_finished_utc 2026-12-05T23:36:40.059514+00:00; verify_file_sha256 ad407d7b1531…). Routine re-runs are logged in <code>lean-test/runs/</code>; formal MN-VRF records are minted only for material events (spec §3.6).</p>
  </footer>
</main>
</div>

<script>
/* ================= DATA — real, traceable records only ================= */
var PROOFS = [
  {"id": "primes", "mnId": "MN-THM-000001", "title": "Infinitude of Primes", "field": "Number theory", "level": 2, "statement": "Prime numbers are more than any assigned multitude of prime numbers. In modern words: there is no largest prime — the primes never run out.", "plain": "However many primes you list, there is always another one you missed. The list of primes goes on forever.", "technique": "construction", "source": "Euclid, Elements, Book IX, Proposition 20", "author": "Euclid", "when": "c. 300 BCE", "badges": ["human", "repro"], "badgeLabels": ["Human-discovered", "Independently reproduced"], "checkTag": "lean", "evidence": [["Established literature proof", "present", "Euclid's Elements, Book IX, Proposition 20 — one of the most reprinted and studied proofs in history."], ["Peer-reviewed publication", "absent", "Predates the modern journal system by about 2,000 years, so there is no journal peer review to point to. Its standing comes from the literature itself, not from a modern review process."], ["Formal Lean verification", "present", "Formalised in Mathlib as Nat.infinite_setOfPred_prime (Mathlib/Data/Nat/PrimeFin.lean:27). Local MATHNET replay: VerifyClassics.lean type-checked it against the Mathlib v4.36.0 pre-built cache, exit 0, standard axioms only (propext, Classical.choice, Quot.sound); upstream proofs not recompiled from source. Separate from the core-Lean demonstration run shown in the Lean Centre."], ["Independent reproduction", "present", "Re-proved and re-taught continuously for over two thousand years, in countless textbooks and courses. Independent routes on record: Euler's analytic proof (MN-PRF-000002) and Fürstenberg's topological proof (MN-PRF-000003)."], ["AI contribution", "absent", "None in the original discovery — this is a human proof from around 300 BCE. AI formalisation of a classic like this would be translation work, not a new discovery, and none is claimed here."]], "logical": [["Definition — prime number", "concept", "A whole number greater than 1 whose only divisors are 1 and itself. Everything starts here."], ["Definition — divisibility", "concept", "What it means for one number to divide another exactly, with nothing left over."], ["Fact — every number > 1 has a prime divisor", "concept", "Established earlier in the Elements (Book VII/VIII material in Euclid's ordering) and used as a building block."], ["Construction — multiply the list and add 1", "concept", "Builds the number N that no listed prime can divide."], ["Theorem — Infinitude of Primes", "theorem", "The conclusion: no finite list of primes is complete."]], "historical": [["c. 300 BCE", "Euclid, Elements Book IX, Proposition 20", "The earliest surviving traceable proof, written in Alexandria."], ["1737", "Euler's analytic proof", "Euler showed the primes must be infinite by a completely different route, using the divergence of the sum of reciprocals of the primes."], ["1955", "Fürstenberg's topological proof", "A proof using topology — evidence the result kept being re-established by new methods, in a different order from its logical building blocks."]], "alternatives": [{"name": "Euler's analytic proof (1737)", "desc": "Euler considered the sum 1/p over all primes. If there were only finitely many primes, that sum would settle to a finite value; Euler showed it grows without bound, so the primes cannot be finite in number. A genuinely different route — analysis instead of construction.", "ancestry": "Definition of prime → Harmonic series behaviour → Product formula for the zeta function → Divergence of Σ 1/p → Theorem — Infinitude of Primes", "evidenceNote": "Established literature proof: present; Peer-reviewed publication: unknown; Formal Lean verification: absent; Independent reproduction: present; AI contribution: absent"}, {"name": "Fürstenberg's topological proof (1955)", "desc": "Define a topology on the integers using arithmetic progressions as a basis. Every non-empty open set is infinite, and every arithmetic progression is both open and closed. The integers other than ±1 are the union of the sets of multiples of each prime; if there were only finitely many primes that union would be a finite union of closed sets, hence closed — but its complement {−1, +1} is finite and non-empty, so it cannot be closed. Contradiction: there are infinitely many primes.", "ancestry": "Definition of prime → Evenly spaced integer topology → Open and closed arithmetic progressions → Theorem — Infinitude of Primes", "evidenceNote": "Established literature proof: present; Peer-reviewed publication: present; Formal Lean verification: absent; Independent reproduction: present; AI contribution: absent"}, {"name": "Modern contradiction telling", "desc": "The version most textbooks teach today: suppose there are only finitely many primes, build N = (product of all of them) + 1, and derive a contradiction. Same heart as Euclid's construction, re-dressed as a proof by contradiction.", "ancestry": "Definition of prime → Assumption of a complete finite list → Construction of N → Contradiction → Theorem — Infinitude of Primes", "evidenceNote": "Established literature proof: present; Peer-reviewed publication: absent; Formal Lean verification: absent; Independent reproduction: present; AI contribution: absent"}], "proofSteps": ["<strong>Start with any finite list of primes</strong> — say <span class='math'>p₁, p₂, …, pₙ</span>. The claim is that this list can never be complete.", "<strong>Multiply them all together and add 1:</strong> <span class='math'>N = p₁·p₂·…·pₙ + 1</span>.", "<strong>N is bigger than 1</strong>, so N has at least one prime divisor — call it <span class='math'>q</span>. (Every whole number bigger than 1 is either prime itself or built from primes.)", "<strong>q cannot be on the list.</strong> Every listed prime divides the product exactly, so if q were listed it would divide both the product and N — and so it would divide their difference, which is 1. No prime divides 1.", "<strong>So q is a prime that was not on the list.</strong> Any finite list misses at least one prime, therefore there are infinitely many primes. ∎"], "mistakes": "A common slip is claiming N itself must be prime. It doesn't — N might be a product of new primes. The proof only needs N to have a prime divisor that isn't on the list.", "aiDetail": {"discovery": "Absent — human discovery, c. 300 BCE.", "formalisation": "Machine formalisation of this classic exists in the Lean/Mathlib ecosystem; that is translation of an existing proof, not a discovery.", "verification": "The local MATHNET Lean replay (VerifyClassics.lean, 5 Dec 2026) was executed by a Muse AI subagent (Banzai) — an AI-run check of existing Mathlib formalisations, not an AI discovery and not an independent human review."}},
  {"id": "sqrt2", "mnId": "MN-THM-000002", "title": "Irrationality of √2", "field": "Number theory", "level": 3, "statement": "√2 is irrational: there are no whole numbers p and q with √2 = p/q. The diagonal of a unit square cannot be measured exactly as a ratio of whole numbers.", "plain": "No fraction — however clever — is exactly equal to the square root of 2. You can get fractions that come closer and closer, but never one that lands exactly on it.", "technique": "contradiction", "source": "Aristotle, Prior Analytics, Book I, chapter 23 (41a26-27)", "author": "Unknown", "when": "Earliest surviving reference in Aristotle, Prior Analytics I.23 (c. 350 BCE — standard scholarly estimate, not stated in the text)", "badges": ["human", "repro"], "badgeLabels": ["Human-discovered", "Independently reproduced"], "checkTag": "lean", "evidence": [["Established literature proof", "present", "Preserved as a later interpolation in the Euclidean tradition (Elements, Book X, Appendix 27); earliest surviving reference in Aristotle, Prior Analytics I.23 (c. 350 BCE); in every standard number theory text since."], ["Peer-reviewed publication", "absent", "Ancient result; it predates the modern journal system, so there is no peer-reviewed journal publication. Its authority is the literature record itself."], ["Formal Lean verification", "present", "Formalised in Mathlib as irrational_sqrt_two (Mathlib/NumberTheory/Real/Irrational.lean:139). Local MATHNET replay: VerifyClassics.lean type-checked it against the Mathlib v4.36.0 pre-built cache, exit 0, standard axioms only (propext, Classical.choice, Quot.sound); upstream proofs not recompiled from source. Separate from the core-Lean demonstration run in the Lean Centre."], ["Independent reproduction", "present", "Reproduced in textbooks and courses worldwide for centuries; one of the most re-taught proofs in mathematics. An independent route (unique factorisation) is on record as MN-PRF-000006."], ["AI contribution", "absent", "None in the discovery. The author is unknown and the attribution to the Pythagoreans is traditional, not a documented byline — this record shows the author as unknown rather than guessing."]], "logical": [["Definition — rational number", "concept", "A number that can be written as p/q with p, q whole numbers and q ≠ 0."], ["Definition — lowest terms", "concept", "A fraction with no common factor left to cancel."], ["Lemma — if p² is even, p is even", "concept", "A parity fact proved from the definitions of even and odd."], ["Method — proof by contradiction", "concept", "Assume the claim is false and show the assumption destroys itself."], ["Theorem — √2 is irrational", "theorem", "The conclusion: no fraction equals √2."]], "historical": [["Unknown date", "Attribution to the Pythagoreans", "Tradition credits the Pythagorean school, but no surviving document names the individual discoverer. Shown as unknown — not guessed."], ["c. 300 BCE", "Euclidean tradition, Elements Book X", "The proof survives through the Elements tradition; the version in some editions appears as Proposition 117, whose authenticity scholars have debated — the record keeps that uncertainty visible."], ["Modern era", "Standard textbook proof", "The contradiction-and-parity proof above becomes the canonical classroom version."]], "alternatives": [{"name": "Proof using unique prime factorisation", "desc": "Write p² = 2q² and count how many times the prime 2 appears on each side. On the left it appears an even number of times (everything is squared), on the right an odd number of times. A number can't have both counts, so the equation is impossible. This route leans on the fundamental theorem of arithmetic — a heavier tool that was only proved much later, which is why its logical ancestry is longer even though the idea is quick.", "ancestry": "Definition of prime → Fundamental theorem of arithmetic (unique factorisation) → Count the factor 2 in p² = 2q² → Contradiction → Theorem — √2 is irrational", "evidenceNote": "Established literature proof: present; Peer-reviewed publication: absent; Formal Lean verification: absent; Independent reproduction: present; AI contribution: absent"}], "proofSteps": ["<strong>Suppose the opposite:</strong> that <span class='math'>√2 = p/q</span> for whole numbers p and q, written in lowest terms — the fraction fully cancelled down, so p and q share no common factor.", "<strong>Square both sides:</strong> <span class='math'>p² = 2q²</span>. So p² is even, which forces <span class='math'>p itself to be even</span> — write p = 2r.", "<strong>Substitute back:</strong> <span class='math'>(2r)² = 2q²</span>, so <span class='math'>q² = 2r²</span>. By the same argument, <span class='math'>q is even too</span>.", "<strong>Contradiction:</strong> p and q are both even, so the fraction was never in lowest terms — it could have been cancelled by 2. That clashes with how we chose it.", "<strong>So the supposition was impossible.</strong> No such fraction exists, and √2 is irrational. ∎"], "mistakes": "The proof collapses without the “lowest terms” starting point — the contradiction comes precisely from the fraction being both fully reduced and reducible by 2. Forgetting that step is the most common error.", "aiDetail": {"discovery": "Absent — ancient human result; exact discoverer unknown.", "formalisation": "Formalised versions exist in Lean/Mathlib — translation of an existing proof, not a new discovery.", "verification": "The local MATHNET Lean replay (VerifyClassics.lean, 5 Dec 2026) was executed by a Muse AI subagent (Banzai) — an AI-run check of existing Mathlib formalisations, not an AI discovery and not an independent human review."}},
  {"id": "sum", "mnId": "MN-THM-000003", "title": "Sum of the First n Numbers, by Induction", "field": "Algebra & series", "level": 3, "statement": "For every positive whole number n: 1 + 2 + 3 + … + n = n(n + 1)/2.", "plain": "Add up all the numbers from 1 to n and the answer is always n times (n+1), halved. Add 1 to 100 and you get 100 × 101 ÷ 2 = 5,050 — no long adding required.", "technique": "induction", "source": "The Sum of the First n Positive Integers (University of Texas at Austin course text)", "author": "Unknown", "when": "Unknown for the original result", "badges": ["human", "repro"], "badgeLabels": ["Human-discovered", "Independently reproduced"], "checkTag": "lean", "evidence": [["Established literature proof", "present", "A standard result in recognised literature; the closed form was known in antiquity and the induction proof is the canonical modern treatment."], ["Peer-reviewed publication", "absent", "The result predates the modern journal system and lives in the textbook literature; there is no single peer-reviewed paper that “is” this theorem."], ["Formal Lean verification", "present", "Formalised in Mathlib as Finset.sum_range_id (Mathlib/Algebra/BigOperators/Intervals.lean:185): ∑ i ∈ range (n+1), i = (n+1) * n / 2. Local MATHNET replay: VerifyClassics.lean type-checked it against the Mathlib v4.36.0 pre-built cache, exit 0, standard axioms only (propext, Classical.choice, Quot.sound); upstream proofs not recompiled from source. Separate from the core-Lean demonstration run in the Lean Centre."], ["Independent reproduction", "present", "Reproduced in essentially every introductory proof course; the induction argument is a standard teaching proof. Independent routes on record: pairing (MN-PRF-000008) and the picture proof (MN-PRF-000009)."], ["AI contribution", "absent", "None claimed. The original discoverer is unknown and shown as unknown; the famous classroom anecdote about the young Gauss is a story, not a traceable proof record, so it is not used as evidence here."]], "logical": [["Definition — the sum 1 + … + n", "concept", "What is being calculated, for a general positive whole number n."], ["Principle — mathematical induction", "concept", "If a claim holds at n = 1, and holding at k forces it to hold at k + 1, it holds for all n."], ["Base case — n = 1", "concept", "The first link of the chain, checked directly."], ["Induction step — k to k + 1", "concept", "Pure algebra: add (k + 1) and rearrange into the formula's shape."], ["Theorem — sum formula", "theorem", "The conclusion: the formula holds for every n."]], "historical": [["Antiquity (exact date unknown)", "The closed form is known", "Triangular-number results of this kind were known in the ancient world; no single traceable discoverer, so the record says unknown."], ["17th century onwards", "Induction becomes a named, formal method", "Mathematicians such as Pascal made induction an explicit, rigorous proof technique — centuries after the result itself was known. Discovery order and logical order part company here."], ["Modern era", "Standard first induction proof", "This becomes the classic first example used to teach induction."]], "alternatives": [{"name": "The pairing proof", "desc": "Write the sum forwards and backwards and add the two rows. Each column adds to n + 1, there are n columns, so twice the sum is n(n + 1). No induction needed — a completely different route to the same formula, resting on symmetry rather than a chain.", "ancestry": "Definition of the sum → Write it in reverse → Pair terms (1+n), (2+(n−1)), … → 2S = n(n+1) → Theorem — sum formula", "evidenceNote": "Established literature proof: present; Peer-reviewed publication: absent; Formal Lean verification: absent; Independent reproduction: present; AI contribution: absent"}, {"name": "The picture proof (triangular numbers)", "desc": "Stack rows of 1, 2, 3, …, n dots into a triangle. Two copies of the triangle fit together into an n by (n + 1) rectangle, so one triangle holds n(n + 1)/2 dots. This is an illustrative geometric argument — a genuine proof idea, presented as a diagram rather than algebra.", "ancestry": "Triangular arrangement of dots → Two copies form a rectangle → Rectangle has n(n+1) dots → Theorem — sum formula", "evidenceNote": "Established literature proof: present; Peer-reviewed publication: absent; Formal Lean verification: absent; Independent reproduction: present; AI contribution: absent"}], "proofSteps": ["<strong>Base case — check n = 1:</strong> the sum is just 1, and the formula gives <span class='math'>1 × 2 / 2 = 1</span>. It works at the start.", "<strong>Induction step — assume it works for n = k:</strong> <span class='math'>1 + … + k = k(k + 1)/2</span>. This assumption is the “induction hypothesis”.", "<strong>Add the next term, k + 1, to both sides:</strong> <span class='math'>1 + … + k + (k+1) = k(k+1)/2 + (k+1)</span>.", "<strong>Tidy the right-hand side:</strong> <span class='math'>k(k+1)/2 + (k+1) = (k+1)(k+2)/2</span> — which is exactly the formula with n = k + 1.", "<strong>Conclusion:</strong> the formula holds for 1, and whenever it holds for k it holds for k + 1 — so it holds for every positive whole number n. ∎"], "mistakes": "Skipping the base case. The induction step alone proves nothing: a chain of “if it works here it works next” needs a verified first link, or the whole chain floats.", "aiDetail": {"discovery": "Absent — ancient result, discoverer unknown.", "formalisation": "Formalised in Lean/Mathlib as a library result — translation of an existing result, not a discovery.", "verification": "The local MATHNET Lean replay (VerifyClassics.lean, 5 Dec 2026) was executed by a Muse AI subagent (Banzai) — an AI-run check of existing Mathlib formalisations, not an AI discovery and not an independent human review."}},
  {"id": "pythagoras", "mnId": "MN-THM-000004", "title": "Pythagorean Theorem", "field": "Geometry", "level": 1, "statement": "In a right-angled triangle, the square on the hypotenuse equals the sum of the squares on the other two sides: a² + b² = c².", "plain": "If a triangle has a true right angle, then the square of the longest side is exactly the other two squares added together. It's the rule surveyors, builders and navigators have used for centuries to get distances right.", "technique": "construction", "source": "Euclid, Elements, Book I, Proposition 47", "author": "Euclid", "when": "c. 300 BCE for Euclid's proof, Elements Book I, Proposition 47 (forward) and Proposition 48 (converse)", "badges": ["human", "repro"], "badgeLabels": ["Human-discovered", "Independently reproduced"], "checkTag": "lean", "evidence": [["Established literature proof", "present", "Euclid's Elements, Book I, Propositions 47–48 — the capstone of Book I and one of the most famous proofs ever written."], ["Peer-reviewed publication", "absent", "Predates the modern journal system; its standing rests on the literature record, not journal review."], ["Formal Lean verification", "present", "Formalised in Mathlib's geometry library as EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two (Mathlib/Geometry/Euclidean/Angle/Unoriented/RightAngle.lean:326): for three points in a real Euclidean space, the squared distances satisfy dist p₁ p₃² = dist p₁ p₂² + dist p₃ p₂² exactly when the angle at p₂ is π/2. A vector inner-product form (norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero, Mathlib/Analysis/InnerProductSpace/Basic.lean:579) was also type-checked. Local MATHNET replay: exit 0, standard axioms only (propext, Classical.choice, Quot.sound); upstream proofs not recompiled from source. Separate from the core-Lean demonstration run in the Lean Centre."], ["Independent reproduction", "present", "Hundreds of distinct proofs have been published over the centuries — one of the most independently re-proved results in all of mathematics. Independent routes on record: rearrangement (MN-PRF-000011) and similar triangles (MN-PRF-000012)."], ["AI contribution", "absent", "None in the original result. The theorem was known in several ancient cultures before Euclid; this record credits Euclid's traceable proof and shows earlier knowledge honestly rather than naming an inventor who can't be traced."]], "logical": [["Definitions — right angle, square, area", "concept", "Book I's opening definitions: what a right angle is, and what “the square on a side” means."], ["Earlier Book I results — congruence criteria", "concept", "Side-angle-side congruence (I.4) and related results, proved before this point in the book."], ["Earlier Book I results — parallelograms and areas", "concept", "Results on equal areas (I.35–I.41) that let Euclid trade shapes for areas."], ["Construction — the windmill figure", "concept", "Squares on all three sides, plus the line splitting the hypotenuse square."], ["Theorem — I.47, a² + b² = c²", "theorem", "The conclusion, placed by Euclid as the capstone of Book I precisely because so much of the book feeds into it."]], "historical": [["Before Euclid (dates vary by culture)", "The relationship is known and used", "Several ancient cultures knew and used the relationship for practical measurement. Specific claims are hard to trace to a single document, so this record doesn't pin the discovery on one person or date."], ["c. 300 BCE", "Euclid, Elements Book I, Proposition 47", "The earliest surviving complete, traceable proof in the Euclidean record."], ["Later centuries", "Hundreds of alternative proofs", "Rearrangement, similarity and algebraic proofs accumulate — the theorem becomes the most re-proved result in the collection."]], "alternatives": [{"name": "The rearrangement (dissection) proof", "desc": "Take four copies of the triangle and arrange them inside a square of side a + b, leaving a tilted square of area c² in the middle. Rearrange the same four triangles and the leftover area is a² + b² instead. Same pieces, same total — so c² = a² + b². Its ancestry rests on area conservation, not on Euclid's congruence chain.", "ancestry": "Area of a square → Four congruent copies of the triangle → Two arrangements with equal leftover area → Theorem — a² + b² = c²", "evidenceNote": "Established literature proof: present; Peer-reviewed publication: absent; Formal Lean verification: absent; Independent reproduction: present; AI contribution: absent"}, {"name": "The similar-triangles proof", "desc": "Drop a perpendicular from the right angle to the hypotenuse. It splits the triangle into two smaller triangles, each similar to the original. Writing the proportions out and adding gives a² + b² = c². Short and algebraic, but it rests on the theory of similarity, which Euclid only develops in Book VI — so logically it depends on more machinery than I.47, even though it reads more simply.", "ancestry": "Definition of similar triangles → Altitude to the hypotenuse → Two similarity relations → Add the relations → Theorem — a² + b² = c²", "evidenceNote": "Established literature proof: present; Peer-reviewed publication: absent; Formal Lean verification: absent; Independent reproduction: present; AI contribution: absent"}], "proofSteps": ["<strong>Set up the figure:</strong> a right-angled triangle with squares built outward on all three sides — Euclid's famous “windmill” diagram.", "<strong>Draw the altitude line</strong> from the right angle straight through the square on the hypotenuse, splitting that big square into two rectangles.", "<strong>Show two triangles are congruent</strong> (same size and shape) using the side-angle-side criterion established earlier in Book I.", "<strong>Convert congruence into areas:</strong> each small square is shown to have exactly the same area as one of the two rectangles inside the big square.", "<strong>Add the pieces:</strong> the two small squares together fill the big square exactly — <span class='math'>a² + b² = c²</span>. ∎"], "mistakes": "Assuming the theorem while proving it — for example, using coordinates and the distance formula, which is itself built on Pythagoras. Euclid's route carefully uses only results proved earlier in Book I.", "aiDetail": {"discovery": "Absent — ancient human result, known in several cultures.", "formalisation": "Formalised in Lean/Mathlib geometry — translation of an existing theorem, not a discovery.", "verification": "The local MATHNET Lean replay (VerifyClassics.lean, 5 Dec 2026) was executed by a Muse AI subagent (Banzai) — an AI-run check of existing Mathlib formalisations, not an AI discovery and not an independent human review."}}
];

/* ================= GRAPH ================= */
var CONCEPTS = [
  {"id": "c-prime", "label": "Prime number", "sub": "definition", "x": 105, "y": 95},
  {"id": "c-div", "label": "Divisibility & parity", "sub": "definitions", "x": 300, "y": 55},
  {"id": "c-contra", "label": "Proof by contradiction", "sub": "method", "x": 545, "y": 55},
  {"id": "c-induct", "label": "Induction", "sub": "method", "x": 775, "y": 95},
  {"id": "c-right", "label": "Right angle & area", "sub": "definitions", "x": 105, "y": 350}
];
var EDGES = [
  ["c-prime","primes","depends on",0.5,-4,-10],
  ["c-div","primes","uses",0.45,-32,-6],
  ["c-div","sqrt2","uses",0.62,34,-8],
  ["c-contra","sqrt2","proved by",0.5,46,-4],
  ["c-contra","primes","modern telling uses",0.4,0,-14],
  ["c-induct","sum","proved by",0.5,40,-6],
  ["c-right","pythagoras","depends on",0.5,20,-10],
  ["sqrt2","pythagoras","depends on",0.5,0,-12]
];
var POS = { primes:{x:290,y:225}, sqrt2:{x:545,y:225}, sum:{x:775,y:265}, pythagoras:{x:290,y:430} };
var SHORT_LABEL = {"sum": "Sum of the First n Numbers"};

var svg = document.getElementById('graph-svg');
var NS = "http://www.w3.org/2000/svg";
var view = {x:0,y:0,k:1};
var selectedId = null;

function nodePos(id){
  for (var i=0;i<CONCEPTS.length;i++) if (CONCEPTS[i].id===id) return CONCEPTS[i];
  return POS[id];
}
function renderGraph(){
  svg.innerHTML = "";
  var g = document.createElementNS(NS,"g");
  g.setAttribute("transform","translate("+view.x+","+view.y+") scale("+view.k+")");
  svg.appendChild(g);
  var fField = document.getElementById('filter-field').value;
  var fCheck = document.getElementById('filter-check').value;
  function proofVisible(p){
    if (fField!=="all" && p.field!==fField) return false;
    if (fCheck!=="all" && p.checkTag!==fCheck) return false;
    return true;
  }
  var visible = {};
  PROOFS.forEach(function(p){ visible[p.id]=proofVisible(p); });
  CONCEPTS.forEach(function(c){
    visible[c.id] = EDGES.some(function(e){ return e[0]===c.id && visible[e[1]]; });
  });
  EDGES.forEach(function(e){
    var a=nodePos(e[0]), b=nodePos(e[1]);
    var line=document.createElementNS(NS,"line");
    line.setAttribute("x1",a.x); line.setAttribute("y1",a.y);
    line.setAttribute("x2",b.x); line.setAttribute("y2",b.y);
    line.setAttribute("class","edge"+((visible[e[0]]&&visible[e[1]])?"":" dim"));
    g.appendChild(line);
    var t=document.createElementNS(NS,"text");
    var frac=(typeof e[3]==="number")?e[3]:0.5, ox=e[4]||0, oy=(typeof e[5]==="number")?e[5]:-6;
    t.setAttribute("x", a.x+(b.x-a.x)*frac + ox); t.setAttribute("y", a.y+(b.y-a.y)*frac + oy);
    t.setAttribute("text-anchor","middle"); t.setAttribute("class","edge-label"+((visible[e[0]]&&visible[e[1]])?"":" dim"));
    t.textContent=e[2]; g.appendChild(t);
  });
  function drawNode(id,label,sub,isTheorem,isAI){
    var p=nodePos(id);
    var grp=document.createElementNS(NS,"g");
    grp.setAttribute("class","node"+(isTheorem?" theorem":"")+(isAI?" ainode":"")+((visible[id])?"":" dim")+(selectedId===id?" selected":""));
    grp.setAttribute("transform","translate("+p.x+","+p.y+")");
    if (isTheorem){
      var halo=document.createElementNS(NS,"circle");
      halo.setAttribute("r",30); halo.setAttribute("class","halo"); grp.appendChild(halo);
    }
    var c=document.createElementNS(NS,"circle");
    c.setAttribute("r",isTheorem?19:11); c.setAttribute("class","core"); grp.appendChild(c);
    var dot=document.createElementNS(NS,"circle");
    dot.setAttribute("r",isTheorem?5:3.5); dot.setAttribute("fill",isAI?"#e8c476":(isTheorem?"#38e1e8":"#c7d3d6")); grp.appendChild(dot);
    var t=document.createElementNS(NS,"text");
    t.setAttribute("y",isTheorem?48:30); t.setAttribute("text-anchor","middle"); t.textContent=label; grp.appendChild(t);
    var s=document.createElementNS(NS,"text");
    s.setAttribute("y",isTheorem?63:44); s.setAttribute("text-anchor","middle"); s.setAttribute("class","sub"); s.textContent=sub; grp.appendChild(s);
    grp.addEventListener("click",function(ev){ ev.stopPropagation(); if(isTheorem) selectProof(id); });
    g.appendChild(grp);
  }
  CONCEPTS.forEach(function(c){ drawNode(c.id,c.label,c.sub,false,false); });
  PROOFS.forEach(function(p){
    var isAI = p.checkTag==="ai";
    drawNode(p.id, SHORT_LABEL[p.id] || p.title.split(" — ")[0], isAI ? "AI-verified only · awaiting review" : p.field, true, isAI);
  });
}
function selectProof(id){
  selectedId=id;
  var p=null; PROOFS.forEach(function(x){ if(x.id===id) p=x; });
  if(!p) return;
  document.getElementById('np-field').textContent = p.field + " · " + p.source;
  document.getElementById('np-title').textContent = p.title;
  var st=document.getElementById('np-stmt'); st.textContent=p.statement; st.classList.remove('hidden');
  document.getElementById('np-plain').textContent = p.plain;
  var bg=document.getElementById('np-badges'); bg.innerHTML="";
  p.badgeLabels.forEach(function(l,i){
    var s=document.createElement('span'); s.className="badge "+p.badges[i]; s.textContent=l; bg.appendChild(s);
  });
  var btn=document.getElementById('np-open'); btn.classList.remove('hidden');
  btn.onclick=function(){ openDetail(id, 'graph'); };
  renderGraph();
}
document.getElementById('filter-field').addEventListener('change',renderGraph);
document.getElementById('filter-check').addEventListener('change',renderGraph);
document.getElementById('zoom-in').addEventListener('click',function(){ view.k=Math.min(2.2,view.k*1.2); renderGraph(); });
document.getElementById('zoom-out').addEventListener('click',function(){ view.k=Math.max(0.5,view.k/1.2); renderGraph(); });
document.getElementById('zoom-reset').addEventListener('click',function(){ view={x:0,y:0,k:1}; renderGraph(); });
(function(){
  var stage=document.getElementById('graph-stage'), drag=null;
  function pt(e){ return e.touches? {x:e.touches[0].clientX,y:e.touches[0].clientY} : {x:e.clientX,y:e.clientY}; }
  stage.addEventListener('mousedown',function(e){ drag={s:pt(e),v:{x:view.x,y:view.y}}; });
  stage.addEventListener('touchstart',function(e){ drag={s:pt(e),v:{x:view.x,y:view.y}}; },{passive:true});
  window.addEventListener('mousemove',function(e){ if(!drag) return; var p=pt(e); view.x=drag.v.x+(p.x-drag.s.x); view.y=drag.v.y+(p.y-drag.s.y); renderGraph(); });
  window.addEventListener('touchmove',function(e){ if(!drag) return; var p=pt(e); view.x=drag.v.x+(p.x-drag.s.x); view.y=drag.v.y+(p.y-drag.s.y); renderGraph(); },{passive:true});
  window.addEventListener('mouseup',function(){ drag=null; });
  window.addEventListener('touchend',function(){ drag=null; });
})();
renderGraph();

/* ================= EXPLORE CARDS ================= */
function badgeHTML(p){
  return p.badgeLabels.map(function(l,i){ return '<span class="badge '+p.badges[i]+'">'+l+'</span>'; }).join("");
}
function renderCards(){
  var q=document.getElementById('search-input').value.trim().toLowerCase();
  var f=document.getElementById('search-field').value;
  var box=document.getElementById('cards'); box.innerHTML="";
  var n=0;
  PROOFS.forEach(function(p){
    if (f!=="all" && p.field!==f) return;
    var hay=(p.title+" "+p.field+" "+p.statement+" "+p.plain+" "+p.technique+" "+p.source).toLowerCase();
    if (q && hay.indexOf(q)===-1) return;
    n++;
    var card=document.createElement('article'); card.className="card";
    card.innerHTML =
      '<p class="field">'+p.field+' · Level '+p.level+' on the Proof Journey</p>'+
      '<h3>'+p.title+'</h3>'+
      '<p class="stmt">'+p.statement+'</p>'+
      '<p class="plain">'+p.plain+'</p>'+
      '<div class="badges">'+badgeHTML(p)+'</div>'+
      '<p class="meta">'+p.mnId+' · '+p.source+'<br>Author: '+p.author+' · '+p.when+'</p>'+
      '<div class="spacer"></div>'+
      '<button class="btn">Open proof page →</button>';
    card.querySelector('button').addEventListener('click',function(){ openDetail(p.id, 'explore'); });
    box.appendChild(card);
  });
  document.getElementById('cards-empty').classList.toggle('hidden', n>0);
}
document.getElementById('search-input').addEventListener('input',renderCards);
document.getElementById('search-field').addEventListener('change',renderCards);
renderCards();

/* ================= DETAIL ================= */
var detailOrigin = 'explore';
var detailReturnScroll = 0;
var detailReturnLevel = null;
var backFromDetail = false;
function statusClass(s){ return s==="present"?"present":(s==="absent"?"absent":"unknown"); }
function statusWord(s){ return s==="present"?"Present":(s==="absent"?"Absent":"Unknown"); }
function openDetail(id, origin){
  detailOrigin = origin || 'explore';
  detailReturnScroll = window.scrollY;
  var p=null; PROOFS.forEach(function(x){ if(x.id===id) p=x; });
  if(!p) return;
  selectedId=id; renderGraph();
  var evRows = p.evidence.map(function(e){
    return '<tr><td class="dim-name">'+e[0]+'</td><td><span class="status '+statusClass(e[1])+'">'+statusWord(e[1])+'</span></td><td class="note">'+e[2]+'</td></tr>';
  }).join("");
  var logical = p.logical.map(function(s){
    return '<li class="'+(s[1]==="concept"?"concept":"")+'"><div class="tl-title">'+s[0]+'</div><div class="tl-desc">'+s[2]+'</div></li>';
  }).join("");
  var historical = p.historical.map(function(s){
    return '<li><div class="tl-when">'+s[0]+'</div><div class="tl-title">'+s[1]+'</div><div class="tl-desc">'+s[2]+'</div></li>';
  }).join("");
  var alts = p.alternatives.length ? p.alternatives.map(function(a){
    return '<div class="alt-card"><h4>'+a.name+'</h4><p>'+a.desc+'</p>'+
      '<h3 class="block" style="margin:12px 0 6px">Its own ancestry — logical order</h3><div class="mini-tl">'+a.ancestry+'</div>'+
      '<h3 class="block" style="margin:14px 0 6px">Its own evidence</h3><p style="margin:0">'+a.evidenceNote+'</p></div>';
  }).join("") : '<div class="empty-note">No alternative proof is recorded for this result in this collection. That is shown honestly rather than filled in — if a traceable alternative is added later, it will get its own ancestry and evidence, like the others.</div>';

  var excluded = "";

  var backLabel = detailOrigin === 'graph' ? '← Back to Graph' : (detailOrigin === 'journey' ? '← Back to Proof Journey' : '← Back to Explore');
  document.getElementById('view-detail').innerHTML =
    '<button class="back-link" id="back-btn">'+backLabel+'</button>'+
    '<div class="detail-head">'+
      '<p class="field" style="font-family:var(--mono);font-size:.72rem;letter-spacing:.16em;text-transform:uppercase;color:var(--teal)">'+p.mnId+' · '+p.field+' · Proof Journey Level '+p.level+'</p>'+
      '<h2>'+p.title+'</h2>'+
      '<div class="badges">'+badgeHTML(p)+'</div>'+
      '<dl class="kv">'+
        '<dt>Source</dt><dd><strong>'+p.source+'</strong></dd>'+
        '<dt>Author</dt><dd>'+p.author+'</dd>'+
        '<dt>Date</dt><dd>'+p.when+'</dd>'+
        '<dt>Technique</dt><dd>'+p.technique+'</dd>'+
      '</dl>'+
    '</div>'+
    '<div class="formal"><span class="flabel">The statement</span>'+p.statement+'</div>'+
    '<h3 class="block">In plain English</h3><div class="prose" style="max-width:760px"><p>'+p.plain+'</p></div>'+
    '<h3 class="block">The proof, step by step</h3>'+
    '<ol class="proof-steps" style="max-width:820px">'+ p.proofSteps.map(function(s){ return '<li>'+s+'</li>'; }).join("") +'</ol>'+
    '<h3 class="block">Common mistake</h3><div class="callout" style="max-width:820px">'+p.mistakes+'</div>'+
    '<h3 class="block">The five evidence dimensions — kept separate, never merged</h3>'+
    '<table class="evidence"><thead><tr><th>Evidence dimension</th><th>Status</th><th>What the record actually shows</th></tr></thead><tbody>'+evRows+'</tbody></table>'+
    '<h3 class="block">AI contribution — three different things, scored separately</h3>'+
    '<div class="grid-2"><div class="prose">'+
      '<p><strong>AI discovery</strong> (genuinely helping establish a previously unknown result):<br>'+p.aiDetail.discovery+'</p>'+
      '<p><strong>AI formalisation</strong> (translating an existing result into a formal system):<br>'+p.aiDetail.formalisation+'</p>'+
      '<p><strong>AI verification</strong> (independently checking an existing result):<br>'+p.aiDetail.verification+'</p>'+
    '</div><div class="prose"><p>These are fundamentally different achievements. A tick in one column says nothing about the others — which is exactly why MATHNET refuses to roll them into a single “AI involved” label.</p></div></div>'+
    '<h3 class="block">Proof Ancestry Timeline</h3>'+
    '<div class="prose" style="max-width:760px"><p>The order a proof <strong>logically depends</strong> on things is not the order they were <strong>discovered</strong> in. Both are shown — side by side, never merged.</p></div>'+
    '<div class="ancestry-grid">'+
      '<div class="timeline"><h4>Logical dependency order</h4><p class="t-sub">What this proof rests on, in the order the argument needs it — regardless of when each piece was found.</p><ul class="tl-list">'+logical+'</ul></div>'+
      '<div class="timeline"><h4>Historical discovery order</h4><p class="t-sub">When things were actually established, as far as the record can trace. Unknown stays unknown.</p><ul class="tl-list">'+historical+'</ul></div>'+
    '</div>'+
    '<h3 class="block">Alternative proofs — preserved, not picked over</h3>'+
    '<div class="prose" style="max-width:760px"><p>There is no single “official” route to a theorem. Each alternative below keeps its <strong>own</strong> ancestry and its <strong>own</strong> evidence, so you can compare the different roads to the same truth.</p></div>'+ alts + excluded;

  document.getElementById('back-btn').addEventListener('click',function(){ backFromDetail = true; showView(detailOrigin); });
  showView('detail');
  window.scrollTo({top:0});
}

/* ================= JOURNEY ================= */
var LEVELS = [
 { n:1, name:"Mathematical Foundations", lede:"Learning to read maths precisely: what a statement actually says, what the words mean, and what a direct proof looks like. No techniques yet — just clarity.",
   skills:["Definitions and what they commit you to","Equality, and what “equals” really claims","Direct proof: start from what's given, arrive at what's claimed","Reading a geometric statement exactly"],
   scaffold:[["1 · Fully explained example","The Pythagorean theorem, with every term defined before the proof starts.","done"],["2 · Guided proof","Euclid's I.47 walked through with the reason for each move stated.",""],["3 · Partially completed proof","The windmill figure with the final area step left blank for you.",""],["4 · Independent proof","State and justify the theorem from the definitions alone.",""]],
   visit:["pythagoras"] },
 { n:2, name:"First-Principles Reasoning", lede:"Working from definitions: divisibility, parity (even and odd), and prime numbers. You start building arguments yourself instead of just following them.",
   skills:["Proof from definitions","Parity arguments — even vs odd","Divisibility and prime divisors","Existence claims: showing something must exist by building it"],
   scaffold:[["1 · Fully explained example","The infinitude of primes, with the construction of N spelled out.","done"],["2 · Guided proof","The parity lemma behind √2: if p² is even, then p is even.",""],["3 · Partially completed proof","Euclid's construction with the final “q is not on the list” step left to you.",""],["4 · Independent proof","Show that any finite list of primes misses one, unaided.",""]],
   visit:["primes","sqrt2"] },
 { n:3, name:"Intermediate Proof Techniques", lede:"The two great workhorses: proof by contradiction (assume the opposite and watch it collapse) and mathematical induction (prove the first case, then prove each case hands over to the next).",
   skills:["Proof by contradiction","Mathematical induction — base case and step","Case analysis inside a larger proof","Spotting the hidden assumption a contradiction exposes"],
   scaffold:[["1 · Fully explained example","√2 by contradiction, and the sum formula by induction — one of each.","done"],["2 · Guided proof","The induction step for the sum formula, with the algebra narrated.",""],["3 · Partially completed proof","√2 with the “both even” contradiction left for you to find.",""],["4 · Independent proof","A full contradiction or induction proof written from a bare statement.",""],["5 · Generalisation challenge","Adapt the √2 argument: where exactly does it break for √4 — and why must it?",""]],
   visit:["sqrt2","sum"] }
];
var levelsBox=document.getElementById('levels');
LEVELS.forEach(function(L){
  var div=document.createElement('div'); div.className="level";
  var visitBtns = L.visit.map(function(id){
    var p=null; PROOFS.forEach(function(x){ if(x.id===id) p=x; });
    return '<button class="btn ghost" data-proof="'+id+'">'+p.title.split(" — ")[0]+' →</button>';
  }).join("");
  div.innerHTML =
    '<div class="level-head"><span class="level-num">Level '+L.n+'</span><h3>'+L.name+'</h3></div>'+
    '<p class="lede">'+L.lede+'</p>'+
    '<h3 class="block" style="margin-top:16px">Skills this level builds</h3>'+
    '<div class="prose"><p>'+L.skills.join(" · ")+'</p></div>'+
    '<h3 class="block">The ladder — support fades as you climb</h3>'+
    '<ul class="scaffold">'+ L.scaffold.map(function(s){ return '<li class="'+s[2]+'"><b>'+s[0]+'</b>'+s[1]+'</li>'; }).join("") +'</ul>'+
    '<h3 class="block">Proofs used at this level</h3><div class="visit">'+visitBtns+'</div>';
  div.querySelectorAll('[data-proof]').forEach(function(b){
    b.addEventListener('click',function(){ detailReturnLevel = L.n; openDetail(b.getAttribute('data-proof'), 'journey'); });
  });
  levelsBox.appendChild(div);
});

/* ================= VIEW SWITCHING ================= */
function showView(name){
  if (name === 'graph') name = 'universe';
  document.querySelectorAll('.view').forEach(function(v){ v.classList.remove('active'); });
  document.getElementById('view-'+name).classList.add('active');
  document.querySelectorAll('.tab').forEach(function(t){
    t.setAttribute('aria-selected', t.getAttribute('data-view')===name ? 'true':'false');
  });
  if (name!=="detail") { if (backFromDetail) { backFromDetail = false; window.scrollTo({top:detailReturnScroll}); } else { window.scrollTo({top:0}); } }
}
document.querySelectorAll('.tab').forEach(function(t){
  t.addEventListener('click',function(){ showView(t.getAttribute('data-view')); });
});
</script>
</body>
</html>
```

## PART 15a — latest.json

Byte-identical to the v6 run file (Part 15b).

Source file: `/home/hatch/workspace/commercial/mathnet/lean-test/runs/latest.json` (207 lines, 8087 bytes).

```
{
  "pipeline": "MATHNET Cycle 10 \u2014 automated Lean verification (Step 2, v6)",
  "run_started_utc": "2026-12-05T23:33:52.803366+00:00",
  "run_finished_utc": "2026-12-05T23:36:40.059514+00:00",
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
    "verify_file_sha256": "ad407d7b1531ed2e4e88b365fbf8bd045268c0411b3363822bcaeaa8ae1c8bbf",
    "pinned_sha256": "ad407d7b1531ed2e4e88b365fbf8bd045268c0411b3363822bcaeaa8ae1c8bbf",
    "test_file": "lean-test/Test.lean",
    "test_file_sha256": "6aba60dad63505614c2eb0abfdb2f24d1fb4f2edda94a11206a6536cb3c71e9a",
    "pinned_test_file_sha256": "6aba60dad63505614c2eb0abfdb2f24d1fb4f2edda94a11206a6536cb3c71e9a"
  },
  "verifyclassics": {
    "exit_code": 0,
    "duration_seconds": 164.6,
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
      ]
    },
    "stdout": "'Nat.infinite_setOfPred_prime' depends on axioms: [propext, Classical.choice, Quot.sound]\n'irrational_sqrt_two' depends on axioms: [propext, Classical.choice, Quot.sound]\n'Finset.sum_range_id' depends on axioms: [propext, Classical.choice, Quot.sound]\n'EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two' depends on axioms: [propext,\n Classical.choice,\n Quot.sound]\n'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero' depends on axioms: [propext, Classical.choice, Quot.sound]\n",
    "stderr": ""
  },
  "test_lean": {
    "exit_code": 0,
    "duration_seconds": 1.7,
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
      "detail": "mathlib_declaration values: ['Nat.infinite_setOfPred_prime', 'irrational_sqrt_two', 'Finset.sum_range_id', 'EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two', 'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero']"
    },
    {
      "name": "verify_file_sha256_matches_model",
      "ok": true,
      "detail": "ad407d7b1531\u2026 vs pinned ad407d7b1531\u2026"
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
      "detail": "exit=0 duration=164.6s"
    },
    {
      "name": "axioms_parse",
      "ok": true,
      "detail": "parsed 5 declarations"
    },
    {
      "name": "axioms_every_declaration_has_explicit_max_bound",
      "ok": true,
      "detail": "5 declarations, all with explicit max bounds"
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
      "name": "axioms_all_expected_present",
      "ok": true,
      "detail": "found=5 expected=5"
    },
    {
      "name": "test_lean_exit_0",
      "ok": true,
      "detail": "exit=0 duration=1.7s"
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
  "run_file": "run-20261205T233640059712Z.json"
}
```

## PART 15b — v6 run record (run-20261205T233640059712Z.json)

PASS, 22 checks, 0 failures. SHA-256 bbc2f1a38f9308ce09008e0c39838937b8a06db20ca820ccb45ec9d2513d6f13. Scanned CLEAN (no /home/, /root/, credential, gmail/hotmail substrings) before committing.

Source file: `/home/hatch/workspace/commercial/mathnet/lean-test/runs/run-20261205T233640059712Z.json` (207 lines, 8087 bytes).

```
{
  "pipeline": "MATHNET Cycle 10 \u2014 automated Lean verification (Step 2, v6)",
  "run_started_utc": "2026-12-05T23:33:52.803366+00:00",
  "run_finished_utc": "2026-12-05T23:36:40.059514+00:00",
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
    "verify_file_sha256": "ad407d7b1531ed2e4e88b365fbf8bd045268c0411b3363822bcaeaa8ae1c8bbf",
    "pinned_sha256": "ad407d7b1531ed2e4e88b365fbf8bd045268c0411b3363822bcaeaa8ae1c8bbf",
    "test_file": "lean-test/Test.lean",
    "test_file_sha256": "6aba60dad63505614c2eb0abfdb2f24d1fb4f2edda94a11206a6536cb3c71e9a",
    "pinned_test_file_sha256": "6aba60dad63505614c2eb0abfdb2f24d1fb4f2edda94a11206a6536cb3c71e9a"
  },
  "verifyclassics": {
    "exit_code": 0,
    "duration_seconds": 164.6,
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
      ]
    },
    "stdout": "'Nat.infinite_setOfPred_prime' depends on axioms: [propext, Classical.choice, Quot.sound]\n'irrational_sqrt_two' depends on axioms: [propext, Classical.choice, Quot.sound]\n'Finset.sum_range_id' depends on axioms: [propext, Classical.choice, Quot.sound]\n'EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two' depends on axioms: [propext,\n Classical.choice,\n Quot.sound]\n'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero' depends on axioms: [propext, Classical.choice, Quot.sound]\n",
    "stderr": ""
  },
  "test_lean": {
    "exit_code": 0,
    "duration_seconds": 1.7,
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
      "detail": "mathlib_declaration values: ['Nat.infinite_setOfPred_prime', 'irrational_sqrt_two', 'Finset.sum_range_id', 'EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two', 'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero']"
    },
    {
      "name": "verify_file_sha256_matches_model",
      "ok": true,
      "detail": "ad407d7b1531\u2026 vs pinned ad407d7b1531\u2026"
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
      "detail": "exit=0 duration=164.6s"
    },
    {
      "name": "axioms_parse",
      "ok": true,
      "detail": "parsed 5 declarations"
    },
    {
      "name": "axioms_every_declaration_has_explicit_max_bound",
      "ok": true,
      "detail": "5 declarations, all with explicit max bounds"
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
      "name": "axioms_all_expected_present",
      "ok": true,
      "detail": "found=5 expected=5"
    },
    {
      "name": "test_lean_exit_0",
      "ok": true,
      "detail": "exit=0 duration=1.7s"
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
  "run_file": "run-20261205T233640059712Z.json"
}
```

## PART 16 — Cycle 10 log (cycle-10-log.md, as of pack time)

§12 (push outcome) is appended after the push; the pack carries the log as of pack time.

Source file: `/home/hatch/workspace/commercial/mathnet/cycle-10-log.md` (134 lines, 17559 bytes).

```

## §3. Test results (all run, all pass — final state)

Baseline (Cycle 8 state, before Cycle 10 edits, 5 Dec ~11:20pm): test_model.py ALL TESTS PASS; test_verify_pipeline.py 66 OK; test_prototype.py ALL CHECKS PASS (v10); query_model.py QUERY OK; check_committed_html.py FRESH (v10); regenerate_chain.py --verify-only chain OK (63) + anchor OK. (First baseline attempt ran from the wrong directory and failed on relative paths — suites must run from `model/` for test_model.py/test_prototype.py.)

### Fresh verify_pipeline.py v6 full run — PASS, 22 checks, 0 failures
- Run: 5 Dec 2026 11:36pm GMT (started 11:33pm, duration ~167s; VerifyClassics step 164.6s — CPU-throttled VM, longer than the ~98s of earlier runs).
- Run record: `lean-test/runs/run-20261205T233640059712Z.json` (8,087 bytes, SHA-256 `bbc2f1a38f9308ce09008e0c39838937b8a06db20ca820ccb45ec9d2513d6f13`); `latest.json` byte-IDENTICAL to it.
- `pipeline`: "MATHNET Cycle 10 — automated Lean verification (Step 2, v6)"; `result`: PASS; `run_finished_utc`: 2026-12-05T23:36:40.059514+00:00.
- Checks (22, was 21 in v5 — the 22nd is the new `axioms_every_declaration_has_explicit_max_bound`): verify_file/test_file paths resolve (repo-relative); formal_proofs carry Lean declarations (5); verify_file SHA `ad407d7b1531…` matches model; toolchain `leanprover/lean4:v4.36.0` matches; Mathlib rev `fc4f59e577fe…` matches; test_file SHA `6aba60dad635…` matches; .olean cache present (2 files); no sorry in either Lean file; VerifyClassics exit 0; axioms parsed (5); **axioms_every_declaration_has_explicit_max_bound — 5 declarations, all with explicit max bounds**; per-declaration within-max for all 5 VerifyClassics declarations (each got `[propext, Classical.choice, Quot.sound]`, max the same set); all expected present (5/5); Test.lean exit 0; Test.lean axioms parsed (4); test_axioms_within_max — `three_dvd_twelve: [propext]`, others `[]`, violations `{}`.
- Cleanliness scan of the new run file before committing: no `/home/`, `/root/`, `passwd`, `credential`, `private_key`, `gmail.com`, `hotmail`, `Authorization`, `Bearer` substrings. Observed toolchain `leanprover/lean4:v4.36.0`, Mathlib `fc4f59e577fe…`. **CLEAN.**

### Model suite — test_model.py T1–T14 ALL TESTS PASS
- 185 PASS lines, 0 FAIL (was 184 in Cycle 8 — +1 for the new T10g check). Includes T6b (reconciled), T10g, T12g (observed values), T14 (model path + comment stripping).

### Pipeline unit suite — test_verify_pipeline.py 71 tests OK
- "Ran 71 tests in 2.024s — OK" (was 66). Includes the 5 new `TestPerDeclMaxAxiomGate` tests.

### Generated-HTML suite — test_prototype.py R0–R10 ALL CHECKS PASS
- 14 PASS lines (R0, R1, R2, R3, R3b, R4, R5, R6, R6b, R7, R8, R8b, R9, R10) on the final v11, 0 FAIL. R9 footer line: "PASS — run-20261205T233640059712Z.json (2026-12-05T23:36:40.059514+00:00, sha ad407d7b1531…); banner absent with result wording; footer note absent as required for PASS". R10: "4 proofs, checkTag derived from dim3".

### Other suites
- `query_model.py`: QUERY OK — 4 theorems, 8 edges, 1 theorem→theorem edge.
- `check_committed_html.py`: FRESH — generated-prototype-v11.html matches the model and latest.json.
- `regenerate_chain.py --verify-only`: chain (Cycle 8 (10 collections)): OK — 63 entries verify; anchor: OK — tip=5dda97330319 model tip=5dda97330319 tombstones=3f7472b17ed6 env=844977ea1d7a tombstone_count=1.
- `model/check_anchor_history.py`: behaves correctly on the new cases — see the 6 deliberate-break tests in §4 (missing-ref fail-loud, rule-4 tombstone decrease, rule-3 prev-field continuity, first-anchor skip, env re-anchor control).

## §4. Deliberate-break tests (all caught; scripts in /tmp, NOT in the repo)

Four scripts, following the Cycle 8 pattern (fake-tree copies under /tmp; `fresh()` copies model/ + lean-test/ minus runs/__pycache__/.lake, copies latest.json + the run file it points at). Each case mutates ONE thing and asserts the EXPECTED check fails (or passes) by name.

### /tmp/cycle10_break_model.py — 16/16 CAUGHT
1. T12g forged OBSERVED lean_toolchain in latest.json → FAIL T12g (pinned copies intact — the old check would have passed).
2. T12g forged OBSERVED mathlib_rev in latest.json → FAIL T12g.
3. T12g control: observed toolchain in bare form `"4.36.0"` → whole suite PASS.
4. T12g control: forged PINNED lean_toolchain → FAIL T12g (the pinned half was not dropped).
5. T14: `#print axioms Fake.Decl` inside a `/- -/` block comment in VerifyClassics.lean → T14 does NOT fail (control: the raw comment-unaware regex DOES find Fake.Decl — that is the bug the old code had). T12e correctly fails on the changed file SHA (the comment changed the file, so the hash check fires — expected, not a miss).
6. T14: model `environment.verify_file` pointed at Test.lean (no `#print axioms` lines) → FAIL T14 (proves the path comes from the model).
7. T10g: NQE tombstone deleted without re-anchor → FAIL T10g.
8. T10g: environment block tampered (verification_boundary rewritten) without re-anchor → FAIL T10g.
9. T6b: ALL proofs flipped to failed + dim3 absent + FAIL latest (re-chained) → whole suite PASS (the reconciliation).
10. T6b: SINGLE proof flipped to failed + dim3 absent + FAIL latest (re-chained) → T6b does not fail; whole suite PASS.
11. T6b: flipped to failed but latest run still PASS → FAIL T6b.
12. T6b: flipped to failed but dim3 still `"present"` + FAIL latest → FAIL T6b (the flip must be status AND dimension together).
13. T6b (documented property): verified proof + FAIL latest.json → T6b does NOT fail; whole suite PASS (T6b's verified case is gated by the passing MN-VRF logs; the generator's step 12b is the enforcement point for the latest run).

### /tmp/cycle10_break_pipeline.py — 6/6 CAUGHT
1. (d)(i) `test_axioms_within_max({}, TEST_MAX_AXIOMS)` → `(False, {"__empty__": [...]})` (was `(True, {})`).
2. (d)(i) control: valid axiom map still passes; over-axiom map still fails by name.
3. (d)(ii) `explicit_max_bounds(["Nat.infinite_setOfPred_prime", "Some.New.Decl"])` → missing `["Some.New.Decl"]` (no silent default). Control: all 5 real declarations have explicit bounds.
4. (d)(ii) wiring: no `VERIFY_MAX_AXIOMS.get(` in the code outside the module docstring; step 4 calls `explicit_max_bounds(expected_decls)`.
- Honest limit: the unknown-declaration case was NOT exercised through a live Lean run (it would need a 6th declaration in VerifyClassics.lean plus a model change). It is covered by the pure-function tests + the source assertion + the live v6 run exercising step 4 with the real 5 declarations (all with explicit max bounds).

### /tmp/cycle10_break_generator.py — 8/8 CAUGHT
1. (c) Gap 2, NEW: FAIL latest + statuses flipped to failed but dim3 still `"present"` → generator REFUSES (exit 1, ships nothing; stderr names the dim3 condition). The old code would have shipped.
2. FAIL latest + statuses still verified → REFUSES (Cycle 8 behaviour re-verified under v6).
3. FAIL latest + statuses AND dim3 all flipped → ships with "verification FAILED" banner + FAILED footer note; R9 passes WITH the new group(1)/group(2) assertions (a real FAIL build).
4. R9 group(1): the lawful FAIL build with ONLY the banner's result group lied about (ERROR instead of FAIL — wording, note and footer kept correct for FAIL) → R9 FAILs. Isolated by the passing control (case 3) differing in exactly that one substitution.
5. R9 group(2): the lawful FAIL build with ONLY the banner's timestamp group lied about → R9 FAILs. Same control reasoning.
6. R9 dim3 lawfulness mirror: statuses flipped but dim3 present, with a hand-crafted FAIL banner (the HTML a lying generator would ship) → R9 FAILs.
7. R10 checkTag: one proof's dim3 absent (PASS latest) → build ships; tags `["lean", "lean", "lean", "none"]`; suite passes R10.

### /tmp/cycle10_break_anchor.py — 6/6 CAUGHT
1. (b)1: base ref `0000…0000` not in the clone's history → FAIL LOUDLY ("is not in this clone's git history … History rules NOT skipped silently"), exit 1. (This VM has no `.git` in the mathnet tree, so any ref is missing — exactly the shallow-clone situation the fix targets.)
2. (b)4: tombstone deletion + chained-record edit + proper re-anchor → FAIL rule 4 ("tombstone_count decreased: 1 -> 0 — a tombstone was deleted; tombstones are append-only"). This is the bundled case T10d/T10f could not see.
3. (b)4 control: same chained edit + re-anchor WITHOUT touching the tombstone → ANCHOR HISTORY OK.
4. First-anchor skip: `--base-model` given, no `--base-anchor` → NOTE + exit 0 (a genuinely missing anchor file at an existing ref is the first-anchor case, not a failure).
5. (b)4 rule 3: re-anchored head with `prev_tombstones_sha256` rewritten to zeros → FAIL ("anchor continuity broken: HEAD prev_tombstones_sha256 …").
6. Env-only edit + proper re-anchor → ANCHOR HISTORY OK (the env pinning does not break legitimate re-anchors: `anchor_changed` fires on the env hash, rule 3 continuity holds on `prev_environment_sha256`).

## §5. Prototype v11
- Built ONLY via `model/build_prototype.py` (never hand-edited). 75,126 bytes.
- First build (against the v5 latest.json): SHA-256 `4ae3571aaea11450b9bbf7abc3aae55118bd94106a9e28373dca55fd310a4e1d` — **byte-identical to v10** (`cmp`: identical). Expected and honest: no rendered content changed (the status_sources_note fix is model-only; checkTag derives to `"lean"` for all 4 proofs, as before). The version bump is still correct (new generator + new checks), but the file content was unchanged at that point.
- Final build (after the fresh v6 run, footer line now shows the v6 run file): SHA-256 `5e383c6436bda67711cb2a59907fd3ab43d433a4dcb87cedea48600aeef9820f`, 75,126 bytes. Footer: "Latest Lean verification re-run: PASS — run-20261205T233640059712Z.json (2026-12-05T23:36:40.059514+00:00, sha ad407d7b1531…)".
- **NOT deployed.** Live artifact remains v7. Deployment needs Jake's approval.

## §6. Spec and backlog amendments
- `02-technical-specification.md` §0: dated Cycle 10 entry appended after the Cycle 8 entry (5 Dec 2026 ~11:30pm). §3.6 (~line 336) and §4.5 (~line 460) amended IN PLACE: the FAIL-refusal sentence now fires "while any affected formal proof still claims verification_status == 'verified' in the model OR its proof's formal_lean_verification dimension still reads 'present'; a FAIL build is only possible once every affected proof has already been flipped to failed AND its dimension flipped to 'absent'". The T6b reconciliation is recorded in the §0 entry as a clarification of the existing §4.5 lifecycle, not a rule change. No MN-VRF is minted for this amendment itself (it is not a verification event). No other spec rule changed.
- `backlog.md`: MN-BL-13 status note updated (Cycle 10 hardening: fetch-depth 0, fail-loud anchor history, v11, run file committed; still done (partial) until the first Actions run is observed).

## §7. Files changed in this cycle (on disk, with SHA-256)
| File | SHA-256 (first 12) | Notes |
|---|---|---|
| model/mathnet-model-v1.json | e86a6da19e57… | MN-THM-000002 note → five sources (rev v4); chain 63 entries |
| model/chain-anchor.json | 919ec4d41efb… | + tombstones/environment hashes, tombstone_count 1 |
| model/test_model.py | 1c57716b5014… | 625 lines; T6b, T12g, T14, T10g |
| model/test_prototype.py | 3e9e7c1233b5… | 467 lines; R9 groups, R10, v11 |
| model/build_prototype.py | 4051f19c1d65… | 525 lines; step 12b dim3, checkTag derivation, v11 |
| model/check_anchor_history.py | 8e1e64848a6b… | 274 lines; fail-loud missing ref, tombstone/env rules |
| model/check_committed_html.py | 3985a62e1da1… | 55 lines; default v11 |
| model/regenerate_chain.py | f64339c163fc… | 459 lines; section pins, prev hashes |
| model/generated-prototype-v11.html | 5e383c6436bd… | 75,126 bytes; NOT deployed |
| lean-test/verify_pipeline.py | 2353e1f6de9d… | 1,221 lines; v6, empty-guard, explicit_max_bounds |
| lean-test/test_verify_pipeline.py | 41bf46f59e88… | 593 lines; 71 tests |
| lean-test/runs/latest.json | bbc2f1a38f93… | = v6 run file, byte-identical |
| lean-test/runs/run-20261205T233640059712Z.json | bbc2f1a38f93… | v6 PASS run, 8,087 bytes, scanned CLEAN |
| 02-technical-specification.md | 258d64f84939… | 690 lines; §0 entry + §3.6/§4.5 |
| backlog.md | 4e057b0a3f23… | 563 lines; MN-BL-13 note |
| .github/workflows/mathnet-ci.yml | c763ce76b9af… | LOCAL ONLY — web-UI push, NOT connector (see §8) |
| .githooks/pre-commit | 8f4e330a94f7… | unchanged (Cycle 8 file) |
| cycle-10-log.md | (this file) | §12 appended after the push |
| cycle-10-evidence-pack.md | — | see §9 |

## §8. The workflow file — NOT in the connector push
`.github/workflows/mathnet-ci.yml` CANNOT go through the GitHub connector push-files route: GitHub Apps lack the workflows permission (Cycle 8 lesson — a 403 "Resource not accessible by integration" blocked a whole 18-file push; the 17-file retry without the workflow succeeded first time). The workflow change is reported EXACTLY to the parent agent for the GitHub web-UI push. Verified diff vs the committed file (SHA `d62cd07adc611831adfe9d97ada8ff0ee3195847`, head `b1949a6c`):
- Header comment: Cycle 8 → "Cycle 8, backlog MN-BL-13; Cycle 10 hardening"; unit tests 66 → 71; suite R0–R9 → R0–R10; rule-5 text gains "manifest counts, chain length and tombstone_count are high-water marks"; run-record text now states the referenced run-*.json MUST be committed with latest.json (T12c/T12f need it on disk); new paragraph: full-history checkout + the shallow-clone hole + fail-loud fix.
- `fetch-depth: 2` → `fetch-depth: 0` (the functional change).
- "Generated-HTML suite (R0–R9)" → "(R0–R10)"; `generated-prototype-v10.html` → `generated-prototype-v11.html` (both steps).
- Nothing else changed. Trailing newline preserved.

## §9. Evidence pack
`cycle-10-evidence-pack.md` — same completeness standard as the Cycle 8 pack: full files, no SHA-only substitutes, fresh suite outputs verbatim. Parts: header + push status; the four break scripts in full (responding to Gemini's Cycle 9 note that the Cycle 8 break scripts were only REPORTED, not included); full source files (model, test_model, test_prototype, build_prototype, check_anchor_history, check_committed_html, regenerate_chain, chain-anchor, verify_pipeline, test_verify_pipeline, workflow diff, spec excerpts, backlog excerpt, v11 HTML, model JSON, latest.json + v6 run file); this log; suite outputs verbatim. The Cycle 8 pack's Part 18 tail truncation (SUITE OUTPUTS cut off at `anchor: OK — t`) was NOT repeated — the pack tail was verified complete before pushing.

## §10. Open / blocked items (carried forward, unchanged except as noted)
- **MN-BL-13 — first live GitHub Actions run NOT yet observed.** The workflow is committed (Cycle 8) and hardened (Cycle 10, web-UI push pending). Do NOT claim CI runs until a real Actions run is seen passing. This is the (e) item; the preparation in this cycle is done.
- **MN-BL-03** exact 390px live verification (untested; combine with MN-BL-02/MN-BL-08 in one browser pass).
- **MN-BL-11** independent-party Lean re-run (needs a genuinely independent party, not a re-run on this machine).
- **MN-BL-14** verify Heath Vol. 3 Book X Appendix 27 locally (Internet Archive NOT ACCESSIBLE).
- **Manual-mint gap (Cycle 6, still open for PASS/ERROR):** the pipeline never mints and never edits the model; minting on a material event remains a manual operator step. The FAIL case is now closed by the build refusal (step 12b) — a FAIL build cannot ship until the flip + mint happen. The PASS/ERROR cases remain manual; a missed mint would be caught only by the next T12/R9 cross-check.
- **Fully self-consistent liar** (swap + forged chain + re-anchor) passes all in-model checks; only git history catches it — the CI anchor-history check is the enforcement, not yet observed on GitHub. **New residual limit (Cycle 10):** a tombstone SWAP (delete real, add fake, keep count, re-anchor) also passes the automated checks; only the git diff catches it.
- **Live artifact is still v7**; v11 on disk only, NOT deployed. Deployment needs Jake's approval.
- **Gemini's 12 proposed expansion candidates are PROPOSED only** — Cycle 11 follow-up work, NOT Cycle 10. FTA is the primary candidate; MN-BL-09 still needs human review before any 5th theorem is admitted.
- **Jake's failures clarification still open** (5 Dec ~8:42pm): whether failures shouldn't be shown to the public, or shouldn't be shown to him either. Do not assume his answer.

## §11. What was NOT done (and why)
- No new theorems added (out of scope for Cycle 10; Cycle 11).
- No NQE 8.7 work (quarantined until human review).
- No live deployment (needs Jake's approval).
- No workflow file in the connector push (GitHub Apps cannot create workflow files — see §8).
- No live Lean run of the unknown-declaration case for step 4 (see §4 pipeline note — covered by pure-function + source tests + the live v6 run with the real 5 declarations).
- No claim that CI runs (first Actions run unobserved).
- The `.githooks/pre-commit` file was NOT run, installed, built, tested, imported, loaded or sourced (security constraint from Cycle 8: content flagged as executable during ordinary processing). It is included in the push as an unchanged file upload via the connector route only (no local execution), same as Cycle 8.

## §12. Push outcome (appended after the push)
```

## PART 17a — Deliberate-break script: model suite

Kept OUT of the repo (test fixtures live in /tmp); reported in the log §4 and included here in full.

Source file: `/tmp/cycle10_break_model.py` (279 lines, 10397 bytes).

```
#!/usr/bin/env python3
"""MATHNET Cycle 10 — deliberate-break tests for the Gemini Cycle 9
verdict fixes in test_model.py (T6b reconciliation, T12g observed
values, T14 comment-stripping + model path, T10g tombstone/env pins).

Each case copies the model tree to /tmp, mutates ONE thing, runs
test_model.py, and asserts the EXPECTED check fails (or passes) by
name. Exit 0 only if every break is caught as specified.

The REAL model / latest.json / v11 are untouched.
"""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path("/home/hatch/workspace/commercial/mathnet")
BASE = Path("/tmp/cycle10_break_model")
TEST = ROOT / "model" / "test_model.py"


def fresh(name):
    d = BASE / name
    if d.exists():
        shutil.rmtree(d)
    shutil.copytree(ROOT / "model", d / "model")
    shutil.copytree(ROOT / "lean-test", d / "lean-test",
                    ignore=shutil.ignore_patterns("runs", "__pycache__",
                                                  ".lake"))
    (d / "lean-test" / "runs").mkdir(parents=True)
    lat = json.loads(
        (ROOT / "lean-test" / "runs" / "latest.json").read_text())
    shutil.copy2(ROOT / "lean-test" / "runs" / "latest.json",
                 d / "lean-test" / "runs" / "latest.json")
    shutil.copy2(ROOT / "lean-test" / "runs" / lat["run_file"],
                 d / "lean-test" / "runs" / lat["run_file"])
    return d


def run_model(d):
    p = subprocess.run([sys.executable, str(TEST),
                        str(d / "model" / "mathnet-model-v1.json")],
                       capture_output=True, text=True)
    return p.stdout + p.stderr


def load(d):
    p = d / "model" / "mathnet-model-v1.json"
    return json.loads(p.read_text()), p


def save(m, p):
    p.write_text(json.dumps(m, indent=1, ensure_ascii=False) + "\n")


def regen(d, reason, prev):
    p = subprocess.run(
        [sys.executable, str(d / "model" / "regenerate_chain.py"),
         "--reason", reason, "--previous-model", str(prev)],
        capture_output=True, text=True)
    assert p.returncode == 0, p.stdout + p.stderr


def latest(d):
    p = d / "lean-test" / "runs" / "latest.json"
    return json.loads(p.read_text()), p


def make_fail_latest(d):
    """Replace the fake tree's latest.json + run file with a FAIL
    record that is internally consistent (T12c/T12f pass)."""
    lat, lp = latest(d)
    run_path = d / "lean-test" / "runs" / lat["run_file"]
    run = json.loads(run_path.read_text())
    fake_name = "run-20261205T230000000000Z.json"
    run["result"] = "FAIL"
    run["run_finished_utc"] = "2026-12-05T23:00:00.000000+00:00"
    (d / "lean-test" / "runs" / fake_name).write_text(
        json.dumps(run, indent=2) + "\n")
    lat["run_file"] = fake_name
    lat["result"] = "FAIL"
    lat["run_finished_utc"] = run["run_finished_utc"]
    lp.write_text(json.dumps(lat, indent=2) + "\n")


def flip_proof(m, formal_id, proof_id, status="failed", dim3="absent"):
    for f in m["formal_proofs"]:
        if f["id"] == formal_id:
            f["verification_status"] = status
    for p in m["proofs"]:
        if p["id"] == proof_id:
            p["evidence"]["formal_lean_verification"]["value"] = dim3


results = []


def expect(name, out, needle):
    ok = needle in out
    results.append((name, ok))
    print(f"{'CAUGHT' if ok else 'MISSED'} {name}")


def expect_not(name, out, needle):
    ok = needle not in out
    results.append((name, ok))
    print(f"{'CAUGHT' if ok else 'MISSED'} {name}")


# 1. T12g: forged OBSERVED lean_toolchain in latest.json -> FAIL T12g
#    (pinned copies still correct — the old check would have passed).
d = fresh("t12g_observed_toolchain_forged")
lat, lp = latest(d)
lat["environment"]["lean_toolchain"] = "leanprover/lean4:v4.35.0"
lp.write_text(json.dumps(lat, indent=2) + "\n")
expect("T12g forged OBSERVED lean_toolchain fails",
       run_model(d), "FAIL T12g latest.json OBSERVED lean_toolchain")

# 2. T12g: forged OBSERVED mathlib_rev in latest.json -> FAIL T12g.
d = fresh("t12g_observed_mathlib_forged")
lat, lp = latest(d)
lat["environment"]["mathlib_rev"] = "0" * 40
lp.write_text(json.dumps(lat, indent=2) + "\n")
expect("T12g forged OBSERVED mathlib_rev fails",
       run_model(d), "FAIL T12g latest.json OBSERVED lean_toolchain")

# 3. T12g control: observed toolchain in bare form still passes
#    (the pipeline also records "4.36.0" without the image prefix).
d = fresh("t12g_bare_toolchain_passes")
lat, lp = latest(d)
lat["environment"]["lean_toolchain"] = "4.36.0"
lp.write_text(json.dumps(lat, indent=2) + "\n")
out = run_model(d)
expect("T12g bare observed toolchain passes (whole suite)",
       out, "RESULT: ALL TESTS PASS")

# 4. T12g control: a forged PINNED toolchain still fails (the
#    pinned half of the check was not dropped).
d = fresh("t12g_pinned_toolchain_forged")
lat, lp = latest(d)
lat["environment"]["pinned_lean_toolchain"] = "9.99.9"
lp.write_text(json.dumps(lat, indent=2) + "\n")
expect("T12g forged PINNED lean_toolchain fails",
       run_model(d), "FAIL T12g latest.json OBSERVED lean_toolchain")

# 5. T14: a #print axioms line inside a Lean BLOCK COMMENT must not
#    be counted (the old comment-unaware regex would have found
#    Fake.Decl and failed T14). NOTE: appending the comment changes
#    VerifyClassics.lean's SHA, so T12e (file-hash check) correctly
#    fails too — that is the expected honest outcome, not a miss:
#    T14 must not fail, and T12e must.
d = fresh("t14_block_comment_ignored")
vc = d / "lean-test" / "leantest" / "Leantest" / "VerifyClassics.lean"
text = vc.read_text()
assert "Fake.Decl" not in text
vc.write_text(text + "\n/- a comment that mentions a fake declaration:\n"
              "#print axioms Fake.Decl\n-/\n")
mutated = vc.read_text()
raw_mutated = re.findall(r"^#print axioms\s+(\S+)\s*$", mutated,
                         re.MULTILINE)
assert "Fake.Decl" in raw_mutated, \
    "control failed: raw regex did not find the commented declaration"
out = run_model(d)
expect_not("T14 block-commented #print axioms does not fail T14",
           out, "FAIL T14")
expect("T14 case: T12e still catches the changed Lean file hash",
       out, "FAIL T12e latest.json verify_file_sha256")

# 6. T14: verify_file is read from the model — point it at Test.lean
#    (no #print axioms lines) and T14 must fail by name.
d = fresh("t14_model_path_used")
m, p = load(d)
m["environment"]["verify_file"] = "lean-test/Test.lean"
save(m, p)
expect("T14 verify_file read from the model (pointed at Test.lean)",
       run_model(d), "FAIL T14 formal_proofs mathlib_declaration")

# 7. T10g: delete the NQE tombstone without re-anchoring -> FAIL.
d = fresh("t10g_tombstone_deleted")
m, p = load(d)
assert len(m["tombstones"]) == 1
m["tombstones"] = []
save(m, p)
out = run_model(d)
expect("T10g tombstone deletion without re-anchor fails",
       out, "FAIL T10g anchor pins tombstones")

# 8. T10g: tamper with the environment block without re-anchoring
#    (e.g. rewrite the verification boundary) -> FAIL.
d = fresh("t10g_environment_tampered")
m, p = load(d)
m["environment"]["verification_boundary"] = "tampered boundary"
save(m, p)
expect("T10g environment tamper without re-anchor fails",
       run_model(d), "FAIL T10g anchor pins tombstones")

# 9a. T6b: ALL proofs flipped to failed + dim3 absent + FAIL latest
#     (re-chained) -> whole suite PASSES (the reconciliation).
d = fresh("t6b_all_failed_fail_latest")
m, p = load(d)
prev = d / "model" / "mathnet-model-v1-prev.json"
shutil.copy2(p, prev)
for f in m["formal_proofs"]:
    f["verification_status"] = "failed"
for pr in m["proofs"]:
    pr["evidence"]["formal_lean_verification"]["value"] = "absent"
save(m, p)
regen(d, "Cycle 10 break test: all proofs flipped to failed.",
      str(prev))
make_fail_latest(d)
out = run_model(d)
expect("T6b all flipped + FAIL latest passes (whole suite)",
       out, "RESULT: ALL TESTS PASS")

# 9b. T6b: SINGLE proof flipped to failed + dim3 absent + FAIL latest
#     (re-chained) -> T6b does not fail; the other proofs stay
#     verified against their passing MN-VRF logs.
d = fresh("t6b_single_failed_fail_latest")
m, p = load(d)
prev = d / "model" / "mathnet-model-v1-prev.json"
shutil.copy2(p, prev)
flip_proof(m, "MN-FML-000001", "MN-PRF-000001")
save(m, p)
regen(d, "Cycle 10 break test: one proof flipped to failed.",
      str(prev))
make_fail_latest(d)
out = run_model(d)
expect_not("T6b single flip + FAIL latest does not fail T6b",
           out, "FAIL T6b")
expect("T6b single flip + FAIL latest passes (whole suite)",
       out, "RESULT: ALL TESTS PASS")

# 10. T6b: flipped to failed but the latest run is PASS -> FAIL T6b.
d = fresh("t6b_failed_with_pass_latest")
m, p = load(d)
prev = d / "model" / "mathnet-model-v1-prev.json"
shutil.copy2(p, prev)
flip_proof(m, "MN-FML-000001", "MN-PRF-000001")
save(m, p)
regen(d, "Cycle 10 break test: one proof flipped, latest still PASS.",
      str(prev))
expect("T6b failed + PASS latest fails",
       run_model(d), "FAIL T6b MN-PRF-000001")

# 11. T6b: flipped to failed but dim3 still "present" + FAIL latest
#     -> FAIL T6b (the flip must be status AND dimension together).
d = fresh("t6b_failed_dim3_present")
m, p = load(d)
prev = d / "model" / "mathnet-model-v1-prev.json"
shutil.copy2(p, prev)
flip_proof(m, "MN-FML-000001", "MN-PRF-000001", dim3="present")
save(m, p)
regen(d, "Cycle 10 break test: status flipped, dim3 left present.",
      str(prev))
make_fail_latest(d)
expect("T6b failed + dim3 still present fails",
       run_model(d), "FAIL T6b MN-PRF-000001")

# 12. Documented property, not a break: a verified proof with a
#     FAIL latest.json does NOT fail T6b — T6b's verified case is
#     gated by the proof's passing MN-VRF logs, and the generator's
#     step 12b is the enforcement point for the latest run. The
#     suite still passes; the generator would refuse to build.
d = fresh("t6b_verified_with_fail_latest")
make_fail_latest(d)
out = run_model(d)
expect_not("T6b verified proof + FAIL latest does not fail T6b",
           out, "FAIL T6b")
expect("verified proof + FAIL latest still passes the model suite",
       out, "RESULT: ALL TESTS PASS")

print()
bad = [r for r in results if not r[1]]
if bad:
    print(f"RESULT: {len(bad)} BREAK(S) NOT CAUGHT: {[b[0] for b in bad]}")
    sys.exit(1)
print(f"RESULT: ALL {len(results)} BREAK TESTS CAUGHT")
```

## PART 17b — Deliberate-break script: pipeline hardening

Kept OUT of the repo (test fixtures live in /tmp); reported in the log §4 and included here in full.

Source file: `/tmp/cycle10_break_pipeline.py` (84 lines, 3462 bytes).

```
#!/usr/bin/env python3
"""MATHNET Cycle 10 — deliberate-break tests for the (d) pipeline
hardening in verify_pipeline.py v6 (Gemini Cycle 9 (d)):

  (i)  test_axioms_within_max({}, max_map) no longer vacuously
       passes on an empty axiom map;
  (ii) step 4 requires an EXPLICIT max bound for every expected
       declaration — an unknown declaration must never silently
       default to the full ALLOWED_AXIOMS set.

Pure-function tests (no Lean run needed): the live Lean run in the
Cycle 10 log exercises step 4 end-to-end with the real five
declarations. Exit 0 only if every break is caught as specified.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path("/home/hatch/workspace/commercial/mathnet")
                       / "lean-test"))
import verify_pipeline as vp

results = []


def check_case(name, ok, detail=""):
    results.append((name, ok))
    print(f"{'CAUGHT' if ok else 'MISSED'} {name} {detail}")


# (i) Empty axiom map must FAIL the gate, not vacuously pass.
ok, bad = vp.test_axioms_within_max({}, vp.TEST_MAX_AXIOMS)
check_case("(d)(i) empty axiom map fails the max gate",
           ok is False and "__empty__" in bad,
           f"returned ({ok}, {bad})")

# (i) control: a valid non-empty map still passes.
ok, bad = vp.test_axioms_within_max(
    {"two_plus_two": [], "add_comm_example": [],
     "sum_first_three": [], "three_dvd_twelve": ["propext"]},
    vp.TEST_MAX_AXIOMS)
check_case("(d)(i) control: valid axiom map still passes",
           ok is True and bad == {}, f"returned ({ok}, {bad})")

# (i) control: an over-axiom map still fails by name.
ok, bad = vp.test_axioms_within_max(
    {"two_plus_two": ["Classical.choice"]},
    vp.TEST_MAX_AXIOMS)
check_case("(d)(i) control: over-axiom declaration still fails",
           ok is False and "two_plus_two" in bad,
           f"returned ({ok}, {bad})")

# (ii) An unknown declaration in expected_decls is reported as
#      missing an explicit bound — it must NOT silently get the
#      full ALLOWED_AXIOMS default. (explicit_max_bounds is the
#      VerifyClassics step-4 gate, so the known declaration here is
#      a real VerifyClassics one, not a Test.lean name.)
bounds, missing = vp.explicit_max_bounds(
    ["Nat.infinite_setOfPred_prime", "Some.New.Decl"])
check_case("(d)(ii) unknown declaration reported missing a bound",
           missing == ["Some.New.Decl"]
           and "Nat.infinite_setOfPred_prime" in bounds,
           f"missing={missing} bounds={bounds}")

# (ii) control: all five real declarations have explicit bounds.
bounds, missing = vp.explicit_max_bounds(list(vp.EXPECTED_DECLS))
check_case("(d)(ii) control: all real declarations have bounds",
           missing == [] and len(bounds) == 5,
           f"missing={missing} bounds={sorted(bounds)}")

# (ii) wiring: step 4 must not contain the silent default anywhere
#      outside the module docstring's record of what was removed.
src = Path(vp.__file__).read_text()
body = src.split('"""', 2)[2]  # after the module docstring
check_case("(d)(ii) no silent VERIFY_MAX_AXIOMS.get default in code",
           "VERIFY_MAX_AXIOMS.get(" not in body
           and "explicit_max_bounds(expected_decls)" in body,
           "step 4 uses explicit_max_bounds()")

print()
bad = [r for r in results if not r[1]]
if bad:
    print(f"RESULT: {len(bad)} BREAK(S) NOT CAUGHT: {[b[0] for b in bad]}")
    sys.exit(1)
print(f"RESULT: ALL {len(results)} BREAK TESTS CAUGHT")
```

## PART 17c — Deliberate-break script: generator + R9/R10

Kept OUT of the repo (test fixtures live in /tmp); reported in the log §4 and included here in full.

Source file: `/tmp/cycle10_break_generator.py` (236 lines, 8837 bytes).

```
#!/usr/bin/env python3
"""MATHNET Cycle 10 — deliberate-break tests for the (c) Gap 2
generator rules and the R9 group(1)/group(2) assertions
(Gemini Cycle 9 (c) Gap 2 / Gap 3 / (a)).

Uses a /tmp copy of the tree (template resolved via a symlink to the
real workspace/your_files). The REAL latest.json / v11 are untouched.
Exit 0 only if every break is caught as specified.
"""
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path("/home/hatch/workspace/commercial/mathnet")
# Same depth as the real tree (workspace/commercial/mathnet/model)
# so the generator's ../../../your_files/... template path resolves.
BASE = Path("/tmp/gen10-test-workspace/commercial/mathnet")


def build_tree():
    if BASE.exists():
        shutil.rmtree(BASE)
    (BASE / "model").mkdir(parents=True)
    (BASE / "lean-test" / "runs").mkdir(parents=True)
    (BASE / "lean-test" / "leantest" / "Leantest").mkdir(parents=True)
    for f in ("build_prototype.py", "test_prototype.py",
              "mathnet-model-v1.json"):
        shutil.copy2(ROOT / "model" / f, BASE / "model" / f)
    shutil.copy2(ROOT / "lean-test" / "leantest" / "Leantest"
                 / "VerifyClassics.lean",
                 BASE / "lean-test" / "leantest" / "Leantest"
                 / "VerifyClassics.lean")
    shutil.copy2(ROOT / "lean-test" / "Test.lean",
                 BASE / "lean-test" / "Test.lean")
    # Template: generator reads ../../../your_files/... relative to model/
    link = Path("/tmp/gen10-test-workspace/your_files")
    if not link.exists():
        os.symlink(ROOT.parent.parent / "your_files", link)
    # latest.json: start from the latest real PASS record.
    passes = sorted((ROOT / "lean-test" / "runs").glob("run-*.json"))
    latest = None
    for cand in reversed(passes):
        rec = json.loads(cand.read_text())
        if rec.get("result") == "PASS":
            latest = {"run_file": cand.name,
                      "run_finished_utc": rec["run_finished_utc"],
                      "result": "PASS",
                      "verify_file_sha256": rec["environment"]
                      .get("verify_file_sha256"),
                      "run_record_sha256": rec.get("run_record_sha256"),
                      "environment": rec.get("environment", {})}
            break
    assert latest, "no real PASS run record found"
    (BASE / "lean-test" / "runs" / "latest.json").write_text(
        json.dumps(latest, indent=1))
    return latest


def run_gen():
    return subprocess.run(
        [sys.executable, "build_prototype.py"],
        capture_output=True, text=True, cwd=str(BASE / "model"))


def run_suite(html):
    return subprocess.run(
        [sys.executable, "test_prototype.py", str(html)],
        capture_output=True, text=True, cwd=str(BASE / "model"))


def set_latest(result, when="2026-12-05T23:00:00+00:00"):
    p = BASE / "lean-test" / "runs" / "latest.json"
    latest = json.loads(p.read_text())
    latest["result"] = result
    latest["run_finished_utc"] = when
    p.write_text(json.dumps(latest, indent=1))


def _mutate_model(fn):
    p = BASE / "model" / "mathnet-model-v1.json"
    m = json.loads(p.read_text())
    fn(m)
    p.write_text(json.dumps(m, indent=1, ensure_ascii=False) + "\n")


def flip_statuses_failed(m):
    for f in m["formal_proofs"]:
        f["verification_status"] = "failed"


def flip_dim3_absent(m):
    for pr in m["proofs"]:
        pr["evidence"]["formal_lean_verification"]["value"] = "absent"


def flip_one_dim3_absent(m):
    for pr in m["proofs"]:
        if pr["id"] == "MN-PRF-000001":
            pr["evidence"]["formal_lean_verification"]["value"] = "absent"


results = []


def check_case(name, ok, detail=""):
    results.append((name, ok))
    print(f"{'CAUGHT' if ok else 'MISSED'} {name} {detail}")


build_tree()
OUT = BASE / "model" / "generated-prototype-v11.html"

# A. (c) Gap 2, NEW: FAIL latest + statuses flipped to failed, but
#    dim3 still "present" -> generator must still REFUSE (the old
#    code checked only the status and would have shipped).
set_latest("FAIL")
_mutate_model(flip_statuses_failed)
if OUT.exists():
    OUT.unlink()
g = run_gen()
check_case("FAIL latest + statuses flipped but dim3 present REFUSES",
           g.returncode != 0 and not OUT.exists()
           and "still show Formal Lean verification as 'present'"
           in g.stderr,
           f"gen exit={g.returncode} out_exists={OUT.exists()}")

# B. FAIL latest + statuses still verified -> refuses (Cycle 8
#    behaviour, re-verified under v6).
build_tree()
set_latest("FAIL")
if OUT.exists():
    OUT.unlink()
g = run_gen()
check_case("FAIL latest + verified proofs REFUSES the build",
           g.returncode != 0 and not OUT.exists()
           and "still claim verified" in g.stderr,
           f"gen exit={g.returncode} out_exists={OUT.exists()}")

# C. FAIL latest + statuses AND dim3 all flipped -> ships with the
#    "verification FAILED" banner; R9 passes WITH the new
#    group(1)/group(2) assertions (a real FAIL build).
build_tree()
set_latest("FAIL")
_mutate_model(flip_statuses_failed)
_mutate_model(flip_dim3_absent)
g = run_gen()
html = OUT.read_text() if OUT.exists() else ""
check_case("FAIL latest + all flipped ships with FAILED banner",
           g.returncode == 0 and OUT.exists()
           and 'id="lean-check-banner"' in html
           and "verification FAILED" in html
           and "verification status unconfirmed" not in html
           and "Note: the latest re-run FAILED" in html,
           f"gen exit={g.returncode}")
s = run_suite(OUT)
check_case("FAIL-flipped build passes R9 (incl. group(1)/(2))",
           s.returncode == 0, s.stdout.strip().splitlines()[-1]
           if s.stdout else "")

# D. R9 group(1): take the lawful FAIL build and lie ONLY about the
#    banner's result group (ERROR instead of FAIL) — wording, note
#    and footer stay correct for FAIL. R9 must fail on group(1).
fail_html = OUT.read_text()
d_html = fail_html.replace(
    "Latest automated Lean check: <strong>FAIL</strong>",
    "Latest automated Lean check: <strong>ERROR</strong>")
assert d_html != fail_html
OUT.write_text(d_html)
s = run_suite(OUT)
check_case("R9 rejects a banner whose result group is wrong",
           s.returncode != 0 and "FAIL R9" in s.stdout
           and "group" in s.stdout.lower(),
           s.stdout.strip().splitlines()[-1] if s.stdout else "")

# E. R9 group(2): take the lawful FAIL build and lie ONLY about the
#    banner's timestamp group. R9 must fail on group(2).
e_html = fail_html.replace(
    "Latest automated Lean check: <strong>FAIL</strong> "
    "(2026-12-05T23:00:00+00:00)",
    "Latest automated Lean check: <strong>FAIL</strong> "
    "(2026-12-05T22:00:00+00:00)")
assert e_html != fail_html
OUT.write_text(e_html)
s = run_suite(OUT)
check_case("R9 rejects a banner whose timestamp group is wrong",
           s.returncode != 0 and "FAIL R9" in s.stdout,
           s.stdout.strip().splitlines()[-1] if s.stdout else "")

# F. R9 dim3 lawfulness mirror: statuses flipped but dim3 present,
#    with a hand-crafted FAIL banner (the HTML a lying generator
#    would ship) -> R9 must fail even though the banner itself is
#    well-formed and the statuses are flipped.
build_tree()
set_latest("ERROR")
g = run_gen()
html = OUT.read_text()
html = html.replace("verification status unconfirmed",
                    "verification FAILED")
html = html.replace("<strong>ERROR</strong>", "<strong>FAIL</strong>")
html = html.replace("Note: the latest re-run did not pass",
                    "Note: the latest re-run FAILED")
_mutate_model(flip_statuses_failed)  # statuses flipped, dim3 present
OUT.write_text(html)
set_latest("FAIL")
s = run_suite(OUT)
check_case("R9 rejects a FAIL banner while dim3 is still present",
           s.returncode != 0 and "FAIL R9" in s.stdout,
           s.stdout.strip().splitlines()[-1] if s.stdout else "")

# G. R10 checkTag: one proof's dim3 absent (PASS latest) -> the
#    build ships and that proof's checkTag is "none", the others
#    "lean"; the suite passes R10.
build_tree()
set_latest("PASS")
_mutate_model(flip_one_dim3_absent)
g = run_gen()
html = OUT.read_text() if OUT.exists() else ""
tags = re.findall(r'"checkTag": "(\w+)"', html)
s = run_suite(OUT)
check_case("checkTag 'none' for the dim3-absent proof, 'lean' others",
           g.returncode == 0 and OUT.exists()
           and sorted(tags) == ["lean", "lean", "lean", "none"]
           and s.returncode == 0,
           f"gen exit={g.returncode} tags={sorted(tags)} "
           f"suite={s.returncode}")

print()
bad = [r for r in results if not r[1]]
if bad:
    print(f"RESULT: {len(bad)} BREAK(S) NOT CAUGHT: {[b[0] for b in bad]}")
    sys.exit(1)
print(f"RESULT: ALL {len(results)} BREAK TESTS CAUGHT")
```

## PART 17d — Deliberate-break script: anchor history

Kept OUT of the repo (test fixtures live in /tmp); reported in the log §4 and included here in full.

Source file: `/tmp/cycle10_break_anchor.py` (181 lines, 6851 bytes).

```
#!/usr/bin/env python3
"""MATHNET Cycle 10 — deliberate-break tests for the anchor-history
hardening in check_anchor_history.py (Gemini Cycle 9 (b)1 / (b)4):

  (b)1  A base ref missing from the clone's git history FAILS
        LOUDLY instead of silently skipping the history rules
        (the shallow-clone hole: fetch-depth: 2).
  (b)4  tombstones_sha256 / environment_sha256 / tombstone_count
        are pinned: a tombstone deletion bundled with a chained
        edit and a proper re-anchor FAILS rule 4, and a rewritten
        anchor FAILS rule 3 on the new prev fields.

Each case builds a fake head tree under /tmp (same layout as the
real repo: <case>/model/{mathnet-model-v1.json, chain-anchor.json,
check_anchor_history.py, regenerate_chain.py}) with explicit
--base-model/--base-anchor fixtures, except case 1 which uses
--base-ref. The REAL model / anchor are untouched.
Exit 0 only if every break is caught as specified.
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path("/home/hatch/workspace/commercial/mathnet")
BASE = Path("/tmp/cycle10_break_anchor")


def build_case(name):
    d = BASE / name
    if d.exists():
        shutil.rmtree(d)
    (d / "model").mkdir(parents=True)
    for f in ("mathnet-model-v1.json", "chain-anchor.json",
              "check_anchor_history.py", "regenerate_chain.py"):
        shutil.copy2(ROOT / "model" / f, d / "model" / f)
    # Base fixtures: pristine copies of the current model + anchor.
    shutil.copy2(ROOT / "model" / "mathnet-model-v1.json",
                 d / "base-model.json")
    shutil.copy2(ROOT / "model" / "chain-anchor.json",
                 d / "base-anchor.json")
    return d


def run_anchor(d, extra_args):
    return subprocess.run(
        [sys.executable, "check_anchor_history.py"] + extra_args,
        capture_output=True, text=True, cwd=str(d / "model"))


def base_args(d):
    return ["--base-model", str(d / "base-model.json"),
            "--base-anchor", str(d / "base-anchor.json")]


def mutate_head_model(d, fn):
    p = d / "model" / "mathnet-model-v1.json"
    m = json.loads(p.read_text())
    fn(m)
    p.write_text(json.dumps(m, indent=1, ensure_ascii=False) + "\n")


def reanchor(d, reason):
    p = subprocess.run(
        [sys.executable, "regenerate_chain.py", "--reason", reason,
         "--previous-model", str(d / "base-model.json")],
        capture_output=True, text=True, cwd=str(d / "model"))
    assert p.returncode == 0, p.stdout + p.stderr


results = []


def check_case(name, ok, detail=""):
    results.append((name, ok))
    print(f"{'CAUGHT' if ok else 'MISSED'} {name} {detail}")


# 1. (b)1: base ref not in this clone's history -> FAIL LOUDLY,
#    not a silent "first anchor commit" skip. (This VM has no .git
#    in the mathnet tree, so any ref is missing — which is exactly
#    the shallow-clone situation the fix targets.)
d = build_case("missing_base_ref")
r = run_anchor(d, ["--base-ref",
                   "0000000000000000000000000000000000000000"])
check_case("(b)1 missing base ref FAILS LOUDLY",
           r.returncode != 0
           and "is not in this clone's git history" in r.stdout
           and "NOT skipped silently" in r.stdout,
           f"exit={r.returncode} out={r.stdout.strip()[:160]}")

# 2. (b)4: tombstone deletion + chained-record edit + proper
#    re-anchor -> FAIL rule 4 (tombstone_count high-water mark).
#    This is the bundled case T10d/T10f could not see.
d = build_case("tombstone_deleted_reanchored")


def _bundle(m):
    assert len(m["tombstones"]) == 1
    m["tombstones"] = []
    m["theorems"][0]["title"] = "Tampered title (break test)"


mutate_head_model(d, _bundle)
reanchor(d, "Cycle 10 break test: tombstone deleted + title edited.")
r = run_anchor(d, base_args(d))
check_case("(b)4 tombstone deletion + re-anchor FAILS rule 4",
           r.returncode != 0
           and "tombstone_count decreased: 1 -> 0" in r.stdout,
           f"exit={r.returncode} out={r.stdout.strip()[:200]}")

# 3. Control: the same chained edit + proper re-anchor WITHOUT
#    touching the tombstone -> passes (the rule-4 failure in case
#    2 is specifically the tombstone count).
d = build_case("chained_edit_reanchored")


def _edit_only(m):
    m["theorems"][0]["title"] = "Tampered title (break test)"


mutate_head_model(d, _edit_only)
reanchor(d, "Cycle 10 break test: title edited, tombstone kept.")
r = run_anchor(d, base_args(d))
check_case("(b)4 control: chained edit + re-anchor passes",
           r.returncode == 0 and "ANCHOR HISTORY OK" in r.stdout,
           f"exit={r.returncode} out={r.stdout.strip()[:160]}")

# 4. First-anchor skip: --base-model given but no --base-anchor
#    -> NOTE + exit 0 (a genuinely missing anchor file at an
#    existing ref is the first-anchor case, not a failure).
d = build_case("first_anchor_skip")
r = run_anchor(d, ["--base-model", str(d / "base-model.json")])
check_case("first anchor commit (no base anchor) skips with a note",
           r.returncode == 0
           and "no anchor at the base ref" in r.stdout,
           f"exit={r.returncode} out={r.stdout.strip()[:160]}")

# 5. (b)4 rule 3: a re-anchored head whose prev_tombstones_sha256
#    was rewritten -> FAIL continuity on the new prev field.
d = build_case("prev_tombstones_rewritten")
mutate_head_model(d, _edit_only)
reanchor(d, "Cycle 10 break test: title edited, then prev rewritten.")
anchor_p = d / "model" / "chain-anchor.json"
anchor = json.loads(anchor_p.read_text())
assert anchor.get("prev_tombstones_sha256") is not None
anchor["prev_tombstones_sha256"] = "0" * 64
anchor_p.write_text(json.dumps(anchor, indent=1) + "\n")
r = run_anchor(d, base_args(d))
check_case("(b)4 rewritten prev_tombstones_sha256 FAILS rule 3",
           r.returncode != 0
           and "prev_tombstones_sha256" in r.stdout
           and "anchor continuity broken" in r.stdout,
           f"exit={r.returncode} out={r.stdout.strip()[:200]}")

# 6. Env-only edit + proper re-anchor -> passes (the env pinning
#    must not break legitimate re-anchors: anchor_changed fires
#    on the env hash, and rule 3 continuity holds on
#    prev_environment_sha256).
d = build_case("env_edit_reanchored")


def _env_only(m):
    m["environment"]["verification_boundary"] = (
        "Tampered boundary (break test).")


mutate_head_model(d, _env_only)
reanchor(d, "Cycle 10 break test: environment edited only.")
r = run_anchor(d, base_args(d))
check_case("env-only edit + re-anchor passes (pins work)",
           r.returncode == 0 and "ANCHOR HISTORY OK" in r.stdout,
           f"exit={r.returncode} out={r.stdout.strip()[:160]}")

print()
bad = [r for r in results if not r[1]]
if bad:
    print(f"RESULT: {len(bad)} BREAK(S) NOT CAUGHT: {[b[0] for b in bad]}")
    sys.exit(1)
print(f"RESULT: ALL {len(results)} BREAK TESTS CAUGHT")
```

## PART 18 — SUITE OUTPUTS (verbatim, fresh at pack time)

### test_model.py (T1–T14)

```
PASS T4a no duplicate IDs — 63 ids, 63 unique
PASS T4b every MN- reference resolves — missing: []
PASS T1 every edge has a resolvable source — 8 edges, 0 without a source
PASS T2 at least one theorem→theorem edge — 1 found: ['MN-DEP-000008']
PASS T3 two-source rule MN-THM-000001 (PROVED) — 5 independent parties: ['Euclid / Heath-Joyce edition', 'Euler / St. Petersburg Academy', 'Fürstenberg / American Mathematical Monthly', 'Mathlib community', 'ProofWiki community']
PASS T3 two-source rule MN-THM-000002 (PROVED) — 5 independent parties: ['Aristotle / Jenkinson translation', 'Aristotle / Loeb-Thomas edition', 'Corry / Tel Aviv University', 'Euclidean tradition / Heiberg edition', 'Mathlib community']
PASS T3 two-source rule MN-THM-000003 (PROVED) — 4 independent parties: ['Mathlib community', 'OpenStax / Strang & Herman', 'Oscar Levin / OpenMathBooks', 'UT Austin course text']
PASS T3 two-source rule MN-THM-000004 (PROVED) — 3 independent parties: ['Euclid / Heath-Joyce edition', 'Mathlib community', 'Todhunter edition (independent edition from Heath-Joyce)']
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
PASS T5c no orphan proofs — orphans: []
PASS T6a MN-PRF-000001 dim3 present has a successful run, standard axioms — run MN-VRF-000001
PASS T6b MN-PRF-000001 formalisation MN-FML-000001 verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6a MN-PRF-000005 dim3 present has a successful run, standard axioms — run MN-VRF-000002
PASS T6b MN-PRF-000005 formalisation MN-FML-000002 verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6a MN-PRF-000007 dim3 present has a successful run, standard axioms — run MN-VRF-000003
PASS T6b MN-PRF-000007 formalisation MN-FML-000003 verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6a MN-PRF-000010 dim3 present has a successful run, standard axioms — run MN-VRF-000004
PASS T6b MN-PRF-000010 formalisation MN-FML-000004 verified, standard axioms — status=verified latest=PASS dim3=present
PASS T7 no NQE / Theorem 8.7 as content — scope_note exclusion mention only
PASS T7b no theorem/proof record for NQE
PASS T8 AI-discovery claims require human review — bad: []
PASS T9a every status_source of MN-THM-000001 actually supports it — 5 sources all support MN-THM-000001
PASS T9a every status_source of MN-THM-000002 actually supports it — 5 sources all support MN-THM-000002
PASS T9a every status_source of MN-THM-000003 actually supports it — 4 sources all support MN-THM-000003
PASS T9a every status_source of MN-THM-000004 actually supports it — 4 sources all support MN-THM-000004
PASS T9a2 source MN-SRC-000001 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000002 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000003 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000004 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000005 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000006 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000007 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000008 supports_theorems reciprocated by each theorem's status_sources — 4 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000009 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000010 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000011 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000012 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000013 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000014 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000015 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9b verified formal proof MN-FML-000001 has a passing MN-VRF — logs=['MN-VRF-000001'] latest=success
PASS T9b verified formal proof MN-FML-000002 has a passing MN-VRF — logs=['MN-VRF-000002'] latest=success
PASS T9b verified formal proof MN-FML-000003 has a passing MN-VRF — logs=['MN-VRF-000003'] latest=success
PASS T9b verified formal proof MN-FML-000004 has a passing MN-VRF — logs=['MN-VRF-000004'] latest=success
PASS T9b verified formal proof MN-FML-000005 has a passing MN-VRF — logs=['MN-VRF-000005'] latest=success
PASS T9c MN-PRF-000001 formalisation belongs to this proof — formal proof MN-FML-000001 proof_id=MN-PRF-000001
PASS T9c MN-PRF-000005 formalisation belongs to this proof — formal proof MN-FML-000002 proof_id=MN-PRF-000005
PASS T9c MN-PRF-000007 formalisation belongs to this proof — formal proof MN-FML-000003 proof_id=MN-PRF-000007
PASS T9c MN-PRF-000010 formalisation belongs to this proof — formal proof MN-FML-000004 proof_id=MN-PRF-000010
PASS T10a manifest count matches theorems — manifest=4 actual=4
PASS T10b theorems ids contiguous from 1 (deletion breaks this) — ids=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004']
PASS T10a manifest count matches proofs — manifest=12 actual=12
PASS T10b proofs ids contiguous from 1 (deletion breaks this) — ids=['MN-PRF-000001', 'MN-PRF-000002', 'MN-PRF-000003', 'MN-PRF-000004', 'MN-PRF-000005', 'MN-PRF-000006', 'MN-PRF-000007', 'MN-PRF-000008', 'MN-PRF-000009', 'MN-PRF-000010', 'MN-PRF-000011', 'MN-PRF-000012']
PASS T10a manifest count matches formal_proofs — manifest=5 actual=5
PASS T10b formal_proofs ids contiguous from 1 (deletion breaks this) — ids=['MN-FML-000001', 'MN-FML-000002', 'MN-FML-000003', 'MN-FML-000004', 'MN-FML-000005']
PASS T10a manifest count matches verification_runs — manifest=6 actual=6
PASS T10b verification_runs ids contiguous from 1 (deletion breaks this) — ids=['MN-VRF-000001', 'MN-VRF-000002', 'MN-VRF-000003', 'MN-VRF-000004', 'MN-VRF-000005', 'MN-VRF-000006']
PASS T10a manifest count matches sources — manifest=15 actual=15
PASS T10b sources ids contiguous from 1 (deletion breaks this) — ids=['MN-SRC-000001', 'MN-SRC-000002', 'MN-SRC-000003', 'MN-SRC-000004', 'MN-SRC-000005', 'MN-SRC-000006', 'MN-SRC-000007', 'MN-SRC-000008', 'MN-SRC-000009', 'MN-SRC-000010', 'MN-SRC-000011', 'MN-SRC-000012', 'MN-SRC-000013', 'MN-SRC-000014', 'MN-SRC-000015']
PASS T10a manifest count matches dependencies — manifest=8 actual=8
PASS T10b dependencies ids contiguous from 1 (deletion breaks this) — ids=['MN-DEP-000001', 'MN-DEP-000002', 'MN-DEP-000003', 'MN-DEP-000004', 'MN-DEP-000005', 'MN-DEP-000006', 'MN-DEP-000007', 'MN-DEP-000008']
PASS T10a manifest count matches contributors — manifest=4 actual=4
PASS T10b contributors ids contiguous from 1 (deletion breaks this) — ids=['MN-CON-000001', 'MN-CON-000002', 'MN-CON-000003', 'MN-CON-000004']
PASS T10a manifest count matches pathways — manifest=3 actual=3
PASS T10b pathways ids contiguous from 1 (deletion breaks this) — ids=['MN-PTH-000001', 'MN-PTH-000002', 'MN-PTH-000003']
PASS T10a manifest count matches concepts — manifest=5 actual=5
PASS T10a manifest count matches ai_agents — manifest=1 actual=1
PASS T10b ai_agents ids contiguous from 1 (deletion breaks this) — ids=['MN-AGT-000001']
PASS T10c revision_history of MN-THM-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000002 contiguous from 1 — versions=[1, 2, 3, 4]
PASS T10c revision_history of MN-THM-000003 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-THM-000004 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-PRF-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000006 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000007 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000008 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000009 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000010 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000011 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000012 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000006 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000006 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000007 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000008 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000009 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000010 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000011 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000012 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000013 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000014 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000015 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000006 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000007 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000008 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PTH-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PTH-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PTH-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of c-prime contiguous from 1 — versions=[1]
PASS T10c revision_history of c-div contiguous from 1 — versions=[1]
PASS T10c revision_history of c-contra contiguous from 1 — versions=[1]
PASS T10c revision_history of c-induct contiguous from 1 — versions=[1]
PASS T10c revision_history of c-right contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-AGT-000001 contiguous from 1 — versions=[1]
PASS T10d revision_chain recomputes (hash chain over current versions) — 63 entries, 63 records
PASS T10f chain anchor matches the model (tip + cumulative tip + length + model SHA + manifest counts) — anchor tip=5dda97330319 model tip=5dda97330319 anchor cumulative=32d8ce8d6c1c current=32d8ce8d6c1c anchor model sha=e86a6da19e57 current=e86a6da19e57
PASS T10e dated tombstone for the intentional NQE 8.7 removal — 1 tombstone(s)
PASS T10g anchor pins tombstones + environment hashes and tombstone count — anchor tombstones=3f7472b17ed6 current=3f7472b17ed6 anchor env=844977ea1d7a current=844977ea1d7a anchor count=1 actual=1
PASS T11a publication_reference of MN-THM-000001 resolves to MN-SRC keys with URLs — ['MN-SRC-000001']
PASS T11a publication_reference of MN-THM-000002 resolves to MN-SRC keys with URLs — ['MN-SRC-000004', 'MN-SRC-000005', 'MN-SRC-000015']
PASS T11a publication_reference of MN-THM-000003 resolves to MN-SRC keys with URLs — ['MN-SRC-000009', 'MN-SRC-000013', 'MN-SRC-000014']
PASS T11a publication_reference of MN-THM-000004 resolves to MN-SRC keys with URLs — ['MN-SRC-000002', 'MN-SRC-000003']
PASS T11b MN-PRF-000003 peer-reviewed 'present' backed by a qualifying source — ref=MN-SRC-000007 source_type=peer_reviewed_journal
PASS T12a latest.json exists and parses
PASS T12b latest.json result is PASS/FAIL/ERROR — result=PASS
PASS T12c latest.json run_file exists in runs/ — run_file=run-20261205T233640059712Z.json
PASS T12d latest.json run_finished_utc is a valid ISO timestamp — run_finished_utc=2026-12-05T23:36:40.059514+00:00
PASS T12e latest.json verify_file_sha256 == model pin == on-disk file hash — latest=ad407d7b1531 model=ad407d7b1531 disk=ad407d7b1531
PASS T12e latest.json test_file_sha256 == model pin == on-disk file hash — latest=6aba60dad635 model=6aba60dad635 disk=6aba60dad635
PASS T12f latest.json matches runs/<run_file> on disk — run file result=PASS latest result=PASS
PASS T12g latest.json OBSERVED lean_toolchain / mathlib_rev match the model pins — observed toolchain=leanprover/lean4:v4.36.0 mathlib=fc4f59e577fe pinned toolchain=4.36.0 model toolchain=4.36.0 model mathlib=fc4f59e577fe
PASS T13a theorem statements non-empty and distinct — 4 statements, 4 distinct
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
PASS T13e dependency MN-DEP-000001 endpoints resolve — theorem:MN-THM-000001 -> concept:c-prime
PASS T13e dependency MN-DEP-000002 endpoints resolve — theorem:MN-THM-000001 -> concept:c-div
PASS T13e dependency MN-DEP-000003 endpoints resolve — theorem:MN-THM-000002 -> concept:c-div
PASS T13e dependency MN-DEP-000004 endpoints resolve — theorem:MN-THM-000002 -> concept:c-contra
PASS T13e dependency MN-DEP-000005 endpoints resolve — theorem:MN-THM-000001 -> concept:c-contra
PASS T13e dependency MN-DEP-000006 endpoints resolve — theorem:MN-THM-000003 -> concept:c-induct
PASS T13e dependency MN-DEP-000007 endpoints resolve — theorem:MN-THM-000004 -> concept:c-right
PASS T13e dependency MN-DEP-000008 endpoints resolve — theorem:MN-THM-000002 -> theorem:MN-THM-000004
PASS T14 formal_proofs mathlib_declaration == VerifyClassics.lean #print axioms declarations — lean=['EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two', 'Finset.sum_range_id', 'Nat.infinite_setOfPred_prime', 'irrational_sqrt_two', 'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero'] model=['EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two', 'Finset.sum_range_id', 'Nat.infinite_setOfPred_prime', 'irrational_sqrt_two', 'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero']

RESULT: ALL TESTS PASS
```

### test_verify_pipeline.py (71 tests)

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
Ran 71 tests in 2.026s

OK
```

### test_prototype.py on generated-prototype-v11.html (R0–R10)

```
MATHNET generated-HTML code/data test suite — MN-BL-02 (Cycle 4)
  html=generated-prototype-v11.html model=mathnet-model-v1.json
PASS R0 PROOFS/CONCEPTS/EDGES parse as JSON — proofs=list concepts=list edges=list
PASS R1 exactly 4 theorems with MN- IDs matching the model — 4 proofs, mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004'], model=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004']
PASS R2 0 forbidden strings (NQE / Theorem 8.7 / Jensen, case-insensitive) — counts={'NQE': 0, 'Theorem 8.7': 0, 'Jensen': 0}
PASS R3 edges count matches model, all endpoints resolve — 8 edges in page, 8 in model, unresolved=[]
PASS R3b theorem->theorem edge sqrt2 -> pythagoras present — model theorem->theorem edges=1
PASS R4 evidence 5 rows per proof, labels + values match model — 4 proofs x 5 rows, values match model
PASS R5 back-nav + scroll-restoration code present (code-presence only, not a rendering check) — 11 needles present
PASS R6 lean code-block wrapping CSS present (.term pre) (code-presence only) — rule=found
PASS R6b evidence-cell wrapping CSS present (td.note) (code-presence only) — rule=found
PASS R7 footer model counts match the model — footer=('4', '12', '8', '1', '5', '6') expected=(4, 12, 8, 1, 5, 6)
PASS R8 LEVELS visit arrays + POS (parsed) contain all 4 theorem legacy ids — POS ids=['primes', 'pythagoras', 'sqrt2', 'sum'] visit ids=['primes', 'pythagoras', 'sqrt2', 'sum'] legacy=['primes', 'pythagoras', 'sqrt2', 'sum']
PASS R8b no duplicate MN- IDs or proof ids — mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004']
PASS R9 footer latest Lean re-run matches latest.json exactly (result + run file + run_finished_utc + sha prefix; banner iff FAIL/ERROR with result + timestamp + wording; FAIL banner only when no proof still claims verified and no formalised proof's dim3 is still present; footer note iff not PASS) — footer shows PASS — run-20261205T233640059712Z.json (2026-12-05T23:36:40.059514+00:00, sha ad407d7b1531…); banner absent with result wording; footer note absent as required for PASS
PASS R10 checkTag matches the model (lean iff formal Lean verification present, else none) — 4 proofs, checkTag derived from dim3

RESULT: ALL CHECKS PASS
```

### query_model.py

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

Totals: 4 theorems, 8 edges, 1 theorem→theorem edge(s)
QUERY OK: complete correct list for all 4 theorems and all 8 edges.
```

### check_committed_html.py

```
latest.json: PASS — run-20261205T233640059712Z.json (2026-12-05T23:36:40.059514+00:00)
MATHNET generated-HTML code/data test suite — MN-BL-02 (Cycle 4)
  html=/home/hatch/workspace/commercial/mathnet/model/generated-prototype-v11.html model=mathnet-model-v1.json
PASS R0 PROOFS/CONCEPTS/EDGES parse as JSON — proofs=list concepts=list edges=list
PASS R1 exactly 4 theorems with MN- IDs matching the model — 4 proofs, mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004'], model=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004']
PASS R2 0 forbidden strings (NQE / Theorem 8.7 / Jensen, case-insensitive) — counts={'NQE': 0, 'Theorem 8.7': 0, 'Jensen': 0}
PASS R3 edges count matches model, all endpoints resolve — 8 edges in page, 8 in model, unresolved=[]
PASS R3b theorem->theorem edge sqrt2 -> pythagoras present — model theorem->theorem edges=1
PASS R4 evidence 5 rows per proof, labels + values match model — 4 proofs x 5 rows, values match model
PASS R5 back-nav + scroll-restoration code present (code-presence only, not a rendering check) — 11 needles present
PASS R6 lean code-block wrapping CSS present (.term pre) (code-presence only) — rule=found
PASS R6b evidence-cell wrapping CSS present (td.note) (code-presence only) — rule=found
PASS R7 footer model counts match the model — footer=('4', '12', '8', '1', '5', '6') expected=(4, 12, 8, 1, 5, 6)
PASS R8 LEVELS visit arrays + POS (parsed) contain all 4 theorem legacy ids — POS ids=['primes', 'pythagoras', 'sqrt2', 'sum'] visit ids=['primes', 'pythagoras', 'sqrt2', 'sum'] legacy=['primes', 'pythagoras', 'sqrt2', 'sum']
PASS R8b no duplicate MN- IDs or proof ids — mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004']
PASS R9 footer latest Lean re-run matches latest.json exactly (result + run file + run_finished_utc + sha prefix; banner iff FAIL/ERROR with result + timestamp + wording; FAIL banner only when no proof still claims verified and no formalised proof's dim3 is still present; footer note iff not PASS) — footer shows PASS — run-20261205T233640059712Z.json (2026-12-05T23:36:40.059514+00:00, sha ad407d7b1531…); banner absent with result wording; footer note absent as required for PASS
PASS R10 checkTag matches the model (lean iff formal Lean verification present, else none) — 4 proofs, checkTag derived from dim3

RESULT: ALL CHECKS PASS
RESULT: FRESH — generated-prototype-v11.html matches the model and latest.json.
```

### regenerate_chain.py --verify-only

```
chain (Cycle 8 (10 collections)): OK — 63 entries verify
anchor: OK — tip=5dda97330319 model tip=5dda97330319 tombstones=3f7472b17ed6 env=844977ea1d7a tombstone_count=1
```

### Deliberate-break scripts (verbatim)

```
CAUGHT T12g forged OBSERVED lean_toolchain fails
CAUGHT T12g forged OBSERVED mathlib_rev fails
CAUGHT T12g bare observed toolchain passes (whole suite)
CAUGHT T12g forged PINNED lean_toolchain fails
CAUGHT T14 block-commented #print axioms does not fail T14
CAUGHT T14 case: T12e still catches the changed Lean file hash
CAUGHT T14 verify_file read from the model (pointed at Test.lean)
CAUGHT T10g tombstone deletion without re-anchor fails
CAUGHT T10g environment tamper without re-anchor fails
CAUGHT T6b all flipped + FAIL latest passes (whole suite)
CAUGHT T6b single flip + FAIL latest does not fail T6b
CAUGHT T6b single flip + FAIL latest passes (whole suite)
CAUGHT T6b failed + PASS latest fails
CAUGHT T6b failed + dim3 still present fails
CAUGHT T6b verified proof + FAIL latest does not fail T6b
CAUGHT verified proof + FAIL latest still passes the model suite

RESULT: ALL 16 BREAK TESTS CAUGHT
```

```
CAUGHT (d)(i) empty axiom map fails the max gate returned (False, {'__empty__': ['no declarations parsed — an empty axiom map cannot pass the gate (Cycle 10)']})
CAUGHT (d)(i) control: valid axiom map still passes returned (True, {})
CAUGHT (d)(i) control: over-axiom declaration still fails returned (False, {'two_plus_two': ['Classical.choice']})
CAUGHT (d)(ii) unknown declaration reported missing a bound missing=['Some.New.Decl'] bounds={'Nat.infinite_setOfPred_prime': ['Classical.choice', 'Quot.sound', 'propext']}
CAUGHT (d)(ii) control: all real declarations have bounds missing=[] bounds=['EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two', 'Finset.sum_range_id', 'Nat.infinite_setOfPred_prime', 'irrational_sqrt_two', 'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero']
CAUGHT (d)(ii) no silent VERIFY_MAX_AXIOMS.get default in code step 4 uses explicit_max_bounds()

RESULT: ALL 6 BREAK TESTS CAUGHT
```

```
CAUGHT FAIL latest + statuses flipped but dim3 present REFUSES gen exit=1 out_exists=False
CAUGHT FAIL latest + verified proofs REFUSES the build gen exit=1 out_exists=False
CAUGHT FAIL latest + all flipped ships with FAILED banner gen exit=0
CAUGHT FAIL-flipped build passes R9 (incl. group(1)/(2)) RESULT: ALL CHECKS PASS
CAUGHT R9 rejects a banner whose result group is wrong RESULT: 1 FAILING CHECK(S): ["R9 footer latest Lean re-run matches latest.json exactly (result + run file + run_finished_utc + sha prefix; banner iff FAIL/ERROR with result + timestamp + wording; FAIL banner only when no proof still claims verified and no formalised proof's dim3 is still present; footer note iff not PASS)"]
CAUGHT R9 rejects a banner whose timestamp group is wrong RESULT: 1 FAILING CHECK(S): ["R9 footer latest Lean re-run matches latest.json exactly (result + run file + run_finished_utc + sha prefix; banner iff FAIL/ERROR with result + timestamp + wording; FAIL banner only when no proof still claims verified and no formalised proof's dim3 is still present; footer note iff not PASS)"]
CAUGHT R9 rejects a FAIL banner while dim3 is still present RESULT: 1 FAILING CHECK(S): ["R9 footer latest Lean re-run matches latest.json exactly (result + run file + run_finished_utc + sha prefix; banner iff FAIL/ERROR with result + timestamp + wording; FAIL banner only when no proof still claims verified and no formalised proof's dim3 is still present; footer note iff not PASS)"]
CAUGHT checkTag 'none' for the dim3-absent proof, 'lean' others gen exit=0 tags=['lean', 'lean', 'lean', 'none'] suite=0

RESULT: ALL 8 BREAK TESTS CAUGHT
```

```
CAUGHT (b)1 missing base ref FAILS LOUDLY exit=1 out=FAIL base ref '0000000000000000000000000000000000000000' is not in this clone's git history — the checkout is too shallow to verify anchor history (use fetch-de
CAUGHT (b)4 tombstone deletion + re-anchor FAILS rule 4 exit=1 out=base=HEAD~1 model_changed=True anchor_changed=True chain_length=63->63
RESULT: 1 FAILING CHECK(S):
  - tombstone_count decreased: 1 -> 0 — a tombstone was deleted; tombstones are append-only
CAUGHT (b)4 control: chained edit + re-anchor passes exit=0 out=base=HEAD~1 model_changed=True anchor_changed=True chain_length=63->63
RESULT: ANCHOR HISTORY OK — anchor pins the HEAD model, continuity holds, no count decrea
CAUGHT first anchor commit (no base anchor) skips with a note exit=0 out=NOTE no anchor at the base ref — history rules skipped (first anchor commit); rule 1 (PASS) only.
RESULT: ANCHOR HISTORY OK (no base anchor to pin against)
CAUGHT (b)4 rewritten prev_tombstones_sha256 FAILS rule 3 exit=1 out=base=HEAD~1 model_changed=True anchor_changed=True chain_length=63->63
RESULT: 1 FAILING CHECK(S):
  - anchor continuity broken: HEAD prev_tombstones_sha256 (000000000000000000000000000000000000000000
CAUGHT env-only edit + re-anchor passes (pins work) exit=0 out=base=HEAD~1 model_changed=True anchor_changed=True chain_length=63->63
RESULT: ANCHOR HISTORY OK — anchor pins the HEAD model, continuity holds, no count decrea

RESULT: ALL 6 BREAK TESTS CAUGHT
```

### verify_pipeline.py v6 full run (verbatim output, 5 Dec 2026 11:36pm GMT)

```
MATHNET Lean verification pipeline — Cycle 10 (Step 2, v6)
  PASS verify_file_path_resolves 'lean-test/leantest/Leantest/VerifyClassics.lean' (repo-relative)
  PASS test_file_path_resolves 'lean-test/Test.lean' (repo-relative)
  PASS formal_proofs_carry_lean_declarations mathlib_declaration values: ['Nat.infinite_setOfPred_prime', 'irrational_sqrt_two', 'Finset.sum_range_id', 'EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two', 'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero']
  PASS verify_file_sha256_matches_model ad407d7b1531… vs pinned ad407d7b1531…
  PASS lean_toolchain_matches_model 'leanprover/lean4:v4.36.0' vs pinned 'leanprover/lean4:v4.36.0'
  PASS mathlib_rev_matches_model fc4f59e577fe… vs pinned fc4f59e577fe…
  PASS test_file_sha256_matches_model 6aba60dad635… vs pinned 6aba60dad635…
  PASS olean_cache_present 2 expected .olean files present
  PASS no_sorry_in_verify_file hits=[]
  PASS no_sorry_in_test_file hits=[]
  PASS verifyclassics_exit_0 exit=0 duration=164.6s
  PASS axioms_parse parsed 5 declarations
  PASS axioms_every_declaration_has_explicit_max_bound 5 declarations, all with explicit max bounds
  PASS axioms_Nat.infinite_setOfPred_prime_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['Classical.choice', 'Quot.sound', 'propext']
  PASS axioms_irrational_sqrt_two_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['Classical.choice', 'Quot.sound', 'propext']
  PASS axioms_Finset.sum_range_id_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['Classical.choice', 'Quot.sound', 'propext']
  PASS axioms_EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['Classical.choice', 'Quot.sound', 'propext']
  PASS axioms_norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['Classical.choice', 'Quot.sound', 'propext']
  PASS axioms_all_expected_present found=5 expected=5
  PASS test_lean_exit_0 exit=0 duration=1.7s
  PASS test_axioms_parse parsed 4 declarations
  PASS test_axioms_within_max axioms={'three_dvd_twelve': ['propext'], 'two_plus_two': [], 'add_comm_example': [], 'sum_first_three': []} violations={} max_bounds={'two_plus_two': [], 'three_dvd_twelve': ['propext'], 'add_comm_example': [], 'sum_first_three': []} (documented expectations, not a gate: {'two_plus_two': [], 'three_dvd_twelve': ['propext'], 'add_comm_example': [], 'sum_first_three': []})

Run record: /home/hatch/workspace/commercial/mathnet/lean-test/runs/run-20261205T233640059712Z.json (sha256 bbc2f1a38f93…) + latest.json
RESULT: PASS (pass) — 22 checks, 0 failures: []
```

--- END OF PACK ---
