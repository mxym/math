from fractions import Fraction as F
from itertools import combinations_with_replacement,product
from math import comb
import json
from pathlib import Path
if not __debug__:raise RuntimeError("run without -O")
U=(0,2,4,6,8);S=(12,14,12,6,8)
trip=[(a,b,c,s)for a,b,c in combinations_with_replacement(U,3)for s in ((1,-1)if a else (0,))]
cols=[('p',a)for a in U]+[('t',t)for t in trip]
def phi(h,w,a,b,c,sg):
 r=F(24*sg*c-a*b,576);A=1-F(a*a,576);B=1-F(b*b,576)
 if h==1:
  if a*b==0:return 0
  val=r
 elif h==2:val=(7*r*r-A*B)/6
 else:raise ValueError('degree')
 return w[U.index(a)]*w[U.index(b)]*val
def score(h,vec,tr):
 w=[F(x,1000)for x in vec]
 key,v=tr
 if key=='p':
  a=v;r=1-F(a*a,576);return 2*w[U.index(a)]**2*r**h
 a,b,c,sign=v
 # If a zero occurs as the opposite side c, r has no signed c part;
 # if it is a root-neighbor side, average over an independent random orientation.
 # At h=2 those two signs of r have equal square, since then a*b=0.
 sg=sign or 1
 return 2*sum(phi(h,w,x,y,z,sg) for x,y,z in ((a,b,c),(a,c,b),(b,c,a)))
def bank(n,vs):
 N=len(cols)
 def mk(f):return tuple(f(k,v)for k,v in cols)
 eq=[(mk(lambda k,v:int(k=='p')),comb(n,2))]
 for a in U:
  eq.append((mk(lambda k,v:-(n-2)*int(a==v)if k=='p'else v[:3].count(a)),0))
 q,r=divmod(24*n,55)
 ge=[(mk(lambda k,v:S[U.index(v)]if k=='p'else 0),55*comb(q,2)+r*q)]
 for h,w in vs:ge.append((tuple(score(h,w,c)for c in cols),0))
 return eq,ge
def run():
 data=json.loads(Path(__file__).with_name('price.json').read_text())
 n=19;vs=data['kernels'];eq,ge=bank(n,vs);D=data['scale']
 e=[F(x,D)for x in data['equal']];u=[F(x,D)for x in data['ineq']]
 assert len(eq)==len(e) and len(ge)==len(u) and min(u)>=0
 combrows=list(zip(e,eq))+list(zip(u,ge))
 l=sum(q*b for q,(a,b)in combrows)
 R=[int(k=='t'and v==(8,8,8,-1))-sum(q*a[i]for q,(a,b)in combrows)for i,(k,v)in enumerate(cols)]
 # Exact counts: sum pair multiplicities=C(n,2), sum triple multiplicities=C(n,3).
 l+=min(R[:5])*comb(n,2)+min(R[5:])*comb(n,3)
 print('angles',len(cols[:5]),'signed triples',len(cols[5:]),'nonzero kernel prices',sum(bool(z)for z in u[1:]),'lower',l)
 assert l>15
 print('at least 16 negative product-eight triangles = at least four distinct physical tetrahedra')
if __name__=='__main__':run()
