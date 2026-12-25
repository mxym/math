from itertools import combinations,permutations,product
from collections import Counter
import sys
S=(1<<7)-1;ALL=(1<<14)-1;T=ALL^S
M=lambda i,j:(j-i)%7 not in(0,1,3)
E=[(i,7+j) for i in range(7)for j in range(7)if M(i,j)]
nb=[sum(1<<(i^j^v) for i,j in E if v in(i,j))for v in range(14)]
pc=int.bit_count
def bits(r):return sum(1<<i for i in r)
def inds(q):return [i for i in range(14)if q>>i&1]
def ed(q):return sum(pc(q&nb[j]) for j in inds(q))//2
D=[bits(A)|bits(B)<<7 for A in combinations(range(7),4)for B in combinations(range(7),4)if sum(M(i,j)for i in A for j in B)==7]
def perms():
 R=[bits(i for i in range(7)if M(i,j))for j in range(7)];o=set(R);ds=[]
 for p in permutations(range(7)):
  a=[bits(p[i]for i in inds(s))for s in R]
  if set(a)!=o:continue
  q=p+tuple(7+R.index(t)for t in a);ds.append([D.index(bits(q[i]for i in inds(d)))for d in D])
 return ds
def masks():
 ds=perms();assert len(ds)==168
 seen=set()
 for a in product(range(28),repeat=3):
  if a[1]>a[2]or a in seen:continue
  seen.update((d[a[0]],*sorted((d[a[1]],d[a[2]])))for d in ds)
  yield a
ec=[ed(z)for z in range(16384)]
def skel():
 for ms in masks():
  for p in (3,4):
   B=[D[m] if p==4 else ALL^D[m]for m in ms];Hs=[ALL^b for b in B]+[S,T];R=(8,8,10,10,10,10,10,10,10,7)
   for O in range(1<<14):
    P=[O&h for h in Hs];N=[(ALL^O)&(ALL^h)for h in Hs]
    if any(ec[z]for z in P)or any(pc(z)>5 or ec[z]>1 for z in N)or any(pc(z)>8 for z in P):continue
    # c3,c4 have equal positive/negative counts in the two private sets (same outside F).
    if pc(P[3])!=pc(P[4]):continue
    # unique negative edge in each field: at most one endpoint lies in another record's negative set.
    if any(ec[N[i]&N[j]] for i,j in combinations(range(5),2)):continue
    # each c-positive has two negative neighbours exactly; each c-negative 6+internal degree positive.
    if any(max((pc(nb[v]&n)for v in inds(z)),default=0)>2 for z,n in zip(P,N)):continue
    yield ms,p,O,P,N
def hoff(P,N):
 return max(3*(pc(x)-pc(y))-3+pc(x&t)-pc(y&t)for x,y in zip(P,N)for t in(S,T))
