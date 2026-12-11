#!/usr/bin/env python3
"""Check fixed exact catalogue identity and finite ledgers, not exhaustions."""
import base64
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import re
import zlib

ROOT=Path(__file__).resolve().parent

def js_data(name,pattern):
    text=(ROOT/name).read_text()
    return zlib.decompress(base64.b64decode(re.search(pattern,text)[1],validate=True),-15)

def load(name):
    return json.loads((ROOT/name).read_text())

b=js_data('k8-prelude.js',r"inflateRawSync\(Buffer\.from\('([^']+)'")
assert sha256(b).hexdigest()=='07437663dfc421d915982716164cdfaa407c5de02c6dc319fe6fd539b269c534'
assert js_data('k9-prelude.js',r"inflateRawSync\(Buffer\.from\('([^']+)'")==b
A=[tuple(map(int,s.split())) for s in b.decode('ascii').splitlines() if len(s.split())==21]
assert len(A)==738
p=sha256(''.join(' '.join(map(str,row))+'\n' for row in A).encode()).hexdigest()
assert p=='165bd60d03fddf3db548d28e0fc79a373cfcd5bbbc0f7f6c9755e7485e279c5c'
W=[max(abs(sum(1-2*((x&f).bit_count()%2) for x in row)) for f in range(1,512)) for row in A]
assert Counter(W)==Counter({15:3,13:40,11:679,9:16})
assert [i for i,w in enumerate(W) if w>11]==list(range(43))
k9=load('k9-coverage.json')
assert [r[0] for r in k9['sources']]==list(range(738))
assert [i for i,k in k9['sources'] if k=='odd-Walsh analytic gate']==list(range(43))
assert [i for i,k in k9['sources'] if k=='computed empty U9']==[720,721]
assert set(k for i,k in k9['sources'])<=set(['odd-Walsh analytic gate','computed empty U9','exact four-bank K9 replay'])

def nativecheck(rows, ids):
    assert [r[0] for r in rows]==ids
    assert all(len(r)==9 and all(isinstance(x,int) and x>=0 for x in r) and r[6]==0 for r in rows)
    for r in rows:
        if r[0] in (720,721):
            assert r[1:]==[0]*8
nativecheck(load('k9-fresh-ten-ordinary.json'),[43,44,45,46,47,48,49,185,718,719])
if (ROOT/'k9-uniform-terminal-43-737.json').is_file():
    nativecheck(load('k9-uniform-terminal-43-737.json'),list(range(43,738)))

p=js_data('t20-k8-k9.js', r"const DATA='([^']+)'")
assert len(p)==50098 and sha256(p).hexdigest()=='6cfc0780a3611eeb9268e2256848f1a43307eb12af80d88f3843bc4871cdd351'
assert js_data('t20-k10.js',r"const DATA='([^']+)'")==p
A=load('t20-k8-k9-475.json')
B=load('t20-k10-475.json')
C=load('t20-archival-75.json')
D=load('t20-400.json')
assert len(A)==len(B)==475 and sorted(C+D)==A
assert [r[0] for r in A]==[r[0] for r in B]==list(range(475))
assert [r[0] for r in C]==list(range(50))+list(range(250,275))
assert all(r[4]==r[8]==0 for r in A)
assert all(r[4]==0 for r in B)
assert sum(r[3] for r in B)==124
print('K9 source partition: 738; T20: 475 K8/K9 and 475 isolated K10, all zero legal.')
