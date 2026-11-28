#!/usr/bin/env python3
"""Check the mixed-rank integer realization by direct conditional covariances."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product

P=range(4)
T1=[(t,t*t) for t in [32*j+j*j for j in range(4)]]
T=[ [tuple(4*x-sum(r[i] for r in T1) for i,x in enumerate(z)) for z in T1] ]
T += [[(-1,), (1,)]]*3
N,u,v=4,13,4
k,l,c=u*u-v*v,2*u*v,u*u+v*v
assert k>l and k*k+l*l==c*c and all(s%N==1 for s in (1,c,k-l,k+l))
nu=F(1+c*c,2)
# (mass, tag type): sentinel, constant, two genuinely nonprincipal, three cover states.
tags=[(50,'sentinel'),(20,None),(6,(1,2)),(4,(2,3)),(5,(1,)),(7,(2,)),(8,(3,))]
laws=[]
for j,(mass,tag) in enumerate(tags):
    for inds in product(*(range(len(s)) for s in T)):
        scales=[1]*4 if tag=='sentinel' else [c]*4
        if isinstance(tag,tuple):
            chi=1
            for i in tag:
                chi*=1-2*inds[i]
            scales[0]=k+l*chi
        xs=tuple(tuple(s*z for z in t[ind]) for s,t,ind in zip(scales,T,inds))
        laws.append(((j,)+xs,F(mass,100*32)))


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def mm(a,b):
    return [[dot(x,y) for y in zip(*b)] for x in a]

def inv(a):
    d=len(a)
    x=[list(r)+[F(i==j) for j in range(d)] for i,r in enumerate(a)]
    det=F(1)
    for j in range(d):
        k=next(i for i in range(j,d) if x[i][j])
        if k!=j:
            x[k],x[j]=x[j],x[k]
            det=-det
        z=x[j][j]
        det*=z
        x[j]=[y/z for y in x[j]]
        for i in range(d):
            if i!=j:
                z=x[i][j]
                x[i]=[y-z*w for y,w in zip(x[i],x[j])]
    return det,[r[d:] for r in x]

def energy(I):
    if not I:
        return 0,1,0
    blocks=defaultdict(list)
    for xs,m in laws:
        label=(xs[0],)+tuple(xs[j+1] for j in P if j not in I)
        data=tuple(x for j in sorted(I) for x in xs[j+1])
        blocks[label].append((data,m))
    lens={len(c) for c in blocks.values()}
    assert lens=={2**sum(2 if i==0 else 1 for i in I)}
    avg=[]
    for group in blocks.values():
        d=len(group[0][0])
        tot=sum(w for _,w in group)
        mu=[sum(w*x[j] for x,w in group)/tot for j in range(d)]
        cov=[[sum(w*(x[j]-mu[j])*(x[k]-mu[k]) for x,w in group)
              for k in range(d)] for j in range(d)]
        avg.append((tot,cov))
    A=[[sum(C[j][k] for _,C in avg) for k in range(d)] for j in range(d)]
    det,U=inv(A)
    D=0
    for p,C in avg:
        Z=mm(U,C)
        D+=sum(Z[j][k]*Z[k][j] for j in range(d) for k in range(d))/p
    return D,det,len(blocks)


tests=0
root_det=energy({0})[1]
chi=c*c
base=F(1+chi*chi,2)/nu**2
for I in [set()]+[{0}|{i+1 for i in range(3) if bits[i]} for bits in product((0,1), repeat=3)]:
    D,Det,classes=energy(I)
    n=sum(2 if i==0 else 1 for i in I)
    formula=base*n
    for mass,K in tags[2:]:
        if 0 in I and not I.intersection(K):
            formula+=F(2*mass,100)*(2*k*l)**2/nu**2
    assert D==formula
    assert Det==(root_det*nu**(len(I)-1) if I else 1)
    tests+=1
print("integer letters / coarse classes / exact energies and determinants:",len(laws),len(tags),tests)
