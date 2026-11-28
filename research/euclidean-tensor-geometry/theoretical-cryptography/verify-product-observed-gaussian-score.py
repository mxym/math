#!/usr/bin/env python3
"""Synthetic finite checks for the independent-block likelihood identities."""
from fractions import Fraction as Q
from itertools import product
from math import asin, cos, erf, exp, lgamma, log, log1p, pi, sin, sqrt
from random import Random


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def ld_inv(A):
    n=len(A)
    H=[list(x)+[float(i==j) for j in range(n)] for i,x in enumerate(A)]
    ld=0.
    for i in range(n):
        p=H[i][i]
        assert p>0
        ld+=log(p)
        H[i]=[x/p for x in H[i]]
        for j in range(n):
            if i!=j:
                t=H[j][i]
                H[j]=[x-t*y for x,y in zip(H[j],H[i])]
    return ld,[x[n:] for x in H]


def case(A,B,u,v,ids,s):
    n=len(ids)
    X=[[(i==j)+s*float(A[i][j]) for j in ids] for i in ids]
    Z=[[(i==j)+s*float(B[i][j]) for j in ids] for i in ids]
    u=[s*float(u[i]) for i in ids]
    v=[s*float(v[i]) for i in ids]
    lx,xi=ld_inv(X)
    lz,zi=ld_inv(Z)
    h=[dot(row,u) for row in xi]
    k=[dot(row,v) for row in zi]
    R=[[xi[i][j]+zi[i][j]-(i==j) for j in range(n)] for i in range(n)]
    lr,ri=ld_inv(R)
    f=[a+b for a,b in zip(h,k)]
    return exp((-lx-lz-lr+dot(f,[dot(row,f) for row in ri])-dot(u,h)-dot(v,k))/2)


def erasure_check():
    rs=Random(411)
    def sym(n):
        A=[[Q(0)]*n for _ in range(n)]
        for i in range(n):
            for j in range(i+1):
                A[i][j]=A[j][i]=Q(rs.randint(-4,4),10)
        return A
    cnt=0
    for tr in range(30):
        n=5
        A,B=sym(n),sym(n)
        u=[Q(rs.randint(-2,2),6) for _ in range(n)]
        v=[Q(rs.randint(-2,2),6) for _ in range(n)]
        reps=(0,0,1,1,2)
        p=[rs.choice((Q(1,5),Q(2,3),Q(4,5),Q(0),Q(1))) for _ in range(3)]
        w=lambda i,j:p[reps[i]] if reps[i]==reps[j] else p[reps[i]]*p[reps[j]]
        K=sum(p[reps[i]]*u[i]*v[i] for i in range(n)) \
             +sum(Q(1,2)*w(i,j)*A[i][j]*B[i][j] for i,j in product(range(n),repeat=2))
        one=Q(0)
        moments={k:0. for k in (256,1024,4096)}
        for mask in product((0,1),repeat=3):
            ids=[i for i in range(n) if mask[reps[i]]]
            M=Q(1)
            for x,show in zip(p,mask):
                M*=x if show else 1-x
            if M:
                # Conditional Gaussian cross-covariance of replicas is the
                # identity on the retained blocks and zero otherwise.
                one+=M*(sum(u[i]*v[i] for i in ids)+
                        sum(Q(1,2)*A[i][j]*B[i][j] for i in ids for j in ids))
                for k in moments:
                    moments[k]+=float(M)*case(A,B,u,v,ids,1/sqrt(k))
                cnt+=1
        assert one==K
        for k,L2 in moments.items():
            assert abs(k*log(L2)-float(K))<3/sqrt(k)
    return cnt


def sign_binomial_tv(k,c):
    a=c/sqrt(k)
    rho=2*asin(a)/pi
    out=0.
    for j in range(k+1):
        w=exp(lgamma(k+1)-lgamma(j+1)-lgamma(k-j+1)-k*log(2))
        lr=j*log1p(rho)+(k-j)*log1p(-rho)
        out+=w*abs(exp(lr)-1)
    return .5*out


def pair_check():
    rows=0
    for a,b in product((-.32,-.12,.03,.22),repeat=2):
        A=[[0,a],[a,0]]
        z=[0,0]
        def inner(s):
            return case(A,[[0,s],[s,0]],z,z,[0,1],1.)
        assert abs(inner(b)-1/(1-a*b))<1e-12
        assert abs((inner(b)+inner(-b))/2-1/(1-a*a*b*b))<1e-12
        rows+=1
    for c in (.25,.60,1.2,1.6):
        target=erf((2/pi)*c/(2*sqrt(2)))
        assert abs(sign_binomial_tv(4096,c)-target)<.0003
        for k in (81,4096,65536):
            r=c*k**-.25 if k>81 else c*k**-.5
            # At the nontrivial magnitude scale, the m-fold squared
            # likelihood tends to e^{c^4}; below it the moment tends to 1.
            x=-k*log1p(-r**4)
            if k>81:
                assert abs(x-c**4)<.01
            else:
                assert x<.09
            rows+=1
    return rows


def wrapped_fourier(l,N=2048):
    t=2*pi/l
    a=exp(-t*t/2)
    w1=w2=X=0.
    for j in range(N):
        x=2*pi*j/N
        p=1+2*sum(a**(k*k)*cos(k*x) for k in range(1,10))
        d=-2*t*sum(k*a**(k*k)*sin(k*x) for k in range(1,10))
        h=-2*t*t*sum(k*k*a**(k*k)*cos(k*x) for k in range(1,10))
        w1+=d*d/p
        w2+=h*h/p
        X+=d*h/p
    return [w1/N,w2/N,X/N]


def wrapped_spatial(l,N=4096):
    w1=w2=X=0.
    for j in range(N):
        y=l*(j/N-.5)
        zs=[y+k*l for k in range(-9,10)]
        ws=[exp(-x*x/2)/sqrt(2*pi) for x in zs]
        p=sum(ws)
        d=-dot(ws,zs)
        h=dot(ws,[x*x-1 for x in zs])
        w1+=d*d/p
        w2+=h*h/p
        X+=d*h/p
    return [w1*l/N,w2*l/N,X*l/N]


def wrap_check():
    rows=0
    for l in (1.6,2.,2.5,3.,5.,8.):
        a,b,c=wrapped_fourier(l)
        x,y,z=wrapped_spatial(l)
        assert abs(a-x)+abs(b-y)<2e-11
        assert abs(c)+abs(z)<1e-11
        assert a<1 and b<2
        t=2*pi/l
        A=exp(-t*t/2)
        if A<.12:
            assert abs(a/(2*t*t*A*A)-1)<4*A*A
            assert abs(b/(2*t**4*A*A)-1)<4*A*A
        rows+=1
    a,b,c=wrapped_spatial(20.)
    assert abs(a-1)+abs(b-2)+abs(c)<1e-12
    return rows+1


if __name__=='__main__':
    print("PASS exact replica-mask covariance and Gaussian overlap rows",erasure_check())
    print("PASS sign-binomial and folded-pair controlled overlaps",pair_check())
    print("PASS independent wrapped density/retention comparisons",wrap_check())
