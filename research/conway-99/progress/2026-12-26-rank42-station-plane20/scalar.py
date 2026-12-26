from itertools import combinations,product
from collections import Counter,defaultdict
from fractions import Fraction
from math import comb
def parts(s,k=6):
 if k==0:
  if s==0:yield ()
  return
 for j in range(s+1):
  for n in parts(s-j,k-1):yield (j,)+n
def scale(n,k):
 r=[0]*6
 for i,v in enumerate(n):r[(k*(i+1))%7-1]=v
 return tuple(r)
def canonical(s):
 return [n for n in parts(s)if sum((j+1)*v for j,v in enumerate(n))%7==0 and all(n<=scale(n,k)for k in range(1,7))]
def inside(n):
 s=sum(n);O=[i for i in range(6)if n[i]]
 R={a:[]for a in O}
 for a in O:
  nn=[v-int(j==a)for j,v in enumerate(n)]
  for q in product(*[range(l+1)for l in nn]):
   d=sum(q)
   if not 1<=d<=min(14,2*s-15):continue
   if (sum((j+1)*q[j]for j in O)-3*(a+1))%7:continue
   R[a].append(q)
 while True:
  if any(not R[a]for a in O):return None
  ds={a:min(map(sum,R[a]))for a in O}
  if 2*sum(n[a]*n[5-a]for a in O)<s*(30-2*s)+sum(n[a]*ds[a]*(ds[a]-2)for a in O):return None
  old=sum(map(len,R.values()))
  for a in O:
   def ok(q):
    y=sum(q[j]*(ds[j]-1)for j in O);d=sum(q)
    if y>2*s-16 or 2*n[5-a]<30-2*s-d+y:return False
    return all(not q[j]or any(z[a] for z in R[j])for j in O)
   R[a]=[q for q in R[a]if ok(q)]
  if sum(map(len,R.values()))==old:return R
def full(n,R):
 s=sum(n);O=list(R);cols=[(a,q)for a in O for q in R[a]]
 for q in product(*[range(v+1)for v in n]):
  if sum(q)<=14 and sum((j+1)*q[j]for j in O)%7==0:cols.append((-1,q))
 def col(a,q):
  z=[int(a==t)for t in [-1,*O]]+[q[j]for j in O]
  z.extend((a==i)*q[j]-(a==j)*q[i] for i,j in combinations(O,2))
  for i in O:
   for j in O:
    if j>i:continue
    if i==j:z.append(q[i]*(q[i]-1)+(a==i)*q[i])
    else:z.append(q[i]*q[j]+(a==i)*q[j])
  return z
 b=[99-s]+[n[t]for t in O]+[14*n[j] for j in O]+[0 for i,j in combinations(O,2)]
 for i in O:
  for j in O:
   if j<=i:b.append(2*n[i]*(n[j]-(i==j)))
 return cols,np.asarray([col(a,q)for a,q in cols],dtype=np.int64).T,np.array(b,dtype=np.int64)
from functools import cache
@cache
def norms(a,w2):
 d=(a+4)//9;p=a-9*d
 ly=[22,23,28,33,46][abs(p)];ly+=22*a*d-99*d*d
 y=ly+(a-ly)%2
 bad={(0,14),(0,16),(0,18),(0,20),(0,24),(1,21),(1,25),(1,27),(2,22),(2,24),(2,26),(3,35),(3,37),(4,44)}
 while (y-2*a*a-w2)%7 or (abs(p),y-22*a*d+99*d*d) in bad:y+=2
 z=max(18*abs(a),((18*a)**2+98)//99);z+=z%2
 while (z-2*a*a)%7:z+=2
 return y,z
def native(n,cols,E,r,prices,seen):
 O=[i for i in range(6) if n[i]];L=len(cols)
 WW=[]
 for k in [1,2,3]:
  w=[(k*(i+1)+3)%7-3 for i in range(6)];S=sum(x*t for x,t in zip(w,n));assert S%7==0;a=S//7;w2=sum(x*x*t for x,t in zip(w,n));ar=w2%7
  assert ar!=0
  yy,zz=norms(a,ar);total=w2+4*a*a
  yvals=[j for j in range(yy,total-zz+1,14)if (abs(a),j)not in ((1,25),(1,27),(3,35),(3,37))]
  def decode(row):
   c,q=row;wp=w[c]if c>=0 else 0;z0=(sum(i*j for i,j in zip(w,q))+4*wp)
   assert z0%7==0;z0//=7;y0=wp-z0
   yl,zl=yy,zz
   for t in [-2,-1,1,2]:
    yf,zf=norms(a-t,ar)
    yl=max(yl,yf+2*t*(7*y0+2*a)-23*t*t)
    zl=max(zl,zf+2*t*(7*z0+2*a)-30*t*t)
   return y0*y0,yl,zl
  ds=np.array([decode(q)for q in cols])
  opts=[]
  for y in yvals:
   z=total-y;mask=(ds[:,1]<=y)&(ds[:,2]<=z)
   opts.append((y,mask))
  WW.append((ds[:,0],opts))
 if any(not vals for d,vals in WW):assert not prices;return
 rt=np.vstack([E,*[d for d,o in WW]])
 good=[]
 for inds in product(*[range(len(opts))for d,opts in WW]):
  values=[opts[i][0]for (d,opts),i in zip(WW,inds)];mask=np.ones(L,dtype=bool)
  for (d,opts),i in zip(WW,inds):mask&=opts[i][1]
  if any(not any(mask[i]for i,(col,q)in enumerate(cols)if col==a0)for a0 in [-1,*O]):continue
  key='/'.join(map(str,values));price(rt[:,mask],np.array([*r,*values]),prices.pop(key));seen[1]+=1
 assert not prices

import numpy as np,json,base64,gzip
from pathlib import Path
D=Path(__file__).resolve().parent
def price(E,r,values):
 y=np.asarray(values,dtype=np.int64)
 assert E.shape[0]==len(r)==len(values) and E.shape[1]>0
 assert max(int(abs(E).max()),int(abs(r).max()))*max(map(abs,values))*len(values)<2**62
 assert int((E.T@y).max())<=0 and int(r@y)>0
def db(s):
 return json.loads(gzip.decompress(base64.b64decode((D/('prices%s.b64'%s)).read_text())))
allowed={16:[[1,4,3,3,4,1],[2,3,3,3,3,2]],17:[[0,2,3,5,5,2],[0,2,4,4,4,3],[0,3,4,2,4,4],[0,4,4,4,3,2],[1,1,3,5,4,3],[1,2,3,3,4,4],[1,3,3,4,5,1],[1,3,4,3,4,2],[1,5,5,2,2,2],[2,2,3,5,2,3],[2,2,4,3,3,3]]}

def verify(s,tickets,outer=False):
 seen=[0,0];u=0
 for nn in tickets:
  if not outer:
   if list(nn)in allowed[s]or not sum((i+1)**2*x for i,x in enumerate(nn))%7:continue
  R=inside(nn)
  if not R:continue
  u+=1;cols,E,r=full(nn,R);k=','.join(map(str,nn));pr=records.pop(k)
  if isinstance(pr,list):price(E,r,pr);seen[0]+=1
  else:native(nn,cols,E,r,pr,seen)
 assert not records
 print(s,'active histograms',u,'full and lifted prices',seen,flush=True)
 return u,seen
for s,stats in [(16,(417,[407,175])),(17,(526,[503,276]))]:
 records=db(s);assert verify(s,canonical(s))==stats
OUTSIDE=[(0,1,2,8,5,2),(0,2,4,4,9,0),(0,2,4,11,2,0),(1,1,2,7,2,5),(0,2,4,4,2,7)]
records=db('outer');assert verify(0,OUTSIDE,True)==(5,[4,30])
print('PASS complete two-shell physical screening for sixteen, seventeen and the five longer residual inventories.')
