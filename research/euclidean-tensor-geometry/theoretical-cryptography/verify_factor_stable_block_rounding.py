#!/usr/bin/env python3
"""Exact real rational regression checks for stable pure-block simulation."""
from fractions import Fraction as F
from itertools import product
from math import isqrt
from random import Random

if not __debug__:
    raise RuntimeError("Run without -O.")

def dot(u,v): return sum(a*b for a,b in zip(u,v))
def norm(u): return dot(u,u)
def dist2(u,v): return 1-dot(u,v)**2/(norm(u)*norm(v))

def word(z, rows): return sum((z>>j&1)<<i for i,j in enumerate(rows))
def embed(z, rows): return sum((z>>i&1)<<j for i,j in enumerate(rows))

def kron(blocks, rows):
    rows=list(rows)
    sites=[([rows.index(j) for j in S],v) for S,v in sorted(blocks.items())]
    assert sorted(j for S,_ in sites for j in S)==list(range(len(rows)))
    ret=[]
    for z in range(1<<len(rows)):
        v=F(1)
        for S,w in sites: v*=w[word(z,S)]
        ret.append(v)
    return ret

def outer_reduction(v, n, rows):
    rows=tuple(rows); ds=1<<len(rows)
    rest=[j for j in range(n) if j not in rows]
    ii=[embed(z,rows) for z in range(ds)]
    jj=[embed(z,rest) for z in range(1<<len(rest))]
    norm2=norm(v)
    return [[sum(v[i|k]*v[j|k] for k in jj)/norm2 for j in ii] for i in ii]

def tprod(A,B):
    return [
        [A[i][j]*B[k][l] for j in range(len(A)) for l in range(len(B))]
        for i in range(len(A)) for k in range(len(B))]
def block_reduction(B,S):
    R=[[F(1)]]; order=[]
    # Use little-endian order: the earlier factors are the low bits.
    for C,v in sorted(B.items()):
        I=[j for j in C if j in S]
        if not I: continue
        r=outer_reduction(v,len(C),[C.index(j) for j in I])
        R=tprod(r,R);order+=I
    idx=[[S.index(j) for j in order][k] for k in range(len(order))]
    assert sorted(order)==list(S)
    pp=[word(z,idx) for z in range(1<<len(S))]
    return [[R[i][j] for j in pp] for i in pp]

def matvec(M,v): return [dot(a,v) for a in M]
def cut_psd(M):
    M=[row[:] for row in M]
    while M:
        n=len(M)
        if any(M[i][i]<0 for i in range(n)): return False
        if any(M[i][i]==0 and any(M[i]) for i in range(n)): return False
        i=next((i for i in range(n) if M[i][i]>0),None)
        if i is None: return True
        J=[j for j in range(n) if j!=i]
        M=[[M[r][c]-M[r][i]*M[i][c]/M[i][i] for c in J] for r in J]
    return True

def recover(B,kappa):
    p=[]
    threshold=1-kappa*kappa/4
    for C,v in sorted(B.items()):
        w=[]
        for s in range(1,1<<len(C)):
            R=outer_reduction(v,len(C),[j for j in range(len(C)) if s>>j&1])
            n=len(R)
            if not cut_psd([[(threshold if i==j else F(0))-R[i][j]
                             for j in range(n)] for i in range(n)]):
                w.append(s)
        D={}
        for i,c in enumerate(C):
            D.setdefault(tuple(s>>i&1 for s in w),[]).append(c)
        p.extend(tuple(u) for u in D.values())
    return sorted(p)

def rough_round(v, prec=46):
    L=max(map(abs,v))
    assert L>0
    scale=1<<prec
    return [F(round(a/L*scale),scale) for a in v]

def topcol(R,powers=12,prec=46):
    cols=[]
    for j in range(len(R)):
        v=[F(i==j) for i in range(len(R))]
        for _ in range(powers): v=matvec(R,v)
        cols.append(v)
    return rough_round(max(cols,key=norm),prec)

def wcheck():
    r=Random(360)
    for h in range(2,7):
        for _ in range(20):
            V={(i,):[F(1),F(0)] for i in range(h)}
            w=[F(1)]+[F(r.randrange(-20,21),5000) for _ in range((1<<h)-1)]
            v=kron(V,tuple(range(h)))
            s=dist2(v,w)
            assert s<=F(1,16*h)
            P={(j,):topcol(outer_reduction(w,h,(j,))) for j in range(h)}
            t=dist2(v,kron(P,tuple(range(h))))
            assert t<=s*(1+6*s)**2+F(1,1<<50)
    x=F(1,20);w=[F(1),x,x,2*x*x];v=[F(1),F(0),F(0),F(0)]
    P={(j,):topcol(outer_reduction(w,2,(j,))) for j in range(2)}
    d=dist2(v,kron(P,(0,1)))
    assert dist2(v,w)+F(1,10**7)<d<dist2(v,w)*(1+6*dist2(v,w))**2
    print("PASS 100 rational retractions and strict cubic-scale amplification fixture")

def rot(c,s):
    return [[c,0,0,-s],[0,1,0,0],[0,0,1,0],[s,0,0,c]]
SWAP=[[int(i==((j>>1)|((j&1)<<1))) for j in range(4)] for i in range(4)]

def apply(v, rows, U):
    mask=sum(1<<j for j in rows)
    idx=[embed(i,rows) for i in range(1<<len(rows))]
    return [sum(U[word(z,rows)][j]*v[(z&~mask)|k] for j,k in enumerate(idx)) for z in range(len(v))]

def update(B, gate, wires):
    M={C:v for C,v in B.items() if set(C)&set(wires)}
    C=tuple(sorted(j for block in M for j in block))
    assert len(C)<=4
    v=apply(kron(M,C),[C.index(j) for j in wires],gate)
    out={C0:v0 for C0,v0 in B.items() if C0 not in M}
    out[C]=rough_round(v)
    return out

def cases():
    n=8; T=[]; pairs={}
    q=F(1,1<<22);g=(1-q*q)/(1+q*q);h=2*q/(1+q*q)
    weak=rot(g,h);rev=rot(g,-h)
    G=rot(F(3,5),F(4,5));R=rot(F(3,5),F(-4,5))
    def record(U,W,A=None):
        P=[tuple(sorted((i,j))) for i,j in pairs.items()]
        active=set(i for S in P for i in S)
        P+= [(i,) for i in range(n) if i not in active]
        T.append((U,W,A,sorted(P)))
    for i in range(n//2):
        pairs[i]=4+i
        record(G,(i,4+i),G)
    for i,j in [(4,5),(5,6),(6,7),(4,6),(4,7),(5,7)]:
        record(weak,(0,1))
        pairs={k:(j if v==i else i if v==j else v) for k,v in pairs.items()}
        record(SWAP,(i,j),SWAP)
        record(rev,(0,1))
        k=(i+j)%4;u=pairs.pop(k)
        record(R,(k,u),R)
        pairs[k]=u
        record(G,(k,u),G)
    return n,T

def complete():
    n,steps=cases();T=len(steps);k=F(1,2)
    ceil=lambda x: isqrt(x-1)+1
    zet=min(F(1,32),F(1,8*(ceil(n)+ceil(T))),k/4)
    ds=zet/(16*T)
    B={(i,):[F(1),F(0)] for i in range(n)}
    C=dict(B)
    truth=[F(i==0) for i in range(1<<n)]
    ref=truth[:]
    for j,(U,W,A,P) in enumerate(steps,1):
        truth=apply(truth,W,U)
        if A is not None: ref=apply(ref,W,A)
        assert dist2(truth,ref)<=ds**2
        w=update(B,U,W)
        auto=recover(w,k)
        assert auto==P
        B={S:topcol(block_reduction(w,S)) for S in auto}
        p=[]
        # Allowed alternate supplied schedules group the two current singletons.
        singles=[u[0] for u in P if len(u)==1]
        p+=[u for u in P if len(u)>1]
        p+=[tuple(singles[i:i+2]) for i in range(0,len(singles),2)]
        w=update(C,U,W); C={S:topcol(block_reduction(w,S)) for S in sorted(p)}
        for A in [B,C]:
            v=kron(A,tuple(range(n)))
            assert dist2(v,truth)<=(8*j*ds)**2
    v=kron(B,tuple(range(n)))
    acceptance=lambda x: sum(y*y for i,y in enumerate(x) if i&1)/norm(x)
    assert abs(acceptance(v)-acceptance(truth))<=zet/2
    print("PASS",T,"actual changing-block gates, supplied and recovered schedules and physical output")

if __name__=="__main__":
    wcheck()
    complete()
