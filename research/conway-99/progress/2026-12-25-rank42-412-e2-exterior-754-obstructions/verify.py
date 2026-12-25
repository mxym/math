"""Replay board obstructions and opposite-edge counts. Python 3.10+, no dependencies."""
import hashlib,sys
from pathlib import Path
from collections import Counter
from itertools import combinations
src=Path(__file__).resolve().parent
inp=Path(sys.argv[1])
def load(n,h):
    b=(inp/n).read_bytes()
    assert hashlib.sha256(b).hexdigest()==h,(n,'input differs from pinned enumeration')
    return [list(map(int,s.split()))for s in b.splitlines()]
raw=load('block22.in','e1cf53c4c5aee4070642ecb77ebad759d277c51661a007b22410c0550baa7482')
assert raw[0]==[147]
part={i:a for i,*a in raw[1:]}
boards=load('boards.txt','e306f4096ca9bbc8aedca7fc68054c6162c98079baf6b24862884d3c3faa8801')
assert len(boards)==5196
def matrix(i):
    k,*d=boards[i];a=part[k];C=[[0]*23 for _ in range(23)]
    for j in [0,2,11,13]:C[j][j+1]=C[j+1][j]=1
    for r in range(11):
        for c in range(11):
            b=((a[c]>>r) if r<4 else (a[11+r-4]>>c) if c<4 else (d[r-4]>>(c-4)))&1
            C[r][c+11]=C[c+11][r]=b
    return C
from itertools import product
import json
def rema(C):
    return [[2+12*(i==j)-C[i][j]-sum(C[i][h]*C[h][j]for h in range(22))for j in range(22)]for i in range(22)]
def vals(C,G,o,mask):
    shore=range(o,o+11)
    S=[i for i in shore if mask>>(i-o)&1]
    one=[];two=[]
    for i in shore:
        ni=G[i][i]-sum(G[i][j]for j in shore if i!=j)
        assert ni>=0
        one.extend([int(i in S)]*ni)
    for i,j in combinations(shore,2):
        two.extend([int(i in S)+int(j in S)]*G[i][j])
    assert len(one)==50 and len(two)==26
    return S,[sorted(one),sorted(two)]
killed=set();out=Counter()
for row in (src/'moment.txt').read_text().splitlines():
    i,gap,U,V,sg,cur,bound=map(int,row.split());assert 0<=i<5196 and i not in killed and 0<U<2048 and 0<V<2048
    C=matrix(i);G=rema(C);P,aa=vals(C,G,0,U);Q,bb=vals(C,G,11,V)
    assert cur==sum(G[p][q]for p in P for q in Q) and sg in [-1,1]
    assert bound==sum(x*y for a,b in zip(aa,bb)for x,y in zip(a,b if sg==1 else reversed(b)))
    assert sg*(cur-bound)==gap>0;out[gap]+=1;killed.add(i)
assert out==Counter({1:630,2:105,3:9}) and len(killed)==744
plain=0
for key,cert in json.loads((src/'covers.json').read_text()).items():
    i=int(key);assert i not in killed;C=matrix(i);G=rema(C)
    price={(p,q):v for p,q,v in cert['pairs']}
    tri={(p,q,r):v for p,q,r,v in cert['triples']};assert all(v>=0 for v in tri.values())
    assert all(0<=p<q<22 for p,q in price) and all(0<=p<q<r<22 for p,q,r in tri)
    slope=cert['double'];rhs=sum(G[p][q]*v for (p,q),v in price.items())+sum(tri.values())+26*slope
    assert rhs<0
    relax=True
    for k in (1,2):
        for P,Q in product(combinations(range(11),k),combinations(range(11,22),k)):
            F=P+Q
            if any(G[p][q]==0 for p,q in combinations(F,2)):continue
            wt=sum(price.get(pair,0)for pair in combinations(F,2))+sum(tri.get(t,0)for t in combinations(F,3))+(slope if k==2 else 0)
            assert wt>=0,(i,F)
    plain+=relax;killed.add(i)
assert len(killed)==754
# Pinned IDs from the published 73 independent native-vector certificates, for overlap accounting only.
old=set(map(int,(src/'previous-ids.txt').read_text().split()))
assert len(old)==73 and len(old&killed)==68 and len(old|killed)==759
print('PASS outside board obstructions:',len(killed),out,'weighted covers:',10,'on pair-positive relaxation:',plain,'overlap:',len(old&killed),'all excluded:',len(old|killed),'remaining:',5196-len(old|killed))
