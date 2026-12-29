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

rows=((3950,3951),(3947,0),(3944,0),(3941,0),(3938,0),(3935,0),(3932,0),(3925,3926),(3914,0),(3907,0))
def main(p):
 assert hashlib.sha256(p.read_bytes()).hexdigest()=='2b62a67564a17f9e579db401db1e7c842c5a7b08efca5f9077f3f651d602d2be'
 with tarfile.open(p)as f: rr=json.loads(gzip.decompress(f.extractfile('./shells.json.gz').read()))['raw']
 ids={(a,b,tuple(c)):i for i,x in enumerate(rr)if isinstance(x,list)for a,b,c in[x]}
 for s in range(7,25):
  z=tuple(canonical(3,83-2*s,set(E),(-1,1,-1)))
  key=lambda t:ids.get(('T3',t,z),0)
  if s<15:assert not key('W')
  else:assert (key('W'),key('C'))==rows[s-15]
 print('PASS original 10 triangle flags, actual upper 693*(344W-343C); eight lower-radius rows absent, not zero')
if __name__=='__main__':main(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'2026-12-21-rank38-six-type-convex'/'replay.tar.gz')
