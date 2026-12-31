"""At most fourteen two-contacts at a seven-site pencil. Uses the published seven-light-sixteen checker."""
from pathlib import Path
from itertools import combinations
from subprocess import run, PIPE
from tempfile import TemporaryDirectory
from hashlib import sha256
from math import comb
import sys,json

if not __debug__:
    raise RuntimeError('keep assertions enabled')
src=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parent.parent/'2026-12-31-fano-seven-light-sixteen'
signatures="""
80f9edaaee4ecb487d72bbdbde6ac9b2817fa3fa5b537797dd75baf6ab4885d2  sparse.py
4bb8fe6bf13f05d51023b4347e2730b74687f3e249589edc0f82f8089c00e897  key.cpp
b0dfadcb17df3e01cf94b9eac88bc945ed9ef158aa0a958e167eda7a476d3861  bags.cpp
2be7f0d2f166e03e6d1da98ce41119fc08ecda18f700c2e0e1ef8e538e553e81  signs.cpp
68e5df1820792bd809c94ebeaa67c84679c4ae0dbf80479c57425d220d00841d  blind.cpp
a8a73abf8355ac770c0a4bd5c3a0285efbede38f3d60a778b508bcc0434ef956  quick.cpp
faf76a2215711a1ea1181b404febfe7a293c0571dd5163ff5b2e4bf01a91c301  joint.cpp
"""
for row in signatures.strip().splitlines():
    digest,name=row.split()
    assert sha256((src/name).read_bytes()).hexdigest()==digest,name

def exe(cmd,data=None):
    r=run(cmd,input=data,stdout=PIPE,stderr=PIPE,check=True)
    if r.stderr:print(r.stderr.decode().strip(),flush=True)
    return r.stdout

def census(d):
    # Start with product-two count 15 or greater; use the known cap 16.
    rows=d/'rows'
    exe([sys.executable,'-IB',src/'sparse.py','7','15',rows])
    pack=[]
    for row in rows.read_text().splitlines():
        n,b,h,word=row.split()
        b,h=int(b),int(h)
        if b>16 or 2*b>28+h:continue
        four={pair for pair,x in zip(combinations(range(7),2),word) if x=='4'}
        assert len(four)==h
        H=[{j for j in range(7) if i!=j and tuple(sorted([i,j])) in four} for i in range(7)]
        if any((i in H[j] and H[i]&H[j]) or len(H[i]&H[j])>2 for i,j in combinations(range(7),2)):continue
        pack.append(row)
    assert len(pack)==363
    for name in ('bags','match','key','signs','blind','quick','joint'):
        file=src/(name+'.cpp') if name!='match' else Path(__file__).with_name('match.cpp')
        if name in ('blind','quick','joint'):
            s=file.read_text()
            original='for(int l=0;l<(x==2?2:1);l++)'
            assert s.count(original)==1
            file=d/(name+'.cpp')
            file.write_text(s.replace(original,'for(int l=(x==2);l<(x==2?2:1);l++)'))
        run(['c++','-std=c++17','-O3',file,'-o',d/name],check=True)
    masks=exe([d/'bags','200000000'], ('\n'.join(pack)+'\n').encode())
    assert len(masks.splitlines())==1978
    matchings=exe([d/'match'],masks)
    assert len(matchings.splitlines())==185143
    encoded=[]
    for line in matchings.splitlines():
        v=[a for b in map(int,line.split()) for a in divmod(b,256)]
        assert len(v)==14
        sets=[sum((b>>i&1)<<t for t,b in enumerate(v)) for i in range(7)]
        encoded.append(' '.join(map(str,[0,0,0]+[j^1 for j in range(14)]+sets)))
    keys=exe([d/'key'], ('\n'.join(encoded)+'\n').encode())
    assert len(keys.splitlines())==29390
    signed=exe([d/'signs'],keys)
    by={15:[],16:[]}
    for line in signed.splitlines(keepends=True):
        v=json.loads(line)[-2]
        b=sum((x&y).bit_count()==1 for x,y in combinations(v,2))
        by[b].append(line)
    for b,n,k,l in ((16,9330,2489,293),(15,83711,21871,444)):
        assert len(by[b])==n
        a=exe([d/'quick','20'],b''.join(by[b]))
        assert len(a.splitlines())==k
        a=exe([d/'blind','200000','5000'],a)
        assert len(a.splitlines())==l
        a=exe([d/'joint','60000','500','5000'],a)
        assert not a
        print('PASS',b,n,k,l,0,flush=True)
with TemporaryDirectory() as tmp:
    census(Path(tmp))
