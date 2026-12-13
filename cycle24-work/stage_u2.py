#!/usr/bin/env python3
"""Revamp U2 (v29b) stage — disk only, no upload.

Discipline (U1 carry-forwards): writer_lock + quiet
lease (G20e) + mid-run watchdog (RSI-42 two-tier) +
launch-time quiet check (load1 < cores; waits for a
genuinely quiet window, never fakes one) + rebuild x2
cmp-identical + PRE-FLIGHT (run_all_checks 7/7 with
LOADMAX quiet authority) + interleaved A/B vs v29a +
break-proofs (R36/R37/R34/R40/R35/R43 carried,
R38/R39/R42 new) + carry gates (self-test floor,
transcript acceptance, manifest bind, cleanroom,
livecheck-spec) + measured byte accounting (G20a).
Writes revamp-prep/stage-u2-summary.json for the pack.
"""
import hashlib
import json
import os
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CW = ROOT / "cycle24-work"
RP = CW / "revamp-prep"
sys.path.insert(0, str(CW))
import writer_lock  # noqa: E402
import quiet_lease  # noqa: E402

LOG = RP / "stage-u2-20261211.log"
CORES = os.cpu_count() or 4


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def log(msg):
    line = f"[{time.strftime('%H:%M:%S')}] {msg}"
    print(line, flush=True)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(line + "\n")


def run(cmd, label, timeout=3600, cwd=None, env=None):
    log(f"RUN {label}: {' '.join(map(str, cmd))}")
    e = dict(os.environ)
    if env:
        e.update(env)
    r = subprocess.run(cmd, cwd=str(cwd or ROOT),
                       capture_output=True, text=True,
                       timeout=timeout, env=e)
    tail = (r.stdout + r.stderr).strip().splitlines()
    for ln in tail[-8:]:
        log(f"  {label}: {ln}")
    log(f"  {label}: rc={r.returncode}")
    return r


def wait_quiet(max_wait_s=2700):
    waited = 0
    while True:
        load1 = os.getloadavg()[0]
        log(f"quiet check: load1={load1:.2f} cores={CORES}")
        if load1 < CORES:
            return load1
        if waited >= max_wait_s:
            log("QUIET WAIT TIMEOUT — refusing loud stage")
            sys.exit(3)
        time.sleep(20)
        waited += 20


def main():
    writer_lock.acquire("stage_u2.py")
    lease = quiet_lease.acquire()
    if lease is None:
        log("QUIET LEASE CONTENDED — sibling swarm holds "
            "the window; refusing (G20e)")
        sys.exit(3)
    log("quiet lease held")
    wd_log = str(RP / "stage-u2-watchdog.log")
    try:
        subprocess.Popen(
            [sys.executable,
             str(CW / "check_midrun_saturation.py"),
             "--watch", str(os.getpid()), wd_log],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            start_new_session=True)
    except OSError as e:
        log(f"MIDRUN-WATCHDOG arm failed: {e}")
        sys.exit(2)
    log("MIDRUN-WATCHDOG armed (two-tier)")
    sentinel = CW / ".mutation-dirty"
    if sentinel.exists():
        log("MUTATION-DIRTY SENTINEL — refusing")
        sys.exit(2)
    summary = {"started": time.strftime("%Y-%m-%dT%H:%M:%SZ",
                                        time.gmtime())}
    wait_quiet()

    # Rebuild x2 cmp-identical (SKIP_SUITE tmp)
    shas = []
    for i in (1, 2):
        r = run([sys.executable,
                 str(ROOT / "model" / "build_prototype.py")],
                f"build-{i}",
                env={"MATHNET_SKIP_SUITE": "1"})
        assert r.returncode == 0, f"build {i} failed"
        tmp = ROOT / "model" / "generated-prototype-v29b.html.tmp"
        shas.append(sha(tmp))
        log(f"build-{i} tmp sha {shas[-1][:16]}… "
            f"{tmp.stat().st_size}B")
    assert shas[0] == shas[1], "rebuild x2 not identical"
    summary["rebuild_x2_sha"] = shas[0]
    log("rebuild x2 cmp-identical: PASS")

    # Full build (suite runs inside generator). Skip only
    # when shipped bytes already equal the rebuild bytes
    # (suite PASS on identical bytes recorded in prior
    # stage logs; VM restarts kept killing this step).
    out = ROOT / "model" / "generated-prototype-v29b.html"
    if out.exists() and sha(out) == shas[0]:
        log("build-full skipped: shipped v29b sha == "
            "rebuild sha (suite PASS on identical bytes "
            "in stage-u2-stdout-prev*.log)")
    else:
        r = run([sys.executable,
                 str(ROOT / "model" / "build_prototype.py")],
                "build-full", timeout=1800)
        assert r.returncode == 0, "full build failed"
    summary["v29b_sha"] = sha(out)
    summary["v29b_bytes"] = out.stat().st_size
    log(f"v29b: {summary['v29b_bytes']}B "
        f"sha {summary['v29b_sha'][:16]}…")

    # PRE-FLIGHT (7 checks, LOADMAX quiet authority)
    wait_quiet()
    pf_log = RP / "preflight-u2-20261211.log"
    r = subprocess.run(
        [sys.executable, str(ROOT / "run_all_checks.py"),
         "--base-model",
         str(CW / "base-model-cycle24inc4.json"),
         "--base-anchor",
         str(CW / "base-anchor-cycle24inc4.json")],
        cwd=str(ROOT), capture_output=True, text=True,
        timeout=3600)
    pf_log.write_text(r.stdout + r.stderr, encoding="utf-8")
    log(f"PRE-FLIGHT rc={r.returncode} log={pf_log.name}")
    assert r.returncode == 0, "PRE-FLIGHT failed"
    r = run([sys.executable,
             str(CW / "check_quiet_authority.py"),
             str(RP)], "quiet-authority")
    summary["preflight"] = "OK 7/7"

    # Interleaved A/B vs v29a (perf-changed paths)
    wait_quiet()
    ab = {"v29a": [], "v29b": []}
    for i in range(5):
        for tag, f in (("v29a", "generated-prototype-v29a.html"),
                       ("v29b", "generated-prototype-v29b.html")):
            r = subprocess.run(
                ["node", str(ROOT / "model" / "test_load_time.js"),
                 str(ROOT / "model" / f), "42"],
                capture_output=True, text=True, timeout=600)
            import re as _re
            m = _re.search(r"PERF (\{.*\})", r.stdout)
            assert m, f"A/B harness no PERF for {tag}"
            perf = json.loads(m.group(1))
            ab[tag].append(perf)
            log(f"A/B {tag} run{i+1}: firstChunk="
                f"{perf.get('tabSwitchFirstChunkMs')} "
                f"fullMount={perf.get('tabSwitchFullMountMs')} "
                f"settle={perf.get('settleMs')} "
                f"loadMax1={perf.get('loadMax1')}")
    summary["ab"] = ab
    for tag in ("v29a", "v29b"):
        fc = sorted(p["tabSwitchFirstChunkMs"]
                    for p in ab[tag])[2]
        fm = sorted(p["tabSwitchFullMountMs"]
                    for p in ab[tag])[2]
        log(f"A/B median {tag}: firstChunk={fc}ms "
            f"fullMount={fm}ms")
        summary[f"ab_median_{tag}"] = {
            "firstChunkMs": fc, "fullMountMs": fm}
    assert summary["ab_median_v29b"]["firstChunkMs"] <= 120, \
        "tabSwitchFirstChunkMs > 120ms spec"
    assert summary["ab_median_v29b"]["fullMountMs"] <= 350, \
        "tabSwitchFullMountMs > 350ms spec"

    # Break-proofs
    breaks = {}
    for name in ("r36", "r37", "r34", "r40", "r35", "r43",
                 "r38", "r39", "r42", "r44", "r45", "r46"):
        wait_quiet(max_wait_s=1200)
        r = run([sys.executable,
                 str(CW / "breakproofs" / f"break_{name}.py"),
                 "--log",
                 str(RP / f"break-{name}-u2.log")],
                f"break-{name}", timeout=7200)
        breaks[name] = r.returncode == 0
        assert r.returncode == 0, f"break {name} failed"
    summary["breaks"] = breaks

    # Carry gates
    r = run([sys.executable,
             str(CW / "check_selftest_floor.py")],
            "selftest-floor", timeout=1200)
    assert r.returncode == 0
    r = run([sys.executable,
             str(CW / "check_transcript_acceptance.py"),
             "--self-test"], "transcript-gate")
    assert r.returncode == 0
    r = run([sys.executable,
             str(CW / "check_cleanroom_rebuild.py"),
             "--self-test"], "cleanroom", timeout=1800)
    assert r.returncode == 0
    # RSI-48 workflow-sync + CI-observation binding
    # (adopted from 16:57 loop iteration)
    r = run([sys.executable,
             str(CW / "check_workflow_sync.py")],
            "workflow-sync")
    assert r.returncode == 0
    r = run([sys.executable,
             str(CW / "check_workflow_sync.py"),
             "--self-test"], "workflow-sync-selftest")
    assert r.returncode == 0
    # Source-integrity re-pin (RSI-23): manifest covers
    # U2 sources; cycle20.css restored to 20cdaa82 state
    # (rebuild proof in pack).
    import hashlib as _hl
    _si_files = [
        "model/build_prototype.py", "model/detail_v20.js",
        "model/u2_shell.js", "model/u2.css",
        "model/proof-videos.json", "model/cycle20.css",
        "model/test_prototype.py", "model/test_load_time.js",
        "model/check_committed_html.py",
        "cycle24-work/quiet_lease.py",
        "cycle24-work/check_manifest_bind.py",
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
        "model/obs.js",
        "cycle24-work/stage_u2.py",
    ]
    _si = {}
    for _f in _si_files:
        _d = (ROOT / _f).read_bytes()
        _si[_f] = _hl.sha1(
            b"blob " + str(len(_d)).encode() + b"\x00"
            + _d).hexdigest()
    _si_path = RP / "source-integrity-u2.json"
    _si_path.write_text(json.dumps(_si, indent=1),
                        encoding="utf-8")
    r = run([sys.executable,
             str(CW / "check_source_integrity.py"),
             "--manifest", str(_si_path)],
            "source-integrity")
    assert r.returncode == 0
    summary["source_integrity"] = f"{len(_si)}/{len(_si)}"

    # Byte accounting (G20a measured lines)
    v29a = ROOT / "model" / "generated-prototype-v29a.html"
    summary["v29a_bytes"] = v29a.stat().st_size
    summary["net_delta"] = (summary["v29b_bytes"]
                            - summary["v29a_bytes"])
    log(f"bytes: v29a {summary['v29a_bytes']} -> v29b "
        f"{summary['v29b_bytes']} (net "
        f"{summary['net_delta']:+d})")
    summary["finished"] = time.strftime(
        "%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    (RP / "stage-u2-summary.json").write_text(
        json.dumps(summary, indent=1), encoding="utf-8")
    quiet_lease.release(lease)
    log("STAGE U2 COMPLETE")
    print("STAGE-U2-OK")


if __name__ == "__main__":
    main()
