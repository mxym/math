from functools import lru_cache
from itertools import combinations_with_replacement
from math import comb
@lru_cache(None)
def comp(n,k):
 if k==1:return [(n,)]
 return [(t,*u)for t in range(n+1)for u in comp(n-t,k-1)]
def caps(n,d,g):
 lo=max(0,g-5*(n-d));hi=min(5*d,g,d+10);lo=max(lo,g-(n-d+10))
 return range(lo,hi+1)
def shape(a,b):
 H=a+b;return [1,1,2,a,a,12-2*a,b,b,12-2*b,10-H,10-H,51+2*H],[5*(4-a),5*(4-b),5*(7+H)]
f=[0,0,0,1,-1,0,1,-1,0,1,-1,0]
L=[10,10,-10,-5,-5,-10,-5,-5,-10,-5,-5,0]
pool=[5,8,11];sig=[0]*12
for j in pool:sig[j]=1 if j<11 else -1
def profile(a,b):
 n,W=shape(a,b);cs=[]
 pc=[0,0,1,1,1,1,0,0,0,0,0,0];qc=[0,0,1,0,0,0,1,1,1,0,0,0]
 for i in range(12):
  if not n[i]:continue
  if i<2:
   d=[0,0,2]+(n[3:6] if i==0 else [0]*3)+(n[6:9]if i==1 else [0]*3)+[0]*3
   yield i,0,tuple(d+[W[0]if i==0 else 0,W[1]if i==1 else 0,0]);continue
  avail=[x-(i==j)for j,x in enumerate(n)];kset=range(min(5,W[pool.index(i)])+1)if i in pool else [0]
  for h in range(3):
   xp=2-pc[i]-h;xq=2-qc[i]-h
   if min(xp,xq)<0 or (i==2 and h):continue
   for dp in comp(xp,3):
    for dq in comp(xq,3):
     u=[pc[i],qc[i],h,*dp,*dq]
     if any(x>v for x,v in zip(u,avail)):continue
     far=14-sum(u);diff=-4*f[i]-(u[3]-u[4]+u[6]-u[7])
     for fp in range(max(0,diff),min((far+diff)//2,avail[9])+1):
      fm=fp-diff;fz=far-fp-fm
      if fm>avail[10]or fz>avail[11]:continue
      d=u+[fp,fm,fz]
      if f[i] in (-1,1) and sum(d[j]for j in range(12)if f[j]==f[i]):continue
      ls=sum(x*y for x,y in zip(d,L));posN=d[5]+d[8];negN=d[11]
      for k in kset:
       if i==5 and k and d[3]+d[4] or i==8 and k and d[6]+d[7]:continue
       hhalf= -4*(L[i]+2*sig[i]*k)-60-ls
       if hhalf%2:continue
       hd=hhalf//2; c0=hd+4*sig[i]*k
       if c0%5:continue
       c=c0//5
       rr=[]
       for z,j in enumerate(pool):
        nx=n[j]-(j==i);g=W[z]-(k if j==i else 0);D=d[j];r=caps(nx,D,g)
        lo=r.start;hi=r.stop-1
        if z<2 and i in (j-2,j-1):hi=0
        if z<2 and i==j:hi=min(hi,(5-k)*D)
        if hi<lo:break
        rr.append(range(lo,hi+1))
       if len(rr)<3:continue
       ya=c-4*sig[i];yb=c
       lower=k*max(0,-ya)+(5-k)*max(0,-yb);upper=k*min(negN,posN-ya)+(5-k)*min(negN,posN-yb)
       if lower>upper:continue
       for hp in rr[0]:
        for hq in rr[1]:
         hf=hp+hq-hd
         if hf<lower or hf>upper or hf not in rr[2]:continue
         # capacity of the entire 14-neighbor set: each state pair intersects in exactly one and cannot be represented twice here.
         k2lo=0
         for j,v in zip(pool,[hp,hq,hf]):
          t=d[j]
          if t:
           av,rem=divmod(v,t);k2lo+=(t-rem)*comb(av,2)+rem*comb(av+1,2)
         if k2lo+comb(k,2)>10:continue
         yield i,k,tuple(d+[hp,hq,hf])
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def values(i,k,h):
 p=[int(j==i)for j in range(12)]+[k if i==j else 0 for j in pool]
 v=p+[k*(k-1)//2]
 for j in range(15):
  for l in range(j+1,15):v.append(p[j]*h[l]-p[l]*h[j])
  for l in range(j,15):v.append(h[j]*h[l]+p[j]*h[l]-12*p[j]*p[l])
 return v
def rhs(a,b):
 n,W=shape(a,b);N=n+W;y=N+[10]
 for j in range(15):
  y.extend([0]*(14-j))
  for l in range(j,15):y.append(2*N[j]*N[l])
 return y
from pathlib import Path
import json
from fractions import Fraction as F
from math import ceil
def price(t,de,B,cap=7,priced=0):
 c=max(t-10+F(3,2)*max(0,t-14-F(2*(24-t),2)),t-11+max(0,t-14-F(2*(25-t),cap)))
 j,k={20:(95,-1462),21:(167,-2359)}[t]
 return c,ceil((ceil(F(j*B+4158*k,3))-(t-14)*1612*de-priced)/c)
if __name__=='__main__':
 rays=json.loads(Path(__file__).with_name('rays.json').read_text());total=0
 for a,b in combinations_with_replacement(range(5),2):
  w=rays[f'{a},{b}'];minval=None;cnt=0
  for i,k,h in profile(a,b):
   v=dot(w,values(i,k,h));minval=v if minval is None else min(minval,v);cnt+=1
  target=dot(w,rhs(a,b));assert minval>=0 and target<0;total+=cnt;print(a,b,cnt,minval,target)
 assert [price(t,149,99381)[0]for t in (20,21)]==[F(95,7),F(17)]
 print('total exact weighted profiles',total)
 print('B=99381..4, t=21:',[price(21,de,B)[1]for B,de in [(99381,149),(99382,150),(99383,152),(99384,153)]])
 print('separate delta100',*[price(t,100,99381)[1]for t in (20,21)],'C335=3 priced residual:',price(20,100,99381,priced=6912)[1])
