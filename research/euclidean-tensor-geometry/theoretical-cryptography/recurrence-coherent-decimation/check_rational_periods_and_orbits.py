#!/usr/bin/env python3
"""Rational-period exact support tests and general affine cyclotomic orbit checks."""
from itertools import combinations
from math import gcd,lcm,prod
from random import Random

P=1009

def primes(n):
    a=[];d=2
    while d*d<=n:
        if n%d==0:
            a.append(d)
            while n%d==0:n//=d
        d+=1
    return a+([n] if n>1 else [])

def divs(n):
    return [u for u in range(1,n+1) if n%u==0]

def poly_mul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return c

def exact_div(a,b):
    a=a[:]
    r=[0]*(len(a)-len(b)+1)
    for i in range(len(r)-1,-1,-1):
        x=a[i+len(b)-1]
        r[i]=x
        for j,y in enumerate(b):a[i+j]-=x*y
    assert not any(a)
    return r

def cyclo(L):
    q={}
    for d in divs(L):
        s=[-1]+[0]*(d-1)+[1]
        for e,f in q.items():
            if d%e==0:s=exact_div(s,f)
        q[d]=s
    return q

def minhits(S,mode):
    ps=sorted(set(q for s in S for q in primes(s)))
    cand=[]
    for j in range(len(ps)+1):
        for js in combinations(ps,j):
            if all(any(s%q==0 for q in js) for s in S):
                z=prod((q-1) if q>2 else (2 if mode==0 else 1) for q in js)
                cand.append((z,js))
    return min(cand) if cand else (None,())

def row_rank(rows):
    m={}
    for r0 in rows:
        r=list(r0)
        for j,x in enumerate(r):
            if x:
                if j not in m:
                    m[j]=tuple(v*pow(x,-1,P)%P for v in r)
                    break
                for k in range(j,len(r)):r[k]=(r[k]-x*m[j][k])%P
    return len(m)

def tested_rows(q,L,read):
    m=len(q)-1
    rows=[tuple(int(i==j) for j in range(m)) for i in range(m)]
    for i in range(m,L):
        rows.append(tuple(-sum(q[k]*rows[i-m+k][j] for k in range(m))%P for j in range(m)))
    return row_rank(rows[i] for i in read)

def bm_order(seq):
    c=[1]+[0]*len(seq); b=c[:]
    L,g,z=0,1,1
    for i,Y in enumerate(seq):
        d=(Y+sum(c[j]*seq[i-j] for j in range(1,L+1)))%P
        if d==0:z+=1;continue
        old=c[:]
        r=d*pow(g,-1,P)%P
        for j in range(len(c)-z):c[j+z]=(c[j+z]-r*b[j])%P
        if 2*L<=i:
            L=i+1-L
            b=old
            g=d
            z=1
        else:z+=1
    return L

def odd_sequence(js,n):
    return prod(q*(int((n+1)%q==0)-int((n+2)%q==0)) for q in js if q>2)

def rational_checks():
    sets=[[2],[4],[5],[7],[2,3],[5,7],[4,6,9],[6,10,15],[9,25,15],[4,10,20],
          [2,3,5],[15,21,35],[3,5,7],[5,9,15],[1,12],[2,6,10],[4,25,2]]
    panels=orders=zero_test=pair_test=0
    for S in sets:
        L=lcm(*S)
        q=cyclo(L)
        read=[n for n in range(L) if any(n%s==0 for s in S)]
        z,J=minhits(S,0)
        a,T=minhits(S,1)
        def prodpoly(ids):
            z=[1]
            for i in ids:z=poly_mul(z,q[i])
            return z
        ks=tuple(q)
        for j in range(1,len(ks)+1):
            for ids in combinations(ks,j):
                d=sum(len(q[i])-1 for i in ids)
                if z is None or d<z:
                    assert tested_rows(prodpoly(ids),L,read)==d
                    zero_test+=1
        ids=[i for i in ks if a is None or len(q[i])-1<a]
        d=sum(len(q[i])-1 for i in ids)
        if d:
            assert tested_rows(prodpoly(ids),L,read)==d
            pair_test+=1
        panels+=1
        if z is None:continue
        v=[odd_sequence(J,n)*(1-(-1)**n if 2 in J else 1) for n in range(L)]
        x=[odd_sequence(T,n) for n in range(L)]
        y=[(-1)**n*x[n] if 2 in T else 0 for n in range(L)]
        assert all(v[n]==0 and x[n]==y[n] for n in read)
        assert any(xi!=yi for xi,yi in zip(x,y))
        assert bm_order(v+v)==z
        assert max(bm_order(x+x),bm_order(y+y))==a
        orders+=2
    return panels,zero_test,pair_test,orders

def close(gens,L):
    # Composition g∘h.
    q=[(1,0)];u=set(q)
    for a,b in q:
        for c,d in gens:
            v=(a*c%L,(a*d+b)%L)
            if v not in u:
                u.add(v);q.append(v)
    return q

def affine_checks():
    rng=Random(832440)
    panels=selected=orbit_tests=paired=0
    for L in (30,60,45,84,105):
        qs=primes(L)
        Q={}
        for q in qs:
            u=L;v=1
            while u%q==0:u//=q;v*=q
            Q[q]=v
        units=[a for a in range(1,L) if gcd(a,L)==1]
        for z in range(32):
            H=close([(rng.choice(units),rng.randrange(L)) for i in range(z%4)],L)
            Ts={q for q in qs if any(a==1 and t%Q[q] for a,t in H)}
            for mask in range(1,1<<len(qs)):
                J=[q for j,q in enumerate(qs) if mask>>j&1]
                J0=[q for q in J if q>2 and q not in Ts]
                M0={tuple(a%q for q in J0) for a,t in H}
                anchors={}
                for q in J0:
                    u=next(((a,t) for a,t in H if a%q!=1),None)
                    if u:
                        a,t=u
                        Z=(pow(1-a,-1,Q[q])*t)%Q[q]
                        assert all((aa*Z+tt)%Q[q]==Z for aa,tt in H)
                        anchors[q]=Z
                x=next(x for x in range(L) if all(x%Q[q]!=Z for q,Z in anchors.items()))
                r={tuple((a*x+t)%Q[q] for q in J) for a,t in H}
                base=len(M0)*prod(q for q in J if q in Ts and q>2)
                assert len(r)>=base
                orbit_tests+=len(r)
                if 2 in J:
                    if 2 in Ts:
                        assert len(r)>=2*base
                    else:
                        xx=(x+L//Q[2])%L
                        ss={tuple((a*xx+t)%Q[q] for q in J) for a,t in H}
                        assert len(r|ss)>=2*base
                    paired+=1
                selected+=1
            panels+=1
    return panels,selected,orbit_tests,paired

if __name__=="__main__":
    print("Rational period panels / excluded zero-supports / pair bounds / attained orders:",*rational_checks())
    print("Affine groups / selected coordinate sets / orbit projections / extra-2 tests:",*affine_checks())
