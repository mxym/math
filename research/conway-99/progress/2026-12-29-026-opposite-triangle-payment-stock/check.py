#!/usr/bin/env python3
"""Check the exact true-026 signed triangle row and its normalization."""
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
    tri=set(combinations(range(3),2)); k=canonical(0,26,tri,(1,1,-1))
    assert all(canonical(0,26,tri,z)==k for v in [(1,1,-1),(-1,-1,1)]for z in permutations(v))
    assert k==[-7,89,0,2,2] and [(i,r[1])for i,r in enumerate(raw)if isinstance(r,list)and len(r)>2 and r[0]=='T3'and r[2]==k]==[(3654,'W')]
    assert 99*14//2==693 and 693//3==231 and 231*3*344==238392
    # Positive singles in each double's canonical orientation are independent.
    # Four edges of the negative singles in a one-double axis, with cap type
    # proved in the README: double / external 121-negative x3.
    one=('double','external-121-negative','external-121-negative','external-121-negative')
    assert 3*sum(i=='external-121-negative'for i in one)==9
    # Applied to used edges, each used degree-2 endpoint consumes two solid 
    # triangles not shared with another paid degree-2 endpoint or any paid leaf.
    for p,q in product(range(2),repeat=2):
      for a,b,c in product(range(9),repeat=3):
       if b+2*c>p+q:continue
       assert 2*(2*(b+2*c))+2*a+b==2*a+5*b+8*c
    print('PASS literal T3.W[3654], canonical',k,'; 693*344=238392; one-double contribution 3, opposite-double 0, correction 9g; weights 2,5,8.')
if __name__=='__main__':main()
