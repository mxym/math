from itertools import combinations,product
from math import comb
from fractions import Fraction as F
assert __debug__
pairs=list(combinations(range(4),2))
data=[(8,9,9,9,9,10),(8,9,9,9,11,8),(8,9,9,10,10,8),(8,9,10,10,9,8)]
# The two positive neighbors of a height-two parent have row weight four,
# common negative count one; fewer than two opposite sites can miss both.
S=list(combinations(range(8),4))
assert all(len(set(range(8))-(set(a)|set(b)))==1 for a in S for b in S if len(set(a)&set(b))==1)
def profile(rho):
 for a,b,e,c,g,nh,k,q0,hw in product(range(3),range(3),range(3),range(5),range(8),range(17),range(7),range(4),range(20)):
  if e>min(a,b)or hw!=a+b+c-e:continue
  if 16+hw!=11+k-q0:continue
  if nh!=2*(a+b)+rho-54-2*g or 3*nh<7+hw:continue
  yield (a,b,e,c,g,nh,k,q0,hw)
assert not list(profile(52))
p54=list(profile(54));assert p54==[(1,1,1,0,0,4,6,0,1)]
for z_end in [0,1]:
 degrees=[1,1]+[0]*5;z=0 if z_end else 2
 m=[3+d-(i==z)for i,d in enumerate(degrees)];n=m.count(4)
 assert n in [1,2] and m.count(3)==8-2*n and 4*n+4*m.count(3)>=24
for idx,s in enumerate(data):
 rho=[sum(v for v,p in zip(s,pairs) if i in p)for i in range(4)]
 edges=[p for p,r in zip(pairs,s)if r==8]
 assert all(any(r<=9 and i in p for p,r in zip(pairs,s))for i in range(4))
 if idx==0:assert edges==[(0,1)] and sum(rho[t]for t in edges[0])==52
 else:
  assert edges==[(0,1),(2,3)] and all(sum(rho[k]for k in p)==54 for p in edges)
  assert sum(15-r for r,p in zip(s,pairs)if p not in edges)==22
for e in range(5):
 for w in range(min(e//2,1)+1):
  n=e-2*w;g=[(2*i,2*i+1)for i in range(n)]+([(2*n,2*n+1),(2*n+1,2*n+2)]if w else [])
  val=sum(F(1,[3,2,2,1,1][sum(not(set(p)&set(h))for h in g)])for p in combinations(range(13),2))
  assert val>=26+F(37,6)*e-F(3,2)*w
print('PASS: no possible ordinary-edge profile at row sum 52; sum 54 exactly',p54[0])
print('PASS: the two all-four counts 1/2 require cross stock 28/24, both exceed exactly 22; any eleven positive pins support at most three true 026s.')
