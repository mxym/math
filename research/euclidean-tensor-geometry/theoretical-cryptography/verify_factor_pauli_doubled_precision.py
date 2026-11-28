#!/usr/bin/env python3
"""Exact physical, radix, and relative decoding checks."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from random import Random

from verify_factor_pauli_degree_four import bits, rot, evolve

if not __debug__:
    raise RuntimeError("Run in normal Python mode.")

LAMBDA=Q(3,5)

def raw(n,latent):
    U=[rot([2*i,2*i+1],[],Q(1,2)) for i in range(n)]
    for j,(S,b) in enumerate(latent):
        X=[2*(n+j),2*(n+j)+1]
        assert len(S)<=2 and len(set(S))==len(S) and all(0<=i<n for i in S)
        A=[2*S[0]] if S else []
        B=[2*S[1]] if len(S)==2 else []
        U.extend([rot(X,A,Q(1,2)),rot(X,B,Q(-((-1)**b),2))])
    return U+[rot([2*i,2*i+1],[],Q(-1,2)) for i in range(n)]

def verify_shape(n,latent):
    U=raw(n,latent)
    D=Counter()
    for g,X,Z,t,s in U:
        assert g=="r" and abs(t)==Q(1,2) and s==1
        a=(X&-X).bit_length()-1
        assert a%2==0 and X==3<<a and (X|Z).bit_count()<=3
        D[X]+=1
    assert len(D)==n+len(latent) and set(D.values())<={2}
    for _,X,Z,t,s in U[n:n+2*len(latent)]:
        assert (X&((1<<(2*n))-1))==0 and Z<1<<(2*n)
    return U

def value(n,latent):
    S0=[(bits(S),b) for S,b in latent]
    return sum(4**(n-x.bit_count())*LAMBDA**sum((b+(x&S).bit_count())%2 for S,b in S0)
               for x in range(1<<n))/5**n

def cut(E,x):
    return sum((x>>a ^ x>>b)&1 for a,b in E)

def radix(n,E):
    m=len(E)
    deg=[sum(j in e for e in E) for j in range(n)]
    L=2*n+1
    M=(n+1)*((m+1)*2*m+m)+n
    K=L*M
    coeff=Counter()
    direct=0
    for x in range(1<<n):
        d=sum(a for j,a in enumerate(deg) if x>>j&1)
        C=cut(E,x)
        w=x.bit_count()
        s=(n+1)*((m+1)*d+C)+w
        coeff[s]+=4**(n-w)
        direct+=all(not(x>>a&1 and x>>b&1) for a,b in E)
    # Direct integer numerator of equation (1); denominator is 5^(K+n).
    N=sum(v*3**(L*s)*5**(L*(M-s)) for s,v in coeff.items())
    B=3**L
    z=pow(5,L)
    power=pow(z,M)
    invz=pow(z,-1,B)
    invp=pow(invz,M,B)
    count=0
    for s in range(M+1):
        a=(N*invp)%B
        assert a==coeff[s]
        N,r=divmod(N-a*power,B)
        assert r==0 and N>=0
        if s<M:
            power//=z
            invp=invp*z%B
        d,w=divmod(s,n+1)
        d,c=divmod(d,m+1)
        unweighted,r=divmod(a,4**(n-w))
        assert not r
        if d==c:
            count+=unweighted
    assert N==0 and count==direct
    return K

def close(n,E):
    m=len(E)
    T=8*(n+1)
    K=T*m
    q=m-max(cut(E,x) for x in range(1<<n))
    A=sum(4**(n-x.bit_count())*LAMBDA**(T*(m-cut(E,x))) for x in range(1<<n))/5**n
    P=[(Q(3,4)*Q(1,5**n)*LAMBDA**(T*j),Q(5,4)*LAMBDA**(T*j)) for j in range(m+1)]
    assert 0<A and all(P[j+1][1]<P[j][0] for j in range(m))
    for x in [Q(3,4)*A,A,Q(5,4)*A]:
        assert [j for j,(a,b) in enumerate(P) if a<=x<=b]==[q]
    return K

def main():
    rng=Random(457231)
    shape=0
    ngraphs=0
    maxK=0
    for n in range(6):
        F=list(combinations(range(n),2))
        vals=range(1<<len(F)) if n<=4 else [rng.randrange(1<<len(F)) for _ in range(24)]
        for x in vals:
            E=[e for i,e in enumerate(F) if x>>i&1]
            a=radix(n,E);b=close(n,E)
            maxK=max(maxK,a,b)
            ngraphs+=1
        if n>0:
            E=F[:min(2,len(F))]
            deg=[sum(i in e for e in E) for i in range(n)]
            m=len(E);L=2*n+1
            latent=[((i,),0) for i in range(n) for _ in range(L*((n+1)*(m+1)*deg[i]+1))]
            latent += [(e,0) for e in E for _ in range((n+1)*L)]
            assert len(latent)==radix(n,E)
            verify_shape(n,latent)
            shape+=1
    physical=0
    for i in range(40):
        n=1+i%3; k=i%4
        data=[(tuple(sorted(rng.sample(range(n),rng.randrange(min(2,n)+1)))),rng.randrange(2))
              for j in range(k)]
        U=verify_shape(n,data)
        A,D=evolve(U)
        v,w=A.get(0,(0,0))
        assert D==5**(2*(n+k)) and w==0 and Q(v,5**(n+k))==value(n,data)>0
        physical+=1
    print("PASS",{"physical_exact":physical,"larger_gate_layouts":shape,
                  "radix_and_relative_graphs":ngraphs,"max_latents":maxK})

if __name__=="__main__":
    main()
