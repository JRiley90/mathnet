# MATHNET — Stage 1: Research & Feasibility

> **ERRATUM — 5 December 2026 (audit correction, D1).** The "Five evidence dimensions" list in the Scope section below — (1) mathematical maturity, (2) proof ancestry, (3) AI discovery, (4) formal verification, (5) human verification — is **superseded**. The authoritative five evidence dimensions are frozen specification §3.3: (1) established proof in recognised literature, (2) peer-reviewed publication, (3) formal Lean verification, (4) independent reproduction, (5) AI contribution to discovery or formalisation. The specification is authoritative; the prototype follows §3.3. This file is otherwise unchanged — the erratum corrects the record, it does not change the specification.

**Project:** MATHNET — Global Mathematical Intelligence Network (living map of mathematical knowledge: proof repository, knowledge graph, progressive learning, Lean verification, AI research lab)
**Owner:** Jake Riley (UK) · **Operator:** Muse · **Creative engine:** Gemini
**Date:** 5 December 2026
**Status:** Stage 1 research only. £0 spend. Nothing purchased, nothing published.
**Spec freeze:** 5 December 2026 ~4:42pm (Jake) — no further feature expansion; this file is finished as it stands.

## Scope — read this first

### Proven-only (scope correction, Jake, 5 Dec 2026 ~4:38pm)
MATHNET is **only for proven mathematical proofs**. Open problems, conjectures and unproven claims are **out** as content — including Riemann hypothesis, P vs NP, Birch–Swinnerton-Dyer, Hodge, Navier–Stokes and all other Frontier/conjecture material. If a record cannot be shown as proven, it does not go in.

Consequence for this file: any conjecture/open-problem dataset or feature has been dropped from the recommended scope. Datasets below are assessed only for their proven, traceable content (e.g. arXiv metadata and links, not the unproven claims inside preprints; OEIS entries only where the stated result is established).

### Established ≠ Lean-formalised (final clarification, Jake, 5 Dec 2026 ~4:39pm)
The main MATHNET collection must contain established mathematical results with traceable proofs, but **do NOT require every established theorem to already have a Lean formalisation to qualify** — a theorem can be mathematically established without being Lean-verified. **Credibility and provenance take priority over database size: a small, fully traceable collection beats a large, unverified one.**

### Differentiation — credibility first
Mathematical maturity, proof ancestry, AI discovery and formal verification are what give MATHNET its identity — not collecting every proof available. Credibility first; the futuristic interface is the window into something genuinely valuable.

### Five evidence dimensions (per MATHNET brief)
Each record should be assessed on: (1) mathematical maturity, (2) proof ancestry, (3) AI discovery, (4) formal verification, (5) human verification. A record that fails provenance on any dimension is labelled as such, not upgraded.

### Proof Ancestry Timeline (Jake, 5 Dec 2026 ~4:40pm)
MATHNET proof pages must include a Proof Ancestry Timeline: definitions, lemmas and earlier theorems it depends on, in the order established, with dates/authors/sources where traceable; **no invented links, no guessed dates; unknown stated plainly**.

### AI discovery — Jake's exact three-way split (verbatim, 5 Dec 2026 ~4:40pm)
These are fundamentally different achievements — never conflate them:

- AI discovery: the AI genuinely helped establish a previously unknown mathematical result.
- AI formalisation: the AI translated an existing mathematical result or proof into a formal system.
- AI verification: the AI system independently checked an existing formal proof or result.

**Never imply AI formalisation of an existing theorem constitutes discovery of a new theorem.**

## Verdict in one paragraph

Feasible at £0 as a small, static-first, proven-only prototype — and **not** feasible at £0 as a large live Lean-checking service or a comprehensive rival to Mathlib/arXiv. The free building blocks are real (Mathlib under Apache 2.0, CC0 arXiv metadata, CC0 Wikidata, CC BY-SA OEIS/zbMATH/ProofWiki, free static hosting), but a live Lean server, a large graph database and any AI inference all hit paid limits quickly. The credible path is: start with a hand-curated, fully sourced seed collection (tens, not thousands, of theorems), each with a Proof Ancestry Timeline and an explicit verification status (Lean-verified / human-proven, not Lean-formalised / unverified), hosted statically for £0, with Lean checking done locally/offline and recorded as evidence — not claimed live.

---

## 1. Competitor audit — real platforms only

### 1.1 Mathlib / Lean 4 community — the formal-proof benchmark
- **What it is:** Mathlib is the community-maintained, open-source unified library of formalised mathematics for the Lean theorem prover; "the largest single library of formalized mathematics in any proof assistant" and "every definition, theorem, and proof in Mathlib is machine-checked by Lean's kernel". Source: https://aiwiki.ai/wiki/mathlib
- **Scale (snapshot, not a fixed fact):** the project's statistics page was reported as roughly 280,000 theorems, 133,000 definitions and 772 contributors across more than 2 million lines of Lean code (2026); a separate reading on 22 Nov 2026 listed 142,131 definitions, 296,355 theorems and 772 contributors. Sources: https://aiwiki.ai/wiki/mathlib ; https://www.contentlora.com/wiki/lean-and-mathlib
- **Licence:** Apache License 2.0. Source: https://github.com/leanprover-community/mathlib4
- **What it does well:** machine-checked correctness at scale; a single monolithic library so parts combine; the de facto training corpus/target for AI proof generation.
- **What it does not do:** it is a Lean code library, not a human-readable knowledge graph, not a progressive learning path, and not a provenance/ancestry display. A theorem's informal history, its human proof, and its dependency story are not its job.
- **MATHNET gap vs Mathlib:** MATHNET does not compete on theorem count. It adds the human layer Mathlib lacks — ancestry, maturity, plain-language explanation, learning progression — and records Lean status as *one* evidence dimension, not the entry ticket.

### 1.2 arXiv — the preprint record
- **What it is:** preprint server; programmatic search via the public API at `export.arxiv.org/api/query`, returning Atom XML metadata (title, authors, abstract, categories, links). No key is needed; terms ask for no more than one request every three seconds. Sources: https://www.aipotluck.org/product/arxiv-api ; https://info.arxiv.org/help/api/tou.html (via search result)
- **What it does well:** near-complete, fast record of new mathematics; citable identifiers.
- **What it does not do:** it does **not** verify correctness. A preprint is a claim, not a proof, until refereed/reproduced. Under the proven-only scope, arXiv is a *source of leads and citations*, never a source of "proven" status by itself.
- **Licence (critical):** descriptive metadata is CC0 1.0 and may be stored/reused; e-prints themselves are **not** freely redistributable — redistribution needs the copyright holder's permission, and hosting/serving e-prints is prohibited unless a permissive licence allows it. Link to papers; do not mirror PDFs. Sources: https://scispace.com/guides/arxiv-api ; https://casrai.org/guides/arxiv-api ; https://github.com/drqedwards/arxiv-docs/blob/HEAD/source/help/api/tou.md

### 1.3 Wolfram MathWorld + Wolfram|Alpha — the curated reference / computation engine
- **MathWorld:** online mathematics encyclopaedia published by Wolfram, described as "more than 13,000 detailed entries". Source: http://licitpro.fr/en/resource/mathworld
- **Terms — do not copy:** "these pages may not be copied, mirrored, redistributed, printed, or reproduced in bulk without permission. Reproduction for commercial purposes is not permitted, nor is use of robots to create archival copies. Limited use of material for academic research and teaching is permitted, providing conventional citation standards are followed." Source: https://legal.wolfram.com/terms/mathworld/
- **Wolfram|Alpha:** computational knowledge engine — computes answers from curated data and algorithms rather than returning links. Basic queries are free; step-by-step solutions are behind Pro. Pro was listed in Nov 2026 at $9.99/month or $60.00/year ($5.00/month billed annually); Pro Premium $12.00/month or $99.00/year. Free API access up to 2,000 non-commercial calls/month; commercial use needs a paid plan. Sources: https://fourweekmba.com/wolfram-alpha-business-model/ ; https://stack.liuhuo.org/en/discover/wolfram-alpha
- **What it does well:** authoritative, readable entries; deterministic computation (no hallucination in the LLM sense).
- **What it does not do:** no proof repository, no verification status, no knowledge graph, no learning progression, and its content cannot be bulk-reused. MATHNET must link to MathWorld, never scrape or mirror it.

### 1.4 ProofWiki — the closest existing proof repository
- **What it is:** collaborative repository of mathematical definitions, lemmas and proofs, structured proof-by-proof.
- **Licence:** "All content, except for that on Discussion pages and user home pages, is subject to the CC-by-SA 3.0 licence and the GNU Free Documentation Licence." Source: https://proofwiki.org/w/index.php?title=ProofWiki:Copyrights&printable=yes
- **What it does well:** human-readable proofs broken into steps; the closest model to MATHNET's proof pages.
- **What it does not do:** no machine verification, no formal status, no ancestry timeline, no learning path, no AI-lab layer. Quality varies by page; there is no systematic "proven and traced" gate.
- **MATHNET gap:** add verification status + ancestry + maturity to ProofWiki's model, on a much smaller, curated set.

### 1.5 Metamath (Proof Explorer / set.mm) — the most transparent formal library
- **What it is:** a formal language and proof verifier for archiving/verifying proofs; the Metamath Proof Explorer builds mathematics from ZFC axioms, "Over 40,000 proofs". Source: https://us.metamath.org/
- **Scale:** one extraction counted 63,141 entries in set.mm (59,651 proved theorems and 3,490 axioms/definitions); the home page's own count is "over 40,000 proofs" for the Explorer. Sources: https://scigantic.com/archive/84c723ac-38f5-5570-85c5-45f4bbd21ebb ; https://us.metamath.org/
- **Licence:** databases dedicated to the public domain under CC0 1.0 by contributors ("Credit the Metamath project"); the software is GPL. Source: https://en.wikipedia.org/wiki/Metamath ; https://scigantic.com/archive/84c723ac-38f5-5570-85c5-45f4bbd21ebb
- **What it does well:** every proof step is explicit — only an axiom or a previously proved statement; verified by five independent verifiers in five languages. The strongest transparency model of any formal library.
- **What it does not do:** ZFC/Hilbert-style proofs are hard for humans to read; no learning layer, no graph UI, no informal exposition.
- **MATHNET gap:** borrow Metamath's transparency standard (every step traceable) in human-readable form; do not try to replicate its proof engine.

### 1.6 Other real platforms (audited, not in top 5)
- **Isabelle / Archive of Formal Proofs (AFP):** Isabelle is a higher-order-logic prover, BSD-licensed; the AFP is a curated, peer-reviewed library, described as at least 500 articles with over 2 million lines of proof (2019 figure). AFP files unmarked or marked "License: BSD" are BSD; some are LGPL. Sources: https://en.wikipedia.org/wiki/Isabelle/HOL ; https://isa-afp.org/LICENSE
- **Coq / Rocq:** proof assistant; Coq source packages list LGPL-2.1-only (plus MIT/BSD components in distributions). Source: https://openfactory.tech/packages/fedora-43/source/coq
- **Mizar Mathematical Library (MML):** one of the oldest formal libraries; a recent version (5.94.1493) was reported as 1,498 articles, over 73,000 theorems, over 14,000 definitions. The MML is open-source licensed; the Mizar checker itself remains proprietary and free only for non-commercial use. Sources: https://naproche.github.io/school/NaFoMa%202025-06-03%20(4)%20-%20Adam%20Naumowicz%20-%20Mizar.pdf ; https://en.wikipedia.org/wiki/Mizar_system
- **nLab:** wiki for research-level notes in category theory, homotopy theory and mathematical physics. **No formal licence:** "The content of this wiki is not placed under a specific copyright license" and "There is currently no consensus on a more formal license statement" — use is by academic acknowledgement, not by a licence grant. **Do not bulk-copy nLab text.** Sources: https://en.wikipedia.org/wiki/NLab ; https://ncatlab.org/nlab/print/HomePage
- **PlanetMath:** free collaborative maths encyclopaedia, CC BY-SA licensed; ~9,289 entries and over 16,258 concepts as of 15 Feb 2013 (dated figure — current count not verified in this research). Wikipedia lists its current status as Inactive. Sources: https://en.wikipedia.org/wiki/PlanetMath
- **Brilliant:** interactive STEM problem-solving; free tier limited (daily lesson), Premium unlocks full access. Premium was reported at $27.99/month monthly billing, $161.88/year ($13.49/month) annual, Family $40/month (6 seats). Source: https://velotouch.com/brilliant-vs-khan-academy/
- **Khan Academy:** free, donation-funded nonprofit; core courses $0, Khanmigo AI tutor $4/month or $44/year (free for teachers). Sources: https://velotouch.com/brilliant-vs-khan-academy/ ; https://the64th.com/khan-academy-vs-brilliant/
- **OEIS:** see §2. **zbMATH Open:** see §2. **MathOverflow:** see §2. **Wikidata:** see §2.

### 1.7 Differentiation gap — the honest summary
No single existing platform combines: (a) a knowledge graph of how results depend on each other, (b) progressive maturity/learning levels, (c) an explicit verification status per result, and (d) an AI-lab layer — in one place, for proven results only. Each competitor owns one corner: Mathlib/Metamath own verification, ProofWiki/PlanetMath own human proofs, MathWorld owns readable reference, arXiv owns currency, Brilliant/Khan own learning, OEIS/zbMATH own lookup. MATHNET's gap is the *combination plus the credibility gate* — and that gap only matters if the gate is real. A MATHNET that lists thousands of unverified entries is just a worse ProofWiki; a MATHNET with 50 fully traced, honestly labelled entries is something none of the above offers.

---

## 2. Mathematical datasets — what exists, access, licensing

**Rule applied throughout:** only proven/traceable content is in scope. A dataset's size is not a quality claim. Every reused item needs its licence, attribution and source recorded on the MATHNET page that uses it. Mixed-licence datasets must be tracked per-item, not per-dataset.

### 2.1 Mathlib / Lean 4 (top dataset — formal proofs)
- **Contains:** formalised definitions and theorems across algebra, analysis, topology, measure theory, number theory, combinatorics, category theory and more; every proof machine-checked by the Lean kernel. Scale snapshot: ~280,000–296,000 theorems, ~133,000–142,000 definitions, 772 contributors (Nov 2026 readings — counts move daily). Sources: https://aiwiki.ai/wiki/mathlib ; https://www.contentlora.com/wiki/lean-and-mathlib
- **Access:** GitHub repository https://github.com/leanprover-community/mathlib4 ; clone + Lake build; prebuilt cache via `lake exe cache get` (see §3/§4 for size/time).
- **Licence:** Apache License 2.0 — reuse, modification and commercial use permitted with licence/notice conditions. Source: https://github.com/leanprover-community/mathlib4
- **What can be reused:** the Lean source itself, theorem names/statements, and the fact of Lean acceptance (with toolchain + Mathlib revision pinned, so the claim is reproducible).
- **What cannot be assumed:** that a Mathlib theorem is the *same* theorem as its informal namesake — the formal statement must be checked against the intended theorem (quantifiers, domains, side conditions). A Lean "proved" badge on the wrong statement is worse than no badge.
- **MATHNET use:** the verification-evidence layer. Only for theorems that actually exist in Mathlib at a pinned revision. Most established theorems are **not** in Mathlib — that is expected and does not exclude them (see scope clarification above).

### 2.2 arXiv metadata (top dataset — bibliography & leads)
- **Contains:** titles, authors, abstracts, categories, dates and links for preprints. It is metadata about papers, not a proof database.
- **Access:** public API `export.arxiv.org/api/query` (Atom XML, no key, 1 request per 3 seconds, 30,000-result ceiling per query, slices of at most 2,000); bulk metadata via OAI-PMH at `https://oaipmh.arxiv.org/oai`; bulk full text via Amazon S3 requester-pays (i.e. the downloader pays Amazon for bandwidth — **not £0**). Sources: https://scispace.com/guides/arxiv-api ; https://casrai.org/guides/arxiv-api
- **Licence:** descriptive metadata CC0 1.0 — free to store and reuse, with arXiv acknowledgement requested ("Thank you to arXiv for use of its open access interoperability"). E-prints: redistribution needs the copyright holder's permission; do not store/serve PDFs. Sources: https://github.com/drqedwards/arxiv-docs/blob/HEAD/source/help/api/tou.md ; https://scispace.com/guides/arxiv-api
- **MATHNET use:** citation/provenance links only. An arXiv paper is never, by itself, evidence that a result is proven — it is evidence that a paper exists. Proven status needs the journal/refereed record or a formal check, recorded separately.

### 2.3 OEIS — Online Encyclopedia of Integer Sequences (top dataset — sequences)
- **Contains:** integer sequences with leading terms, names, formulas, comments, references and links. "As of November 2025, it contains over 390,000 sequences, and is growing by approximately 30 entries per day" (one later reading said over 400,000 by Oct 2026 — treat the count as a moving snapshot). Sources: https://en.wikipedia.org/wiki/OEIS ; https://oeis.org/wiki/Download
- **Access:** `https://oeis.org/stripped.gz` (sequence data only), `https://oeis.org/names.gz` (names), full content via the GitHub repository https://github.com/oeis/oeisdata ; search API with no key. Source: https://oeis.org/wiki/Download
- **Licence:** Creative Commons Attribution Share-Alike 4.0 (CC BY-SA 4.0). Attribution must credit "The Online Encyclopedia of Integer Sequences" and provide a URL to https://oeis.org/ or to the specific sequence (e.g. https://oeis.org/A000108). Non-share-alike uses need a special arrangement with the OEIS Foundation Inc. Source: https://oeis.org/wiki/The_OEIS_End-User_License_Agreement
- **What this means for MATHNET:** OEIS-derived pages must carry CC BY-SA 4.0 and attribution, and MATHNET pages built on OEIS content inherit the share-alike condition. Sequence *facts* (the numbers themselves) are not the issue; the *text, formulas and comments* are licensed content. Under proven-only scope, use OEIS only where the sequence/formula is established — conjectural comments/formulas in an entry must be labelled conjectural or omitted.

### 2.4 Wikidata (structured identifiers & links)
- **Contains:** structured, linked data — items (people, concepts, theorems), properties and references; over 123 million data entities as of Oct 2026. Source: https://en.wikipedia.org/wiki/Wikidata
- **Access:** Wikibase REST API, MediaWiki Action API, SPARQL Query Service at https://query.wikidata.org/sparql , database dumps; no key, Wikimedia User-Agent policy applies; SPARQL limits include a 60-second query timeout and limits on parallel queries. Sources: https://apis.io/plans/wikidata/wikidata-plans-pricing/ ; https://gakn.online/en/items/open-knowledge-sources-for-commercial-agent-platforms-access-licences--i3tdew
- **Licence:** structured data CC0 — copy, modify and reuse, including commercially, without a licence fee. Other page text is CC BY-SA 4.0. Source: https://en.wikipedia.org/wiki/Wikidata ; https://gakn.online/en/items/open-knowledge-sources-for-commercial-agent-platforms-access-licences--i3tdew
- **MATHNET use:** identifiers and cross-links (theorem ↔ person ↔ field ↔ external ID) for the knowledge graph. Wikidata is a *linking* layer, not a proof source — a Wikidata claim is only as good as its reference.

### 2.5 zbMATH Open (bibliography & classification)
- **Contains:** over 4.8 million bibliographic records with reviews/abstracts from the worldwide mathematical literature, plus references to mathematical software (FIZ Karlsruhe figure). Sources: https://www.fiz-karlsruhe.de/en/produkte-und-dienstleistungen/zbmath-open?page=1
- **Access:** website zbmath.org; REST API at https://api.zbmath.org/ ; OAI-PMH at https://oai.zbmath.org . Source: https://www.fiz-karlsruhe.de/en/produkte-und-dienstleistungen/zbmath-open?page=1 ; https://ems.press/content/serial-article-files/33041
- **Licence:** content generated by zbMATH Open (reviews, classifications, software, author-disambiguation data) is distributed under CC BY-SA 4.0; the dataset also contains non-copyrighted bibliographic metadata and reference data derived from I4OC (CC0). The API provides only a subset of the website data — some third-party material (e.g. abstracts) cannot be distributed under a suitable licence through the API and is replaced with a placeholder. Sources: https://arxiv.org/pdf/2106.04664 ; https://ems.press/content/serial-article-files/33041
- **MATHNET use:** bibliographic provenance and MSC classification for ancestry timelines. Do not assume an API record contains the full abstract/review — check for placeholders.

### 2.6 MathOverflow / Mathematics Stack Exchange (Q&A — use with care)
- **Contains:** research-level Q&A (MathOverflow) and general Q&A. One dump-based catalogue counted 341,167 MathOverflow posts (152,893 questions, 186,840 answers) to 31 Mar 2024. Source: https://stackexchange-mathoverflow-net.echo.directory/
- **Licence:** user contributions under CC BY-SA 2.5 / 3.0 / 4.0 by contribution date — before 8 Apr 2011: CC BY-SA 2.5; 8 Apr 2011 to 2 May 2018: CC BY-SA 3.0; on/after 2 May 2018: CC BY-SA 4.0. Attribution + share-alike required, version tracked per item. Sources: https://en.wikipedia.org/wiki/Stack_Exchange_Network ; https://wiki.tableya.uk/content/category_stack_excha-mathoverflow.net_en_all/about
- **MATHNET use:** **not** a proof source. Q&A answers are discussion, not established results. Use only as a lead (e.g. "this question points to a reference"), with the reference itself cited. Do not import answers as MATHNET content.

### 2.7 Datasets explicitly NOT recommended for MATHNET content
- **Wolfram MathWorld:** no bulk reuse — link only (§1.3). Source: https://legal.wolfram.com/terms/mathworld/
- **nLab:** no formal licence — link and acknowledge only; do not bulk-copy (§1.6). Source: https://ncatlab.org/nlab/print/HomePage
- **Open-problem / conjecture collections** (e.g. Formal Conjectures, Erdős problems, Open Problem Garden, unanswered MathOverflow lists): **out of scope** under the proven-only rule. They may be *mentioned* in a research-lab note as "not in MATHNET", but they are not MATHNET content. No dataset of conjectures was assessed for inclusion.
- **Khan Academy / Brilliant content:** proprietary learning content — not reusable datasets; use as competitor benchmarks only.
- **Mizar MML / Isabelle AFP / Coq libraries:** usable as formal-verification evidence in their own systems (MML open-source; AFP BSD/LGPL per file; Coq LGPL), but MATHNET's formal layer is Lean-first, so these are secondary evidence, not seed data. Do not import their theorems as MATHNET entries without a Lean/human provenance check.

### 2.8 Licence-compatibility warning (read before building)
MATHNET will mix Apache 2.0 (Mathlib/Lean), CC0 (arXiv metadata, Wikidata, Metamath databases), CC BY-SA 3.0/4.0 (ProofWiki, OEIS, zbMATH, MathOverflow) and unlicensed/link-only material (MathWorld, nLab). CC BY-SA content imposes share-alike on derivative pages built from it. **Practical rule:** keep a per-record licence field; never merge CC BY-SA text into a page claimed as all-Apache/CC0; link rather than copy wherever the licence is unclear; get a proper licence check before any commercial use of the collection.

---

## 3. Development & hosting costs at £0 spend

**Headline: £0/month is achievable for a static prototype. £0/month is not achievable for a live Lean-checking service, a large hosted graph, or paid AI inference. Nothing was purchased for this research.**

### 3.1 What can be built for £0
| Layer | £0 option | Limits (sourced) |
|---|---|---|
| Static site hosting | **Cloudflare Pages (Free)** — unlimited static requests/bandwidth, 500 builds/month, 20,000 files/site, 25 MiB/file | 1 concurrent build; 100,000 Workers requests/day for functions (not static). Sources: https://flaviocopes.com/hosting-free-tiers/ ; https://shipmunks.dev/blog/netlify-vs-cloudflare-pages/ |
| Static site hosting (alt) | **GitHub Pages (Free, public repos)** — 1 GB published site, 100 GB/month soft bandwidth, 10 builds/hour soft limit | Static only; **not intended/allowed as a free host for an online business, e-commerce or commercial SaaS** — a real constraint if MATHNET becomes commercial. Sources: https://browsehosting.com/reviews/github-pages/ ; https://theproofdesk.com/github-pages-review |
| Static site hosting (alt) | **Netlify Free** — 300 credits/month (hard limit, no overage billing) | 1 GB bandwidth = 20 credits, 10,000 requests = 2 credits, 1 production deploy = 15 credits — i.e. ~15 GB bandwidth if all credits went to bandwidth; projects pause when credits run out. Source: https://shipmunks.dev/blog/netlify-vs-cloudflare-pages/ |
| Code + data hosting | **GitHub Free** — public repos, GitHub Actions (2,000 minutes/month on Free, per pricing summaries) | Public source is visible to everyone on Free. Source: https://browsehosting.com/reviews/github-pages/ |
| Database (small graph/metadata) | **Supabase Free** — 500 MB Postgres, 50,000 monthly active users, 5 GB egress, 1 GB file storage, 500,000 edge-function invocations | Free projects pause after 1 week of inactivity; no daily backups on Free (export manually); 2 active free projects. Sources: https://agentdeals.dev/database-pricing ; https://ainotely.com/blog/top-database-software-for-ai-agent-workflows/ |
| Graph database (small) | **Neo4j AuraDB Free** — up to 200,000 nodes and 400,000 relationships, no card required | Single database; that cap is the whole graph — a full maths graph would exceed it. Sources: https://agentdeals.dev/database-pricing ; https://make.wondermayank.in/website/managed-data-services.html |
| Lean toolchain | **Lean 4 + Mathlib, free** (Apache 2.0) — local install via elan, or GitHub Actions CI | Build/cache size is the cost (see §4.1), not money. Source: https://github.com/leanprover-community/mathlib4 |
| AI (free tiers only) | Existing free tiers of ChatGPT/Claude/Gemini as already used by Jake; Muse space hosting | No new paid AI subscription is assumed. Free-tier rate limits and availability are not guaranteed. |

**Recommended £0 stack for the prototype:** static site on Cloudflare Pages (most generous free static tier, no commercial-use ban in the sources checked) + public GitHub repo for code/data + Supabase Free *or* flat JSON files in the repo for the seed collection (flat files are simpler and have no pause risk) + Lean checked locally, with results recorded as static evidence. Neo4j Aura Free only if a real graph demo is needed, and only for a small seed graph (<200k nodes).

### 3.2 What would cost money later (do NOT buy now)
- **Custom domain:** a .co.uk should cost roughly £8–£15/year at a fair registrar (Nominet wholesale £3.90/year + VAT). Sources: https://stackmane.com/blog/co-uk-domain-price ; https://prostack.uk/uk-domain-registration/ — **not purchased; the prototype can live on a free subdomain (e.g. *.pages.dev / *.github.io).**
- **Paid hosting/compute for live Lean:** a server that runs Lean + Mathlib per user session needs gigabytes of RAM/disk and long builds (see §4.1) — no free tier covers that at scale. Indicative paid tiers found in research (USD as published, £ conversion not fixed): Supabase Pro $25/month; Neo4j Aura Professional from $0.09/GB/hour (1 GB minimum); Netlify Personal $9/month. Sources: https://agentdeals.dev/database-pricing ; https://ainotely.com/blog/top-database-software-for-ai-agent-workflows/ ; https://hostlater.com/static-website-hosting/ — **these are future costs, not commitments.**
- **Paid AI inference:** any AI-lab feature that calls a paid model API per user/query is a metered cost. The £0 design must not put paid inference on the critical path; AI work stays in the Muse/Gemini authoring loop, with results published as static, checked pages.
- **Wolfram|Alpha API / Pro:** free API tier is 2,000 non-commercial calls/month; commercial use needs a paid plan; Pro $9.99/month or $60/year. Not needed for the prototype. Source: https://fourweekmba.com/wolfram-alpha-business-model/

### 3.3 Cost estimate (summary)
- **Prototype (as specified here): £0/month, £0 setup.** Static hosting + GitHub + flat-file/seed data + local Lean.
- **With a custom .co.uk domain: ~£8–£15/year** (one-off annual cost, only if Jake approves it later).
- **If live Lean checking, a large graph, or paid AI were added later: £20–£100+/month is a realistic planning range, not a quote** — it depends on compute, storage and usage, and must be re-costed from live vendor pricing before any commitment. No figure here is a promise.

---

## 4. Technical risks

### Risk 1 — Lean environment: heavy, brittle, version-pinned (HIGH)
Mathlib's prebuilt cache is roughly 4–6 GB to download (`lake exe cache get`), taking 5–20 minutes on a good connection; without the cache, building Mathlib from source takes 1.5–4 hours. A full Mathlib Docker image is ~12 GB; importing all of Mathlib loads ~6.5 GB of library files. Toolchains are pinned per project — Mathlib tracks a specific Lean version and "nothing else compiles". Sources: https://www.hawxtech.net/test-ai-math-reasoning-locally-with-lean-4-and-python.html ; https://images.chainguard.dev/directory/image/lean/overview ; https://awesome.ecosyste.ms/projects/github.com%2Fno-way-labs%2Fminimum-state-product
**Mitigation:** pin `lean-toolchain` + `lake-manifest.json`; check Lean locally/CI only; never promise live in-browser Lean at £0; record toolchain + revision with every "Lean-verified" claim.

### Risk 2 — AI hallucination in mathematics (HIGH — the credibility risk)
LLMs "generate likely sequences of words, not mathematical validity certificates. They may imitate the style of a textbook proof while inventing a lemma, skipping a case, miscomputing an expression or using a true statement with the wrong hypotheses." A formal proof can also "establish a mis-specified theorem" — proving the wrong statement correctly. Sources: http://umatechnology.org/can-ai-generated-mathematical-proofs-be-trusted-what-verification-really-guarantees/ ; https://arxiv.org/html/2606.10799
**Mitigation (MATHNET rule):** AI output is always a *draft* until (a) a formal checker accepts the exact source, or (b) a human mathematician validates the statement and the proof. Apply Jake's three-way split (§Scope) on every AI claim; never present formalisation as discovery; never present an unchecked AI proof as proven.

### Risk 3 — Graph performance & scale (MEDIUM-HIGH)
A knowledge graph of mathematics is large and densely connected. Neo4j Aura Free caps at 200,000 nodes / 400,000 relationships; a full graph would exceed it, and client-side rendering of thousands of nodes is slow regardless of backend. No graph-performance figure was measured in this research — do not assume a library (e.g. D3/Cytoscape) will handle the full graph.
**Mitigation:** seed graph only (tens of nodes, hand-built edges); paginate/lazy-load; precompute static graph snapshots; treat the graph as a curated map, not a live query over all of mathematics.

### Risk 4 — Data quality & provenance drift (HIGH)
Upstream sources change: Mathlib counts move daily; arXiv papers are revised/withdrawn; OEIS entries are edited; Wikidata claims change; zbMATH API records may carry placeholders instead of abstracts. A MATHNET page that copies a fact without a dated source will silently go stale or wrong.
**Mitigation:** every record carries source URL + access date + licence + verification status; ancestry timelines state "unknown" plainly where a date/author is not traceable; periodic re-checks against pinned revisions, not live text.

### Risk 5 — Licensing & copyright (MEDIUM-HIGH)
Mixed licences (Apache 2.0 / CC0 / CC BY-SA 3.0 & 4.0 / no-licence / proprietary terms) are incompatible if merged carelessly. MathWorld forbids bulk copying/mirroring; nLab has no formal licence; CC BY-SA imposes share-alike; arXiv e-prints cannot be re-hosted. A single bulk import from the wrong source could contaminate the whole collection.
**Mitigation:** per-record licence field; link-don't-copy for MathWorld/nLab; CC BY-SA attribution + share-alike honoured; no bulk scraping (respect arXiv 1-request/3-seconds and robots/terms); licence check before any commercial use.

### Risk 6 — Scope creep into conjectures / "every proof" (MEDIUM — now controlled by freeze)
The original brief risked becoming a conjecture collection or a Mathlib clone. The proven-only scope correction, the Lean-not-required clarification, and the 5 Dec 2026 ~4:42pm spec freeze control this — but only if future work respects them. Any new feature, dataset or content type needs Jake's explicit approval against the freeze.

### Risk 7 — No human verification pipeline (MEDIUM)
Lean checks *formal* correctness; it does not check that the informal statement is the right theorem, that the exposition is clear, or that the history is accurate. MATHNET has no referees, no editorial board and no mathematician reviewers lined up in this research. A Lean badge without human review is incomplete evidence.
**Mitigation:** two independent evidence fields per record (formal status + human status); "human-verified" only when a named person/date is recorded; otherwise "not yet human-reviewed".

---

## 5. Recommended scope (frozen, 5 Dec 2026)

1. **Seed collection only:** hand-curated proven theorems with full traceability (source, date, author, licence, verification status, ancestry timeline). Small beats large.
2. **Five evidence dimensions per record** (maturity, ancestry, AI discovery, formal verification, human verification) — each labelled, none faked.
3. **Proof Ancestry Timeline on every proof page** — definitions, lemmas, earlier theorems in order established; dates/authors/sources where traceable; "unknown" where not; no invented links, no guessed dates.
4. **AI-lab section uses Jake's three-way split verbatim** (discovery / formalisation / verification) and never conflates them.
5. **Lean is evidence, not entry:** a theorem without a Lean formalisation can still qualify if it is mathematically established with a traceable proof.
6. **£0 prototype:** static site (Cloudflare Pages) + GitHub + flat-file seed data + local Lean checks recorded as static evidence. No live Lean server, no paid AI, no custom domain, no purchase — until Jake approves a next stage with a fresh costed plan.
7. **Out of scope (frozen):** open problems, conjectures, unproven claims; bulk imports; mirroring MathWorld/arXiv PDFs; live Lean execution; any new feature beyond this file.

## Sources & method note
- All factual claims above cite the source they came from, inline. Counts (Mathlib theorems, OEIS sequences, zbMATH records, prices) are snapshots dated by their source and will have moved since — re-check live before quoting them publicly.
- No platform, dataset, price or statistic in this file was invented. Where a figure could not be verified from a source found in this research, it is labelled as not verified / not measured.
- Research date: 5 December 2026. Prices in £ first where a £ source exists; USD figures are as published by their source (no exchange-rate conversion applied — convert at the live rate if a £ equivalent is needed).
- Nothing was purchased, no account was created, and no live browser task was used for this research (search + page-text fetch only).
