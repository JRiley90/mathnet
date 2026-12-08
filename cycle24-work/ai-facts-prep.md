# AI/SI Facts — section prep (records + design + guard spec)

> **Superseded in part (8 Dec 2026):** the record set, index, strip figures and R33
> guard spec below are replaced by `ai-facts-expansion2.md` (81 facts, story field,
> 18 diagram briefs, R33h). Design §2 and the folklore discipline stand.

**Status:** PREP ONLY (8 Dec 2026). Read-only on the model; staging happens in a later
increment with the Breakthroughs expansion (after Increment 5 ships). Nothing here edits
`model/mathnet-model-v1.json`, the generator, or the prototype.
**Instruction:** Jake, 8 Dec 2026 ~12:03am — a separate part of MATHNET called
"AI/SI Facts": just interesting facts about AI/SI.
**Draft data:** `cycle24-work/ai-facts.json` — 40 records, 71,206 bytes, SHA-256
`43cced7960f64327…` (prefix; full hash at staging). Staging copies it to
`model/ai-facts.json`.
**Verification:** five research clusters (Firsts & Origins; Games & Competitions;
People/Winters/Turning Points; Records & Scale; Maths & AI + Surprises), every fact
checked against primary or authoritative sources on 8 Dec 2026. Every URL was returned
by `browser.search`/`browser.open` and copied verbatim (two canonicalisations noted in
§6). Every number in every record was read in its cited source; a scripted whitelist
check (the R33c rule below) passes on the draft: 0 violations. Folklore figures were
dropped or corrected, not repeated (§5).

---

## 1. Accepted records — 40 facts (FACT-001 … FACT-040)

Chronological by `year` (ids assigned in year order). Categories: **Firsts 9 · People 7 ·
Records 8 · Maths & AI 8 · Surprises 8**. Full records (fact text, credit, numbers with
source refs, sources, caveats, Banzai lines) are in `ai-facts.json`; the table below is
the index. Every `banzai_line` is 16–19 words and digit-free (script-verified).

| ID | Year | Category | Title |
|---|---|---|---|
| FACT-001 | 1943 | Firsts | A brain cell becomes a logic gate (McCulloch–Pitts) |
| FACT-002 | 1950 | Maths & AI | Shannon counts chess: 10^120 games |
| FACT-003 | 1950 | Firsts | The Turing test began as an imitation game |
| FACT-004 | 1952 | Firsts | The first chess program was run by hand (Turochamp) |
| FACT-005 | 1955 | Firsts | AI was named in a $13,500 proposal (Dartmouth/McCarthy) |
| FACT-006 | 1956 | Firsts | The first AI program was rehearsed by humans (Logic Theorist) |
| FACT-007 | 1959 | Firsts | A checkers program learned to beat its author (Samuel) |
| FACT-008 | 1960 | Firsts | A neural network with motor-turned memory (Mark I) |
| FACT-009 | 1965 | Firsts | The first expert system hunted for life on Mars (DENDRAL) |
| FACT-010 | 1966 | Surprises | Users fell for a keyword trick (ELIZA) |
| FACT-011 | 1969 | People | The book that drew the line at one layer (Minsky–Papert) |
| FACT-012 | 1972 | People | Search engines run on her 1972 idea (Spärck Jones IDF) |
| FACT-013 | 1973 | People | AI froze twice (Lighthill 1973; Lisp collapse 1987) |
| FACT-014 | 1976 | Maths & AI | The first proof too big to check by hand (four-colour) |
| FACT-015 | 1988 | Surprises | Hard thinking is easy; easy moving is hard (Moravec) |
| FACT-016 | 1992 | Firsts | Self-play reached pro level in 1992 (TD-Gammon) |
| FACT-017 | 1997 | Surprises | Kasparov mistook a bug for genius (Deep Blue Game 1) |
| FACT-018 | 1998 | People | Neural nets read America's cheques in the 1990s (LeCun) |
| FACT-019 | 2007 | Maths & AI | Checkers: champion, then solved (Chinook) |
| FACT-020 | 2011 | Surprises | The quiz machine that answered 'Toronto' (Watson) |
| FACT-021 | 2012 | People | Dropout came from a bank queue (Hinton) |
| FACT-022 | 2012 | People | AlexNet was split across two gaming cards |
| FACT-023 | 2014 | Surprises | The Turing test 'pass' that wasn't (Eugene Goostman) |
| FACT-024 | 2014 | Maths & AI | 99% certain wasn't certain enough (Kepler/Flyspeck) |
| FACT-025 | 2015 | Records | The dataset that fed deep learning (ImageNet 14.2M) |
| FACT-026 | 2015 | Records | The year a machine out-saw the human line (ResNet 3.57%) |
| FACT-027 | 2016 | Surprises | Two one-in-ten-thousand moves, one match (Move 37/78) |
| FACT-028 | 2016 | Records | More Go positions than atoms (10^170 vs 10^80) |
| FACT-029 | 2016 | Maths & AI | A 200-terabyte proof (Boolean Pythagorean triples) |
| FACT-030 | 2017 | Surprises | Named after a Beatles song, on a deadline (Transformer title) |
| FACT-031 | 2017 | Records | Blank slate to 100–0 in three days (AlphaGo Zero) |
| FACT-032 | 2018 | Records | Compute grew faster than Moore's Law (Epoch) |
| FACT-033 | 2018 | Surprises | A portrait of nobody sold for $432,500 (Belamy) |
| FACT-034 | 2021 | Records | A trillion parameters, mostly idle (Switch sparse) |
| FACT-035 | 2021 | Maths & AI | The machine that guesses formulas (Ramanujan Machine) |
| FACT-036 | 2022 | Records | 1,600-fold growth in four years (parameter ladder) |
| FACT-037 | 2022 | Maths & AI | AI beat Strassen's 1969 record (AlphaTensor 47) |
| FACT-038 | 2023 | Records | The model whose size is a secret (GPT-4 undisclosed) |
| FACT-039 | 2024 | People | Two Nobel Prizes in two days |
| FACT-040 | 2025 | Maths & AI | A library of 230,000 checked theorems (Mathlib) |

**Record schema** (mirrors `ai-breakthroughs.json`, adapted for facts):

```json
{
  "id": "FACT-###",            // chronological, FACT-001..
  "year": 1943,                // int, sorting year
  "date": "1943",              // display date (exact where known)
  "category": "firsts",        // firsts | people | records | maths-ai | surprises
  "title": "…",
  "fact": "1–2 sentences, plain English",
  "credit": ["Name", …],       // people/orgs by name
  "organisation": "…",
  "why_interesting": "one line",
  "banzai_line": "16–19 words, no digits",
  "numbers": [{"label": "…", "value": "…", "source_ref": "source|corroborating_source|additional_sources[n]"}],
  "source": {"title": "…", "publisher": "…", "year": 1943, "url": "https://…", "primary": true},
  "corroborating_source": {…},        // optional; required where the claim is contested
  "additional_sources": [{…}],        // optional
  "caveats": "…"                       // optional; contested/qualified claims carry it
}
```

**Sourcing bar (deliberate difference from Breakthroughs, to be stated in the section
intro):** every fact carries at least one primary or authoritative source, read directly;
contested or folklore-adjacent claims carry a corroborating source and a caveat.
Breakthroughs keep their stricter two-source bar; Facts are shorter claims held to
primary-source verification plus the numbers whitelist (R33c). Numbers are never
estimated into existence: computed figures (e.g. the 1,600-fold ladder ratio) are
labelled "computed" with both inputs sourced.

**Overlap with Breakthroughs:** facts deliberately use distinct angles from the 25
milestone records (e.g. AlexNet's two-GPU hardware split vs AI-004's milestone framing;
Deep Blue's Game 1 bug vs AI-003; AlphaGo Zero's 4-TPU/4.9M-games record vs AI-007).
No fact restates a milestone record; where a fact touches one, the card cross-links it
("Related milestone: AI-003") with the spec §5 label "related milestone, not a proof" —
link only, never counted.

---

## 2. Section design — "AI/SI Facts" view

### 2.1 Placement and navigation

- New nav tab immediately after AI/SI Breakthroughs:
  `<button class="tab" role="tab" aria-selected="false" data-view="facts">AI/SI Facts</button>`
- New section after `#view-ai`, before `<footer>`:
  `<section class="view" id="view-facts" aria-label="AI/SI Facts">`.
  `showView` is generic (`getElementById('view-'+name)`), so `#view=facts` deep-links
  work with no JS list edit. Add a `#fact=FACT-###` hash route mirroring `#ai=`
  (view + scroll-to-card) in the hash parser at staging.
- **Staging note (R18 region):** `test_prototype.py` extracts
  `_ai_region = _region('id="view-ai"', "<footer>")`. Inserting `view-facts` after
  `view-ai` would swallow Facts into the R18 region. At staging, change the R18 region
  end marker to `id="view-facts"` and extract `_facts_region = _region('id="view-facts"', "<footer>")`
  for R33. FACT ids (`FACT-\d{3}`) never match R18's `AI-\d{3}` segregation regex, but
  the region change keeps both guards scoped to their own sections.
- The extra tab joins the mobile tab strip; the Increment 3 fade cue covers overflow.
  No horizontal scroll at 390px (verify in live check).

### 2.2 Header, intro, derived strip

- Header mirrors Breakthroughs: Banzai avatar + `<h2>AI/SI Facts</h2>`.
- Intro copy (draft, Jake's voice rules apply — plain English):

  > **AI/SI Facts — interesting, sourced, and labelled.** Short facts about artificial
  > intelligence: what happened, when, who did it, and where we read it. Every fact
  > names its source, and every number in a fact comes from that source — where a
  > famous claim turned out to be folklore, the fact says so. These are documented
  > facts, not proofs, and nothing here is counted in MATHNET's proof collection.
  > Banzai introduces each fact in his own words; the fact and its sources sit below.

- **Derived strip** under the intro (same honesty rules as the Established status bar;
  every figure recomputed from `ai-facts.json` at build time, emitted with data
  attributes for R33f):

  | Cell | Derivation |
  |---|---|
  | **Facts** | `len(entries)` |
  | **Span** | `min(year) – max(year)` |
  | **By category** | counts per `category` in enum order (Firsts · People · Records · Maths & AI · Surprises) |
  | **People credited** | count of distinct `credit` strings |
  | **Latest fact** | entry with max `(year, id)` — year + short title, links to its card |

  Worked example from this draft (computed at prep time): **40 facts · 1943–2025 ·
  Firsts 9 · People 7 · Records 8 · Maths & AI 8 · Surprises 8 · 94 people credited ·
  latest: 2025, a library of 230,000 checked theorems**. Standing line under the strip:
  "Counts are computed from the facts below. Facts are documented history, not proofs —
  nothing here is counted in MATHNET's proof collection."

### 2.3 Category filter chips

- Chip row under the strip: **All** + the five categories, each chip showing its derived
  count (`Firsts (9)`). Reuse the `.chips`/`.chip` styling family from `cycle20.css`;
  active chip gets the filled state; counts come from the same computed dict as the
  strip (single source).
- Behaviour: client-side filter only — clicking a chip hides non-matching cards
  (`data-category` on each card), "All" restores. No rebuild, no hash change (or
  `#view=facts` preserved). Keyboard: chips are `<button>`s with `aria-pressed`.
- R33g asserts chip set == categories present in data and each chip count == recomputed
  category count (R15-style parity, so a renamed category cannot silently empty a filter).

### 2.4 Fact cards

Mirror `_ai_card` structure with `fact-` classes (generator: `_fact_card` beside
`_ai_card`):

- `<article class="fact-card" id="fact-FACT-001" data-category="firsts">`
- Year badge + `<h3>{year} — {title}</h3>`
- Banzai row: avatar + speech bubble with `banzai_line` verbatim (facts below the
  bubble, per Jake's Breakthroughs presentation rule)
- Fact text; credit line (`credit` joined + organisation)
- **Why it's interesting.** line
- Numbers list: label + value + "Source: …" anchor link (reuse `_ai_src_tag`/
  `_ai_src_anchor` pattern with `fact-src-{id}-…` anchors)
- Category chip (`Firsts` / `People` / `Records` / `Maths & AI` / `Surprises`)
- Caveats block ("Worth knowing.") where present
- Sources block: Source (primary marked) + corroborating/additional where present
- Deep link: "Link to this fact" → `#fact=FACT-001`
- Related-milestone cross-link where a Breakthroughs record covers the same event
  (FACT-017→AI-003 Deep Blue, FACT-022→AI-004 AlexNet, FACT-027/031→AI-007 AlphaGo,
  FACT-030→AI-008 Transformer, FACT-039→AI-012 AlphaFold 2): label "Related milestone,
  not a proof" per spec §5; links only.

### 2.5 Rendering notes

- Generator loads `model/ai-facts.json` beside `ai-breakthroughs.json`, refuses to
  build on incomplete data (mirror the `_ai` completeness assert).
- Cards render in data order (chronological); the filter never reorders.
- No proof iconography, no "verified" wording anywhere in the view (R33d reuses R18's
  banned phrases). Light/dark contrast: category chips join the R24 pair list at staging.
- Mobile: strip wraps to two rows; chips wrap; cards single-column (same as ai-cards).

---

## 3. Guard spec — proposed R33 (AI/SI Facts guards)

Numbering: R31 is taken by Increment 3 (Batch A); the Breakthroughs facts bar is
proposed as R32 in `breakthroughs-expansion-prep.md` §3.3 (its "R31" label predates
Increment 3 claiming the number — renumber at staging). Facts guard = **R33**.

- **R33a — schema:** required fields present/non-empty (`id, year, date, category,
  title, fact, credit, why_interesting, banzai_line, numbers, source`); `category` in
  enum `{firsts, people, records, maths-ai, surprises}`; ids match `FACT-\d{3}`,
  unique; years ints, chronological non-decreasing, 1900–2100.
- **R33b — sources:** `source.url` starts with http(s); corroborating URL (if present)
  distinct from source; every `numbers[].source_ref` resolves to a present source
  (`source`, `corroborating_source`, or `additional_sources[n]` in range); every number
  has non-empty label and value.
- **R33c — numbers whitelist (the anti-folklore rule):** every digit token
  (`\d[\d,.]*`, trailing punctuation stripped, exact-token match as in R18) in `title`,
  `fact`, `why_interesting` and `caveats` must appear among the tokens of `numbers`
  labels+values, the `date` field, or the `year`. `banzai_line` must be digit-free and
  16–19 words. (Prep-time script implementing exactly this rule passes on the draft:
  0 violations across 40 records.)
- **R33d — segregation:** no `FACT-\d{3}` outside `#view-facts`; no `MN-…-\d{6}` ids
  inside it; canonical model never references a FACT id; banned phrases ("verified
  proof", "lean-verified", "mathnet-verified") absent; intro disclaimer ("documented
  facts, not proofs" — final wording pinned at staging) present; proof counts computed
  from `mathnet-model-v1.json` alone (extends R18f).
- **R33e — rendering:** rendered fact cards == data count; each card's bubble ==
  `banzai_line` verbatim; avatar present on every card; category chip rendered with the
  enum label; caveats rendered where present; every source URL present as an `href` on
  its card; each card carries `data-category` equal to its record's category.
- **R33f — strip recompute:** recompute total, span, per-category counts,
  people-credited count and latest fact from `ai-facts.json`; assert equality with the
  rendered strip's data attributes; latest-fact link resolves to a rendered card.
- **R33g — filter parity:** chip categories == set of categories in data; each chip's
  count == recomputed category count; "All" count == total.

**Break-proofs (each must fail R33 alone):**
1. Insert an unsourced digit ("42") into a fact's text → R33c fails.
2. Hand-edit the rendered strip total → R33f fails.
3. Rename one record's category in a mutated JSON copy without rebuilding → R33g fails
   (chip count mismatch).
4. Blank a record's `source.url` → R33b fails.
5. (Bonus, mirrors R18) Strip "not proofs" from the intro → R33d fails.

---

## 4. Staging checklist (for the staging increment)

1. Copy `cycle24-work/ai-facts.json` → `model/ai-facts.json`; re-run the R33c script.
2. Generator: load + completeness assert; `_fact_card`; strip computation (single
   computed dict feeding strip + chips); nav tab; `#fact=` hash route; CSS `fact-`
   classes (reuse ai-card styles where possible); R24 pairs for category chips.
3. Tests: R33a–g in `test_prototype.py`; R18 region end marker → `id="view-facts"`;
   break-proof script `break_r33.py` (5 mutations above).
4. Pack: full JSON of all 40 records (new file — full, not diff), generator/test diffs,
   break-proof results, PRE-FLIGHT verbatim.
5. Live check: tab reachable at 390px, chips filter correctly, strip figures match,
   deep link `#fact=FACT-017` lands on the Deep Blue card, dark mode legible.

---

## 5. Dropped / corrected candidates (folklore log)

Dropped as facts (kept out of the 40; several survive as caveats):

- **"Deep Blue's Game 2 move was a bug"** — folklore: the bug was Game 1, move 44;
  Game 2's moves were genuine (FACT-017 states it correctly).
- **"Chinook beat Tinsley"** — false: Chinook lost in 1992, took the 1994 title on
  Tinsley's withdrawal (FACT-019 caveat).
- **"GPT-4 has ~1.7–1.8T parameters"** — unconfirmed leaks; OpenAI withholds the size
  (FACT-038 is the verified version).
- **"AI compute doubles every 6 months" as a law** — scoped/corrected version only
  (FACT-032 + caveat).
- **"ImageNet's 2009 paper introduced 14M images"** — misdated; 14.2M is Aug 2014
  (FACT-025 caveat).
- **"More Go games than atoms"** — conflates games with positions (FACT-028 corrects it).
- **"Training one AI model emitted 284t CO₂"** — that figure was a neural-architecture
  search, revised down 88× by Patterson et al.; dropped (sourced GPT-3 estimate is a
  reserve below).
- **"Samuel coined 'machine learning'" (absolute)** — labelled, not asserted (FACT-007).
- **"Samuel's program beat a champion"** — outran the record; dropped (FACT-007 caveat).
- **"Minsky & Papert proved neural nets can't do XOR"** — overbroad; theorems concern
  single-layer/limited-order perceptrons (FACT-011).
- **"Mark I demonstrated in 1958"** — 1958 was an IBM 704 simulation (FACT-008 caveat).
- **"Logic Theorist ran at Dartmouth in 1956"** — specified + hand-simulated there;
  machine proofs 1957 (FACT-006 caveat).
- **"SNARC used 3,000 vacuum tubes"** — disputed (~300 by closer accounts); dropped.
- **Fifth Generation "$850M" budget** — pledge folklore; verified spend ≈¥54B (reserve
  record uses the verified figure).
- **"AlexNet cut error 26%→15.3% year-on-year"** — 26.2% was the same-year runner-up
  (FACT-022 states it correctly).
- **Sophia "first robot citizen"** — announcement documented, legal rights not; held.
- **"AI wrote a novel that passed a literary prize round"** — ~80% human-written; held
  as co-writing only.
- **Stockfish "800 Elo above Carlsen"** — separate rating pools, no shared games; dropped.
- **"First AI PhD"** — no authoritative source; dropped.

**Verified reserves (ready to swap in or grow the section; sources in cluster reports):**
Shakey (1966–72, SRI); Turing 1936 universal machine; STUDENT (Bobrow 1964); MYCIN
(69% blinded evaluation); Feigenbaum/DENDRAL Turing Award 1994; Fifth Generation
(¥54B verified spend); 2023 pause letter (27,565 signatures at 5 May 2023 PDF);
Libratus poker (120,000 hands, $1,766,250); esports double (OpenAI Five + AlphaStar
2019); Schur number five (2PB proof); knot-theory ML (Nature 2021); LLaMA-13B beats
GPT-3; MT-NLG 530B dense record; MNIST 60,000/10,000; The Pile 825 GiB; GPT-3 carbon
estimate (1,287 MWh / 552 tCO₂e, labelled estimate); "stochastic parrots" (2021);
uncanny valley (Mori 1970, labelled hypothesis); Tesler's theorem (via Hofstadter 1979).

---

## 6. Source hygiene notes

- Two Nature URLs returned by search carried session parameters
  (`?error=cookies_not_supported&code=…`); the draft uses the canonical article URLs
  (`https://www.nature.com/articles/s41586-022-05172-4`,
  `…/s41586-021-04086-x` for the knot-theory reserve) — same articles, parameters
  stripped. Re-verify both resolve at staging.
- AlphaGo Zero's DeepMind blog was first returned on an appspot mirror; the draft uses
  the canonical `https://deepmind.google/blog/alphago-zero-starting-from-scratch/`
  (returned by a follow-up search).
- Norvig's atoms URL retains its `?ref=hackernoon.com` parameter as returned; harmless,
  may be stripped at staging after a live check.
- Wikipedia is the cited source for five facts (Turochamp, Perceptrons book, Moravec,
  Attention title, AI winter corroboration) where it is the accessible authoritative
  reference quoting the primary text; each such record's `primary` flag is `false`, and
  staging may upgrade any of them to the underlying primary text without changing the
  fact.
- The GPT-2/GPT-3/GPT-4 PDFs were rate-limited (HTTP 429) during research and not
  retried; those figures were verified from the papers' own text in search results plus
  arXiv abstract pages that did open (FACT-036/038). Staging should re-open the three
  PDFs once, as a belt-and-braces check.
