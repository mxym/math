#!/usr/bin/env python3
"""Exact weighted finite tree coarsening and reverse-martingale checks."""
from fractions import Fraction as Q
from itertools import product, combinations
from collections import defaultdict
from random import Random
from math import isqrt

def dot(u,v):return sum(a*b for a,b in zip(u,v))
def sub(u,v):return tuple(a-b for a,b in zip(u,v))
def tr(u,G,v):return sum(x*dot(row,v) for x,row in zip(u,G))
def addvv(terms,d):return tuple(map(sum,zip((0,)*d,*terms)))
def mean(values,weights,d):
    m=sum(weights)
    return tuple(x/m for x in addvv((tuple(w*z for z in v) for v,w in zip(values,weights)),d))
def compress(atoms,G,tau):
    # Each atom (v,w) has a separate input label.
    classes=defaultdict(list); labels=[]
    for i,(v,w) in enumerate(atoms):
        x=tr(v,G,v);j=0
        if x:
            while x<Q(4)**j:j-=1
            while x>=Q(4)**(j+1):j+=1
            k=j
        else:k=None
        B=classes[k]
        idx=next((i for i,b in enumerate(B) if k is None or
                  tr(sub(v,b[0]),G,sub(v,b[0]))<=tau**2*Q(4)**j),len(B))
        if idx==len(B):B.append([v,[],[]])
        B[idx][1].append(v);B[idx][2].append(w);labels.append((k,idx))
    return ({(k,i):(mean(a,b,len(G)),sum(b)) for k,B in classes.items()
             for i,(_,a,b) in enumerate(B)},labels)
rng=Random(9019)
Q2=((Q(1),Q(0)),(Q(0),Q(1)))
Q3=tuple(tuple(Q(i==j) for j in range(3)) for i in range(3))
comparisons=orth=weights_n=0
for seed in range(48):
    def raw():
        return [[((Q(rng.randrange(-3,4),2),Q(rng.randrange(-3,4),3),Q(1)),
                  Q(1+rng.randrange(4),1+rng.randrange(4))) for i in range(4)] for s in (0,1)]
    leaves=[raw(),raw()]
    # Root rule chooses states, then a rational bilinear tensor.
    rules=tuple((l,r,Q(1+rng.randrange(4),1+rng.randrange(5)),
                 tuple(tuple(tuple(Q(rng.randrange(-3,4),3) for _ in range(2))
                             for _ in range(2)) for _ in range(2)))
                for l,r in ((0,0),(0,1),(1,0),(1,1)))
    def eval_id(k,a,b):
        T=rules[k][3]
        return tuple(sum(a[i]*b[j]*T[i][j][ell] for i,j in product(range(2),repeat=2))
                     for ell in range(2))
    records=[]
    for k,(s,t,p,_) in enumerate(rules):
        for i,j in product(range(4),repeat=2):
            a,r=leaves[0][s][i];b,q=leaves[1][t][j]
            records.append((k,i,j,a,b,r*q*p))
    mx=mean([eval_id(k,a,b) for k,i,j,a,b,p in records],[p for *_,p in records],2)
    def calc(k,a,b):return sub(eval_id(k,a,b),tuple(x*a[2]*b[2] for x in mx))
    eps=Q(1,2);tau=eps/2;m=sum(p for *_,p in records)
    models={}; label={}
    for side,s in product(range(2),repeat=2):
        outs=[]
        for k,(l,r,p,_) in enumerate(rules):
            ss=[l,r]
            if ss[side]!=s:continue
            for vec,q in leaves[1-side][ss[1-side]]:
                if side==0:C=[calc(k,e,vec) for e in Q3]
                else:C=[calc(k,vec,e) for e in Q3]
                outs.append((p*q,C))
        outmass=sum(w for w,_ in outs)
        G=tuple(tuple(sum(w*dot(C[i],C[j]) for w,C in outs)/outmass
                      for j in range(3)) for i in range(3))
        models[side,s],label[side,s]=compress(leaves[side][s],G,tau)
    atoms=[]; rr={}
    for k,(s,t,p,_) in enumerate(rules):
        for l,r in product(models[0,s],models[1,t]):
            a,q=models[0,s][l];b,w=models[1,t][r]
            rr[k,l,r]=len(atoms);atoms.append((calc(k,a,b),p*q*w))
    root,idx=compress(atoms,Q2,tau)
    Sigma=penalty=Q(0);moms=[(Q(0),Q(0)) for _ in range(4)]
    errs=[Q(0),Q(0),Q(0)]
    for k,i,j,a,b,p in records:
        s,t=rules[k][:2]
        l=label[0,s][i];r=label[1,t][j]
        aa=models[0,s][l][0];bb=models[1,t][r][0]
        z=[calc(k,a,b),calc(k,aa,b),calc(k,aa,bb),root[idx[rr[k,l,r]]][0]]
        S=[sub(z[i],z[i+1]) for i in range(3)]
        for i in range(4):moms[i]=tuple(a+p*z for a,z in zip(moms[i],z[i]))
        Sigma+=p*dot(z[0],z[0]);penalty+=p*dot(sub(z[0],z[-1]),sub(z[0],z[-1]))
        for ii,d in enumerate(S):errs[ii]+=p*dot(d,d)
        weights_n+=1
    assert all(not any(y) for y in moms)
    assert sum(errs)==penalty and all(e<=tau**2*Sigma for e in errs)
    final2=sum(p*dot(z,z) for z,p in root.values())
    assert final2==Sigma-penalty and penalty<=eps**2*Sigma
    comparisons+=len(atoms);orth+=3
print(f"PASS: 48 weighted tree panels, {weights_n} raw runs, {comparisons} frontier atoms and {orth} squared-step bounds")
