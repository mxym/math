"""Finite arithmetic and station-label audits for the paired zero-cap inverse."""
from itertools import product, permutations, combinations
from math import comb
from fractions import Fraction
from collections import Counter

# Local neighborhood has pair 0=y,cap; pairs1..4=tip,its mate; last2 are bits.
# Evaluate W at actual centers: its values vanish on X,B2, and on B1 are -1-Y-Y'.
counts=Counter()
for b in product(range(2),repeat=2):
 for d in product(range(2),repeat=2):
  l={10+2*i+z for i,z in enumerate(b)}; ll={10+2*i+z for i,z in enumerate(d)}
  typ=['X','B2']+4*['B2','B1']+4*['B1']
  W=[(-1+int(i in l)+int(i in ll)) if t=='B1' else 0 for i,t in enumerate(typ)]
  pats=[tuple(sorted(W[i:i+2])) for i in range(0,14,2)]
  c=sum(u==v for u,v in zip(b,d))
  assert Counter(pats)==Counter({(-1,0):4,(0,0):3-c,(-1,1):c})
  collected=[i for i in range(14) if W[i]==0 and W[i^1]==-1]
  assert collected==[2,4,6,8]
  counts[c]+=1
assert counts=={0:4,1:8,2:4}

# Abstract 4 active points and all eight distinct cross commoners, with independent
# relabellings. Use ONLY adjacency and preidentified T, not the mate lookup, in decoding.
P=[frozenset((0,1)),frozenset((2,3))]
cross=[(a,b) for a in sorted(P[0]) for b in sorted(P[1])]
adj0={i:set() for i in range(12)}
def add(a,b): adj0[a].add(b); adj0[b].add(a)
add(0,1);add(2,3)
for k,(a,b) in enumerate(cross):
 for t in (4+2*k,5+2*k): add(t,a);add(t,b)
T={x:adj0[x]-set(range(4)) for x in range(4)}
runs=0
for x in range(4):
 for chosen in permutations(T[x]):
  hits=0
  for a in (1,2,3):
   ij={chosen[0],chosen[a]};kl=set(chosen)-ij
   def other(pair,known):
    i,j=pair;t=(adj0[i]&adj0[j])-{known}
    return next(iter(t)) if len(t)==1 else None
   u,v=other(ij,x),other(kl,x)
   if u is None or v is None or u==v or v not in adj0[u]:continue
   for root in (u,v):
    y=other(T[root]-adj0[x],root)
    assert {x,y,u,v}=={0,1,2,3} and y in adj0[x]
   hits+=1
  assert hits==1
  runs+=1
assert runs==96
assert 3*77//4==57
for c in (2,3,4):
 for e in range(comb(c,2)+1):
  if 6*c<4*e:continue
  assert 3*(6*c-4*e)//c==int(Fraction(18*c-12*e,c))
assert all(m<=1+comb(m,2) for m in range(100))
print('PASS: 16 two-source bit tables, 96 rooted tip orders both reverse roots, globally 57 and floor(18-12 e/c).')
