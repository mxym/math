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
def widths(o,ac,k):
 n=o+sum(ac);nz=len(ac);pairs=[(i,j,a*b)for i,a in enumerate(ac) for j,b in enumerate(ac[:i])]
 if nz==0:return {0}
 forced=sum(1<<i for i,(p,q,w)in enumerate(pairs)if o+ac[p]+ac[q]>5)
 if nz>=7:
  lo=max((sum(ac)+1)//2,comb(n,2)-k,sum(w for p,q,w in pairs if o+ac[p]+ac[q]>5))
  hi=sum(w for p,q,w in pairs)
  return {lo,hi} if lo<=hi else set()
 bad=[];five=[];inc=[sum(1<<i for i,(p,q,w) in enumerate(pairs)if t in (p,q)) for t in range(nz)]
 for b in range(1,1<<nz):
  sz=o+sum(l for i,l in enumerate(ac)if b>>i&1)
  if sz<5:continue
  ex=sum(1<<i for i,(p,q,w)in enumerate(pairs)if b>>p&1 and b>>q&1)
  if sz>5:bad.append(ex)
  else:five.append((b,ex))
 wit={};W=[0]*(1<<len(pairs))
 for bits in range(1,1<<len(pairs)):
  k0=bits&-bits;W[bits]=W[bits^k0]+pairs[k0.bit_length()-1][2]
  w=W[bits]
  if w in wit or bits&forced!=forced or comb(n,2)-w>k or any(not(bits&a) for a in inc+bad):continue
  m=[b for b,e in five if not (bits&e)]
  if len(m)>2:continue
  if len(m)==2 and o+sum(l for i,l in enumerate(ac)if (m[0]&m[1])>>i&1)!=1:continue
  wit[w]=1
 return set(wit)
@lru_cache(None)
def marks():
 out=set()
 for n in range(9):
  k=tur(n,4)-int(sum((n+i)//4>=2 for i in range(4))>=3)
  if n>=5:k=max(k,10+3*(n-5)+tur(n-5,4))
  for t in range(min(5,n)+1):
   for cl in part(n-t,5-t):
    for ac,iso in set((tuple(l for i,l in enumerate(cl)if ix>>i&1),tuple(l for i,l in enumerate(cl)if not(ix>>i&1)))for ix in range(1<<len(cl))):
     o=t+sum(iso);nz=len(ac)
     if nz==1 or o>5 or any(o+l>5 for l in ac):continue
     if nz and (sum(l+o==5 for l in ac)>2 or sum(l+o==5 for l in ac)>1 and o!=1):continue
     if not nz and n>5:continue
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
