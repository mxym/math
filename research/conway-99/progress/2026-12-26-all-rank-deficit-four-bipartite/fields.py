from shapes import *
from math import isqrt
from math import prod
from itertools import combinations_with_replacement as cwr
import sys
from functools import lru_cache
V=list(combinations(range(7),2))
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def mul(g,w):return tuple(dot(r,w)for r in g)
def form(g,w,t):return dot(w,mul(g,t))
def det(g):
 if len(g)==1:return g[0][0]
 if len(g)==2:return g[0][0]*g[1][1]-g[0][1]**2
 return sum(g[0][i]*(g[1][(i+1)%3]*g[2][(i+2)%3]-g[1][(i+2)%3]*g[2][(i+1)%3])for i in range(3))
def grams(e,w):
 k=len(w[0]);ix=list(combinations(range(k),2))
 for di in product((2,4,6,8),repeat=k):
  for v in product(*(range(-isqrt(di[i]*di[j]),min(4,isqrt(di[i]*di[j]))+1)for i,j in ix)):
   g=[list([0]*k)for _ in range(k)]
   for i in range(k):g[i][i]=di[i]
   for (i,j),h in zip(ix,v):g[i][j]=g[j][i]=h
   if det(g)<0:continue
   t=[mul(g,z)for z in w]
   if any(dot(z,v)not in(2,4,6,8)for z,v in zip(w,t)):continue
   if any(dot(w[i],t[j])>(0 if set(e[i])&set(e[j])else 4)for i in range(len(e))for j in range(i)):continue
   yield tuple(map(tuple,g))
def cells(E,G):
 k=len(G);H=list(E);W=list(E.values());src=tuple((t in E)for t in V);targets=[mul(G,E.get(t,(0,)*k))for t in V];S=range(k)
 # Actual independent basis fields are the named free columns, all true missing tile fields.
 if det(G):nker=[]
 else:nker=list(zip(*null(G)))
 Z=[z for z in product(range(-4,3),repeat=k)if all(not dot(z,p)for p in nker)]
 zf={z:tuple(dot(z,w)for w in W)for z in Z};short={u for u in product(range(-2,3),repeat=k)if u>(0,)*k and form(G,u,u)==2};Z=[z for z in Z if all(abs(dot(z,f))<=1 for f in short)]
 opts=[]
 for i,t in enumerate(V):
  rs=[((0,2)if t==h else(-4 if src[i]else 0,0)if set(t)&set(h)else(-3,1))for h in H]
  v=[z for z in Z if all(a<=h<=b for (a,b),h in zip(rs,zf[z]))];target=targets[i]
  oo=defaultdict(list);M=set()
  for a,b in cwr(v,2):oo[tuple(x+y for x,y in zip(a,b))].append((a,b))
  for s,a in oo.items():
   T=tuple(x-y for x,y in zip(target,s))
   if T<s:continue
   for h in a:
    for j in oo.get(T,()):
     if s==T and j<h:continue
     m=tuple(sorted(h+j))
     if m in M:continue
     if any(sum(dot(z,f)==b for z in m)>2 for f in short for b in(-1,1)):continue
     M.add(m)
  if not M:return None
  opts.append(M)
 return opts

from functools import cache
U=range(4);G6=list(combinations(U,2))
@cache
def graphs(deg):
 L=[]
 for mask in range(64):
  N=tuple(sum(1<<j for i,j in (*G6,*[(j,i)for i,j in G6])if i==k and mask>>G6.index(tuple(sorted((i,j))))&1)for k in U)
  if tuple(x.bit_count()for x in N)!=deg:continue
  if any((N[i]&N[j]).bit_count()>2-(N[i]>>j&1)-int((i^j)!=3)for i,j in G6):continue
  L.append(N)
 return L

def opts(E,g,U):
 k=len(g);Z=(0,)*k;idx=list(cwr(range(k),2));f=tuple(v for v in product(range(-2,3),repeat=k)if v>Z and form(g,v,v)==2);b=[]
 for t,m in zip(V,U):
  L=[];W=E.get(t,Z)
  for s in m:
   yes=False
   for p in set(permutations(s)):
    if not any(graphs(tuple(2-dot(W,z)for z in p))) and t in E:continue
    if any(dot(v,p[i])*dot(v,p[i^b])==1 for v in f for i in range(4)for b in (1,2)):continue
    yes=True;break
   if yes:L.append(s)
  if not L:return
  b.append(L)
 U=b
 # Per-state exact pair-of-fields second moments & interval tests on each tile sum.
 target=tuple(7*g[i][j]for i,j in idx)
 A=[];oo=[]
 for tile,m in enumerate(U):
  vs=set()
  for s in m:vs.add(tuple(sum(z[i]*z[j]for z in s)for i,j in idx))
  oo.append(vs)
 for a,b in enumerate(target):
  if sum(min(v[a]for v in s)for s in oo)>b or sum(max(v[a]for v in s)for s in oo)<b:return
 # exact reachable moment after subtraction of arbitrary single baseline per cell
 base=[min(o)for o in oo]; tar=tuple(b-sum(v[k]for v in base)for k,b in enumerate(target))
 oo=[{tuple(t-r for t,r in zip(v,q))for v in o}for o,q in zip(oo,base)if len(o)>1];oo.sort(key=len);bnd=[]
 for i in range(len(oo)):
  bnd.append(tuple((sum(min(z[a]for z in v)for v in oo[i+1:]),sum(max(z[a]for z in v)for v in oo[i+1:]))for a in range(len(idx))))
 @lru_cache(None)
 def go(i,r):
  if i==len(oo):return not any(r)
  for v in oo[i]:
   rr=tuple(x-y for x,y in zip(r,v))
   if all(l<=x<=h for (l,h),x in zip(bnd[i],rr)) and go(i+1,rr):return True
  return False
 if go(0,tar):return U
