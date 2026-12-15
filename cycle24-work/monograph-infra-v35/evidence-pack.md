# MATHNET v35 infrastructure — lossless duplicate-string interning

Jake chose infrastructure first (15 Dec 2026). Counts unchanged: 51 Established / 45 Research Lab. Batch C prep only until v35 is live. £0. NQE 8.7 quarantined.

## Build
- File: model/generated-prototype-v35.html
- Bytes: 2,170,985 (v34: 2,396,446; saving 225,461B)
- SHA-256: 94ca067cafbd42a8a4420b9aa1d66142fbaae0658eb31df3bfd00f6610d5588e
- Marker: v35-2f605839e14e
- Headroom under 2,450,000B ceiling: 279,015B (was 53,554B)
- Critical path: 1,663,526B <= 2,150,000B

## Method (lossless)
Generator interns PROOFS string values (never keys) of >=60 UTF-8 bytes occurring >1 time with positive net saving: 625 strings, 1,937 refs. Stored once in INTERNED_STRINGS; occurrences become "\u0001<index>"; decoder expands in place immediately after PROOFS, before any app code reads it, and throws on out-of-range refs. Sentinel collision asserted absent at build.
Proof: expanded PROOFS == v34 PROOFS exactly (51 records); canonical v35 page == v34 page except build marker + 105B interning comment.

## Gates
- Full generated suite: ALL CHECKS PASS (R51 table 625 / refs 1937 / saving 225,424B vs uninterned PROOFS; R40 perf medians inside hard spec; R50 Lab45/Est51/Weil Betti exclusion).
- Model suite: ALL TESTS PASS.
- Freshness: byte-identical rebuild, SHA match.
- Sabotage: cycle24-work/check_interning_sabotage.py 6/6 (bad ref, duplicate table, short entry, unreferenced entry, decoder removed, live clean).
- Routes contract checker expanded for interning: PASS 51 theorems / 86 routes.

## Ship sequence (gated)
Gemini audit verdict in shared Doc -> Jake push taps (2 parts, each <3.2MB encoded: part 1 generated v35 HTML; part 2 generator+tests+checkers+this pack) -> CI green observed on exact final head (no waiver) -> deploy byte-for-byte -> Jake share tap -> live check 51/45, marker v35-2f605839e14e, 390px 0 overflow, 0 console errors, Betti exclusion verbatim. Rollback: artifact restore previous live version (v37 = v34 bytes).
Batch C (ranks 3-8) remains prep only until v35 live; projected ~129,912B fits in 279,015B headroom.
