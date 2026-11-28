#!/usr/bin/env python3
"""Exact signed-gauge and backwards-Clifford checks."""
from itertools import combinations
from random import Random

if not __debug__:
    raise RuntimeError("use normal Python")
O=(1,0)
I=(0,1)
def gadd(a,b):return a[0]+b[0],a[1]+b[1]
def gsum(L):
    v=(0,0)
    for x in L:v=gadd(v,x)
    return v
def gm(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def gc(a):return a[0],-a[1]
def gs(a,s):return a[0]*s,a[1]*s
ip=[(1,0),(0,1),(-1,0),(0,-1)]

def par(x):return x.bit_count()&1
def positions(x):
    while x:
        b=x&-x
        yield b
        x^=b
def p_add(P,i,v):
    t=(P.get(i,0)+v)%4
    if t:P[i]=t
    elif i in P:del P[i]
def par_poly(u,c):
    P={0:c}
    for v in positions(u):P[v]=1-2*c
    for a,b in combinations(positions(u),2):P[a|b]=2
    return P
def phaseval(P,z):return sum(x for a,x in P.items() if a&z==a)%4
def subst(P,k,c,x):
    T={}
    for u,a in P.items():
        if u&k:
            for v,z in par_poly(x,c).items():p_add(T,(u^k)|v,a*z)
        else:p_add(T,u,a)
    assert all(u.bit_count()<=2 and (u.bit_count()<2 or a%2==0) for u,a in T.items())
    return T
def gauss(P,use):
    if not use:return ip[P.get(0,0)%4]
    z=next((k for k in positions(use) if P.get(k,0)%2),use&-use)
    a=P.get(z,0)%4
    u=sum(w^z for w,v in P.items() if w&z and w!=z and v%4==2)
    Q={w:v for w,v in P.items() if not(w&z)}
    use^=z
    if a%2:
        for w,c in par_poly(u,0).items():p_add(Q,w,-a*c)
        return gm(gadd(O,ip[a]),gauss(Q,use))
    if not u:
        return gs(gauss(Q,use),2) if a==0 else (0,0)
    k=u&-u
    return gs(gauss(subst(Q,k,a//2,u^k),use^k),2)

def path(n,gates,x,y):
    w=[(0,(x>>i)&1) for i in range(n)]
    P={};h=0
    for g,a,b in gates:
        x0,c=w[a]
        if g=='H':
            j=1<<h;h+=1
            for d,e in par_poly(x0,c).items():p_add(P,d|j,2*e)
            w[a]=(j,0)
        elif g=='S':
            for d,e in par_poly(x0,c).items():p_add(P,d,e)
        elif g=='X':w[a]=(x0,c^1)
        else:
            v,k=w[b];w[b]=(v^x0,k^c)
    use=(1<<h)-1
    eq=[(a,c^((y>>j)&1)) for j,(a,c) in enumerate(w)]
    while eq:
        a,c=eq.pop()
        if not a:
            if c:return (0,0)
            continue
        k=a&-a;u=a^k
        eq=[(v^a,d^c) if v&k else (v,d) for v,d in eq]
        P=subst(P,k,c,u);use^=k
    return gauss(P,use)

def dense(n,gates,x):
    v=[(0,0)]*(1<<n);v[x]=O
    for g,a,b in gates:
        if g=='H':
            v=[gadd(v[y&~(1<<a)],gs(v[y|(1<<a)],(-1 if y>>a&1 else 1)))
               for y in range(1<<n)]
        elif g=='S': v=[gm(z,ip[(i>>a)&1]) for i,z in enumerate(v)]
        elif g=='X': v=[v[j^(1<<a)] for j in range(1<<n)]
        else:v=[v[j^((1<<b) if j>>a&1 else 0)] for j in range(1<<n)]
    return v

rng=Random(112818)
gausses=paths=gauges=0
for t in range(120):
    n=1+t%9
    P={0:rng.randrange(4)}
    for i in range(n):
        P[1<<i]=rng.randrange(4)
        for j in range(i):P[(1<<i)|(1<<j)]=2*rng.randrange(2)
    assert gauss(P,(1<<n)-1)==gsum(ip[phaseval(P,x)] for x in range(1<<n))
    gausses+=1
for t in range(80):
    n=2+t%3;q=1<<n
    gates=[]
    for _ in range(18):
        g=rng.choice(("H","S","X","CX"))
        a,b=rng.sample(range(n),2)
        gates.append((g,a,b))
    M=[dense(n,gates,x) for x in range(q)]
    for _ in range(9):
        x=rng.randrange(q);y=rng.randrange(q)
        assert path(n,gates,x,y)==M[x][y]
        paths+=1
    a=[(rng.randrange(-3,4),rng.randrange(-3,4)) for _ in range(q)]
    b=[(rng.randrange(-3,4),rng.randrange(-3,4)) for _ in range(q)]
    amp=gsum(gm(gm(a[x],gc(b[y])),M[x][y]) for x in range(q) for y in range(q))
    w,v=next((x,y) for x in range(q) for y in range(q) if M[x][y]!=(0,0))
    gauge=rng.choice(ip)
    tree=[[gm(gauge,coef) for coef in row] for row in M]
    want=path(n,gates,w,v)
    correction=next(z for z in ip if gm(z,tree[w][v])==want)
    alt=gsum(gm(gm(a[x],gc(b[y])),tree[x][y]) for x in range(q) for y in range(q))
    assert gm(alt,correction)==amp
    gauges+=1

conjugations=0
for t in range(130):
    n=2+t%6
    D={0:rng.randrange(8)}
    for i in range(n):
        D[1<<i]=rng.randrange(8)
        for j in range(i):
            D[(1<<i)|(1<<j)]=4*rng.randrange(2)
            for k in range(j):D[(1<<i)|(1<<j)|(1<<k)]=4*rng.randrange(2)
    f=lambda x: sum(c for a,c in D.items() if x&a==a)%8
    a,b=rng.randrange(1<<n),rng.randrange(1<<n)
    g=lambda x: (4*par(b&x)+f(x)-f(x^a))%8
    h=g(0)
    lin=[(g(1<<i)-h)%8 for i in range(n)]
    quad={(1<<i)|(1<<j):(g((1<<i)|(1<<j))-h-lin[i]-lin[j])%8
          for i in range(n) for j in range(i)}
    assert all(c%2==0 for c in lin) and all(c%4==0 for c in quad.values())
    for x in range(1<<n):
        assert g(x)==(h+sum(c for i,c in enumerate(lin) if x>>i&1)+
                      sum(c for m,c in quad.items() if x&m==m))%8
    conjugations+=1
assert (gausses,paths,gauges,conjugations)==(120,720,80,130)
print("PASS",gausses,"exact quadratic sums;",paths,"phase-aware endpoints;",
      gauges,"root gauge calibrations;",conjugations,"third-level diagonal conjugations")
