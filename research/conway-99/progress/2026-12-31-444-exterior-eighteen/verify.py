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

 assert l>15
 q={t:r-min(R[5:])for t,r in zip(trip,R[5:])};assert min(q.values())==0
 return l,q
from itertools import combinations
def local(W,q):
 A=[[0]*7 for _ in range(7)]
 for i in range(7):
  for j in range(i+1,7):
   a=8 if i==0 else -8 if (i<=3)==(j<=3) else W[i-1][j-4]
   A[i][j]=A[j][i]=a
 z=F(0);count=0
 for a,b,c in combinations(range(7),3):
  pts={a,b,c}
  if pts<={0,1,2,3}or pts<={0,4,5,6}:continue
  v=[A[a][b],A[b][c],A[c][a]];p=v[0]*v[1]*v[2];z+=q[(*sorted(map(abs,v)),(p>0)-(p<0))];count+=1
 assert count==27
 return z
if __name__=='__main__':
 l,q=run()
 W=[((-4,4,8),(4,0,4),(8,4,-4)),((0,4,4),(4,0,4),(4,4,0)),((0,4,4),(4,2,2),(4,2,2)),((2,2,4),(2,4,2),(4,2,2))]
 print('baseline',l)
 s=[local(w,q)for w in W]
 for i,z in enumerate(s):print('type',i,'27-triple excess',z)
 assert min(s)>F(7,4)
 assert 78**2-4*7*240==-636
 print('PASS: four local excesses exceed 7/4; 7t^2−78t+240 is strictly positive. At most 18 lines.')
