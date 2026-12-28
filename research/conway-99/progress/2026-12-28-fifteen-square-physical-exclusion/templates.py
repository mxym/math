from itertools import combinations,permutations,product
from collections import Counter
from functools import lru_cache
from pathlib import Path
def thirteen():
 # Six used ends; leave is the alternating 6-cycle with consecutive vertices in order.
 y=list(range(9));edges=list(combinations(y,2));iv={e:i for i,e in enumerate(edges)};leave={(0,1),(2,3),(4,5)};two={(1,2),(3,4),(0,5)};avail=sum(1<<i for i,e in enumerate(edges)if e not in leave|two)
 tri=[(t,sum(1<<iv[e]for e in combinations(t,2)))for t in combinations(y,3)]
 def rec(m,ts):
  if not m:yield tuple(sorted(ts));return
  low=m&-m
  for t,v in tri:
   if v&low and v&m==v:yield from rec(m^v,ts+[t])
 out=list(rec(avail,[]));assert len(set(out))==len(out)
 calls=[]
 for h in permutations(range(6)):
  if {tuple(sorted((h[i],h[j])))for i,j in leave}!=leave or {tuple(sorted((h[i],h[j])))for i,j in two}!=two:continue
  for a in permutations(range(6,9)):calls.append((*h,*a))
 def canon(ts):return min(tuple(sorted(tuple(sorted(h[i]for i in t))for t in ts))for h in calls)
 can=sorted({canon(t)for t in out});print('literal triangle decompositions / labeled symmetries / orbits',len(out),len(calls),len(can),flush=True)
 return [(list(sorted(two))+list(h))for h in can]
def fifteen():
 # station 0 is high center, 1,2 high leaves; lows 3,...,9.
 two={(0,1),(0,2)};leave={(0,3),(4,5),(6,7),(8,9)};edges=list(combinations(range(10),2));iv={w:i for i,w in enumerate(edges)};tri=[(q,sum(1<<iv[p]for p in combinations(q,2)))for q in combinations(range(10),3)]
 ss=[[(q,m)for q,m in tri if m>>i&1]for i in range(45)]
 def rec(m,qs):
  if not m:yield tuple(sorted(qs));return
  i=(m&-m).bit_length()-1
  for q,x in ss[i]:
   if m&x==x:yield from rec(m^x,qs+[q])
 raw=set(rec(sum(1<<i for i,e in enumerate(edges)if e not in two|leave),[]));print('#literal',len(raw),flush=True);gs=[]
 for h in permutations((1,2)):
  for v in permutations([(4,5),(6,7),(8,9)]):
   for flip in product(range(2),repeat=3):
    gs.append((0,*h,3,*(k for z,f in zip(v,flip)for k in (z[::-1]if f else z))))
 seen=set();out=[]
 for f in sorted(raw):
  if f in seen:continue
  orb={tuple(sorted(tuple(sorted(g[i]for i in t))for t in f))for g in gs};assert not seen&orb and orb<=raw;seen.update(orb);out.append(f)
 print('#orbits',len(out),'group',len(gs),flush=True);return [list(sorted(two))+list(f)for f in out]

def orbit13():
 forms=thirteen();p3=tuple(permutations((9,10,11)));boards=tuple(product(range(2),((10,11,9),(11,9,10)),p3,p3));idx={w:i for i,w in enumerate(boards)}
 seen=set();out=[]
 for k,F in enumerate(forms):
  fs=set(F);mset={(0,1),(2,3),(4,5)};ms=[]
  for h0 in permutations(range(6)):
   if {tuple(sorted((h0[i],h0[j])))for i,j in mset}!=mset:continue
   for h1 in permutations((6,7,8)):
    h=h0+h1;tf=lambda z:tuple(sorted(h[i]for i in z))
    if {tf(z)for z in F}!=fs:continue
    ms.append((tuple(9+F.index(tf(z))for z in F[:3]),h1))
  def act(w,p,v):
   k,pi,a,b=w
   induce=lambda x,m,j: tuple(p[x[m.index(i)]-9]for i in range(j,j+3))
   return (k,induce(pi,p,9),induce(a,v,6),induce(b,v,6))
  def swap(w):
   k,p,a,b=w
   t=tuple(9+p.index(z)for z in (9,10,11));return (k,t,tuple(t[v-9]for v in b),tuple(t[v-9]for v in a))
  for j,w in enumerate(boards):
   if w[0]!=k or j in seen:continue
   o={idx[act(z,p,h)]for z in (w,swap(w))for p,h in ms};assert j==min(o)and not seen&o;o=list(sorted(o));seen.update(o);out.append(o)
 print('real two-wing layout orbits',len(out),Counter(map(len,out)),flush=True);assert len(seen)==144
 return out
