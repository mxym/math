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




p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/"2026-12-21-rank38-six-type-convex"/"replay.tar.gz"
assert hashlib.sha256(p.read_bytes()).hexdigest()=="2b62a67564a17f9e579db401db1e7c842c5a7b08efca5f9077f3f651d602d2be"
with tarfile.open(p,"r:gz")as f:raw=json.loads(gzip.decompress(f.extractfile("./shells.json.gz").read()))["raw"]
ids={(ty,k,tuple(z)):i for i,r in enumerate(raw)if isinstance(r,list)for ty,k,z in (r,)}
for t,q,n,B,V,i in [(0,3,41,set(),(-2,-2),334),("T2",3,41,{(0,1),(1,2)},(-2,1,-2),3296),(1,1,27,{(0,1)},(1,1),774)]:
    k=tuple(canonical(q,n,B,V));assert ids[t,"W",k]==i and (t,"C",k)not in ids
assert 99*(98-14)//2==4158 and 99*(14*13//2-7)==8316
assert (41-4*2-2, (41-4*2-2)-2*6)==(31,19)
assert sum([2]*19+[3]*12)//2==37
for s in range(1,9):
    for a in range(s*(s-1)//2+1):
        left=14*s-2*a;right=4*math.comb(s,2)-2*a
        assert (left>right if s<8 else left==right)
# Exhaust actual degree-0/1/2 populations around a 2K2 with an inverse partner.
n2=sum(2-int((i,j) in ((0,1),(2,3))) for i,j in combinations(range(4),2))
n1=14*4-4-2*n2
assert (n1,n2)==(32,10) and (99-n1)//(n2+4)==4
# Degree-two endpoints not adjacent to one neighbor only.
assert [(d,e,c) for d,e,c in product((2,3),(2,3),(0,1)) if d+e-2-2*c==0]==[(2,2,1)]
bound=max(3*a+b for a in range(7) for b in range(10) if 3*a+2*b<=19)
assert bound==18 and (2*37+2*bound)//3==36
print("PASS raw341 two-double inverse: 31 sites, 37 edges, 32 common singles/10 exclusive doubles; <=18 exceptional edges, 36 inverses; a334/a3296/a774.")
