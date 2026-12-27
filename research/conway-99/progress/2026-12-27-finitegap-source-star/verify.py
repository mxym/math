from itertools import combinations
from fractions import Fraction as F
def gaps(n,j):
 return sorted(c for c in range(45,4*n-18,2) if 4*n-5-c in j)
FS={28-2*t for t in (0,1,-1,2,-2,4,-4)};VV={32-2*t for t in range(-4,5)}
assert FS=={20,24,26,28,30,32,36} and VV==set(range(24,41,2))
assert [gaps(n,FS) for n in range(16,27,2)]==[[],[47],[45,47,49,51,55],[47,51,53,55,57,59,63],[55,59,61,63,65,67,71],[63,67,69,71,73,75,79]]
assert [gaps(n,VV) for n in range(16,27,2)]==[[],[],[45,47,49,51],[45,47,49,51,53,55,57,59],[51,53,55,57,59,61,63,65,67],[59,61,63,65,67,69,71,73,75]]
assert FS-{26,30,24,32}=={20,28,36} and VV-{26,38,24,40}=={28,30,32,34,36}
# For every triangle-free graph on at most six points build the actual wedge-exception weight.
for n in range(1,7):
 E=list(combinations(range(n),2))
 for m in range(1<<len(E)):
  N=[0]*n
  for j,(x,y) in enumerate(E):
   if m>>j&1:N[x]|=1<<y;N[y]|=1<<x
  if any(N[x]&N[y] for x,y in E if N[x]>>y&1):continue
  W={(x,y):2 if N[x]>>y&1 else int(not(N[x]&N[y])) for x,y in E}
  assert 2*sum(W.values())<=n*n
  for C in combinations(range(n),3):
   w=[W[e] for e in combinations(C,2)]
   assert min(w)==0 or w.count(2)<=1
print('PASS: table for both heavy lengths, all size/no026/no024 gaps, actual common-neighbor weighting on triangle-free graphs through six points')