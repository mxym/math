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
def legs(g,full=False):
 E=shape('222');O={t:cand(E,g,t,True)[0]for t in X};want=cand(E,g,(0,1))[1]
 if any(not o for o in O.values()):return [],set(),want
 T={t for t in X if t==(5,6)or t in E or t[0]in(2,3,4)and t[1]in(5,6)}
 assert all({v[3]for v in O[t]}=={((0,0),)*4}for t in X if t not in T)
 def side(i):
  A=defaultdict(list);B=defaultdict(list)
  for a,r,p,am in O[0,i]:
   for b,s,q,bm in O[1,i]:A[add(r,s)].append((a,b,add(p,q),am,bm))
  for u,c,p,cm in O[i,5]:
   for v,d,q,dm in O[i,6]:B[add(u,v)].append((c,d,add(p,q),cm,dm))
  D=defaultdict(set) if full else set()
  for key,vs in A.items():
   for a,b,p,am,bm in vs:
    for c,d,q,cm,dm in B.get(sub(want,key),()):
     k=(a,b,c,d,add(p,q))
     if full:D[k].add((am,bm,cm,dm))
     else:D.add(k)
  return D
 return [side(i)for i in (2,3,4)],O[5,6],want
def pack(xs):
 n=0
 for a in xs:
  for x in a:n=(n<<9)+x
 return n
def solve(g,full=False):
 L,R,w=legs(g,full)
 if not L:return 0
 A,B,C=L;Z=(0,)*len(w);T=(7*g[0][0],7*g[0][1],7*g[1][1])
 target=pack((w,w,w,w,T));D=defaultdict(list)
 r=[(pack((Z,Z,a,b,v)),c)for a,b,v,c in R]
 for q in C:
  v=pack(q)
  for y,t in r:D[target-v-y].append((q,t))
 ls=[[(pack(q),q)for q in M]for M in(A,B)];cnt=0
 if full:
  combos=set()
  for x,j in ls[0]:
   for y,k in ls[1]:
    for h,ms in D.get(x+y,()):
     for a in A[j]:
      for b in B[k]:
       for c in C[h]:combos.add((ms,)+a+b+c)
  return combos
 for x,_ in ls[0]:
  for y,_ in ls[1]:
   if x+y in D:cnt+=len(D[x+y])
 return cnt
T=list(combinations(range(7),2))
def load(fn):
 a=fn.read_text().splitlines();n,u,v,s=map(int,a[0].split());B=[]
 for l in a[1:]:
  it=iter(map(int,l.split())); B.append(tuple(tuple((next(it),next(it))for _ in range(4))for t in T))
 return (u,v,s),B
def maps(us):
 for p in permutations(range(3)):
  if tuple(us[i] for i in p)!=us:continue
  for m,n in product(range(2),repeat=2):
   g=[m,1-m,2+p[0],2+p[1],2+p[2],5+n,6-n];inds=[T.index(tuple(sorted((g[a],g[b]))))for a,b in T]
   yield p,1-2*m,inds
def canon(B,M):
 best=None
 for p,s,g in M:
  key=[]
  for i in g:
   Z=[]
   for x,y in B[i]:
    w=(x,y,-x-y);Z.append((s*w[p[0]],s*w[p[1]]))
   key.append(tuple(sorted(Z)))
  z=tuple(key)
  if best is None or z<best:best=z
 return best

T=list(combinations(range(7),2))
def mother():
 raw=[(5,6)]+[t for i in (2,3,4)for t in ((0,i),(1,i),(i,5),(i,6))];num=0
 for g in grams(shape('222')):
  u=g[0][0]//2;v=g[1][1]//2;s=u+v+g[0][1]
  if not u<=v<=s:continue
  num+=1;b=solve(g,True)
  if not b:continue
  bs=[]
  for z in sorted(b):
   c=dict(zip(raw,z));bs.append(tuple(c.get(t,((0,0),)*4)for t in T))
  us=(u,v,s);m=list(maps(us));reps={}
  for i,z in enumerate(bs):reps.setdefault(canon(z,m),i)
  yield us,bs,sorted(reps.values())
 assert num==19,num
