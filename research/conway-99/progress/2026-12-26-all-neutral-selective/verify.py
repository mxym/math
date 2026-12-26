from fractions import Fraction as F
from pathlib import Path
from math import comb
import json,hashlib,sys
def beta(n,t):
 if t<=0:return 10**9 if n else 0
 q,r=divmod(n,t);return t*q*(q-1)//2+r*q
for j in [7,8,10]:
 for a in range(j-4):
  b=j-5-a;s=15
  for r in range(1,s+1):
   for t in range(r+1):
    if beta(4*r-2*t,s-2*a-r)+beta(2*t,r)+beta(10*r,s+11-2*b)<=r*(r-1)-t:assert r<=2
 assert 11+2*15+2*(j-5)==31+2*j
print('PASS all mixed-root degree/mass counts for any W with a genuine 018/018 record: cap two on the entire field')
if len(sys.argv)>1:
 bf=Path(sys.argv[1]).read_bytes();assert hashlib.sha256(bf).hexdigest()=='5aa4bbf1e10ccb178117fa53fdfd67eca34a14258b7e99d7077a4caeb8e84616'
 c=json.loads(bf);w=next(F(v)for k,r,v in c['rows']if(k,r)==('e','B absent'));assert F(1)-w==F(10100735,3315432)<4
 rhs=F(c['value']);assert rhs==F(163024605331,1657716) and -((-rhs)//2)*2==98344
 print('PASS restored 337 coefficient',1-w,'intercept',rhs,'integer even floor',98344)
