#!/usr/bin/env python3
"""Exact cyclotomic mixed-character and mod-four path tests."""
from fractions import Fraction as F
from itertools import product
from random import Random
import verify_factor_transparent_fault_frames as V

if not __debug__: raise RuntimeError("Run without -O")
ZERO=(0,0,0,0)
ONE=(1,0,0,0)

def add(a,b):return tuple(x+y for x,y in zip(a,b))
def scale(a,r):return tuple(x*r for x in a)
def rot(a,j):
    z=[0]*4
    for i,x in enumerate(a):
        p=(i+j)%8
        z[p%4]+=x if p<4 else -x
    return tuple(z)
def conj(a):
    z=ZERO
    for i,x in enumerate(a):z=add(z,rot((x,0,0,0),-i))
    return z
def mul(a,b):
    z=ZERO
    for i,x in enumerate(b):z=add(z,scale(rot(a,i),x))
    return z
def plus_sum(L):
    a=ZERO
    for b in L:a=add(a,b)
    return a

def gate(A,op,i,K,w):
    B={}
    if op=="H":
        for a,p in A.items():
            for x in (0,1):
                b=(a&~(1<<i))|(x<<i)
                q=rot(p,4*x*((a>>i&1)^(w&1)))
                B[b]=add(B.get(b,ZERO),q)
    elif op in ("C","X"):
        for a,p in A.items():
            b=a^(1<<i) if op=="X" else a^(((a>>i)&1)<<K)
            B[b]=p
    else:
        if op=="G":
            j=K; k=w
            B={a:rot(p,k*(a>>i&1)*(a>>j&1)) for a,p in A.items()}
        else:
            assert op=="D"
            B={a:rot(p,K*(a>>i&1)) for a,p in A.items()}
    return {a:p for a,p in B.items() if p!=ZERO}

def read(S,x,o,w,r,cmp):
    A={x:ONE};h=j=0
    for op,i,*c in S:
        if op=="H":
            A=gate(A,op,i,None,w>>h&1);h+=1
        elif op=="T":
            A=gate(A,"D",i,2*r[j]+(0 if cmp else c[0]),0);j+=1
        elif op=="S":
            A=gate(A,"D",i,2*c[0],0)
        else:
            A=gate(A,op,i,c[0] if c else None,0)
    return plus_sum(scale(mul(v,conj(v)),V.sgn(a&(1<<o))) for a,v in A.items())

def phase_polynomial(P,n):
    c=P[0];a=[(P[1<<j]-c)%4 for j in range(n)]
    b={}
    for i in range(n):
        for j in range(i):
            t=(P[(1<<i)|(1<<j)]-c-a[i]-a[j])%4
            assert t%2==0
            if t:b[i,j]=t
    for x,v in enumerate(P):
        assert v==(c+sum(k for i,k in enumerate(a) if x>>i&1)+
                   sum(k for (i,j),k in b.items() if x>>i&1 and x>>j&1))%4
    return c,a,b

def gauss4(P):
    n=len(P).bit_length()-1
    c,A,B=phase_polynomial(P,n)
    for i,a in enumerate(A):
        if a%2:
            Q=[]
            for v in range(1<<n):
                if v>>i&1:continue
                L=((P[v^(1<<i)]-P[v]-a)%4)//2
                Q.append((P[v]-a*L)%4)
            return mul(add(ONE,rot(ONE,2*a)),gauss4(Q))
    if B:
        i,j=next(iter(B));p=1<<i;q=1<<j
        Q=[]
        for v in range(1<<n):
            if v&(p|q):continue
            a=((P[v^p]-P[v])%4)//2
            b=((P[v^q]-P[v])%4)//2
            Q.append((P[v]+2*a*b)%4)
        return scale(gauss4(Q),2)
    return ZERO if any(A) else rot((1<<n,0,0,0),2*c)

def pathphase(S,x,j):
    a=x;k=0;p=0;T=[]
    for op,i,*c in S:
        if op=="H":
            b=j>>k&1;k+=1
            p+=2*b*(a>>i&1)
            a=(a&~(1<<i))|(b<<i)
        elif op=="X":a^=1<<i
        elif op=="C":a^=(a>>i&1)<<c[0]
        elif op=="T":T.append(a>>i&1)
        else:
            assert op=="S"
            p+=c[0]*(a>>i&1)
    return a,p%4,T

def gauss_coefficient(S,x,o,h,d,lam):
    P=[]
    for j in range(1<<h):
        u,a,s=pathphase(S,x,j)
        v,b,t=pathphase(S,x,j^d)
        if u!=v or tuple((k-j)%4 for k,j in zip(s,t))!=lam:continue
        P.append((j,(a-b+2*(u>>o&1))%4))
    if not P:return ZERO
    s=P[0][0]
    B=V.basis([j^s for j,x in P])
    assert len(P)==1<<len(B)
    A=dict(P)
    return gauss4([A[V.bv(B,u)^s] for u in range(len(P))])

def dft(A,h,m,d,k):
    return plus_sum(rot(a,4*((w&d).bit_count()&1)-
                        2*sum(rj*kj for rj,kj in zip(r,k)))
                    for (w,r),a in A.items())

def mixtures():
    rng=Random(217254)
    num=0
    for trial in range(44):
        n=rng.randrange(1,4);x=rng.randrange(1<<n);o=rng.randrange(n)
        S=[("H",rng.randrange(n))]
        for j in range(rng.randrange(1,7)):
            op=rng.choice(("X","H","S","T","C") if n>1 else ("X","H","S","T"))
            if op=="C":S.append((op,*rng.sample(range(n),2)))
            elif op in ("S","T"):S.append((op,rng.randrange(n),rng.choice((-1,1))))
            else:S.append((op,rng.randrange(n)))
        if trial%3==0:S.extend([("T",0,1),("H",0)])
        H=sum(g[0]=="H" for g in S)
        mods=[g[2] for g in S if g[0]=="T"]
        m=len(mods)
        if H>4 or not 1<=m<=2:continue
        keys=list(product(range(1<<H),product(range(4),repeat=m)))
        A={k:read(S,x,o,*k,False) for k in keys}
        B={k:read(S,x,o,*k,True) for k in keys}
        for d,k in keys:
            a=dft(A,H,m,d,k)
            b=dft(B,H,m,d,k)
            assert b==scale(gauss_coefficient(S,x,o,H,d,k),len(keys))
            if 2 in k:assert a==b==ZERO
            else:
                q=sum(t*(u if u<2 else -1) for t,u in zip(mods,k))
                assert a==rot(b,q)
            num+=1
    return num

def odd_elimination_tests():
    rng=Random(217685)
    for _ in range(150):
        n=rng.randrange(7)
        c=rng.randrange(4)
        A=[rng.randrange(4) for i in range(n)]
        B=[(i,j) for i in range(n) for j in range(i) if rng.getrandbits(1)]
        P=[(c+sum(v for i,v in enumerate(A) if x>>i&1)+
                   2*sum(x>>i&1 and x>>j&1 for i,j in B))%4 for x in range(1<<n)]
        assert gauss4(P)==plus_sum(rot(ONE,2*q) for q in P)

def sample_physical():
    # literal HH registers, CS built from T,T,CNOT,T†,CNOT; compare effective mask readout.
    rng=Random(217769)
    for _ in range(56):
        w=rng.randrange(1<<6)
        a={0:ONE}
        a=gate(a,"H",0,None,w&1)
        for j,i in enumerate((1,2,1,2)):
            a=gate(a,"H",i,None,w>>(j+1)&1)
        a=gate(a,"D",1,1,0);a=gate(a,"D",0,1,0)
        a=gate(a,"C",1,0,0);a=gate(a,"D",0,-1,0);a=gate(a,"C",1,0,0)
        a=gate(a,"G",2,0,4)
        a=gate(a,"D",0,1,0)
        a=gate(a,"H",0,None,w>>5&1)
        f=plus_sum(scale(mul(v,conj(v)),V.sgn(i&1)) for i,v in a.items())
        r=(w>>1&1)|((w>>2&1)<<1)
        b=read([("H",0),("T",0,1),("H",0)],0,0,(w&1)|((w>>5&1)<<1),(r,),False)
        assert f==scale(b,16)

def gap_fibres():
    S=[("H",0)]+[("T",0,1)]*4+[("H",0)]
    E=[("H",0)]+[("T",1,1)]*4+[("H",0)]
    for r in range(4):
        assert read(S,0,0,0,(r,)*4,True)==read(E,0,0,0,(r,)*4,True)==(4,0,0,0)
    assert read(S,0,0,0,(0,)*4,False)==(-4,0,0,0)
    assert read(E,0,0,0,(0,)*4,False)==(4,0,0,0)
    C=[("H",0),("T",0,1),("T",0,-1),("H",0)]
    A=[read(C,0,0,0,p,False) for p in product(range(4),repeat=2)]
    assert all(not any(v[1:]) for v in A)
    assert F(sum(v[0]**2 for v in A),256)==F(1,2)
    sq=rot(ONE,1)
    # sqrt(2)=zeta+zeta^-1. Use local weights multiplied by four.
    a=add(ONE,add(sq,rot(ONE,-1)));b=add(ONE,scale(add(sq,rot(ONE,-1)),-1))
    for s in (0,1,-1):
        assert plus_sum(rot(v,2*r*s) for r,v in enumerate((a,a,b,b)))==rot((4,0,0,0),s)

if __name__=="__main__":
    odd_elimination_tests()
    sample_physical()
    gap_fibres()
    print("PASS 150 mod-four Gaussian sums; 56 literal CS pads; mixed Fourier entries:",mixtures(),
          "; winding aliases, local quadrature and square-mass checks")
