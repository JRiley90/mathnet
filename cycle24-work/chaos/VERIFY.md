# Verification — nine-attractors.png (8 Dec 2026)

- **λ by two methods, two step sizes** (Benettin QR, T=3000, τ=0.5,
  transient 100): dt=0.005 → λ=(0.9079, −0.0011, −14.5735);
  dt=0.0025 → λ=(0.9058, −0.0003, −14.5722). Two-trajectory renormalisation:
  λ₁=0.9079 (dt=0.005), 0.9058 (dt=0.0025). Spread across methods/steps
  ≤0.0021. Σλ = −13.6667 = −(σ+1+β) = −41/3 exactly at both step sizes
  (divergence identity check). Kaplan–Yorke D = 2.0622 (dt 0.005),
  2.0621 (dt 0.0025). Literature: λ₁≈0.9056, D≈2.062 — agreement.
- **Divergence (10⁻⁸ pair, Lorenz):** separation exceeds 10⁻⁶ at t=4.1,
  10⁻⁴ at 8.0, 10⁻² at 14.4, 1 at 20.4, 10 at 22.7. Consistent with
  ln(10⁸)/0.906 ≈ 20.3.
- **Bounding boxes vs literature:** Lorenz z∈[1.55,47.5] (classic ≈[0,48]);
  Thomas ±4.22 (published ±4.23); Langford/Aizawa x,y∈±1.49, z∈[−0.35,1.84]
  (published box matches); Chua symmetric double-scroll x∈±2.26, z∈±3.64;
  Rössler z spikes to 22.8 (classic ≈23); Halvorsen cyclic-symmetric
  [−13.3,6.35]³. All nine bounded, all twin pairs end macroscopically
  separated (final separations 0.45–27.7, attractor-scale).
- **Pixel read (final PNG, 2560×1600):** all 9 titles/years/parameter lines
  legible and correct (incl. Chua m₀=−8/7, m₁=−5/7; Aizawa e=0.25, f=0.1);
  footer equations, λ values, D=2.06, |δ(t)| formula, weather line with
  Charney/Lorenz/Zhang attribution, Tucker line all present and unclipped
  (footer crop re-read after fix); divergence inset shows 10⁻⁸e^{λt} fit
  tracking data to saturation; Banzai small bottom-right margin, work
  dominates. Layout defects in v1 (footer overlap) and v2 (clipped last
  line) fixed and re-verified.
- **Parameter corrections vs task brief:** Aizawa e=0.25, f=0.1 supplied
  (brief omitted them; system undefined without them); "Aizawa" attributed
  to Langford 1984 per Fleurantin & Mireles James 2020 / Notices AMS —
  panel labelled Langford (“Aizawa”); Halvorsen dated by Sprott's 1997
  analysis (original Usenet, no journal year). All other parameters match
  the brief and their source papers.
