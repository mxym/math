#!/usr/bin/env python3
"""Exact rational subspace orbit witnesses, all ranks and dual actions."""

from fractions import Fraction as Q
from itertools import product


def mul(u,v):
    a,b=u;x,y=v
    return a*x-b*y,b*x+(a+b)*y


def powers(u):
    out=[(1,0)]
    for _ in range(5):
        out.append(mul(u,out[-1]))
    return out


def pivot_rows(rows,d):
    vals=[list(map(Q,w)) for w in rows]
    i=0
    piv=[]
    for j in range(d):
        k=next((k for k in range(i,len(vals)) if vals[k][j]),None)
        if k is None:
            continue
        vals[i],vals[k]=vals[k],vals[i]
        t=vals[i][j]
        vals[i]=[a/t for a in vals[i]]
        for k in range(len(vals)):
            if k!=i and vals[k][j]:
                c=vals[k][j]
                vals[k]=[a-c*b for a,b in zip(vals[k],vals[i])]
        piv.append(j);i+=1
        if i==len(vals):
            break
    return tuple(tuple(w) for w in vals[:i]),piv


def ann(rows,d):
    base,piv=pivot_rows(rows,d)
    out=[]
    for j in range(d):
        if j in piv:
            continue
        x=[Q(0)]*d;x[j]=Q(1)
        for v,i in zip(base,piv):
            x[i]=-v[j]
        out.append(tuple(x))
    return tuple(out)


def apply(z,v,dual):
    out=[]
    for j,(a,b) in enumerate(v):
        x,y=z[2*j:2*j+2]
        if dual:
            det=a*a+a*b+b*b
            out.extend((Q((a+b)*x-b*y,det),Q(b*x+a*y,det)))
        else:
            out.extend(mul((a,b),(x,y)))
    return tuple(out)+tuple(z[2*len(v):])


AA=powers((1,1));ZZ=powers((0,1))
assert mul(AA[-1],(1,1))==(-27,0) and mul(ZZ[-1],(0,1))==(1,0)
assert all(b for a,b in AA[1:])
dims=full=dualcheck=0
for d in range(2,9):
    k=d//2
    for r in range(1,k+1):
        # r disjoint groups, with the first possibly carrying several fields.
        groups=[list(range(k-r+1))]+[[i] for i in range(k-r+1,k)]
        W=[]
        for g in groups:
            w=[0]*d
            for j in g:
                w[2*j]=1
            W.append(tuple(w))
        Wstar=ann(W,d)
        seen=set()
        seenstar=set()
        for ex in product(range(6),repeat=k):
            v=[None]*k
            for g in groups:
                x=AA[ex[g[0]]]
                v[g[0]]=x
                for j in g[1:]:
                    v[j]=mul(x,ZZ[ex[j]])
            primal=[apply(w,v,False) for w in W]
            key,piv=pivot_rows(primal,d)
            assert len(piv)==r
            seen.add(key)
            dual=[apply(w,v,True) for w in Wstar]
            # Direct inverse transpose must match the annihilator of the
            # transformed space on every point, not just have the same size.
            kstar,pstar=pivot_rows(dual,d)
            assert kstar==pivot_rows(ann(primal,d),d)[0] and len(pstar)==d-r
            seenstar.add(kstar)
            dualcheck+=1
        assert len(seen)==len(seenstar)==6**k
        dims+=1+(d!=2*r)
        full+=len(seen)+len(seenstar)


shear=0
W=((1,0,0,0),(0,0,1,0))
a=(1,0)
keys=set()
for n in range(61):
    w0=tuple(a)+(0,0)
    w1=(n*a[0],n*a[1])+tuple(a)
    factor=(0,0)+tuple(a)
    key=pivot_rows((w0,w1),4)[0]
    assert key==pivot_rows((w0,factor),4)[0]
    keys.add(key)
    a=mul((1,1),a)
    shear+=1
assert len(keys)==6
print(f"proper ranks attaining the bound {dims}; direct and dual orbit points {full}; checked contragredients {dualcheck}")
print(f"nontrivial unipotent shear checks {shear}; unchanged six-state orbit {len(keys)}")
