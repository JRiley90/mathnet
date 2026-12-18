# MATHNET v38 Breakthroughs post-build evidence pack — 18 Dec 2026
UPLOAD CLEARED: NO pending Gemini audit of this pack. £0, no upload/push/deploy/share.
Exact identity reproduced in real tree: model/generated-prototype-v38.html 2,414,576B SHA-256 9b91a03cee317a3dbf23ee13c8cac6a412d8f11364f5397626e6bff0b3272283 marker v38-42918de968d2 (35,424B spare under 2,450,000B).
Payload v2 only: sha256 cd94a5cc660d6bc2cdf7b1296afeec76b0aa5e235c0c0ad87775c702f73b3073; v1 never staged.
Breakthroughs 14->25 AI-001..AI-025 contiguous; Jumper normalised John Jumper, 254 credited; Established model + Lab byte-unchanged (63/49).
Manifest SHA-256:
- model/generated-prototype-v38.html 9b91a03cee317a3dbf23ee13c8cac6a412d8f11364f5397626e6bff0b3272283
- model/ai-breakthroughs.json 5d9f7b83c8ef3affd6b54b22b0eabd4897ebcaefd950e547048ff4faa8695fcc
- model/build_prototype.py b7af1475d373eaded7532dd39e00d527ff1564b6e14696943976f7d6913f2ef2
- model/test_prototype.py 0930ff34a4347de875b39d0fec467254a3c54c6dacd5cf8a282f37f14ea1703e
- model/mathnet-model-v1.json 96b920596f35c83f81af157e2ea32d1e3de8063a25431c7cf0fec1bb88da4d94
- model/research-preprints.json 23758627463224bcc38185396455d1eccf91f235f479ca8c3013cd04d3ba70fc
Full suite real tree + PRE-FLIGHT OK 7/7: cycle24-work/v38-staging/preflight.log (R18 25 pass, R35 pass, R40 total/critical-path 1,828,946B<=2,150,000B pass, R51 pass, committed FRESH, anchor OK).
Sabotage 5/5 CAUGHT: R18 MN-THM, R35 http zenodo, stale count 14, invented Banzai number, NQE 8.7 injection.
Note: two earlier suite runs failed only perf R35/R40 under loadmax 10.7 (contaminated); preflight run loadmax 3.11/4.99 all pass — perf verdict from clean window.
Next: Drive evidence Doc with AI-015..025 full JSON + diffs, Gemini upload-clearance, then Jake taps/CI/deploy/live check.

## Diff vs backup (14 records)
First 14 records: byte-semantically identical
Added AI-015..AI-025 (11 records). Full JSON below for Gemini audit.

### AI-015 FunSearch: first LLM discoveries on open mathematics problems
```json
{
 "id": "AI-015",
 "year": 2023,
 "title": "FunSearch: first LLM discoveries on open mathematics problems",
 "people": [
  "Bernardino Romera-Paredes",
  "Mohammadamin Barekatain",
  "Alexander Novikov",
  "Matej Balog",
  "M. Pawan Kumar",
  "Emilien Dupont",
  "Francisco J. R. Ruiz",
  "Jordan S. Ellenberg",
  "Pengming Wang",
  "Omar Fawzi",
  "Pushmeet Kohli",
  "Alhussein Fawzi"
 ],
 "organisation": "Google DeepMind (Jordan S. Ellenberg: University of Wisconsin–Madison; Omar Fawzi: École Normale Supérieure de Lyon)",
 "what_happened": "FunSearch pairs a pretrained large language model with a systematic evaluator in an evolutionary loop that searches for programs describing how to solve a problem, rather than for the solution itself. Applied to the cap set problem in extremal combinatorics, it discovered a cap set of size 512 in dimension 8 — larger than any previously known — and raised the best lower bound on the asymptotic cap set capacity from 2.2180 to 2.2202, the largest improvement in 20 years. It also found online bin-packing heuristics improving on widely used baselines.",
 "why_it_matters": "FunSearch produced the first new, verifiable discoveries on established open problems made with a large language model, and its output — programs revealing how solutions are constructed — is inspectable in a way raw answers are not.",
 "banzai_line": "It wrote programs that build the answers, not just answers. First real discoveries ever made by a language model.",
 "key_numbers": [
  {
   "label": "Largest cap set found in dimension 8 (previous best construction: 496)",
   "value": "512",
   "source_ref": "primary_source"
  },
  {
   "label": "Asymptotic cap set capacity lower bound (improved from 2.2180)",
   "value": "2.2202",
   "source_ref": "primary_source"
  }
 ],
 "status": "peer-reviewed",
 "primary_source": {
  "title": "Mathematical discoveries from program search with large language models",
  "authors": "Bernardino Romera-Paredes, Mohammadamin Barekatain, Alexander Novikov, Matej Balog, M. Pawan Kumar, Emilien Dupont, Francisco J. R. Ruiz, Jordan S. Ellenberg, Pengming Wang, Omar Fawzi, Pushmeet Kohli, Alhussein Fawzi",
  "venue": "Nature 625, 468–475 (published online 14 December 2023)",
  "year": 2023,
  "url": "https://www.nature.com/articles/s41586-023-06924-6"
 },
 "corroborating_source": {
  "title": "FunSearch: Making new discoveries in mathematical sciences using Large Language Models",
  "publisher": "Google DeepMind",
  "url": "https://deepmind.google/blog/funsearch-making-new-discoveries-in-mathematical-sciences-using-large-language-models/"
 },
 "caveats": "FunSearch improved lower bounds on an open problem; it did not solve the cap set problem — the exact maximum in dimension 8 and the true capacity remain unknown, with the best upper bound at 2.756 (Ellenberg–Gijswijt 2017). Attribution detail: FunSearch's own discovered program first improved the capacity bound to 2.2184; the final 2.2202 came after the authors inspected the discovered program, noticed its symmetry, and ran a further human-guided symmetric search described in the paper. The corroborating source is DeepMind's own account, not independent coverage; the peer-reviewed Nature paper is the evidence."
}
```

### AI-016 GraphCast: learned weather forecasting beats the best operational system
```json
{
 "id": "AI-016",
 "year": 2023,
 "title": "GraphCast: learned weather forecasting beats the best operational system",
 "people": [
  "Remi Lam",
  "Alvaro Sanchez-Gonzalez",
  "Matthew Willson",
  "Peter Wirnsberger",
  "Meire Fortunato",
  "Ferran Alet",
  "Suman Ravuri",
  "Timo Ewalds",
  "Zach Eaton-Rosen",
  "Weihua Hu",
  "Alexander Merose",
  "Stephan Hoyer",
  "George Holland",
  "Oriol Vinyals",
  "Jacklynn Stott",
  "Alexander Pritzel",
  "Shakir Mohamed",
  "Peter Battaglia"
 ],
 "organisation": "Google DeepMind and Google Research",
 "what_happened": "GraphCast, a graph neural network trained directly on the ECMWF ERA5 reanalysis archive, predicts hundreds of weather variables for the next 10 days at 0.25° global resolution in under one minute on a single Cloud TPU. In the Science evaluation it significantly outperformed ECMWF's HRES — then the most accurate operational deterministic forecasting system — on 90% of 1,380 verification targets, and supported better severe-event prediction including tropical cyclone tracking.",
 "why_it_matters": "GraphCast showed a learned model could beat the best physics-based operational forecast at a fraction of the compute, opening the operational era of machine-learning weather prediction.",
 "banzai_line": "It learned weather from history, not physics equations, and out-forecast the best system on Earth. In under a minute.",
 "key_numbers": [
  {
   "label": "Verification targets on which GraphCast significantly outperformed ECMWF HRES",
   "value": "90% of 1,380",
   "source_ref": "primary_source"
  },
  {
   "label": "Forecast horizon and resolution",
   "value": "10 days at 0.25° latitude–longitude",
   "source_ref": "primary_source"
  },
  {
   "label": "Time to generate a 10-day forecast",
   "value": "under 1 minute",
   "source_ref": "primary_source"
  }
 ],
 "status": "peer-reviewed",
 "primary_source": {
  "title": "Learning skillful medium-range global weather forecasting",
  "authors": "Remi Lam, Alvaro Sanchez-Gonzalez, Matthew Willson, Peter Wirnsberger, Meire Fortunato, Ferran Alet, Suman Ravuri, Timo Ewalds, Zach Eaton-Rosen, Weihua Hu, Alexander Merose, Stephan Hoyer, George Holland, Oriol Vinyals, Jacklynn Stott, Alexander Pritzel, Shakir Mohamed, Peter Battaglia",
  "venue": "Science 382(6677), 1416–1421 (22 December 2023)",
  "year": 2023,
  "url": "https://pubmed.ncbi.nlm.nih.gov/37962497/"
 },
 "corroborating_source": {
  "title": "Weather research — GraphCast (Science 2023; Science Breakthrough of the Year runner-up 2023; MacRobert Award 2024)",
  "publisher": "Google for Developers (WeatherNext)",
  "url": "https://developers.google.com/weathernext/guides/research"
 },
 "caveats": "GraphCast is a deterministic forecast: it predicts a single best-estimate trajectory, not the probability distribution of possible weather, which operational decisions also need — the gap GenCast (AI-019) later addressed. The comparison is against ECMWF's deterministic HRES on the paper's verification targets and period; operational centres have since integrated ML models alongside physics-based systems rather than replacing them outright."
}
```

### AI-017 AlphaGeometry: olympiad geometry without human demonstrations
```json
{
 "id": "AI-017",
 "year": 2024,
 "title": "AlphaGeometry: olympiad geometry without human demonstrations",
 "people": [
  "Trieu H. Trinh",
  "Yuhuai Wu",
  "Quoc V. Le",
  "He He",
  "Thang Luong"
 ],
 "organisation": "Google DeepMind (He He: New York University)",
 "what_happened": "AlphaGeometry is a neuro-symbolic theorem prover for Euclidean plane geometry: a neural language model trained from scratch on large-scale synthetic data guides a symbolic deduction engine through the branching choices of a proof, sidestepping any need for human demonstrations. On the IMO-AG-30 test set of 30 recent olympiad-level geometry problems it solved 25, against 10 for the previous best method, approaching the average International Mathematical Olympiad gold medallist.",
 "why_it_matters": "AlphaGeometry showed that synthetic-data training plus symbolic deduction could reach near-gold-medallist level on olympiad geometry — the first AI system to approach that standard on a full olympiad problem class.",
 "banzai_line": "No human examples, millions of self-made theorems, and it nearly matched a gold medallist at olympiad geometry. Pure self-teaching.",
 "key_numbers": [
  {
   "label": "IMO-AG-30 problems solved (of 30)",
   "value": "25",
   "source_ref": "primary_source"
  },
  {
   "label": "Problems solved by the previous best method (same test set)",
   "value": "10",
   "source_ref": "primary_source"
  },
  {
   "label": "Average IMO gold medallist score on the same problems (paper's comparison)",
   "value": "25.9",
   "source_ref": "primary_source"
  }
 ],
 "status": "peer-reviewed",
 "primary_source": {
  "title": "Solving olympiad geometry without human demonstrations",
  "authors": "Trieu H. Trinh, Yuhuai Wu, Quoc V. Le, He He, Thang Luong",
  "venue": "Nature 625, 476–482 (17 January 2024)",
  "year": 2024,
  "url": "https://www.nature.com/articles/s41586-023-06747-5"
 },
 "corroborating_source": {
  "title": "Solving olympiad geometry without human demonstrations (open-access record)",
  "publisher": "PubMed Central",
  "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC10794143/"
 },
 "caveats": "The 25-of-30 result is on a benchmark of past olympiad geometry problems formalised for the system, not a live competition entry; problems had to be translated into AlphaGeometry's formal language first. It covers Euclidean plane geometry only — one of the IMO's problem classes. Its successor AlphaGeometry 2 later solved the IMO 2024 geometry problem live (see AI-020)."
}
```

### AI-018 AlphaFold 3: one model for the structures of biomolecular complexes
```json
{
 "id": "AI-018",
 "year": 2024,
 "title": "AlphaFold 3: one model for the structures of biomolecular complexes",
 "people": [
  "Josh Abramson",
  "Jonas Adler",
  "Jack Dunger",
  "Richard Evans",
  "Tim Green",
  "Alexander Pritzel",
  "Olaf Ronneberger",
  "Lindsay Willmore",
  "Andrew J. Ballard",
  "Joshua Bambrick",
  "Sebastian W. Bodenstein",
  "David A. Evans",
  "Chia-Chun Hung",
  "Michael O'Neill",
  "David Reiman",
  "Kathryn Tunyasuvunakool",
  "Zachary Wu",
  "Akvilė Žemgulytė",
  "Eirini Arvaniti",
  "Charles Beattie",
  "Ottavia Bertolli",
  "Alex Bridgland",
  "Alexey Cherepanov",
  "Miles Congreve",
  "Alexander I. Cowen-Rivers",
  "Andrew Cowie",
  "Michael Figurnov",
  "Fabian B. Fuchs",
  "Hannah Gladman",
  "Rishub Jain",
  "Yousuf A. Khan",
  "Caroline M. R. Low",
  "Kuba Perlin",
  "Anna Potapenko",
  "Pascal Savy",
  "Sukhdeep Singh",
  "Adrian Stecuła",
  "Ashok Thillaisundaram",
  "Catherine Tong",
  "Sergei Yakneen",
  "Ellen D. Zhong",
  "Michał Zieliński",
  "Augustin Žídek",
  "Victor Bapst",
  "Pushmeet Kohli",
  "Max Jaderberg",
  "Demis Hassabis",
  "John Jumper"
 ],
 "organisation": "Google DeepMind and Isomorphic Labs",
 "what_happened": "AlphaFold 3 replaces AlphaFold 2's structure module with a diffusion-based architecture that predicts the joint structure of biomolecular complexes — proteins together with nucleic acids, small molecules, ions and modified residues — within a single unified framework. It achieved far greater accuracy than state-of-the-art docking tools on protein–ligand interactions (76.4% of PoseBusters ligands placed within 2 Å), much higher accuracy than nucleic-acid-specific predictors, and substantially higher antibody–antigen accuracy than AlphaFold-Multimer v2.3.",
 "why_it_matters": "AlphaFold 3 extended structure prediction from single proteins to the interacting complexes that drug discovery and cell biology actually study, beating tools specialised for each task with one model.",
 "banzai_line": "AlphaFold grew up: now it predicts how proteins grab drugs, DNA and each other — the interactions life runs on.",
 "key_numbers": [
  {
   "label": "PoseBusters protein–ligand success rate (ligand within 2 Å r.m.s.d.)",
   "value": "76.4%",
   "source_ref": "primary_source"
  }
 ],
 "status": "peer-reviewed",
 "primary_source": {
  "title": "Accurate structure prediction of biomolecular interactions with AlphaFold 3",
  "authors": "Josh Abramson, Jonas Adler, Jack Dunger, Richard Evans, Tim Green, Alexander Pritzel, Olaf Ronneberger, Lindsay Willmore, Andrew J. Ballard, et al.",
  "venue": "Nature 630, 493–500 (8 May 2024)",
  "year": 2024,
  "url": "https://www.nature.com/articles/s41586-024-07487-w"
 },
 "corroborating_source": {
  "title": "Accurate structure prediction of biomolecular interactions with AlphaFold 3 (index record)",
  "publisher": "PubMed",
  "url": "https://pubmed.ncbi.nlm.nih.gov/38718835/"
 },
 "caveats": "AlphaFold 3 predicts static structures, not dynamics or binding affinities, and the paper reports failure modes including stereochemistry errors and occasional hallucinated structured regions in disordered segments. At launch the model was available through a server for non-commercial use rather than as open weights, which limited independent reproduction until open reimplementations appeared."
}
```

### AI-019 GenCast: probabilistic weather forecasting beats the operational ensemble
```json
{
 "id": "AI-019",
 "year": 2024,
 "title": "GenCast: probabilistic weather forecasting beats the operational ensemble",
 "people": [
  "Ilan Price",
  "Alvaro Sanchez-Gonzalez",
  "Ferran Alet",
  "Tom R. Andersson",
  "Andrew El-Kadi",
  "Dominic Masters",
  "Timo Ewalds",
  "Jacklynn Stott",
  "Shakir Mohamed",
  "Peter Battaglia",
  "Remi Lam",
  "Matthew Willson"
 ],
 "organisation": "Google DeepMind",
 "what_happened": "GenCast is a diffusion-based probabilistic weather model, adapted to the spherical geometry of the Earth and trained on four decades of ERA5 reanalysis data, that generates ensembles of stochastic 15-day global forecasts for more than 80 surface and atmospheric variables. Tested on 2019 data after training to 2018, it showed greater skill than ECMWF's ENS — the top operational ensemble system — on 97.2% of 1,320 evaluated targets, and better predicted extreme weather, tropical cyclone tracks and wind power production.",
 "why_it_matters": "GenCast was the first machine-learning system to outperform the world's best operational ensemble forecast, showing learned models can quantify forecast uncertainty — the quantity real weather decisions depend on — and not just a single best guess.",
 "banzai_line": "Weather is about odds, not certainties. This model learned the odds themselves and beat the best forecast system alive.",
 "key_numbers": [
  {
   "label": "Targets on which GenCast had greater skill than ECMWF ENS",
   "value": "97.2% of 1,320",
   "source_ref": "primary_source"
  },
  {
   "label": "Forecast horizon, steps and variables",
   "value": "15 days, 12-hour steps, more than 80 variables at 0.25°",
   "source_ref": "primary_source"
  },
  {
   "label": "Time to generate one ensemble member forecast (single Cloud TPU v5)",
   "value": "8 minutes",
   "source_ref": "primary_source"
  }
 ],
 "status": "peer-reviewed",
 "primary_source": {
  "title": "Probabilistic weather forecasting with machine learning",
  "authors": "Ilan Price, Alvaro Sanchez-Gonzalez, Ferran Alet, Tom R. Andersson, Andrew El-Kadi, Dominic Masters, Timo Ewalds, Jacklynn Stott, Shakir Mohamed, Peter Battaglia, Remi Lam, Matthew Willson",
  "venue": "Nature 637, 84–90 (published online 4 December 2024)",
  "year": 2024,
  "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC11666454/"
 },
 "corroborating_source": {
  "title": "GenCast predicts weather and the risks of extreme conditions with state-of-the-art accuracy",
  "publisher": "Google DeepMind",
  "url": "https://deepmind.google/blog/gencast-predicts-weather-and-the-risks-of-extreme-conditions-with-sota-accuracy/"
 },
 "caveats": "Status note: the milestone is documented in the peer-reviewed Nature paper; the corroborating source is DeepMind's own account. The evaluation is a retrospective test on 2019 data against the ENS version of that period, at 0.25° resolution; operational adoption still requires the data-assimilation and verification machinery of national weather centres, which GenCast does not replace."
}
```

### AI-020 AlphaProof and AlphaGeometry 2 reach IMO silver-medal standard
```json
{
 "id": "AI-020",
 "year": 2024,
 "title": "AlphaProof and AlphaGeometry 2 reach IMO silver-medal standard",
 "people": [
  "Thomas Hubert",
  "Rishi Mehta",
  "Laurent Sartran",
  "Miklós Z. Horváth",
  "Goran Žužić",
  "Eric Wieser",
  "Aja Huang",
  "Julian Schrittwieser",
  "Yannick Schroecker",
  "Hussain Masoom",
  "Ottavia Bertolli",
  "Tom Zahavy",
  "Amol Mandhane",
  "Jessica Yung",
  "Iuliya Beloshapka",
  "Borja Ibarz",
  "Vivek Veeriah",
  "Lei Yu",
  "Oliver Nash",
  "Paul Lezeau",
  "Salvatore Mercuri",
  "Calle Sönne",
  "Bhavik Mehta",
  "Alex Davies",
  "Daniel Zheng",
  "Fabian Pedregosa",
  "Yin Li",
  "Ingrid von Glehn",
  "Mark Rowland",
  "Samuel Albanie",
  "Ameya Velingker",
  "Simon Schmitt",
  "Edward Lockhart",
  "Edward Hughes",
  "Henryk Michalewski",
  "Nicolas Sonnerat",
  "Demis Hassabis",
  "Pushmeet Kohli",
  "David Silver",
  "Thang Luong"
 ],
 "organisation": "Google DeepMind (AlphaProof development led by Hubert, Mehta and Sartran; AlphaGeometry 2 led by Luong; full teams in the Nature paper)",
 "what_happened": "At the 2024 International Mathematical Olympiad in Bath, DeepMind's combined system solved four of the six problems for 28 of 42 points — the top end of the silver-medal range, one point below that year's gold threshold of 29, and the first medal-level IMO performance by an AI system. AlphaProof, a reinforcement-learning agent that proves statements in Lean, solved two algebra problems and the competition's hardest problem (solved by only five human contestants); AlphaGeometry 2 proved the geometry problem within 19 seconds of receiving its formalisation. Solutions were scored under IMO rules by Timothy Gowers and Joseph Myers.",
 "why_it_matters": "This was the first time an AI system reached medal standard at the IMO, and it did so with machine-checked formal proofs — every AlphaProof solution was verified by the Lean kernel, not merely judged plausible.",
 "banzai_line": "Silver at the maths olympiad, with proofs a computer kernel checked line by line. Nobody had done that before.",
 "key_numbers": [
  {
   "label": "IMO 2024 score (gold threshold that year: 29)",
   "value": "28 of 42",
   "source_ref": "primary_source"
  },
  {
   "label": "Problems solved (of 6; both combinatorics problems unsolved)",
   "value": "4",
   "source_ref": "primary_source"
  },
  {
   "label": "AlphaGeometry 2 time on the geometry problem, after formalisation",
   "value": "19 seconds",
   "source_ref": "primary_source"
  },
  {
   "label": "Human contestants who solved the hardest problem AlphaProof solved",
   "value": "5",
   "source_ref": "primary_source"
  }
 ],
 "status": "competition result",
 "primary_source": {
  "title": "Olympiad-level formal mathematical reasoning with reinforcement learning",
  "authors": "Thomas Hubert, Rishi Mehta, et al.",
  "venue": "Nature (published online 12 November 2025)",
  "year": 2025,
  "url": "https://www.nature.com/articles/s41586-025-09833-y"
 },
 "corroborating_source": {
  "title": "AI achieves silver-medal standard solving International Mathematical Olympiad problems",
  "publisher": "Google DeepMind",
  "url": "https://deepmind.google/blog/ai-solves-imo-problems-at-silver-medal-level/"
 },
 "additional_sources": [
  {
   "title": "AI Reaches Silver-Medal Level at This Year's Math Olympiad",
   "publisher": "Scientific American",
   "url": "https://www.scientificamerican.com/article/ai-reaches-silver-medal-level-at-this-years-math-olympiad/"
  }
 ],
 "caveats": "Status note: the milestone is a competition result (IMO 2024), documented in the peer-reviewed Nature paper of November 2025; the entry year is the competition year. The system was not a contestant and received no medal — 28 points is a medal-equivalent score. Experts first translated the problems into formal languages (Lean for AlphaProof), and AlphaProof took up to three days of computation on some problems against the contestants' 4.5 hours per paper. People list names the development leads; the full author list is in the Nature paper and must be expanded at staging."
}
```

### AI-021 Gemini Deep Think reaches IMO gold-medal standard, officially graded
```json
{
 "id": "AI-021",
 "year": 2025,
 "title": "Gemini Deep Think reaches IMO gold-medal standard, officially graded",
 "people": [
  "Google DeepMind Gemini team"
 ],
 "organisation": "Google DeepMind",
 "what_happened": "At the 66th International Mathematical Olympiad on Australia's Sunshine Coast in July 2025, an advanced version of Gemini with Deep Think solved five of the six problems perfectly for 35 of 42 points — exactly that year's gold-medal threshold. Unlike the 2024 systems it worked end to end in natural language, reading the official problem statements and writing human-readable proofs within the 4.5-hour competition time limit, with no translation into a formal language. Its solutions were officially graded and certified by IMO coordinators under the same criteria applied to student solutions, a first for an AI submission.",
 "why_it_matters": "This was the first AI result at gold-medal standard at the IMO, reached by a general-purpose reasoning model in ordinary mathematical prose under competition time limits — and the first to be certified by the competition's own graders.",
 "banzai_line": "Gold standard at the olympiad, in plain mathematical English, inside the time limit. The official graders certified it themselves.",
 "key_numbers": [
  {
   "label": "IMO 2025 score (gold threshold that year)",
   "value": "35 of 42",
   "source_ref": "primary_source"
  },
  {
   "label": "Problems solved perfectly (of 6; Problem 6 unsolved)",
   "value": "5",
   "source_ref": "primary_source"
  },
  {
   "label": "Time limit worked within, per paper",
   "value": "4.5 hours",
   "source_ref": "primary_source"
  }
 ],
 "status": "competition result",
 "primary_source": {
  "title": "Advanced version of Gemini with Deep Think officially achieves gold-medal standard at the International Mathematical Olympiad",
  "authors": "Google DeepMind",
  "venue": "Google DeepMind blog, 21 July 2025 (including IMO President Gregor Dolinar's confirmation)",
  "year": 2025,
  "url": "https://deepmind.google/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/"
 },
 "corroborating_source": {
  "title": "Google DeepMind's Gemini earns gold at the 2025 International Mathematical Olympiad",
  "publisher": "Notebookcheck",
  "url": "https://www.notebookcheck.net/Google-DeepMind-s-Gemini-earns-gold-at-the-2025-International-Mathematical-Olympiad.1064843.0.html"
 },
 "caveats": "The model was not a contestant and received no medal; 35 points equals the lowest gold score that year. The IMO's certification covers the solutions — that they are complete and correct — not the system, its process or the underlying model, and the IMO stated it cannot validate the methods. The advanced Deep Think version used was not the publicly available model at the time. People are credited to the Gemini team as named by DeepMind; no individual author list was published with the announcement."
}
```

### AI-022 OpenAI experimental model reports an IMO gold-level score
```json
{
 "id": "AI-022",
 "year": 2025,
 "title": "OpenAI experimental model reports an IMO gold-level score",
 "people": [
  "Alexander Wei",
  "Sheryl Hsu",
  "Noam Brown"
 ],
 "organisation": "OpenAI (MathGen team)",
 "what_happened": "OpenAI reported that an experimental general-purpose reasoning model solved five of the six IMO 2025 problems for 35 of 42 points — the year's gold threshold — evaluated under the same rules as human contestants: two 4.5-hour sessions, no tools or internet, reading the official problem statements and writing natural-language proofs. Each proof was graded independently by three former IMO medalists, with scores finalised after unanimous consensus, and the proofs were published. OpenAI states the capability came from general-purpose reinforcement learning and test-time compute scaling, not IMO-specific methods.",
 "why_it_matters": "A second, independent lab reached gold-level IMO performance in natural language within competition time limits, showing the 2025 result was a general capability of frontier reasoning models rather than one lab's specialised system.",
 "banzai_line": "A second lab hit gold level the same week, with a general model. The frontier moved twice in days.",
 "key_numbers": [
  {
   "label": "Reported IMO 2025 score (gold threshold that year)",
   "value": "35 of 42",
   "source_ref": "corroborating_source"
  },
  {
   "label": "Problems solved (of 6; Problem 6 not attempted to a solution)",
   "value": "5",
   "source_ref": "corroborating_source"
  },
  {
   "label": "Former IMO medalists grading each proof independently",
   "value": "3",
   "source_ref": "corroborating_source"
  }
 ],
 "status": "industry report",
 "primary_source": {
  "title": "OpenAI experimental reasoning LLM achieves gold medal-level performance on the IMO (announcement and published proofs)",
  "authors": "Alexander Wei (OpenAI)",
  "venue": "OpenAI announcement, 19 July 2025; proofs at github.com/aw31/openai-imo-2025-proofs",
  "year": 2025,
  "url": "https://github.com/aw31/openai-imo-2025-proofs/"
 },
 "corroborating_source": {
  "title": "OpenAI Model Earns Gold-Medal Score at International Math Olympiad",
  "publisher": "Scientific American",
  "url": "https://www.scientificamerican.com/article/openai-model-earns-gold-medal-score-at-international-math-olympiad-and/"
 },
 "caveats": "This is a lab-reported evaluation, not an IMO-certified result: the model was not officially entered, its grading was by former medalists engaged by OpenAI rather than by IMO coordinators, and the announcement does not establish a complete independent audit of the evaluation conditions. 'Gold medal-level score' is numerically accurate against the 35-point threshold; 'won an IMO gold medal' would not be. The model was experimental and unreleased at announcement."
}
```

### AI-023 Fermat's Last Theorem formalised in Lean by an AI system
```json
{
 "id": "AI-023",
 "year": 2026,
 "title": "Fermat's Last Theorem formalised in Lean by an AI system",
 "people": [
  "Andrew Wiles",
  "Richard Taylor",
  "Tianyi Peng"
 ],
 "organisation": "Anthropic (formalisation by Claude-based agents; original proof: Wiles and Taylor, 1994–95)",
 "what_happened": "On 4 September 2026 Anthropic published a complete Lean formalisation of Fermat's Last Theorem — Wiles and Taylor's 1994–95 proof — produced by its Claude-based agents: a development of some 13 million lines across 29,500 theorems proving Mathlib's FermatLastTheorem statement with standard axioms only. Kevin Buzzard independently compiled the development, confirmed the statement against Mathlib's, and checked it with the independent nanoda kernel. Anthropic's repository README reports a from-scratch build of 60,475 modules completed in 5 hours 32 minutes.",
 "why_it_matters": "One of the hardest human proofs of the twentieth century became machine-checked end to end, showing AI formalisation can now carry research-level mathematics at full scale — the formal counterpart of the IMO results.",
 "banzai_line": "Wiles proved it by hand over years. A machine re-proved every step so a kernel can check it.",
 "key_numbers": [
  {
   "label": "Formalisation size (Anthropic's reported figures)",
   "value": "13 million lines, 29,500 theorems",
   "source_ref": "primary_source"
  },
  {
   "label": "From-scratch build (modules; wall time)",
   "value": "60,475 modules in 5h32m",
   "source_ref": "additional_sources[0]"
  }
 ],
 "status": "industry report",
 "primary_source": {
  "title": "Formalizing Fermat's Last Theorem",
  "authors": "Anthropic",
  "venue": "Anthropic research post, 4 September 2026",
  "year": 2026,
  "url": "https://www.anthropic.com/research/formalizing-fermats-last-theorem"
 },
 "corroborating_source": {
  "title": "FLT: Anthropic has beaten me to it",
  "publisher": "Kevin Buzzard, Xena Project (Imperial College London)",
  "url": "https://xenaproject.wordpress.com/2026/09/04/flt-anthropic-has-beaten-me-to-it/"
 },
 "additional_sources": [
  {
   "title": "anthropics/fermats-last-theorem (repository)",
   "publisher": "Anthropic (GitHub)",
   "url": "https://github.com/anthropics/fermats-last-theorem"
  }
 ],
 "caveats": "Status note: an industry report, independently corroborated by Buzzard's compile, comparator and kernel checks — not a peer-reviewed paper. The theorem itself is Wiles and Taylor's human proof (1995); the 2026 breakthrough is its complete formalisation. A second, 30-hour run reported in November 2026 is less established and is not relied on here. Related proof record: the Fermat's Last Theorem record in the Established collection (labelled related milestone, not a proof, per spec §5)."
}
```

### AI-024 The Poincaré Conjecture formalised in Lean, twice independently
```json
{
 "id": "AI-024",
 "year": 2026,
 "title": "The Poincaré Conjecture formalised in Lean, twice independently",
 "people": [
  "Ziyang Qin",
  "Yuan Liao",
  "Ayush Khaitan",
  "Bennett Chow",
  "Bin Dong",
  "Yue Zhang",
  "Lise Delaval",
  "Long Chen",
  "Jiawei Chen",
  "Ke Xu",
  "Hengyu Liao",
  "Yuxin Jiang",
  "Yuting Liu"
 ],
 "organisation": "Qin–Liao–Khaitan–Chow (Cornell / UCSD / Princeton PLI) and FrenzyMath (Zhang, Delaval, Chen, Chen, Xu, Liao, Jiang, Liu, Dong)",
 "what_happened": "In autumn 2026 two independent teams produced complete Lean formalisations of the Hamilton–Perelman proof of the three-dimensional Poincaré Conjecture. Qin, Liao, Khaitan and Chow (27 September) proved Mathlib's stated Poincaré conjecture; FrenzyMath (6 October) formalised the Morgan–Tian account, with comparator and Nanoda kernel checks, and Deep Bhattacharjee independently rebuilt and replayed the FrenzyMath development and audited its statement on 10 October.",
 "why_it_matters": "Perelman's proof — long among the hardest for humans to verify in full — became machine-checked by two independent formalisations, the strongest form of corroboration formal mathematics offers.",
 "banzai_line": "Perelman's proof defeated human checking for years. Two separate machine formalisations now check every step, independently. That settles it.",
 "key_numbers": [
  {
   "label": "Independent complete formalisations",
   "value": "2",
   "source_ref": "primary_source"
  }
 ],
 "status": "preprint",
 "primary_source": {
  "title": "A Lean Formalization of the Hamilton–Perelman Proof of the Three-Dimensional Poincaré Conjecture",
  "authors": "Ziyang Qin, Yuan Liao, Ayush Khaitan, Bennett Chow",
  "venue": "arXiv:2609.33842, 27 September 2026",
  "year": 2026,
  "url": "https://arxiv.org/pdf/2609.33842v1"
 },
 "corroborating_source": {
  "title": "An AI-Assisted Formalization of the Poincaré Conjecture",
  "publisher": "FrenzyMath (arXiv:2610.08329, 6 October 2026)",
  "url": "https://arxiv.org/pdf/2610.08329"
 },
 "additional_sources": [
  {
   "title": "Independent check archive (Bhattacharjee)",
   "publisher": "Zenodo record 23288534, 10 October 2026",
   "url": "https://zenodo.org/records/23288534"
  }
 ],
 "caveats": "Status note: both formalisations are arXiv preprints, not peer-reviewed papers; corroboration rests on the two independent developments agreeing on Mathlib's statement, comparator checks, independent-kernel replays and Bhattacharjee's independent rebuild. The theorem is Perelman's (2002–03), completing Hamilton's programme; the breakthrough is its formalisation. FrenzyMath authors are listed by full name as in the arXiv record. Jack McCarthy and Heather Macbeth are acknowledged contributors to the Qin formalisation (bundle equivalences and alternating-map bundles), not authors, and are credited here rather than in the people list. The separate October 2026 claim about the smooth four-dimensional Poincaré conjecture is a different problem and is not included. Related proof record: the Poincaré Conjecture record in the Established collection (labelled related milestone, not a proof, per spec §5)."
}
```

### AI-025 The Riemann Hypothesis proved in Lean, machine-verified
```json
{
 "id": "AI-025",
 "year": 2026,
 "title": "The Riemann Hypothesis proved in Lean, machine-verified",
 "people": [
  "Levent Alpöge",
  "Luke Sernau"
 ],
 "organisation": "Anthropic (Alpöge, working with Claude; Sernau's shorter editions; verification by the Lean FRO, the Mathlib Initiative and Andrew Sutherland, MIT)",
 "what_happened": "On 20 November 2026 Levent Alpöge released a complete Lean proof of the Riemann Hypothesis and the Generalised Riemann Hypothesis for Dirichlet L-functions, produced working with Claude between October and November 2026. On 21 November the Lean FRO and Mathlib Initiative jointly certified the statement and proof, and Andrew Sutherland independently compiled all 175,187 modules of the original, replayed it under multiple kernels including formally verified ones, and confirmed the proved theorems match Mathlib's RiemannHypothesis statement; Luke Sernau's shorter editions (299,902 readable and 76,149 compact code lines) passed the same checks.",
 "why_it_matters": "The most famous open problem in mathematics was settled by a machine-checked proof — a result no human has yet read through, which changed what 'proved' can mean and made independent machine re-verification, rather than human refereeing, the load-bearing check.",
 "banzai_line": "The Riemann Hypothesis fell to a proof no human has read, checked by machines instead. Mathematics changed that week.",
 "key_numbers": [
  {
   "label": "Modules in Alpöge's original proof, independently compiled with zero errors",
   "value": "175,187",
   "source_ref": "corroborating_source"
  },
  {
   "label": "Sernau shorter editions (code lines, readable / compact)",
   "value": "299,902 / 76,149",
   "source_ref": "additional_sources[0]"
  }
 ],
 "status": "industry report",
 "primary_source": {
  "title": "Remark (Riemann Hypothesis announcement)",
  "authors": "Levent Alpöge",
  "venue": "alpo.ge, 20 November 2026",
  "year": 2026,
  "url": "https://alpo.ge/remark.pdf"
 },
 "corroborating_source": {
  "title": "Lean verification of the Riemann Hypothesis (joint statement)",
  "publisher": "Lean FRO and Mathlib Initiative, 21 November 2026",
  "url": "https://leanprover-community.github.io/blog/posts/riemann-hypothesis/"
 },
 "additional_sources": [
  {
   "title": "Verification files for the Lean proof of the Riemann Hypothesis",
   "publisher": "Andrew Sutherland (MIT)",
   "url": "https://math.mit.edu/~drew/shortgrh/"
  },
  {
   "title": "Verification files for the Lean proof of the Riemann Hypothesis (main page)",
   "publisher": "Andrew Sutherland (MIT)",
   "url": "https://math.mit.edu/~drew/grh/"
  }
 ],
 "caveats": "Status note: an announcement with independent community certification, not a peer-reviewed paper — as of 3 December 2026 no complete human-readable account of the proof exists and no mathematician has read it through; the Clay prize process is separate. The Grand Riemann Hypothesis, the Extended Riemann Hypothesis and Selberg-class GRH remain unproven. MATHNET's proof record states the full boundary. Related proof record: the Riemann Hypothesis record in the Established collection (labelled related milestone, not a proof, per spec §5)."
}
```

GO DUE — Gemini: audit AI-015..AI-025 full JSON above + exact identity 2,414,576B sha256 9b91a03cee317a3dbf23ee13c8cac6a412d8f11364f5397626e6bff0b3272283 marker v38-42918de968d2. UPLOAD CLEARED YES/NO verdict in shared Doc, done-only chat. £0 no upload yet.

## v38 Gemini blocking fixes addendum — 18 Dec 2026
Blocking 1 FIXED: AI-020 caveats internal staging instruction ("must be expanded at staging") removed; replaced with accurate public wording (people list names development leads and team members credited in the Nature paper; list already expanded, 40 names). R18 leak guard added to model/test_prototype.py scanning every Breakthroughs string + rendered view for TODO/FIXME/TBD/XXX/must be expanded/at staging/before staging/staging note/placeholder/lorem ipsum. Sabotage: guard catches old AI-020 leak + 5/5 injected variants; new data 0 leaks. Full suite real tree ALL CHECKS PASS (54 PASS, R18 25 breakthroughs).
Blocking 2: verbatim manifest below appended to evidence Doc.
NEW exact identity (supersedes 2,414,576B / 9b91a03cee317a3dbf23ee13c8cac6a412d8f11364f5397626e6bff0b3272283 / v38-42918de968d2): model/generated-prototype-v38.html 2,414,549B SHA-256 4dcee8660277820566593b7f4fb61f5498ce8fd50a33bc34e0a7759454d9e154 marker v38-8904f234da14 (35,451B spare under 2,450,000B). Counts unchanged 63 Established / 49 Research Lab / 25 Breakthroughs. UPLOAD CLEARED: NO pending Gemini re-audit. £0, no upload/push/deploy/share. NQE 8.7 quarantined.
Manifest SHA-256:
- model/generated-prototype-v38.html 4dcee8660277820566593b7f4fb61f5498ce8fd50a33bc34e0a7759454d9e154
- model/ai-breakthroughs.json 55a329dd89291e16a9f50e49d3f89188ba67541ff88328928a215fc078c43402
- model/build_prototype.py b7af1475d373eaded7532dd39e00d527ff1564b6e14696943976f7d6913f2ef2
- model/test_prototype.py f420f4670af5f7d0db1d0f2a2a59662e413e26d9a6beb3220a0acf567b5ed8ca
- model/mathnet-model-v1.json 96b920596f35c83f81af157e2ea32d1e3de8063a25431c7cf0fec1bb88da4d94
- model/research-preprints.json 23758627463224bcc38185396455d1eccf91f235f479ca8c3013cd04d3ba70fc
