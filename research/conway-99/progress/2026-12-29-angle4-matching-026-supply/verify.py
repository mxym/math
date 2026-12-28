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
    edge={(0,1)};p3={(0,1),(1,2)}
    for q,n,ed,v,tp,j in ((0,26,edge,(1,1),1,478),(2,34,edge,(1,1),1,478),(2,34,p3,(1,1,1),'T2',2658),(1,21,p3,(1,0,1),'T2',2658)):
        k=canonical(q,n,ed,v);assert [(i,r[1])for i,r in enumerate(raw)if isinstance(r,list)and len(r)>2 and r[0]==tp and r[2]==k]==[(j,'W')]
    assert 36+26-28==34 and 53+34-66==21 and 53+21-40==34
    # p,r,q,s indexed 0,1,2,3; formal coefficients d0,d1,d2,d3,F0
    def vec(r):return tuple(sum(x==j for x in r)for j in range(5))
    def dif(a,b):return tuple(x-y for x,y in zip(a,b))
    def plus(a,b):return tuple(x+y for x,y in zip(a,b))
    for p,r,q,s in ((0,1,2,3),(1,0,3,2)):
        f=vec((4,));yp=dif(dif(vec((p,)),vec((q,))),f);ep=vec((p,s));en=vec((r,q))
        assert dif(ep,yp)==plus(vec((q,s)),f) and plus(en,yp)==dif(vec((p,r)),f)
    out=[]
    for e in range(5):
        assert sum(math.comb(e,t)for t in range(min(e,2)+1))>=1
        bw=0
        for graph in range(1<<(e*e)):
            if any(sum((graph>>(i*e+j))&1 for j in range(e))>2 for i in range(e)):continue
            if any(sum((graph>>(i*e+j))&1 for i in range(e))>2 for j in range(e)):continue
            bw=max(bw,graph.bit_count())
        assert bw==min(e*e,2*e);out.append(bw)
    print('both shell reflections and four literal rows PASS; all bipartite payments e=0..4',out)
if __name__=='__main__':main()
