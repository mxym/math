#!/usr/bin/env python3
"""Exact arithmetic finite tests for the Pauli basis-label decoder."""
from fractions import Fraction as Q
from itertools import combinations
from random import Random

if not __debug__:
    raise RuntimeError("run without -O")

Z=(0,0,0,0)

def dot(a,b):
    return (a&b).bit_count()&1

def lin(B,u):
    x=0
    for i,w in enumerate(B):
        if (u>>i)&1: x^=w
    return x

def random_lin(n,r):
    B=[1<<i for i in range(n)]
    for t in range(3*n):
        i,j=r.randrange(n),r.randrange(n)
        if i!=j: B[i]^=B[j]
    return B

def dual(B):
    n=len(B); D=[]
    for i in range(n):
        V=[v for v in range(1<<n) if all(dot(w,v)==int(i==j)
                                         for j,w in enumerate(B))]
        assert len(V)==1
        D.append(V[0])
    return D

def pol(n,degree,r):
    terms=[]
    for d in range(1,degree+1):
        for a in combinations(range(n),d):
            c=r.randrange(8>>(d-1))<<(d-1)
            if c: terms.append((sum(1<<j for j in a),c))
    return [sum(c for I,c in terms if x&I==I)%8 for x in range(1<<n)]

def char(state,u,v):
    e=2*(u&v).bit_count()
    s=[0]*4
    for x,c in state.items():
        y=x^u
        a=state.get(y)
        if a is not None:
            k=(e+4*dot(v,x)+c-a)%8
            s[k%4]+=1 if k<4 else -1
    assert s[2]==0 and s[1]==-s[3]
    return tuple(s)

def sgn(v):
    a,b,c,d=v
    assert not c and b==-d
    if not b: return (a>0)-(a<0)
    if not a: return (b>0)-(b<0)
    if (a>0)==(b>0): return 1 if a>0 else -1
    ab=a*a-2*b*b
    assert ab!=0
    z=a if ab>0 else b
    return (1 if z>0 else -1)

def state_column(n,k,B,q,f,c,b):
    assert 0<=c<(1<<(n-k)) and 0<=b<(1<<k)
    V={}
    for a in range(1<<k):
        x=(c<<k)|a
        y=lin(B,x)
        V[y]=(2*q[x]+f[y]+4*dot(a,b))%8
    # q is taken to be a weighted mod-four Clifford quadratic (given below)
    return V

def decode(n,k,B,D,q,f,oracle):
    c=sum(int(sgn(oracle(0,D[i]))<0)<<(i-k) for i in range(k,n))
    ref=state_column(n,k,B,q,f,c,0)
    out=0
    for i in range(k):
        u=B[i]
        for v in range(1<<n):
            W=char(ref,u,v)
            if W!=Z: break
        else:
            raise AssertionError("empty Fourier support")
        assert sgn(oracle(u,v))!=0
        out|=int(sgn(oracle(u,v))*sgn(W)<0)<<i
    return (c<<k)|out

def decode_replay():
    rng=Random(5296)
    pure=mixed=0
    for n in range(1,8):
        for k in range(n+1):
            for z in range(7):
                B=random_lin(n,rng); D=dual(B)
                label=random_lin(n,rng)
                ilabel=dual(label)
                # pol(.,2) with values reduced from Z8 here has arbitrary linear
                # coefficients and even quadratic coefficients in Z4.
                q=[v%4 for v in pol(n,2,rng)]
                f=pol(n,3,rng)
                y=rng.randrange(1<<n)
                cb=lin(label,y); c,b=cb>>k,cb&((1<<k)-1)
                target=state_column(n,k,B,q,f,c,b)
                assert decode(n,k,B,D,q,f,lambda u,v:char(target,u,v))==cb
                assert sum(dot(w,cb)<<i for i,w in enumerate(ilabel))==y
                pure+=1
                alt=cb^(1<<rng.randrange(n))
                noise=state_column(n,k,B,q,f,alt>>k,alt&((1<<k)-1))
                d=1<<(k+5)
                def pert(u,v):
                    A=char(target,u,v); B0=char(noise,u,v)
                    return tuple((d-1)*a+b for a,b in zip(A,B0))
                assert decode(n,k,B,D,q,f,pert)==cb
                mixed+=1
    return pure,mixed

def anf(A):
    A=A[:]
    n=len(A).bit_length()-1
    for j in range(n):
        e=1<<j
        for y in range(len(A)):
            if y&e: A[y]^=A[y^e]
    return A

def phase_replay():
    rng=Random(409)
    instances=tests=squares=affine=0
    for n in (4,5,6,7):
        for i in range(30):
            k=rng.randrange(2,n+1)
            B=random_lin(n,rng)
            c=rng.randrange(1<<(n-k))
            stab={lin(B,(c<<k)|a):2*v for a,v in enumerate(
                  pol(k,2,rng))}
            f=pol(n,3,rng)
            u=lin(B,rng.randrange(1,1<<k))
            possible=[v for v in range(1<<n)
                      if char({z:(a+f[z])%8 for z,a in stab.items()},u,v)!=Z]
            assert possible
            v=rng.choice(possible)
            def value(t,b):
                A={y^t:(a+4*dot(b,y)+f[y^t])%8 for y,a in stab.items()}
                return char(A,u,v)
            zero=value(0,0)
            good=[t for t in range(1<<n) if value(t,0)!=Z]
            goodset=set(good)
            gen=[]; sp={0}
            for t in good:
                if t in sp: continue
                gen.append(t); sp|={t^a for a in sp}
                assert sp<=goodset
            assert sp==goodset
            shifts=[rng.choice(good) for a in range(n)]
            bands=[rng.randrange(1<<n) for a in range(n)]
            vals=[]
            for x in range(1<<n):
                y=value(lin(shifts,x),lin(bands,x))
                assert y==zero or y==tuple(-z for z in zero)
                vals.append(int(y!=zero))
            offset=rng.randrange(1<<n)
            shifted=[t for t in range(1<<n) if value(t^offset,0)!=Z]
            assert set(shifted)=={t^offset for t in good}
            # Parameterize the affine nonzero support by the same basis.
            nonzero=[]
            ref=value(0,lin(bands,offset))
            for i in range(1<<len(gen)):
                x=lin(gen,i)^offset
                N=value(x^offset,lin(bands,x))
                assert N==ref or N==tuple(-z for z in ref)
                nonzero.append(int(N!=ref))
            assert all(z==0 for j,z in enumerate(anf(nonzero)) if j.bit_count()>2)
            affine+=len(nonzero)
            C=anf(vals)
            assert all(z==0 for x,z in enumerate(C) if x.bit_count()>2)
            squares+=sum(z for x,z in enumerate(C) if x.bit_count()==2)
            tests+=len(vals); instances+=1
    assert squares>0
    return instances,tests,squares,affine

def oracle_replay():
    rng=Random(101)
    count=0; witnesses=0
    for m in (1,2,3):
        n=2*m+1
        f={}
        for x in range(1<<n):
            f[x]=4*((x&1)*sum(((x>>(2*j+1))&1)*((x>>(2*j+2))&1)
                             for j in range(m)))
        other={x:a+4*(x&1) for x,a in f.items()}
        S=[]
        D=1<<n
        for u in range(1,D,2):
            V=range(D) if m<3 else [rng.randrange(D) for i in range(30)]
            for v in V:
                a=char(f,u,v); b=char(other,u,v)
                assert a[1:]==(0,0,0) and abs(a[0]) in (0,D>>m)
                assert b==tuple(-x for x in a)
                if a!=Z: S.append((u,v,a,b))
                count+=1
        assert S
        S=list({(u,v):(a,b) for u,v,a,b in S}.values())
        d=Q(1,4)
        S=S[:int(d*(1<<m))]
        for i in (0,1):
            norm=Q(0)
            for pair in S:
                A=Q(pair[i][0],D); B=Q(pair[1-i][0],D)
                c=(1-d)*(B-A)/(2*d)
                norm+=abs(c)
                assert (1-d)*A+d*c==(1-d)*(A+B)/2
                witnesses+=1
            assert norm<=1
    return count,witnesses

if __name__=="__main__":
    a=decode_replay()
    b=phase_replay()
    c=oracle_replay()
    assert a==(245,245) and b[0]==120 and c[0]>1000
    print("PASS two-layer output decoder: pure/concentrated:",a,
          "quadratic instances/bias checks/degree-two terms/affine checks:",b,
          "mixed-oracle Gauss/witness checks:",c)
