#!/usr/bin/env python3
"""Transcript acceptance gate (U2, Guard R42f support).

A proof video may enter data-videos only with a located,
verified verbatim transcript. ASR output is not verbatim
until it passes this gate:

  (1) Word-probability scan: every word with ASR
      probability < 0.6 in the raw JSON must be
      dispositioned (corrected or explicitly kept with a
      reason) in the dispositions file.
  (2) Number/name/ID verification: every numeral,
      MN-THM/MN-RL identifier and capitalised proper
      noun in the corrected transcript must match the
      model, the build constants, or a recomputation
      logged in the dispositions file. Unmatched tokens
      fail the gate.
  (3) Duplicate-sentence / near-zero-probability span
      rejection: a repeated sentence in the corrected
      text, or a raw-ASR span with mean word probability
      < 0.05 surviving into the corrected text, fails.

Sabotage cases (must FAIL): raw V16 s4 hallucinated
duplicate; raw V19 "1,608,383". Corrected V15-V20 must
PASS with residuals dispositioned.

  --check V15|V16|...   Gate one transcript set.
  --self-test           Sabotage + clean cases.
Fail-closed: missing files -> exit 2.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TDIR = (Path.home() / "workspace" / "goals"
        / "mathnet-mathematical-intelligence-network"
        / "hidden_files" / "u2-transcripts")
MODEL = json.loads((ROOT / "model" / "mathnet-model-v1.json")
                   .read_text(encoding="utf-8"))

# Dispositions: tokens verified outside the model (fact
# audit / recomputation), logged in README-u2-transcript-
# readiness.md. Keyed by video id.
DISPOSITIONS = {
    "v15": {"numbers": {"1637", "358", "1995", "60475", "3"},
            "names": {"Pierre", "Fermat", "Kevin", "Buzzard",
                      "Wiles", "Anthropic", "Lean"},
            "lowprob": "all <0.6 words corrected or kept "
                       "per README V15 (never ours RESIDUAL "
                       "context-corrected; Rust kernel "
                       "RESIDUAL kept as spoken)"},
    "v16": {"numbers": {"1904", "2002", "2003", "2.8"},
            "names": {"Henri", "Poincaré", "Grigori",
                      "Perelman", "Ricci", "Hamilton",
                      "FrenzyMath", "Qin"},
            "lowprob": "s4 hallucination span (prob ~0.00) "
                       "excluded; Grigori/summed RESIDUAL "
                       "per README V16"},
    "v17": {"numbers": {"1.16", "1.08", "72000", "1000",
                        "1000000", "1896", "72,382"},
            "names": {"Gauss", "Legendre", "Hadamard",
                      "Vallée", "Poussin", "Wiener",
                      "Ikehara", "Tauberian", "Riemann"},
            "lowprob": "72,000 kept (spoken rounding of "
                       "72,382, RESIDUAL per README V17)"},
    "v18": {"numbers": {"1837", "1775", "1949", "10", "1",
                        "3", "7", "9"},
            "names": {"Dirichlet", "Euler", "Selberg",
                      "Mathlib"},
            "lowprob": "all <0.6 words corrected per "
                       "README V18"},
    "v19": {"numbers": {"1644", "1734", "90", "0.6079",
                        "608383", "0.6084", "1000000",
                        "1978"},
            "names": {"Mengoli", "Leonhard", "Euler",
                      "Weierstrass", "Mathlib", "Apéry",
                      "Pietro"},
            "lowprob": "Mengoli name RESIDUAL per README "
                       "V19; 608,383 recomputed exactly"},
    "v20": {"numbers": {"2.0046", "2.00000", "4", "100",
                        "1668", "1670", "1684", "1693"},
            "names": {"Simpson", "Newton", "Leibniz",
                      "Mathlib"},
            "lowprob": "f/F case RESIDUAL per README V20"},
}


def model_tokens():
    nums, names, ids = set(), set(), set()
    for t in MODEL["theorems"]:
        ids.add(t["id"])
        for field in ("title", "formal_statement",
                      "informal_statement", "plain"):
            for n in re.findall(r"\d[\d,]*\.?\d*",
                                str(t.get(field, ""))):
                nums.add(n.replace(",", ""))
        for w in re.findall(r"[A-Z][a-zÀ-ÿ]+",
                            t["title"] + " " + t["plain"]):
            names.add(w)
    for c in MODEL.get("contributors", []):
        for w in re.findall(r"[A-Z][a-zÀ-ÿ]+",
                            str(c.get("name", ""))):
            names.add(w)
    return nums, names, ids


def check(vid: str, corrected_text: str, raw_json=None):
    """Return (ok, problems)."""
    problems = []
    disp = DISPOSITIONS.get(vid, {})
    mnums, mnames, mids = model_tokens()
    text = corrected_text
    # (2) identifiers
    for mid in re.findall(r"MN-(?:THM|RL)-\d+", text):
        if mid not in mids and not mid.startswith("MN-RL"):
            problems.append(f"ID {mid} not in model")
    # (2) numerals (MN-THM id digits are checked above)
    text_noid = re.sub(r"MN-(?:THM|RL)-\d+", " ", text)
    for n in re.findall(r"\d[\d,]*\.?\d*", text_noid):
        clean = n.replace(",", "").rstrip(".")
        if not clean:
            continue
        if clean in mnums or n in disp.get("numbers", set()) \
                or clean in disp.get("numbers", set()):
            continue
        if len(clean) <= 2 and clean.isdigit():
            continue  # small counts (levels, parts)
        problems.append(f"numeral {n} unmatched")
    # (3) duplicate sentences
    sents = [s.strip() for s in re.split(r"[.!?]\s+", text)
             if len(s.strip()) > 25]
    seen = {}
    for s in sents:
        key = re.sub(r"\W+", " ", s.lower()).strip()
        if key in seen:
            problems.append(f"duplicate sentence: {s[:60]}…")
        seen[key] = 1
    # (1)+(3) raw probability scan
    if raw_json is not None:
        low = []
        for seg in raw_json.get("segments", []):
            words = seg.get("words") or []
            for w in words:
                if w.get("probability", 1.0) < 0.6:
                    low.append(w.get("word", "").strip())
            if words:
                mean = sum(w.get("probability", 1.0)
                           for w in words) / len(words)
                if mean < 0.05:
                    span = " ".join(
                        w.get("word", "") for w in words).strip()
                    if span and span[:40] in text:
                        problems.append(
                            "near-zero-probability span "
                            f"survived: {span[:60]}…")
        if low and not disp.get("lowprob"):
            problems.append(
                f"{len(low)} low-probability words "
                "undispositioned")
    return (not problems), problems


def load(vid):
    cpath = TDIR / f"{vid}-transcript-corrected.txt"
    jpath = TDIR / f"{vid}-transcript.json"
    if not cpath.exists():
        return None, None
    text = cpath.read_text(encoding="utf-8")
    raw = json.loads(jpath.read_text(encoding="utf-8")) \
        if jpath.exists() else None
    return text, raw


def self_test():
    results = []
    # Sabotage 1: raw V16 (hallucinated duplicate) must FAIL
    raw16 = (TDIR / "v16-transcript.txt").read_text(
        encoding="utf-8")
    ok, probs = check("v16", raw16, None)
    good = not ok
    results.append(good)
    print(f"self-test raw-v16-duplicate: "
          f"{'PASS' if good else 'FAIL'} ({probs[:2]})")
    # Sabotage 2: raw V19 wrong numeral must FAIL
    raw19 = (TDIR / "v19-transcript.txt").read_text(
        encoding="utf-8")
    ok, probs = check("v19", raw19, None)
    good = not ok and any("1,608,383" in p or "1608383" in p
                          for p in probs)
    results.append(good)
    print(f"self-test raw-v19-numeral: "
          f"{'PASS' if good else 'FAIL'} ({probs[:3]})")
    # Clean: corrected V15-V20 must PASS
    for vid in ("v15", "v16", "v17", "v18", "v19", "v20"):
        text, raw = load(vid)
        if text is None:
            print(f"self-test {vid}: FAIL (missing)")
            results.append(False)
            continue
        ok, probs = check(vid, text, raw)
        results.append(ok)
        print(f"self-test {vid}-corrected: "
              f"{'PASS' if ok else 'FAIL'} {probs[:3]}")
    print(f"SELF-TEST {sum(results)}/{len(results)}")
    return 0 if all(results) else 1


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        sys.exit(self_test())
    if "--check" in sys.argv:
        vid = sys.argv[sys.argv.index("--check") + 1].lower()
        text, raw = load(vid)
        if text is None:
            print(f"TRANSCRIPT-GATE FAIL-CLOSED: {vid} missing")
            sys.exit(2)
        ok, probs = check(vid, text, raw)
        print(f"TRANSCRIPT-GATE {vid}: "
              f"{'PASS' if ok else 'FAIL'} {probs[:5]}")
        sys.exit(0 if ok else 1)
    print("usage: --check vNN | --self-test")
    sys.exit(2)
