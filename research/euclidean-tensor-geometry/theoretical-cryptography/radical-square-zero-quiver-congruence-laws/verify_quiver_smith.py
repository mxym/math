#!/usr/bin/env python3
"""Enumerate entire quiver congruence fibres and actual image Smith profiles."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import prod

@lru_cache(None)
def g(q,j):
    return prod((1-F(1,q**i) for i in range(1,j+1)),start=F(1))

def rowtypes(n,L):
    # Type lambda is encoded by its diminishing column lengths.
    states=tuple(product(*(range(a+1) for a in n)))
    def gen(last,d,seq):
        if d==L:
            yield seq
        else:
            for a in states:
                if all(x<=y for x,y in zip(a,last)):
                    yield from gen(a,d+1,seq+(a,))
    yield from gen(n,0,())

def subquot(n,edges,a,b):
    sig=tuple(sum(n[v]-b[v] for v,w1 in edges if w==w1) for w in range(len(n)))
    e=sum(a[v]*(n[v]-a[v]+sig[v]) for v in range(len(n)))
    return sig,e

def typeformula(n,edges,L,q):
    out={}
    for seq in rowtypes(n,L):
        z=prod(g(q,a)/g(q,a-b) for a,b in zip(n,seq[0]))
        for j,a in enumerate(seq):
            b=seq[L-1-j]
            c=seq[j+1] if j+1<L else (0,)*len(n)
            sig,e=subquot(n,edges,a,b)
            if any(t>u for t,u in zip(a,sig)):
                z=0;break
            z*=q**e
            for cr,ar,ss in zip(c,a,sig):
                z*=prod((1-F(1,q**(ss-k)) for k in range(cr,ar)),start=F(1))/g(q,ar-cr)
        if z:
            assert z.denominator==1 and z>0
            out[seq]=int(z)
    return out

def tables(q,l,form):
    rr=q**l;c=[[a//q**i%q for i in range(l)] for a in range(rr)]
    if form=='Z':
        return [[(a+b)%rr for b in range(rr)] for a in range(rr)], [[a*b%rr for b in range(rr)] for a in range(rr)]
    def add0(a,b):return a^b if q==4 else (a+b)%q
    def mul0(a,b):
        if q!=4:return a*b%q
        c=(a if b&1 else 0)^((a<<1) if b&2 else 0)
        return c^7 if c&4 else c
    def add(a,b):return sum(add0(c[a][i],c[b][i])*q**i for i in range(l))
    def mul(a,b):
        z=[0]*l
        for i in range(l):
            for j in range(l-i):z[i+j]=add0(z[i+j],mul0(c[a][i],c[b][j]))
        return sum(v*q**i for i,v in enumerate(z))
    return [[add(a,b) for b in range(rr)] for a in range(rr)], [[mul(a,b) for b in range(rr)] for a in range(rr)]

def direct(n,edges,L,q,form):
    plus,times=tables(q,L,form)
    rr=q**L;ss=[0]
    for v,w in edges:ss.append(ss[-1]+n[v]*n[w])
    eq=[]
    generators=[[] for _ in n]
    for j,(v,w) in enumerate(edges):
        for i in range(n[v]):
            generators[w].append([ss[j]+k*n[v]+i for k in range(n[w])])
        for k,(u,z) in enumerate(edges):
            if u!=w:continue
            for a in range(n[z]):
                for b in range(n[v]):
                    eq.append([(ss[k]+a*n[w]+j1,ss[j]+j1*n[v]+b) for j1 in range(n[w])])
    out={}
    for vals in product(range(rr),repeat=ss[-1]):
        for eqn in eq:
            z=0
            for x,y in eqn:z=plus[z][times[vals[x]][vals[y]]]
            if z:break
        else:
            profiles=[]
            for w,gs in enumerate(generators):
                V={(0,)*n[w]}
                for cols in gs:
                    C=tuple(vals[i] for i in cols)
                    if C not in V:
                        W={tuple(times[x][c] for c in C) for x in range(rr)}
                        V={tuple(plus[a][b] for a,b in zip(u,v)) for u in V for v in W}
                ts=[]
                for _ in range(L):
                    U={tuple(times[q%rr][a] for a in v) for v in V}
                    s=len(V)//len(U);t=0
                    while s>1:
                        assert s%q==0
                        t+=1;s//=q
                    ts.append(t);V=U
                assert len(V)==1
                profiles.append(tuple(ts))
            seq=tuple(zip(*profiles))
            out[seq]=out.get(seq,0)+1
    return rr**ss[-1],out

def main():
    tests=[]
    fixtures=(
        ((0,),((0,0),),3),
        ((1,),((0,0),(0,0)),4),
        ((1,),((0,0),(0,0),(0,0)),2),
        ((2,),((0,0),(0,0)),1),
        ((1,1,1),((0,1),(1,2),(1,0),(2,1)),2),
        ((1,2,1),((0,1),(1,2),(1,2)),1),
        ((1,1,2),((0,1),(1,2),(2,0)),2),
        ((1,1),((0,0),(0,1),(1,0)),2),
        ((2,2),((0,1),),2),
        ((1,1,1,1),((0,1),(1,2),(1,3)),2),
        ((1,),(),4),
    )
    for q in (2,3):
        for form in ('Z','T'):
            tests.extend((n,edges,L,q,form) for n,edges,L in fixtures if q**(L*sum(n[v]*n[w] for v,w in edges))<=100000)
    tests.extend((n,edges,L,4,'T') for n,edges,L in fixtures if 4**(L*sum(n[v]*n[w] for v,w in edges))<=10000)
    tests.extend(((2,),((0,0),(0,0)),2,2,form) for form in ('Z','T'))
    nn=ss=tt=0
    for n,edges,L,q,form in tests:
        cc,brute=direct(n,edges,L,q,form)
        want=typeformula(n,edges,L,q)
        assert brute==want,(n,edges,L,q,form,brute,want)
        nn+=cc;ss+=sum(brute.values());tt+=len(brute)
    print("Arbitrary radical-square panels / matrices / solutions / full Smith strata:",len(tests),nn,ss,tt)
    print("Three scalar loops (q=2, L=1..8):",*[sum(typeformula((1,),((0,0),)*3,L,2).values()) for L in range(1,9)])

if __name__=="__main__":main()
