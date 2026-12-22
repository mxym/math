"""Two rank-48 mixed-coordinate quadratic rows; reconstruct their physical vector relations exactly."""
from projection import *
ABSENT.remove((3,35));K=tuple(k for k in keys()if k[0]);world=[]
for s,h in [(3,(1,0,0,1)),(1,(1,2,3,1))]:
 acc=Counter()
 for n,coef in ((1,48),(2,1)):
  D=hist(s,False,h,n)
  for k in K:acc[k]+=coef*(1+int(k[0]!=0))*sum(x*c for x,c in D.get(k,[]))
 g=gcd(*acc.values());v={k:z//g for k,z in acc.items()if z};print('ROW',s,v);world.append(v)
assert world==[{(2,32):-1,(4,44):5},{(2,32):1,(3,35):-3,(4,44):4}]
print('VERIFIED S232=5 S444 and S335=3 S444')
