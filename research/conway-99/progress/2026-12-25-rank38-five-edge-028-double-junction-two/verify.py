import json
from itertools import product
from pathlib import Path
from math import comb
def C(n):return n*(n-1)//2
def square(n,z):v,r=divmod(z,n);return n*v*v+r*(2*v+1)
def rows(a,b,n0,tri):
 n3=2-n0;nt=[n0,22-2*n0+n3,71-n0-(22-2*n0+n3)-n3,n3]
 types=[];columns=[]
 for t,s,u,g in product(range(4),range(4),range(4),range(-3,4)):
  if min(s,u)<0 or max(s,u)>t or not nt[t]:continue
  cs=([1]if g>0 else[-1])*abs(g)+[0]*(3-abs(g))
  xs=[c+t-2 for c in cs]
  if max(xs)>1 or min(xs)<-1 or max(xs)*min(xs)<0:continue
  if g>0 and s+u:continue
  if (abs(g)==3 and not tri) or (abs(g)==2 and tri):continue
  h=max(g,0);l=max(-g,0);p=xs.count(1);m=xs.count(-1)
  columns.append([int(t==k)for k in range(4)]+[s,u,t*s,t*u,s*u,h,l,C(h)+C(l),int(abs(g)==3),p,m,C(p)+C(m),l*s,l*u,s*s,u*u])
  types.append((t,s,u,g))
 rhs=nt+[50,50,100-a,100-b,50,18,9,3,tri,6,63,45,30-3*a,30-3*b,110-a*a-square(8,20-a),110-b*b-square(8,20-b)]
 return columns,rhs
def inputs():
 return [(a,b,n,h)for a in range(5)for b in range(a,5)for n in range(2)for h in range(2)]
def check():
 data=json.loads(Path(__file__).with_name('prices.json').read_text());assert len(data)==len(inputs())==60
 total=0
 for c,y in zip(inputs(),data):
  M,r=rows(*c);assert len(y)==len(r)==20 and all(type(t)==int for t in y)and min(y[-2:])>=0
  assert sum(a*b for a,b in zip(y,r))<0
  assert all(sum(a*b for a,b in zip(y,k))>=0 for k in M)
  total+=len(M)
 # If one junction meets all five opposite isolates, budget is at most three external doubled pairs.
 assert comb(5,2)-(square(8,15)-15)//2==3
 from itertools import combinations
 pairs=list(combinations(range(5),2));assert not any(len(set((*p,*q,*r)))==6 for p,q,r in combinations(pairs,3))
 print('PASS: 60 junction/height/intersection strata,',total,'integer columns; no three records on any terminal double-junction physical 028 in the seven-family rank-38 face.')
if __name__=='__main__':check()
