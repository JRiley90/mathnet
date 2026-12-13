#!/usr/bin/env python3
"""Shared POSIX flock quiet-window lease (G20e / RSI-43).

Class closed: QUIET-WINDOW CONTENTION. Sibling swarms
(mathnet-loop iterations, RSI meta-loop, Atlas batches)
share one 4-core cell; two "quiet" verification windows
can overlap and contaminate each other's perf evidence.
A launch-time load check cannot see a sibling that
starts 30s later. This lease makes the quiet window
exclusive: the holder owns perf-evidence authority;
everyone else waits or does non-perf work.

  acquire(path) -> fd | None   Non-blocking exclusive
                               flock; None if held.
  release(fd)                  Unlock + close.
  --self-test                  Second acquire must fail
                               while held, succeed after
                               release (fail-closed).
"""
import fcntl
import os
import sys
from pathlib import Path

DEFAULT_PATH = Path(__file__).resolve().parent / ".quiet-lease"


def acquire(path=DEFAULT_PATH):
    fd = os.open(str(path), os.O_CREAT | os.O_RDWR, 0o644)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        os.close(fd)
        return None
    os.write(fd, f"{os.getpid()}\n".encode())
    return fd


def release(fd):
    if fd is None:
        return
    try:
        fcntl.flock(fd, fcntl.LOCK_UN)
    finally:
        os.close(fd)


def self_test():
    p = Path("/tmp/quiet-lease-selftest.lock")
    if p.exists():
        p.unlink()
    a = acquire(p)
    assert a is not None, "first acquire failed"
    b = acquire(p)
    assert b is None, "second acquire succeeded while held"
    release(a)
    c = acquire(p)
    assert c is not None, "acquire after release failed"
    release(c)
    print("quiet_lease self-test: PASS "
          "(exclusive while held, free after release)")
    return 0


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        sys.exit(self_test())
    fd = acquire()
    print("LEASED" if fd is not None else "CONTENDED")
    sys.exit(0 if fd is not None else 3)
