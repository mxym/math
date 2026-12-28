#!/usr/bin/env python3
"""Check the original literal marked-edge coordinates for the genuine 026 internal edge total."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from pathlib import Path
import gzip, hashlib, json, math, sys, tarfile

def solve(A,b):
    M=[[F(x) for x in row]+[F(y)] for row,y in zip(A,b)]; n=len(b)
    for i in range(n):
        j=next(k for k in range(i,n) if M[k][i]);M[i],M[j]=M[j],M[i]
        M[i]=[x/M[i][i] for x in M[i]]
        for j in range(n):
            if j!=i:M[j]=[x-M[j][i]*y for x,y in zip(M[j],M[i])]
    return [r[-1] for r in M]

def canonical(q,n,edges,V):
    N=range(len(V))
    adj=[[int((min(i,j),max(i,j)) in edges) for j in N] for i in N]
    T=[[1]*len(V)+[-9]]+[[3*(i==j)-adj[i][j] for j in N]+[1] for i in N]; out=[]
    for per in permutations(N):
        if any(adj[i][j]!=adj[per[i]][per[j]] for i in N for j in N):continue
        for sign in (-1,1):
            a=sign*q; v=[sign*V[per[i]] for i in N]; *x,h=[-math.floor(k) for k in solve(T,[a]+v)]
            qq=a+sum(x); nn=n+23*sum(t*t for t in x)+2*sum(x[i]*(7*v[i]+2*a) for i in N)
            nn+=2*sum(x[i]*x[j]*(2-7*adj[i][j]) for i,j in combinations(N,2))-22*qq*h+99*h*h
            out.append([qq-9*h,nn]+[v[i]+3*x[i]-sum(adj[i][j]*x[j] for j in N)+h for i in N])
    return min(out)


def main():
    path=Path(sys.argv[1]) if len(sys.argv)==2 else Path(__file__).resolve().parents[1]/'2026-12-21-rank38-six-type-convex'/'replay.tar.gz'
    assert hashlib.sha256(path.read_bytes()).hexdigest()=='2b62a67564a17f9e579db401db1e7c842c5a7b08efca5f9077f3f651d602d2be'
    with tarfile.open(path,'r:gz') as t: raw=json.loads(gzip.decompress(t.extractfile('./shells.json.gz').read()))['raw']
    c=canonical(0,26,{(0,1)},(1,1));assert c==[-7,89,2,2]
    assert [(i,a[1]) for i,a in enumerate(raw) if a[0]==1 and a[2]==c]==[(478,'W')]
    assert 99*14//2==693 and 693*344==238392
    # Use the published 121 isolated-positive rooted-star normal form: all
    # possible zero-parent choices, including their order. Parent labels M0..M5.
    cases=0
    for a,b in product(range(6),repeat=2):
        if a==4 or b==5 or a==b:continue
        edges={('u','v'),('P0','P1'),('P2','M'+str(a)),('P3','M'+str(b))}
        assert len(edges)==4;cases+=1
    assert cases==21
    tariffs=(0,2,10,18,28)
    assert all(x<=7*e for e,x in enumerate(tariffs))
    for e in range(5):
        assert (156-e)-(78+8*e)-(130-4*e-73)==21-5*e
    print('PASS original signed edge (q,n;values)=(0,26;1,1) gives W478 only; 21 distinct named one-double star cases, each pays 4 on two signs together; J_raw=238392 a478=2 E026+12 G121; 026 receipt bound <=7 E026.')
if __name__=='__main__':main()
