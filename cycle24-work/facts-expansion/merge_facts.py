#!/usr/bin/env python3
"""Merge facts40-with-stories + reserves + newfacts into expanded ai-facts.json.

Sorts chronologically (year, then title), renumbers FACT-001.. sequentially,
emits old->new ID mapping for the original 40, recomputes the derived strip,
and runs the R33 checker. Run from facts-expansion/.
"""
import json, sys
sys.path.insert(0, '.')
from check_facts import check

def load(p):
    try:
        return json.load(open(p))
    except FileNotFoundError:
        print(f'MISSING {p}')
        return []

orig = load('facts40-with-stories.json')
reserves = load('reserves.json')
new = load('newfacts.json')
print(f'orig={len(orig)} reserves={len(reserves)} new={len(new)}')

merged = orig + reserves + new
merged.sort(key=lambda r: (r['year'], r['title'].lower()))

mapping = {}
for i, rec in enumerate(merged, 1):
    new_id = f'FACT-{i:03d}'
    if rec['id'].startswith('FACT-'):
        mapping[rec['id']] = new_id
    rec['id'] = new_id

probs = check(merged)
if probs:
    print(f'{len(probs)} violation(s):')
    for p in probs:
        print(' -', p)
    sys.exit(1)

# Derived strip
from collections import Counter
cats = Counter(r['category'] for r in merged)
credits = set()
for r in merged:
    credits.update(r['credit'])
latest = max(merged, key=lambda r: (r['year'], r['id']))
strip = {
    'total': len(merged),
    'span': f"{min(r['year'] for r in merged)}–{max(r['year'] for r in merged)}",
    'by_category': {c: cats.get(c, 0) for c in
                    ('firsts', 'people', 'records', 'maths-ai', 'surprises')},
    'people_credited': len(credits),
    'latest': f"{latest['year']} — {latest['title']} ({latest['id']})",
}
print(json.dumps(strip, indent=1, ensure_ascii=False))
print('ID mapping (original 40):')
for k in sorted(mapping):
    if mapping[k] != k:
        print(f'  {k} -> {mapping[k]}')

json.dump(merged, open('../ai-facts.json', 'w'), indent=1, ensure_ascii=False)
json.dump({'strip': strip, 'id_mapping': mapping},
          open('merge-meta.json', 'w'), indent=1, ensure_ascii=False)
print(f'WROTE ../ai-facts.json ({len(merged)} records) + merge-meta.json')
