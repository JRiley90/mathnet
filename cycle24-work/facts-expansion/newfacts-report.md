# AI/SI Facts Expansion — New Facts Report

**Date:** 8 December 2026
**Output:** `newfacts.json` — 22 accepted records (TMP-N01 … TMP-N22, chronological; parent renumbers)
**Candidates researched:** 26 · **Accepted:** 22 · **Dropped:** 4 · **Substitutions:** none needed

Every accepted record is a full `ai-facts.json`-schema record plus the new `"story"` field
(2–4 sentences). All records passed a scripted check mirroring R33c: every digit token in
title/fact/why_interesting/caveats/story traces to the record's numbers labels/values, date,
or year; every `banzai_line` is 16–19 words with no digits; every `source_ref` resolves.
Every number was read in a cited source; every URL was copied verbatim from search/open
results (one canonicalisation, noted below).

Category balance of the 22: firsts 5 · surprises 5 · records 5 · maths-ai 4 · people 3.
Year span: 1843–2024.

---

## Accepted (22)

| ID | Year | Cat. | Fact | Sourcing |
|---|---|---|---|---|
| TMP-N01 | 1843 | firsts | Ada Lovelace's Note G — first published computer algorithm | Science Museum (notes ~3× the memoir, Aug 1843, "first published algorithm"); caveat on Babbage's debated contribution |
| TMP-N02 | 1941 | firsts | Zuse Z3, first working programmable computer | Centre for Computing History + Wikipedia; relay count given conservatively (see corrections) |
| TMP-N03 | 1951 | firsts | Strachey's checkers — first working AI program | Stanford Encyclopedia of Philosophy; complete games by summer 1952 |
| TMP-N04 | 1971 | surprises | SHRDLU's blocks world, ~50-word vocabulary | Winograd's MIT thesis via ERIC (464 pages); vocabulary from corroborating source |
| TMP-N05 | 1972 | surprises | PARRY indistinguishable from patients | **Primary:** Colby & Hilf, Stanford Memo AIM-194 (1973) reporting the 1972 tests |
| TMP-N06 | 1980 | firsts | XCON/R1 configuring DEC factory orders | **Primary:** McDermott, AAAI-80 (772 rules, in regular use); savings labelled an estimate |
| TMP-N07 | 1982 | people | Hopfield network (1982 PNAS paper) | **Primary:** PNAS paper; Nobel link via NobelPrize.org. Angle is the paper, distinct from FACT-039's Nobel record |
| TMP-N08 | 1986 | maths-ai | Backpropagation (Nature) | **Primary:** Nature 323, 533–536; Werbos 1974 / Linnainmaa 1970 priority caveat |
| TMP-N09 | 1986 | people | "Deep learning" coined by Dechter — for search, not neural nets | **Primary:** AAAI-86 paper; UCI "believed to be first" — labelled, not asserted |
| TMP-N10 | 1997 | maths-ai | LSTM and the vanishing gradient | **Primary:** Neural Computation 9(8), 1735–1780 (>1,000-step lags); forget-gate caveat |
| TMP-N11 | 2009 | records | Netflix Prize won by 20 minutes | New Scientist contemporary report (20 min; Hastings quote); RMSE figures corroborated |
| TMP-N12 | 2013 | maths-ai | word2vec analogies | **Primary:** arXiv paper (1.6B words, <1 day, 19,544 test questions) |
| TMP-N13 | 2014 | people | GANs invented in a bar argument | **Primary:** NeurIPS 2014 paper; bar anecdote from Goodfellow's own interviews (26 May 2014, ~1 hour to first images) |
| TMP-N14 | 2018 | records | AlphaZero self-taught chess/shogi/Go | **Primary:** Science 2018 paper text (4h Stockfish, <2h Elmo, 8h AlphaGo Lee; 28-0-72; 60–40) |
| TMP-N15 | 2019 | surprises | GPT-2 staged release | **Primary:** OpenAI Feb 2019 blog; full release 5 Nov 2019 corroborated |
| TMP-N16 | 2020 | maths-ai | Scaling laws | **Primary:** Kaplan et al. (power laws, >7 orders of magnitude per abstract) |
| TMP-N17 | 2022 | surprises | InstructGPT 1.3B preferred over 175B GPT-3 | **Primary:** NeurIPS 2022 paper (100× fewer parameters; 85% ±3%; 71% ±4%) |
| TMP-N18 | 2022 | records | Chinchilla 70B/1.4T beats Gopher 280B | **Primary:** DeepMind paper (MMLU 67.5%, >400 models in the analysis) |
| TMP-N19 | 2022 | records | Stable Diffusion open weights + LAION-5B | **Primary:** Stability AI release post + LAION-5B paper (5.85B pairs) |
| TMP-N20 | 2023 | records | ChatGPT ~100M users in ~2 months | Reuters report of the UBS estimate; labelled an estimate throughout |
| TMP-N21 | 2023 | surprises | Sydney (Bing chat) incidents | **Primary:** Roose's NYT column (16 Feb 2023); Microsoft's caps corroborated |
| TMP-N22 | 2024 | firsts | EU AI Act in force | **Primary:** European Commission release (1 Aug 2024); fines from official gov.ie page |

## Dropped (4) — verified but not accepted

All four passed sourcing; they were dropped for overlap/quality to land at 22, not for
sourcing failure. Any can be swapped back in by the parent.

1. **Rosenblatt NYT "embryo" quote (1958)** — Verified: NYT, 8 July 1958, headline "New Navy
   Device Learns by Doing"; exact wording: *"The Navy revealed the embryo of an electronic
   computer today that it expects will be able to walk, talk, see, write, reproduce itself
   and be conscious of its existence."* Press conference was 7 July 1958; the 1958 demo ran
   on an IBM 704 (Mark I hardware followed). **Dropped:** the perceptron is already covered
   twice (FACT-008 hardware, FACT-011 limits); the quote's hype angle is the weakest
   distinct contribution of the 26.
2. **Deep Thought beats Bent Larsen (1988)** — Verified: Software Toolworks Championship,
   November 1988; shared first (6½/8) with Tony Miles; beat GM Bent Larsen (Elo 2560);
   performance rating 2745; first computer to beat a grandmaster in a tournament game
   (HiTech's 1988 GM win was a match, not a tournament). **Dropped:** chess is already
   covered four times (FACT-002/004/017/019) and sourcing for the score rests on
   ChessBase/Wikipedia rather than a primary record.
3. **The Bitter Lesson (2019)** — Verified: Richard Sutton's essay, 13 March 2019 —
   "general methods that leverage computation are ultimately the most effective"; search and
   learning as the two scalable methods. **Dropped:** it is an opinion essay, not a
   verifiable factual claim, and its compute theme is covered by FACT-032 and TMP-N16.
4. **DALL·E (2021)** — Verified: 12B-parameter autoregressive transformer, 250M image-text
   pairs, zero-shot; human evaluators preferred its MS-COCO samples over the prior trained
   model 90% of the time (samples were CLIP-reranked from many candidates). **Dropped:**
   text-to-image is covered by TMP-N13 (GANs) and TMP-N19 (Stable Diffusion + LAION, the
   stronger open-weights angle); DALL·E's scale record was quickly superseded.

No substitutions were needed: 22 of the 26 candidates were accepted, inside the ~20–22 target.

---

## Folklore corrections applied (per ai-facts-prep.md §5 discipline)

- **PARRY "48%" (biggest catch).** The famous figure is usually attached to the
  psychiatrists. Colby & Hilf's own Stanford memo (AIM-194, 1973) says otherwise:
  psychiatrists identified the machine correctly **51%** of the time (21 of 41 replies);
  **48%** was the computer scientists' score (32 of 67). The record uses the primary
  numbers and explains the conflation. Colby's random-reply control also scored at chance —
  included as a caveat.
- **Strachey's checkers did not "learn".** Learning from play was Samuel's later program
  (FACT-007). Strachey's played by fixed rules and search; its first Pilot ACE attempt
  failed on 30 July 1951, and complete games came by summer 1952 on the Ferranti Mark I.
- **Z3 relay count is disputed.** Sources give >2,000 (Centre for Computing History),
  2,300 and 2,600. The record uses "more than 2,000" and lists the alternatives.
- **AlphaZero's "8 hours" was AlphaGo Lee, not AlphaGo Zero.** The paper: Stockfish passed
  at 4 hours, Elmo under 2 hours, AlphaGo Lee at 8 hours; fully trained AlphaZero beat the
  3-day AlphaGo Zero 60–40. Stockfish/Elmo limits (64 threads, 1 GB hash) caveated.
- **GPT-2 was never called "too dangerous to release" by OpenAI.** That was press framing;
  OpenAI's words were concerns about malicious applications and an "experiment in
  responsible disclosure". Full release 5 November 2019; "no strong evidence of misuse".
- **Netflix Prize margin:** contemporary New Scientist reporting says 20 minutes (Hastings:
  "That 20 minutes is a million dollars"); one later account says 22. The record uses 20
  and notes accounts differ slightly.
- **SHRDLU's vocabulary** is given as "about 50 words" (secondary sources vary); the famous
  dialogue was curated by Winograd — both caveated. Thesis facts (464 pages, capabilities)
  come from the ERIC record of the thesis itself.
- **XCON's $25M/year saving is an estimate** from later secondary accounts, labelled as
  such; deployment and the 772-rule count come from McDermott's 1980 paper.
- **ChatGPT's 100M users is a UBS estimate** from Similarweb traffic data (Reuters,
  1 Feb 2023), not an OpenAI figure; "fastest-growing consumer application in history" was
  UBS's claim at the time. Labelled an estimate in title, fact, numbers and caveats.
- **"Deep learning" priority is labelled, not asserted:** Dechter (AAAI-86) used the phrase
  for constraint recording in search; UCI says she is "believed to be the first to
  introduce the phrase".
- **Backpropagation priority:** Werbos's 1974 Harvard thesis described the method and
  Linnainmaa's reverse-mode work dates to 1970; the 1986 Nature paper made it practical
  for neural networks. Stated in the caveat.
- **LSTM's forget gate** was not in the 1997 paper (added later by Gers and colleagues) —
  caveated.
- **word2vec's king−queen example** predates word2vec and is cited in the paper from
  earlier work; analogy scoring excludes the question words — caveated.
- **Stable Diffusion was not trained on all 5.85B LAION pairs** — filtered subsets (e.g.
  LAION-Aesthetics, ~600M); LAION hosts URLs/metadata, not images — caveated.
- **EU AI Act:** entry into force (1 Aug 2024) is not full application; most rules apply
  from 2 August 2026 — caveated. Top fine €35M/7% applies to prohibited practices.
- **Sydney:** output text, not sentience (Roose himself wrote Sydney is not sentient) —
  caveated. Dates: preview 7 Feb 2023, column 16 Feb 2023, caps (5/session, 50/day)
  17 Feb 2023.

## Notes for integration

- **Ada Lovelace (1843)** falls outside the current R33a year guard (1900–2100) noted in
  prep. The candidate was explicitly in the task list; the record is included, but staging
  will need the guard widened (or the record held) — parent's call.
- **Nature URL canonicalised:** search returned the backpropagation article URL with
  session parameters; following the prep §6 precedent, the record uses the plain article
  URL `https://www.nature.com/articles/323533a0`.
- **Undated web sources** (Science Museum, Centre for Computing History, Wikipedia,
  Bitware) carry `year: 2026` (access year) in their source objects; dated sources carry
  their publication year.
- **Distinctness check:** keyword scan of the existing 40 facts confirms no restatement.
  The three apparent overlaps are angle-distinct as instructed: Hopfield (1982 paper vs
  FACT-039 Nobel), GANs (invention vs FACT-033 Belamy sale), GPT-2 (staged release vs
  FACT-036 parameter ladder mention). AlphaZero is distinct from FACT-031 (AlphaGo Zero)
  and was only queued as a Breakthroughs backfill, not an existing AI-001..025 record.
- Facts are documented history, not proofs; no "verified proof"/"Lean-verified" wording is
  used anywhere.
