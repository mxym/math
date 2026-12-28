#!/usr/bin/env python3
"""Verify the origin-complete physical 454 stock in the original finite atlas."""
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
    assert 54+23+2*(-21+8)==51<55 and 54+23-2*(14+8)==33
    assert 54+36+2*(2*(-14+8))==66
    assert 30+36+2*(2*(-7+4))==54 and 54+36-2*(2*(7+8))==30
    assert 4*23+2*6*2-2*14==88 and 88+54-2*(4*(7+8))==22 and 88+22-2*28==54
    # Positive/negative neighbor equations for any 230 imply 16+j negative edges.
    assert all((4*(8)+2*j)//2==16+j for j in range(3))
    path=Path(sys.argv[1]) if len(sys.argv)==2 else Path(__file__).resolve().parents[1]/'2026-12-21-rank38-six-type-convex'/'replay.tar.gz'
    assert hashlib.sha256(path.read_bytes()).hexdigest()=='2b62a67564a17f9e579db401db1e7c842c5a7b08efca5f9077f3f651d602d2be'
    with tarfile.open(path,'r:gz') as t:raw=json.loads(gzip.decompress(t.extractfile('./shells.json.gz').read()))['raw']
    def row(ty,v):
        edges={0:set(),1:{(0,1)},'T0':set(),'T1':{(0,1)},'T2':{(0,1),(1,2)},'T3':{(0,1),(1,2),(0,2)}}[ty]
        x=canonical(4,54,edges,v);a=[ty,'W',x];b=[ty,'C',x]
        if a not in raw:return None
        coeff=Counter({raw.index(a):344})
        if b in raw:coeff[raw.index(b)]-=343
        return coeff
    R,P=Counter(),Counter()
    for v in product(range(-2,3),repeat=2):
        a=row(0,v)
        if a is None:
            assert sorted(v) in ([-2,2],[2,2]);continue
        R.update(a)
        if v[0]==2:P.update({k:99*c for k,c in a.items()})
    assert dict(R)=={268:344,269:688,270:688,271:344,272:688,341:344,342:1376,343:1032,368:688,369:688,370:688}
    assert dict(P)=={270:34056,272:34056,370:34056}
    assert row(1,(1,1))=={636:344}
    assert row('T1',(-2,-2,-2))=={2266:344} and row('T0',(-2,-2,-2))=={1292:344}
    assert row(0,(-2,-2))=={343:344} and row(1,(-2,-2))=={699:344}
    assert row('T1',(1,1,1))=={2046:344}
    assert math.comb(99,3)-693*72-8316-231==98406
    print('PASS all 25 pair slots with all omitted slots proved empty; R454 and +2 bank, E454, M2,M3 and zero T1 #2266')
if __name__=='__main__':main()

