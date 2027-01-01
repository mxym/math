"""Verified graph-wide bounds, via the already published 702 binning, with four parent script arguments."""
import sys,hashlib
from pathlib import Path
from collections import Counter
here=Path(__file__).resolve().parent;sys.path.insert(0,str(here))
from affine import bounds,nlower
names=['2027-01-02-native339-702-stock-exclusion','2027-01-02-native446-cap-deficit','2027-01-02-native339-no-three-leaf-prisms','2027-01-02-native339-gram-interval']
paths=[Path(k).resolve()for k in sys.argv[1:]]or[here.parent/k/'census.py'for k in names]
assert len(paths)==4
old=paths[0];oldplanes=old.with_name('planes.py')
assert hashlib.sha256(old.read_bytes()).hexdigest()=='7733d67459aa22b1d7f841017c0746639c4195242fd48af688153fc4733e7554'
assert hashlib.sha256(oldplanes.read_bytes()).hexdigest()=='bc6dce3a3094ddaf01911eef050199dda50e4ef0a54aa00ada974332eb8a434e'
sys.argv=list(map(str,paths))
ctx={'__file__':str(old)};exec(old.read_text().split("print('702 exact")[0],ctx);rr=ctx['rr']
def count(n,f,quick=True):
 nums=[0]*6
 for row,Q,lo,hi,b in rr(n,f):
  nn,ff,U,D,*_=row;assert (n,f)==(nn,ff)
  nums[0]+=1
  for I in range(lo,hi+1):
   nums[1]+=1
   if b and Q<2:continue
   nums[2]+=1;l,h,ql,qh=bounds(n,f,U,D,I)
   if not ql<=Q<=qh:continue
   for k in range(l,h+1): # deliberately no parity on k
    nums[3]+=1
    if nlower(4,f,U,D,I,Q,k)>n:continue
    nums[4]+=1
    if nlower(5,f,U,D,I,Q,k)>n:continue
    nums[5]+=1
    if quick:return nums
 return nums
prior=[705,703,700,698,696,693,691,688,686];minT=[709,707,704,702,700,697,695,693,690]
floors=[]
for f,n in enumerate(prior):
 while n<minT[f]:
  # Native Hoffman term by itself is above all the budgets tested here.
  assert 21700*n-14992136-25064*(2-2*f)<1764172
  z=count(n,f)
  print('F',f,'N',n,'counts',z,'(stop at first nonexcluded if final count is 1)',flush=True)
  if f==1 and n==703:assert z==[180,205,118,15,5,0]
  if z[-1]:break
  n+=1
 floors.append(n)
print('Necessary 018 lower bounds',floors,flush=True)

assert floors==[706,704,701,698,697,694,692,689,686]
