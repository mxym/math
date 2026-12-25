from fractions import Fraction as F
from itertools import product,permutations,combinations
from pathlib import Path
import json
P=list(combinations(range(4),2));Q={v:i for i,v in enumerate(P)}
def sq(n,k):q,t=divmod(k,n);return n*q*q+t*(2*q+1)
def rad(a):
 d=224-F(120**2,71);v=-18+F(19*120,71);i=9;W=12*i+2*i*i-a*a-sq(8,16-a)-sq(10,20);h=180-a-F(120*90,71)
 L=W-F(90**2,71)-h*h/d;assert L>0
 return 23-F(361,71)-v*v/d-(-18+F(19*90,71)-v*h/d)**2/L
def grams(a):
 seen=set()
 for R in product((7,8,10,11),repeat=6):
  if R in seen or sum(R)>8*rad(a) or R.count(7)>1:continue
  def edge(i,j):return R[Q[min(i,j),max(i,j)]] if i!=j else 0
  if any(sorted((edge(i,j),edge(i,k),edge(j,k)))==[7,8,8] for i,j,k in combinations(range(4),3)):continue
  if any(edge(i,j)==8 and sum(edge(i,k)==edge(j,k)==8 for k in range(4))>1 for i,j in P):continue
  seen.update(tuple(edge(p[i],p[j])for i,j in P)for p in permutations(range(4)))
  yield R
def inputs():
 for a in range(5):
  for R in grams(a):
   for n0,n4 in ((0,0),(1,0),(0,1)):
    if max(R)<=11-n0:yield a,n0,n4,R
def rows(a,n0,n4,R):
 n3=3-n0-3*n4;nt=[n0,22-2*n0+n3+2*n4,0,n3,n4];nt[2]=71-sum(nt);M=[]
 for t,s,u in product(range(5),repeat=3):
  if max(s,u)>t or not nt[t] or u>6-a:continue
  for sign,mask in product((-1,1),range(16)):
   if not mask and sign==-1:continue
   c=[sign*int(mask>>i&1)for i in range(4)];x=[v+t-2 for v in c]
   if min(x)<-1 or max(x)>1 or min(x)*max(x)<0 or (max(c)>0 and s+u):continue
   col=[int(t==k)for k in range(5)]+[s,u,t*s,t*u,s*u]
   for v,w in zip(c,x):col.extend((int(v==1),int(v==-1),int(w==1),int(w==-1),s*(v==-1),u*(v==-1)))
   for i,j in P:col.extend((c[i]*c[j],x[i]*x[j]))
   M.append(col+[s*s,u*u])
 rhs=nt+[50,40,100,80-a,40]+[7,4,2,21,10,8-a]*4+sum(([11-r,23-r]for r in R),[])+[70,80-a*a-sq(8,16-a)]
 return M,rhs
def check():
 C=list(inputs());D=json.loads(Path(__file__).with_name('prices.json').read_text())
 assert [sum(1 for _ in grams(a))for a in range(5)]==[0,0,0,2,13]
 assert len(D)==len(C)==39
 total=0
 for k,y in zip(C,D):
  cols,r=rows(*k);assert len(y)==len(r)==48 and min(y[-2:])>=0 and all(type(i)==int for i in y)
  assert sum(a*b for a,b in zip(r,y))<0 and all(sum(a*b for a,b in zip(z,y))>=0 for z in cols)
  total+=len(cols)
 print('PASS: 15 distance patterns with junction heights, 39 full outer strata,',total,'integer columns, every [upper] price sign and all exact inequalities checked; terminal single-junction 028 at most three actual exchanges.')
if __name__=='__main__':check()
