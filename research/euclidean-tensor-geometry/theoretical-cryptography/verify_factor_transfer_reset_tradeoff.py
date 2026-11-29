#!/usr/bin/env python3
"""Finite exact checks for the closed-Pauli reset tradeoff."""
from fractions import Fraction as F
from random import Random
import verify_factor_transparent_fault_frames as V
import verify_factor_transfer_mask_sampler as T

if not __debug__: raise RuntimeError("Run without -O")
def dot(a,b):return (a&b).bit_count()&1
def phase(a,n):return sum(a>>j&7==7 for j in range(0,n,3))&1
def axes(n):return sum(1<<j for j in range(0,n,3))

def planes(d,n):
    B=[]
    for j in range(0,n,3):
        b=d>>j&7
        if b:
            B.extend(x<<j for x in V.kernel([b],3))
    return B

def proj_rank(R,W):
    return len(V.basis([sum(dot(r,w)<<i for i,w in enumerate(W)) for r in R]))

def orbit_density(n,d,R):
    Q=T.fwht([V.sgn(phase(a,n)^phase(a^d,n)) for a in range(1<<n)])
    E=[j for j,x in enumerate(Q) if x]
    assert len({abs(Q[e]) for e in E})==1
    W=V.basis([e^E[0] for e in E])
    assert set(V.subspace(W))==set(V.subspace(planes(d,n)))
    M={}
    for x in V.subspace(R):
        u=sum(dot(x,w)<<i for i,w in enumerate(W))
        A=tuple(V.sgn((Q[e]<0)^dot(x,e)) for e in E)
        if u in M:
            assert M[u]==A or M[u]==tuple(-t for t in A)
        else:M[u]=A
    assert len(M)==1<<proj_rank(R,W)
    L=list(M.values())
    for i,A in enumerate(L):
        for j,B in enumerate(L):
            assert sum(a*b for a,b in zip(A,B))==(len(E) if i==j else 0)
    P=[[F(sum(A[i]*A[j] for A in L),len(E)) for j in range(len(E))] for i in range(len(E))]
    assert all(P[i][i]==F(len(L),len(E)) for i in range(len(E)))
    assert all(sum(P[i][k]*P[k][j] for k in range(len(E)))==P[i][j]
               for i in range(len(E)) for j in range(len(E)))
    return F(len(L),len(E))

def all_sub3():
    S={()}
    for a in range(8):
        for b in range(8):
            for c in range(8):
                S.add(tuple(sorted(V.subspace(V.basis([a,b,c])))))
    return [V.basis(list(U)) for U in S if U]

def pair_checks():
    rng=Random(213316)
    checks=0
    for R in all_sub3():
        M=[orbit_density(3,d,R) for d in range(8)]
        assert all(v>F(1,2) for v in M)==(len(R)==3)
        checks+=len(M)
    for _ in range(25):
        R=V.basis([rng.randrange(64) for i in range(rng.randrange(7))])
        d=rng.randrange(64)
        Q=orbit_density(6,d,R)
        assert Q==F(1<<proj_rank(R,planes(d,6)),1<<len(planes(d,6)))
        checks+=1
    return checks

def direct_parity(n,x,z,prep):
    # The circuit on the logical data after a fixed-mask Pauli pad.
    A={a:V.sgn(phase(a,n)^dot(prep,a)) for a in range(1<<n)}
    B={a^x:v*V.sgn(dot(z,a^x)^phase(a^x,n)) for a,v in A.items()}
    p=axes(n)
    return F(sum(v*B[a^p] for a,v in B.items()),1<<n)

def square_checks():
    rng=Random(213571)
    c=0
    for n in (3,6):
        full=(1<<n)-1
        p=axes(n)
        union=set()
        for d in range(1<<n):union.update(V.subspace(planes(d,n)))
        assert len(union)==1<<n
        for _ in range(48):
            R=V.basis([rng.randrange(1<<n) for j in range(rng.randrange(n+1))])
            q=len(V.basis([v&(full^p) for v in R]))
            expected=F(1,1<<q)
            L=[]
            for x in V.subspace(R):
                g=direct_parity(n,x,rng.randrange(1<<n),rng.randrange(1<<n))
                assert abs(g)==int(not(x&(full^p)))
                L.append(g*g)
            assert sum(L)/len(L)==expected
            a=[]
            for d in range(1<<n):
                B=planes(d,n)
                v=F(1<<proj_rank(R,B),1<<len(B))
                r=len(V.subspace(B))
                z=sum(int(not (y&p)) for y in V.subspace(B))
                assert v<=F(1<<q,z)
                a.append(v)
            assert sum(a)/(1<<n)<= (1<<q)*F(17,32)**(n//3)
            c+=1
    return c

def affine_pad():
    rng=Random(213871)
    N=0
    for _ in range(32):
        n=rng.randrange(2,4)
        G=[]
        for j in range(rng.randrange(2,8)):
            op=rng.choice(["H","X","C","D"])
            k={"C":2,"D":rng.randrange(1,3),"H":1,"X":1}[op]
            G.append((op,*rng.sample(range(n),k)))
        C=G+list(reversed(G))
        h=sum(g[0]=="H" for g in C)
        if h>8:continue
        Q={}
        for w in range(1<<h):
            U=V.cols(n,C,w)
            assert all(len(a)==1 for a in U)
            shift=next(iter(U[0]))
            assert all(next(iter(a))==x^shift for x,a in enumerate(U))
            sign=V.anf([next(iter(a.values()))<0 for a in U],n)
            assert all(m.bit_count()<=1 for m in sign)
            Q[shift]=Q.get(shift,0)+1
        R=V.basis(sorted(Q))
        assert set(Q)==set(V.subspace(R)) and len(set(Q.values()))==1
        N+=1
    return N

if __name__=="__main__":
    print("PASS conditional projector/orbit checks",pair_checks(),
          "; parity/reset tradeoff",square_checks(),"; uniform affine Pauli pad tables",affine_pad())
