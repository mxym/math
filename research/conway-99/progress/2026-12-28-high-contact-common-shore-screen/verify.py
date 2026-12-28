from itertools import product
from math import comb
sh=12
zeros=99-2*sh
first=sh*14-sh*4
second=2*comb(sh,2)-sh*comb(4,2)
assert (zeros,first,second)==(75,120,60)
assert second-first+zeros==15
hist=[]
for n3 in range(2,zeros+1):
 for n4 in range(zeros+1-n3):
  n2=second-3*n3-6*n4
  n1=first-2*n2-3*n3-4*n4
  n0=zeros-n1-n2-n3-n4
  if min(n1,n2)<0 or n0<1:continue
  assert n0+n3+3*n4==15
  hist.append((n0,n1,n2,n3,n4))
assert max(v[4] for v in hist)==4
ans=[]
for s in (28,26,24,22):
 t0=(s+2)//2
 vs=[2+3*t+max(0,g-4) for t,g in product(range(13),range(9)) if t+g+2==t0]
 assert min(vs)==3*t0-24
 ans.append((min(vs)+1)//2)
assert ans==[11,9,8,6]
print("PASS physical common-shore lower screens",ans,"and exact 024 endpoint zero-height bound")
