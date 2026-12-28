#!/usr/bin/env python3
"""Recover every true-337 signed three-site flag in the original rank-38 atlas."""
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





from pathlib import Path
if __name__=='__main__':
 p=Path(sys.argv[1])if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'2026-12-21-rank38-six-type-convex'/'replay.tar.gz'
 assert hashlib.sha256(p.read_bytes()).hexdigest()=='2b62a67564a17f9e579db401db1e7c842c5a7b08efca5f9077f3f651d602d2be'
 with tarfile.open(p,'r:gz')as fp:raw=json.loads(gzip.decompress(fp.extractfile('./shells.json.gz').read()))['raw']
 ids={(t,h,tuple(s)):i for i,w in enumerate(raw) if isinstance(w,list) for t,h,s in [w]}
 es={(0,1)}
 expected={(-2,-1):617,(-2,0):645,(-2,1):539,(-2,2):540,(-1,-1):646,(-1,0):574,(-1,1):577,(-1,2):579,(0,0):475,(0,1):476,(0,2):477,(1,1):478}
 for a,b in product(range(-2,3),repeat=2):
  s=tuple(canonical(2,34,es,[a,b]));assert (1,'C',s)not in ids
  assert ids.get((1,'W',s))==expected.get(tuple(sorted((a,b))))
 print('PASS all 25 ordered charge2 norm34 physical edge charts, no native rows, 12 distinct W labels')
