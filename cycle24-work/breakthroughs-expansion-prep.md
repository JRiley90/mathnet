# AI/SI Breakthroughs — expansion + facts bar prep

**Status:** PREP ONLY (8 Dec 2026). Read-only on the model; staging happens in a later
increment after Increment 5 ships. Nothing here edits `model/ai-breakthroughs.json`, the
generator, or the prototype.
**Instruction:** Jake, 8 Dec 2026 ~12:00am — keep adding to the Breakthroughs; add an
AI/SI facts bar filled with facts, dates and credits.
**Format followed:** `ai-breakthroughs-spec.md` §2.1/§7 (primary + corroborating source,
honest status, key numbers only from opened sources with `source_ref`, caveats for
contested claims, `banzai_line` 16–19 words with no digits).
**Verification:** every URL below was returned by `browser.search` on 8 Dec 2026 and
every key number was read in the named source's search-result text. Numbers that could
not be read in a returned source were omitted, not estimated.

---

## 1. Accepted candidates — 11 new records (AI-015 … AI-025)

Chronological insertion order. After staging, the section holds **25 entries, 1958–2026**
(peer-reviewed 15 · competition result 5 · preprint 2 · industry report 3).

### AI-015 — 2023 — FunSearch

```json
{
  "id": "AI-015",
  "year": 2023,
  "title": "FunSearch: first LLM discoveries on open mathematics problems",
  "people": ["Bernardino Romera-Paredes", "Mohammadamin Barekatain", "Alexander Novikov", "Matej Balog", "M. Pawan Kumar", "Emilien Dupont", "Francisco J. R. Ruiz", "Jordan S. Ellenberg", "Pengming Wang", "Omar Fawzi", "Pushmeet Kohli", "Alhussein Fawzi"],
  "organisation": "Google DeepMind (Jordan S. Ellenberg: University of Wisconsin–Madison; Omar Fawzi: École Normale Supérieure de Lyon)",
  "what_happened": "FunSearch pairs a pretrained large language model with a systematic evaluator in an evolutionary loop that searches for programs describing how to solve a problem, rather than for the solution itself. Applied to the cap set problem in extremal combinatorics, it discovered a cap set of size 512 in dimension 8 — larger than any previously known — and raised the best lower bound on the asymptotic cap set capacity from 2.2180 to 2.2202, the largest improvement in 20 years. It also found online bin-packing heuristics improving on widely used baselines.",
  "why_it_matters": "FunSearch produced the first new, verifiable discoveries on established open problems made with a large language model, and its output — programs revealing how solutions are constructed — is inspectable in a way raw answers are not.",
  "banzai_line": "It wrote programs that build the answers, not just answers. First real discoveries ever made by a language model.",
  "key_numbers": [
    {"label": "Largest cap set found in dimension 8 (previous best construction: 496)", "value": "512", "source_ref": "primary_source"},
    {"label": "Asymptotic cap set capacity lower bound (improved from 2.2180)", "value": "2.2202", "source_ref": "primary_source"}
  ],
  "status": "peer-reviewed",
  "primary_source": {"title": "Mathematical discoveries from program search with large language models", "authors": "Bernardino Romera-Paredes, Mohammadamin Barekatain, Alexander Novikov, Matej Balog, M. Pawan Kumar, Emilien Dupont, Francisco J. R. Ruiz, Jordan S. Ellenberg, Pengming Wang, Omar Fawzi, Pushmeet Kohli, Alhussein Fawzi", "venue": "Nature 625, 468–475 (published online 14 December 2023)", "year": 2023, "url": "https://www.nature.com/articles/s41586-023-06924-6"},
  "corroborating_source": {"title": "FunSearch: Making new discoveries in mathematical sciences using Large Language Models", "publisher": "Google DeepMind", "url": "https://deepmind.google/blog/funsearch-making-new-discoveries-in-mathematical-sciences-using-large-language-models/"},
  "caveats": "FunSearch improved lower bounds on an open problem; it did not solve the cap set problem — the exact maximum in dimension 8 and the true capacity remain unknown, with the best upper bound at 2.756 (Ellenberg–Gijswijt 2017). Attribution detail: FunSearch's own discovered program first improved the capacity bound to 2.2184; the final 2.2202 came after the authors inspected the discovered program, noticed its symmetry, and ran a further human-guided symmetric search described in the paper. The corroborating source is DeepMind's own account, not independent coverage; the peer-reviewed Nature paper is the evidence."
}
```

### AI-016 — 2023 — GraphCast

```json
{
  "id": "AI-016",
  "year": 2023,
  "title": "GraphCast: learned weather forecasting beats the best operational system",
  "people": ["Remi Lam", "Alvaro Sanchez-Gonzalez", "Matthew Willson", "Peter Wirnsberger", "Meire Fortunato", "Ferran Alet", "Suman Ravuri", "Timo Ewalds", "Zach Eaton-Rosen", "Weihua Hu", "Alexander Merose", "Stephan Hoyer", "George Holland", "Oriol Vinyals", "Jacklynn Stott", "Alexander Pritzel", "Shakir Mohamed", "Peter Battaglia"],
  "organisation": "Google DeepMind and Google Research",
  "what_happened": "GraphCast, a graph neural network trained directly on the ECMWF ERA5 reanalysis archive, predicts hundreds of weather variables for the next 10 days at 0.25° global resolution in under one minute on a single Cloud TPU. In the Science evaluation it significantly outperformed ECMWF's HRES — then the most accurate operational deterministic forecasting system — on 90% of 1,380 verification targets, and supported better severe-event prediction including tropical cyclone tracking.",
  "why_it_matters": "GraphCast showed a learned model could beat the best physics-based operational forecast at a fraction of the compute, opening the operational era of machine-learning weather prediction.",
  "banzai_line": "It learned weather from history, not physics equations, and out-forecast the best system on Earth. In under a minute.",
  "key_numbers": [
    {"label": "Verification targets on which GraphCast significantly outperformed ECMWF HRES", "value": "90% of 1,380", "source_ref": "primary_source"},
    {"label": "Forecast horizon and resolution", "value": "10 days at 0.25° latitude–longitude", "source_ref": "primary_source"},
    {"label": "Time to generate a 10-day forecast", "value": "under 1 minute", "source_ref": "primary_source"}
  ],
  "status": "peer-reviewed",
  "primary_source": {"title": "Learning skillful medium-range global weather forecasting", "authors": "Remi Lam, Alvaro Sanchez-Gonzalez, Matthew Willson, Peter Wirnsberger, Meire Fortunato, Ferran Alet, Suman Ravuri, Timo Ewalds, Zach Eaton-Rosen, Weihua Hu, Alexander Merose, Stephan Hoyer, George Holland, Oriol Vinyals, Jacklynn Stott, Alexander Pritzel, Shakir Mohamed, Peter Battaglia", "venue": "Science 382(6677), 1416–1421 (22 December 2023)", "year": 2023, "url": "https://pubmed.ncbi.nlm.nih.gov/37962497/"},
  "corroborating_source": {"title": "Weather research — GraphCast (Science 2023; Science Breakthrough of the Year runner-up 2023; MacRobert Award 2024)", "publisher": "Google for Developers (WeatherNext)", "url": "https://developers.google.com/weathernext/guides/research"},
  "caveats": "GraphCast is a deterministic forecast: it predicts a single best-estimate trajectory, not the probability distribution of possible weather, which operational decisions also need — the gap GenCast (AI-019) later addressed. The comparison is against ECMWF's deterministic HRES on the paper's verification targets and period; operational centres have since integrated ML models alongside physics-based systems rather than replacing them outright."
}
```

### AI-017 — 2024 — AlphaGeometry

```json
{
  "id": "AI-017",
  "year": 2024,
  "title": "AlphaGeometry: olympiad geometry without human demonstrations",
  "people": ["Trieu H. Trinh", "Yuhuai Wu", "Quoc V. Le", "He He", "Thang Luong"],
  "organisation": "Google DeepMind (He He: New York University)",
  "what_happened": "AlphaGeometry is a neuro-symbolic theorem prover for Euclidean plane geometry: a neural language model trained from scratch on large-scale synthetic data guides a symbolic deduction engine through the branching choices of a proof, sidestepping any need for human demonstrations. On the IMO-AG-30 test set of 30 recent olympiad-level geometry problems it solved 25, against 10 for the previous best method, approaching the average International Mathematical Olympiad gold medallist.",
  "why_it_matters": "AlphaGeometry showed that synthetic-data training plus symbolic deduction could reach near-gold-medallist level on olympiad geometry — the first AI system to approach that standard on a full olympiad problem class.",
  "banzai_line": "No human examples, millions of self-made theorems, and it nearly matched a gold medallist at olympiad geometry. Pure self-teaching.",
  "key_numbers": [
    {"label": "IMO-AG-30 problems solved (of 30)", "value": "25", "source_ref": "primary_source"},
    {"label": "Problems solved by the previous best method (same test set)", "value": "10", "source_ref": "primary_source"},
    {"label": "Average IMO gold medallist score on the same problems (paper's comparison)", "value": "25.9", "source_ref": "primary_source"}
  ],
  "status": "peer-reviewed",
  "primary_source": {"title": "Solving olympiad geometry without human demonstrations", "authors": "Trieu H. Trinh, Yuhuai Wu, Quoc V. Le, He He, Thang Luong", "venue": "Nature 625, 476–482 (17 January 2024)", "year": 2024, "url": "https://www.nature.com/articles/s41586-023-06747-5"},
  "corroborating_source": {"title": "Solving olympiad geometry without human demonstrations (open-access record)", "publisher": "PubMed Central", "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC10794143/"},
  "caveats": "The 25-of-30 result is on a benchmark of past olympiad geometry problems formalised for the system, not a live competition entry; problems had to be translated into AlphaGeometry's formal language first. It covers Euclidean plane geometry only — one of the IMO's problem classes. Its successor AlphaGeometry 2 later solved the IMO 2024 geometry problem live (see AI-020)."
}
```

### AI-018 — 2024 — AlphaFold 3

```json
{
  "id": "AI-018",
  "year": 2024,
  "title": "AlphaFold 3: one model for the structures of biomolecular complexes",
  "people": ["Josh Abramson", "Jonas Adler", "Jack Dunger", "Richard Evans", "Tim Green", "Alexander Pritzel", "Olaf Ronneberger", "Lindsay Willmore", "Andrew J. Ballard", "Joshua Bambrick", "Sebastian W. Bodenstein", "David A. Evans", "Chia-Chun Hung", "Michael O'Neill", "David Reiman", "Kathryn Tunyasuvunakool", "Zachary Wu", "Akvilė Žemgulytė", "Eirini Arvaniti", "Charles Beattie", "Ottavia Bertolli", "Alex Bridgland", "Alexey Cherepanov", "Miles Congreve", "Alexander I. Cowen-Rivers", "Andrew Cowie", "Michael Figurnov", "Fabian B. Fuchs", "Hannah Gladman", "Rishub Jain", "Yousuf A. Khan", "Caroline M. R. Low", "Kuba Perlin", "Anna Potapenko", "Pascal Savy", "Sukhdeep Singh", "Adrian Stecula", "Ashok Thillaisundaram", "Catherine Tong", "Sergei Yakneen", "Ellen D. Zhong", "Michal Zielinski", "Augustin Žídek", "Victor Bapst", "Pushmeet Kohli", "Max Jaderberg", "Demis Hassabis", "John M. Jumper"],
  "organisation": "Google DeepMind and Isomorphic Labs",
  "what_happened": "AlphaFold 3 replaces AlphaFold 2's structure module with a diffusion-based architecture that predicts the joint structure of biomolecular complexes — proteins together with nucleic acids, small molecules, ions and modified residues — within a single unified framework. It achieved far greater accuracy than state-of-the-art docking tools on protein–ligand interactions (76.4% of PoseBusters ligands placed within 2 Å), much higher accuracy than nucleic-acid-specific predictors, and substantially higher antibody–antigen accuracy than AlphaFold-Multimer v2.3.",
  "why_it_matters": "AlphaFold 3 extended structure prediction from single proteins to the interacting complexes that drug discovery and cell biology actually study, beating tools specialised for each task with one model.",
  "banzai_line": "AlphaFold grew up: now it predicts how proteins grab drugs, DNA and each other — the interactions life runs on.",
  "key_numbers": [
    {"label": "PoseBusters protein–ligand success rate (ligand within 2 Å r.m.s.d.)", "value": "76.4%", "source_ref": "primary_source"}
  ],
  "status": "peer-reviewed",
  "primary_source": {"title": "Accurate structure prediction of biomolecular interactions with AlphaFold 3", "authors": "Josh Abramson, Jonas Adler, Jack Dunger, Richard Evans, Tim Green, Alexander Pritzel, Olaf Ronneberger, Lindsay Willmore, Andrew J. Ballard, et al.", "venue": "Nature 630, 493–500 (8 May 2024)", "year": 2024, "url": "https://www.nature.com/articles/s41586-024-07487-w"},
  "corroborating_source": {"title": "Accurate structure prediction of biomolecular interactions with AlphaFold 3 (index record)", "publisher": "PubMed", "url": "https://pubmed.ncbi.nlm.nih.gov/38718835/"},
  "caveats": "AlphaFold 3 predicts static structures, not dynamics or binding affinities, and the paper reports failure modes including stereochemistry errors and occasional hallucinated structured regions in disordered segments. At launch the model was available through a server for non-commercial use rather than as open weights, which limited independent reproduction until open reimplementations appeared."
}
```

### AI-019 — 2024 — GenCast

```json
{
  "id": "AI-019",
  "year": 2024,
  "title": "GenCast: probabilistic weather forecasting beats the operational ensemble",
  "people": ["Ilan Price", "Alvaro Sanchez-Gonzalez", "Ferran Alet", "Tom R. Andersson", "Andrew El-Kadi", "Dominic Masters", "Timo Ewalds", "Jacklynn Stott", "Shakir Mohamed", "Peter Battaglia", "Remi Lam", "Matthew Willson"],
  "organisation": "Google DeepMind",
  "what_happened": "GenCast is a diffusion-based probabilistic weather model, adapted to the spherical geometry of the Earth and trained on four decades of ERA5 reanalysis data, that generates ensembles of stochastic 15-day global forecasts for more than 80 surface and atmospheric variables. Tested on 2019 data after training to 2018, it showed greater skill than ECMWF's ENS — the top operational ensemble system — on 97.2% of 1,320 evaluated targets, and better predicted extreme weather, tropical cyclone tracks and wind power production.",
  "why_it_matters": "GenCast was the first machine-learning system to outperform the world's best operational ensemble forecast, showing learned models can quantify forecast uncertainty — the quantity real weather decisions depend on — and not just a single best guess.",
  "banzai_line": "Weather is about odds, not certainties. This model learned the odds themselves and beat the best forecast system alive.",
  "key_numbers": [
    {"label": "Targets on which GenCast had greater skill than ECMWF ENS", "value": "97.2% of 1,320", "source_ref": "primary_source"},
    {"label": "Forecast horizon, steps and variables", "value": "15 days, 12-hour steps, more than 80 variables at 0.25°", "source_ref": "primary_source"},
    {"label": "Time to generate one ensemble member forecast (single Cloud TPU v5)", "value": "8 minutes", "source_ref": "primary_source"}
  ],
  "status": "peer-reviewed",
  "primary_source": {"title": "Probabilistic weather forecasting with machine learning", "authors": "Ilan Price, Alvaro Sanchez-Gonzalez, Ferran Alet, Tom R. Andersson, Andrew El-Kadi, Dominic Masters, Timo Ewalds, Jacklynn Stott, Shakir Mohamed, Peter Battaglia, Remi Lam, Matthew Willson", "venue": "Nature 637, 84–90 (published online 4 December 2024)", "year": 2024, "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC11666454/"},
  "corroborating_source": {"title": "GenCast predicts weather and the risks of extreme conditions with state-of-the-art accuracy", "publisher": "Google DeepMind", "url": "https://deepmind.google/blog/gencast-predicts-weather-and-the-risks-of-extreme-conditions-with-sota-accuracy/"},
  "caveats": "Status note: the milestone is documented in the peer-reviewed Nature paper; the corroborating source is DeepMind's own account. The evaluation is a retrospective test on 2019 data against the ENS version of that period, at 0.25° resolution; operational adoption still requires the data-assimilation and verification machinery of national weather centres, which GenCast does not replace."
}
```

### AI-020 — 2024 — AlphaProof + AlphaGeometry 2, IMO silver standard

```json
{
  "id": "AI-020",
  "year": 2024,
  "title": "AlphaProof and AlphaGeometry 2 reach IMO silver-medal standard",
  "people": ["Thomas Hubert", "Rishi Mehta", "Laurent Sartran", "Thang Luong"],
  "organisation": "Google DeepMind (AlphaProof development led by Hubert, Mehta and Sartran; AlphaGeometry 2 led by Luong; full teams in the Nature paper)",
  "what_happened": "At the 2024 International Mathematical Olympiad in Bath, DeepMind's combined system solved four of the six problems for 28 of 42 points — the top end of the silver-medal range, one point below that year's gold threshold of 29, and the first medal-level IMO performance by an AI system. AlphaProof, a reinforcement-learning agent that proves statements in Lean, solved two algebra problems and the competition's hardest problem (solved by only five human contestants); AlphaGeometry 2 proved the geometry problem within 19 seconds of receiving its formalisation. Solutions were scored under IMO rules by Timothy Gowers and Joseph Myers.",
  "why_it_matters": "This was the first time an AI system reached medal standard at the IMO, and it did so with machine-checked formal proofs — every AlphaProof solution was verified by the Lean kernel, not merely judged plausible.",
  "banzai_line": "Silver at the maths olympiad, with proofs a computer kernel checked line by line. Nobody had done that before.",
  "key_numbers": [
    {"label": "IMO 2024 score (gold threshold that year: 29)", "value": "28 of 42", "source_ref": "primary_source"},
    {"label": "Problems solved (of 6; both combinatorics problems unsolved)", "value": "4", "source_ref": "primary_source"},
    {"label": "AlphaGeometry 2 time on the geometry problem, after formalisation", "value": "19 seconds", "source_ref": "primary_source"},
    {"label": "Human contestants who solved the hardest problem AlphaProof solved", "value": "5", "source_ref": "primary_source"}
  ],
  "status": "competition result",
  "primary_source": {"title": "Olympiad-level formal mathematical reasoning with reinforcement learning", "authors": "Thomas Hubert, Rishi Mehta, et al.", "venue": "Nature (published online 12 November 2025)", "year": 2025, "url": "https://www.nature.com/articles/s41586-025-09833-y"},
  "corroborating_source": {"title": "AI achieves silver-medal standard solving International Mathematical Olympiad problems", "publisher": "Google DeepMind", "url": "https://deepmind.google/blog/ai-solves-imo-problems-at-silver-medal-level/"},
  "additional_sources": [
    {"title": "AI Reaches Silver-Medal Level at This Year's Math Olympiad", "publisher": "Scientific American", "url": "https://www.scientificamerican.com/article/ai-reaches-silver-medal-level-at-this-years-math-olympiad/"}
  ],
  "caveats": "Status note: the milestone is a competition result (IMO 2024), documented in the peer-reviewed Nature paper of November 2025; the entry year is the competition year. The system was not a contestant and received no medal — 28 points is a medal-equivalent score. Experts first translated the problems into formal languages (Lean for AlphaProof), and AlphaProof took up to three days of computation on some problems against the contestants' 4.5 hours per paper. People list names the development leads; the full author list is in the Nature paper and must be expanded at staging."
}
```

### AI-021 — 2025 — Gemini Deep Think, IMO gold standard (officially graded)

```json
{
  "id": "AI-021",
  "year": 2025,
  "title": "Gemini Deep Think reaches IMO gold-medal standard, officially graded",
  "people": ["Google DeepMind Gemini team"],
  "organisation": "Google DeepMind",
  "what_happened": "At the 66th International Mathematical Olympiad on Australia's Sunshine Coast in July 2025, an advanced version of Gemini with Deep Think solved five of the six problems perfectly for 35 of 42 points — exactly that year's gold-medal threshold. Unlike the 2024 systems it worked end to end in natural language, reading the official problem statements and writing human-readable proofs within the 4.5-hour competition time limit, with no translation into a formal language. Its solutions were officially graded and certified by IMO coordinators under the same criteria applied to student solutions, a first for an AI submission.",
  "why_it_matters": "This was the first AI result at gold-medal standard at the IMO, reached by a general-purpose reasoning model in ordinary mathematical prose under competition time limits — and the first to be certified by the competition's own graders.",
  "banzai_line": "Gold standard at the olympiad, in plain mathematical English, inside the time limit. The official graders certified it themselves.",
  "key_numbers": [
    {"label": "IMO 2025 score (gold threshold that year)", "value": "35 of 42", "source_ref": "primary_source"},
    {"label": "Problems solved perfectly (of 6; Problem 6 unsolved)", "value": "5", "source_ref": "primary_source"},
    {"label": "Time limit worked within, per paper", "value": "4.5 hours", "source_ref": "primary_source"}
  ],
  "status": "competition result",
  "primary_source": {"title": "Advanced version of Gemini with Deep Think officially achieves gold-medal standard at the International Mathematical Olympiad", "authors": "Google DeepMind", "venue": "Google DeepMind blog, 21 July 2025 (including IMO President Gregor Dolinar's confirmation)", "year": 2025, "url": "https://deepmind.google/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/"},
  "corroborating_source": {"title": "Google DeepMind's Gemini earns gold at the 2025 International Mathematical Olympiad", "publisher": "Notebookcheck", "url": "https://www.notebookcheck.net/Google-DeepMind-s-Gemini-earns-gold-at-the-2025-International-Mathematical-Olympiad.1064843.0.html"},
  "caveats": "The model was not a contestant and received no medal; 35 points equals the lowest gold score that year. The IMO's certification covers the solutions — that they are complete and correct — not the system, its process or the underlying model, and the IMO stated it cannot validate the methods. The advanced Deep Think version used was not the publicly available model at the time. People are credited to the Gemini team as named by DeepMind; no individual author list was published with the announcement."
}
```

### AI-022 — 2025 — OpenAI experimental model, IMO gold-level score (lab-reported)

```json
{
  "id": "AI-022",
  "year": 2025,
  "title": "OpenAI experimental model reports an IMO gold-level score",
  "people": ["Alexander Wei", "Sheryl Hsu", "Noam Brown"],
  "organisation": "OpenAI (MathGen team)",
  "what_happened": "OpenAI reported that an experimental general-purpose reasoning model solved five of the six IMO 2025 problems for 35 of 42 points — the year's gold threshold — evaluated under the same rules as human contestants: two 4.5-hour sessions, no tools or internet, reading the official problem statements and writing natural-language proofs. Each proof was graded independently by three former IMO medalists, with scores finalised after unanimous consensus, and the proofs were published. OpenAI states the capability came from general-purpose reinforcement learning and test-time compute scaling, not IMO-specific methods.",
  "why_it_matters": "A second, independent lab reached gold-level IMO performance in natural language within competition time limits, showing the 2025 result was a general capability of frontier reasoning models rather than one lab's specialised system.",
  "banzai_line": "A second lab hit gold level the same week, with a general model. The frontier moved twice in days.",
  "key_numbers": [
    {"label": "Reported IMO 2025 score (gold threshold that year)", "value": "35 of 42", "source_ref": "corroborating_source"},
    {"label": "Problems solved (of 6; Problem 6 not attempted to a solution)", "value": "5", "source_ref": "corroborating_source"},
    {"label": "Former IMO medalists grading each proof independently", "value": "3", "source_ref": "corroborating_source"}
  ],
  "status": "industry report",
  "primary_source": {"title": "OpenAI experimental reasoning LLM achieves gold medal-level performance on the IMO (announcement and published proofs)", "authors": "Alexander Wei (OpenAI)", "venue": "OpenAI announcement, 19 July 2025; proofs at github.com/aw31/openai-imo-2025-proofs", "year": 2025, "url": "https://github.com/aw31/openai-imo-2025-proofs/"},
  "corroborating_source": {"title": "OpenAI Model Earns Gold-Medal Score at International Math Olympiad", "publisher": "Scientific American", "url": "https://www.scientificamerican.com/article/openai-model-earns-gold-medal-score-at-international-math-olympiad-and/"},
  "caveats": "This is a lab-reported evaluation, not an IMO-certified result: the model was not officially entered, its grading was by former medalists engaged by OpenAI rather than by IMO coordinators, and the announcement does not establish a complete independent audit of the evaluation conditions. 'Gold medal-level score' is numerically accurate against the 35-point threshold; 'won an IMO gold medal' would not be. The model was experimental and unreleased at announcement."
}
```

### AI-023 — 2026 — Fermat's Last Theorem formalised in Lean (Anthropic/Claude)

```json
{
  "id": "AI-023",
  "year": 2026,
  "title": "Fermat's Last Theorem formalised in Lean by an AI system",
  "people": ["Andrew Wiles", "Richard Taylor", "Tianyi Peng"],
  "organisation": "Anthropic (formalisation by Claude-based agents; original proof: Wiles and Taylor, 1994–95)",
  "what_happened": "On 4 September 2026 Anthropic published a complete Lean formalisation of Fermat's Last Theorem — Wiles and Taylor's 1994–95 proof — produced by its Claude-based agents: a development of some 13 million lines across 29,500 theorems proving Mathlib's FermatLastTheorem statement with standard axioms only. Kevin Buzzard independently compiled the development, confirmed the statement against Mathlib's, and checked it with the independent nanoda kernel; a from-scratch build of 60,475 modules completed in 5 hours 32 minutes.",
  "why_it_matters": "One of the hardest human proofs of the twentieth century became machine-checked end to end, showing AI formalisation can now carry research-level mathematics at full scale — the formal counterpart of the IMO results.",
  "banzai_line": "Wiles proved it by hand over years. A machine re-proved every step so a kernel can check it.",
  "key_numbers": [
    {"label": "Formalisation size (Anthropic's reported figures)", "value": "13 million lines, 29,500 theorems", "source_ref": "primary_source"},
    {"label": "From-scratch build (modules; wall time)", "value": "60,475 modules in 5h32m", "source_ref": "corroborating_source"}
  ],
  "status": "industry report",
  "primary_source": {"title": "Formalizing Fermat's Last Theorem", "authors": "Anthropic", "venue": "Anthropic research post, 4 September 2026", "year": 2026, "url": "https://www.anthropic.com/research/formalizing-fermats-last-theorem"},
  "corroborating_source": {"title": "FLT: Anthropic has beaten me to it", "publisher": "Kevin Buzzard, Xena Project (Imperial College London)", "url": "https://xenaproject.wordpress.com/2026/09/04/flt-anthropic-has-beaten-me-to-it/"},
  "additional_sources": [
    {"title": "anthropics/fermats-last-theorem (repository)", "publisher": "Anthropic (GitHub)", "url": "https://github.com/anthropics/fermats-last-theorem"}
  ],
  "caveats": "Status note: an industry report, independently corroborated by Buzzard's compile, comparator and kernel checks — not a peer-reviewed paper. The theorem itself is Wiles and Taylor's human proof (1995); the 2026 breakthrough is its complete formalisation. A second, 30-hour run reported in November 2026 is less established and is not relied on here. Related proof record: MN-THM-000033 (labelled related milestone, not a proof, per spec §5)."
}
```

### AI-024 — 2026 — Poincaré Conjecture formalised in Lean (two independent teams)

```json
{
  "id": "AI-024",
  "year": 2026,
  "title": "The Poincaré Conjecture formalised in Lean, twice independently",
  "people": ["Ziyang Qin", "Yuan Liao", "Ayush Khaitan", "Bennett Chow", "Bin Dong"],
  "organisation": "Qin–Liao–Khaitan–Chow (Cornell / UCSD / Princeton PLI) and FrenzyMath (Zhang, Delaval, Chen, Chen, Xu, Liao, Jiang, Liu, Dong)",
  "what_happened": "In autumn 2026 two independent teams produced complete Lean formalisations of the Hamilton–Perelman proof of the three-dimensional Poincaré Conjecture. Qin, Liao, Khaitan and Chow (27 September) proved Mathlib's stated Poincaré conjecture; FrenzyMath (6 October) formalised the Morgan–Tian account, with comparator and Nanoda kernel checks, and Deep Bhattacharjee independently rebuilt and replayed the FrenzyMath development and audited its statement on 10 October.",
  "why_it_matters": "Perelman's proof — long among the hardest for humans to verify in full — became machine-checked by two independent formalisations, the strongest form of corroboration formal mathematics offers.",
  "banzai_line": "Perelman's proof defeated human checking for years. Two separate machine formalisations now check every step, independently. That settles it.",
  "key_numbers": [
    {"label": "Independent complete formalisations", "value": "2", "source_ref": "primary_source"}
  ],
  "status": "preprint",
  "primary_source": {"title": "A Lean Formalization of the Hamilton–Perelman Proof of the Three-Dimensional Poincaré Conjecture", "authors": "Ziyang Qin, Yuan Liao, Ayush Khaitan, Bennett Chow", "venue": "arXiv:2609.33842, 27 September 2026", "year": 2026, "url": "https://arxiv.org/pdf/2609.33842v1"},
  "corroborating_source": {"title": "An AI-Assisted Formalization of the Poincaré Conjecture", "publisher": "FrenzyMath (arXiv:2610.08329, 6 October 2026)", "url": "https://arxiv.org/pdf/2610.08329"},
  "additional_sources": [
    {"title": "Independent check archive (Bhattacharjee)", "publisher": "Zenodo record 23288534, 10 October 2026", "url": "http://zenodo.org/records/23288534"}
  ],
  "caveats": "Status note: both formalisations are arXiv preprints, not peer-reviewed papers; corroboration rests on the two independent developments agreeing on Mathlib's statement, comparator checks, independent-kernel replays and Bhattacharjee's independent rebuild. The theorem is Perelman's (2002–03), completing Hamilton's programme; the breakthrough is its formalisation. FrenzyMath authors are listed by surname as in the arXiv record — full names to be completed at staging. The separate October 2026 claim about the smooth four-dimensional Poincaré conjecture is a different problem and is not included. Related proof record: MN-THM-000034 (labelled related milestone, not a proof, per spec §5)."
}
```

### AI-025 — 2026 — Riemann Hypothesis proved in Lean (Alpöge, with Claude)

```json
{
  "id": "AI-025",
  "year": 2026,
  "title": "The Riemann Hypothesis proved in Lean, machine-verified",
  "people": ["Levent Alpöge", "Luke Sernau"],
  "organisation": "Anthropic (Alpöge, working with Claude; Sernau's shorter editions; verification by the Lean FRO, the Mathlib Initiative and Andrew Sutherland, MIT)",
  "what_happened": "On 20 November 2026 Levent Alpöge released a complete Lean proof of the Riemann Hypothesis and the Generalised Riemann Hypothesis for Dirichlet L-functions, produced working with Claude between October and November 2026. On 21 November the Lean FRO and Mathlib Initiative jointly certified the statement and proof, and Andrew Sutherland independently compiled all 175,187 modules of the original, replayed it under multiple kernels including formally verified ones, and confirmed the proved theorems match Mathlib's RiemannHypothesis statement; Luke Sernau's shorter editions (299,902 readable and 76,149 compact code lines) passed the same checks.",
  "why_it_matters": "The most famous open problem in mathematics was settled by a machine-checked proof — a result no human has yet read through, which changed what 'proved' can mean and made independent machine re-verification, rather than human refereeing, the load-bearing check.",
  "banzai_line": "The Riemann Hypothesis fell to a proof no human has read, checked by machines instead. Mathematics changed that week.",
  "key_numbers": [
    {"label": "Modules in Alpöge's original proof, independently compiled with zero errors", "value": "175,187", "source_ref": "corroborating_source"},
    {"label": "Sernau shorter editions (code lines, readable / compact)", "value": "299,902 / 76,149", "source_ref": "additional_sources[0]"}
  ],
  "status": "industry report",
  "primary_source": {"title": "Remark (Riemann Hypothesis announcement)", "authors": "Levent Alpöge", "venue": "alpo.ge, 20 November 2026", "year": 2026, "url": "https://alpo.ge/remark.pdf"},
  "corroborating_source": {"title": "Lean verification of the Riemann Hypothesis (joint statement)", "publisher": "Lean FRO and Mathlib Initiative, 21 November 2026", "url": "https://leanprover-community.github.io/blog/posts/riemann-hypothesis/"},
  "additional_sources": [
    {"title": "Verification files for the Lean proof of the Riemann Hypothesis", "publisher": "Andrew Sutherland (MIT)", "url": "https://math.mit.edu/~drew/grh/"}
  ],
  "caveats": "Status note: an announcement with independent community certification, not a peer-reviewed paper — as of 3 December 2026 no complete human-readable account of the proof exists and no mathematician has read it through; the Clay prize process is separate. The Grand Riemann Hypothesis, the Extended Riemann Hypothesis and Selberg-class GRH remain unproven. MATHNET's proof record states the full boundary. Related proof record: MN-THM-000032 (labelled related milestone, not a proof, per spec §5)."
}
```

**Staging notes:** (1) AI-020 `people` must expand to the Nature paper's full author
list. (2) AI-024 FrenzyMath full names to complete from arXiv:2610.08329.
(3) AI-023–025 cross-links to MN-THM-000033/34/32 must carry the spec §5 label
"related milestone, not a proof" and stay outside the proof counts/graph/search.
(4) Re-run R18 (incl. R18h digit rule — all draft `banzai_line`s are digit-free and
16–19 words; verified by script at prep time).

---

## 2. Rejected / deferred candidates

| Candidate | Verdict | Reason |
|---|---|---|
| IMO 2026 perfect-score claims (42/42, two labs) | **Rejected for now** | Lab-reported only; the IMO has published no statement or grading on them. Revisit if official grading appears. |
| AlphaEvolve (2025) | **Deferred** | Plausible (matrix-multiplication and open-problem results) but not verified against primary sources in this pass; needs the same treatment as FunSearch before admission. First candidate next round. |
| AlphaGeometry 2 standalone (84% of IMO geometry 2000–2024) | **Folded into AI-020** | Its live IMO 2024 result is the milestone; the benchmark figure can be added as a key number at staging from the AG2 paper. |
| Harmonic Aristotle IMO 2025 (5/6, Lean) | **Deferred** | Lab-reported; grading basis not established in sources read. Revisit with primary documentation. |
| ChatGPT / GPT-4 / GPT-5 launches | **Rejected** | Product launches without published primary numbers (spec §8 precedent: InstructGPT carries the method). |
| Navier–Stokes / Yang–Mills / Weil AI claims | **Held** | Under MATHNET's landmark verification gates; not documented breakthroughs until fidelity/verification passes. |
| LeNet-5, LSTM, ResNet, Seq2Seq, AlphaZero, Chinchilla, DQN (pre-2023) | **Queued backfill** | Spec §8 already names LeNet-5 first candidate; outside this round's 2023–2026 scope. Chronological insertion keeps ids stable (new ids AI-026+ regardless of year). |

---

## 3. Facts bar spec (derived status strip for the Breakthroughs view)

### 3.1 What it shows (all derived, never hand-typed)

A single strip under the §3 intro copy, mirroring the Established status bar's honesty
rules — every number recomputed from `model/ai-breakthroughs.json` at build time:

| Cell | Derivation |
|---|---|
| **Documented milestones** | `len(entries)` |
| **Span** | `min(year) – max(year)` |
| **By evidence type** | counts per `status` in enum order (peer-reviewed · competition result · preprint · industry report); zero-count kinds omitted |
| **Latest milestone** | entry with max `(year, id)` — year + short title |
| **People credited** | count of distinct `people` strings across entries |
| **Organisations** | count of distinct `organisation` strings (display-capped: distinct count only, no list) |

Worked example after this expansion stages (computed at prep time from the current 14
entries plus the 11 drafts above): **25 documented milestones · 1958–2026 ·
15 peer-reviewed · 5 competition results · 2 preprints · 3 industry reports ·
latest: 2026, the Riemann Hypothesis proved in Lean · 217 people credited**. The strip carries the standing line: "Counts are
computed from the entries below. Milestones are documented results, not proofs —
nothing here is counted in MATHNET's proof collection."

### 3.2 Rendering

- Placement: top of `#view-breakthroughs`, directly under the intro copy and above the
  timeline; same visual family as the Established status bar but with the
  Breakthroughs' own chip styling (spec §4.5 — no proof iconography, no "verified"
  wording).
- Each status count links to its §2.3 definition (existing legend/tooltip).
- "Latest milestone" links to that card (`#ai=AI-025` fragment per spec §9.4).
- Mobile: wraps to two rows; no horizontal scroll (the Increment 3 tab-cue lesson).

### 3.3 Guard design (proposed R31, extending R18)

- **R31a** — recompute every facts-bar figure from `ai-breakthroughs.json` in the test
  and assert equality with the rendered strip (parse the strip's data attributes, which
  the generator emits from the same computed dict — single source, two renderings).
- **R31b** — segregation: facts-bar numbers never appear in, and never alter, any proof
  count (extends R18f: proof counts computed from `mathnet-model-v1.json` alone; assert
  the strip contains no MN- identifiers and none of "verified proof" / "Lean-verified"
  / "MATHNET-verified", extending R18g to the strip).
- **R31c** — "Latest milestone" equals the entry with max `(year, id)`; its fragment
  link resolves to a rendered card.
- **Break-proofs:** (1) hand-edit the rendered total → R31a fails; (2) add a fake
  entry to a mutated JSON copy without rebuilding → R31a fails on span/counts;
  (3) inject "Lean-verified" into the strip → R31b fails; (4) point the latest link at
  AI-001 → R31c fails. Each must fail R31 alone.

---

## 4. "SI" glossary draft (Learn glossary)

Proposed entry, in the established glossary format (term · plain definition · example).
No consciousness or sentience claim (spec §3).

> **SI — synthetic intelligence.** Jake's term for artificial intelligence: intelligence
> built by people, in machines, rather than grown in a brain. MATHNET uses "AI/SI"
> together for the breakthroughs section. The term describes what the systems do —
> learn, reason, prove, predict — and makes no claim that they are conscious or alive.
> *Example: "AI/SI Breakthroughs — documented milestones, not proofs."*

**R28c note for staging:** glossary examples normally occur in a theorem record; this
example occurs in the Breakthroughs intro copy. Either extend R28c's example-occurrence
corpus to include the Breakthroughs intro, or record SI as a guide-only entry with the
occurrence check scoped to Learn/Breakthroughs text. Do not fabricate a theorem example.
