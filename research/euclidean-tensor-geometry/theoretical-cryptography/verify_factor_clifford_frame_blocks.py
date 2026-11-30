#!/usr/bin/env python3
"""Exact local Pauli transfer, trace-seventh rank and padded marginal checks."""
from fractions import Fraction as F
from functools import lru_cache
from random import Random
from verify_factor_central_pauli_readout import bdot, span, hp, mul, conj, dense_cliff, apply, rot

if not __debug__:
    raise RuntimeError("Run without -O.")

def add(a,b): return a[0]+b[0],a[1]+b[1]
def gmul(a,b): return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def gconj(a): return a[0],-a[1]
def gnorm(a): return a[0]**2+a[1]**2
def gscale(a,s): return a[0]*s,a[1]*s
def gsum(L):
    Q=(0,0)
    for v in L: Q=add(Q,v)
    return Q
def embed(a,rows): return sum(((a>>i)&1)<<j for i,j in enumerate(rows))
def restrict(a,rows): return sum(((a>>j)&1)<<i for i,j in enumerate(rows))
def mean(v,P):
    return gscale(gsum(gmul(gconj(a),b) for a,b in zip(v,apply(P,v))),
                  F(1,sum(map(gnorm,v))))
def inverse(G):
    return [h for g in reversed(G) for h in [g]*(3 if g[0]=='S' else 1)]
def random_cliff(r,n,num):
    return [(r.choice(('H','S','C')),i,j) for i,j in (r.sample(range(n),2) for _ in range(num))]

def pauli_transfer():
    r=Random(361)
    count=0
    for trial in range(35):
        n=5
        rows=[(0,2),(1,4),(3,)] if trial%2 else [(0,1),(2,3),(4,)]
        v=[[(r.randrange(-3,4),r.randrange(-2,3)) for _ in range(1<<len(I))] for I in rows]
        for u in v:
            if not any(map(gnorm,u)): u[0]=(1,0)
        exact=[]
        for z in range(1<<n):
            a=(1,0)
            for I,u in zip(rows,v): a=gmul(a,u[restrict(z,I)])
            exact.append(a)
        # dense_cliff uses the exact unnormalized H numerator.
        pre=[g[:2] if g[0]!='C' else g for g in random_cliff(r,n,10)]
        nxt=[g[:2] if g[0]!='C' else g for g in random_cliff(r,n,12)]
        exact0=exact[:]
        for g in pre: exact=dense_cliff(exact,g)
        I=sorted(r.sample(range(n),3))
        for z in range(1<<n):
            if restrict(z,I)==7: exact[z]=gscale(exact[z],-1)
        for g in inverse(nxt): exact=dense_cliff(exact,g)
        for _ in range(10):
            J=sorted(r.sample(range(n),r.randint(1,3)))
            p=hp(n,embed(r.randrange(1<<len(J)),J)|(embed(r.randrange(1<<len(J)),J)<<n))
            base=conj(n,nxt,p)
            x=restrict(base[0],I)
            pieces=[]
            for b in range(8):
                c=F(sum(1-2*((z==7)^((z^x)==7)^bdot(b,z)) for z in range(8)),8)
                a=conj(n,inverse(pre),mul(base,(0,embed(b,I),0)))
                pv=rot((1,0),a[2])
                for L,u in zip(rows,v):
                    pv=gmul(pv,mean(u,(restrict(a[0],L),restrict(a[1],L),0)))
                pieces.append(gscale(pv,c))
                if trial<5: assert pv==mean(exact0,a)
            exp=gsum(pieces)
            assert exp==mean(exact,p) and exp[1]==0
            count+=1
    print("PASS",count,"complex framed Pauli transfers against dense state vectors")

@lru_cache(None)
def field(n):
    if n==1:
        return lambda a,b:a&b
    k=n//2; mul0=field(k);m=(1<<k)-1
    d=next(1<<i for i in range(k) if trace(k,mul0,1<<i))
    @lru_cache(None)
    def mult(u,v):
        a,b=u&m,u>>k
        c,d0=v&m,v>>k
        z=mul0(b,d0)
        return (mul0(a,c)^mul0(z,d))|((mul0(a,d0)^mul0(b,c)^z)<<k)
    return mult

def trace(n,mul0,a):
    t=0
    for _ in range(n):
        t^=a;a=mul0(a,a)
    assert t in (0,1)
    return t

def field_checks():
    r=Random(3611)
    u8=None
    for n in (8,16):
        k=1<<n
        M=field(n)
        def pow7(a):
            a2=M(a,a);return M(M(a,a2),M(a2,a2))
        @lru_cache(None)
        def f(a): return trace(n,M,pow7(a))
        FF=[f(x) for x in range(k)] if n==8 else None
        hist={}
        for a in (range(1,k) if n==8 else r.sample(range(1,k),64)):
            D=lambda x:f(x)^f(x^a)
            A=[sum((D(1<<i^1<<j)^D(1<<i)^D(1<<j)^D(0))<<j for j in range(n))
                for i in range(n)]
            nr=len(span(A))
            assert nr>=n-4 and nr%2==0
            hist[nr]=hist.get(nr,0)+1
            if n==8:
                V=[1-2*D(x) for x in range(k)]
                for i in range(n):
                    for x in range(k):
                        if x>>i&1: continue
                        y=x^(1<<i);p,q=V[x],V[y]
                        V[x],V[y]=p+q,p-q
                assert max(map(abs,V))==1<<(n-nr//2)
                c=pow7(a);c2=M(c,c);c4=M(c2,c2)
                for y in range(k):
                    t=M(a,y)
                    y2=M(y,y);y4=M(y2,y2);y8=M(y4,y4);y16=M(y8,y8)
                    L=M(c4,y16)^M(c4^c2,y8)^M(c^c2,y2)^M(c,y)
                    assert (L==0)==all(bdot(z,t)==0 for z in A)
        if n==8: u8=FF
        print("PASS dimension",n,"rank histogram",hist)
    return u8

def code_margin(f):
    r=Random(97831);n=8;a=2;N=n+a
    mu2=F(1,1<<(n-4))
    occ=set()
    for trial in range(12):
        GS=[g[:2] if g[0]!='C' else g for g in random_cliff(r,N,12)] if trial>=2 else []
        v=[(1-2*f[x],0) if x<(1<<n) else (0,0) for x in range(1<<N)]
        for g in GS: v=dense_cliff(v,g)
        S=tuple((0,8,9,1,2,3,4,5,6,7)) if trial%3==0 else tuple(r.sample(range(N),N))
        stabs=[conj(N,GS,(0,x<<n,0)) for x in (0,1,2,3)]
        for i in range(2,N+1,2):
            J=tuple(sorted(S[:i]));mask=sum(1<<q for q in J)
            K={(x,z):(x,z,h) for x,z,h in stabs if (x|z)&~mask==0}
            g=len(K).bit_length()-1
            assert 1<<g==len(K)
            R=len(J)-g
            if R<n//3: continue
            assert R<=n//3+1
            occ.add(g)
            D=F(0)
            for x in range(1<<len(J)):
                for z in range(1<<len(J)):
                    P=hp(N,embed(x,J)|(embed(z,J)<<N))
                    e=mean(v,P)
                    assert e[1]==0
                    if (P[0],P[1]) in K:
                        assert abs(e[0])==1
                    else:
                        assert e[0]**2<=mu2
                        D+=e[0]**2
            assert D/(1<<len(J))<=(1<<R)*mu2
            break
    assert {0,1,2}<=occ
    print("PASS 12 padded Clifford marginals, including 0, 1 and 2 local code constraints")

if __name__=="__main__":
    pauli_transfer()
    table=field_checks()
    code_margin(table)
