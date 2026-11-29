#!/usr/bin/env python3
"""Exact replay for FactorQuaternionExponentialStability.md."""
from fractions import Fraction as F
from itertools import combinations, product
from random import Random

if not __debug__:
    raise RuntimeError("Run in ordinary mode, not with -O")

GI0=(0,0)


def ga(x,y):
    return x[0]+y[0],x[1]+y[1]


def gm(x,y):
    return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]


def add(a,b,sgn=1):
    r=dict(a)
    for k,(x,y) in b.items():
        r[k]=ga(r.get(k,GI0),(sgn*x,sgn*y))
        if r[k]==GI0:
            del r[k]
    return r


def scale(a,z):
    return {k:gm(x,z) for k,x in a.items()} if z!=GI0 else {}


def mul(a,b):
    r={}
    for i,x in a.items():
        for j,y in b.items():
            k=tuple(u+v for u,v in zip(i,j))
            r[k]=ga(r.get(k,GI0),gm(x,y))
    return {k:v for k,v in r.items() if v!=GI0}


def diff(p,i):
    return {k:(-y*k[i],x*k[i]) for k,(x,y) in p.items() if k[i]}


def dot_poly(a,b):
    r={}
    for x,y in zip(a,b):
        r=add(r,mul(x,y))
    return r


def cross_poly(a,b):
    return tuple(add(mul(a[i],b[j]),mul(a[j],b[i]),-1)
                 for i,j in ((1,2),(2,0),(0,1)))


def im_conj_prod(a,b):
    x=a[1:]
    y=b[1:]
    return tuple(add(add(mul(a[0],y[i]),mul(b[0],x[i]),-1),z,-1)
                 for i,z in enumerate(cross_poly(x,y)))


def allowed(p,v):
    return all(all(k%2==0 and abs(k)<=v for k in ix) for ix in p)


def degree_replay():
    rng=Random(28120261129)
    tests=0
    for n in range(2,5):
        for _ in range(4):
            exps=[x for x in product((-1,1),repeat=n) if x[0]==1]
            fs=[]
            for _ in range(4):
                d={}
                for x in exps:
                    a,b=rng.randint(-3,3),rng.randint(-3,3)
                    if a or b:
                        d[x]=(a,b)
                        d[tuple(-v for v in x)]=(a,-b)
                fs.append(d)
            g=dot_poly(fs,fs)
            gs=[diff(g,j) for j in range(n)]
            ms=[im_conj_prod(fs,[diff(x,j) for x in fs]) for j in range(n)]
            assert allowed(g,2)
            assert all(allowed(a,2) for m in ms for a in m)
            deriv=[[tuple(add(mul(g,diff(a,i)),mul(gs[i],a),-1)
                          for a in ms[j]) for j in range(n)] for i in range(n)]
            for i,j in combinations(range(n),2):
                ni,nj=deriv[i][j],deriv[j][i]
                assert all(allowed(a,4) for a in ni+nj)
                assert allowed(dot_poly(ni,ni),8) and allowed(dot_poly(nj,nj),8)
                assert tuple(add(y,x,-1) for x,y in zip(ni,nj))==tuple(
                    scale(a,(2,0)) for a in cross_poly(ms[i],ms[j]))
                tests+=1
    return tests


def tournament_replay():
    count=edges_checked=0
    for n in range(1,7):
        pairs=tuple(combinations(range(n),2))
        for mask in range(1<<len(pairs)):
            out=[0]*n
            for j,(a,b) in enumerate(pairs):
                if mask>>j&1:
                    out[a]|=1<<b
                else:
                    out[b]|=1<<a
            order=sorted(range(n),key=lambda i:(-out[i].bit_count(),i))
            rank={i:r for r,i in enumerate(order)}
            for i in range(n):
                for j in range(n):
                    if out[i]>>j&1:
                        # Out-neighbors of j that also point into i.
                        triangles=out[j] & ~out[i]
                        if rank[i]>rank[j]:
                            assert triangles
                        if not triangles:
                            assert out[i].bit_count()>out[j].bit_count()
                        edges_checked+=1
            count+=1
    return count,edges_checked


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def cross(x,y):
    return tuple(x[i]*y[j]-x[j]*y[i] for i,j in ((1,2),(2,0),(0,1)))


def quarter_turn_replay():
    rng=Random(281009)
    for _ in range(420):
        x=tuple(F(rng.randint(-6,6),rng.randint(1,5)) for _ in range(3))
        i=rng.randrange(3)
        u=tuple(F(j==i) for j in range(3))
        N=tuple(F(rng.randint(-8,8)) if j!=i else F(0) for j in range(3))
        assert dot(u,N)==0
        y=tuple(a+dot(u,x)*v for a,v in zip(cross(u,x),u))
        assert dot(y,y)==dot(x,x)
        assert dot(x,N)**2+dot(y,N)**2<=dot(x,x)*dot(N,N)
        a,b=cross(x,N),cross(y,N)
        assert dot(a,a)+dot(b,b)>=dot(x,x)*dot(N,N)
    return 420


if __name__=="__main__":
    d=degree_replay()
    t,e=tournament_replay()
    q=quarter_turn_replay()
    print("PASS",d,"exact Laurent-degree/Maurer--Cartan checks;",
          t,"tournaments;",e,"oriented edges;",q,"quarter-turn checks")
