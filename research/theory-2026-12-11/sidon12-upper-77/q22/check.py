#!/usr/bin/env python3
"""Check the pinned C22 atlas and the disjoint terminal index; this does not replay searches."""
from collections import Counter
from hashlib import sha1, sha256
from itertools import combinations
from pathlib import Path
import base64
import json
import re
import sys
import zipfile
import zlib

HERE = Path(__file__).resolve().parent
RAW = '07437663dfc421d915982716164cdfaa407c5de02c6dc319fe6fd539b269c534'
C22 = '8fbc5aa3e3ed4f8209bd0a25c1ef41516c45e0bc5800709fa7caf6bcd4539ce6'
BLOB = 'ca20bb5717a3a397b810db43ea18dd3e42ff201f'
NATIVE = ('q22-ordinary.js', 'q22-ordinary-avx.js', 'q22-a17.js')
A18 = [0, 1, 2]
A17 = list(range(3, 44))
OTHER = list(range(44, 127))

def need(b, info):
    if not b:
        raise ValueError(info)

def embedded(path):
    t = path.read_bytes()
    match = re.search(rb"inflateRawSync\(Buffer\.from\('([^']+)'", t)
    need(match is not None, path)
    return zlib.decompress(base64.b64decode(match[1], validate=True), -15)

def d9_from_path(path):
    if path.suffix != '.zip':
        return path.read_bytes()
    z = path.read_bytes()
    need(sha1(('blob %d\0' % len(z)).encode() + z).hexdigest() == BLOB, 'archive Git blob')
    with zipfile.ZipFile(path) as f:
        n = [p for p in f.namelist() if Path(p).name == 'd9.txt']
        need(len(n) == 1, 'archive d9.txt membership')
        return f.read(n[0])

def atlas(d9):
    need(sha256(d9).hexdigest() == RAW, 'd9.txt digest')
    src = [tuple(map(int, s.split())) for s in d9.decode('ascii').splitlines() if s.strip()]
    need(len(src) == 2555, 'd9.txt row count')
    a = [sorted(s) for s in src if len(s) == 22]
    need(len(a) == 127 and sha256(json.dumps(a, separators=(',', ':')).encode()).hexdigest() == C22,
         'filtered C22 serialization')
    widths = []
    for i, s in enumerate(a):
        need(len(set(s)) == 22 and all(0 <= v < 512 for v in s), ('points', i))
        need(len({x ^ y for x, y in combinations(s, 2)}) == 231, ('not Sidon', i))
        span = {0}
        for x in s:
            d = x ^ s[0]
            span |= {v ^ d for v in span}
        need(len(span) == 512, ('not full affine rank', i))
        w = max(abs(sum(1 - 2 * ((a & x).bit_count() % 2) for x in s)) for a in range(1, 512))
        widths.append((22+w)//2)
    need(widths == [18]*3+[17]*41+[16]*83, 'source partition')
    print('C22 atlas:', len(a), sorted(Counter(widths).items()), C22)
    return a

def native(row, mode):
    i, N, start, end, md = row['begin']
    d = row['done']
    need(start == 0 and N == end == d[0] and N > 0 and md == mode, ('native interval', i))
    need(len(d) == 8 and not d[5] and all(type(x) is int and x >= 0 for x in d), ('native terminal', i))
    if 'generatedShapes' in row:
        need(row['generatedShapes'] >= N, ('native shape count', i))
    if 'framedAutomorphisms' in row:
        need(row['framedAutomorphisms'] > 0, ('native automorphisms', i))
    return i

def index():
    v = json.loads((HERE/'terminal-index.json').read_text())
    need(v['atlasSHA256'] == C22, 'index atlas')
    for file, h in v['sourceSHA256'].items():
        need(sha256((HERE/file).read_bytes()).hexdigest() == h, ('source digest', file))
    need(v['a18']['sources'] == A18 and v['a18']['owners'] == [21258,33355,3166]
         and v['a18']['fullCompletions'] == [0,0,0], 'A18 receipts')
    for group, ids, mode in [('a17', A17, 3), ('ordinary', OTHER, 5)]:
        rows = v[group]
        need([native(r,mode) for r in rows] == ids, ('disjoint coverage', group))
        need(all(r['source'] in v['sourceSHA256'] for r in rows), ('code identity', group))
    print('Terminal coverage: 3 A18 + 41 A17 + 83 ordinary = 127; no legal completions.')

def main():
    a = [embedded(HERE/path) for path in NATIVE]
    need(all(b == a[0] for b in a), 'embedded atlas mismatch')
    if len(sys.argv)>1:
        need(d9_from_path(Path(sys.argv[1])) == a[0], 'external archive and embedded atlas differ')
    atlas(a[0])
    index()

if __name__ == '__main__':
    if '--atlas-only' in sys.argv:
        sys.argv.remove('--atlas-only')
        a = [embedded(HERE/path) for path in NATIVE]
        need(all(b == a[0] for b in a), 'embedded atlas mismatch')
        if len(sys.argv)>1:
            need(d9_from_path(Path(sys.argv[1])) == a[0], 'external archive and embedded atlas differ')
        atlas(a[0])
    else:
        main()
