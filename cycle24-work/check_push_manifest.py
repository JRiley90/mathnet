#!/usr/bin/env python3
"""RSI-16 Hardened Push-Manifest & Git-Blob Parity Gate.


Verifies before any GitHub push that:
1. Every CI-critical local file whose git blob SHA-1 differs from remote HEAD
   is included in the push manifest (closes stale-blob drift like CI #22 and
   CI #85 test_load_time.js).
2. Every file imported or subprocess-referenced by CI scripts/workflow exists
   either in remote HEAD (at matching blob SHA-1) or in the push manifest
   (closes missing new files like rain_glyphs.py and cycle*-work/ paths like CI #34).
3. Every manifest path exists locally, is valid UTF-8 text (no binary pushes),
   and never targets .github/workflows/ (connector 403 guard).
"""
import argparse, hashlib, json, re, sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
WORKFLOW = ROOT / ".github" / "workflows" / "mathnet-ci.yml"
SCAN_ROOTS = ("model", "lean-test", "scripts")
EXTRA_TOP = ("run_all_checks.py",)
SKIP_PARTS = {".git", ".lake", "__pycache__", "node_modules"}
SKIP_SUFFIXES = {".png", ".webp", ".jpg", ".jpeg", ".gif", ".ico", ".pyc", ".olean", ".zip"}


def git_blob_sha1(path: Path) -> str:
    data = path.read_bytes()
    header = f"blob {len(data)}\0".encode("ascii")
    return hashlib.sha1(header + data).hexdigest()


def iter_local_ci_files(root: Path) -> list[str]:
    out = []
    for top in EXTRA_TOP:
        p = root / top
        if p.is_file():
            out.append(top)
    for folder in SCAN_ROOTS:
        base = root / folder
        if not base.exists():
            continue
        for p in sorted(base.rglob("*")):
            if not p.is_file():
                continue
            rel = p.relative_to(root)
            if any(part in SKIP_PARTS for part in rel.parts):
                continue
            if p.suffix.lower() in SKIP_SUFFIXES:
                continue
            # Skip unreferenced historical scratch dumps inside lean-test/runs except latest + model-referenced
            out.append(rel.as_posix())
    return sorted(set(out))


def extract_ci_referenced_paths(root: Path) -> set[str]:
    refs = set()
    sources = [
        root / "model" / "test_model.py",
        root / "model" / "test_prototype.py",
        root / "model" / "build_prototype.py",
        root / "run_all_checks.py",
        root / ".github" / "workflows" / "mathnet-ci.yml",
    ]
    pat = re.compile(
        r"""['"]((?:model|lean-test|scripts|cycle\d+-work)/[A-Za-z0-9_./-]+\.(?:py|js|json|css|html|sh|txt|lean))['"]"""
    )
    # Pathlib "/" joins (Fix U1-3, Gemini fast re-check 11 Dec 2026):
    # _root / "cycle24-work" / "token_inventory.py" and chained
    # multi-segment forms _HERE.parent / "cycle22-work" / "livefix" /
    # "test_init_order.js". The joined-literal pattern above cannot see
    # these; R36's two subprocess scripts slipped the manifest that way.
    pathlib_pat = re.compile(
        r"""/\s*['"]((?:model|lean-test|scripts|cycle\d+-work))['"]((?:\s*/\s*['"][A-Za-z0-9_.-]+['"])+)"""
    )
    seg_pat = re.compile(r"""['"]([A-Za-z0-9_.-]+)['"]""")
    for src in sources:
        if not src.is_file():
            continue
        text = src.read_text(encoding="utf-8", errors="ignore")
        for m in pat.finditer(text):
            rel = m.group(1)
            if (root / rel).is_file():
                refs.add(rel)
        for m in pathlib_pat.finditer(text):
            segs = seg_pat.findall(m.group(2))
            if not segs or not re.search(r"\.(?:py|js|json|css|html|sh|txt|lean)$", segs[-1]):
                continue
            rel = "/".join([m.group(1)] + segs)
            if (root / rel).is_file():
                refs.add(rel)
    # Local Python imports inside model/test_prototype.py and model/build_prototype.py
    imp_pat = re.compile(r"^\s*(?:import|from)\s+([A-Za-z_][A-Za-z0-9_]*)", re.M)
    for src in (root / "model" / "test_prototype.py", root / "model" / "build_prototype.py", root / "model" / "test_model.py"):
        if not src.is_file():
            continue
        for m in imp_pat.finditer(src.read_text(encoding="utf-8", errors="ignore")):
            cand = root / "model" / f"{m.group(1)}.py"
            if cand.is_file():
                refs.add(cand.relative_to(root).as_posix())
    return refs


def verify_manifest(root: Path, remote_tree: dict[str, str], manifest: list[str]) -> list[str]:
    errors = []
    manifest_set = set(manifest)


    # 1. Validate every manifest entry locally
    for rel in sorted(manifest_set):
        if rel.startswith(".github/workflows/"):
            errors.append(f"WORKFLOW_FORBIDDEN: {rel} (must push via GitHub web UI)")
            continue
        p = root / rel
        if not p.is_file():
            errors.append(f"MANIFEST_MISSING_ON_DISK: {rel}")
            continue
        try:
            p.read_bytes().decode("utf-8")
        except UnicodeDecodeError:
            errors.append(f"MANIFEST_BINARY_NON_UTF8: {rel}")


    # 2. Check all CI-referenced paths exist remotely (at current blob SHA) OR in manifest
    ci_refs = extract_ci_referenced_paths(root)
    for rel in sorted(ci_refs):
        local_sha = git_blob_sha1(root / rel)
        remote_sha = remote_tree.get(rel)
        if remote_sha is None and rel not in manifest_set:
            errors.append(f"CI_REF_ABSENT_REMOTE_AND_MANIFEST: {rel}")
        elif remote_sha is not None and remote_sha != local_sha and rel not in manifest_set:
            errors.append(
                f"CI_REF_STALE_REMOTE_BLOB: {rel} (remote={remote_sha[:8]} != disk={local_sha[:8]})"
            )


    # 3. Check blob-SHA parity for all tracked CI-tree files (model/, lean-test/, scripts/, run_all_checks.py)
    for rel in iter_local_ci_files(root):
        local_sha = git_blob_sha1(root / rel)
        remote_sha = remote_tree.get(rel)
        if remote_sha is not None and remote_sha != local_sha and rel not in manifest_set:
            errors.append(
                f"STALE_REMOTE_BLOB_OMITTED: {rel} (remote={remote_sha[:8]} != disk={local_sha[:8]})"
            )
    return errors


def self_test() -> int:
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        r = Path(td)
        (r / "model").mkdir()
        (r / "cycle22-work" / "livefix").mkdir(parents=True)
        (r / "model" / "rain_glyphs.py").write_text("X = 1\n", encoding="utf-8")
        (r / "model" / "test_load_time.js").write_text("console.log('new');\n", encoding="utf-8")
        (r / "cycle22-work" / "livefix" / "test_init_order.js").write_text("ok();\n", encoding="utf-8")
        (r / "model" / "test_prototype.py").write_text(
            "import rain_glyphs\nP1 = 'model/test_load_time.js'\n"
            "P2 = 'cycle22-work/livefix/test_init_order.js'\n",
            encoding="utf-8",
        )
        remote = {
            "model/test_prototype.py": git_blob_sha1(r / "model" / "test_prototype.py"),
            "model/test_load_time.js": "0000000000000000000000000000000000000000",  # stale!
        }
        e1 = verify_manifest(r, remote, ["model/test_load_time.js", "cycle22-work/livefix/test_init_order.js"])
        assert any("rain_glyphs.py" in e for e in e1), f"missed rain_glyphs: {e1}"
        e2 = verify_manifest(r, remote, ["model/rain_glyphs.py", "cycle22-work/livefix/test_init_order.js"])
        assert any("test_load_time.js" in e for e in e2), f"missed stale blob: {e2}"
        e3 = verify_manifest(r, remote, ["model/rain_glyphs.py", "model/test_load_time.js"])
        assert any("test_init_order.js" in e for e in e3), f"missed cycle-work ref: {e3}"
        e4 = verify_manifest(
            r, remote,
            ["model/rain_glyphs.py", "model/test_load_time.js", "cycle22-work/livefix/test_init_order.js"],
        )
        assert not e4, f"valid manifest failed: {e4}"
        # Case 5 (Fix U1-3): pathlib "/" joins — 2-segment and chained
        # multi-segment — must be detected as CI references.
        (r / "cycle24-work").mkdir()
        (r / "cycle24-work" / "foo.py").write_text("ok\n", encoding="utf-8")
        (r / "model" / "test_prototype.py").write_text(
            "import rain_glyphs\nP1 = 'model/test_load_time.js'\n"
            "P2 = 'cycle22-work/livefix/test_init_order.js'\n"
            "P3 = str(_root / \"cycle24-work\" / \"foo.py\")\n"
            "P4 = _HERE.parent / \"cycle22-work\" / \"livefix\" / \"test_init_order.js\"\n",
            encoding="utf-8",
        )
        refs5 = extract_ci_referenced_paths(r)
        assert "cycle24-work/foo.py" in refs5, f"pathlib 2-seg join missed: {sorted(refs5)}"
        assert "cycle22-work/livefix/test_init_order.js" in refs5, f"pathlib multi-seg join missed: {sorted(refs5)}"
        e5 = verify_manifest(
            r, remote,
            ["model/rain_glyphs.py", "model/test_load_time.js", "cycle22-work/livefix/test_init_order.js"],
        )
        assert any("cycle24-work/foo.py" in e for e in e5), f"pathlib ref omission not flagged: {e5}"
    print("SELF-TEST PASS (5/5): missing new file, stale remote blob, missing cycle-work ref, valid manifest, pathlib-join refs (2-seg + multi-seg)")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--remote-tree", help="JSON mapping repo_path -> git_blob_sha1 from live remote HEAD")
    ap.add_argument("--manifest", help="JSON list or newline-separated file of manifest paths")
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()
    # .mutation-dirty sentinel (RSI-23 class, Gemini
    # audit blocker 3): never verify a push manifest
    # against a tree a killed mutation run may have
    # left dirty.
    _sentinel = ROOT / "cycle24-work" / ".mutation-dirty"
    if _sentinel.exists():
        print(
            "MUTATION-DIRTY SENTINEL: refusing to verify "
            f"push manifest — {_sentinel} exists "
            f"({_sentinel.read_text(encoding='utf-8').strip()}). "
            "Verify source SHAs, restore if needed, then "
            "remove the sentinel.")
        return 2
    if args.self_test:
        return self_test()
    if not args.remote_tree or not args.manifest:
        ap.error("--remote-tree and --manifest are required unless --self-test")
    remote_tree = json.loads(Path(args.remote_tree).read_text(encoding="utf-8"))
    raw = Path(args.manifest).read_text(encoding="utf-8").strip()
    manifest = json.loads(raw) if raw.startswith("[") else [ln.strip() for ln in raw.splitlines() if ln.strip()]
    errs = verify_manifest(ROOT, remote_tree, manifest)
    if errs:
        print(f"RSI-16 MANIFEST GATE FAIL ({len(errs)} error(s)):")
        for e in errs:
            print("  -", e)
        return 1
    print(f"RSI-16 MANIFEST GATE PASS ({len(manifest)} manifest paths verified against remote blob SHAs + CI refs)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
