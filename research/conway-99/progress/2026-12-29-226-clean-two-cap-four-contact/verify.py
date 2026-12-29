from itertools import product, combinations
from math import comb
import sys
if sys.flags.optimize:raise SystemExit('assertions required')
hist=[]
for k in range(9):
 for h2,h3,h4 in product(range(k+1),repeat=3):
  if h2+h3+h4!=k or 2*h2+3*h3+4*h4!=8+2*k:continue
  assert k>=4 and h4>=8-k and 2*h2+h3==2*k-8
  hist.append((k,h2,h3,h4))
assert {k for k,*_ in hist}==set(range(4,9))
assert {20-k for k,*_ in hist}&{11,14,15,16,17}=={14,15,16}
n=0
for k in range(9):
 for aa in combinations(range(8),k):
  if any(2*i not in aa and 2*i+1 not in aa for i in range(4)):continue
  assert sum(2*i in aa and 2*i+1 in aa for i in range(4))==k-4;n+=1
assert n==81
print('PASS',len(hist),'isolated-degree histograms;',n,'matching colorings; distances 12..16, L+226 14/15/16')
