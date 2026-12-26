"""Five archived switch leaves, station-native 123 and exact physical receipts.
Python standard library. Optionally pass the predecessor frame15.txt."""
from collections import Counter
from itertools import combinations, permutations
from hashlib import sha256
from math import comb
from pathlib import Path
import sys
assert __debug__
u=[tuple(2*(i==j) for i in range(6)) for j,n in [(5,4),(4,3),(3,2),(2,2),(1,2),(0,2)] for _ in range(n)]
I=[3,7,8,9,10,11,12,13,14]
F=[i for i in range(15) if i not in I]
if len(sys.argv)>1:
    p=Path(sys.argv[1])
    assert sha256(p.read_bytes()).hexdigest()=='fdc7c3b1e7dbd1d7e9928232ab1852a1f46644819323f3ad390bd5b466423c6e'
    assert list(map(int,p.read_text().splitlines()[221].split()))==[c for v in u for c in v]
# Verify the actual predecessor occupancy-permutation filter.
mask=[int(i in I) for i in range(15)]
for perm in permutations(range(6)):
    v=sorted((tuple(row[t] for t in perm),i) for i,row in enumerate(u))
    if [x for x,_ in v]==u:
        assert [mask[i] for _,i in v]>=mask
wt=lambda x,y:4*sum(a*b for a,b in zip(x,y))%7
def instance(k):
    # k=0..3: one distinguished radius-10 axis, delta=1 on the other three;
    # k=4: all four double axes are radius 10.
    d=tuple(int(j<4 and j!=k) for j in range(6))
    a=[];rr=[]
    for i in I:
        v=u[i]
        if i==3: a.append(u[4]);rr.append(12)
        elif k==4 or v[k]: a.append(tuple(-x%7 for x in v));rr.append(10)
        else: a.append(tuple((x+y)%7 for x,y in zip(v,d)));rr.append(8)
    return a,rr
def price(k):
    a,rr=instance(k); U=u+a
    assert all(wt(x,x)==2 for x in U)
    w=tuple(2 if i in F else 1 for i in range(24))
    r=[[0 if i==j else 19+wt(U[i],U[j]) for j in range(24)] for i in range(24)]
    for j,(i,s) in enumerate(zip(I,rr)):
        assert (s+2)%7==wt(u[i],a[j]);r[i][15+j]=r[15+j][i]=s
    corner=[]
    for t in range(512):
        J=F+[15+j if t>>j&1 else i for j,i in enumerate(I)]
        corner.append(sum(r[i][j]-19 for i,j in combinations(J,2)))
    assert corner[0]==min(corner)==26 and max(corner)<=51
    assert 4*sum(corner)+512*sum(rr)==220*512
    assert sum(r[i][j]-19 for i,j in combinations(range(24),2))==1
    assert sum(n*(n-1)//2 for n in Counter(U).values())==20
    # Required ordinary dot on every pair of short 016 differences.
    for h,j in combinations((h for h in range(9) if rr[h]==8),2):
        assert (r[15+h][15+j]+r[I[h]][I[j]]-r[15+h][I[j]]-r[I[h]][15+j])==-2
    # All non-duplicate moving roots were sorted in the predecessor; within
    # identical slots all this witness's replacements are literally identical.
    for h,j in combinations(range(9),2):
        if u[I[h]]==u[I[j]]: assert (rr[h],a[h])==(rr[j],a[j])
    assert all(sum(w[i]*U[i][j] for i in range(24))%7==0 for j in range(6))
    dp=[sum(w[j]*(37-r[i][j]) for j in range(24))-567 for i in range(24)]
    assert dp[3]==dp[15]==-13 and Counter(dp)=={-13:2,1:6,-6:16}
    assert all(dp[i]==1 for i in F)
    return tuple(tuple(x) for x in r)
def canonical(k):
    # Return the distance matrix with double axes ordered by radius.
    R=price(k)
    if k==4:return R
    groups=[(u[i].index(2),i,i+1,15+I.index(i),16+I.index(i)) for i in (7,9,11,13)]
    J=F+[3,15]+[j for _,*g in sorted(groups,key=lambda t:(t[0]==k,t[0])) for j in g]
    assert len(set(J))==24
    return tuple(tuple(R[i][j] for j in J) for i in J)
assert len(set(canonical(k) for k in range(5)))==2
def bal(n,s):
    q,t=divmod(s,n)
    return n*comb(q,2)+t*q
def bounds(z):
    return 14*comb(24,2)-sum(bal(n,s) for n,s in zip((4,20,20,51),(z,384-z,192-z,216+z)))
assert max(map(bounds,range(97)))==1
assert [u for u in range(97) if bounds(u)==1]==list(range(64,69))
for s in range(5):
    assert (4*16+s,20*16-s,20*6+8-s,51*6-26+s)==(64+s,320-s,128-s,280+s)
    for e in range(5):
        assert min(s,16-e)+min(26-s,9+e)-max(0,e-(4-s))-3<=10
for b in range(5,29):
    assert 12+bal(26,48+2*b)+bal(8,2*b)>56-b
print('PASS: five leaves, two physical distance tables; native nonstation signed-unit 123; injective 242 and two 345; b<=4.')

