from itertools import product
from random import Random
from collections import Counter
R=Random(131337)
def features(p):
 a,b,c=p>>2,p>>1&1,p&1;return (a,b,c,a*b,a*c,b*c)
def packet(dom,req):
 n=len(dom);a,b,c,ab,ac,bc=req
 base=(n-a-b-c+ab+ac+bc,c-ac-bc,b-ab-bc,bc,a-ab-ac,ac,ab,0);sg=(-1,1,1,-1,1,-1,-1,1)
 lower=[sum((P&~D)==0 for P in dom) for D in range(256)]
 ans=[0]*n
 for tau in range(min(ab,ac,bc)+1):
  target=[base[j]+tau*sg[j] for j in range(8)]
  cap=[sum(v for j,v in enumerate(target) if D>>j&1) for D in range(256)]
  if any(a<b for a,b in zip(cap,lower)):continue
  for j in range(8):
   core=255
   for D in range(256):
    if D>>j&1 and cap[D]==lower[D]:core&=D
   for i,P in enumerate(dom):
    if P>>j&1 and not P&~core:ans[i]|=1<<j
 return ans
def brute(dom,req):
 ans=[0]*len(dom)
 for x in product(*[[p for p in range(8)if mask>>p&1] for mask in dom]):
  if tuple(map(sum,zip(*(features(p)for p in x))))==req:
   for i,p in enumerate(x):ans[i]|=1<<p
 return ans
C=Counter()
for i in range(400):
 n=R.randrange(2,8);dd=[R.sample(range(8),R.randrange(1,4))for _ in range(n)];dom=[sum(1<<p for p in v)for v in dd]
 if i%2: y=[R.choice(o)for o in dd]
 else:y=R.choices(range(8),k=n)
 req=tuple(map(sum,zip(*(features(p)for p in y))))
 h=packet(dom,req);b=brute(dom,req);assert h==b,(dom,req,h,b);C[bool(sum(h))]+=1
print('PASS',dict(C),'400 random full ordinal three-corner checks with exact per-site extension sets.')