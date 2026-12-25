from itertools import combinations,permutations,product
from collections import Counter
def possible(a):
 return all((a[i]&a[j]).bit_count()<=2-(a[i]>>j&1) for i in range(len(a))for j in range(i))
def join(a,i,j):
 a[i]|=1<<j;a[j]|=1<<i
def components():
 p=[s for s in permutations(range(4))if all(s[i]^1==s[i^1] for i in range(4))]
 raw=0;c=set()
 for B in product(combinations(range(4),2),repeat=4):
  if any(sum(i in nn for nn in B)!=2 for i in range(4)):continue
  a=[1<<(v^1)for v in range(8)]
  for i,nn in enumerate(B):
   for j in nn:join(a,i,j+4)
  if not possible(a):continue
  raw+=1;z={tuple(sum(1<<k for k in range(4)if t[k] in B[s[i]])for i in range(4))for s,t in product(p,repeat=2)};c.add(min(z))
 return sorted(c),raw
def pre(A,h,hp,oth,othp):
 def unused(h,cond):
  dd=Counter({(i,j):2-int((i^1)==j)for i,j in combinations(h,2)})
  for v in cond:
   pp=tuple(i for i in h if A[v]>>i&1)
   assert len(pp)==2
   dd[pp]-=1
  assert min(dd.values())>=0
  return tuple(dd.elements())
 X=unused(h,othp);Y=unused(hp,oth)
 assert len(X)==len(Y)==6
 # First list is ordered canonically (fixed six residual labels, with
 # arbitrary ordering at pairs of identical slots). Try all permutations
 # of the second list. Retain distinct numerical completions.
 r=set()
 for W in set(permutations(Y)):
  rr=tuple(sorted([tuple(sorted(x+y)) for x,y in zip(X,W)]))
  r.add(rr)
 return sorted(r)
def unions():
 C,raw=components();summary=Counter()
 for a,b in product(C,repeat=2):
  A=[0]*28
  for i in range(16):join(A,i,i^1)
  for i,j in product(range(4),repeat=2):
   if (a[i]>>j)&1:join(A,i,12+j)
   if (b[i]>>j)&1:join(A,4+i,8+j)
  pos=pre(A,range(8,12),range(12,16),range(0,4),range(4,8))
  neg=pre(A,range(0,4),range(4,8),range(8,12),range(12,16))
  def extension(fam,o):
   out=[]
   for r in fam:
    B=A[:]
    for i,nb in enumerate(r):
     for u in nb:join(B,o+i,u)
    if possible(B):out.append(B)
   return out
  pa,na=extension(pos,16),extension(neg,22)
  summary['combined']+=len(pa)*len(na);summary['rootpairs']+=1
  for p,n in product(pa,na):
   A28=[u|v for u,v in zip(p,n)]
   if possible(A28):
    summary['union']+=1;yield A28
 assert raw==48 and len(C)==4 and summary=={'rootpairs':16,'combined':148996,'union':148996}
