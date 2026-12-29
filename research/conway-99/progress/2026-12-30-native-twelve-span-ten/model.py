"""Integer columns only; no numerical solver."""
from fractions import Fraction as F
from itertools import combinations,permutations,product,combinations_with_replacement
from collections import defaultdict
from pathlib import Path
import json,runpy
pp=Path(__file__).resolve().parent
row=runpy.run_path(str(pp/'canon.py'))['row']
rep=json.loads((pp/'representatives.json').read_text());pairs=list(combinations(range(12),2))
def inv(H):
 A=[[F(v)for v in r]+[F(i==j)for j in range(9)]for i,r in enumerate(H)]
 for j in range(9):
  p=next(i for i in range(j,9)if A[i][j]);A[p],A[j]=A[j],A[p];s=A[j][j];A[j]=[v/s for v in A[j]]
  for i in range(9):
   if i==j or not A[i][j]:continue
   s=A[i][j];A[i]=[a-s*b for a,b in zip(A[i],A[j])]
 return [r[9:]for r in A]
def dot(x,y):return sum(i*j for i,j in zip(x,y))
def mv(M,v):return [dot(r,v)for r in M]
def jac(j,mat=None):
 adj=row(rep[j]);H=[[22 if a==b else (-5 if adj[a]>>b&1 else 4)for b in range(12)] for a in range(12)]
 K=inv([r[:9]for r in H[:9]])
 V=[mv(K,H[i][:9])for i in range(9,12)]
 if any(dot(a,H[k][:9])!=H[i][k]for i,a in enumerate(V,9)for k in range(9,12)):return H,None,None
 low3=[c for c in combinations(range(12),3)if all(H[a][b]==-5 for a,b in combinations(c,2))]
 z=[];bound=[]
 for v in range(512):
  x=[v>>u&1 for u in range(9)];tt=[dot([9*b-2 for b in x],w)+2 for w in V]
  if any(t not in(0,9)for t in tt):continue
  x+=list(map(lambda u:int(u//9),tt))
  if any(all(x[b]for b in c)and not any(x[s]and all(H[s][b]==-5 for b in c)for s in range(12))for c in low3):continue
  w=[9*b-2 for b in x[:9]];a=dot(w,mv(K,w))
  if a>28:continue
  ub=min(99,27//(a-1))if a>1 else 99
  z.append(tuple(x));bound.append(ub)
 return H,z,bound
def grp(H):
 g=defaultdict(list)
 for c in combinations(range(12),3):
  k=tuple(sum(H[a][i]for a in c)for i in range(12));g[k].append(c)
 return [v for v in g.values()if len(v)>1]
def cubes(H):
 gr=grp(H);assert len(gr)==4 and all(len(x)==2 for x in gr)
 V=[s for t in gr for s in t];assert all(H[i][j]==-5 for v in V for i,j in combinations(v,2))
 loc=[tuple(i for i,h in enumerate(V)if a in h)for a in range(12)];assert all(len(x)==2 for x in loc)
 graph=[{j for j,y in enumerate(V)if i!=j and len(set(x)&set(y))==1}for i,x in enumerate(V)]
 def d(i,j):return 0 if i==j else 1 if j in graph[i] else 2 if graph[i]&graph[j] else 3
 a0=[0,*sorted(graph[0])];sig=[tuple(d(i,k)for k in a0)for i in range(8)]
 G=[]
 for a in range(8):
  for w in permutations(sorted(graph[a])):
   coords=[tuple(d(i,k)for k in (a,)+w)for i in range(8)];pi=[coords.index(z)for z in sig]
   p=[loc.index(tuple(sorted(pi[i]for i in s)))for s in loc]
   assert all(H[i][j]==H[p[i]][p[j]] for i,j in pairs);G.append(p)
 assert len({tuple(g)for g in G})==48
 return gr,G
def domains(H,B):
 gr,G=cubes(H);V=[s for t in gr for s in t];lk={b:i for i,b in enumerate(B)}
 rb=[[lk[tuple(b[i]for i in p)] for b in B]for p in G]
 Z=[[(sum(b[i]for i in s)==2 and not b[a])for s in V for a in s]for b in B]
 # List order is stable (the 1296 permutations of three actual double sites).
 out={}
 for ps in product(permutations(range(3)),repeat=4):
  S=tuple(all(z[6*j+i]==z[6*j+3+h]for j,p in enumerate(ps)for i,h in enumerate(p))for z in Z)
  key=min(tuple(S[i]for i in r)for r in rb);out.setdefault(key,S)
 return list(out.values()),G
def vflag(B,inds):return [int(all(b[i]for i in inds))for b in B]
def model(H,B,q,late=False,cut=None):
 t=len(B);allc=list(combinations_with_replacement(range(t),3))if late else []
 K=[p for p in allc if all(not any(a*b for a,b in zip(B[i],B[j]))for i,j in combinations(p,2))and all(p.count(i)<=q[i] for i in set(p))]
 n=t+len(K);D={}
 def add(name,d,r,ineq=False):D[name]=(d,r,ineq)
 def pad(v):return list(v)+[0]*len(K)
 add('total',99,pad([1]*t))
 for i in range(12):add('i'+str(i),22,pad(vflag(B,[i])))
 for s,(i,j)in enumerate(pairs):add('p'+str(s),1 if H[i][j]==-5 else 8,pad(vflag(B,[i,j])))
 for i,j,k in combinations(range(12),3):
  if H[i][j]!=4 or H[i][k]!=4 or H[j][k]!=4:continue
  nm=':'+','.join(map(str,(i,j,k)));v=pad(vflag(B,[i,j,k]));add('u'+nm,4,v,True);add('l'+nm,-3,[-x for x in v],True)
 for i,v in enumerate(q):add('u'+str(i),v,[int(i==j)for j in range(n)],True)
 if not late:return D,K
 for i in range(t):
  c=[p.count(i)for p in K];a=[0]*t;a[i]=-7;add('s'+str(i),0,a+c)
  for j in range(12):
   a=[0]*t;a[i]=-4*(1-B[i][j]);w=[cnt*(sum(B[h][j]for h in p)-B[i][j]) for p,cnt in zip(K,c)]
   add('s%d:%d'%(i,j),0,a+w)
 for h,(z,cs)in enumerate(cut or []):
  v=[0]*t;s=0
  for sg,i in z:
   assert sg in (-1,1)and i in range(66);a,b=pairs[i];s+=sg*(1 if H[a][b]==-5 else 8);v=[x+sg*w for x,w in zip(v,vflag(B,[a,b]))]
  assert len(cs)==t and all(isinstance(k,int)for k in cs)
  r=[-k*(k+1)-12*x*x for k,x in zip(cs,v)]
  r+=[sum((2*cs[i]+1+v[i])*v[j] for a,i in enumerate(p) for b,j in enumerate(p)if a!=b) for p in K]
  add('cut'+str(h),2*s*s,r,True)
 return D,K
def orbits(G,B,K):
 l={b:i for i,b in enumerate(B)};m={k:j for j,k in enumerate(K)};t=len(B);L=[]
 for g in G:
  if not all(tuple(b[k]for k in g)in l for b in B):continue
  w=[l[tuple(b[k]for k in g)]for b in B];L.append(w+[t+m[tuple(sorted(w[i]for i in k))]for k in K])
 return [min(p[i]for p in L)for i in range(t+len(K))]
