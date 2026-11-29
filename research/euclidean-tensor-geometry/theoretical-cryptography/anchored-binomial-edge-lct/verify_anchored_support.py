#!/usr/bin/env python3
"""Independent exact edge supports under all marked-direction assignments."""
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



def cuts(n,E,m,A,W=None):
    k=len(E)
    rows=[]
    for i in range(k):
        rows.append(tuple(-int(i==j) for j in range(k))+(0,))
    for i in range(n):
        if A[i]<0 and any(i in e for e in E):
            rows.append(tuple(int(i in e) for e in E)+(m,))
    for mask in range(1,1<<n):
        U=tuple(i for i in range(n) if mask>>i&1)
        if len(U)<2:
            continue
        labels={A[i] for i in U if A[i]>=0} if W is None else {W[i] for i in U}
        if len(labels)>1:
            continue
        v=tuple(int(u in U and w in U) for u,w in E)
        if any(v):
            rows.append(v+((m-1)*(len(U)-1),))
    hit={}
    for row in rows:
        hit[row[:-1]]=min(hit.get(row[:-1],row[-1]),row[-1])
    return tuple(a+(b,) for a,b in hit.items())


def vertices_from(P,k):
    V=set()
    for A in combinations(P,k):
        x=linear(A,k)
        if x is not None and all(sum(a*t for a,t in zip(row,x))<=row[-1] for row in P):
            V.add(x)
    assert V
    return sorted(V)


def weights(n,E,m,A,b,g):
    best=10**9
    for av in product(*[(0,) if l>=0 else tuple(range(g+1)) for l in A]):
        blocks=[{i} for i in range(n)]
        forest=0
        for h,(i,j) in sorted(((w-av[u]-av[v],(u,v)) for w,(u,v) in zip(b,E)),reverse=True):
            if h<=0:
                break
            X=next(U for U in blocks if i in U)
            Y=next(U for U in blocks if j in U)
            if X is not Y:
                X.update(Y)
                blocks.remove(Y)
                forest+=h
        if any(len({A[i] for i in U if A[i]>=0})>1 for U in blocks):
            continue
        best=min(best,m*sum(av)+(m-1)*forest)
    return best


def inc(n,E,m,A):
    allowed=[]
    for mask in range(1,1<<n):
        U={i for i in range(n) if mask>>i&1}
        H={A[i] for i in U if A[i]>=0}
        if len(H)==1 and len(U)>=2:
            allowed.append((U,next(iter(H))))
    k=0
    for (U,q),(V,r) in combinations(allowed,2):
        S=U&V
        if not S or q==r:
            continue
        assert all(A[i]<0 for i in S)
        def hit(e,B):
            return set(e)<=B
        for e in E:
            assert (hit(e,U)+hit(e,V)
                    <= hit(e,U-S)+hit(e,V-S)+sum(j in S for j in e))
        old=(m-1)*(len(U)+len(V)-2)
        new=(m-1)*(len(U-S)+len(V-S)-2)+m*len(S)
        assert new-old==(2-m)*len(S)
        k+=1
    return k


fixtures=[
 (4,((0,2),(0,3),(1,2),(1,3)),(0,1,-1,-1)),
 (4,((0,2),(0,3),(1,2),(1,3)),(0,0,-1,-1)),
 (4,((0,2),(0,3),(1,2),(1,3),(2,3)),(0,1,-1,-1)),
 (5,((0,2),(1,2),(2,3),(3,4),(0,4)),(0,1,-1,-1,-1)),
 (5,((0,3),(1,3),(2,3),(0,4),(2,4)),(0,1,2,-1,-1)),
 (5,((0,1),(0,3),(1,4),(2,3),(3,4)),(0,0,1,-1,-1)),
 (4,((0,1),(0,2),(1,2),(2,3)),(-1,-1,-1,-1))
]
R=Random(5109)
branches=objs=rot=verts=0
for m in (2,3,4):
    for n,E,A in fixtures:
        Pz=vertices_from(cuts(n,E,m,A),len(E))
        verts+=len(Pz)
        Ws=[]
        labels=sorted(set(A)-{-1}) or [0]
        for W in product(*[(a,) if a>=0 else labels for a in A]):
            Ws.append(vertices_from(cuts(n,E,m,A,W),len(E)))
            branches+=1
        rot+=inc(n,E,m,A)
        V=[(1,)*len(E),(0,)*len(E)]+[tuple(R.randrange(4) for e in E) for i in range(20)]
        for b in V:
            h=max(sum(w*x for w,x in zip(b,X)) for X in Pz)
            assert h==min(max(sum(w*x for w,x in zip(b,X)) for X in W) for W in Ws)
            g=weights(n,E,m,A,b,max(b))
            assert h<=g<=h+m*A.count(-1)
            objs+=1
for ix,value in ((0,4),(1,3)):
    n,E,A=fixtures[ix]
    assert max(sum(x) for x in vertices_from(cuts(n,E,2,A),len(E)))==value
print("anchored LP:",len(fixtures)*3,"panels;",verts,"exact vertices;",branches,"assignments;",
      objs,"support/contact tests;",rot,"incompatible row replacements")
print("K2,2 at fixed zero pattern: different directions 4, same direction 3")

E=((0,2),(1,2))
A=(0,1,-1)
atlas=0
for rho in range(1,5):
    for D in range(1,3*rho+1):
        # Rebuild the single degree row with a custom D.
        def custom(rows):
            return tuple((1,1,D) if r[:-1]==(1,1) else r for r in rows)
        h=max(sum(x) for x in vertices_from(custom(cuts(3,E,rho+1,A)),2))
        g=min(max(sum(x) for x in vertices_from(custom(cuts(3,E,rho+1,A,(0,1,a))),2))
              for a in (0,1))
        assert h==min(D,2*rho) and g==D
        atlas+=1
print("sharp capacity on two unlike anchors:",atlas,"exact LP checks")
