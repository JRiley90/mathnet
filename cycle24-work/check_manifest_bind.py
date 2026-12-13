#!/usr/bin/env python3
"""RELAY-LAG MANIFEST DRIFT gate (U2 carry-forward).

Class closed: a push manifest is generated at pack time,
but the push happens later (relay lag through Gemini
audit + approval). If any listed file changes in the
gap, the pushed bytes are not the audited bytes and
every SHA in the pack silently stops describing what
shipped. The manifest therefore carries a hash bind:
per-file SHA-256 plus a manifest SHA-256 over the
canonical (path, sha) list. This gate recomputes both
from disk at push time and aborts on any mismatch.

  --manifest FILE   Verify bind (exit 0 clean, 1 drift,
                    2 fail-closed on malformed input).
  --write FILE      Write a bound manifest for the
                    paths listed on stdin (one per line,
                    relative to ROOT).
  --self-test       Clean PASS; tampered file FAIL;
                    tampered manifest FAIL.
"""
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def file_sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def manifest_sha(entries) -> str:
    canon = "\n".join(f"{e['path']} {e['sha256']}"
                      for e in sorted(entries,
                                      key=lambda e: e["path"]))
    return hashlib.sha256(canon.encode()).hexdigest()


def verify(manifest_path: Path) -> int:
    try:
        data = json.loads(manifest_path.read_text(
            encoding="utf-8"))
        entries = data["entries"]
        bound = data["manifest_sha256"]
    except Exception as exc:
        print(f"MANIFEST-BIND FAIL-CLOSED: {exc}")
        return 2
    if manifest_sha(entries) != bound:
        print("MANIFEST-BIND FAIL: manifest_sha256 does not "
              "match its own entry list (manifest tampered "
              "or regenerated without rebind)")
        return 1
    drift = []
    for e in entries:
        p = ROOT / e["path"]
        if not p.exists():
            drift.append(f"{e['path']}: missing")
        elif file_sha(p) != e["sha256"]:
            drift.append(f"{e['path']}: sha drift")
    if drift:
        print("MANIFEST-BIND FAIL: relay-lag drift — "
              + "; ".join(drift[:6]))
        return 1
    print(f"MANIFEST-BIND PASS: {len(entries)} files, "
          f"manifest_sha256 {bound[:16]}…")
    return 0


def write_manifest(out: Path, paths) -> int:
    entries = [{"path": p, "sha256": file_sha(ROOT / p)}
               for p in paths]
    data = {"entries": entries,
            "manifest_sha256": manifest_sha(entries)}
    out.write_text(json.dumps(data, indent=1), encoding="utf-8")
    print(f"MANIFEST-BIND WROTE: {len(entries)} files -> {out}")
    return 0


def self_test() -> int:
    tmp = Path("/tmp/manifest-bind-selftest")
    tmp.mkdir(exist_ok=True)
    f = ROOT / "cycle24-work" / "quiet_lease.py"
    rel = str(f.relative_to(ROOT))
    mpath = tmp / "manifest.json"
    write_manifest(mpath, [rel])
    ok = verify(mpath) == 0
    print(f"self-test clean: {'PASS' if ok else 'FAIL'}")
    data = json.loads(mpath.read_text())
    data["entries"][0]["sha256"] = "0" * 64
    mpath.write_text(json.dumps(data))
    ok2 = verify(mpath) == 1
    print(f"self-test tampered-entry: "
          f"{'PASS' if ok2 else 'FAIL'}")
    write_manifest(mpath, [rel])
    data = json.loads(mpath.read_text())
    data["manifest_sha256"] = "f" * 64
    mpath.write_text(json.dumps(data))
    ok3 = verify(mpath) == 1
    print(f"self-test tampered-manifest: "
          f"{'PASS' if ok3 else 'FAIL'}")
    mpath.write_text("{bad json")
    ok4 = verify(mpath) == 2
    print(f"self-test malformed: {'PASS' if ok4 else 'FAIL'}")
    total = ok + ok2 + ok3 + ok4
    print(f"SELF-TEST {total}/4")
    return 0 if total == 4 else 1


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        sys.exit(self_test())
    if "--manifest" in sys.argv:
        sys.exit(verify(Path(
            sys.argv[sys.argv.index("--manifest") + 1])))
    if "--write" in sys.argv:
        out = Path(sys.argv[sys.argv.index("--write") + 1])
        paths = [ln.strip() for ln in sys.stdin if ln.strip()]
        sys.exit(write_manifest(out, paths))
    print("usage: --manifest FILE | --write FILE | --self-test")
    sys.exit(2)
