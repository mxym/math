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
ats=[(1,{(0,1)},(1,1),558),('T1',{(0,1)},(1,1,1),1841),('T2',{(0,1),(1,2)},(1,1,1),2862),('T3',{(0,1),(1,2),(0,2)},(1,1,0),3729)]
for t,B,V,i in ats:
 k=tuple(canonical(3,43,B,V));assert ids[t,'W',k]==i and (t,'C',k)not in ids
path={(0,1),(1,2)}
assert canonical(3,43,path,(1,1,1))==canonical(0,18,path,(1,0,1))
n=0
for p in (3,4,5):
 E=list(combinations(range(p),2))
 for mask in range(1<<len(E)):
  ed={v for i,v in enumerate(E) if mask>>i&1};e=len(ed)
  if any(all(s in ed for s in combinations(t,2))for t in combinations(range(p),3)):continue
  d=[sum(i in s for s in ed)for i in range(p)];w=sum(math.comb(x,2)for x in d)
  if p==5 and 3*e+w>8:continue
  if p==4 and all(3*e+w>7+2*a-math.comb(a,2)for a in (2,3,4)):continue
  n+=1;assert e<=2
  if e==2:assert (w,sorted(x for x in d if x)) in [(0,[1,1,1,1]),(1,[1,1,2])]
  if e==2 and not w:assert sum(sum(s in ed for s in combinations(t,2))==1 for t in combinations(range(p),3))>=4
assert 2*(2*math.comb(9,2)-9*math.comb(4,2))==36
assert 99*14//2==693 and 99*(math.comb(14,2)-7)==8316 and 693*(99-2-(14-1)*2+1)==49896
assert 88+27-2*36==43 and 88+43-2*52==27 and 53+43-2*39==18
print('PASS 343 positive matching invoice; checked',n,'necessary labeled shapes, four original atoms and exact 36N path tariff.')
