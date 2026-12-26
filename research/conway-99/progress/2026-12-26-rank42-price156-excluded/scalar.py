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
def native(n,cols,E,r,prices,permitted):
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
  key='/'.join(map(str,values))
  if tuple(values)in permitted:continue
  val(rt[:,mask],np.array([*r,*values]),prices.pop(key))
 assert not prices


import numpy as np,json,base64,gzip
from pathlib import Path
DIR=Path(__file__).resolve().parent
def val(E,r,v):
    assert isinstance(v,list) and len(v)==len(r)==E.shape[0]
    cap=max(int(abs(E).max()),int(abs(r).max()))
    assert cap*max(map(abs,v))*len(v)<2**62
    y=np.array(v,dtype=np.int64)
    assert np.max(E.T@y)<=0 and r@y>0
def db():
    raw=json.loads((DIR/'prices.json').read_text())
    dec=lambda z:json.loads(gzip.decompress(base64.b64decode(z)))
    raw['scalar']={w:dec(z)for w,z in raw['scalar'].items()}
    raw['basic']={int(n):v for z in raw['basic']for n,v in dec(z).items()}
    raw['extra']={int(n):dec(z)for n,z in raw['extra'].items()}
    raw['p20']=dec(raw['p20']);raw['b45']=[dec(z)for z in raw['b45']]
    return raw
def scverify():
    tables=db()['scalar'];N=0
    for w,t in tables.items():
        for n,v in t.items():
            n=tuple(map(int,n.split(',')));assert sum(n)==int(w)
            R=inside(n)
            if v==0:assert R is None
            else:
                assert R is not None
                cols,E,r=full(n,R);val(E,r,v);N+=1
        print('scalar',w,len(t),flush=True)
    print('PASS scalar full-domain prices',N)
if __name__=='__main__':scverify()
