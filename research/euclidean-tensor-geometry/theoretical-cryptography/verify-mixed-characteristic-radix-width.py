#!/usr/bin/env python3
"""Synthetic finite checks for mixed-characteristic radix interfaces."""
from collections import defaultdict
from functools import lru_cache
from itertools import product
from math import comb,prod
from random import Random

def add(a,b,q):
    return tuple((x+y)%q for x,y in zip(a,b))
def scalar(a,b,q):
    return tuple(x*b%q for x in a)
def mul(a,b,q,n):
    c=[0]*n
    for i,x in enumerate(a):
        for j,y in enumerate(b[:max(0,n-i)]):
            c[i+j]=(c[i+j]+x*y)%q
    return tuple(c)
def powpoly(a,b,q,n):
    f=(1,)+(0,)*(n-1)
    while b:
        if b&1:f=mul(f,a,q,n)
        a=mul(a,a,q,n)
        b//=2
    return f

def xpow(a,n,q,r):
    return tuple((comb(n,j)*pow(a,n-j,q))%q if j<=n else 0 for j in range(r))

def grade_tables(p,e,N,r,a):
    q=p**e
    levels=[]
    P=1
    c=0
    while P<=N:
        X=[xpow(a,j,q,r) for j in range(P)]
        y=list(xpow(a,P,q,r));y[0]=0;y=tuple(y)
        ps=[powpoly(y,b,q,r) for b in range(N//P)]
        E=[mul(X[j],ps[b],q,r) for b in range(N//P) for j in range(P)]
        for j,v in enumerate(E[:r]):
            assert v[j]==1 and not any(v[j+1:])
        k=r//P
        for j in range(P):
            for b in range(k,N//P):
                v=E[b*P+j]
                assert all(x%min(q,p**(b-k))==0 for x in v)
                v=tuple(v)
                for k2 in range(r-1,-1,-1):
                    t=v[k2]
                    assert t%min(q,p**max(0,b-k2//P))==0
                    v=add(v,scalar(E[k2],-t,q),q)
                assert not any(v)
                c+=1
        levels.append((P,E))
        P*=p
    return levels,c

def span(vecs,q,r):
    e=(0,)*r
    vs={e}
    for v in vecs:
        xs=[scalar(v,a,q) for a in range(q)]
        vs={add(x,y,q) for x in vs for y in xs}
    return vs

def cut_check(p,e,N,r,a):
    q=p**e
    levels,c=grade_tables(p,e,N,r,a)
    cols=[xpow(a,i,q,r) for i in range(N)]
    paths={}
    count=0
    for P,E in levels:
        k=r//P
        for j in range(P):
            J=list(range(j,N,P));C=[i for i in range(N) if i%P!=j]
            A=span([cols[i] for i in J],q,r)
            B=span([cols[i] for i in C],q,r)
            inter=A&B
            D=[scalar(E[(k-t)*P+j],p**t,q) for t in range(1,min(k,e-1)+1)]
            H=[E[b*P+j] for b in range(k,min(k+e,N//P))]
            cover=span(D+H,q,r)
            assert inter<=cover and len(cover)<=p**(e*e)
            paths[P,j]=inter
            count+=1
    return cols,paths,count,c

def dp_check(p,e,N,r,a,seed):
    rng=Random(seed)
    q=p**e
    cols,cs,count,c=cut_check(p,e,N,r,a)
    rows=[[(0,rng.randrange(1,6)),(x,rng.randrange(1,6))]
          for x in (rng.randrange(1,q) for _ in range(N))]
    law=defaultdict(int)
    for draws in product(*rows):
        z=(0,)*r
        for v,(x,pw) in zip(cols,draws):z=add(z,scalar(v,x,q),q)
        law[z]+=prod(w for x,w in draws)
    for coeff in [tuple(rng.randrange(q) for _ in range(r)) for _ in range(9)]:
        # c is supplied in the X-basis, so translations are known in advance.
        z=(0,)*r
        for i,w in enumerate(coeff):z=add(z,scalar(cols[i],w,q),q)
        def go(P,j):
            off=(0,)*r
            for i in range(j,r,P):off=add(off,scalar(cols[i],coeff[i],q),q)
            ok={add(t,off,q) for t in cs[P,j]}
            out=defaultdict(int)
            if P==N:
                for x,w in rows[j]:
                    ss=scalar(cols[j],x,q)
                    if ss in ok:out[ss]+=w
                return out
            children=[go(P*p,j+k*P) for k in range(p)]
            for dd in product(*(list(a.items()) for a in children)):
                zz=(0,)*r
                for u,w in dd:zz=add(zz,u,q)
                if zz in ok:out[zz]+=prod(w for u,w in dd)
            return out
        assert go(1,0)[z]==law[z]
    return count,9

def check_barrier():
    ct=0
    for r in (3,5,7,9):
        q=4
        N=1
        while N<2*r:N*=2
        cols=[]
        for i in range(N):
            b,l=divmod(i,r)
            cols.append(tuple(pow(-2,b,q) if j==l else 0 for j in range(r)))
        a=span(cols[::2],q,r); b=span(cols[1::2],q,r)
        assert (a&b)==set(product((0,2),repeat=r))
        ct+=1
    return ct

def ptrim(a):
    while len(a)>1 and a[-1]==0:a.pop()
    return a
def rem(a,f,q):
    a=list(a)
    for i in range(len(a)-1,len(f)-2,-1):
        x=a[i]
        for j,c in enumerate(f):a[i-len(f)+1+j]=(a[i-len(f)+1+j]-x*c)%q
    return tuple((a+[0]*(len(f)-1))[:len(f)-1])
def gmul(a,b,q):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):r[i+j]=(r[i+j]+x*y)%q
    return tuple(r)
def spow(a,n,f,q):
    r=(1,)+(0,)*(len(f)-2)
    while n:
        if n&1:r=rem(gmul(r,a,q),f,q)
        a=rem(gmul(a,a,q),f,q)
        n//=2
    return r
def block_val(poly,f,q,r):
    a=rem((0,1),f,q)
    d=len(f)-1
    V=[(0,)*d for _ in range(r)]
    for j,c in enumerate(poly):
        for k in range(min(j,r-1)+1):
            y=scalar(spow(a,j-k,f,q),c*comb(j,k),q)
            V[k]=add(V[k],y,q)
    return V
def check_center():
    ct=0
    for p,e,f in ((2,2,(1,1,1)),(2,3,(1,3,1)),(3,2,(2,1,1)),(2,2,(0,3,1))):
        q=p**e
        for r in (1,2,3):
            fr=(1,)
            V=[]
            for b in range(r+1):
                for j in range(len(f)-1):
                    coeff=block_val((0,)*j+fr,f,q,r)
                    assert all(not any(v) for v in coeff[:min(b,r)])
                    if b<r:V.append(coeff[b])
                fr=gmul(fr,f,q)
            d=len(f)-1
            for b in range(r):
                # The leading coefficients of the component block are a basis mod p.
                qcols=[tuple(x%p for x in v) for v in V[b*d:b*d+d]]
                assert len(span(qcols,p,d))==p**d
                ct+=1
    return ct

if __name__=="__main__":
    c=0
    for p,e,N in ((2,1,16),(2,2,16),(2,3,16),(2,4,16),(3,2,27),(3,3,27)):
        for r in range(1,N+1):
            for a in (0,1,2,p):
                c+=grade_tables(p,e,N,r,a)[1]
    small=[dp_check(p,e,N,r,a,7+r+a) for p,e,N in ((2,2,8),(2,3,8),(3,2,3))
           for r in range(1,min(N,4)+1) for a in (0,1,2)]
    print("PASS graded rows, cut interfaces, exact DP, parity barrier, centered blocks:",
          c,sum(x for x,y in small),sum(y for x,y in small),check_barrier(),check_center())
