from itertools import combinations,permutations,product
from collections import Counter,defaultdict
from fractions import Fraction
def null(rows):
 a=[list(map(Fraction,r))for r in rows];m=len(a[0]);p=[];i=0
 for j in range(m):
  z=next((k for k in range(i,len(a))if a[k][j]),None)
  if z is None:continue
  a[i],a[z]=a[z],a[i];g=a[i][j];a[i]=[x/g for x in a[i]]
  for k in range(len(a)):
   if k!=i and a[k][j]:
    w=a[k][j];a[k]=[x-w*y for x,y in zip(a[k],a[i])]
  p.append(j);i+=1
 f=[j for j in range(m)if j not in p]
 return [tuple(-a[p.index(t)][j]if t in p else int(t==j)for j in f)for t in range(m)]
def shapes(n):
 V=range(n)
 for deg0 in ((6,),(5,3),(4,4),(4,3,3),(3,3,3,3)):
  deg=deg0+(2,)*(n-len(deg0))
  if max(deg)>=n:continue
  blocks=[[i for i in V if deg[i]==d]for d in sorted(set(deg),reverse=True)];perm=[sum((list(x)for x in p),[])for p in product(*(permutations(b)for b in blocks))]
  def go(i,E,rem):
   if i==n:yield E;return
   tar=[j for j in range(i+1,n)if rem[j]>0]
   for S in combinations(tar,rem[i]):
    r=rem.copy()
    for j in S:r[j]-=1
    if all(r[j]<=n-i-2 for j in range(i+1,n)):yield from go(i+1,E+[(i,j)for j in S],r)
  seen=set()
  for E in go(0,[],list(deg)):
   E=tuple(E)
   if E in seen:continue
   seen.update(tuple(sorted(tuple(sorted((p[i],p[j])))for i,j in E))for p in perm)
   w=null([[int(i in e)for e in E]for i in V]);yield E,w,deg
if __name__=='__main__':
 for n in (6,7):
  for i,(e,w,d)in enumerate(shapes(n)):
   reason=''
   if any(not any(z)for z in w):reason='zero'
   if any(w[k]==w[j]and set(e[k])&set(e[j])for k in range(len(e))for j in range(k)):reason='repeat'
   print(n,i,d,len(w[0]),reason)
