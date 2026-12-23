#!/usr/bin/env python3
"""All six-axis 4-double ordinary cliques: form the odd-site sign tables, then exact local codegree propagation. Standard library only."""
from itertools import combinations,product
from collections import Counter,deque
from functools import lru_cache
def quad_check():
 # Relabel the eight deficit rows to place the first two orthogonal balanced columns as follows.
 a,b=15,51
 C=[c for c in range(256) if c.bit_count()==4 and (a^c).bit_count()==(b^c).bit_count()==4]
 cnt=0; kinds=set()
 for c,d in product(C,repeat=2):
  if (c^d).bit_count()!=4:continue
  R=[sum(((col>>j)&1)<<i for i,col in enumerate((a,b,c,d))) for j in range(8)]
  special=[(t,sum(1-2*((x&t).bit_count()%2) for x in R)) for t in range(1,16)]
  special=[(t,k) for t,k in special if k]
  assert len(special)==1 and special[0][0].bit_count() in (3,4) and abs(special[0][1])==8
  assert len(set(R))==8
  kinds.add(special[0][0].bit_count());cnt+=1
 assert kinds=={3,4}
 print('8-row deficits checked',cnt,sorted(kinds))
def transform(F): # unnormalized Walsh transform (self-inverse up to n)
 a=list(F);step=1
 while step<len(a):
  for i in range(0,len(a),2*step):
   for j in range(i,i+step):
    x,y=a[j],a[j+step];a[j],a[j+step]=x+y,x-y
  step*=2
 return a
def histogram(F):
 w=transform(F);n=len(F)
 return tuple(q//n for q in w) if min(w)>=0 and all(q%n==0 for q in w) else None
@lru_cache(None)
def submasks(t):return tuple(s for s in range(t+1) if s&t==s)
def highchoices(F):
 """Given all proper Walsh coefficients determine every choice c at full support."""
 n=len(F); base=sum(F[:-1])
 for c in range((-base+24)%n-24,25,n):
  if histogram(F[:-1]+(c,)) is not None:yield c
def extend(f):
 k=len(f);n=2*k;g=list(f)+(k*[0])
 tri=[t for t in range(k,n) if t.bit_count()==3]
 quad=[t for t in range(k,n) if t.bit_count()==4]
 fifth=[t for t in range(k,n) if t.bit_count()==5]
 old={t for t in range(k) if t.bit_count()==3 and f[t]}
 def level3(i):
  if i==len(tri):
   yield from level4(0,[t for t in quad if not any(x&t==x for x in old)])
   return
  t=tri[i]
  yield from level3(i+1)
  if any((x&t).bit_count()>=2 for x in old):return
  old.add(t)
  for v in (-8,8):g[t]=v;yield from level3(i+1)
  g[t]=0;old.remove(t)
 def level4(i,U):
  if i==len(U):yield from level5(0);return
  t=U[i]
  for v in (-8,8):g[t]=v;yield from level4(i+1,U)
  g[t]=0
 def level5(i):
  if i==len(fifth):
   if n==64:
    for c in highchoices(tuple(g)):
     g[-1]=c
     yield tuple(g)
    g[-1]=0
   elif histogram(g) is not None:yield tuple(g)
   return
  t=fifth[i]
  for c in highchoices(tuple(g[s] for s in submasks(t))):
   g[t]=c;yield from level5(i+1)
  g[t]=0
 yield from level3(0)
@lru_cache(None)
def actions(n):
 h=n.bit_length()-1
 flips=[tuple(x^(1<<i) for x in range(n)) for i in range(h)]
 swaps=[tuple(x if ((x>>i)^(x>>(i+1)))&1==0 else x^(3<<i) for x in range(n)) for i in range(h-1)]
 return flips+swaps
def orbits(L):
 todo={histogram(f):f for f in L};reps=[]
 assert None not in todo
 while todo:
  H=next(iter(todo));reps.append(todo[H]);U={H};stack=[H]
  while stack:
   y=stack.pop();todo.pop(y,None)
   for a in actions(len(y)):
    z=tuple(y[i] for i in a)
    if z not in U:U.add(z);stack.append(z)
 return reps
def check(H,negative=True):
 v=[i for i,c in enumerate(H) for _ in range(c)]
 J=range(len(v));h=len(H).bit_length()-1;K=range(h)
 opts=[];avail=[]
 for s in J:
  pool=[t for t in J if (v[s]^v[t]).bit_count()>=h-1]
  avail.append(len(pool));O=[]
  for l in range(0,min(14,len(pool))+1,2):
   for S in combinations(pool,l):
    k=tuple(2-l//2+sum(not ((v[s]^v[t])>>i&1) for t in S) for i in K)
    if all(0<=x<=2 for x in k) and sum(k)+l<=14:O.append((frozenset(S),k))
  opts.append(O)
 def ok(s,t,X,Y):
  A,k=X;B,j=Y
  if (t in A)!=(s in B):return False
  occupied=len(A&B)+sum(max(0,k[i]+j[i]-2) for i in K if not ((v[s]^v[t])>>i&1))
  return occupied<=2-int(t in A)
 U=opts;stages=[]
 while True:
  stages.append(sum(map(len,U)))
  if not all(U):break
  V=[[X for X in U[s] if all(s==t or any(ok(s,t,X,Y) for Y in U[t]) for t in J)] for s in J]
  if U==V:break
  U=V
 assert (not all(U))==negative
 return sorted(Counter(avail).items()),stages
def main():
 quad_check()
 F=[(24,0,0,0,0,0,0,c) for c in (0,8)] # a flip absorbs the sign of the 3-coordinate moment
 for h in (4,5,6):
  P=[f for g in F for f in extend(g)];F=orbits(P)
  print('columns, sequential extensions, equivalence classes',h,len(P),len(F))
  assert len(F)=={4:2,5:4,6:3}[h]
 for H in sorted(histogram(f) for f in F):print('K6 reject',check(H))
 # Four artificial odd stations: two all-minus and two all-plus. The K2,2 choice
 # at M with one opposite double contact per axis is consistent with all local pair
 # tests. This tests the exact same six-column kernel, NOT the full 24-site balance.
 tiny=(2,)+(0,)*62+(2,)
 print('four-site K2,2 local kernel positive control',check(tiny,False))
 print('PASS')
if __name__=='__main__':main()

