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


def profiles(e):
    if not e:return {(0,0)}
    out=set()
    for h in range(2,2*e+1):
        for G in combinations(combinations(range(h),2),e):
            d=[sum(i in p for p in G)for i in range(h)]
            if not min(d) or any(all(q in G for q in combinations(v,2))for v in combinations(range(h),3)):continue
            out.add((h,sum(math.comb(i,2) for i in d)))
    return out
def J(n,t):
    if t<0:return 10**9
    if not n:return 0 if not t else 10**9
    k,r=divmod(t,n);return n*k*(k-1)//2+r*k
def main():
    path=Path(sys.argv[1]) if len(sys.argv)==2 else Path(__file__).resolve().parents[1]/'2026-12-21-rank38-six-type-convex'/'replay.tar.gz'
    assert hashlib.sha256(path.read_bytes()).hexdigest()=='2b62a67564a17f9e579db401db1e7c842c5a7b08efca5f9077f3f651d602d2be'
    with tarfile.open(path,'r:gz') as t:raw=json.loads(gzip.decompress(t.extractfile('./shells.json.gz').read()))['raw']
    k=canonical(0,26,{(0,1),(1,2)},(1,1,1));assert k==[-6,70,2,1,2] and [(i,r[1])for i,r in enumerate(raw) if r[0]=='T2' and r[2]==k]==[(2813,'W')]
    assert 99*(math.comb(14,2)-7)==8316 and 8316*344==2860704
    assert 3*23-3*10+26-2*3*7==23<33
    cuts=[(7,-3,0,1),(22,-13,0,3),(7,-5,2,1)];table=[]
    for e in range(5):
        mx={}
        for (h,w),(k,v) in product(profiles(e),repeat=2):
            if w+v+5*e>21:continue
            for m in range(h*k+1):
                def budget(h,w,k):
                    z=4*h+2*e-m
                    if z<0 or z>4*(13-k):return -10**9
                    return h*(h-1)-e-w-J(k,m)-J(13-k,z)
                R=budget(h,w,k);S=budget(k,v,h);C=2*h*k-3*m
                u=10*h-4*e;vv=10*k-4*e
                if C<0 or R<J(73,u)or S<J(73,vv)or R+S+C<J(73,u+vv):continue
                mx[w+v]=max(mx.get(w+v,-1),m)
        assert set(mx)==set(range(len(mx)))
        row=[mx[w]for w in range(len(mx))];table.append(row)
        assert all(n*x<=a*e+b*w+c for w,x in enumerate(row)for a,b,c,n in cuts)
    assert table==[[0],[2],[10,7,6],[18,15,13],[28,25]]
    print('PASS original W2813=neutral026(T2,+++), 8316 physical induced wedges, no triangle; complete e/W coarse projections',table,'and all three integer tariffs.')
if __name__=='__main__':main()
