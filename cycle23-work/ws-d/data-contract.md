# WS-D data contract — `p.routes` (Cycle 23)

Coordinator implements this in `build_prototype.py::proof_js(t)`. WS-D's
renderer (`model/detail_v20.js`) consumes it defensively: absent or
malformed `routes` degrades to the pre-Cycle-23 rendering (no comparator,
legacy `p.alternatives` cards).

## What to emit

Add one key, `"routes"`, to the `obj` dict returned by `proof_js(t)`:
an array with **one entry per proof record of the theorem** in the model
(`m["proofs"]` filtered by `theorem_id == t["id"]`), **main route first**,
remaining routes in model order. (In the current model the main record
already comes first per theorem; sort explicitly anyway:
`sorted(records, key=lambda r: 0 if r["route_class"] == "main" else 1)`
is stable and preserves model order for the rest.)

Each entry:

| Field | Type | Derivation from the model proof record `r` |
|---|---|---|
| `proofId` | string | `r["id"]` (e.g. `"MN-PRF-000002"`) |
| `title` | string | `r["title"]` verbatim |
| `routeClass` | string | `r["route_class"]` (`"main"` / `"independent_route"` / `"variant"`) |
| `technique` | string | `r["technique"]` verbatim |
| `author` | string | Resolve `r["author"]` exactly as theorem authors are resolved in `proof_js`: a list of contributor ids → `", ".join(contrib.get(a, a) ...)`; the string `"unknown"` → `"Unknown"`; any other string verbatim |
| `date` | string | `r["date"]` verbatim (e.g. `"c. 300 BCE"`) |
| `verified` | bool | `r["verification_status"] == "verified"` **AND** `r["formalisation"]` names an `m["formal_proofs"]` record whose own `verification_status == "verified"`. Both halves required; anything else → `false` |
| `steps` | string[] | `r["proof"]` verbatim — authored HTML steps (`<strong>`, `<span class='math'>`), rendered raw by the card renderer exactly as Level 2 renders `s.body` |
| `mistakes` | string | `r["mistakes"] or ""`. Rendered **escaped** by the card renderer (see note below) |
| `ancestry` | string[] | `[a["title"] for a in r["ancestry_logical"]]` (titles only; the card joins with ` → `) |
| `formalId` | string \| null | `r["formalisation"]` or `null`. The card prints “Formalised as {formalId} — see Formal tab”; no links are fabricated |
| `evidenceNote` | string | Same construction as today's `alternatives[].evidenceNote`: `"; ".join(f"{DIM_LABELS[k]}: {v['value']}" for k, v in r["evidence"].items())`. Shown on detail-page route cards as “Its own evidence: …” |

## Reference implementation (drop-in for `proof_js`)

```python
_fml_by_id = {f["id"]: f for f in m["formal_proofs"]}
_records = [r for r in m["proofs"] if r["theorem_id"] == t["id"]]
_records.sort(key=lambda r: 0 if r["route_class"] == "main" else 1)
routes = []
for r in _records:
    _rf = _fml_by_id.get(r.get("formalisation"))
    _verified = (
        r.get("verification_status") == "verified"
        and _rf is not None
        and _rf.get("verification_status") == "verified"
    )
    if isinstance(r["author"], list):
        _rauthor = ", ".join(contrib.get(a, a) for a in r["author"])
    else:
        _rauthor = "Unknown" if r["author"] == "unknown" else str(r["author"])
    routes.append({
        "proofId": r["id"],
        "title": r["title"],
        "routeClass": r["route_class"],
        "technique": r["technique"],
        "author": _rauthor,
        "date": r["date"],
        "verified": _verified,
        "steps": r["proof"],
        "mistakes": r["mistakes"] or "",
        "ancestry": [a["title"] for a in r["ancestry_logical"]],
        "formalId": r["formalisation"] or None,
        "evidenceNote": "; ".join(
            f"{DIM_LABELS[k]}: {v['value']}"
            for k, v in r["evidence"].items()),
    })
# ... then add "routes": routes to obj.
```

(`contrib` and `DIM_LABELS` already exist in `proof_js` scope.)

## Invariants the checker enforces

`cycle23-work/ws-d/check_routes_contract.py` (run after the v23 build)
asserts, per theorem:

1. `routes` present and `len(routes)` == number of model proof records
   for the theorem (48 total across 26 theorems; 18 theorems have ≥ 2).
2. `routes[0].routeClass == "main"` and route order matches model order
   (main first).
3. `verified` re-derived from the model (proof `verification_status` +
   formalisation record's `verification_status`) equals the emitted flag
   for every route. Today that means: 26 main routes `true`, all 22
   non-main routes `false` (`not_attempted`, `formalisation: null`).
4. `steps`, `title`, `technique`, `date`, `mistakes`, `formalId`,
   `ancestry` titles and resolved `author` match the model record.

## Renderer-side guarantees (WS-D, already implemented)

- Badge text is exactly `Lean verified` (only when `route.verified === true`,
  strict boolean) or `Literature route · not separately formalised`.
  A truthy non-boolean (e.g. `"verified"`) does **not** earn the badge.
- `title`, `author`, `date`, `technique`, `mistakes`, `ancestry`,
  `evidenceNote`, `formalId` are `escHTML`-escaped; `steps` render raw
  (authored markup, same trust level as Level 2 `s.body` today).
- Malformed entries (missing title, non-array steps) are filtered out;
  missing optional fields default safely (`author` → `"Unknown"`).
- Comparator renders only when ≥ 2 valid routes remain.

## Notes / honest limits

- **Duplication:** `routes[0].steps` duplicates `p.proofSteps`, and the
  non-main routes duplicate what `p.alternatives` summarises. Keep
  emitting `proofSteps` and `alternatives` unchanged (other consumers —
  query engine, hover preview, fallback rendering — still read them).
  Page-size cost is one extra copy of every alt route's steps; measured
  at build time by the coordinator.
- **Mistakes escaping:** route cards escape `mistakes`, whereas the
  detail page's main “Common mistake” callout still renders
  `p.mistakes` raw. One model record (`MN-PRF-000019`) contains `<em>`
  markup in `mistakes`; on its route card that tag will show literally.
  Escaping is the safer default for per-route text (three other records
  contain bare `<` in maths, e.g. `f(c) < s`, which raw rendering can
  mangle). If the coordinator prefers, strip `<em>`/`</em>` from that
  one record's card text at emission time — do not unescape.
- **No per-route formal links:** `formalId` is shown as text pointing at
  the Formal tab. Per-route View-in-Lean links would need the FML URL
  fields per route; out of scope this cycle (only main routes have
  formalisations today).
