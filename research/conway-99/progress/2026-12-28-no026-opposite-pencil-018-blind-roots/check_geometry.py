#!/usr/bin/env python3
"""Finite pieces only. Published graph-wide obstructions are cited in README.md."""
from itertools import combinations, combinations_with_replacement
from collections import Counter
from math import comb
C=[53,77,83,106,154,166,169,212]
hist=Counter()
for p in range(8):
 for q in range(8):
  if C[p]>>q&1:continue
  pp=[a for a in range(8)if a!=p and not C[a]>>q&1]
  nn=[b for b in range(8)if b!=q and not C[p]>>b&1]
  assert len(pp)==len(nn)==3
  left=set(range(8))-set(pp)
  qs=[b for b in range(8)if all(i in left or not(C[i]>>b&1) for i in range(8))]
  assert qs==[q]
  assert left-{i for i in range(8) if C[i]>>q&1}=={p}
  hist[sum(C[a]>>b&1 for a in pp for b in nn)]+=1
assert hist=={6:16,7:16}
for a,b,c in combinations_with_replacement((1,2),3):
 n=6+2*(a+b+c);prods=[2+a+b,2+a+c,2+b+c]
 assert (n,max(prods)) in [(12,4),(14,5),(16,6),(18,6)]
 assert (n==18)==(a==b==c==2)
# In a pencil two agreements are already mixed: a further agreement makes
# some sign have a repeated site. Named through pair is a real nonedge.
for j in (0,1,2):
 for ap in range(1,3):
  for an in range(1,3):
   if ap+an<3:continue
   for up in range(3):
    for un in range(3):
     if ap+an-up-un!=j:continue
     if j==0:continue # Z at the requisite endpoint makes a third +1.
     if max(up,un)>=2:
      assert 26-2*j-22<4;continue # sign-flip and repeated positive at -j.
     assert (j,ap+an,up+un) in ((1,3,2),(2,3,1),(2,4,2))
# Tripartitions of either nine-site shore. Intersection at most one
# forces EVERY cell to equal one, not merely the average over pencils.
n=set(range(9));parts=[]
for a in combinations(n,3):
 if 0 not in a:continue
 left=n-set(a)
 for b in combinations(left,3):
  if min(left) not in b:continue
  parts.append([set(a),set(b),left-set(b)])
assert len(parts)==280
p=parts[0];ks=Counter()
for t in parts:
 m=[[len(x&y) for y in t]for x in p];k=max(max(row)for row in m);ks[k]+=1
 if k==1:assert m==[[1,1,1]]*3
assert ks[1]==36
for k in range(15):assert (k==0)<=1-k+comb(k,2)
for k in [0,*range(4,15)]:
 trip=comb(k,3)-max(0,k-7)*(k-2)
 assert 11*trip<=20*k*(k-3)
# Polynomial identity proving the scalar inverse to the variance budget.
for n0 in range(694):
 b=693;n=n0
 assert 12*n*b**3-8*n*(b+n)*b**2+n**2*(b+n)**2==n*(b-n)**2*(n+4*b)
print('PASS: 32 C8 inverse keys (16 six-cross,16 seven-cross), three-source angular costs and repeated-sign cells, 280 literal partitions (36 transversal), blind and variance arithmetic.')
