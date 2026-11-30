#!/usr/bin/env python3
"""Exact flat phase Bell moments, outcome-collision normalization and branch checks."""
from itertools import product
from random import Random

if not __debug__:
    raise RuntimeError("Do not run with -O")

# Z[zeta_8], using zeta_8^4=-1; all state vectors have a common global normalization.
z0=(0,0,0,0); one=(1,0,0,0)
def ze(a):
    v=[0]*4;v[a%4]=1 if (a%8)<4 else -1
    return tuple(v)
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def times(a,k): return tuple(k*x for x in a)
def mul(a,b):
    c=[0]*4
    for i,j in product(range(4),repeat=2):
        c[(i+j)%4]+=a[i]*b[j]*(1 if i+j<4 else -1)
    return tuple(c)
def co(a): return (a[0],-a[3],-a[2],-a[1])
def ns(a): return mul(a,co(a))
def total(a):
    r=z0
    for x in a: r=add(r,x)
    return r
def sign_real(u):
    a,b,c,d=u
    assert c==0 and d==-b # a+b sqrt(2)
    if not a: return (b>0)-(b<0)
    if not b or (a>0)==(b>0): return (a>0)-(a<0)
    return ((a>0)-(a<0))*((a*a>2*b*b)-(a*a<2*b*b))
def pa(x): return x.bit_count()&1
def sgn(x): return 1-2*pa(x)

def evolve(v,L,inverse=False):
    v=list(v)
    for g,j,k in (reversed(L) if inverse else L):
        a=1<<j;b=1<<k
        if g=="S": v=[mul(t,ze(-2 if inverse else 2)) if s&a else t for s,t in enumerate(v)]
        elif g=="C": v=[v[s^(b if s&a else 0)] for s in range(len(v))]
        elif g=="H":
            for s in range(len(v)):
                if not s&a:
                    w,t=v[s],v[s|a];v[s],v[s|a]=add(w,t),add(w,times(t,-1))
        else: raise ValueError(g)
    return v
def bell_label(x,z,L):
    for g,j,k in L:
        a=1<<j;b=1<<k
        if g=="S":
            if not x&a:z^=a
        elif g=="C":
            if x&a:x^=b
            if z&b:z^=a
        elif g=="H":
            if bool(x&a)!=bool(z&a):x^=a;z^=a
        else: raise ValueError(g)
    return x,z
def rank(V):
    P={}
    for x in V:
        while x:
            p=x.bit_length()
            if p in P: x^=P[p]
            else: P[p]=x;break
    return len(P)

rng=Random(953742)
stats=[0]*7
for case in range(26):
    n=3+case%3; d=1<<n
    # Weighted degree <=3 modulo 8, with nonclassical phases in many cases.
    mon=[(rng.randrange(1,9),a) for a in range(1,d) if 1<=a.bit_count()<=3]
    p=[sum((k<<(a.bit_count()-1)) for k,a in mon if s&a==a)%8 for s in range(d)]
    v=list(map(ze,p))
    B=[[ns(total(times(ze(p[s]+p[s^x]),sgn(s&z)) for s in range(d)))
        for z in range(d)] for x in range(d)]
    for x in range(d):
        assert total(B[x])==times(one,d*d)
        for _ in range(2):
            ell=rng.randrange(d)
            k=total(times(t,sgn(ell&z)) for z,t in enumerate(B[x]))
            t=total(ze(p[s]+p[s^x]-p[s^ell]-p[s^x^ell]) for s in range(d))
            assert k==times(t,d)
            stats[0]+=1

    L=[]
    for _ in range(3*n):
        g=rng.choice("HSC" if case%4 else "SC")
        j=rng.randrange(n); k=rng.randrange(n-1);L.append((g,j,k+(k>=j)))
    w=evolve(v,L)
    norm=total(map(ns,w)); h=sum(g=="H" for g,j,k in L)
    assert norm==times(one,d<<h)
    Cnorm2=(d<<h)**2
    for _ in range(2):
        M=rng.randrange(1,d-1)
        S=rng.randrange(1,d)&(d-1-M)
        U=d-1-M-S
        yy=[s for s in range(d) if (s&M)==s]
        aa=[s for s in range(d) if (s&S)==s]
        bb=[s for s in range(d) if (s&U)==s]
        dense_N=total(ns(total(mul(w[y|a|b],co(w[y|c|b])) for b in bb))
                      for y,a,c in product(yy,aa,aa))
        dense_D=total(mul(q,q) for y in yy
                      for q in [total(ns(w[y|a|b]) for a,b in product(aa,bb))])
        offset=bell_label(0,0,L)[0]
        z_cols=[(bell_label(0,1<<j,L)[0]^offset)&M for j in range(n)]
        r=rank(z_cols)
        vertical_rows=[(a,b) for a in range(n) for b in range(a)
            if pa((bell_label(0,(1<<a)|(1<<b),L)[0]&bell_label(0,(1<<a)|(1<<b),L)[1]&S)
                  ^(bell_label(0,1<<a,L)[0]&bell_label(0,1<<a,L)[1]&S)
                  ^(bell_label(0,1<<b,L)[0]&bell_label(0,1<<b,L)[1]&S)
                  ^(bell_label(0,0,L)[0]&bell_label(0,0,L)[1]&S))]
        qfun=lambda x,z: pa(bell_label(x,z,L)[0]&bell_label(x,z,L)[1]&S)
        pure=[m for m in yy if all(not pa(m&z) for z in z_cols)]
        bell_N=bell_D=coarse=z0
        for x,z in product(range(d),repeat=2):
            a,b=bell_label(x,z,L)
            if not (a&M):
                bell_N=add(bell_N,times(B[x][z],sgn(a&b&S)))
                bell_D=add(bell_D,B[x][z])
            if all(not pa(m&a) for m in pure):
                coarse=add(coarse,B[x][z])
        assert times(dense_N,d**3)==times(bell_N,Cnorm2)
        assert times(dense_D,d**3)==times(bell_D,Cnorm2)
        assert sign_real(add(times(bell_D,1<<r),times(coarse,-1)))>=0
        stats[1]+=1;stats[2]+=r==0;stats[3]+=r>0
        stats[4]+=bool(vertical_rows)
        # Explicit low-vertical-rank Fourier identity with the mixed constraint retained,
        # evaluated through only four shifted values of the input phase.
        Fw=[sum((-1)**(qfun(0,z)^pa(k&z)) for z in range(d)) for k in range(d)]
        rr=rank([sum(1<<(b if a==i else a) for a,b in vertical_rows if i in (a,b))
                 for i in range(n)])
        assert sum(bool(t) for t in Fw)==1<<rr
        test=z0
        for x in range(d):
            lin=sum((qfun(x,1<<j)^qfun(x,0)^qfun(0,1<<j)^qfun(0,0))<<j for j in range(n))
            a,_=bell_label(x,0,L)
            for k,N in enumerate(Fw):
                if not N:continue
                for m in yy:
                    ell=k^lin^sum(pa(c&m)<<j for j,c in enumerate(z_cols))
                    q=qfun(x,0)^qfun(0,0)^pa(m&a)
                    w4=total(ze(p[s]+p[s^x]-p[s^ell]-p[s^x^ell]) for s in range(d))
                    test=add(test,times(w4,N*(-1)**q))
        assert test==times(bell_N,len(yy))
        stats[5]+=1
        # Remove the full pure-diagonal flag subgroup, then expand one representative
        # of each residual Pauli coset on the unnormalized restricted input.
        y=rng.choice(yy)
        W0=[t if (j&M)==y else z0 for j,t in enumerate(w)]
        yesbit=((d-1-M)&-(d-1-M))
        dense_q=total(map(ns,W0))
        dense_s=total(times(ns(t),sgn(j&yesbit)) for j,t in enumerate(W0))
        def ob(c,u):
            Uw=evolve(u,L)
            return evolve([times(t,sgn(j&c)) for j,t in enumerate(Uw)],L,inverse=True)
        active=list(range(d))
        for m in pure:
            if not m: continue
            keep=[]
            for j in active:
                e=[z0]*d;e[j]=one
                t=ob(m,e)
                assert all(a==z0 for k,a in enumerate(t) if k!=j)
                if t[j]==times(one,(1<<h)*sgn(y&m)):keep.append(j)
            active=keep
        v0=[t if j in set(active) else z0 for j,t in enumerate(v)]
        reps=[]
        for c in yy:
            if c not in {a^b for a,b in product(reps,pure)}:reps.append(c)
        assert len(reps)==1<<r
        for pchar,dens in [(0,dense_q),(yesbit,dense_s)]:
            q=total(times(total(mul(co(a),b) for a,b in zip(v0,ob(pchar^c,v0))),sgn(y&c))
                    for c in reps)
            assert q==times(dens,1<<r)
            stats[6]+=1

assert stats[1]==stats[5]==52 and stats[6]==104 and stats[2]>0 and stats[3]>0 and stats[4]>0
print("PASS exact characters / collisions / r=0 / r>0 / vertical nonzero / expansions / branch numerators:",*stats)
