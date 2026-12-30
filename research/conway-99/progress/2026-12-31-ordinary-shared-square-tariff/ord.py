from math import comb
from itertools import combinations
from functools import lru_cache
@lru_cache(None)
def part(n,u):
 if n==0:return [()]
 return [(i,)+p for i in range(1,min(n,u)+1)for p in part(n-i,i)]
def tur(n,k):
 q,r=divmod(n,k);return comb(n,2)-k*comb(q,2)-r*q
@lru_cache(None)
def sbound(ac,pair,pat):
 from itertools import product
 ed=[q for q in range(len(pair)) if pat>>q&1]
 if any(ac[p]*ac[q]>[0,0,1,3,5,8,9,12,13][ac[p]+ac[q]] for t in ed for p,q,_ in [pair[t]]):return False
 # Smaller dense cores: modulo row signs a spanning forest may be fixed positive.
 g=[[]for _ in ac];par=list(range(len(ac)))
 def root(i):
  while i!=par[i]:i=par[i]
  return i
 fixed=set()
 for i in ed:
  p,q,_=pair[i];x=root(p);y=root(q)
  if x!=y:par[x]=y;fixed.add(i)

 free=[i for i in ed if i not in fixed]
 tests=[]
 for vs in (product(*(range(-m,m+1)for m in ac)) if len(ac)<=4 else ()):
  if not any(vs) or next(y for y in vs if y)<0:continue
  n=sum(abs(y)for y in vs)
  if n<4:continue
  # Vector of coefficients of the cross terms; same-class dots vanish.
  rr=[vs[p]*vs[q] for p,q,_ in pair]
  if sum(map(abs,rr))<=[0,0,1,3,5,8,9,12,13][n]:continue
  tests.append(([rr[i]for i in free],sum(rr[i]for i in fixed),[0,0,1,3,5,8,9,12,13][n]))
 # Prohibit a completely switchable nonorthogonal 4-by-3 rectangle with both parts real orthogonal.
 counts=tuple(v for v in range(len(ac)) for _ in range(ac[v]))
 bank=[]
 if len(counts)>=7 and len(ac)<=4:
  for u in combinations(range(len(counts)),4):
   for v in combinations([j for j in range(len(counts))if j not in u],3):
    A=tuple(sorted({counts[j]for j in u}));B=tuple(sorted({counts[j]for j in v}))
    if set(A)&set(B) or (A,B)in bank:continue
    signloc={(a,b):i for i,(a,b,w)in enumerate(pair)}
    eij=lambda i,j:signloc[max(i,j),min(i,j)]
    if any(eij(i,j)in ed for C in (A,B) for i,j in combinations(C,2)):continue
    if all(eij(i,j)in ed for i in A for j in B):bank.append((A,B))
  if any(len(A)==1 or len(B)==1 for A,B in bank):return False
 if len(ac)>4:return True
 for sg in product((-1,1),repeat=len(free)):
  if not all(sum(a*b for a,b in zip(rr,sg))+b>=-mx for rr,b,mx in tests):continue
  val={i:1 for i in fixed};val.update(zip(free,sg));ij=lambda i,j:val[signloc[max(i,j),min(i,j)]]
  if any(all(ij(i,j)*ij(A[0],B[0])==ij(i,B[0])*ij(A[0],j) for i in A for j in B)for A,B in bank):continue
  return True
 return False
@lru_cache(None)
def widths(o,ac,k):
 n=o+sum(ac);nz=len(ac);pairs=[(i,j,a*b)for i,a in enumerate(ac) for j,b in enumerate(ac[:i])]
 if nz==0:return {0}
 forced=sum(1<<i for i,(p,q,w)in enumerate(pairs)if o+ac[p]+ac[q]>=5)
 if nz>=7:
  lo=max((sum(ac)+1)//2,comb(n,2)-k,sum(w for p,q,w in pairs if o+ac[p]+ac[q]>=5))
  hi=sum(w for p,q,w in pairs)
  return {lo,hi} if lo<=hi else set()
 bad=[];five=[];inc=[sum(1<<i for i,(p,q,w) in enumerate(pairs)if t in (p,q)) for t in range(nz)]
 for b in range(1,1<<nz):
  sz=o+sum(l for i,l in enumerate(ac)if b>>i&1)
  if sz<5:continue
  ex=sum(1<<i for i,(p,q,w)in enumerate(pairs)if b>>p&1 and b>>q&1)
  if sz>=5:bad.append(ex)
  else:five.append((b,ex))
 wit={};W=[0]*(1<<len(pairs))
 for bits in range(1,1<<len(pairs)):
  k0=bits&-bits;W[bits]=W[bits^k0]+pairs[k0.bit_length()-1][2]
  w=W[bits]
  if w in wit or bits&forced!=forced or comb(n,2)-w>k or any(not(bits&a) for a in inc+bad):continue
  m=[b for b,e in five if not (bits&e)]
  if not sbound(ac,tuple(pairs),bits):continue
  if len(m)>2:continue
  if len(m)==2 and o+sum(l for i,l in enumerate(ac)if (m[0]&m[1])>>i&1)!=1:continue
  wit[w]=1
 return set(wit)
@lru_cache(None)
def marks():
 out=set()
 for n in range(9):
  k=tur(n,4)-int(sum((n+i)//4>=2 for i in range(4))>=3)
  
  for t in range(min(4,n)+1):
   for cl in part(n-t,4-t):
    if n==8 and (any(v>=4 for v in cl) or sum(v==3 for v in cl)>=2):continue
    for ac,iso in set((tuple(l for i,l in enumerate(cl)if ix>>i&1),tuple(l for i,l in enumerate(cl)if not(ix>>i&1)))for ix in range(1<<len(cl))):
     o=t+sum(iso);nz=len(ac)
     if nz==1 or o>4 or any(o+l>4 for l in ac):continue
     if nz and (sum(l+o==5 for l in ac)>2 or sum(l+o==5 for l in ac)>1 and o!=1):continue
     if not nz and n>4:continue
     lo=sum(comb(l,2)-tur(l,3) for l in iso)+sum(comb(l,2)for l in ac)
     hi=sum(comb(l,2)for l in cl);z2=comb(t,2)
     base=comb(o,2)+o*(n-o)+sum(comb(l,2)for l in ac)
     for w in widths(o,ac,k):
      Z=comb(n,2)-w
      if Z>k or Z<base:continue
      for z1 in {lo,hi}:
       if z1+z2<=Z:out.add((n,t,z2,z1,Z-z2-z1,w))
 return sorted(out)
if __name__=='__main__':
 A=marks();print(len(A),[sum(x[0]==n for x in A)for n in range(9)])
