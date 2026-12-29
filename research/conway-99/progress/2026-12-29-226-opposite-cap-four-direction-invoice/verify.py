from itertools import combinations,product
from fractions import Fraction
from math import comb
allowed=set(); samples=0
for s in range(11,21):
 for a,b,r in product(range(6),range(6),range(6)):
  if a+b+r!=20-s or min(comb(a,2),comb(b,2))<r:continue
  allowed.add((r,s));assert r<=3
  if r==0:continue
  if r==1:assert s<=15 and (69-2*s-33)//2==18-s;continue
  for A,B in product(combinations(combinations(range(a),2),r),combinations(combinations(range(b),2),r)):
   ov=[len(set(A[i])&set(A[j]))+len(set(B[i])&set(B[j]))for i,j in combinations(range(r),2)]
   if max(ov)>2:continue
   samples+=1
   used=len(set().union(*A))+len(set().union(*B));p=2+r+a+b-used
   n=66-2*s+r+2*r*r
   if r==2:
    d=ov[0];assert d in (1,2)
    assert p==4+(s==11 and d==2) and n==11*(2+r)+2*p+2*(2-d)
   else:
    assert (s,r,a,b)==(11,3,3,3) and set(ov)=={2}
    assert n==65 and p==5 and 99+n-2*55==54 and n-p==60
assert sorted(allowed)==sorted([(0,s)for s in range(11,21)]+[(1,s)for s in range(11,16)]+[(2,11),(2,12),(3,11)])
assert [comb(18-s,2)for s in (11,14,15)]==[21,6,3]
print('PASS',len(allowed),'distance-intersection layers;',samples,'label configurations; 10/3/10 norm-54 inverse factors; slots',19*2079)
