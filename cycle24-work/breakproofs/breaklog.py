#!/usr/bin/env python3
"""Append-only break-proof logging with resume-by-verdict.

Failure class RESTART LOG DESTRUCTION (10 Dec 2026, twice):
a runtime-restart recovery relaunched a break queue with a
truncating redirect (`> break-r35-u1.log`), destroying the
partial verdicts of the interrupted run. A rename-before-
truncate rule would not have covered the recovery path —
the recovery command itself truncates.

Redesign (RSI, 12:57 audit): runners own their log file
and only ever APPEND. Each run writes a header carrying
the guard-version triple (test_prototype.py SHA, runner
SHA, shipped-HTML SHA). Verdicts are deterministic given
the triple, so a restarted runner RESUMES: cases with a
satisfied verdict (CAUGHT, or HELD for negative controls)
recorded under the identical triple are skipped, with the
skip list printed in the run header; only missing or
unsatisfied cases re-run. A kill at any point loses at
most the in-flight case; every recorded verdict survives
byte-identical (append-only prefix property).

Gates parse run segments: verdicts count only from
segments whose triple matches the current files;
conflicting verdicts for one case inside matching
segments FAIL completeness. A log whose latest matching
segment has no summary line is INCOMPLETE and can never
PASS the signature gate.

RSI-36/37 adoptions (10 Dec 18:57 audit):
- Segment headers carry a load stamp (loadavg 1/5/15 +
  core count) so perf FAIL evidence is attributable to
  machine load after the fact (queue-health gate FAILs
  unstamped perf evidence).
- Resume headers carry a gap cause when known
  (BREAKLOG_GAP_CAUSE=restart|crash|manual), so a
  restart is distinguishable from a crash or manual
  kill in provenance.
- Case-boundary self-abort: verdict() re-checks the
  guard-version triple before writing; if any source
  SHA diverged mid-run (in-flight fix invalidating the
  segment), the runner writes ABORTED-SOURCE-CHANGED
  and exits 3 immediately instead of verdicting to a
  summary that can never PASS (doom class).

Usage in a runner:
    from breaklog import BreakLog
    log = BreakLog(log_path, runner_file=__file__,
                   negative_controls=NEGATIVE_CONTROLS)
    log.header()                      # stamp + skip list
    if log.satisfied(name): ...       # resume-skip
    log.verdict(name, desc, "CAUGHT", rc, fail_lines)
    log.summary("R35 break-proofs", satisfied, total, held)

--self-test simulates a kill mid-run and a corrupted
stored verdict (resume must re-run exactly that case).
"""
import hashlib
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HEADER_RE = re.compile(
    r"^=== RUN (\S+) guard-version test_prototype\.py "
    r"sha256=([0-9a-f]{64}) runner=(\S+) sha256=([0-9a-f]{64}) "
    r"html sha256=([0-9a-f]{64})")
STAMP_RE = re.compile(
    r"# guard-version test_prototype\.py sha256=([0-9a-f]{64}) "
    r"runner=(\S+) sha256=([0-9a-f]{64}) html sha256=([0-9a-f]{64})")
VERDICT_RE = re.compile(
    r"^(R\d+(?:-IDX-S\d+|-\d+[a-z]?|-[A-Z]+)?)\s*\(.*\):\s*"
    r"(CAUGHT|NOT CAUGHT|HELD|NOT HELD)\b")
SKIP_RE = re.compile(
    r"^(R\d+(?:-IDX-S\d+|-\d+[a-z]?|-[A-Z]+)?)\s*\(.*\):\s*"
    r"SKIPPED — (CAUGHT|HELD) verdict carried")
SUMMARY_RE = re.compile(
    r"break-proofs: (\d+)/(\d+) (?:satisfied|caught)")


def sha256_file(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def current_triple(runner_file, html_path=None):
    html_path = html_path or (
        ROOT / "model" / "generated-prototype-v29b.html")
    return (sha256_file(ROOT / "model" / "test_prototype.py"),
            sha256_file(runner_file),
            sha256_file(html_path))


def parse_segments(text):
    """Split log text into run segments.

    Returns list of dicts {triple|None, verdicts:{case:verdict},
    evidence:{case:[lines]}, summary:(sat,total)|None}.
    Lines before the first header/stamp form a segment with
    triple None (legacy); a bare stamp line (pre-breaklog
    logs) also opens a segment.
    """
    segments = []
    cur = {"triple": None, "verdicts": {}, "evidence": {},
           "summary": None}
    segments.append(cur)
    case = None
    for ln in text.splitlines():
        m = HEADER_RE.match(ln) or STAMP_RE.match(ln)
        if m:
            is_hdr = m.re is HEADER_RE
            cur = {"triple": (m.group(2) if is_hdr
                              else m.group(1),
                              m.group(4) if is_hdr
                              else m.group(3),
                              m.group(5) if is_hdr
                              else m.group(4)),
                   "runner": (m.group(3) if is_hdr
                              else m.group(2)),
                   "verdicts": {}, "evidence": {},
                   "summary": None}
            segments.append(cur)
            case = None
            continue
        vm = VERDICT_RE.match(ln.strip()) or \
            SKIP_RE.match(ln.strip())
        if vm:
            case = vm.group(1)
            cur["verdicts"][case] = vm.group(2)
            cur["evidence"].setdefault(case, [])
            continue
        sm = SUMMARY_RE.search(ln)
        if sm:
            cur["summary"] = (int(sm.group(1)), int(sm.group(2)))
            continue
        if case and ln.strip().startswith("FAIL"):
            cur["evidence"].setdefault(case, []).append(ln.strip())
    return [s for s in segments
            if s["triple"] is not None or s["verdicts"]]


class BreakLog:
    def __init__(self, path, runner_file,
                 negative_controls=frozenset(), html_path=None):
        self.path = Path(path)
        self.runner_file = Path(runner_file)
        self.negative_controls = set(negative_controls)
        self.triple = current_triple(runner_file, html_path)
        self.carried = {}
        if self.path.is_file():
            text = self.path.read_text(encoding="utf-8")
            for seg in parse_segments(text):
                if seg["triple"] != self.triple:
                    continue
                for case, verdict in seg["verdicts"].items():
                    if verdict in ("CAUGHT", "HELD"):
                        self.carried[case] = verdict
                    elif case in self.carried:
                        # later unsatisfied verdict overrides
                        del self.carried[case]
        # Quiet re-proof (carried-load gate): named cases
        # are NOT carried — they re-execute this segment
        # so their verdict binds to this segment's load
        # window (perf-target cases carried from an
        # overloaded segment owe a quiet re-proof).
        import os as _os_rp
        self.reproof = [c.strip() for c in
                        _os_rp.environ.get(
                            "BREAKLOG_REPROOF", "").split(",")
                        if c.strip()]
        for _c in self.reproof:
            self.carried.pop(_c, None)
        self.fh = open(self.path, "a", encoding="utf-8")

    def _write(self, line=""):
        self.fh.write(line + "\n")
        self.fh.flush()
        print(line, flush=True)

    def header(self):
        ts = datetime.now(timezone.utc).strftime(
            "%Y-%m-%dT%H:%M:%SZ")
        tp, rn, hh = self.triple
        import os
        try:
            la = os.getloadavg()
            load = (f" loadavg={la[0]:.2f},{la[1]:.2f},"
                    f"{la[2]:.2f} cores={os.cpu_count()}")
        except OSError:
            load = " loadavg=unavailable"
        gap = ""
        if self.carried:
            cause = os.environ.get(
                "BREAKLOG_GAP_CAUSE", "unknown")
            gap = f" gap={cause}"
        self._write(
            f"=== RUN {ts} guard-version test_prototype.py "
            f"sha256={tp} runner={self.runner_file.name} "
            f"sha256={rn} html sha256={hh}{load}{gap}")
        if self.carried:
            skips = ", ".join(sorted(self.carried))
            self._write(
                f"# resume: {len(self.carried)} satisfied "
                f"verdict(s) carried under identical "
                f"guard-version triple; skipping: {skips}")
        else:
            self._write("# resume: no carried verdicts "
                        "(fresh or triple changed)")
        if getattr(self, "reproof", None):
            self._write(
                "# reproof: re-executing "
                + ", ".join(self.reproof)
                + " (carried-load quiet re-proof; verdict "
                  "binds to this segment's load window)")

    def check_triple_or_abort(self, case):
        """Case-boundary doom self-abort (RSI-36): if any
        source SHA diverged from the segment triple, the
        segment can never PASS; abort now, append-only,
        with a named line instead of verdicting on."""
        now = current_triple(self.runner_file)
        if now != self.triple:
            self._write(
                f"ABORTED-SOURCE-CHANGED case={case} "
                f"segment_triple={self.triple[0][:12]}/"
                f"{self.triple[1][:12]}/"
                f"{self.triple[2][:12]} "
                f"current_triple={now[0][:12]}/"
                f"{now[1][:12]}/{now[2][:12]} — segment "
                "invalidated by in-flight source change; "
                "restart required")
            self.fh.close()
            raise SystemExit(3)

    def satisfied(self, case):
        return case in self.carried

    def skip_line(self, case, desc):
        self._write(
            f"{case} ({desc}): SKIPPED — {self.carried[case]} "
            "verdict carried from earlier run under "
            "identical guard-version triple")

    def verdict(self, case, desc, verdict, suite_exit,
                evidence_lines=(), note=""):
        self.check_triple_or_abort(case)
        line = (f"{case} ({desc}): {verdict} "
                f"(suite exit {suite_exit}{note})")
        self._write(line)
        for ev in evidence_lines:
            self._write(f"    {ev}")

    def summary(self, prefix, satisfied, total, held=0):
        self._write(
            f"{prefix}: {satisfied}/{total} satisfied "
            f"({held} HELD negative control)")
        self.fh.close()


def _self_test():
    import tempfile
    cases = []
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        runner = td / "fake_runner.py"
        runner.write_text("# fake\n", encoding="utf-8")
        logp = td / "break-fake.log"
        # Run 1: two verdicts, then "kill" (no summary).
        log = BreakLog(logp, runner, {"R99-3"})
        log.header()
        log.verdict("R99-1", "a", "CAUGHT", 1, ["FAIL X a"])
        log.verdict("R99-2", "b", "NOT CAUGHT", 0)
        log.fh.close()
        prefix = logp.read_bytes()
        # Run 2 (resume): X-1 carried, X-2 re-run, X-3 held.
        log = BreakLog(logp, runner, {"R99-3"})
        cases.append(("resume carries CAUGHT only",
                      log.carried == {"R99-1": "CAUGHT"}))
        log.header()
        log.skip_line("R99-1", "a")
        log.verdict("R99-2", "b", "CAUGHT", 1, ["FAIL X b"])
        log.verdict("R99-3", "c", "HELD", 0)
        log.summary("R99 break-proofs", 3, 3, held=1)
        after = logp.read_bytes()
        cases.append(("append-only prefix preserved",
                      after.startswith(prefix)))
        segs = parse_segments(after.decode())
        match = [s for s in segs if s["triple"] == log.triple]
        cases.append(("segments parse with triple",
                      len(match) == 2))
        cases.append(("summary recorded in last segment",
                      match[-1]["summary"] == (3, 3)))
        # Corrupt one stored verdict: resume must re-run it.
        text = after.decode().replace(
            "R99-2 (b): CAUGHT", "R99-2 (b): NOT CAUGHT")
        logp.write_text(text, encoding="utf-8")
        log = BreakLog(logp, runner, {"R99-3"})
        cases.append(("corrupted verdict not carried",
                      "R99-2" not in log.carried
                      and log.carried.get("R99-1") == "CAUGHT"
                      and log.carried.get("R99-3") == "HELD"))
        log.fh.close()
        # Triple change: nothing carried.
        runner.write_text("# fake v2\n", encoding="utf-8")
        log = BreakLog(logp, runner, {"R99-3"})
        cases.append(("triple change carries nothing",
                      log.carried == {}))
        log.fh.close()
        # Load stamp present in header.
        log = BreakLog(logp, runner, {"R99-3"})
        log.header()
        log.fh.close()
        text = logp.read_text(encoding="utf-8")
        cases.append(("header carries loadavg stamp",
                      "loadavg=" in text.splitlines()[-2]
                      or "loadavg=" in text))
        # Case-boundary self-abort on source divergence.
        log = BreakLog(logp, runner, {"R99-3"})
        log.header()
        runner.write_text("# fake v3 — in-flight fix\n",
                          encoding="utf-8")
        aborted = False
        try:
            log.verdict("R99-1", "a", "CAUGHT", 1)
        except SystemExit as exc:
            aborted = exc.code == 3
        text = logp.read_text(encoding="utf-8")
        cases.append(("self-abort on source divergence",
                      aborted and
                      "ABORTED-SOURCE-CHANGED" in text))
    ok = all(v for _, v in cases)
    for name, v in cases:
        print(("PASS " if v else "FAIL ") + name)
    print(f"self-test {sum(v for _, v in cases)}/{len(cases)}")
    return 0 if ok else 1


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        sys.exit(_self_test())
    print("breaklog: library module; --self-test available")
