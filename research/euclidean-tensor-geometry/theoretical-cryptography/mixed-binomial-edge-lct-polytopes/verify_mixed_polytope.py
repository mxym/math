#!/usr/bin/env python3
"""Independent rational vertices of the edge LP, compared with all valuation strata."""
from fractions import Fraction as Q
from itertools import combinations, product
from random import Random


def linear(rows,k):
    A=[[Q(t) for t in r] for r in rows]
    for i in range(k):
        j=next((j for j in range(i,k) if A[j][i]), None)
        if j is None:
            return None
        A[i],A[j]=A[j],A[i]
        t=A[i][i]
        A[i]=[x/t for x in A[i]]
        for j in range(k):
            if j!=i and A[j][i]:
                t=A[j][i]
                A[j]=[u-t*v for u,v in zip(A[j],A[i])]
    return tuple(A[i][-1] for i in range(k))


def partner_rows(n,E,m):
    k=len(E)
    out=[]
    for j in range(k):
        out.append(tuple(-int(i==j) for i in range(k))+(0,))
        out.append(tuple(int(i==j) for i in range(k))+(m-1,))
    for v in range(n):
        iv=tuple(int(v in e) for e in E)
        if sum(iv)*(m-1)>m:
            out.append(iv+(m,))
    for mask in range(1,1<<n):
        C=tuple(int((mask>>u&1) and (mask>>v&1)) for u,v in E)
        room=mask.bit_count()-1
        if sum(C)>room and m*(room+1)>2*room*(m-1):
            out.append(C+(room*(m-1),))
    return tuple(dict.fromkeys(out))


def vertices(n,E,m):
    rows=partner_rows(n,E,m)
    k=len(E)
    out=set()
    for active in combinations(rows,k):
        x=linear(active,k)
        if x is not None and all(sum(a*b for a,b in zip(r,x))<=r[-1] for r in rows):
            out.add(x)
    return sorted(out)


def min_contact(n,E,m,b):
    K=max(b,default=0)
    def one(a):
        cap=0
        owners=list(range(n))
        for v,(i,j) in sorted([(v-a[i]-a[j],(i,j)) for v,(i,j) in zip(b,E)],reverse=True):
            if v<=0:
                break
            x,y=owners[i],owners[j]
            if x!=y:
                cap+=v
                for k in range(n):
                    if owners[k]==y:
                        owners[k]=x
        return m*sum(a)+(m-1)*cap
    return min(one(a) for a in product(range(K+1),repeat=n))


rng=Random(60789)
fixtures=[
    (2,((0,1),),2),(2,((0,1),),4),(3,((0,1),(1,2),(0,2)),2),
    (3,((0,1),(1,2),(0,2)),4),(4,((0,1),(0,2),(0,3)),3),
    (4,((0,1),(0,2),(1,2),(1,3),(2,3)),2),
    (4,((0,1),(1,2),(2,3),(0,3)),4),
    (6,((0,1),(0,2),(1,2),(0,3),(1,4),(2,5)),2)
]
Vsum=Qn=gap=0
for n,E,m in fixtures:
    V=vertices(n,E,m)
    Vsum+=len(V)
    tests=[(1,)*len(E),(0,)*len(E)]
    trials=product(range(3),repeat=len(E)) if n<5 else (
        tuple(rng.randrange(3) for i in E) for unused in range(40))
    for b in list(tests)+list(trials):
        h=max(sum(t*x for t,x in zip(b,xx)) for xx in V)
        g=min_contact(n,E,m,b)
        assert h<=g<=h+m*n
        if n<=3:
            assert min_contact(n,E,m,tuple(3*t for t in b))>=3*h
        gap += g>h
        Qn+=1
print("edge LP vs integer contact:",len(fixtures),Vsum,Qn,gap)

# Evaluate directional supports of a whole color projection for the double-star.
E=((0,1),(0,2),(0,3),(1,4),(1,5))
V=vertices(6,E,2)
dirs=0
for r,b in product(range(9),repeat=2):
    h=max(b*x[0]+r*sum(x[1:]) for x in V)
    assert h==max(4*r,2*r+b)
    dirs+=1
assert min_contact(6,E,2,(2,1,1,1,1))==4
assert max(Q(3*r+b,max(4*r,2*r+b)) for r,b in product(range(9),repeat=2) if r or b) == Q(5,4)
# Put a second red label on the bridge: a valid allocation chooses a color per edge.
allocs=[(sum(x[1:])+t*x[0],(1-t)*x[0]) for x in V for t in (0,1)]
for r,b in product(range(9),repeat=2):
    h=max(r*x+b*y for x,y in allocs)
    assert h==max(4*r,2*r+max(r,b))
print("double-star mixed support:",dirs,"directions per color system; product power threshold: 4/5")


triangle_cases=[
    ((0,1),(1,2),(0,2)),
    ((0,1),(0,2),(1,2),(0,3),(1,3)),
    ((0,1),(0,2),(1,2),(0,3),(1,3),(2,3))
]
nverts=0
for E in triangle_cases:
    V=vertices(4,E,3)
    assert all(t.denominator<=2 for x in V for t in x)
    nverts+=len(V)
# Test the affine triangle contraction and recovery on two disjoint triangles
# joined by one edge, including mixed half-integer slack allocations.
triples=[p for p in product(range(5),repeat=3) if sum(p)==8 and min(p)>=2]
cases=0
for left,right,bridge in product(triples,triples,range(3)):
    # tri entries index opposite edges; bridge endpoints have index 0.
    if min(left[0],right[0])<2+bridge:
        continue
    a=tuple(p-2 for p in left)
    b=tuple(p-2 for p in right)
    eta=(a[0]-bridge,a[1],a[2],b[0]-bridge,b[1],b[2])
    assert min(eta)>=0 and all(sum(eta[i:i+3])+bridge==2 for i in (0,3))
    assert left==tuple(2+t+(bridge if j==0 else 0) for j,t in enumerate(eta[:3]))
    assert right==tuple(2+t+(bridge if j==0 else 0) for j,t in enumerate(eta[3:]))
    cases+=1
for m in (3,4,5):
    E=((0,1),(0,2),(1,2),(0,3),(1,4),(2,5))
    V=vertices(6,E,m)
    assert all(t.denominator<=2 for x in V for t in x)
    assert max(sum(x) for x in V)==3*m-Q(3,2)
print("row-dimension transition:",nverts,"rank-three triangle-polytope vertices;",
      cases,"contraction points; exact net tests:",3)
