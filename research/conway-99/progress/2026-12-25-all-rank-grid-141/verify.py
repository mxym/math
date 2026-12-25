"""Minimum deficit, one full: three-path proof by complete tile inventories and actual cap pricing."""
from itertools import product,combinations,combinations_with_replacement,permutations
from collections import Counter,defaultdict
from functools import cache,lru_cache
from math import comb
X=list(combinations(range(7),2))
def shape(_):
 E={}
 for w,path in (((1,0),(0,1)),((0,1),(0,2,3,1)),((-1,-1),(0,4,5,1))):
  for j,(a,b)in enumerate(zip(path,path[1:])):E[tuple(sorted((a,b)))]=tuple(x*(-1)**j for x in w)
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
def solve(g):
 E=shape('133');O={t:cand(E,g,t,True)[0]for t in X};want=cand(E,g,(0,1))[1]
 
 for t in X:
  if not O[t]:return False
 trivial=((0,0),)*4
 used={(0,1),(0,2),(1,3),(2,3),(2,6),(3,6),(0,4),(1,5),(4,5),(4,6),(5,6)}
 assert all({mm for r,c,w,mm in O[t]}=={trivial} for t in X if t not in used)
 def side(p,q):
  U=defaultdict(list);V=defaultdict(list)
  for r,c,w,m in O[p,6]:U[r].append((c,w,m))
  for r,c,w,m in O[q,6]:V[r].append((c,w,m))
  out=defaultdict(set)
  for a,ar,aw,am in O[0,p]:
   for b,br,bw,bm in O[1,q]:
    for x,y,z,cm in O[p,q]:
     for du,dw,dm in U[sub(sub(want,ar),x)]:
      for ev,ew,em in V[sub(sub(want,br),y)]:
       out[a,b,add(du,ev),tuple(map(sum,zip(aw,bw,z,dw,ew)))].add((am,bm,cm,dm,em))
  return out
 A=side(2,3);B=side(4,5);T=(7*g[0][0],7*g[0][1],7*g[1][1])
 boards=set()
 for h0,h1,w,hm in O[0,1]:
  for (a,b,c,d),us in A.items():
   key=(sub(sub(want,h0),a),sub(sub(want,h1),b),sub(want,c),sub(sub(T,w),d))
   for x in B.get(key,()):
    for y in us:boards.add((hm,)+y+x)
 return boards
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
C4=(6,9,9,6)
@cache
def masks(d):
 return tuple(x for x in range(16) if x.bit_count()==d)
@cache
def blocks(A,B,d,e,ia,ib):
 # ia/ib denote shared anchor bit coordinate index (0 or1); -1 denotes disjoint.
 cand=[]
 for W in product(*map(masks,d)):
  R=tuple(sum((W[k]>>j&1)<<k for k in U)for j in U)
  if tuple(x.bit_count()for x in R)!=e:continue
  if any((W[i]&W[j]).bit_count()+(A[i]&A[j]).bit_count()>2-(A[i]>>j&1)-int((i^j)!=3)for i,j in G6):continue
  if any((R[i]&R[j]).bit_count()+(B[i]&B[j]).bit_count()>2-(B[i]>>j&1)-int((i^j)!=3)for i,j in G6):continue
  if any((A[i]&R[j]).bit_count()+(W[i]&B[j]).bit_count()+int(ia>=0 and (i>>ia&1)==(j>>ib&1))>2-(W[i]>>j&1)for i,j in product(U,repeat=2)):continue
  cand.append(W)
 return cand
def bargs(t,state,p,S,E):
 h,A=state;z,B=S
 common=set(t)&set(p)
 c=0 if common else 1
 a=(1-t.index(next(iter(common)))) if common else -1;b=(1-p.index(next(iter(common)))) if common else -1
 v=E.get(t,(0,0));w=E.get(p,(0,0))
 return A,B,tuple(c-dot(w,x)for x in h),tuple(c-dot(v,x)for x in z),a,b
T=[(0,1)]+[e for p,q in [(2,3),(4,5)] for e in [(0,p),(1,q),(p,q),(p,6),(q,6)]]
def opts(e,ms,E,f):
 O=set()
 for h in set(permutations(ms)):
  if any(dot(w,h[i])*dot(w,h[i^b])==1 for w in f for i in range(4)for b in (1,2)):continue
  for A in graphs(tuple(2-dot(E[e],z)for z in h)) if e in E else [C4]:
   if any(A[i]>>j&1 and dot(w,h[i])*dot(w,h[j])==1 for w in f for i,j in combinations(range(4),2)):continue
   O.add((h,A))
 return O
def satrow(r,s,E,O,f):
 h,A=s
 def F(z):return z+tuple(i for w in f for i in (int(dot(w,z)==1),int(dot(w,z)==-1)))
 for i,x in enumerate(h):
  want=[tuple(-4*y for y in x)]
  for w in f:
   z=dot(w,x)
   poss=[(4,0)]if z==-1 else [(0,4)]if z==1 else [(0,0),(1,1)]
   want=[a+b for a in want for b in poss]
  P={tuple(map(sum,zip(*(F(y)for j,y in enumerate(h)if A[i]>>j&1)))) if A[i] else (0,)*len(F(x))}
  for p,o in O.items():
   if r==p:continue
   C=set()
   for b in o:
    for mat in blocks(*bargs(r,s,p,b,E)):
     y=[F(z)for j,z in enumerate(b[0])if mat[i]>>j&1]
     C.add(tuple(map(sum,zip(*y)))if y else (0,)*len(F(x)))
   P={add(a,b)for a in P for b in C if any(all(a[z]+b[z]<=v[z]for z in range(2,len(v)))for v in want)}
  if not P.intersection(want):return False
 return True
def finish(G,vals):
 E=shape('133'); f=tuple(w for w in product(range(-3,4),repeat=2)if w>(0,0)and valG(G,w,w)==2)
 O={e:opts(e,z,E,f)for e,z in zip(T,vals)}
 for it in range(5):
  if not all(O.values()):break
  old=list(map(len,O.values()))
  for r,o in O.items():
   O[r]={s for s in o if satrow(r,s,E,O,f)}
   if not O[r]:break
  print('propagation',it,list(map(len,O.values())))
  if old==list(map(len,O.values())):break
 return O
if __name__=='__main__':
 left={};n=0
 for G in grams(shape('133')):
  n+=1; b=solve(G)
  if b:left[G]=b
 assert n==61 and {g:len(b)for g,b in left.items()}=={((4,-2),(-2,2)):1,((4,-1),(-1,2)):1,((4,-3),(-3,4)):1}
 print('61 true positive definite Gram choices -> one true-site multiset template for each of three labelled Grams.')
 for G,bb in left.items():
  for b in bb:
   O=finish(G,b)
   assert not all(O.values())
 for n in range(22):
  D=max(6*n,132-n)
  assert (924+2*n-D)//6<=141
 print('PASS: all one-full minimum-deficit cases closed, only the two-full K2,3 remains; G<=141.')
