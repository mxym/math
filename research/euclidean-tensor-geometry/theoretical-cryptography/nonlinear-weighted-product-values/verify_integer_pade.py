#!/usr/bin/env python3
"""Exact integer weighted Taylor rows and finite auxiliary-polynomial controls."""
from fractions import Fraction as F
from itertools import product
from math import comb,lcm


def multiply(A,B,N):
    C=[0]*N
    a=[(i,v) for i,v in enumerate(A) if v]
    b=[(i,v) for i,v in enumerate(B) if v]
    for i,u in a:
        for j,v in b:
            if i+j>=N:
                break
            C[i+j]+=u*v
    return C


def series(label,b,tau,N):
    out=[1]+[0]*(N-1)
    q,w=1,1
    while q<N:
        for m,e in label.items():
            s=m*q
            x=e*w
            if not x or s>=N:
                continue
            fac=[0]*N
            for j in range((N-1)//s+1):
                if x>=0:
                    k=comb(x,j) if j<=x else 0
                    fac[s*j]=(-1)**j*k
                else:
                    fac[s*j]=comb(-x+j-1,j)
            out=multiply(out,fac,N)
        q*=b
        w*=tau
    return out


def padded_pow(A,n,N):
    out=[1]+[0]*(N-1)
    for _ in range(n):
        out=multiply(out,A,N)
    return out


def null_vect(rows):
    M=[list(map(F,r)) for r in rows]
    n=len(M[0])
    pivots=[]
    i=0
    for c in range(n):
        k=next((k for k in range(i,len(M)) if M[k][c]),None)
        if k is None:
            continue
        M[i],M[k]=M[k],M[i]
        v=M[i][c]
        M[i]=[w/v for w in M[i]]
        for k in range(len(M)):
            if k==i or not M[k][c]:
                continue
            f=M[k][c]
            M[k]=[x-f*y for x,y in zip(M[k],M[i])]
        pivots.append(c)
        i+=1
    for c in range(n):
        if c not in pivots:
            x=[F(0)]*n
            x[c]=1
            for k,p in enumerate(pivots):
                x[p]=-M[k][c]
            scale=lcm(*(t.denominator for t in x))
            yield [int(scale*t) for t in x]


def check_pade():
    panels=vanish=nonzero=0
    for b,tau in ((3,2),(4,2),(5,3),(7,3),(8,4)):
        for label,N in product(({1:1},{1:-1,2:3}),range(2,6)):
            lim=4*(N+1)**2
            table=series(label,b,tau,lim)
            P=[padded_pow(table,j,lim) for j in range(N+1)]
            terms=list(product(range(N+1),repeat=2))
            v=(N+1)**2//2
            rows=[[P[j][m-i] if m>=i else 0 for i,j in terms] for m in range(v)]
            for x in null_vect(rows):
                y=[sum(c*P[j][m-i] for c,(i,j) in zip(x,terms) if m>=i) for m in range(lim)]
                assert not any(y[:v])
                if any(y[v:]):
                    nu=next(m for m in range(v,lim) if y[m])
                    assert y[nu]!=0
                    panels+=1
                    vanish+=v
                    nonzero+=nu
                    break
            else:
                raise AssertionError((b,tau,N))
    return panels,vanish,nonzero


def check_threshold():
    # Rational certificates p/q>sqrt(2) and tau^(p/q)<b,
    # checkable purely by integer powers; strict comparison with tau^2.
    count=old_miss=0
    for tau in range(2,11):
        for b in range(3,45):
            witness=next(((p,q) for q in range(1,29) for p in range(q,2*q+1)
                          if p*p>2*q*q and tau**p<b**q),None)
            if witness is not None:
                p,q=witness
                assert p*p>2*q*q and tau**p<b**q
                count+=1
                old_miss+= b<=tau*tau
    assert 2**3<3**2 and 3**2>2*2**2
    return count,old_miss


if __name__=="__main__":
    print("Exact integer Pade panels / forced zero coefficients / total first orders:",*check_pade())
    print("Rational threshold witnesses / outside the Nishioka example bound:",*check_threshold())
