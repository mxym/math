#!/usr/bin/env python3
"""Recover every true-337 signed three-site flag in the original rank-38 atlas."""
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




from math import factorial
E=[(0,1),(1,2),(0,2)]
S=[-1,0,1]
h={-1:35,0:62,1:2}
# B is the positive-charge 337 population, theta the total number of all-negative triangles.
def allflags(theta):
 neg,zero,pos=S
 # root color, number of positive neighbours -> multiplicity
 profile=[(-1,0,17),(-1,1,16),(-1,2,2),(0,0,54),(0,1,8),(1,0,2)]
 tr={(-1,-1,-1):theta,(-1,-1,0):39-3*theta,(-1,0,0):147+3*theta,(0,0,0):31-theta,(-1,-1,1):6,(-1,0,1):8}
 assert sum(tr.values())==231
 deg=lambda r,a:{1:a,-1:a+4*r+6,0:8-4*r-2*a}
 def sub(mask,cc):
  if not mask:return h[cc[0]]*(h[cc[1]]-(cc[0]==cc[1]))*(h[cc[2]]-cc[:2].count(cc[2]))
  ed=[p for i,p in enumerate(E) if mask>>i&1]
  if len(ed)==1:
   (u,v),=ed;k=3-u-v
   return sum(n*deg(r,a)[cc[v]]*(h[cc[k]]-(cc[u]==cc[k])-(cc[v]==cc[k])) for r,a,n in profile if r==cc[u])
  if len(ed)==2:
   (u,),= [tuple(set(ed[0])&set(ed[1]))];v,w=tuple(set(range(3))-{u})
   return sum(n*deg(r,a)[cc[v]]*(deg(r,a)[cc[w]]-(cc[v]==cc[w])) for r,a,n in profile if r==cc[u])
  return tr.get(tuple(sorted(cc)),0)*math.prod(factorial(z)for z in Counter(cc).values())
 def induced(j,c):
  return sum((-1)**(k.bit_count()-j.bit_count())*sub(k,c)for k in range(8)if k&j==j)
 return {(e,c):induced((1<<e)-1,c)for e in range(4)for c in product(S,repeat=3)}
def charts(path):
 assert hashlib.sha256(path.read_bytes()).hexdigest()=='2b62a67564a17f9e579db401db1e7c842c5a7b08efca5f9077f3f651d602d2be'
 with tarfile.open(path,'r:gz')as f:raw=json.loads(gzip.decompress(f.extractfile('./shells.json.gz').read()))['raw']
 ids={(ty,k,tuple(z)):i for i,r in enumerate(raw)if isinstance(r,list)for ty,k,z in (r,)}
 p=allflags(0);pp=allflags(1);CT=[sum(v for (j,c),v in p.items()if j==e)for e in range(4)]
 assert CT[1:]==[99792,16632,1386] and sum(x*y for x,y in zip(CT,(1,3,3,1)))==99*98*97
 out={}
 for (e,c),v in p.items():
  shape=tuple(canonical(3,37,set(E[:e]),c));key='T'+str(e),'W',shape
  assert ('T'+str(e),'C',shape)not in ids
  if key not in ids:assert v==0==pp[e,c];continue
  ix=ids[key];row=(344*CT[e],v,pp[e,c]-v)
  assert ix not in out or out[ix]==row
  out[ix]=row
 assert out[3957]==(344*1386,78,-6) and out[3488]==(344*16632,154,-6)
 assert out[2813][1:]==(0,0) and out[3703][1:]==(0,0)
 return out
if __name__=='__main__':
 p=Path(sys.argv[1])if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'2026-12-21-rank38-six-type-convex'/'replay.tar.gz'
 out=charts(p);print('rows',len(out),'all 108 ordered physical triple colors; zero rows',sum(v==w==0 for c,v,w in out.values()))
 if '--dump'in sys.argv: print(json.dumps(out))
