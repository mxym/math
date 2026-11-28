#!/usr/bin/env python3
"""Finite exact algebra for the weak-dependence positive-rank frontier."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import prod

def norm(ws):
    s=sum(ws)
    return tuple(F(w,s) for w in ws)

def states(ps): return list(product(*(range(len(p)) for p in ps)))
def pprod(ps,x): return prod(p[y] for p,y in zip(ps,x))
def densities(us,ps): return tuple(tuple(u/p for u,p in zip(q,r)) for q,r in zip(us,ps))
def marginals(ps, d):
    ans=[[F(0) for _ in p] for p in ps]
    for x,val in d.items():
        for j,y in enumerate(x): ans[j][y]+=pprod(ps,x)*val/ps[j][y]
    return ans
def interaction(ps,us):
    a=densities(us,ps)
    return {x:pprod(a,x)-1-sum(r[y]-1 for r,y in zip(a,x)) for x in states(ps)}

refs=(norm((1,2,5)),norm((3,2)),norm((7,2,1)))
pool=(
   (norm((1,0,3)),norm((1,1,0)),norm((1,1,1))),
   (norm((1,1)),norm((1,3)),norm((1,0))),
   (norm((0,1,1)),norm((2,2,1)),norm((3,0,0))),
)
combos=list(product(*pool))
ints=[interaction(refs,us) for us in combos]
for i in ints: assert all(x==0 for row in marginals(refs,i) for x in row)
count=0
for t in range(0,len(combos),3):
    which=(t,(t+8)%len(combos))
    w=(F(1,6),F(2,9))
    D0,D1=[densities(combos[i],refs) for i in which]
    b0,b1=[ints[i] for i in which]
    for eps in (F(1,20),F(1,33),F(1,57),F(1,101)):
        h=[tuple(F(y)-sum(pj*l for l,pj in enumerate(p)) for y in range(len(p)))
           for p in refs]
        base=1-eps*sum(w)
        default=tuple(tuple(p*(1+eps/base*(h[j][y]-w[0]*(D0[j][y]-1)-w[1]*(D1[j][y]-1)))
                            for y,p in enumerate(refs[j])) for j in range(len(refs)))
        assert all(x>0 for row in default for x in row)
        assert all(sum(row)==1 for row in default)
        density0=densities(default,refs)
        law={x:base*pprod(density0,x)+eps*sum(a*pprod(d,x) for a,d in zip(w,(D0,D1)))
             for x in states(refs)}
        m=marginals(refs,law)
        assert all(a==1+eps*h[j][y] for j,row in enumerate(m) for y,a in enumerate(row))
        bd=interaction(refs,default)
        for x,value in law.items():
            assert value-1-eps*sum(h[j][y] for j,y in enumerate(x))==eps*(w[0]*b0[x]+w[1]*b1[x])+base*bd[x]
            count+=1
print('interaction projection / compensated exact table entries:',len(ints),count)

def prefix_cond(P,past):
    ws=[sum(v for x,v in P.items() if x[:len(past)+1]==past+(i,)) for i in (0,1)]
    s=sum(ws)
    assert s>0
    return tuple(w/s for w in ws)
def maximal(p,q):
    same={x:min(p[x],q[x]) for x in p}
    s=1-sum(same.values())
    joint={}
    for x,y in product(p,q):
       joint[x,y]=(same[x] if x==y else F(0))+((p[x]-same[x])*(q[y]-same[y])/s if s else 0)
    assert all(sum(joint[x,y] for y in q)==p[x] for x in p)
    assert all(sum(joint[x,y] for x in p)==q[y] for y in q)
    assert sum(v for (x,y),v in joint.items() if x!=y)==s
    return {k:v for k,v in joint.items() if v}
length=3
paths=list(product((0,1),repeat=length))
p1=dict(zip(paths,norm((0,1,4,1,0,2,2,1))))
p2=dict(zip(paths,norm((1,5,0,3,0,6,2,0))))
bs=(norm((1,2)),norm((3,1)))
q={x:pprod(bs,x) for x in states(bs)}
w={():F(1)}
count=0
cond={}
for j in range(length):
    nw=defaultdict(F)
    for h,wh in w.items():
        # Each h is the sequence of (actual coordinate, reference coordinate) pairs.
        a=tuple(x[0] for x,_ in h)
        b=tuple(x[1] for x,_ in h)
        if (a,b) not in cond:
            us=(prefix_cond(p1,a),prefix_cond(p2,b))
            d={x:pprod(us,x) for x in q}
            c=maximal(d,q)
            z={x:(x[0]-bs[0][1])*(x[1]-bs[1][1]) for x in q}
            mean=sum(v*(z[x]-z[y]) for (x,y),v in c.items())
            assert mean==sum(q[x]*z[x]*val for x,val in interaction(bs,us).items())
            cond[a,b]=c
        for e,v in cond[a,b].items():
            nw[h+(e,)]+=wh*v
    w=nw
    count+=len(w)
actual=defaultdict(F)
reference=defaultdict(F)
for h,v in w.items():
    a=tuple(x[0] for x,_ in h)
    b=tuple(x[1] for x,_ in h)
    ref=tuple(y for _,y in h)
    actual[a,b]+=v
    reference[ref]+=v
assert all(actual[a,b]==p1[a]*p2[b] for a,b in product(paths,repeat=2))
assert all(reference[r]==prod(q[x] for x in r) for r in product(q,repeat=length))
for a,b in product(paths,repeat=2):
    if not p1[a]*p2[b]: continue
    ratio=F(1)
    for j in range(length): ratio*=prefix_cond(p1,a[:j])[a[j]]*prefix_cond(p2,b[:j])[b[j]]/q[a[j],b[j]]
    assert ratio==p1[a]*p2[b]/prod(q[x,y] for x,y in zip(a,b))
print('dependent-party maximal-coupling path states / exact conditionals:',count,len(cond))

count=0
for k in range(2,8):
    xs=list(product((-1,1),repeat=k))
    amp=F(3,5)
    for sign in (-1,1):
        signs=[s for s in xs if prod(s)==sign]
        for x in xs:
            assert F(sum(prod(1+amp*a*b for a,b in zip(s,x)) for s in signs),len(signs))==1+sign*amp**k*prod(x)
            count+=1
print('parity sign orbit evaluations:',count)

ref=(norm((1,1,1)),)*2
a=(2,-1,-1)
bias=tuple(F(1,3)*(1+F(x,4)) for x in a)
h={(x,y):F(a[x]*a[y],2) for x,y in states(ref)}
assert sum(pprod(ref,x)*v*v for x,v in h.items())==1
assert interaction(ref,(bias,bias))=={x:v/8 for x,v in h.items()}
assert bias==(F(1,2),F(1,4),F(1,4))
print('unit rank-one ternary rare-component fixture: PASS')

labels=norm((2,1,2))
channel=(norm((0,1,1)),norm((3,0,1)),norm((0,2,1)))
base=tuple(sum(p*q[y] for p,q in zip(labels,channel)) for y in range(3))
L=tuple(tuple(v/f for v,f in zip(q,base)) for q in channel)
qcount=0
for M in range(1,5):
    for m in (F(3,2),F(5,2),F(4)):
        Ltrim=tuple(tuple(v if v<=M/m else F(0) for v in li) for li in L)
        avg=tuple(sum(p*f[y] for p,f in zip(labels,Ltrim)) for y in range(3))
        bad=1-sum(p*f for p,f in zip(base,avg))
        ev=F(0)
        var=F(0)
        for seq in product(range(len(labels)),repeat=M):
            prob=prod(labels[w] for w in seq)
            v=tuple(sum(L[w][y] for w in seq)/M for y in range(3))
            t=tuple(sum(Ltrim[w][y] for w in seq)/M for y in range(3))
            ev+=prob*sum(p*abs(x-1) for p,x in zip(base,v))/2
            var+=prob*sum(p*(x-z)**2 for p,x,z in zip(base,t,avg))
        assert var<=1/m
        assert ev<=bad or 4*(ev-bad)**2<=1/m
        qcount+=1
print('enumerated soft-covering bounds:',qcount)
