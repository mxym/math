#!/usr/bin/env python3
"""Direct unequal-precision minor counts with a prescribed residue."""
from collections import Counter
from itertools import combinations, product


def component_blocks(n,edges,active):
    cc=[{i} for i in range(n) if active[i]]
    for u,v in edges:
        A=next(C for C in cc if u in C)
        B=next(C for C in cc if v in C)
        if A is not B:
            A.update(B)
            cc.remove(B)
    return cc


def projective_key(a,q):
    i=next(i for i,t in enumerate(a) if t)
    inv=pow(a[i],-1,q)
    return tuple(v*inv%q for v in a)


def expected(q,L,m,n,E,b,res,d):
    zero=(0,)*m
    anchors={i:projective_key(z,q) for i,z in enumerate(res) if z!=zero}
    if any((d[i]==L)!=(i in anchors) for i in range(n)):
        return 0
    rooms=[]
    for t in range(1,L+1):
        rooms.append(component_blocks(n,[(i,j) for (i,j),w in zip(E,b)
                      if w-2*L+d[i]+d[j]>=t],[v>=t for v in d]))
    hit=0
    for C in rooms[0]:
        marks={anchors[i] for i in C.intersection(anchors)}
        if len(marks)>1:
            return 0
        hit+=bool(marks)
    s=sum(v>0 for v in d)
    k=sum(q**i for i in range(m))
    return ((q-1)**(s-len(anchors))*k**(len(rooms[0])-hit)
            *q**(sum(d)-s+(m-1)*sum(len(C) for C in rooms[1:])))


def panel(q,L,m,n,mode):
    E=tuple(combinations(range(n),2))
    R=q**L
    if mode=="mixed":
        mul=lambda a,b:a*b%R
        sub=lambda a,b:(a-b)%R
    else:
        def mul(a,b):
            out=[0]*L
            for i in range(L):
                for j in range(L-i):
                    out[i+j]+=(a//q**i%q)*(b//q**j%q)
            return sum(t%q*q**i for i,t in enumerate(out))
        sub=lambda a,b:sum((a//q**i-b//q**i)%q*q**i for i in range(L))
    P=[[mul(a,b) for b in range(R)] for a in range(R)]
    S=[[sub(a,b) for b in range(R)] for a in range(R)]
    v=[next((i for i in range(L) if a%q**(i+1)),L) for a in range(R)]
    C=list(product(range(R),repeat=m))
    res=[tuple(i%q for i in c) for c in C]
    d=[L-min(v[i] for i in c) for c in C]
    minors=list(combinations(range(m),2))
    depth=[[min(v[S[P[x[i]][y[j]]][P[x[j]][y[i]]]] for i,j in minors) for y in C] for x in C]
    data=Counter()
    for zz in product(range(len(C)),repeat=n):
        key=tuple(res[i] for i in zz),tuple(d[i] for i in zz)
        data[key,tuple(depth[zz[i]][zz[j]] for i,j in E)]+=1
    support=0
    for b in product(range(L+1),repeat=len(E)):
        have=Counter()
        for (key,a),multip in data.items():
            if all(x>=y for x,y in zip(a,b)):
                have[key]+=multip
        # There are no feasible d=L choices on a zero residue column, and vice versa.
        want={}
        for z in product(product(range(q),repeat=m),repeat=n):
            for u in product(*[(L,) if any(x) else tuple(range(L)) for x in z]):
                number=expected(q,L,m,n,E,b,z,u)
                if number:
                    want[z,u]=number
        assert have==want,(q,L,m,n,mode,b)
        support+=len(want)
    return len(C)**n,(L+1)**len(E),support


cases=[(2,2,2,3,"equal"),(2,2,2,3,"mixed"),(2,2,3,3,"equal"),(2,2,3,3,"mixed"),
       (3,2,2,2,"equal"),(3,2,2,2,"mixed"),(2,3,2,2,"equal")]
ans=[panel(*c) for c in cases]
print("local residue counts:",len(cases),"ring panels;",sum(a[0] for a in ans),
      "raw tuples;",sum(a[1] for a in ans),"precision vectors;",sum(a[2] for a in ans),"nonempty bins")
