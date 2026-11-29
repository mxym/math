#!/usr/bin/env python3
"""Exact Rado convolution and commuting-block syndrome replay."""
from fractions import Fraction
from itertools import combinations, product
from random import Random
from verify_factor_redundant_magic_checks import comm, mul, single
from verify_factor_product_magic_width import rr


def support(v):
    return [i for i,x in enumerate(v) if x]


def conv(A,B):
    C=[0]*len(A)
    for i,j in product(range(len(A)),repeat=2):
        C[i^j]+=A[i]*B[j]
    return C


def check_classical(d,rng):
    S=[0]*(1<<d)
    S[0]=1
    weights=[[rng.randrange(4) for _ in S] for _ in range(rng.randrange(1,8))]
    for a in weights:
        if not any(a): a[rng.randrange(len(a))]=1
    supp=[support(a) for a in weights]
    supp=[[x^b[0] for x in b] for b in supp]
    m=len(weights)
    def choice(idx):
        return m-len(idx)+rr([x for i in idx for x in supp[i]])
    r=min(choice(J) for k in range(m+1) for J in combinations(range(m),k))
    assert 0<=r<=d
    p=min(Fraction(a,b) for z in weights for a in z if a for b in [sum(z)])
    den=1
    for a in weights:
        den*=sum(a)
        S=conv(S,a)
    assert sum(S)==den
    assert all(x==0 or Fraction(x,den)>=p**r for x in S)
    return r


def sign(a,b):
    if not a: return (b>0)-(b<0)
    if not b or (a>0)==(b>0): return (a>0)-(a<0)
    w=a*a-2*b*b
    return ((w>0)-(w<0))*(1 if a>0 else -1)


def qword(gs):
    S=[(0,0,0)]
    for p in gs:
        assert all(not comm(p,q) for q in S)
        S += [mul(p,q) for q in S]
    return S


def distribution(n,G):
    P=[single(n,p,0,0) for p in qword(G)]
    out=[]
    for s in range(len(P)):
        a,b=0,0
        for u,(x,y) in enumerate(P):
            p=1-2*((s&u).bit_count()%2)
            a+=p*x
            b+=p*y
        assert sign(a,b)>=0
        out.append((a,b))
    den=len(G)+(n+1)//2
    assert (sum(x for x,y in out),sum(y for x,y in out))==(1<<den,0)
    return out,den


def qconv(A,B):
    C=[[0,0] for _ in A]
    for (i,(a,b)),(j,(c,d)) in product(enumerate(A),enumerate(B)):
        C[i^j][0]+=a*c+2*b*d
        C[i^j][1]+=a*d+b*c
    return [tuple(x) for x in C]


def blocks(n,G):
    d=len(G)
    v=[]
    for j in range(n):
        u=[(x>>j&1,z>>j&1,0) for x,z,k in G]
        v.append(sum(comm(u[a],u[b])<<i
                     for i,(a,b) in enumerate(combinations(range(d),2))))
    rem=set(range(n))
    ret=[]
    while rem:
        piv={}
        for i in sorted(rem):
            x,z=v[i],1<<i
            while x and x.bit_length() in piv:
                a,b=piv[x.bit_length()]
                x^=a; z^=b
            if x:
                piv[x.bit_length()]=x,z
            else:
                a=[j for j in rem if z>>j&1]
                assert 1<=len(a)<=d*(d-1)//2+1
                rem-=set(a)
                ret.append(sorted(a))
                break
        else:
            raise AssertionError("the remaining vectors still sum to zero")
    assert sorted(j for a in ret for j in a)==list(range(n))
    return ret


def compress(p,A,signs):
    a,b,k=p
    x,z=[sum((v>>j&1)<<i for i,j in enumerate(A)) for v in (a,b)]
    return x,z,((x&z).bit_count()+(k-(a&b).bit_count() if signs else 0))%4


def verify(n,G):
    d=len(G)
    L=d*(d-1)//2+1
    E=d*(2*d+2*((L+1)//2))
    D,Z=distribution(n,G)
    for a,b in D:
        if not(a or b): continue
        e=max(E,Z)
        assert sign((a<<(e-Z))-(1<<(e-E)),b<<(e-Z))>=0
    V=[(1,0)]+[(0,0)]*((1<<d)-1)
    ee=0
    parts=blocks(n,G)
    for j,A in enumerate(parts):
        U,s=distribution(len(A),[compress(p,A,j==0) for p in G])
        p=2*s
        for a,b in U:
            if not(a or b): continue
            assert sign((a<<(p-s))-1,b<<(p-s))>=0
        V=qconv(V,U); ee+=s
    exp=max(ee,Z)
    assert [(a<<(exp-Z),b<<(exp-Z)) for a,b in D]==[(a<<(exp-ee),b<<(exp-ee)) for a,b in V]
    return len(parts),max(map(len,parts))


def generate(n,d,rng):
    H=[]
    for _ in range(d):
        while True:
            x,z=rng.randrange(1<<n),rng.randrange(1<<n)
            h=x,z,((x&z).bit_count()+2*rng.randrange(2))%4
            if not any(comm(g,h) for g in H):
                H.append(h)
                break
    return H


def main():
    rng=Random(249)
    classic=[check_classical(d,rng) for d in range(1,6) for _ in range(48)]
    assert set(classic)>=set(range(2,5))
    Q=[verify(n,generate(n,d,rng)) for n in (3,7,16,60)
       for d in range(1,6) for _ in range(7)]
    assert max(s for _,s in Q)>=3  # exercise cancellation beyond identical pairs
    # Same local pairwise contributions on many different sites; the syndromes
    # of the large measurement are compared with a direct signed products sum.
    n=100
    extra=verify(n,[(2**n-1,0,0),(0,2**n-1,0)])
    assert extra==(50,2)
    print(f"PASS {len(classic)} exact independent convolutions; {len(Q)+1} signed quantum "
          f"syndrome distributions; maximum block {max(s for _,s in Q)}")


if __name__=="__main__":
    if not __debug__: raise RuntimeError("run in normal Python mode without -O")
    main()
