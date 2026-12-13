"""Independent direct checks on projected lists; no global extension claimed."""
from itertools import combinations
from collections import Counter

def dot(x,t): return (x&t).bit_count()%2
def F(X,t,f=0):
    return sum(1-2*(dot(x,t)^(f>>j&1)) for j,x in enumerate(X))
def moment(X,t):
    r=0
    for x in X:
        if dot(x,t): r^=x
    return r
def chi_pairs(X):
    c=Counter(x^y for x,y in combinations(X,2))
    return [c[x]%2 for x in range(64)]
def span(xs):
    s={0}
    for x in xs: s|={y^x for y in s}
    return s

T=48
R=(32,16)
z=R[0]^R[1]
A=(0,1,2,3,16,20,24,28)
B=(0,1,6,7,32,36,41,45)
masks=(17,17^sum(dot(x,10)<<j for j,x in enumerate(B)))
for X,r,f in zip((A,B),R,masks):
    assert {moment(X,t) for t in range(64)}==set(range(16))
    assert [t for t in range(1,64) if abs(F(X,t))==8]==[r]
    assert max(abs(F(X,t,f)) for t in range(64))==4
    assert sum(abs(F(X,t,f))==4 for t in range(64))==32
for t in range(64):
    assert moment(A,t)==moment(B,t)
    assert (F(A,t,masks[0])+F(B,t,masks[1]))%8==4*dot(t,T)
    if t: assert F(A,t)**2+F(B,t)**2<=64
ca,cb=map(chi_pairs,(A,B))
assert [x^y for x,y in zip(ca,cb)]==[dot(z,x) for x in range(64)]
c=Counter(a^b for a in A for b in B)
assert all(c[x]%2==dot(x,z) for x in range(64))
print('high pair',A,B,'marked masks',masks,'cross histogram',sorted(Counter(c[x] for x in range(64)).items()))

# All splittings with the same fixed nondegenerate alternating tensor in dimension four.
planes=sorted({tuple(sorted([0,x,y,x^y])) for x,y in combinations(range(1,16),2)})
def equiv(P,Q):
    return all(moment(P,t)^moment(Q,t)==moment(A,t) for t in range(16))
sp=[(P,Q) for P in planes for Q in planes if equiv(P,Q)]
assert len(sp)==20
n=0
for pq in sp:
    for pq2 in sp:
        mat=[[int(len(set(P)&set(Q))==1) for Q in pq2] for P in pq]
        assert all(sum(r)==1 for r in mat) and all(sum(r)==1 for r in zip(*mat))
        n+=1
print('ordered splittings',len(sp),'two-splitting checks',n)

models=[(0,32,(0,8,4,13,2,10,6,15,32,33,48,49)),
        (1,32,(1,2,3,4,5,6,7,8,16,24,32,32)),
        (2,0,(0,1,2,3,4,5,8,9,16,16,32,32))]
for rho,h,Y in models:
    assert sum(x==y for x,y in combinations(Y,2))==rho
    assert moment(Y,h)==0
    assert chi_pairs(Y)==[(rho&1)^dot(h,x) for x in range(64)]
    assert abs(F(Y,h))==(4,8,12)[rho]
    if rho!=1: assert all((F(Y,t)+F(Y,t^h))%8==0 for t in range(64))
    rows=0
    for r,s in combinations(range(1,64),2):
        if F(Y,r) or F(Y,s) or moment(Y,r^s): continue
        rows+=1
        assert F(Y,r^s)%8==4
        if rho!=1: assert F(Y,r^s^h)%8==4
    print('low twelve rho,h,F(h),pair tests',rho,h,F(Y,h),rows)
print('OK')
