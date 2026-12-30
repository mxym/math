from itertools import combinations
from math import comb
def C(n,k=2):return comb(n,k)if n>=k else 0
for e in (0,1):
 d={(0,0):0}
 for _ in range(76):
  n={}
  for (s,w),b in d.items():
   for h in range(7):
    a=s+h;v=w+C(h)
    if a<=48-4*e and v<=9-5*e:n[a,v]=max(n.get((a,v),-1),b+(h==0))
  d=n
 mx=max(b for (s,w),b in d.items()if s==48-4*e)
 assert mx==37-e
 print('small edges',e,'max blind',mx)
assert 36+5==41<45
for t in range(6):
 for k in range(t+1):
  w=C(t)-C(k);d=C(k-1)
  assert w+d>t-3
print('all 21 cap budgets impossible')
for n in (5,9):
 M=[[22 if i==j else 1 if max(i,j)<n and (i-j)%n in(1,n-1)else 8 for j in range(11)]for i in range(11)]
 L=[]
 for s in combinations(range(11),6):
  a=[1 if i in s else -1 for i in range(11)]
  u=[sum(x*y for x,y in zip(a,row))for row in M];assert all(x%2==0 for x in u)
  v=tuple(t//2 for t in u)
  if sum(x*y for x,y in zip(a,v))==46:
   assert 11 in v;L.append((a,v))
 assert len({v for a,v in L})==len(L)==(7 if n==5 else 36)
 deg=[sum(sum(x*y for x,y in zip(a,w))==-24 for b,w in L)for a,v in L]
 assert sorted(deg)==([1]*6+[6]if n==5 else [2]*9+[3]*18+[4]*9)
 print('cycle',n,'fields',len(L),'degrees',sorted(set(deg)))
print('PASS native negative-12 graph degree <=4; C5 eleven-word excluded at every rank-38 palette, neither eleven-word shape remains on kw.')
