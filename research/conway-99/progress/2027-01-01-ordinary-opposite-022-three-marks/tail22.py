import json
from itertools import combinations,permutations,product
from collections import Counter
from pathlib import Path
from ordinary import A
bases=set()
for x in range(8):
 for y in range(8,16):
  if A[x]>>y&1:continue
  p=[u for u in range(8)if A[y]>>u&1];n=[u for u in range(8,16)if A[x]>>u&1]
  for ps,ns in product(permutations(p),permutations(n)):
   bases.add(tuple(sum((A[u]>>v&1)<<i for i,v in enumerate(ns))for u in ps))
ALL=json.load(open('o22-4.json'));K=4;N=range(11);piv=list(combinations(N,2))
def run(rec,full=True):
 Q,P,M,m,need=rec;Q0=[sum((q>>i&1)<<j for j,q in enumerate(Q))for i in range(K)]
 T=[0]*11;F=[0]*11
 for i in N:
  for j in N:
   e=None
   if i<K:e=(Q0+M)[j]>>i&1
   elif j<K:e=P[i-K]>>j&1
   elif need[i-K]>>(j-K)&1:e=True
   if e is not None:(T if e else F)[i]|=1<<j
 cols=lambda mat:[sum((v>>i&1)<<j for j,v in enumerate(mat))for i in N]
 def legal(T,F):
  for mat,bad in ((T,F),(cols(T),cols(F))):
   if any(v.bit_count()>7 for z,v in zip(mat,bad)):return False
   if any((mat[i]&mat[j]).bit_count()>2 for i,j in piv):return False
  return True
 banks=[]
 for i in range(K):
  rr=[x for x in N if T[x]>>i&1];co=[y for y in N if T[i]>>y&1];assert len(rr)==len(co)==4
  s=set()
  for b in bases:
   tt=tuple(sum((z>>j&1)<<v for j,v in enumerate(co))for z in b)
   ff=tuple(sum(1<<v for v in co)^z for z in tt)
   if any(T[u]&x or F[u]&y for u,x,y in zip(rr,ff,tt)):continue
   s.add((tt,ff))
  banks.append((tuple(rr),s))
 banks.sort(key=lambda r:len(r[1]));by=Counter();stack=[]
 def go(j,T,F):
  if not legal(T,F):return
  by[j]+=1
  if j==len(banks):
   stack.append([list(T),list(F)]);return
  rr,aa=banks[j]
  for tt,ff in aa:
   if any(T[u]&x or F[u]&y for u,x,y in zip(rr,ff,tt)):continue
   V=T.copy();W=F.copy()
   for u,x,y in zip(rr,tt,ff):V[u]|=x;W[u]|=y
   go(j+1,V,W)
 go(0,T,F)
 return by,stack
if __name__=='__main__':
 total=Counter();out=[]
 for j,rec in enumerate(ALL):
  by,s=run(rec);total.update(by);print(j,sorted(by.items()),len(s));out.extend((j,t,f)for t,f in s)
 print(total,len(out));json.dump(out,open('o22-4tail.json','w'),separators=(',',':'))
