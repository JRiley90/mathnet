# AI/SI Facts — Reserves Promotion Report

**Task:** promote the 19 verified reserves from `ai-facts-prep.md` §5 to full records
(`TMP-R01`…`TMP-R19`), each with a new `story` field.
**Output:** `reserves.json` — 19 of 19 promoted, 0 dropped.
**Checks run:** JSON parses; R33c-style numbers whitelist extended to `story` passes with
0 violations (every digit token in title/fact/why_interesting/caveats/story traces to
numbers/date/year); every `banzai_line` is 16–19 words and digit-free; every
`numbers[].source_ref` resolves. Every URL below was returned by `browser.search` and
copied verbatim into the record.

## Folklore corrections (headline results)

- **MYCIN 69% → 65% (TMP-R04).** The prep's "69% blinded evaluation" is wrong. The JAMA
  paper's own abstract (Yu et al. 1979, via PubMed) states MYCIN received an acceptability
  rating of **65%**; the five faculty specialists ranged 42.5–62.5%. The reprinted full
  table confirms 52/80 = 65% and adds the 70% majority figure (7 of 10 cases) and
  0 failures to cover a treatable pathogen. The record uses 65% and its caveat states
  higher quoted figures do not come from this evaluation.
- **Fifth Generation "$850M" → ¥54.15 billion verified (TMP-R06).** The UT Austin IC²
  retrospective gives ¥54.15 billion ($416.54 million) invested under MITI over 1982–1992;
  the IPSJ Computer Museum independently states approximately ¥54 billion over 11 years.
  The record uses the yen figure as the verified spend and labels the dollar figure as
  the retrospective's conversion.
- **Pause letter 27,565 verified exactly (TMP-R07).** The Future of Life Institute PDF
  header reads: Published March 22, 2023; PDF created May 5, 2023; Signatures 27565.
  One discrepancy kept visible: IEEE Spectrum dates online publication to 29 March
  (public announcement). The record's caveat carries both dates.
- **Libratus figures verified exactly (TMP-R08).** CMU's own release: 120,000 hands,
  $1,766,250 chip lead, 20 days, $200,000 purse split by the pros. IEEE Spectrum adds
  the 80,000-hand 2015 predecessor and 99.98% significance. Caveat added: the headline
  figure is virtual chips, not cash won.
- **AlphaStar percentile verified (TMP-R09).** Nature abstract: Grandmaster for all three
  races and above **99.8%** of officially ranked human players. OpenAI Five: 13 April 2019,
  2–0 over OG, 10 months / ~45,000 years of self-play (OpenAI), 99.4% of over 7,000 public
  games (arXiv paper). Caveat distinguishes ladder rating from a champion win.
- **GPT-3 carbon verified as an estimate (TMP-R16).** Patterson et al. (arXiv:2104.10350):
  "estimated carbon emissions due to training are 552 tCO2e and its energy consumption is
  1287 MWh." Record formats as 1,287 MWh and labels it an estimate throughout; the
  284-tonne neural-architecture-search figure is kept out of the record's numbers and
  distinguished in the caveat.
- **Tesler wording corrected (TMP-R19).** "AI is whatever hasn't been done yet" is
  Hofstadter's shortened wording in *Gödel, Escher, Bach* (1979); Tesler's own version
  concerned "intelligence" and he dated it to about 1970. Record carries the dispute in
  its caveat rather than asserting clean attribution.
- **Turing 1936/1937 dating clarified (TMP-R02).** Received 28 May 1936, read
  12 November 1936, published 30 November and 23 December 1936; the journal volume is
  dated 1937. Both years are carried with a caveat.

## Per-record sources and numbers

### TMP-R01 — Shakey (1966, firsts)
- Sources: SRI International "Shakey the Robot" (primary); Computer History Museum
  (corroborating, STRIPS/A*).
- Numbers verified: 1966–1972 project years; 1970 *Life* "first electronic person".
- Overlap: distinct from FACT-008/010 (perceptron/ELIZA); first integrated
  perceive–plan–act robot angle.

### TMP-R02 — Turing universal machine (1936, firsts)
- Sources: paper text (primary); ETH Zürich annotated edition (corroborating, preface
  history: Grantchester summer 1935, draft April 1936, vol. dated 1937).
- Numbers verified: 28 May / 12 Nov / 30 Nov / 23 Dec 1936; 1935; 1937 volume.
- Overlap: distinct angle from FACT-003 (1950 imitation game) and FACT-004 (Turochamp).

### TMP-R03 — STUDENT (1964, firsts)
- Sources: MIT CSAIL early-projects page; *AI Magazine* obituary reprint (MAC-TR-1);
  Norvig PAIP ch. 7 (worked example).
- Numbers verified: 1964; example 45 advertisements, 20%, answer 162; MAC-TR-1.
- Caveat: pattern matching over restricted English, not general understanding.
- Overlap: distinct from FACT-010 ELIZA (algebra solving vs conversation trick).

### TMP-R04 — MYCIN (1979, surprises)
- Sources: JAMA abstract via PubMed (primary); Buchanan & Shortliffe ch. 31 reprint of
  the JAMA paper (corroborating, full table).
- Numbers verified: 65% (corrected from prep's 69%), 42.5–62.5% faculty range,
  8 evaluators, 9 prescribers, 10 cases, 5 faculty, 70% majority, 0 missed pathogens.
- Overlap: evaluation angle; distinct from FACT-009 DENDRAL (different system, blinded
  clinical evaluation vs molecule identification).

### TMP-R05 — Feigenbaum Turing Award (1994, people)
- Sources: ACM Awards citation (primary); ACM laureate page (corroborating);
  CompHist profile (1965 DENDRAL start, 1977 knowledge-engineering paper).
- Numbers verified: 1994 award shared with Raj Reddy; 1965; 1977.
- Overlap: award/knowledge-engineering angle, explicitly distinct from FACT-009's
  DENDRAL-as-first-expert-system angle.

### TMP-R06 — Fifth Generation (1982, people)
- Sources: UT Austin IC² retrospective (¥54.15B, $416.54M, ~100 researchers);
  IPSJ Computer Museum (≈¥54B, 11 years, ends 1992); CompHist (overtaken by
  microprocessors, software given away from 1992).
- Numbers verified: 1982–1992; ¥54.15 billion; $416.54 million (labelled conversion);
  around 100 researchers; 11 years.
- Folklore: "$850M budget" dropped; verified spend used.

### TMP-R07 — Pause letter (2023, people)
- Sources: FLI PDF (primary: 22 March 2023, PDF 5 May 2023, 27,565 signatures,
  6-month GPT-4 pause, signatory sample); IEEE Spectrum (corroborating: 29 March
  online publication, controversy).
- Numbers verified: 27,565; 6 months; GPT-4 threshold; 22/29 March dating caveat.

### TMP-R08 — Libratus (2017, records)
- Sources: CMU release (primary); IEEE Spectrum (corroborating).
- Numbers verified: 120,000 hands; $1,766,250 chips; 20 days; 4 pros; $200,000 purse;
  80,000 predecessor hands; 99.98% significance.
- Caveat: chip lead is virtual chips, not cash.

### TMP-R09 — Esports double (2019, records)
- Sources: OpenAI Finals post (primary); DeepMind AlphaStar post (corroborating);
  OpenAI arXiv paper (2–0, 99.4% of 7,000+); Nature via PubMed (99.8%).
- Numbers verified: 13 April 2019; 2–0; 10 months; ~45,000 years; 30 Oct 2019;
  3 races; 99.8%; 99.4% of over 7,000.
- Caveat: ladder Grandmaster ≠ beating the world champion.

### TMP-R10 — Schur number five (2017, maths-ai)
- Sources: Heule arXiv paper (primary); UT Austin results page (corroborating).
- Numbers verified: S(5)=160; 161 impossible; 5 colours; 2 petabytes;
  over 14 CPU years solving; 36 CPU years checking; 2,447,113,088 colourings; AAAI 2018.
- Overlap: distinct from FACT-029 (Boolean Pythagorean triples, 200 TB) — different
  problem, 2 PB proof, verified-checker angle.

### TMP-R11 — Knot-theory ML (2021, maths-ai)
- Sources: Nature full text via PubMed Central (primary); arXiv review
  (corroborating for the critique caveat).
- Numbers verified: 1 December 2021; 2 areas (knots + representation theory).
- Caveat: ML guided intuition, humans proved; critics say conventional statistics
  might have found the knot pattern. Overlap: distinct from FACT-035/037 (formula
  guessing / matrix multiplication).

### TMP-R12 — LLaMA-13B (2023, records)
- Sources: Meta AI publication page (primary); arXiv HTML paper text (corroborating,
  10× smaller).
- Numbers verified: 13B vs 175B; 10 times smaller; 7B–65B family; 24 Feb 2023.
- Caveat: "most benchmarks" in Meta's own comparison; GPT-3 figures are published
  results. Overlap: efficiency angle vs FACT-036/038 scale records.

### TMP-R13 — MT-NLG 530B (2021, records)
- Sources: Microsoft/NVIDIA paper text (primary); The Register (corroborating:
  175B GPT-3 comparison, 560 servers, 1.6T sparse Switch, 11 Oct 2021 announcement).
- Numbers verified: 530 billion; 105 layers; 3× GPT-3; 270 billion tokens;
  560 servers; 1.6 trillion sparse comparison.
- Caveat: largest *monolithic/dense* model, not largest of any kind. Overlap:
  dense-record angle vs FACT-034 (Switch sparse trillion).

### TMP-R14 — MNIST (1998, records)
- Sources: Hugging Face ylecun/mnist card (60,000/10,000, writers differ);
  Ultralytics docs (70,000 total, 28×28, 10 classes, 1998 paper);
  LeCun database page text (~250 writers).
- Numbers verified: 60,000; 10,000; 70,000; 28×28; 10; 1998; ~250 writers.
- Note: year 1998 is the LeCun et al. paper; caveat states the dating basis.
  Overlap: dataset angle distinct from FACT-018 (LeCun cheque-reading) and
  FACT-025 (ImageNet scale).

### TMP-R15 — The Pile (2020, records)
- Sources: EleutherAI paper, arXiv HTML (primary).
- Numbers verified: 825 GiB (abstract); 825.18 GiB (precise); 22 subsets;
  GPT-2/GPT-3 evaluation.
- Caveat: raw vs effective (repetition-weighted) size; per-subset licences.

### TMP-R16 — GPT-3 carbon (2021, records)
- Sources: Patterson et al. arXiv paper (primary).
- Numbers verified: 1,287 MWh; 552 tCO2e; 175 billion parameters — all labelled
  estimates in fact, numbers labels and caveats.
- Folklore: the 284 tCO₂ neural-architecture-search figure is not used for GPT-3;
  caveat distinguishes it without repeating it as a GPT-3 number.

### TMP-R17 — Stochastic parrots (2021, surprises)
- Sources: FAccT paper text (primary: 2021, 14 pages, recommendations);
  Wikipedia (corroborating: 2020 Gebru departure, 2023 Word of the Year).
- Numbers verified: 2021; 14 pages; 2020; 2023.
- Caveat: metaphor from a position paper; contested term.

### TMP-R18 — Uncanny valley (1970, surprises)
- Sources: IEEE Spectrum authorised translation of Mori's essay (primary);
  Britannica (corroborating: 1978 term, 2005 translation, inconclusive evidence);
  IEEE Spectrum explainer (Mori: advice, not science).
- Numbers verified: 1970; 1978; 2005.
- Caveat: labelled hypothesis throughout; evidence generally inconclusive.

### TMP-R19 — Tesler's theorem (1979, surprises)
- Sources: *Gödel, Escher, Bach* quotations page (theorem text, 1979);
  Wikipedia AI effect (p. 601, 1980 edition); Terence Kok analysis (Tesler's own
  wording, ~1970 dating).
- Numbers verified: 1979; about 1970; 601; 1980.
- Caveat: aphorism, not a theorem; wording/origin disputed.

## Drops

None. All 19 reserves verified against primary or authoritative sources and promoted.

## Notes for parent (renumbering/staging)

- IDs are temporary (`TMP-R01`…`TMP-R19`) in prep §5 order; years span 1936–2023, so
  chronological FACT renumbering will interleave them with FACT-001…040.
- Category spread: firsts 3 (R01–R03), people 3 (R05–R07), records 7 (R08, R09,
  R12–R16), maths-ai 2 (R10, R11), surprises 4 (R04, R17–R19). Total 19.
- Two source URLs carry hygiene notes like prep §6: the Nature knot paper is cited via
  its PubMed Central full text (verbatim search URL; the nature.com search hit carried
  session parameters), and MT-NLG via the paper text mirror returned by search
  (the microsoft.com search URL was truncated by the search tool). Both resolve to the
  primary texts; staging may swap in canonical URLs after a live check.
- `story` is a new field not in the FACT-001…040 schema; R33c at staging should be
  extended to include `story` in the whitelist field list (this promotion already
  satisfies that extended rule).
