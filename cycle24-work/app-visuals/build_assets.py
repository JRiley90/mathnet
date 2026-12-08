#!/usr/bin/env python3
"""Convert manifest visuals to WebP (max 1280px wide, q88) + base64 sidecars.
Verifies: file exists, WebP decodes, dimensions, alt present. Writes size data
to assets/sizes.json for the report."""
import json, os, base64, hashlib
from PIL import Image

BASE = os.path.expanduser("~/workspace/commercial/mathnet")
MAN = os.path.join(BASE, "cycle24-work/app-visuals/visuals-manifest.json")
OUT = os.path.join(BASE, "cycle24-work/app-visuals/assets")
os.makedirs(OUT, exist_ok=True)

manifest = json.load(open(MAN, encoding="utf-8"))
rows = []
errors = []
for e in manifest:
    src = os.path.join(BASE, e["source_file"])
    dst = os.path.join(OUT, e["id"] + ".webp")
    b64p = os.path.join(OUT, e["id"] + ".b64.txt")
    try:
        im = Image.open(src).convert("RGB")
        ow, oh = im.size
        if ow > 1280:
            im = im.resize((1280, round(oh * 1280 / ow)), Image.LANCZOS)
        im.save(dst, "WEBP", quality=88, method=6)
        # verify decode + dimensions
        chk = Image.open(dst)
        chk.load()
        assert chk.format == "WEBP" and chk.size == im.size, (chk.format, chk.size, im.size)
        data = open(dst, "rb").read()
        b64 = base64.b64encode(data).decode()
        with open(b64p, "w", encoding="ascii") as f:
            f.write(b64)
        # round-trip check
        assert base64.b64decode(open(b64p).read()) == data
        rows.append({
            "id": e["id"], "kind": e["kind"], "record_ref": e["record_ref"],
            "source_file": e["source_file"], "src_bytes": os.path.getsize(src),
            "src_dims": f"{ow}x{oh}", "webp": f"cycle24-work/app-visuals/assets/{e['id']}.webp",
            "webp_bytes": len(data), "b64_bytes": len(b64),
            "dims": f"{im.size[0]}x{im.size[1]}",
            "sha256": hashlib.sha256(data).hexdigest(),
            "alt_present": bool(e["alt_text"]),
        })
    except Exception as ex:
        errors.append(f"{e['id']}: {ex}")

json.dump({"rows": rows, "errors": errors}, open(os.path.join(OUT, "sizes.json"), "w"), indent=1)
tot_webp = sum(r["webp_bytes"] for r in rows)
tot_b64 = sum(r["b64_bytes"] for r in rows)
tot_src = sum(r["src_bytes"] for r in rows)
print(f"converted {len(rows)}/{len(manifest)}; errors: {errors}")
print(f"source PNG total: {tot_src/1e6:.2f} MB")
print(f"WebP total:       {tot_webp/1e6:.2f} MB ({tot_webp} bytes)")
print(f"base64 total:     {tot_b64/1e6:.2f} MB ({tot_b64} bytes)")
from collections import defaultdict
byk = defaultdict(int)
for r in rows:
    byk[r["kind"]] += r["webp_bytes"]
for k, v in sorted(byk.items()):
    print(f"  {k}: {v/1e6:.2f} MB")
big = sorted(rows, key=lambda r: -r["webp_bytes"])[:6]
print("largest:", [(r["id"], r["webp_bytes"]//1024) for r in big])
