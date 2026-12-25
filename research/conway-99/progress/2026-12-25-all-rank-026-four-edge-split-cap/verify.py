from fractions import Fraction as F
from itertools import combinations
from math import comb

def req(k):
 h=max(0,4-k)
 return (h-1)*(h-2)//2 if h>=3 else 0

def cgraphs(n):
 seen=set()
 for p in range(n+1):
  E=[(i,j) for i in range(p) for j in range(p,n)]
  for mask in range(1<<len(E)):
   adj=[set() for _ in range(n)]
   for k,(i,j) in enumerate(E):
    if mask>>k&1:adj[i].add(j);adj[j].add(i)
   if max((len(x&y) for x,y in combinations(adj,2)),default=0)>2:continue
   d=tuple(sorted(len(x) for x in adj))
   if sum(req(k) for k in d)<=1:seen.add((min(p,n-p),d))
 return seen
assert not cgraphs(3)
assert cgraphs(5)=={(2,(1,2,2,2,3))}
assert 33+39+1==73 and 33+2*39+3==130-16 and 39+3==78-36
for e in range(4):
 zz=F(4,9);zs=F(-16,21);ss=F(22-2*e,7)
 den=ss-zs*zs/zz;v=-3-zs/zz
 assert den==F(90-14*e,49) and v==F(-9,7)
 assert 1/zz+v*v/den>=F(63,20)
def poly(m):return (F(33,20)*m-11)**2-(4*m-3)
assert F(33,20)*11-11>0 and poly(11)>0 and poly(12)-poly(11)>0
assert poly(13)-2*poly(12)+poly(11)>0
assert F(200,33).__floor__()==6
for m in range(1,11):
 if m>6:assert 10*m-F(33,20)*m*m<0
assert (48+3*38,38//2)==(162,19) and (24+3*18,18//2)==(78,9)
print('PASS all-rank 016 e4 absent; 018 e4 five-site cancellation leaf, seven fixed coordinates, cap 10/6, two shared stock inequalities.')
