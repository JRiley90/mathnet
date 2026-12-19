#!/usr/bin/env python3
"""v41 Tier-I bridge extractor: per-file licence verification, private/comment exclusion.
Names are FULLY QUALIFIED (namespace stack resolved, _root_ stripped) so client-derived
Mathlib doc anchors (module page + #fully.qualified.name) land exactly; bare short
names collide (115 duplicates / 258 entries, e.g. #multinomial does not exist —
Nat.multinomial / Finsupp.multinomial / List.multinomial do).
URLs are NOT stored; client derives docs/source from module/file/name/line (BF-5)."""
import json,re,gzip,hashlib,pathlib,collections
ROOT=pathlib.Path.home()/"workspace/commercial/mathnet"
ML=ROOT/"lean-test/leantest/.lake/packages/mathlib"
REV="fc4f59e577feb1a4956671bc04ac18aaaf8cd842"
MODULES=["Mathlib/Data/Nat","Mathlib/NumberTheory","Mathlib/Algebra/Group/Basic.lean"]
decl=re.compile(r'^(?:@\[[^\]]*\]\s*)?(protected\s+|noncomputable\s+)*(theorem|lemma|def|instance|structure|class|abbrev)\s+([A-Za-z_][\w\.\']*)')
priv=re.compile(r'^(?:@\[[^\]]*\]\s*)?(?:protected\s+|noncomputable\s+)*private\s+(?:theorem|lemma|def|instance|structure|class|abbrev)\s',re.M)
ns_open=re.compile(r'^(namespace|section)(?:\s+([A-Za-z_][\w\.\']*))?\s*$')
ns_end=re.compile(r'^end(?:\s+([A-Za-z_][\w\.\']*))?\s*$')
def qualified_entries(clean):
    """Yield (kind, fully-qualified name, line) resolving the namespace stack.
    Sections do not contribute to names; `end Foo.Bar` may close several
    stacked namespaces; `_root_.x` is absolute."""
    stack=[]  # (kind, name-or-None)
    lines=clean.split("\n")
    for lineno,line in enumerate(lines,1):
        m=ns_open.match(line)
        if m:
            stack.append((m.group(1),m.group(2))); continue
        m=ns_end.match(line)
        if m:
            target=m.group(1)
            if target is None:
                if stack: stack.pop()
            else:
                popped=[]
                while stack:
                    kind,name=stack.pop()
                    if name: popped.append(name)
                    if name==target or ".".join(reversed(popped))==target: break
            continue
        m=decl.match(line)
        if m:
            name=m.group(3)
            if name.startswith("_root_."):
                fq=name[len("_root_."):]
            else:
                ns=".".join(n for k,n in stack if k=="namespace" and n)
                fq=(ns+"."+name) if ns else name
            # Preserve prior line semantics: a single immediately-preceding
            # attribute block (possibly multi-line, comments stripped to
            # blank) and/or protected/noncomputable line is the decl start.
            start=lineno; j=lineno-2; attr_used=False; prot_used=False
            while j>=0:
                prev=lines[j].strip()
                if not prev:
                    j-=1; continue
                if not prot_used and prev in ("protected","noncomputable"):
                    prot_used=True; start=j+1; j-=1; continue
                if not attr_used and re.fullmatch(r"@\[[^\]]*\](\s+(protected|noncomputable))?",prev):
                    attr_used=True; start=j+1; j-=1; continue
                if not attr_used and prev.endswith("]") and j>=1 and lines[j-1].lstrip().startswith("@[") and lines[j-1].count("[")>lines[j-1].count("]"):
                    attr_used=True; start=j; j-=2; continue
                break
            yield m.group(2),fq,start
def strip_comments(txt):
    out=[];i=0;depth=0
    while i<len(txt):
        if depth==0 and txt.startswith('--',i):
            j=txt.find('\n',i); j=len(txt) if j<0 else j
            out.append(' '*(j-i)); i=j; continue
        if txt.startswith('/-',i): depth+=1; out.append('  '); i+=2; continue
        if depth and txt.startswith('-/',i): depth-=1; out.append('  '); i+=2; continue
        c=txt[i]; out.append(c if depth==0 or c=='\n' else ' '); i+=1
    return ''.join(out)
entries=[];included=[];skipped=[];npriv=0
for m in MODULES:
    p=ML/m; fs=[p] if p.is_file() else sorted(p.rglob("*.lean"))
    for f in fs:
        if len(entries)>=5000: break
        txt=f.read_text(errors="ignore"); rel=str(f.relative_to(ML))
        head=txt[:3000]
        # Per-file verification: copyright line + Apache release line in header block
        cm=re.search(r'Copyright[^\n]*(?:\n(?!\s*(?:Released|Authors?:|-/))[^\n]*)*',head)
        if not cm or "Released under Apache 2.0 license as described in the file LICENSE." not in head:
            skipped.append(rel); continue
        copyright_header=" ".join(cm.group(0).split())
        am=re.search(r'Authors?:\s*(.*?)\n-/',head,re.S)
        authors=" ".join(am.group(1).split()) if am else "Mathlib contributors"
        mod=rel[:-5].replace("/",".")
        clean=strip_comments(txt)
        npriv+=len(priv.findall(clean))
        before=len(entries)
        for kind,fq,lineno in qualified_entries(clean):
            if len(entries)>=5000: break
            entries.append({"name":fq,"kind":kind,"module":mod,"file":rel,
              "line":lineno,"license_spdx":"Apache-2.0",
              "copyright_header":copyright_header,"authors_header":authors,"tier":"I","audited":False})
        if len(entries)>before: included.append(rel)
assert len(entries)==5000, len(entries)
asset={"tier":"I","label":"Indexed from Mathlib (commit fc4f59e) \u00b7 Not audited by MATHNET",
 "mathlib_rev":REV,"count":5000,"excluded_from_established_counts":True,"audited":False,"entries":entries}
raw=json.dumps(asset,separators=(",",":")).encode()
gz=gzip.compress(raw,9,mtime=0)
A=ROOT/"model/assets"
(A/"mathlib-bridge-v41.json").write_bytes(raw)
(A/"mathlib-bridge-v41.json.gz").write_bytes(gz)
lic=(ML/"LICENSE").read_bytes()
manifest={"asset":"assets/mathlib-bridge-v41.json","gzip_asset":"assets/mathlib-bridge-v41.json.gz",
 "tier":"I","label":asset["label"],"mathlib_rev":REV,"count":5000,"raw_bytes":len(raw),
 "gzip_bytes":len(gz),"sha256":hashlib.sha256(raw).hexdigest(),
 "gzip_sha256":hashlib.sha256(gz).hexdigest(),"license_allowlist":["Apache-2.0"],
 "excluded_from_established_counts":True,"audited":False,"key":"name+module+line",
 "name_semantics":"fully-qualified Lean declaration name (namespace stack resolved, _root_ stripped); doc anchor is module page + #name",
 "url_derivation":"client-side from module/file/name/line; no stored URLs",
 "modules_scanned":MODULES,"files_included":included,"files_included_count":len(included),
 "files_skipped_no_apache_header":skipped,"private_declarations_excluded":npriv,
 "per_file_licence_verified":len(included),
 "kinds":dict(collections.Counter(e["kind"] for e in entries)),
 "mathlib_license_sha256":hashlib.sha256(lic).hexdigest()}
(A/"mathlib-bridge-v41.manifest.json").write_text(json.dumps(manifest,indent=1)+"\n")
notices=f"""Third-Party Notices \u2014 MATHNET v41
MATHNET original exposition (c) J. Riley. Outbound: Apache-2.0 tooling + CC-BY-4.0 original metadata/index.
Tier I Mathlib Index: metadata only (fully-qualified name/kind/module/file/line/copyright+authors headers; docs/source URLs derived client-side), no proof bodies or documentation prose. SPDX allowlist for Tier I: Apache-2.0 only; every other licence is forbidden in the Tier I asset (gate R53, fail-closed). Every included file's header was verified at extraction: a Copyright line plus "Released under Apache 2.0 license as described in the file LICENSE."; files without that header are excluded and listed in the manifest.
Modification notice (Apache-2.0 \u00a74(b)): MATHNET modified Mathlib material as follows \u2014 declaration metadata was extracted, selected (5,000-entry slice), re-serialised as JSON/gzip and indexed for search; no proof bodies were altered or reproduced. Original copyright and authors headers are retained per entry.
Mathlib4 (commit {REV}) and Lean 4: Apache License 2.0. Mathlib LICENSE SHA-256: {manifest['mathlib_license_sha256']}. Indexed declaration metadata credited to Mathlib contributors (copyright/authors header per entry); not audited by MATHNET; no endorsement implied; excluded from MATHNET Established counts.
Referenced/linked only, no adapted prose: Wikipedia CC-BY-SA-4.0; ProofWiki CC-BY-SA-3.0; OpenStax/LibreTexts CC-BY-NC-SA-4.0; Perseus Digital Library CC-BY-SA-3.0-US (1 source). Euclid/Heath: public domain text/translation; the Joyce edition caveat applies \u2014 Joyce ed. check required before any adapted prose. Per-source licence audit: 167 sources classified, NC/SA/UNKNOWN flagged; no adapted NC/SA/UNKNOWN prose.
--- Full Apache License 2.0 (Mathlib LICENSE, verbatim) ---
"""
(A/"third-party-notices-v41.txt").write_text(notices+lic.decode())
print(json.dumps({k:manifest[k] for k in ("count","raw_bytes","gzip_bytes","sha256","files_included_count","files_skipped_no_apache_header","private_declarations_excluded","kinds")},indent=1))
