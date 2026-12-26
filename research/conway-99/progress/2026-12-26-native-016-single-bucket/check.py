from math import comb
from itertools import combinations_with_replacement,product
def minnorm(a):
 q,r=divmod(22*a,99);return 99*q*q+(2*q+1)*r
def floorline(p,q,m):
 # p = Kc sum/22, q = norm. For integral vector Kc and the 99 full sites.
 return q>=minnorm(p)
def paircheck(d,s,f,t,e,r):
 for a,b in PAIRS:
  n=8*(a+b)**2+2*(a*s+b*t)**2-14*((d-6)*a*a+2*(r+2*e)*a*b+(f-6)*b*b)
  if not floorline(a+b,n,0):return False
 return True
from math import gcd
PAIRS=[(a,b) for a in range(1,6) for b in range(-5,6) if b and gcd(a,b)==1]
def system(m):
 # Exclude a high d=m site for m>=30. d>7 or <m impossible for these m.
 nmax=7 if m>=30 else m
 uv=[(u,v)for d in range(nmax+1)for u in range(d+1) for v in [d-u]if 8+2*(u-v)**2-14*(d-6)>=22 and 56*(m+7)-9*(m+7)*d+9*(u-v)**2>=0]
 h=len(uv);B=[];rhs=[];eqrows=[{}for _ in range(4+8*h)]; Q=eqrows; ub=[];vars=[]
 for i,(u,v) in enumerate(uv):
  d=u+v;s=u-v
  for k,x in enumerate((1,d,s,s*s)):Q[k][i]=x
  for k,x in enumerate((14,84,-4*s,-4*d,-d,14*d+2*s*s-d*d,(14+2*m)*s-d*s, -s)):
   Q[4+8*i+k][i]=-x
  vars.append(('s',u,v))
 rhs=[99,16*m,0,14*m+2*m*m]+[0]*8*h
 ids=range(h); nd=h
 den=9*(m+7)
 def g(i):
  u,v=uv[i];return 56*(m+7)-9*(m+7)*(u+v)+9*(u-v)**2
 for i,j in combinations_with_replacement(ids,2):
  u,v=uv[i];x,y=uv[j];s=u-v;t=x-y
  for e in(0,1):
   lo=-min(u,y)-min(v,x)+max(0,u+x-m)+max(0,v+y-m)
   hi=min(u,x)+min(v,y)-max(0,u+y-m)-max(0,v+x-m)
   if e:hi=min(0,hi)
   for r in range(lo,hi+1):
    c=(2-18*e)*(m+7)-den*r+9*s*t
    if c*c>g(i)*g(j) or not paircheck(u+v,s,x+y,t,e,r):continue
    # Variables count unordered actual pairs. For a same-state pair,
    # both endpoints contribute to its single state row; the multiplicity is two.
    #

    X=nd;nd+=1;vars.append(('p',i,j,e,r))
    for u0,v0 in ((i,j),(j,i)):
     a,b=uv[v0];sv=a-b
     for k,val in enumerate((e,1-e,e*sv,e*r,r,r*r,r*sv,sv)):
      row=Q[4+8*u0+k];row[X]=row.get(X,0)+val
 # Hoffman high-site independent sign layers; max 22.
 if m>=32:
  for sig in [1,-1]:ub.append(({i:1 for i,(u,v) in enumerate(uv)if u-v==7*sig},22))
 return Q,rhs,ub,vars

import json
from pathlib import Path
m=34
assert [(d,s)for d in range(8,m+1)for s in range(-d,d+1,2)
        if 56*(m+7)-9*(m+7)*d+9*s*s>=0]==[(34,-34),(34,34)]
assert 4*m>7*14 and 20<m
Q,b,U,V=system(m);P=json.loads((Path(__file__).parent/'prices.json').read_text())
assert (len(V),len(Q),len(U))==(1852,220,2)
assert len(P)==len(Q)+len(U) and all(type(v)==int for v in P) and min(P[len(Q):])>=0
cols=[0]*len(V)
for a,row in zip(P,Q+[x for x,y in U]):
 for j,x in row.items():cols[j]+=a*x
payment=sum(x*y for x,y in zip(P,b+[y for x,y in U]))
assert min(cols)==845 and payment==-1731
print(f'PASS {len(V)} physical columns, {sum(x!=0 for x in P)} integer prices, least coefficient {min(cols)}, RHS {payment}.')
