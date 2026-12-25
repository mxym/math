"""Reconstruct the entire rooted K2,3 multiset domain and certified symmetry orbits."""
from itertools import combinations,product,combinations_with_replacement,permutations
from functools import lru_cache
from collections import Counter,defaultdict
import sys,math
X=list(combinations(range(7),2))
def shape(l):
 E={}
 if l=='44':
  for v,c in [((0,1,2,3,0),(1,0)),((0,4,5,6,0),(0,1))]:
   for k,(a,b)in enumerate(zip(v,v[1:])):E[tuple(sorted((a,b)))]=tuple(x*(-1)**k for x in c)
 else:
  L=tuple(map(int,l));k=2
  for z,n in enumerate(L):
   path=[0]+list(range(k,k+n-1))+[1];k+=n-1
   for j,(a,b)in enumerate(zip(path,path[1:])):
    E[tuple(sorted((a,b)))]=tuple(x*(-1)**j for x in ((1,0),(0,1),(-1,-1))[z])
 return E
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def sc(a,u):return tuple(a*x for x in u)
def add(a,b):return tuple(i+j for i,j in zip(a,b))
def gmul(G,v):return tuple(dot(r,v)for r in G)
def valG(G,a,b):return dot(a,gmul(G,b))
def degsOK(deg):
 for e in range(64):
  A=[[0]*4 for _ in range(4)]
  for i,(x,y)in enumerate(combinations(range(4),2)):
   A[x][y]=A[y][x]=(e>>i)&1
  if tuple(map(sum,A))!=deg:continue
  if any(sum(x*y for x,y in zip(A[i],A[j]))>2-A[i][j]-int((i^j)!=3)for i,j in combinations(range(4),2)):continue
  return True
 return False
degsOK=lru_cache(None)(degsOK)
def grams(E):
 for u,v in product(range(1,5),repeat=2):
  for k in range(-7,8):
   G=((2*u,k),(k,2*v))
   if k*k>=4*u*v or any(valG(G,w,w) not in (2,4,6,8)for w in E.values()):continue
   yield G
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def cand(E,G,t,phys=0):
 Q={};T=E.get(t,(0,0));g=gmul(G,T)
 f=tuple(w for w in product(range(-3,4),repeat=2)if w>(0,0)and valG(G,w,w)==2)
 unit=(0,0)+(1,)*(2*len(f)); want=unit+unit
 V=[]
 for z in product(range(-4,5),repeat=2):
  if any(abs(dot(z,w))>1 for w in f):continue
  for e,w in E.items():
   y=dot(z,w)
   if e==t:lo,hi=0,2
   elif set(e)&set(t):lo,hi=(-4,0) if t in E else(0,0)
   else:lo,hi=-3,1
   if not lo<=y<=hi:break
  else:V.append(z)
 rows=set()
 for Z in combinations_with_replacement(V,4):
  if tuple(map(sum,zip(*Z)))!=g:continue
  W=tuple(sum(z[i]*z[j]for z in Z)for i,j in((0,0),(0,1),(1,1)))
  for zz in set(permutations(Z)):
   if phys and t in E and not degsOK(tuple(2-dot(T,z)for z in zz)):continue
   z=tuple((*s,*(int(dot(s,w)==v)for w in f for v in(1,-1)))for s in zz)
   r=add(z[0],z[1])+add(z[2],z[3]); c=add(z[0],z[2])+add(z[1],z[3])
   if any(r[i]>want[i]or c[i]>want[i] for i in range(len(want)) if i%len(unit)>=2):continue
   rows.add((r,c,W,tuple(sorted(zz))))
 return rows,want
E={(0,2):(1,0),(0,4):(-1,0),(1,3):(0,1),(1,4):(0,-1),(2,3):(-1,-1),(2,4):(0,1),(3,4):(1,0)}
def get(g):
 D={t:cand(E,g,t,True)[0]for t in X};want=cand(E,g,(0,1),True)[1]
 if any(not a for a in D.values()):return []
 base={};rhs=[want]*7;target=(7*g[0][0],7*g[0][1],7*g[1][1]);f=[(0,5),(0,6),(1,5),(1,6),(5,6)]
 for t in X:
  if t in f:continue
  assert len(D[t])==1
  r,c,v,z=next(iter(D[t]));i,j=t;rhs[i]=sub(rhs[i],r);rhs[j]=sub(rhs[j],c);target=sub(target,v);base[t]=z
 if any(any(rs) for rs in rhs[2:5]):return []
 parts=[]
 for i in (0,1):
  ps=[]
  for (r,s,v,z),(a,b,m,n)in product(D[i,5],D[i,6]):
   if add(r,a)==rhs[i]:ps.append((s,b,add(v,m),z,n))
  parts.append(ps)
 out=set()
 for (r,s,v,z),(a,b,y,q,w),(d,e,u,x,t)in product(D[5,6],*parts):
  if add(add(r,a),d)==rhs[5]and add(add(s,b),e)==rhs[6]and add(add(v,y),u)==target:
   mat=dict(base);mat.update(zip(f,(q,w,x,t,z)));out.add(tuple(mat[j]for j in X))
 return sorted(out)
