#!/usr/bin/env python3
"""Mechanical single-writer lock for MATHNET stage scripts.

RSI-15 hardening (Gemini N1, Fix A1 round, 9 Dec 2026):
the PROGRESS.md writer registry is a human/agent dispatch
gate; this module is the mechanical backstop. Every
stage_*.py script calls acquire() BEFORE touching model/.
The lock is an exclusive non-blocking flock on
cycle24-work/.writer-lock, held for the process lifetime
(the kernel releases it on exit, including crashes, so a
dead writer can never wedge the tree). A second concurrent
writer aborts immediately with exit code 2 and a message
naming the holder PID — before any file is written.

Usage in a stage script:

    import writer_lock
    writer_lock.acquire("stage_theme.py")

Sabotage proof: cycle24-work/fixpass3/lock-sabotage.py
(second writer attempt while the lock is held -> abort).
"""
import fcntl
import os
import sys
from pathlib import Path

_LOCK_PATH = Path(__file__).resolve().parent / ".writer-lock"
_held = None  # keeps the fd open for the process lifetime


def acquire(owner):
    global _held
    if _held is not None:
        return _held
    fd = os.open(_LOCK_PATH, os.O_CREAT | os.O_RDWR, 0o644)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        holder = ""
        try:
            holder = os.pread(fd, 256, 0).decode(
                "utf-8", "replace").strip()
        except OSError:
            pass
        os.close(fd)
        print(
            f"WRITER LOCK: aborting {owner} — another writer "
            f"holds {_LOCK_PATH} ({holder or 'holder unknown'}). "
            "Single-writer rule (RSI-15): a second concurrent "
            "writer must never touch model/. Wait for the "
            "holder to finish, then re-run.",
            file=sys.stderr)
        sys.exit(2)
    os.ftruncate(fd, 0)
    os.write(fd, f"pid={os.getpid()} owner={owner}\n".encode())
    _held = fd
    return fd
