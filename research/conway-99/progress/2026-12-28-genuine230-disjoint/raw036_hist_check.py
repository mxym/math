#!/usr/bin/env python3
"""Actual signed 036 full-chart and double-coordinate histogram certificates."""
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
    file=Path(sys.argv[1]) if len(sys.argv)==2 else Path(__file__).resolve().parents[1]/'2026-12-21-rank38-six-type-convex'/'replay.tar.gz'
    assert hashlib.sha256(file.read_bytes()).hexdigest()=='2b62a67564a17f9e579db401db1e7c842c5a7b08efca5f9077f3f651d602d2be'
    with tarfile.open(file,'r:gz') as t:raw=json.loads(gzip.decompress(t.extractfile('./shells.json.gz').read()))['raw']
    def row(ty,edges,v):
        key=canonical(0,36,edges,v);ww=[ty,'W',key];cc=[ty,'C',key]
        assert ww in raw;ret=Counter({raw.index(ww):344})
        if cc in raw:ret[raw.index(cc)]-=343
        return ret
    R=Counter();M=Counter();C=Counter()
    for v in product(range(-2,3),repeat=2):
        r=row(0,set(),v);R.update(r)
        if v[0]==2:M.update({k:99*t for k,t in r.items()})
    for ty,edges,fac in [(0,set(),8316),(1,{(0,1)},1386)]:C.update({k:fac*t for k,t in row(ty,edges,(2,-2)).items()})
    assert R=={45:1376,47:1376,76:1376,95:688,138:1376,164:688,406:344,416:688,424:688}
    assert M=={i:34056 for i in (45,47,95,138,416)} and C=={416:2860704,778:476784}
    for a in range(3):
     for b in range(a,3):
      n=[[int((i,j) in ((a,b),(b,a))) for j in range(3)] for i in range(3)]
      R=sum(map(sum,n));M=sum(i*n[i][j] for i,j in product(range(3),repeat=2));C=sum(i*j*n[i][j] for i,j in product(range(3),repeat=2))
      P=sum(n[2]);H=sum(j*n[2][j] for j in range(3));s=n[2][2]
      assert [n[2][1],n[2][0],n[1][1],n[1][0],n[0][0]]==[H-2*s,P-H+s,C-4*H+4*s,M-2*P-C+3*H-2*s,R-2*M+2*P+C-2*H+s]
    print('PASS all 25 real 036 nonedge cells; three traced moments; each of six symmetric histogram directions.')
if __name__=='__main__':main()

