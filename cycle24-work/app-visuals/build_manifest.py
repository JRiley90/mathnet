#!/usr/bin/env python3
"""Build visuals-manifest.json for the MATHNET shipping asset set.

Parses: app-visuals-briefs.md (record refs, credits, fallback alt texts),
P1/P2/P3/BATCH3 reports (filename<->id, primary alt texts),
FINAL-SET-10-18.md (drafted alt for DIAG-10..18),
diag-briefs-for-doc.txt (DIAG->FACT/AI mapping),
ai-facts.json (FACT credits), breakthroughs-expansion-prep.md (AI-015..018 credits).
Drafts alt text for DIAG-01..09 and DIAG-19..21 from FACT records (flagged).
"""
import json, re, os, sys

BASE = os.path.expanduser("~/workspace/commercial/mathnet")
CW = os.path.join(BASE, "cycle24-work")

def read(p):
    with open(os.path.join(BASE, p), encoding="utf-8") as f:
        return f.read()

def clean_alt(s):
    s = s.strip().strip('"').strip()
    s = re.sub(r"\s+", " ", s)
    return s

# ---------- briefs: id -> {record_ref, credit, alt} ----------
briefs = read("cycle24-work/app-visuals-briefs.md")
brief_info = {}
# split on ### headers
sections = re.split(r"\n### ", briefs)
for sec in sections:
    m = re.match(r"((?:THM|BT|SEC)-VIS-\d+) — (.+)", sec)
    if not m:
        continue
    vid, title = m.group(1), m.group(2).strip()
    info = {"title": title}
    rm = re.search(r"(MN-THM-\d+|AI-\d+)", title)
    if rm:
        info["record_ref"] = rm.group(1)
    cm = re.search(r'Credit:?\s*"?([^"\[]+)"?\s*\[', sec.replace("\n", " "))
    if cm:
        credit = re.sub(r"\s+", " ", cm.group(1)).strip().strip('"')
        info["credit"] = credit
    am = re.search(r'\*\*Alt text:\*\*\s*"(.+?)"\s*(?:\n|$)', sec, re.S)
    if am:
        info["alt"] = clean_alt(am.group(1))
    brief_info[vid] = info

# ---------- reports: filename -> id, alt ----------
file_to_id = {}
alt_by_id = {}
alt_source = {}

def add_alt(vid, alt, src):
    if vid not in alt_by_id and alt:
        alt_by_id[vid] = clean_alt(alt)
        alt_source[vid] = src

# P1: "## 1. vis-rh-zeros.png — THM-VIS-032 ..." + "- Alt text (brief): "...""
p1 = read("cycle24-work/diagrams/theorems/P1-REPORT.md")
for m in re.finditer(r"## \d+\. (vis-[\w-]+\.png) — (THM-VIS-\d+)", p1):
    file_to_id[m.group(1)] = m.group(2)
for m in re.finditer(r"## \d+\. vis-[\w-]+\.png — (THM-VIS-\d+).*?- Alt text \(brief\): \"(.+?)\"\n", p1, re.S):
    add_alt(m.group(1), m.group(2), "P1-REPORT.md")

# P2 summary table: | THM-VIS-001 | `theorems/vis-....png` | ... | and BT/SEC rows
p2 = read("cycle24-work/app-visuals/P2-REPORT.md")
for m in re.finditer(r"\| ((?:THM|BT|SEC)-VIS-\d+) \| `([^`]+\.png)`", p2):
    file_to_id[os.path.basename(m.group(2))] = m.group(1)
# P2 alt texts: sections "## THM-VIS-001 — ..." with "- **Alt text:** "..."" or "- Alt text: ..."
for m in re.finditer(r"## ((?:THM|BT|SEC)-VIS-\d+) — .*?\n(.*?)(?=\n## |\n# |\Z)", p2, re.S):
    vid, body = m.group(1), m.group(2)
    am = re.search(r'Alt text:?\*?\*?\s*"(.+?)"\s*(?:\n|$)', body, re.S)
    if am:
        add_alt(vid, am.group(1), "P2-REPORT.md")

# P3: "## THM-VIS-007 — Bézout's Identity (MN-THM-000007)" + "- **File:** `vis-...`" + "- **Alt text:** "...""
p3 = read("cycle24-work/diagrams/theorems/P3-REPORT.md")
for m in re.finditer(r"## (THM-VIS-\d+) — .*?\n(.*?)(?=\n## |\Z)", p3, re.S):
    vid, body = m.group(1), m.group(2)
    fm = re.search(r"\*\*File:\*\* `(vis-[\w-]+\.png)`", body)
    if fm:
        file_to_id[fm.group(1)] = vid
    am = re.search(r'\*\*Alt text:\*\* "(.+?)"\s*(?:\n|$)', body, re.S)
    if am:
        add_alt(vid, am.group(1), "P3-REPORT.md")

# BATCH3: "## sec-vis-06.png — SEC-VIS-06 ..." + "- **Alt text:** "...""
b3 = read("cycle24-work/app-visuals/BATCH3-REPORT.md")
for m in re.finditer(r"## ([\w-]+\.png) — ((?:THM|BT|SEC)-VIS-\d+)", b3):
    file_to_id[m.group(1)] = m.group(2)
for m in re.finditer(r"## [\w-]+\.png — ((?:THM|BT|SEC)-VIS-\d+).*?- \*\*Alt text:\*\* \"(.+?)\"\n", b3, re.S):
    add_alt(m.group(1), m.group(2), "BATCH3-REPORT.md")

# briefs fallback alt
for vid, info in brief_info.items():
    if "alt" in info:
        add_alt(vid, info["alt"], "app-visuals-briefs.md")

# ---------- facts diagrams ----------
diag_briefs = read("cycle24-work/diag-briefs-for-doc.txt")
diag_record = {}
for m in re.finditer(r"### (DIAG-\d+) — (FACT-\d+|AI-\d+)", diag_briefs):
    diag_record[m.group(1)] = m.group(2)
diag_record.update({"DIAG-19": "FACT-038", "DIAG-20": "FACT-047", "DIAG-21": "FACT-027"})

fs1018 = read("cycle24-work/diagrams/FINAL-SET-10-18.md")
alt_section = fs1018.split("## Drafted alt text", 1)[1] if "## Drafted alt text" in fs1018 else ""
for m in re.finditer(r'^- (DIAG-\d+): "([^"]+)"', alt_section, re.M):
    add_alt(m.group(1), m.group(2), "FINAL-SET-10-18.md (drafted)")

# model-record credit fallback (author resolved via contributors; 'unknown' stays unknown)
_model = json.load(open(os.path.join(BASE, "model/mathnet-model-v1.json"), encoding="utf-8"))
_contribs = {c.get("id"): c.get("name") for c in _model.get("contributors", [])}
def model_credit(thm_id):
    for t in _model.get("theorems", []):
        if t.get("id") == thm_id:
            a = t.get("author")
            if isinstance(a, list):
                names = [_contribs.get(x, x) for x in a]
                return ", ".join(n for n in names if n)
            if a and a != "unknown":
                return str(a)
            note = (t.get("author_note") or "").split(".")[0].strip()
            if note.lower().startswith(("unknown", "author unknown")):
                return note[0].upper() + note[1:]
            return f"Author unknown — {note}" if note else "Author unknown"
    return None

facts = {r["id"]: r for r in json.load(open(os.path.join(CW, "ai-facts.json"), encoding="utf-8"))}

# AI-015..018 credits from breakthroughs prep (JSON record blocks)
bt_prep = read("cycle24-work/breakthroughs-expansion-prep.md")
ai_credit = {}
for jm in re.finditer(r"```json\n(\{.*?\n\})\n```", bt_prep, re.S):
    try:
        rec = json.loads(jm.group(1))
    except Exception:
        continue
    if rec.get("id", "").startswith("AI-") and rec.get("people"):
        ppl = rec["people"]
        names = ", ".join(ppl[:3]) + (" et al." if len(ppl) > 3 else "")
        org = (rec.get("organisation") or "").split("(")[0].strip()
        ai_credit[rec["id"]] = f"{names}, {org}" if org else names
# fallback: model breakthroughs json
try:
    bt_model = json.load(open(os.path.join(BASE, "model/ai-breakthroughs.json"), encoding="utf-8"))
    entries = bt_model if isinstance(bt_model, list) else bt_model.get("entries", bt_model.get("breakthroughs", []))
    for e in entries:
        if e.get("id") and e.get("people"):
            ai_credit.setdefault(e["id"], ", ".join(e["people"]) if isinstance(e["people"], list) else str(e["people"]))
except Exception as ex:
    print("bt model read skipped:", ex)

# ---------- drafted alt for DIAG-01..09, 19..21 (from FACT records + FINAL-SET evidence) ----------
DRAFTED_ALT = {
 "DIAG-01": "Diagram of the McCulloch–Pitts neuron, 1943: five excitatory input lines converge on a threshold unit, with one inhibitory line labelled veto. The output reads fires / does not fire, and an inset shows AND, OR and NOT gates with the caption networks of these can realise logical expressions.",
 "DIAG-02": "Schematic tree of chess possibilities from Shannon's 1950 paper: about 30 legal moves at each turn, about 40 moves deep, giving roughly 10^120 possible games. One depth-limited cone is highlighted: score positions approximately, search a few moves deep.",
 "DIAG-03": "Turing's 1950 imitation game in three panels: an interrogator questions by teletype; in hidden rooms a man imitates a woman while the woman helps the interrogator; then a machine takes the man's part. Caption: Can machines think? becomes Can it imitate?",
 "DIAG-04": "The Zuse Z3 relay computer in wartime Berlin: cabinets of electromechanical relays, punched-film program tape and a keyboard panel. A plaque reads 12 May 1941, more than 2,000 relays, 64 numbers of 22 bits, destroyed in an air raid in 1943. Banzai presents from the margin.",
 "DIAG-05": "The Mark I Perceptron of 1960: a 20 by 20 grid of 400 photocells wired through a random plugboard to 512 association units and 8 response units, with electric motors turning the dials. Dated 23 June 1960.",
 "DIAG-06": "A map of 22 irregular regions coloured in exactly four colours so that no two neighbouring regions share a colour, with one neighbouring pair highlighted. A panel records the 1976 proof: 1,936 configurations checked and over 1,000 hours of computer time.",
 "DIAG-07": "The Deep Blue–Kasparov Game 1 position after 44.f6, White at the bottom: White king f2, rook g4, bishop c3; Black king h6, rooks e8 and d5. An arrow shows 44...Rd1, the fail-safe move. A panel notes 200 million positions per second, 3 May 1997, and that Kasparov won this game.",
 "DIAG-08": "Equal spheres stacked in close packing, one layer highlighted in gold — the arrangement Kepler conjectured optimal in 1611. A panel traces the proof: 1998 proof, 12 referees 99% certain, 11 years of Flyspeck, formal proof complete 10 August 2014.",
 "DIAG-09": "Two bars on a log scale: atoms in the observable universe, about 10^80, against legal Go positions on a 19×19 board, about 10^170 — roughly 10^90 times more positions than atoms. The chart stresses positions, not games.",
 "DIAG-19": "Two bars on a logarithmic scale: possible checkers positions, 5×10^20, against the 10^14 positions Chinook's proof actually evaluated — the proof needed only one in every five million positions. Panels record the 1994 Man-Machine World Champion title and the 2007 proof that checkers is a draw with perfect play; a note adds that Chinook never beat Tinsley in a match.",
 "DIAG-20": "A mosaic of generic drawn tiles standing for ImageNet's scale: 14,197,122 annotated images across 21,841 categories, about 650 manually verified images per category, figures as of August 2014. An inset of 650 dots shows the per-category average; the tiles are drawings, not real ImageNet photographs.",
 "DIAG-21": "A Hopfield network energy landscape: a state rolls down into one of the wells, settling into a stored pattern. An inset shows a stored pattern, a damaged fragment, and the settled completion. Dated 1982, with the 2024 Nobel Prize; a note adds that the 1982 network stored patterns it was given and did not learn from examples.",
}
for k, v in DRAFTED_ALT.items():
    add_alt(k, v, "drafted in asset prep from FACT record (staging review)")

# Batch A credits from batch-a-prep.md **Credit:** lines (records not yet in v25 model)
BATCH_A_CREDIT = {
 "THM-VIS-035": "James Gregory 1668; Barrow; Newton and Leibniz",
 "THM-VIS-036": "Leonhard Euler, 1737",
 "THM-VIS-037": "posed by Pietro Mengoli, 1650; proved by Leonhard Euler, 1735",
 "THM-VIS-038": "Leonhard Euler, 1737",
 "THM-VIS-039": "Pafnuty Chebyshev, 1852 (memoir 1850)",
 "THM-VIS-040": "conjectured by Joseph Bertrand, 1845; proved by Pafnuty Chebyshev, 1852",
 "THM-VIS-041": "conjectured by Legendre (1797/98) and Gauss (1792/93); proved by Jacques Hadamard and Charles Jean de la Vallée Poussin, 1896",
 "THM-VIS-042": "conjectured by Legendre (general form); proved by Peter Gustav Lejeune Dirichlet, 1837",
}

# ---------- assemble manifest ----------
REUSE = {  # diagram -> extra breakthrough-card placements (briefs §4.2/4.5 reuse map)
 "DIAG-05": ["AI-001"], "DIAG-10": ["AI-007"], "DIAG-11": ["AI-008"],
 "DIAG-13": ["AI-010"], "DIAG-15": ["AI-015"], "DIAG-16": ["AI-016"],
 "DIAG-17": ["AI-017"], "DIAG-18": ["AI-018"],
}
SEC_TARGET = {
 "SEC-VIS-01": "Learn Part 1 head", "SEC-VIS-02": "Learn §1.3 Six Evidence Layers",
 "SEC-VIS-03": "Learn Guided Paths", "SEC-VIS-04": "Learn Part 2 head",
 "SEC-VIS-05": "Learn Part 3 head", "SEC-VIS-06": "Research Lab banner",
 "SEC-VIS-07": "AI/SI Breakthroughs head", "SEC-VIS-08": "AI/SI Facts head",
 "SEC-VIS-09": "Contribute section",
}

manifest = []
flags = []

def add_entry(vid, kind, record_ref, source_file, credit, placements):
    alt = alt_by_id.get(vid)
    e = {
        "id": vid.lower(),
        "kind": kind,
        "record_ref": record_ref,
        "source_file": source_file,
        "alt_text": alt,
        "alt_source": alt_source.get(vid),
        "credit": credit,
        "placements": placements,
    }
    if not alt:
        flags.append(f"{vid}: MISSING ALT TEXT")
    if not credit:
        flags.append(f"{vid}: missing credit")
    manifest.append(e)

# facts diagrams
for n in range(1, 22):
    vid = f"DIAG-{n:02d}"
    rec = diag_record.get(vid)
    src = f"cycle24-work/diagrams/final/diag-{n:02d}.png"
    if rec and rec.startswith("FACT-"):
        credit = facts.get(rec, {}).get("credit")
        if isinstance(credit, list):
            credit = ", ".join(credit)
        org = (facts.get(rec, {}).get("organisation") or "").split("(")[0].strip()
        if credit and org and org.lower() not in credit.lower():
            credit = f"{credit}, {org}"
        placements = [f"facts record {rec}"]
    else:
        credit = ai_credit.get(rec)
        placements = [f"breakthrough card {rec}"]
    for extra in REUSE.get(vid, []):
        p = f"breakthrough card {extra}"
        if p not in placements:
            placements.append(p)
    add_entry(vid, "facts-diagram", rec, src, credit, placements)

# theorem visuals: theorems/vis-*.png + final/thm-vis-*.png
thm_files = sorted(os.listdir(os.path.join(CW, "diagrams/theorems")))
thm_files = [f for f in thm_files if f.startswith("vis-") and f.endswith(".png")]
for f in thm_files:
    vid = file_to_id.get(f)
    if not vid:
        flags.append(f"{f}: no THM-VIS id found in reports")
        continue
    num = vid.split("-")[-1]
    rec = brief_info.get(vid, {}).get("record_ref", f"MN-THM-000{num}")
    credit = brief_info.get(vid, {}).get("credit") or BATCH_A_CREDIT.get(vid) or model_credit(rec)
    add_entry(vid, "theorem", rec, f"cycle24-work/diagrams/theorems/{f}",
              credit, [f"Proof Journey Level 0 — {rec}"])
for f in ["thm-vis-011.png", "thm-vis-034.png"]:
    vid = file_to_id.get(f, f[:-4].upper())
    num = vid.split("-")[-1]
    rec = brief_info.get(vid, {}).get("record_ref", f"MN-THM-000{num}")
    credit = brief_info.get(vid, {}).get("credit") or BATCH_A_CREDIT.get(vid) or model_credit(rec)
    add_entry(vid, "theorem", rec, f"cycle24-work/app-visuals/final/{f}",
              credit, [f"Proof Journey Level 0 — {rec}"])

# breakthrough visuals
bt_dirs = [("cycle24-work/app-visuals", sorted(f for f in os.listdir(os.path.join(CW, "app-visuals")) if f.startswith("bt-vis-"))),
           ("cycle24-work/app-visuals/final", sorted(f for f in os.listdir(os.path.join(CW, "app-visuals/final")) if f.startswith("bt-vis-")))]
for d, files in bt_dirs:
    for f in files:
        vid = f[:-4].upper()
        rec = brief_info.get(vid, {}).get("record_ref", f"AI-{vid.split('-')[-1]}")
        credit = brief_info.get(vid, {}).get("credit") or ai_credit.get(rec)
        add_entry(vid, "breakthrough", rec, f"{d}/{f}", credit, [f"breakthrough card {rec}"])

# section visuals
sec_dirs = [("cycle24-work/app-visuals", sorted(f for f in os.listdir(os.path.join(CW, "app-visuals")) if f.startswith("sec-vis-"))),
            ("cycle24-work/app-visuals/final", sorted(f for f in os.listdir(os.path.join(CW, "app-visuals/final")) if f.startswith("sec-vis-")))]
for d, files in sec_dirs:
    for f in files:
        vid = f[:-4].upper()
        add_entry(vid, "section", SEC_TARGET.get(vid, vid), f"{d}/{f}",
                  brief_info.get(vid, {}).get("credit") or "MATHNET house graphic — Jake Riley (Banzai presenter)",
                  [f"section head: {SEC_TARGET.get(vid, vid)}"])

# verify files exist + dup ids
seen = set()
for e in manifest:
    if e["id"] in seen:
        flags.append(f"{e['id']}: DUPLICATE ID")
    seen.add(e["id"])
    if not os.path.exists(os.path.join(BASE, e["source_file"])):
        flags.append(f"{e['id']}: source missing {e['source_file']}")

manifest.sort(key=lambda e: (e["kind"], e["id"]))
out = os.path.join(CW, "app-visuals/visuals-manifest.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(manifest, f, indent=1, ensure_ascii=False)

from collections import Counter
print("entries:", len(manifest), Counter(e["kind"] for e in manifest))
print("flags:")
for fl in flags:
    print(" -", fl)
print("alt sources:", Counter(e["alt_source"] for e in manifest))
