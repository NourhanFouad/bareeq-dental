import os, re, sys
from urllib.parse import urlparse, unquote
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
href = re.compile(r'(?:href|src)="([^"]+)"')
missing = []
pages = []
for dp, dn, fn in os.walk(ROOT):
    if '_build' in dp: continue
    for f in fn:
        if f.endswith('.html'): pages.append(os.path.join(dp, f))
for p in pages:
    s = open(p, encoding='utf-8').read()
    for raw in href.findall(s):
        if raw.startswith(('http://','https://','mailto:','tel:','data:','#')): continue
        target = unquote(raw.split('#')[0].split('?')[0])
        if not target: continue
        base = os.path.dirname(p)
        full = os.path.normpath(os.path.join(base, target))
        if target.endswith('/'):
            ok = os.path.isfile(os.path.join(full, 'index.html'))
        else:
            ok = os.path.isfile(full) or os.path.isfile(os.path.join(full, 'index.html'))
        if not ok:
            missing.append((os.path.relpath(p, ROOT), raw))
print("pages:", len(pages))
print("broken:", len(missing))
for m in missing[:40]: print("  ", m)
