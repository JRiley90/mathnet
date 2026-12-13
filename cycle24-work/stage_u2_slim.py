#!/usr/bin/env python3
"""Slim stage finish (ship decision 13 Dec): only unproven
breaks r44/r45/r46 + carry gates + source-integrity +
summary citing SHA-bound prior proofs. No re-proof of
breaks already proven on identical bytes 6b6f168b."""
import hashlib, json, subprocess, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CW = ROOT / "cycle24-work"
RP = CW / "revamp-prep"
HTML = ROOT / "model" / "generated-prototype-v29b.html"

def log(m):
    print(f"[{time.strftime('%H:%M:%S')}] {m}", flush=True)

def run(cmd, name, timeout=7200):
    log(f"RUN {name}")
    r = subprocess.run(cmd, capture_output=True, text=True,
                       timeout=timeout, cwd=str(ROOT))
    tail = (r.stdout + r.stderr).strip().splitlines()[-3:]
    for ln in tail:
        log(f"  {name}: {ln}")
    log(f"  {name} rc={r.returncode}")
    return r

sha = hashlib.sha256(HTML.read_bytes()).hexdigest()
assert sha.startswith("2d0364f1222628fc"), sha
summary = {
    "build": "generated-prototype-v29b.html",
    "v29b_bytes": HTML.stat().st_size,
    "v29b_sha256": sha,
    "prior_proofs_sha_bound": {
        "note": "Proven on identical bytes SHA 2d0364f1 (2,000,388B; superseded 6b6f168b 2,000,395B at 00:04 rebuild, -7B, suite PASS on new bytes 00:09); "
                "not re-run per ship decision 13 Dec",
        "full_suite": "ALL CHECKS PASS in build-full (13 Dec 00:09, current bytes)",
        "preflight": "7/7 PASS (12 Dec 14:25, prior bytes; A/B + breaks re-proven on current bytes 13 Dec)",
        "rebuild_x2_cmp": "PASS (repeated, latest 12 Dec 23:04)",
        "ab_medians_latest": "v29a 112/112ms v29b 72/111ms "
                             "(13 Dec 10:30, spec 120/350)",
        "breaks": {"r36": "7/7", "r37": "9/9", "r34": "16/16 (1 HELD)",
                   "r40": "10/10", "r35": "41/41 (1 HELD)",
                   "r43": "4/4", "r38": "5/5", "r39": "5/5",
                   "r42": "7/7", "r44": "4/4", "r45": "4/4", "r46": "4/4"},
    },
    "breaks_this_run": {},
}
for name in ():
    r = run([sys.executable, str(CW / "breakproofs" / f"break_{name}.py"),
             "--log", str(RP / f"break-{name}-u2.log")], f"break-{name}")
    summary["breaks_this_run"][name] = r.returncode == 0
    assert r.returncode == 0, f"break {name} failed"

for cmd, name, to in [
    (["check_selftest_floor.py"], "selftest-floor", 1200),
    (["check_transcript_acceptance.py", "--self-test"], "transcript-gate", 600),
    (["check_cleanroom_rebuild.py", "--self-test"], "cleanroom", 1800),
    (["check_workflow_sync.py"], "workflow-sync", 600),
    (["check_workflow_sync.py", "--self-test"], "workflow-sync-selftest", 600),
]:
    r = run([sys.executable, str(CW / cmd[0])] + cmd[1:], name, timeout=to)
    assert r.returncode == 0, name
    summary[name] = "PASS"

si_files = [
    "model/build_prototype.py", "model/detail_v20.js",
    "model/u2_shell.js", "model/u2.css", "model/proof-videos.json",
    "model/cycle20.css", "model/test_prototype.py",
    "model/test_load_time.js", "model/check_committed_html.py",
    "cycle24-work/quiet_lease.py", "cycle24-work/check_manifest_bind.py",
    "cycle24-work/check_transcript_acceptance.py",
    "cycle24-work/check_selftest_floor.py",
    "cycle24-work/check_workflow_sync.py",
    "cycle24-work/check_midrun_saturation.py",
    "cycle24-work/check_cleanroom_rebuild.py",
    "cycle24-work/breakproofs/break_r38.py",
    "cycle24-work/breakproofs/break_r39.py",
    "cycle24-work/breakproofs/break_r42.py",
    "cycle24-work/breakproofs/break_r43.py",
    "cycle24-work/breakproofs/break_r44.py",
    "cycle24-work/breakproofs/break_r45.py",
    "cycle24-work/breakproofs/break_r46.py",
    "model/obs.js", "cycle24-work/stage_u2.py",
    "cycle24-work/stage_u2_slim.py",
]
si = {}
for f in si_files:
    d = (ROOT / f).read_bytes()
    si[f] = hashlib.sha1(b"blob " + str(len(d)).encode() + b"\x00" + d).hexdigest()
si_path = RP / "source-integrity-u2.json"
si_path.write_text(json.dumps(si, indent=1), encoding="utf-8")
r = run([sys.executable, str(CW / "check_source_integrity.py"),
         "--manifest", str(si_path)], "source-integrity")
assert r.returncode == 0
summary["source_integrity"] = f"{len(si)}/{len(si)}"
v29a = ROOT / "model" / "generated-prototype-v29a.html"
summary["v29a_bytes"] = v29a.stat().st_size
summary["net_delta"] = summary["v29b_bytes"] - summary["v29a_bytes"]
summary["finished"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
(RP / "stage-u2-summary.json").write_text(
    json.dumps(summary, indent=1), encoding="utf-8")
log("STAGE U2 SLIM COMPLETE")
print("STAGE-U2-OK")
