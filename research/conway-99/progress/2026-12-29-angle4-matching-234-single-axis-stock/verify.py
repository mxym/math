#!/usr/bin/env python3
"""Check raw charge-two norm-34 edge and path invoices."""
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
    for tp,ed,n,k,idx in [(1,{(0,1)},2,[-7,89,2,2],478),('T2',{(0,1),(1,2)},3,[-7,89,2,2,2],2658)]:
        assert canonical(2,34,ed,(1,)*n)==k
        assert [(i,r[1])for i,r in enumerate(raw)if isinstance(r,list)and len(r)>2 and r[0]==tp and r[2]==k]==[(idx,'W')]
    assert 34+(3*23+2*3*(-5))-2*3*11==7<11
    for e in range(3,7):assert 34+(4*23+2*(-5*e+2*(6-e)))-2*4*11==62-14*e<22
    cnt=Counter()
    for s in range(7):
        pairs=list(combinations(range(s),2)); subs=[[(i,j) for i,j in pairs if i in S and j in S]for S in combinations(range(s),4)]
        for m in range(1<<len(pairs)):
            E={q for j,q in enumerate(pairs) if m>>j&1}
            if any(all(q in E for q in combinations(v,2))for v in combinations(range(s),3))or any(sum(q in E for q in L)>=3 for L in subs):continue
            d=[sum(i in q for q in E)for i in range(s)];e=len(E);w=sum(math.comb(v,2)for v in d)
            iso=sum(d[i]==d[j]==1 for i,j in E);assert iso==e-2*w
            if s==6 and sorted(d)==[0,0,1,1,1,1]:assert iso==2
            if s==6 and sorted(d)==[1]*6:assert iso==3
            cnt[s]+=1
    assert 693*344==238392 and (99*math.comb(14,2)-3*231)*344*2==5721408
    print('literal W edge 478 and induced P3 2658 exact; q=-1 norm7, q=-2 norm<=20; charge2 +1 graphs by order',dict(cnt))
    print('2M <= N(2K2+2I)+3N(3K2) <= 238392a478-5721408a2658; PASS')
if __name__=='__main__':main()
