from itertools import combinations,permutations,product
from collections import Counter
from functools import lru_cache
def canon(B,k):
 best=None
 for p in PC[k]:
  q=tuple(sorted(p[b]for b in B))
  if best is None or q<best:best=q
 return best
PC={k:[[sum(((m>>i)&1)<<p[i]for i in range(k))for m in range(1<<k)]for p in permutations(range(k))]for k in range(1,7)}
shapes={()}
for k in range(6):
 new=set()
 for B in shapes:
  C=sorted(Counter(B).items())
  def rec(i,left,rows,bb):
   if i==len(C):
    if rows!=[2]*k or len(B)+left>14:return
    Q=bb+[(1<<k)]*left
    if any((a&b).bit_count()>3 for a,b in combinations(Q,2)):return
    new.add(canon(Q,k+1));return
   mask,ct=C[i]
   for n in range(min(left,ct)+1):
    nv=[v+n*((mask>>j)&1)for j,v in enumerate(rows)]
    if max(nv,default=0)<=2:rec(i+1,left-n,nv,bb+[mask]*(ct-n)+[mask|1<<k]*n)
  rec(0,4,[0]*k,[])
 shapes=new
 print('row',k+1,'shapes',len(shapes),flush=True)
print('supported columns',Counter(len(b)for b in shapes),'max degrees',Counter(max(t.bit_count()for t in b)for b in shapes))

def dot(m,n):return (sum(m)*sum(n)-5*sum(i*j for i,j in zip(m,n)))*pow(20,-1,7)%7
def number(T):
 tt=[]
 for k in range(5):
  for z0 in combinations(range(len(T)),k):
   z=set(z0);l=[sum(T[j]>>i&1 for j in z)for i in range(6)]
   if max(l)>2:continue
   m=tuple(2**n for n in l)
   if dot(m,m):continue
   # A new point cannot use a parent pair which already carries 3 selected lines.
   if any((T[i]&T[j]).bit_count()>=3 for i,j in combinations(z,2)):continue
   tt.append((z,m))
 A=[0]*len(tt)
 for i,(z,m)in enumerate(tt):
  for j,(w,n)in enumerate(tt[:i]):
   g=dot(m,n);b=len(z&w)
   if g in (1,2,4) and b<=(g.bit_length()-1)<=b+min(4-len(z),4-len(w)):
    A[i]|=1<<j;A[j]|=1<<i
 def mc(P):
  if not P:return 0
  v=next(i for i in range(len(tt))if P>>i&1)
  return max(1+mc(P&A[v]),mc(P^(1<<v)))
 kmax=mc((1<<len(tt))-1)
 assert (len(tt),sum(v.bit_count()for v in A)//2,kmax)=={5:(12,37,4),6:(12,12,3),4:(12,42,4)}[max(x.bit_count()for x in T)]
 print('shape',T,'types',len(tt),'clique',mc((1<<len(tt))-1), 'edges',sum(v.bit_count()for v in A)//2,'degrees',Counter(t.bit_count()for t in A),'footprints',Counter(len(z)for z,m in tt),flush=True)
assert len(shapes)==3
for T in sorted(shapes):number(T)
print('PASS')
