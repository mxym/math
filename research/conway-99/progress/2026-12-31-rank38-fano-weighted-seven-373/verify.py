"""Weighted seven-site bound. Uses the published seven-light-sixteen checker."""
from pathlib import Path
from itertools import combinations
from subprocess import run, PIPE
from tempfile import TemporaryDirectory
from hashlib import sha256
from math import comb
import sys

if not __debug__:
    raise RuntimeError('keep assertions enabled')
src=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parent.parent/'2026-12-31-fano-seven-light-sixteen'
signatures="""
80f9edaaee4ecb487d72bbdbde6ac9b2817fa3fa5b537797dd75baf6ab4885d2  sparse.py
6c49fb18e2ab7e65bec0abb3046e8a29b0b85a6889298adfa8b4341a3ff2d7b5  matchlight.py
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
        if b>16 or 2*b<=28+h:continue
        four={pair for pair,x in zip(combinations(range(7),2),word) if x=='4'}
        assert len(four)==h
        if any(all(e in four for e in combinations(t,2)) for t in combinations(range(7),3)):continue
        pack.append(row)
    assert len(pack)==165
    for name in ('bags','key','signs','blind','quick','joint'):
        run(['c++','-std=c++17','-O3',src/(name+'.cpp'),'-o',d/name],check=True)
    masks=exe([d/'bags','200000000'], ('\n'.join(pack)+'\n').encode())
    assert len(masks.splitlines())==157
    (d/'columns').write_bytes(masks)
    matchings=exe([sys.executable,'-IB',src/'matchlight.py',d/'columns'])
    assert len(matchings.splitlines())==18999
    encoded=[]
    for line in matchings.splitlines():
        v=[a for b in map(int,line.split()) for a in divmod(b,256)]
        assert len(v)==14
        sets=[sum((b>>i&1)<<t for t,b in enumerate(v)) for i in range(7)]
        encoded.append(' '.join(map(str,[0,0,0]+[j^1 for j in range(14)]+sets)))
    data=('\n'.join(encoded)+'\n').encode()
    for name,params,size in [('key',[],1433),('signs',[],3023),('blind',['200000','5000'],229),
                             ('quick',['170'],226),('joint',['60000','500','5000'],0)]:
        data=exe([d/name,*params],data)
        assert len(data.splitlines())==size,name
    print('PASS: seven selected at a station require 2b_x <= 28 + h_x')

with TemporaryDirectory() as tmp:
    census(Path(tmp))

def pass_counts(n,t):
    for f in range(48):
        p=comb(f,2)
        tau=sum(i//8 for i in range(f))
        lo=max(0,p-(2399*t+18600*f+30223*n-1460913)//292)
        hi=min(p,t//2,t-tau,(42*f+t-2*p)//4,
               (65745*t-12296*f*f+352251*f)//40302)
        for h in range(lo,hi+1):
            for a in range(max(0,f*(f-43)+2*h,p-h-16*f),min(t-2*h,p-h)+1):
                b=p-a-h
                s=2*(a-f*(f-43)-2*h)
                if 0<s<12:continue
                if 24*(b-14*f-h)>s:continue
                r=2*f*(36-f)+18*a+36*h
                if r<0 or (not s and r%49):continue
                yield (f,h,a,b,s,r)

expected=[373,360,349,337,326,314,302,291,278,268,255,244,233,221,210,198,
          188,176,165,155,143,134,123,112,103,92,81,72,61,53,48,42,36,32,
          27,22,19,16,12,9,7,5,3,2,0]
for n,t in enumerate(expected):
    assert next(pass_counts(n,t),None)
    assert not t or next(pass_counts(n,t-1),None) is None
assert {v[0] for v in pass_counts(0,373)}=={45}
assert [min(t+k*n for n,t in enumerate(expected)) for k in range(7,14)]==[256,285,313,341,363,372,373]
assert 7*45>=256 and 8*45>=285 and 9*45>=373
print('First T:',expected)
print('PASS: T>=373 if no 018, and T=373 there requires F=45.')
