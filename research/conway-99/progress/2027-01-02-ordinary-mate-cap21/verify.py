"""Recreate the local necessary rows from the four-block rules, no data files."""
from itertools import product
from math import comb
def L(n):return comb(n,2)-max(0,n-6)
def side(k,a):
 for c in range(2,k-1):
  for r in range(min(a,k-2-c)+1):
   D=L(c)-3*a+2*r
   if D>=0 and 3*a<=L(c+r):yield c,r,D
def rows(k,s):
 for a in range(11,23):
  for b in range(max(1,21-a),min(22-a,a)+1):
   for (c,r,D),(d,t,E) in product(side(k,a),side(k,b)):
    h=s-c-d;u=h-2*a-r;v=h-2*b-t;g=k-2-c-r;f=k-2-d-t
    if g<=2*u and f<=2*v:yield a,b,c,d,r,t,D,E,g,f,u,v
if not __debug__:raise RuntimeError('enable assertions')
first=second=0
for k in [12,13,14]:
 R=list(rows(k,40))
 assert len(R)=={12:3,13:2,14:0}[k];assert all(r[:2]==(11,10) for r in R)
 for a,b,c,d,r,t,D,E,g,f,u,v in R:
  def gaps(g,d,E,u):
   return g and d-2-E>=3 and u<max(2,g,2*g-comb(g,2))
  if gaps(g,d,E,u) or gaps(f,c,D,v):first+=1;continue
  assert k==12 and (r>2*u or t>2*v);second+=1
assert(first,second)==(3,2)
print('PASS: 40 edges: 3,2,0 rows; 3 nonpartner-degree plus 2 low-tip deletions. Mate total <=21, or <=20 when m!=21.')
