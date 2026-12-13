"""Literal local controls only; no full Sidon extension is asserted."""
from collections import Counter
from itertools import combinations,product
from functools import reduce
from operator import xor
K=range(64)
def dot(x,y):return (x&y).bit_count()&1
def X(S):return reduce(xor,S,0)
def F(Y,t):return sum(1-2*dot(t,y)for y in Y)
def pairs(S):return Counter(x^y for x,y in combinations(S,2))
def lift(d,starts,tag):
    # low 6: K; next 2: labels; bit 8: xi; bit 9: other W; bit 10: g
    return [x^(d if e else 0)^(tag<<6)^((i*e)<<9)for i,x in enumerate(starts)for e in (0,1)]
U=lift(1,[0,4,8,14],0)
V=lift(2,[0,16,32,49],1)
assert len(pairs(U+V))==120
A=[x%64 for x in U];B=[x%64 for x in V]
assert X(A)==X(B)==0 and len({x^y for x,y in product(A,B)})==64
for d,C,D in [(1,U,A),(2,V,B)]:
    assert {x>>8 for x in pairs(C)if x%64==d}=={0,2,4,6}
    assert pairs(D)[d]==4
assert all(((F(A,t)//4)^(F(B,t)//4))%2==dot(t,3)for t in K)
occ=[(a,b)for a in (1,3)for b in range(5-a)if abs(4-a-2*b)==3]
assert occ==[(1,0),(1,3)]
print('low lists',U,V,'lifted pairs',len(pairs(U+V)),'cross directions',len({x^y for x,y in product(A,B)}),'(a,b)',occ)
# Five high examples: full, two injective planes, and three ways of repeating.
C=[0,1,2,4,8,15]
Ys=[[0,1,2,4,8,16,32,63],[0,1,2,3,16,20,24,28],C+[16,16],C+[3,3],C+[0,0]]
for Y in Ys:
    L=pairs(Y)
    ws=[abs(F(Y,t))for t in K]
    for r in range(1,64):
        h=sum(w==8 and not dot(t,r)for t,w in enumerate(ws))
        n=sum(w==4 and not dot(t,r)for t,w in enumerate(ws))
        assert n==16+4*(L[0]+L[r]-h)
    print('cut',Y,'rho',L[0],'high',ws.count(8))
assert len(pairs(C))==15
# In a full-rank cap the exceptional character contradicts the eight needed signs.
Y=Ys[0]
R=[t for t in K if not dot(t,1)and abs(F(Y,t))==4]
assert len(R)==16 and [t for t in R if F(Y,t)==-4]==[62]
vals=Counter()
for neg in combinations(R,6):
    # p normalized to zero, phi(p)=+1.
    u=sum((1-2*(t in neg))*F(Y,t)for t in R)
    assert u%4==0
    vals[u//4]+=1
assert set(vals)=={2,6}
print('full cap R',R,'sign sums',sorted(vals.items()))
# Two doubled cells in different rows and columns of a 4-by-4 array.
n=0
for (i,j),(k,l) in combinations(product(range(4),repeat=2),2):
    if i==k or j==l:continue
    a,b=sorted(set(range(4))-{i,k})
    c,d=sorted(set(range(4))-{j,l})
    assert (a^b,c^d)==(i^k,j^l)
    n+=1
print('grid checks',n)
