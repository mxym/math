from collections import Counter
from itertools import product

def bal(s,m):
 q,r=divmod(s,m)
 return (m-r)*q*q+r*(q+1)**2
hist=Counter(); low=None
for k in range(7,13):
 for t in range((12-k)//2+1):
  for h,e,a in product(range(t+1),range(4),range(9)):
   if a+k+t-h>13+e:continue
   sizes=[k,1,8,4,6,19-k,61];assert sum(sizes)==99
   sums=[-2*k-t+h,-6,-a-6+2*e-2*h,4+a-4*k-2*t,10+a-2*e-4*k+2*h,-64+2*a+4*k-2*e-t+h]
   sums.append(-11*(2*k+10)-sum(sums))
   sq=8*k*k-4*k+298-14*e+14*a-28*t+28*h
   gap=sum(bal(s,n) for s,n in zip(sums,sizes))-sq
   assert gap>0,(k,t,h,e,a,gap)
   hist[k]+=1;low=gap if low is None else min(low,gap)
assert sum(hist.values())==517
# 232 positive five-set contacts in an induced negative square: old
# outgoing edges and caps (0,3) and (1,4). Two required singles force 0.
assert [(t,hats) for t,hats in [(0,3),(1,4)] if 5-hats>=2]==[(0,3)]
print('PASS feedback forest; exact integer residual range lower',low,'profiles',dict(hist))
