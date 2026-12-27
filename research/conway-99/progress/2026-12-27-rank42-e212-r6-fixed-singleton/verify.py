from pathlib import Path
from functools import cache
from itertools import product
from collections import Counter
import sys,json,base64,zlib
import numpy as np
def getpr(n):
 return json.loads(zlib.decompress(base64.b64decode((Path(__file__).parent/(n+'.b64')).read_text())))
def check(A,b,ne,pr):
 A=np.asarray(A,dtype=np.int64);b=np.asarray(b,dtype=np.int64);y=np.zeros(len(b),dtype=np.int64)
 for i,v in pr:
  assert type(i)is int and type(v)is int and v and 0<=i<len(y) and not y[i];y[i]=v
 assert min(y[ne:],default=0)>=0 and len(y)*max(map(abs,map(int,y)))*max(int(abs(A).max()),int(abs(b).max()))<2**62
 assert max(y@A)<=0 and y@b>0
 return len(A[0]),int(y@b)
D={'__name__':'layer'};exec((Path(sys.argv[2])/'verify.py').read_text().rsplit("\nif __name__=='__main__':",1)[0],D)
Y37=[(1, 112, 8, 1522, 1552), (1, 113, 8, 1530, 1568), (1, 112, 9, 1536, 1552), (1, 113, 9, 1542, 1568), (1, 114, 9, 1550, 1584), (1, 113, 10, 1556, 1568), (1, 114, 10, 1564, 1584), (1, 115, 10, 1574, 1600), (1, 114, 11, 1578, 1584), (1, 115, 11, 1588, 1600), (1, 116, 11, 1598, 1616), (1, 116, 12, 1610, 1616), (1, 117, 12, 1620, 1632), (1, 118, 13, 1642, 1648)]
def one():
 pr=getpr('root37');met=[];seen=set()
 def cb(k,M,b,ne):
  if k not in pr:return None
  assert k not in seen;seen.add(k);met.append(check(M,b,ne,pr[k]));return True
 out,g=D['fullrun'](37,6,0,cb)
 assert len(seen)==68 and set(out)==seen==set(pr) and g==Y37
 print('PASS signed 37: 82 spectra / 68 strict / 14 positive; columns and minimum integer margin',sum(x[0] for x in met),min(x[1]for x in met))
base=(Path(sys.argv[1])/'verify.py').read_text().split("if __name__=='__main__':")[0]
ref={}
exec(base.replace('for e in range(n*(27+n)//18+1):','for e in erange:').replace('max(0,54-n+k)','(max(0,54-n+k)+offset)'),ref)
yr=D['ref']
@cache
def ls(n,k,e,T,aff):
 d=yr if aff else ref;d['offset']=int(aff);d['J']=0;d['erange']=[e]
 return [(m,c,r-3*T)for _,m,c,r in d['both'](n,k,T,32)if d['walkcut'](n,k,e,T,m,c)]

def f1(e,T,a,ez,tz,hc,XM,YM):
 nu=6;TH=T-nu;dy=tz-T;cols=[]
 for r in range(6):
  p=r==0;U=r in(1,2);cc=r==4;O=r>=4;X=not O;ad=U or cc;H=r in(1,2,3)
  for s in ((-1 if cc else 0,)if O else(a,)if p else(-1,0)if ad and a==1 else (-1,0,1)):
   for k in ([13]if p else range(int(r==1),15)):
    h=k+int(ad);q=h-(7 if X else 4);dp=3*p-int(ad)
    l=max(0,k-7+int(r==2))if H else 0
    if h>14 or l>TH or cc and h!=hc:continue
    for B in range(7):
     N=B+4*s+2
     if N<0 or B+N>14 or s==1 and B or s==-1 and N>1 or s==0 and B>2:continue
     if not p and not 0<=B-int(ad and a==1)<=k:continue
     for dc in ((1,)if p or r==2 else(0,)if r in(1,4)else (0,1)):
      u=13 if p else 2-int(ad)-dc
      if dc>14-h or dc>N or N+B-dc>h or u<0 or u>k:continue
      y=h+dc;AA=X and dc
      # d_A common neighbors of c and vertex x lying in X, with A=N_X(c).
      rds=(hc,)if cc else(1,)if p or r==2 else range(2-int(dc)+1)
      for da in rds:
       if da>h:continue
       if U and da<1:continue
       # p in A; at p it sees just its U mate, and vice versa in N(c).
       cols.append((r,s,k,h,q,dp,l,B,N,dc,u,y,da))
 if not cols:return None
 cs=np.asarray(cols,np.int32);r,s,k,h,q,dp,l,B,N,c,u,y,da=cs.T
 X=(r<4).astype(np.int32);P=(s==1).astype(np.int32);Q=(s==-1).astype(np.int32);C=(r==4).astype(np.int32);U=((r==1)|(r==2)).astype(np.int32);p=(r==0).astype(np.int32);ad=U+C;Y=X+C;flagA=X*c
 E=[];b=[];L=[];v=[]
 def eq(x,z):E.append(x);b.append(z)
 def le(x,z):L.append(x);v.append(z)
 for i,n0 in enumerate([1,12,1,22,1,62]):eq(r==i,n0)
 flags=[X,P,Q,C,U,p,Y,flagA];ds=[h,B,N,c,u,ad,y,da];sizes=[36,6,17,1,13,1,37,hc]
 for i,(z,d,n)in enumerate(zip(flags,ds,sizes)):
  eq(z,n);eq(d,14*n)
  for ff,dd,mm in zip(flags[:i+1],ds[:i+1],sizes[:i+1]):
   eq(z*dd-ff*d,0);eq(d*dd+z*dd-12*z*ff,2*n*mm)
 eq(X*h,2*e);eq(Y*y,2*ez);eq(q,0);eq(q*q,14*(126-e));eq(q*s,42);eq(q*dp,42);eq(Q*N,2);eq(s*ad,-4*a-2);eq(flagA*da,2*dy)
 le(l,3*TH);le(l*P,TH);le(l*Q,min(2*TH,1+TH))
 th=Y*(1-p)*np.maximum(0,y-ad-7);le(th,3*(tz-7));le(th*P,tz-7);le(th*Q,1+tz-7)
 xmass=X*h*h;ymass=Y*y*y;kp=X*(1-c)*(da==2)
 for w,rg in [(xmass,XM),(ymass,YM)]:
  le(w,rg[1]);le(-w,-rg[0])
 return np.asarray(E,np.int32),np.asarray(b,np.int32),np.asarray(L,np.int32),np.asarray(v,np.int32),cs

def centered():
 import itertools
 slots=[]
 for a,ey,ty,lo,hi in Y37:
  yset=[x for x in ls(37,6,ey,ty,True)if lo<=x[0]<=hi]
  for hc in range(3,15):
   e=ey-hc
   if 14*(126-e)+50+14*a-168<22:continue
   for dy in range(max(1,hc-7),hc//2+1):
    T=ty-dy
    if T<6:continue
    xs=[(m,c,r)for m,c,r in ls(36,6,e,T,False)if r>=46+2*hc]
    if not xs:continue
    pats=[];na=hc*(hc-1)//2-dy
    for m,c,r in xs:
     for mm,cc,rr in yset:
      pcount=cc-c;mass=(mm-m-hc*hc-hc)//2
      if (mm-m-hc*hc-hc)%2 or not hc-2<=pcount<=na or r<48+hc+pcount or not 13+max(hc-2,0)<=mass<=13+14*(hc-1):continue
      pats.append((m,mm,r,rr,pcount,mass))
    if pats:slots.append(((e,T,ey,ty,hc),pats))
 return slots

def projtest(key,pats):
 from itertools import product
 e,T,ey,ty,hc=key
 F=np.array(pats,dtype=np.int32).T
 S=f1(e,T,1,ey,ty,hc,(min(F[0]),max(F[0])),(min(F[1]),max(F[1])))
 if S is None:return None
 M,b,L,z,cs=S;r,s,k,h,q,dp,l,B,N,c,u,y,da=cs.T;X=(r<4).astype(np.int32);C=(r==4).astype(np.int32);p=(r==0).astype(np.int32);Y=X+C;U=((r==1)|(r==2)).astype(np.int32);R=(r==3).astype(np.int32);ad=U+C;fa=X*c;kp=X*(1-c)*(da==2)
 # Compare the same actual spectra. For range prices the last two source bounds are upper tests on R_X and R_Y.
 MM=np.array([X*h*h,Y*y*y,kp,fa*h]);FV=F[[0,1,4,5]]
 L=list(L);z=list(z)
 for co in product((-1,0,1),repeat=4):
  if not any(co):continue
  cf=np.array(co);L.append(cf@MM);z.append(max(cf@FV))
 tx=np.maximum(0,h*(h+1)//2-35-h//2);tya=np.maximum(0,y*(y+1)//2-36-y//2)
 for pay,constant,vals in [(X*(1-p)*tx,48+hc,F[2]),(X*(1-p)*np.maximum(0,h*(h+1)//2-35),48+hc-3*T+6,F[2]),(Y*(1-p)*tya,62,F[3]),(Y*(1-p)*np.maximum(0,y*(y+1)//2-36),62-3*ty+7,F[3])]:
  for co in ((0,0,0,0),(1,0,0,0),(-1,0,0,0),(0,1,0,0),(0,-1,0,0),(0,0,1,0),(0,0,-1,0)):
   cf=np.array(co);L.append(pay+cf@MM);z.append(max(vals+cf@FV)-constant)
 return np.vstack([M,-np.asarray(L)]),np.r_[b,-np.asarray(z)],len(b)


def two():
 pr=getpr('joint37');ok=[];seen=set();met=[];allc=centered();assert len(allc)==108 and sum(len(pp)for key,pp in allc)==125135
 for key,pp in allc:
  ky=','.join(map(str,key))
  if ky not in pr:ok.append(key);continue
  A,b,ne=projtest(key,pp);met.append(check(A,b,ne,pr[ky]));assert ky not in seen;seen.add(ky)
 assert set(pr)==seen and len(pr)==61 and len(ok)==47 and max(x[4] for x in ok)==6
 print('PASS fixed singleton: 125135 true-compatible necessary moment pairs / 108 cells / 61 strict / 47 residual; max h=6; columns/min margin',sum(x[0]for x in met),min(x[1]for x in met))
 print('Residual (e_X,T_X,e_Y,T_Y,h):',ok)
if __name__=='__main__':one();two()
