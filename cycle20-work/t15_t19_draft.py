# ==== Cycle 20 additions (T15-T19) — splice before the final
# ==== print()/fails block in test_model.py. Also: T10's
# ==== collection list and MN_COLLECTIONS gain "guided_paths".

# --- T15: challenge_log schema (L6, Cycle 20) ---
_t15_bad = []
for _t in m["theorems"]:
    _cl = _t.get("challenge_log")
    if not isinstance(_cl, dict):
        _t15_bad.append(f"{_t['id']}: challenge_log missing")
        continue
    if _cl.get("log_status") not in ("open", "closed"):
        _t15_bad.append(f"{_t['id']}: log_status "
                        f"{_cl.get('log_status')!r}")
    for _k in ("independent_human_reviews",
               "open_critical_challenges"):
        if not isinstance(_cl.get(_k), int) or _cl.get(_k) < 0:
            _t15_bad.append(f"{_t['id']}: {_k} not a count")
    if not isinstance(_cl.get("entries"), list):
        _t15_bad.append(f"{_t['id']}: entries not a list")
    # open challenges must be backed by entries on record
    if (_cl.get("open_critical_challenges") or 0) > 0 and not any(
            e.get("kind") == "challenge" and e.get("status") == "open"
            for e in _cl.get("entries", [])):
        _t15_bad.append(f"{_t['id']}: open challenges claimed with "
                        "no open challenge entry on record")
check("T15 challenge_log schema on every theorem (L6)",
      not _t15_bad, "; ".join(_t15_bad[:6]))

# --- T16: computational_checks consistency (L5, Cycle 20) ---
_t16_bad = []
try:
    _comp_path = _repo_root / "model" / "comp-checks-run.json"
    _script_path = _repo_root / "model" / "run_comp_checks.py"
    _comp = json.loads(_comp_path.read_text(encoding="utf-8"))
    _run_sha = hashlib.sha256(_comp_path.read_bytes()).hexdigest()
    _script_sha = hashlib.sha256(_script_path.read_bytes()).hexdigest()
    if _comp.get("script_sha256") != _script_sha:
        _t16_bad.append("run script_sha256 != run_comp_checks.py")
    for _t in m["theorems"]:
        _cc = _t.get("computational_checks")
        if not isinstance(_cc, dict):
            _t16_bad.append(f"{_t['id']}: computational_checks missing")
            continue
        if _cc.get("run_sha256") != _run_sha:
            _t16_bad.append(f"{_t['id']}: run_sha256 stale")
        if _cc.get("script_sha256") != _script_sha:
            _t16_bad.append(f"{_t['id']}: script_sha256 stale")
        _res = _comp.get("results", {}).get(_t["id"])
        if _res is None:
            _t16_bad.append(f"{_t['id']}: no run result")
            continue
        if _cc.get("status") != _res.get("status"):
            _t16_bad.append(f"{_t['id']}: status != run status")
        if _cc.get("status") == "pass" and not _cc.get("summary"):
            _t16_bad.append(f"{_t['id']}: pass with no summary")
        if (_cc.get("status") == "not_applicable"
                and not _cc.get("note")):
            _t16_bad.append(f"{_t['id']}: N/A with no note")
except OSError as _e:
    _t16_bad.append(f"comp files unreadable: {_e}")
check("T16 computational_checks pinned to the recorded run (L5)",
      not _t16_bad, "; ".join(_t16_bad[:6]))

# --- T17: Proof Journey levels 0-2 (Cycle 20) ---
_t17_bad = []
for _t in m["theorems"]:
    _lv = _t.get("levels")
    if not isinstance(_lv, dict):
        _t17_bad.append(f"{_t['id']}: levels missing")
        continue
    for _k in ("0", "1", "2"):
        _l = _lv.get(_k)
        if not isinstance(_l, dict):
            _t17_bad.append(f"{_t['id']} L{_k}: missing")
            continue
        if not _l.get("objectives"):
            _t17_bad.append(f"{_t['id']} L{_k}: no objectives")
        _steps = _l.get("steps") or []
        if len(_steps) < 2:
            _t17_bad.append(f"{_t['id']} L{_k}: <2 steps")
        for _s in _steps:
            if not _s.get("title") or not _s.get("body"):
                _t17_bad.append(f"{_t['id']} L{_k}: step without "
                                "title/body")
                break
        if not _l.get("provenance"):
            _t17_bad.append(f"{_t['id']} L{_k}: no provenance")
    # templated L2 must carry the main proof's step count
    _l2 = _lv.get("2") or {}
    if "templated" in (_l2.get("provenance") or "").lower():
        _main = next((p for p in m["proofs"]
                      if p["theorem_id"] == _t["id"]
                      and p["route_class"] == "main"), None)
        if _main and len(_l2.get("steps") or []) != len(_main["proof"]):
            _t17_bad.append(f"{_t['id']} L2: templated but step "
                            "count != main proof")
check("T17 Proof Journey Levels 0-2 complete + provenance",
      not _t17_bad, "; ".join(_t17_bad[:6]))

# --- T18: guided_paths schema + reference resolution (Cycle 20) ---
_t18_bad = []
_gp = m.get("guided_paths")
if not isinstance(_gp, list) or not _gp:
    _t18_bad.append("guided_paths missing/empty")
else:
    _node_ids = ({t["legacy_id"] for t in m["theorems"]}
                 | {t["id"] for t in m["theorems"]}
                 | {c["id"] for c in m["concepts"]})
    _prf_ids = {p["id"] for p in m["proofs"]}
    for _g in _gp:
        if not re.fullmatch(r"MN-GP-\d{6}", _g.get("id") or ""):
            _t18_bad.append(f"guided path id malformed: {_g.get('id')}")
        if not _g.get("steps"):
            _t18_bad.append(f"{_g.get('id')}: no steps")
        _all_steps = list(_g.get("steps") or [])
        for _b in _g.get("branches") or []:
            _all_steps += _b.get("steps") or []
        for _s in _all_steps:
            _node = _s.get("node") or _s.get("node_id") or ""
            if _node and _node not in _node_ids:
                _t18_bad.append(f"{_g['id']}: step node {_node!r} "
                                "does not resolve")
            _prf = _s.get("proof") or _s.get("proof_id") or ""
            if _prf and _prf not in _prf_ids:
                _t18_bad.append(f"{_g['id']}: step proof {_prf!r} "
                                "does not resolve")
check("T18 guided_paths resolve to model records",
      not _t18_bad, "; ".join(_t18_bad[:6]))

# --- T19: target queue disjointness + schema (Cycle 20) ---
_t19_bad = []
try:
    _tq = json.loads((_repo_root / "model" / "target-queue.json")
                     .read_text(encoding="utf-8"))
    _entries = _tq.get("entries", _tq if isinstance(_tq, list) else [])
    _admitted = {re.sub(r"\W+", " ", t["title"].lower()).strip()
                 for t in m["theorems"]}
    _ranks = sorted(e.get("rank") for e in _entries)
    if _ranks != list(range(1, len(_entries) + 1)):
        _t19_bad.append(f"ranks not contiguous: {_ranks}")
    for _e in _entries:
        _norm = re.sub(r"\W+", " ",
                       (_e.get("title") or "").lower()).strip()
        if _norm in _admitted:
            _t19_bad.append(f"queue entry {_e.get('title')!r} "
                            "already admitted")
        if _e.get("declaration_status") not in (
                "verified-at-fc4f59e", "candidate-unverified"):
            _t19_bad.append(f"{_e.get('title')}: declaration_status "
                            f"{_e.get('declaration_status')!r}")
        if (_e.get("declaration_status") == "verified-at-fc4f59e"
                and not (_e.get("declaration") and _e.get("file")
                         and _e.get("line"))):
            _t19_bad.append(f"{_e.get('title')}: verified but no "
                            "declaration/file/line")
except OSError as _e:
    _t19_bad.append(f"target-queue.json unreadable: {_e}")
check("T19 target queue disjoint from admitted theorems",
      not _t19_bad, "; ".join(_t19_bad[:6]))
