#!/usr/bin/env python3
"""R33 checker (Round4 deterministic: sorted(tokens) at every
output-affecting iteration, so stdout is hash-seed independent).

R33 checker for AI/SI Facts records (prep-time implementation).

Checks, per record:
- R33a schema: required fields, category enum, year int 1800-2100 (floor widened
  from 1900 for the 1843 Lovelace fact), ids unique FACT-\\d{3} (after renumbering),
  years non-decreasing in id order.
- R33b sources: source.url http(s); corroborating URL distinct; every
  numbers[].source_ref resolves; numbers have label+value.
- R33c numbers whitelist: every digit token in title/fact/why_interesting/caveats/
  story must appear among tokens of numbers labels+values, date, or year.
  banzai_line digit-free, 16-19 words.
- R33h diagram parity (prep form): if a record carries diagram_numbers, each must
  appear in the record's numbers values.

Usage: check_facts.py <facts.json> [--tmp-ids]
Exit 0 = clean; prints violations otherwise.
"""
import json, re, sys

TOKEN = re.compile(r'\d[\d,.]*')

def tokens(text):
    out = set()
    for m in TOKEN.findall(text or ''):
        t = m.strip(',.')
        if t:
            out.add(t)
    return out

def allowed_tokens(rec):
    allow = set()
    for n in rec.get('numbers', []):
        allow |= tokens(n.get('label', ''))
        allow |= tokens(str(n.get('value', '')))
    allow |= tokens(rec.get('date', ''))
    allow |= tokens(str(rec.get('year', '')))
    return allow

def check(records, tmp_ids=False):
    problems = []
    cats = {'firsts', 'people', 'records', 'maths-ai', 'surprises'}
    ids = set()
    prev_year = None
    for rec in records:
        rid = rec.get('id', '?')
        # R33a
        for f in ('id', 'year', 'date', 'category', 'title', 'fact', 'credit',
                  'why_interesting', 'banzai_line', 'story', 'numbers', 'source'):
            if f not in rec or rec[f] in ('', [], None):
                problems.append(f'{rid}: missing/empty field {f}')
        if not tmp_ids and not re.fullmatch(r'FACT-\d{3}', str(rid)):
            problems.append(f'{rid}: id not FACT-###')
        if rid in ids:
            problems.append(f'{rid}: duplicate id')
        ids.add(rid)
        if rec.get('category') not in cats:
            problems.append(f'{rid}: bad category {rec.get("category")}')
        y = rec.get('year')
        if not isinstance(y, int) or not (1800 <= y <= 2100):
            problems.append(f'{rid}: bad year {y}')
        elif prev_year is not None and y < prev_year and not tmp_ids:
            problems.append(f'{rid}: year {y} < previous {prev_year} (chronology)')
        if isinstance(y, int):
            prev_year = y
        story = rec.get('story', '')
        # Sentence count: terminal punctuation followed by space + capital/quote
        # (so "Jeopardy! clues" does not split). R33a staging note.
        nsent = len([s for s in re.split(r'(?<=[.!?])\s+(?=[A-Z\'"“])', story.strip()) if s])
        if not (2 <= nsent <= 4):
            problems.append(f'{rid}: story has {nsent} sentences (need 2-4)')
        # R33b
        src = rec.get('source', {})
        if not str(src.get('url', '')).startswith('http'):
            problems.append(f'{rid}: source.url missing/not http')
        corr = rec.get('corroborating_source')
        if corr and corr.get('url') == src.get('url'):
            problems.append(f'{rid}: corroborating url == source url')
        nadd = len(rec.get('additional_sources', []))
        for n in rec.get('numbers', []):
            if not n.get('label') or str(n.get('value', '')) == '':
                problems.append(f'{rid}: number missing label/value')
            ref = n.get('source_ref', '')
            ok = ref in ('source', 'corroborating_source') or (
                re.fullmatch(r'additional_sources\[\d+\]', ref or '') and
                int(ref[19:-1]) < nadd)
            if not ok:
                problems.append(f'{rid}: number source_ref unresolved: {ref}')
        # R33c
        allow = allowed_tokens(rec)
        for f in ('title', 'fact', 'why_interesting', 'caveats', 'story'):
            for t in sorted(tokens(rec.get(f, ''))):
                if t not in allow:
                    problems.append(f'{rid}: whitelist violation in {f}: token "{t}"')
        bl = rec.get('banzai_line', '')
        if any(c.isdigit() for c in bl):
            problems.append(f'{rid}: banzai_line has digits')
        wc = len(bl.split())
        if not (16 <= wc <= 19):
            problems.append(f'{rid}: banzai_line {wc} words (need 16-19)')
        # R33h prep form
        vals = set()
        for n in rec.get('numbers', []):
            vals |= tokens(str(n.get('value', '')))
        for dn in sorted(rec.get('diagram_numbers', [])):
            if dn not in vals:
                problems.append(f'{rid}: diagram number "{dn}" not in numbers values')
    return problems

if __name__ == '__main__':
    path = sys.argv[1]
    tmp = '--tmp-ids' in sys.argv
    records = json.load(open(path))
    probs = check(records, tmp_ids=tmp)
    if probs:
        print(f'{len(probs)} violation(s):')
        for p in probs:
            print(' -', p)
        sys.exit(1)
    print(f'CLEAN: {len(records)} records, 0 violations')
