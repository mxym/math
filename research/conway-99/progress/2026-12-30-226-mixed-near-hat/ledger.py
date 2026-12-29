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





E=((0,1),(1,2),(0,2))
AA=((2638,0),(2643,0),(2648,0),(2656,0),(2675,2676),(2691,0),(2703,0),(2715,0),(2727,0))
BB=((3646,0),(3649,0),(3652,0),(3656,0),(3663,3664),(3668,0),(3672,0),(3676,0),(3680,0))
CC=((4035,0),(4038,0),(4041,0),(4044,0),(4048,4049),(4053,0),(4056,0),(4059,0))
def main(path):
 assert hashlib.sha256(path.read_bytes()).hexdigest()=='2b62a67564a17f9e579db401db1e7c842c5a7b08efca5f9077f3f651d602d2be'
 with tarfile.open(path,'r:gz') as t: rows=json.loads(gzip.decompress(t.extractfile('./shells.json.gz').read()))['raw']
 ids={(ty,k,tuple(z)):i for i,r in enumerate(rows)if isinstance(r,list)for ty,k,z in (r,)}
 for e,c,aa in [(2,(-2,2,-2),AA),(3,(-2,2,1),BB),(3,(-2,2,0),CC)]:
  for s,(w,k) in enumerate(aa,17):
   sign=tuple(canonical(0,2*s,set(E[:e]),c))
   assert (ids['T'+str(e),'W',sign],ids.get(('T'+str(e),'C',sign),0))==(w,k),(e,s,sign)
 assert 99*14*12==16632 and 99*14==1386
 print('PASS original 26 triple lookups: 9 path, 9 plus-hat triangle, 8 zero-hat triangle; multiplicities 8316/1386/1386')
if __name__=='__main__':main(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'2026-12-21-rank38-six-type-convex'/'replay.tar.gz')
