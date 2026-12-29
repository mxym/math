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
for t,E,S,i in [(1,{(0,1)},(1,1),774),("T2",{(0,1),(1,2)},(1,0,1),2705)]:
 k=tuple(canonical(1,27,E,S));assert ids[t,"W",k]==i and (t,"C",k)not in ids
assert 99*14//2==693 and 99*(14*13//2-7)==8316
pairs=[3,12,48]; iso=192
pc=int.bit_count
par=lambda m:tuple(pc(m&e)%2 for e in pairs)
boards=0
for c in range(256):
 if pc(c)!=4 or c&iso!=iso:continue
 cand=[l for l in range(256)if pc(l)==3 and par(c)==par(l) and pc(l&c)<=1]
 for l,r in combinations(cand,2):
  if pc(l&r)>1:continue # besides their common centre
  assert len({e for e in pairs if any((m&e)==e for m in (l,r,c))})==3
  boards+=1
assert boards
print("PASS reflection tariff",boards,"three-cap path diagrams; raw edge a774 and zero cap a2705")
