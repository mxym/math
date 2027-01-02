from itertools import combinations,permutations,product
from functools import cache
from collections import Counter
C=combinations;npc=int.bit_count
def mask(k):return sum(1<<j for j in k)
def shore(a,b):
 # the two points lying in all three classes
 full=[tuple(2*i+(v>>i&1)for i in range(3))for v in (a,b)]
 for i,j in C(range(3),2):
  seen=[(v[i],v[j])for v in full[:2]]
  full.extend((2*i+k,2*j+l)for k,l in product(range(2),repeat=2)if (2*i+k,2*j+l)not in seen)
 assert len(full)==8
 assert len(set(full))==8
 return full
def T():
 D=[43,86,89,101,149,172,178,202];out=set()
 for i,j in product(range(8),repeat=2):
  if D[i]>>j&1:continue
  X=[k for k in range(8)if k!=i and not(D[k]>>j&1)]
  Y=[k for k in range(8)if k!=j and not(D[i]>>k&1)]
  for x in permutations(X):
   for y in permutations(Y):
    out.add(tuple(sum((D[k]>>l&1)<<n for n,l in enumerate(y))for k in x))
 return sorted(out)
def main():
 ts=T();print('T',len(ts),ts)
 full=[p for p in C(range(8),2)if npc(p[0]^p[1])==3];graphs=[]
 for x,y in product(full,repeat=2):
  def reps():
   for perm in permutations(range(3)):
    for v in range(8):
     change=lambda k:sum((k>>j&1)<<i for i,j in enumerate(perm))^v
     l=sorted((tuple(sorted(map(change,t)))for t in (x,y)));yield tuple(l)
  canonical=min(reps())
  if canonical in graphs:continue
  graphs.append(canonical)
 print('all',len(graphs))
 for k,(a,b) in enumerate(graphs):
  X=shore(*a);Y=shore(*b);xp=[[i for i,L in enumerate(X)if h in L]for h in range(6)];yp=[[i for i,L in enumerate(Y)if h in L]for h in range(6)]
  print(k,a,b,flush=True)
  ids=lambda i,j: 8*i+j
  print('B',*[sum(1<<ids(i,j)for i in xp[h]for j in yp[h])for h in range(6)])
  for h in range(6):
   print('C',*[sum(1<<ids(i,j)for r,i in enumerate(xp[h])for c,j in enumerate(yp[h])if t[r]>>c&1)for t in ts])
  print('X',*(mask(i for i,a in enumerate(X)if {2*h,2*h+1}.isdisjoint(a))for h in range(3)))
  print('Y',*(mask(i for i,a in enumerate(Y)if {2*h,2*h+1}.isdisjoint(a))for h in range(3)))
  print('I',*(mask(j for j,b in enumerate(X)if set(a).isdisjoint(b))for a in X))
  print('J',*(mask(j for j,b in enumerate(Y)if set(a).isdisjoint(b))for a in Y))
if __name__=='__main__':main()
