from fractions import Fraction as F
from itertools import combinations
from math import comb

def dot(a,b): return 14*sum(x*y for x,y in zip(a,b))+2*sum(a)*sum(b)
for k in range(1,45):
    v=[(-1)**i for i in range(k)]
    assert dot(v,v)==14*k+2*(k%2)
    assert (k%2 and dot(v,v)==128)==(k==9)
trees=[]
for p in range(1,99):
    for q in range(p,99):
        a,b=q,p-1; n=a+b
        residue=32-(64*a+36*b-F((8*a-6*b)**2,n+7))/14
        assert residue==F(14*(16-(p-1)*(q-1)),p+q+6)
        if residue>=0 and n<=16*p: trees.append((p,q,n))
assert max(n for p,q,n in trees)==18
assert max(n for p,q,n in trees if n<=8*p)==16
assert {F(2*q)-F(2*(p+q-1)*(q+3),p+q+6) for p,q in ((2,17),(3,9))}=={F(26,5),F(10,3)}
eye=[[int(i==j) for i in range(9)] for j in range(9)]
for k,norm in [(0,72),(1,56),(2,44),(3,36),(4,32)]:
    seen=set()
    for S in combinations(range(9),k):
        v=tuple(F(1,2)-int(i in S) for i in range(9))
        assert dot(v,v)==norm
        prods=[dot(v,x) for x in eye]
        assert tuple(i for i,t in enumerate(prods) if t==2-2*k)==S
        assert 9-2*k not in prods
        seen.add(v)
    assert len(seen)==comb(9,k)
allowed=set()
for h in range(0,10,2):
    for a in range(h+1):
        v=[1]*a+[-1]*(h-a)+[0]*(9-h); s=sum(v)//2
        lev={k:{s-sum(v[i] for i in S) for S in combinations(range(9),k)} for k in (3,4)}
        if any(abs(z)>2 for l in lev.values() for z in l):continue
        if h!=4: assert all(abs(z)<=1 for z in lev[4])
        allowed.add((h,a))
assert allowed=={(h,a) for h in (0,2,4) for a in range(h+1)}|{(8,0),(8,8)}
print("PASS: every tree/exact projection; path lengths; 256 half-sum fields; 9-station signed populations.")

H=472; D=375
assert D+max((j*D-H+comb(j+1,2)-1)//comb(j+1,2) for j in range(1,5))==484
for k in range(19):
 for j in range(1,5): assert comb(k,2)>=j*k-comb(j+1,2)
assert 2*32+2*(-24)==16 and 8-6==2
