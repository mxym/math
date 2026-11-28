#!/usr/bin/env python3
"""Independent fixed-composition covariance and drift-rank fixtures."""
from fractions import Fraction as F
from itertools import product
from math import factorial

V=((1,0,1,0),(0,1,0,1),(0,0,-1,0),(0,0,0,-1))
c=len(V)

def bracket(x,y):
    return x[0]*y[1]-x[1]*y[0],x[2]*y[3]-x[3]*y[2]

def vector_sum(N):
    return tuple(sum(n*v[j] for n,v in zip(N,V)) for j in range(c))

def formula(N):
    S=vector_sum(N)
    b=[bracket(S,v) for v in V]
    out=[(0,0),(0,0)]
    for a in range(2):
        out[a]=tuple(
            sum(n*x[a]*x[d] for n,x in zip(N,b))+
            sum(N[i]*N[j]*bracket(V[i],V[j])[a]*bracket(V[i],V[j])[d]
                for i in range(c) for j in range(i+1,c))
            for d in range(2))
    # Returns 12 times the covariance of the exact half-bracket area.
    return out

def empirical(N):
    left=list(N)
    howmany=0
    mean=[0,0]
    moment=[[0,0],[0,0]]
    def dfs(rem,x,a):
        nonlocal howmany
        if rem==0:
            howmany+=1
            for i in range(2):
                mean[i]+=a[i]
                for j in range(2):
                    moment[i][j]+=a[i]*a[j]
            return
        for i in range(c):
            if left[i]:
                left[i]-=1
                y=V[i]
                b=bracket(x,y)
                dfs(rem-1,tuple(v+w for v,w in zip(x,y)),
                    tuple(v+w for v,w in zip(a,b)))
                left[i]+=1
    dfs(sum(N),(0,0,0,0),(0,0))
    n=factorial(sum(N))
    div=1
    for ni in N:
        div*=factorial(ni)
    assert howmany==n//div and mean==[0,0]
    # The enumerated coordinates are twice the central area.
    return howmany,[tuple(F(3*x,howmany) for x in y) for y in moment]

def rational_rank(rows):
    rr={}
    for row in rows:
        v=list(map(F,row))
        for j,q in sorted(rr.items()):
            if v[j]:
                a=v[j]
                v=[x-a*y for x,y in zip(v,q)]
        j=next((i for i,x in enumerate(v) if x),None)
        if j is not None:
            rr[j]=[x/v[j] for x in v]
    return len(rr)

def mixed():
    pairs=[bracket(V[i],V[j]) for i in range(c) for j in range(i+1,c)]
    m=tuple(sum(column) for column in zip(*V))
    a=rational_rank([tuple(x-y for x,y in zip(v,V[0])) for v in V])
    d=rational_rank(pairs)
    r=rational_rank([bracket(m,v) for v in V])
    assert (a,d,r)==(3,2,1)
    result=[]
    # Equal colour counts q^2, with a bounded normalized count perturbation.
    # First and second central axes are the drift and complementary directions.
    for q in (4,8,16,32):
        m=q*q
        N=(m+q,m-q,m,m)
        T=formula(N)
        n=sum(N)
        v1=F(T[0][0],12*n**3)
        v2=F(T[1][1],12*n**2)
        cov2=F(T[0][1]**2,144*n**5)
        assert F(1,1000)<v1<F(1,10) and F(1,1000)<v2<F(1,10)
        assert v1*v2>cov2
        result.append((q,v1.numerator,v1.denominator,v2.numerator,v2.denominator))
    return (a,d,r),result


def crossover():
    """Exact variance check while the drift magnitude moves towards zero."""
    from collections import Counter
    from math import comb
    checked=0
    for m in (3,4,8,16,32):
        eps=F(1,m)
        K=Counter({(0,0,0):1})
        steps=((1,0,m),(-1,0,m),(0,1,m+2),(0,-1,m-2))
        for n in range(1,11):
            D=Counter()
            for (x,y,z),v in K.items():
                for a,b,w in steps:
                    D[x+a,y+b,z+x*b]+=w*v
            K=D
            total=(4*m)**n
            assert sum(K.values())==total
            assert sum((2*z-x*y)*v for (x,y,z),v in K.items())==0
            variance=F(sum((2*z-x*y)**2*v for (x,y,z),v in K.items()),4*total)
            predicted=(eps**2*F(n*(n*n-1),24)
                       +F(comb(n,2),4)*(F(1,2)-eps**2))
            assert predicted==variance
            if n>=2:
                width_sq=n*n*(1+2*n*eps**2)
                assert F(1,64)<variance/width_sq<F(1,4)
            checked+=1
    return checked

if __name__=="__main__":
    n=0
    words=0
    for N in product(range(3),repeat=c):
        if sum(N)>0:
            m,ans=empirical(N)
            assert ans==formula(N)
            words+=m
            n+=1
    print("exact composition covariance panels and words:",n,words)
    print("mixed rank and scaled diagonal variance fractions:",*mixed())
    print("uniform crossover enumerated weighted variance cases:",crossover())
