"""The two-overlap graph of nonconcurrent matched octads is a matching."""
import hashlib, json, sys
from pathlib import Path
from itertools import combinations, product
from collections import Counter

assert __debug__
D=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'2026-12-31-matched-octads-joint-population'
for f,h in [('verify.py','cd71e02d8147b3740d635a944cb5477b380a53356f9e82fd970af282e20a7369'),
            ('unique.json','4a3ddb01868d4f8da4b257963cabf06b5b63442144b01ac01eb7308b8f8f8c48'),
            ('outside.json','d74a98c945790a5cd1ba4c1242b57788b1ddc399620e029fa1918bed2c425e78')]:
    assert hashlib.sha256((D/f).read_bytes()).hexdigest()==h
sys.path.insert(0,str(D.resolve()))
import verify as v

x=v.population()
v.residual(v.external(x))
sig=sorted(v.orbit(3670))
P={(v.low(m),v.high(m)):a for m,a in zip(v.K,x) if a}
assert len(P)==68 and sum(P.values())==99
assert P[0,0]==2
assert all(P[0,b]==P[b,0]==1 and sum(h for (a,y),h in P.items() if y==b)==1
           for b in (36,72,144))
# A,B share positions 0 and 1; A,C share positions 2 and 5.
A=list(range(8))
A2=[2,5,0,3,4,1,6,7]
B=[0,1,8,9,10,11,12,13]
C=[2,5,14,15,16,17,18,19]
def allowed(row):
    return [s for s in sig if all(y is None or v.at(s,j)==y for j,y in enumerate(row))]

def charts():
    for same in [None,*product(B[2:],range(2,8))]:
        cc=C.copy()
        if same is not None:cc[same[1]]=same[0]
        h=[[None]*20 for i in range(20)]
        consistent=True
        for names in [A+B[2:],A2+cc[2:]]:
            for i,u in enumerate(names):
                for j,w in enumerate(names):
                    val=v.U[i][j]==1
                    if h[u][w] is not None and h[u][w]!=val:consistent=False
                    h[u][w]=val
        if not consistent:continue
        newC=[j for j in cc[2:] if j not in B]
        newB=[j for j in B[2:] if j not in cc]
        choices=[allowed([h[i][j] for j in A+B[2:]]) for i in newC]
        for proposal in product(*choices):
            w=[r[:] for r in h]
            for i,s in zip(newC,proposal):
                for j,k in enumerate(A+B[2:]):w[k][i]=w[i][k]=v.at(s,j)
            if all(allowed([w[i][j] for j in A2+cc[2:]]) for i in newB):
                yield same,w

# 0-based rows. Each indicated inequality occurs once.
prefix=[0,67,139,140,141,143,144,149,150,154,160,166,195,215,228,241,
        242,243,244,245,246,247,248,249,263,283,296,308]
def reject(H):
    assert all(t is not None for r in H for t in r)
    cells=[]
    for i,(a,b) in enumerate(P):
        aa=sum(v.at(a,k)<<t for t,k in enumerate(A2))
        for j,(d,e) in enumerate(P):
            if aa==d:
                m=v.join(a,b)|((e>>2)<<14)
                cells.append((i,j,m))
    assert len(cells)==302
    def flag(*pos):
        goal=sum(1<<p for p in pos)
        return [int(m&goal==goal) for _,_,m in cells]
    eq=[]
    for k in range(2):
        for j,n in enumerate(P.values()):
            eq.append(([int(c[k]==j) for c in cells],n))
    for i,j in product(range(8,14),range(14,20)):
        eq.append((flag(i,j),1 if H[i][j] else 8))
    assert len(eq)==172
    rows=eq+[([-x for x in r],-n) for r,n in eq]
    for i,j,k in combinations(range(20),3):
        if k<14 or not(8<=i<14 or 8<=j<14):continue
        if not(H[i][j] or H[j][k] or H[i][k]):
            f=flag(i,j,k)
            rows.extend([(f,4),([-x for x in f],-3)])
    for extra in ([403,425],[395,417]):
        if max(extra)>=len(rows):continue
        price=[rows[i] for i in prefix+extra]
        if sum(b for _,b in price)==-1 and min(map(sum,zip(*(r for r,b in price))))>=0:
            return tuple(extra)
    raise AssertionError('unpriced chart')

cases=list(charts())
assert len(cases)==2 and all(t is None for t,H in cases)
assert Counter(reject(H) for t,H in cases)=={(403,425):1,(395,417):1}
print('PASS: 36 one-intersection identifications fail; two disjoint charts, 302 cells each, deficits 1 and 1.')
