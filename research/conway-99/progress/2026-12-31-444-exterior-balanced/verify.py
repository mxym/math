from pathlib import Path
from fractions import Fraction as Q
from math import comb
import json
if not __debug__:raise RuntimeError('assertions required')
exec(compile(Path(__file__).with_name('stars.py').read_text(), 'stars.py', 'exec'))
for b in range(4):
 R=make(b,4);stars0=list(stars(b,4));m=len(R);c=[z[0]for z in R]
 if b<3:
  assert c[-1]==3-b and not stars0[-1];print('common pole blocked',b)
  continue
 price,gap=json.loads(Path(__file__).with_name('price.json').read_text())
 y=dict(price);rhs=list(c)
 for i in range(m):
  for j in range(i,m):rhs.append(2*c[i]*(c[j]-(i==j)))
 rhs +=[0]*(m*(m-1)//2);assert len(y)==26 and all(0<=i<len(rhs) for i in y)
 def column(a,v):
  z=[int(a==i) for i in range(m)]
  for i in range(m):
   for j in range(i,m):z.append(v[i]*(v[j]-(i==j))+(a==i)*v[j])
  for i in range(m):
   for j in range(i+1,m):z.append((a==i)*v[j]-(a==j)*v[i])
  return sum(z[k]*w for k,w in y.items())
 lhs=sum(n*min(column(a,v)for v in ww)for a,(n,ww)in enumerate(zip(c,stars0)))
 assert gap==16 and lhs-sum(rhs[k]*w for k,w in y.items())==gap
 print('last double cube: colors',m,'columns',sum(map(len,stars0)),'strict integer difference',gap)
for d,end in ((8,20),(7,15)):
 upper=Q(672,10)/(Q(576,55)+Q(576,10*d)-Q(144,10))
 assert int(upper)==end;print('global cap',d,upper,end)
