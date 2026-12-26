from fractions import Fraction as F
from itertools import combinations
from math import comb
def t(n,m):
 q,r=divmod(n,m);return m*comb(q,2)+r*q
for m in (3,10,21,22):
 for n in range(50):assert n*(n-m)<=2*m*t(n,m)
for n in range(36):
 assert n<=10+t(n,10);assert n*(n-1)<=9*n+20*t(n,10)
 assert n*(n-1)<=2*n+70+34*t(n,10)
for n in range(5):
 assert n<=3+t(n,3);assert n*(n-1)<=2*n+6*t(n,3)
L={}
for u in (0,2,4,6):
 for v in range(0,u+1,2):
  a=u+v
  if a<6:continue
  h=F(27*a+18*v+(u-v)**2,63)-F(a*a,56);assert h>0
  b=F(a*a,4)/h;L[u,v]=b
  for n in range(49):assert min(comb(n,2),(32*n-b*n*n)//16)<=n
assert len(L)==6 and min(L.values())==F(1134,323)>F(7,2)
for m in range(3):
 ps=list(range(m));ns=list(range(m,5));edges=[(i,j)for i in ps for j in ns]
 for mask in range(1<<len(edges)):
  E={p for k,p in enumerate(edges) if mask>>k&1}
  adj=[{j if i==x else i for i,j in E if x in (i,j)}for x in range(5)]
  if any(len(adj[a]&adj[b])>2 for a,b in combinations(range(5),2)):continue
  assert len(E)<=5
  for p,q in E:assert 2*((4-len(adj[p]))+(4-len(adj[q])))>=6
assert 3*26+6*(-2)==66 and (66-26)//8==5
print('PASS physical six rational mean bounds',L,'five-point exterior graphs, triangle and moment integers')
