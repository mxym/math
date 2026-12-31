from itertools import product
from math import comb
if not __debug__:raise RuntimeError('assertions required')
J={0,1,-1,2,-2,3,-3,4,-4,6,-6}
root={(x,y)for x,y in product(range(-6,7),repeat=2)if not (x+y)%7 and x-y in J}
assert max(abs(x)for x,y in root)==5
assert 11 not in {x-y for x,y in product(J,repeat=2)}
assert max(abs(x-y)for x,y in product(range(-4,5),repeat=2))==8
assert 7-(10-6)==3
assert 14-2==12 and 16-4==12 and 14-3==11
def tau(n,k):q,r=divmod(n,k);return k*comb(q,2)+q*r
def ok(f,t,n):
 p=comb(f,2);e=min(t//2,t-tau(f,10));h=min(p,(f*(36-f)+9*t+18*e)//18)
 return e>=0 and h>=0 and 2399*t+18600*f+30223*n>=1049215+292*(p-h)
res=[];w=[]
for n in range(30):
 for t in range(439):
  fs=[f for f in range(55)if ok(f,t,n)]
  if fs:
   res.append(t);w.append(fs);break
assert res==[182,171,160,150,139,128,118,108,98,90,81,73,66,59,53,47,41,36,30,26,22,18,15,12,9,7,5,4,2,0]
assert w[0]==[51,52,53,54] and min(t+11*n for n,t in enumerate(res))==182
print('PASS: endpoint signed ledger, four-way separation, all 55 F and N=0..29:',res)
print('PASS: T+11N>=182 and N=0,T=182 requires F in',w[0])
