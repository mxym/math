#!/usr/bin/env python3
"""Check paired transfer, extrema and overlap with circular cancellation."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import factorial,prod

def le(a,b): return all(x<=y for x,y in zip(a,b))

@lru_cache(None)
def g(q,k):
    return prod((1-F(1,q**j) for j in range(1,k+1)),start=F(1))

def setup(n,A):
    vs=tuple(product(*(range(k+1) for k in n)))
    zero=(0,)*len(n)
    sig={b:tuple(sum(n[u]-b[u] for u,ww in A if ww==v) for v in range(len(n))) for b in vs}
    def f(a,b): return sum(c*(k-c+s) for c,k,s in zip(a,n,sig[b]))
    X=tuple((a,b) for a in vs for b in vs if le(b,a) and le(a,sig[b]) and le(b,sig[a]))
    shape={x:tuple(y for y in X if le(x[1],y[1]) and le(y[0],x[0])) for x in X}
    H={x:f(*x)+f(*x[::-1]) for x in X}
    C={x:tuple(c for c in vs if le(x[1],c) and le(c,x[0]) and le(c,sig[c])) for x in X}
    assert all(C.values())
    return vs,zero,sig,f,X,shape,H,C

def whole(n,A,q,L):
    vs,zero,s,f,X,shape,H,C=setup(n,A)
    def rec(a,i):
        if i==0:
            return [()]
        return [(b,)+tail for b in vs if le(b,a) for tail in rec(b,i-1)]
    tot=F(0);d=-1
    for profile in rec(n,L):
        mirror=profile[::-1]
        if not all(le(a,s[b]) for a,b in zip(profile,mirror)):continue
        e=sum(f(a,b) for a,b in zip(profile,mirror))
        vals=(profile+(zero,))[1:]
        w=prod(g(q,j)/g(q,j-i) for j,i in zip(n,profile[0]))
        for a,b,c in zip(profile,mirror,vals):
            for ai,si,ci in zip(a,s[b],c):
                w*=g(q,si-ci)/g(q,si-ai)/g(q,ai-ci)
        tot+=w*q**e
        d=max(d,e)
    return tot,d

def pair_transfer(n,A,q):
    vs,z,s,F0,X,shape,H,C=setup(n,A)
    def p(a,c,b):
        return prod(g(q,ss-ci)/g(q,ss-ai)/g(q,ai-ci) for ai,ci,ss in zip(a,c,s[b]))
    base={x:q**H[x]*p(x[1],z,x[0])*prod(g(q,j)/g(q,j-i) for j,i in zip(n,x[0])) for x in X}
    v0={x:p(x[0],x[1],x[1]) for x in X}
    v1={x:sum(q**F0(c,c)*p(x[0],c,x[1])*p(c,x[1],c) for c in C[x]) for x in X}
    K={x:{y:q**H[y]*p(x[0],y[0],x[1])*p(y[1],x[1],y[0]) for y in shape[x]} for x in X}
    assert all(K[x][x]==q**H[x] for x in X)
    vals=(v0,v1); hlam=max(H.values());lam=q**hlam
    @lru_cache(None)
    def maxcrit(x):
        return int(H[x]==hlam)+max((maxcrit(y) for y in shape[x] if y!=x),default=0)
    beta=max(maxcrit(x) for x in X)-1
    def lead(b):
        # Sum of leading pole numerators by splitting on the *first* state,
        # with any later strict changes accounted for by a two-variable DP.
        @lru_cache(None)
        def rec(x,k):
            c=int(H[x]==hlam)
            if k<c:return F(0)
            a=F(vals[b][x]) if k==c else F(0)
            a+=sum(F(K[x][y],lam)*rec(y,k-c) for y in shape[x] if y!=x)
            return a/(1-F(q**H[x],lam)) if not c else a
        return sum(base[x]*rec(x,beta+1) for x in X)/(lam*factorial(beta))
    @lru_cache(None)
    def rec(b,x,t):
        if t==0:return vals[b][x]
        return sum(w*rec(b,y,t-1) for y,w in K[x].items())
    return (lambda b,m:sum(base[x]*rec(b,x,m-1) for x in X)),lead,hlam,beta

@lru_cache(None)
def circstates(n):
    s=set()
    for r in product(*(range(k+1) for k in n)):
        h=tuple(k-r[i]-r[i-1] for i,k in enumerate(n))
        if min(h)>=0:s.add(h)
    return s

def circmeasure(n):
    s=sum(k*k for k in n)
    def e(x):return sum((u-x[i-1])**2 for i,u in enumerate(x))//2
    d=min(map(e,circstates(n)))
    @lru_cache(None)
    def cc(x):
        return int(e(x)==d)+max((cc(y) for y in circstates(x) if y!=x),default=0)
    return s-d,cc(n)-1

def main():
    nn=cc=ll=0
    fixtures=(
       ((1,1),((0,1),)),
       ((1,),((0,0),)),
       ((2,),((0,0),(0,0))),
       ((2,2),((0,1),(0,1),(1,0))),
       ((2,1,1),((0,1),(1,2),(1,0),(2,1))),
       ((1,1,1),((0,0),(0,1),(1,2))),
       ((1,1,1,1),((0,1),(1,2),(1,3))),
       ((1,2,2),((0,1),(1,2),(2,0))),
    )
    for n,A in fixtures:
        _,_,_,f,X,shape,H,C=setup(n,A)
        for q in (2,3):
            exact,a,h,k=pair_transfer(n,A,q)
            for m in range(1,4):
                for b in (0,1):
                    value,dim=whole(n,A,q,2*m+b)
                    jd=max(m*H[x]+(max(f(c,c) for c in C[x]) if b else 0) for x in X)
                    assert value==exact(b,m) and jd==dim
                    nn+=1
            for b in (0,1):
                t=85
                ratio=exact(b,t)/(q**(h*t)*t**k*a(b))
                assert abs(ratio-1)<F(1,5)
                ll+=1
    for p in range(1,5):
        A=tuple((v,(v+1)%p) for v in range(p))
        for n in product(range(4 if p<=3 else 3),repeat=p):
            _,_,_,_,X,shape,H,_=setup(n,A)
            h=max(H.values())
            @lru_cache(None)
            def c(x):
                return int(H[x]==h)+max((c(y) for y in shape[x] if y!=x),default=0)
            assert circmeasure(n)==(h,max(map(c,X))-1)
            cc+=1
    for n in range(10):
        for loops in range(1,8):
            _,_,_,_,X,_,H,_=setup((n,),((0,0),)*loops)
            assert max(H.values())==loops*n*n
            if loops>1: assert [x for x in X if H[x]==loops*n*n]==[((n,),(0,))]
    print("Whole-type vs paired count/jet cases / circular extrema identities / leading checks / loop maxima:",nn,cc,ll,70)

if __name__=="__main__":main()
