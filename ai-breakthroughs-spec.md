# AI/SI Breakthroughs — section design spec

**Status:** design spec for the integration agent. Data: `model/ai-breakthroughs.json` (14 entries, AI-001…AI-014).
**Directive:** Jake, 6 Dec 2026 — MATHNET gets a place for the most important AI/SI breakthroughs. Addition same day: every entry gets a Banzai speech bubble.

---

## 1. Framing (the truth bar)

Breakthroughs are **documented results and milestones, not proofs**. The section must never present them as MATHNET-verified proofs, never use Lean/verification language about them, and never let them touch the proof collection's counts, graph, or verification surfaces.

Every entry carries:

- what happened (precise, dated, 2–3 sentences),
- why it matters (1–2 sentences, no hype),
- who did it (people credited by name + organisation),
- a primary source (paper/report/archive with a real URL),
- at least one independent corroborating source (reputable coverage or a second primary document),
- an honest status: `peer-reviewed` / `preprint` / `industry report` / `competition result`,
- key numbers only where read in a named source (`source_ref` points at the source object),
- caveats wherever a famous claim is contested or was later qualified,
- a `banzai_line`: one short presentational line in Banzai's voice (see §4.3). Narration only — never a source of facts.

## 2. Data file: `model/ai-breakthroughs.json`

A JSON array, chronologically ordered by `year` (stable within a year). Separate from `model/mathnet-model-v1.json`; the generator reads it **only** for this section.

### 2.1 Entry schema

| Field | Type | Notes |
|---|---|---|
| `id` | string | `AI-001`… pattern `AI-\d{3}`, unique, never reused |
| `year` | integer | Year of the breakthrough event (paper/competition), 1900–2100 |
| `title` | string | Plain-language title |
| `people` | array of strings | Credited by name. Full author lists are kept even for large teams (e.g. GPT-3's 31 authors); the UI truncates display (see §4.4) |
| `organisation` | string | Lab/institution, with qualifiers where needed |
| `what_happened` | string | 2–3 precise sentences |
| `why_it_matters` | string | 1–2 sentences, no hype |
| `banzai_line` | string | One line, ≤ ~20 words, Banzai's voice. Strictly consistent with the entry's verified facts; introduces no new claims; contains **no digits** unless the same number appears in the entry's sourced `key_numbers` (v1 lines contain no digits at all) |
| `key_numbers` | array | Items `{label, value, source_ref}`. Every number must have been read in the source named by `source_ref` |
| `status` | enum | `peer-reviewed` \| `preprint` \| `industry report` \| `competition result` — the principal evidence type for the milestone claim |
| `primary_source` | object | `{title, authors, venue, year, url}` — real URL, opened or taken verbatim from search results during research |
| `corroborating_source` | object | `{title, publisher, url}` — independent coverage or a second primary document (the entry says which, in `caveats`, where it is not independent) |
| `additional_sources` | array (optional) | `{title, publisher, url}` — extra sources a `key_numbers` item or caveat relies on |
| `caveats` | string or `null` | Contested/qualified aspects; dual-nature entries (e.g. competition win documented in a peer-reviewed paper) explain their status here with a "Status note:" prefix |

### 2.2 `source_ref` values

`primary_source`, `corroborating_source`, or `additional_sources[i]` (0-based index into that entry's `additional_sources`). Every `key_numbers` item must resolve to a real source object in the same entry.

### 2.3 Status definitions (shown to readers via chip tooltip/legend)

- **Peer-reviewed** — the milestone is documented in a paper that passed peer review (journal or conference).
- **Preprint** — public manuscript not peer-reviewed at the cited venue.
- **Industry report** — a company/lab report without journal or conference peer review. (No v1 entry uses this; the enum value is reserved.)
- **Competition result** — the outcome of an organised benchmark, match, or blind assessment.

Dual-nature entries (AlexNet, AlphaGo, AlphaFold 2) keep a single enum value for the principal evidence and state both facts in the card text/caveats. The status chip must never be worded as "verified".

## 3. Section placement and intro copy

- **Nav label:** `AI/SI Breakthroughs` — its own top-level section/view, sibling to (never inside) the proof surfaces: Mathematical Universe, Explore, Proof Journey, Lean Verification Centre.
- The section header carries the Banzai avatar beside the title (same asset as the cards, §4.3).
- **Intro copy (use verbatim, or keep its meaning intact if edited):**

> **AI/SI Breakthroughs — documented milestones, not proofs.**
> This section records turning points in artificial intelligence: what happened, who did it, and the sources that document it. These are historical and scientific milestones, not mathematical proofs, and MATHNET does not verify them the way it verifies proofs. Every entry names its primary source and an independent corroborating source, and states plainly whether the work was peer-reviewed, a preprint, an industry report, or a competition result. Where a famous claim is contested or was later qualified, the entry says so. MATHNET's proof collection — the theorems checked in Lean — is separate, and nothing here affects it. Banzai introduces each breakthrough in his own words; the facts sit below his speech bubble, with their sources.

- "SI" is Jake's term (synthetic/artificial intelligence). The section makes no claim about consciousness or sentience; if a glossary line is added later, it must say so.

## 4. Timeline layout and card design

### 4.1 Timeline

- Chronological vertical timeline, oldest at top (1958 → 2022 in v1). A year rail/marker per card.
- Optional era groupings (e.g. "Foundations", "Deep learning takes off", "The Transformer era") may be added as sub-headings, but card order must stay strictly chronological.
- No search/filter in v1 (14 cards); if filters are added later they filter only within this section.

### 4.2 Card anatomy (top to bottom)

1. **Year + title** (e.g. `2012 — AlexNet wins ImageNet: deep learning takes computer vision`).
2. **Banzai row** (§4.3): avatar + speech bubble with `banzai_line`.
3. **People + organisation line** (names credited; see §4.4 for long lists).
4. **What happened** paragraph.
5. **Why it matters** paragraph (visually distinct label, e.g. "Why it matters").
6. **Key numbers** table/list: label → value, each with a small source tag linking to the source named by `source_ref` (e.g. "Source: primary paper").
7. **Status chip** (peer-reviewed / preprint / industry report / competition result) with the §2.3 definitions available (tooltip or legend under the intro).
8. **Caveats box** (shown whenever `caveats` is non-null; label e.g. "Worth knowing" — never hidden behind a toggle in v1).
9. **Sources**: Primary source (title, authors, venue, year, link) · Corroborating source (title, publisher, link) · Further sources (`additional_sources`, if any).

### 4.3 Banzai speech bubble

- **Asset:** `model/assets/banzai-avatar.webp`, embedded as base64 by the integration agent (same treatment as other app imagery). Small square/rounded frame — **no circle crop**.
- **Layout:** avatar on the left of the bubble (or above-left on narrow screens), bubble to its right with a CSS tail pointing at the avatar. The Banzai row sits **above** the factual card body.
- **Content:** exactly the entry's `banzai_line` — plain, punchy, a bit playful, layman's terms, mascot-narrator voice ("This is the one that taught machines to see.").
- **Separation rule:** what/why/numbers/sources/status/caveats stay **outside** the bubble. The bubble is narration; the card body is evidence. The bubble must not be styled like a citation, verdict, or proof badge, and must carry no "verified" language.
- **Accessibility:** avatar `alt` text "Banzai, the MATHNET mascot"; bubble text is real text (not baked into an image). On narrow viewports the bubble stacks under the avatar with the tail pointing up.

### 4.4 People display

- Show all names when ≤ 8. For longer lists show the first 6 names + "and N others" with the full list available (expandable or in the Primary source line, whose `authors` field carries the complete list). Never drop credit silently.

### 4.5 Visual distinction from proof pages

- Breakthrough cards use their own chip style/labels ("Documented milestone" family), distinct from proof badges. No Lean/verified-proof iconography, no MN- identifiers, no proof-journey styling.

## 5. Segregation rules (hard)

- Separate JSON (`model/ai-breakthroughs.json`); breakthrough data never enters `mathnet-model-v1.json` collections.
- Breakthrough entries are **never** counted in hero/footer theorem, proof, formal-proof, or verification-run counts.
- No AI- ids in the Mathematical Universe graph, Explore proof cards, Proof Journey, Lean Verification Centre, or proof search results.
- No "verified proof", "Lean-verified", "MATHNET-verified", or "theorem" language applied to breakthroughs anywhere in the section's rendering or data.
- The Research Lab (unrefereed preprints, R17) is a different section again; breakthroughs document published world results only. Jake's own work never appears in this section. The Grokking entry (AI-013) documents Power et al.'s phenomenon, not Jake's paper.
- Cross-links between a breakthrough and a proof page, if ever added, must be labelled "related milestone, not a proof". None in v1.
- R2 (NQE quarantine) is unaffected; breakthrough entries must not reference NQE 8.7.

## 6. Guard spec R18 (for the integration agent to implement)

Fail the build if any check fails:

- **R18a** — `ai-breakthroughs.json` parses as a JSON array; every entry has all required fields (§2.1) present and non-empty (`caveats` may be `null`, never missing; `additional_sources` optional).
- **R18b** — every entry has `primary_source.url` and `corroborating_source.url`, both http(s), and distinct from each other.
- **R18c** — every `status` is in the §2.3 enum.
- **R18d** — every `key_numbers` item has non-empty `label` and `value`, and a `source_ref` resolving to `primary_source`, `corroborating_source`, or a valid `additional_sources[i]` in the same entry.
- **R18e** — ids match `^AI-\d{3}$`, are unique, and years are integers in 1900–2100, nondecreasing in file order.
- **R18f** — segregation: no `AI-` ids appear in the canonical model's collections or in the generated Universe/Explore/Journey/Lean Centre data; all proof counts in generated HTML are computed from `mathnet-model-v1.json` alone.
- **R18g** — language: the rendered breakthrough section contains none of "verified proof", "Lean-verified", "MATHNET-verified" (case-insensitive), and contains the §3 intro disclaimer (match on the phrase "documented milestones, not proofs").
- **R18h** — Banzai: every entry has a non-empty `banzai_line`; the line contains no digit sequence unless that same number appears in the entry's `key_numbers` values/labels; the line is ≤ 25 words (editorial cap ~20, guard allows slack); the rendered bubble text equals `banzai_line` exactly.
- **R18i** — every rendered card shows its status chip and, where `caveats` is non-null, the caveats text.

## 7. Adding entries later

Same bar as v1, no exceptions:

1. **Two-source rule:** a primary source with a real URL **and** at least one independent corroborating source (or a second primary document, labelled as such in `caveats`).
2. **Numbers quote-checked** from sources actually opened; each `key_numbers` item carries a resolving `source_ref`. No number from memory or from an unread snippet.
3. **Honest status** per §2.3; dual-nature entries get a "Status note:" in `caveats`. If a preprint later publishes peer-reviewed, update `status`/`primary_source` and note the change in `caveats`.
4. **Caveat required** for any contested or later-qualified claim.
5. **Banzai line:** ≤ ~20 words, mascot voice, strictly consistent with the entry's sourced facts, no new claims, no digits unless the same number is in `key_numbers`. If a line would need an unsourced claim, make it purely presentational.
6. **Insertion:** chronological position; new id is the next unused `AI-NNN` (ids are never reused or renumbered). Update §8 if a previously excluded candidate is promoted.
7. Run R18 before shipping; breakthrough additions never trigger proof-count changes.

## 8. Excluded candidates (v1) and why

| Candidate | Reason |
|---|---|
| Dartmouth Workshop, 1956 | A founding meeting/proposal with no single documented result; the Perceptron (1958) is the stronger documented breakthrough. Revisit only if the section later admits non-result milestones. |
| LeNet-5 / CNNs (LeCun et al., 1998) | Genuinely important; excluded for space (cap 14) because AlexNet marks the CNN breakthrough at scale. **First candidate for addition.** |
| LSTM (Hochreiter & Schmidhuber, 1997) | Important; space. |
| ResNet (He et al., 2015) | Important architecture; space — AlexNet and the Transformer carry the architecture story in v1. |
| Seq2Seq (Sutskever, Vinyals & Le, 2014) | Co-won the NeurIPS 2024 Test of Time Award with GANs; space. Strong future candidate. |
| ELMo (2018) | Superseded by BERT within the same year. |
| GPT-2 (2019) | A stepping stone; GPT-3 is the scaling breakthrough. |
| AlphaZero (2017) | Generalisation of AlphaGo's approach; future candidate (AlphaGo's caveats note the lineage via the 74-game record). |
| Kaplan scaling laws (2020) | Future candidate; GPT-3 carries the scaling story in v1. |
| Chinchilla scaling laws (2022) | Important correction to scaling practice; space. Future candidate. |
| Chain-of-thought prompting (2022) | Influential prompting method; space, and its "emergence" framing is contested — would need careful caveats. |
| ChatGPT (2022) | A product launch without a research paper or published primary numbers; its documented method is InstructGPT (AI-014), which references the launch. |
| DALL·E / Stable Diffusion (2021–2022) | Products built on diffusion and CLIP; DDPM (AI-011) is the documented result. |
| ImageNet dataset itself (2009) | Folded into the AlexNet entry's context. |
| DQN / Atari (2013–2015) | Important RL milestone; space. |

## 9. Open questions

1. **Non-paper milestones:** should the section ever admit documented events without a research result (Dartmouth 1956, the ChatGPT launch) under a separate status? v1 says no — results with primary documents only.
2. **Field tags:** add per-entry field tags (vision / language / games / science) for future filtering? Deferred until the section grows past ~20 entries.
3. **Images:** v1 cards are text + Banzai avatar only (no copyrighted photos). Any future imagery needs a licence check per image.
4. **Deep links:** proposed fragment format `#ai=AI-001` for linking to a card; integration agent to confirm against the app's existing hash scheme (Cycle 19 adds URL hash deep-linking).
5. **Citation counts:** include only where a source states them (e.g. GANs ">85,000 by Nov 2024"); no live counts that drift.
6. **Review cadence:** re-check statuses when a cited preprint publishes, and re-verify URLs periodically; dead links get replaced with an archived equivalent plus a caveat note, never silently dropped.
7. **SI glossary line:** whether "SI" needs a one-line definition in the intro (see §3). Jake's call.

---

*Research basis: every URL in `ai-breakthroughs.json` was opened with `browser.open` or taken verbatim from `browser.search` results during research on 6 Dec 2026, and every `key_numbers` figure was read in the source its `source_ref` names. Figures that could not be verified in an opened source were omitted rather than estimated (see report).*
