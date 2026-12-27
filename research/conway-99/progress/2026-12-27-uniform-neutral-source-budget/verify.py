"""Zhang, Yongxian. Rank-free finite checks for the coordinated founder/extra count."""
from itertools import combinations
from collections import Counter
T=set(range(14));neg={0,2};cats=Counter()
for a in combinations(range(4,14),4):
 pos={1,3,*a};Z=T-pos-neg;rows=[]
 for p in pos:
  h=p^1
  if h not in Z:continue
  c=Counter()
  for z in Z-{h}:
   Q={p,z,*neg}
   if any(i^1 in Q for i in Q):continue
   tip={i:1 if i in pos|{z} else -1 for i in T-{p,h}}
   m=sum(x!=tip[i^1] for i,x in tip.items())//2;c[m]+=1
  rows.append((c[6],c[4]))
 cats[tuple(sorted(rows))]+=1
assert cats=={((2,3),)*4:80,((0,4),)*2:120,():10}
assert 2*(2*(15-1)-22)==12<14 and 2*(21-4)==34
for M,N,raw,refund in [(8,1,38,34),(3,0,12,8),(1,0,4,0)]:
 sc=lambda t:sum(M*a+N*b for a,b in t)
 cut=lambda t:sum(max(0,M*a+N*b-2) for a,b in t)
 assert max(map(sc,cats))==2*raw and max(map(cut,cats))==2*refund
for K in (16,18,20,22,24):
 c0=2*K+13
 assert [47+2*K-c for c in range(c0,c0+8,2)]==[34,32,30,28]
for e in range(5):
 for s in (0,1,2):
  if (e<2 and s) or (e==4 and s>1):continue
  for b2 in range(2*e-2*s+1):
   assert 26-4*e+s<=26-3*s-2*b2
print('210 signed links; saturated 22/28; three pure-source refunds 34,8,0; all five size cutoffs PASS')