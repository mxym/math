from itertools import product,combinations
from fractions import Fraction as Q
from math import ceil,comb
run=0
for s in product(range(3),repeat=3): # 0 missing,1 good,2 bad
 m,k=s.count(0),s.count(2)
 SL=m+(k==0)-(m==1 and k==2)
 assert (max(k-1,0) if m==0 else 0)==k-1-m+SL
 for em in range(7):
  edges=[(i,j)for t,(i,j)in enumerate(combinations(range(3),2)) if (em>>t)&1]
  if any(s[i]==2 or s[j]==2 for i,j in edges):continue
  d=sum((s[i]==0)+(s[j]==0) for i,j in edges)
  a=sum(s[i]==0 and s[j]!=2 for i,j in product(range(3),repeat=2)if i!=j)
  assert SL>=d and 3*SL>=2*a
  run+=1
def rate(g,p):
 h=8316-g
 return 4*g-27720-10*h+max(2*h-2*p,Q(4*h+16*p,3))
assert min(ceil(rate(7944,p))for p in range(0,8317,6))==1020
assert ceil(4*7944-27720-Q(90*372,11))==1013
assert Q(27720*11+90*8316,4*11+90).__floor__()==7860
srad=set()
layers=[(x,j,r,26-x-j-r)for x in range(4)for j in range(2,7)if x<=j-2 for r in range(min(5,comb(j-2,2))+1)]
for L in product(layers,repeat=3):
 if sum(x[0]for x in L)<1 or sum(x[3]for x in L)!=69:continue
 srad.add(tuple(sorted(x[3]for x in L)))
assert srad=={(21,24,24),(22,23,24)}
print('PASS local transition graphs',run,'minimum 1020 and g<=7860, S69 radii',sorted(srad),'inverse',comb(5,3)*2**3)
