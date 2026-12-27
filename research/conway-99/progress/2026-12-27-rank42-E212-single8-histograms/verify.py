
from itertools import product,combinations
from functools import cache
from collections import Counter
from math import comb
def floor(c,n):
 d=(c+4)//9;a=abs(c-9*d);N=n-22*c*d+99*d*d
 return N>=0 and (N==0 if a==0 and N==0 else N>=[22,23,28,33,46][a]) and N%2==a%2 and (a,N) not in {(0,14),(0,16),(0,18),(0,20),(0,24),(1,21),(1,25),(1,27),(2,22),(2,24),(2,26),(3,35),(3,37),(4,44)}
@cache
def boundspan(bounds,lo,hi):
 if not bounds:return ((),) if lo<=0<=hi else ()
 a,b=bounds[0]
 return tuple((j,)+f for j in range(a,min(b,hi)+1)for f in boundspan(bounds[1:],max(0,lo-j),hi-j))
@cache
def distributions(n,vals):
 def gen(i,n,s,tup):
  if i+1==len(vals):
   if s+n*vals[i]==0:yield tup+(n,)
   return
  for j in range(n+1):yield from gen(i+1,n-j,s+j*vals[i],tup+(j,))
 return tuple(gen(0,n,0,()))
U0=(-1,0,1,2,3);R0=(-2,-1,0,1,2)
@cache
def eallow(W,g,h):
 ans=3
 for a in (1,2):
  for k,l in product((-2,-1,1,2),repeat=2):
   N=a*a*W+23*(k*k+l*l)-14*a*(k*g+l*h)+4*k*l
   if ans&1 and not floor(-k-l,N):ans^=1
   if ans&2 and not floor(-k-l,N-14*k*l):ans^=2
 return ans
def configurations(t):
 d=14-t;cnt=35-d
 for u,r in product(distributions(d,U0),distributions(cnt,R0)):
  if u[-1]+r[-1]>1:continue
  cats=[('P',0,1)]+([('C',0,t)]if t else [])+[('U',i,j)for i,j in zip(U0,u)if j]+[('R',i,j)for i,j in zip(R0,r)if j]+[('O',0,63-t)]
  W=sum(g*g*n for _,g,n in cats)
  if not floor(0,W):continue
  if any(not floor(-k,a*a*W+23*k*k-14*k*a*g)for _,g,n in cats for a in (1,2)for k in (-2,-1,1,2)):continue
  if any(not eallow(W,g,h)for i,(_,g,n)in enumerate(cats)for j,(_,h,nj)in enumerate(cats[:i+1])if i!=j or n>1):continue
  yield t,u,r,W,tuple(cats)
def progr(rec,only=False):
 t,u,r,W,cats=rec;d=14-t;k=len(cats);typ=[c[0]for c in cats];val=[c[1]for c in cats];size=[c[2]for c in cats]
 U=[i for i,s in enumerate(typ)if s=='U'];R=[i for i,s in enumerate(typ)if s=='R'];c=typ.index('C')if t else None;o=k-1;Q=[]
 for a,(s,g,n)in enumerate(cats):
  lim=[size[i]-(i==a)for i in range(k)]
  al=[3 if i==a and lim[i]==0 else eallow(W,g,val[i]) for i in range(k)]
  b=[(lim[i]if not j&1 else 0,lim[i] if j&2 else 0)for i,j in enumerate(al)]
  if s=='P':
   row=[0]*k
   if t:row[c]=t
   for i in U:row[i]=size[i]
   if not all(x<=j<=y for (x,y),j in zip(b,row)):return None
   Q.append((a,tuple(row)));continue
  da=int(s in ('U','C'));nei=2-da;start=len(Q)
  if not b[0][0]<=da<=b[0][1]:return None
  for dc in range((min(nei,b[c][1]) if t else 0)+1):
   if t and not b[c][0]<=dc<=b[c][1]:continue
   if s in ('U','R') and g-(s=='U')==-2 and dc:continue
   if t==8 and s=='U' and dc!=1:continue
   du=nei-dc
   for uu in boundspan(tuple(b[i]for i in U),du,du):
    want=-4*g-sum(h*val[i]for h,i in zip(uu,U))
    for rr in boundspan(tuple(b[i]for i in R),0,14-da-nei):
     if sum(h*val[i]for h,i in zip(rr,R))!=want:continue
     oo=14-da-nei-sum(rr)
     if not b[o][0]<=oo<=b[o][1]:continue
     row=[0]*k;row[0]=da;row[o]=oo
     if t:row[c]=dc
     for i,h in zip(U+R,uu+rr):row[i]=h
     Q.append((a,tuple(row)))
     if only:break
    if only and len(Q)>start:break
   if only and len(Q)>start:break
  if len(Q)==start:return None
 return Q

def profiles(rec):
 t,u,r,W,cats=rec;Q=progr(rec);k=len(cats);size=[q[-1]for q in cats]
 if not Q:return None
 import numpy as np
 groups=[np.array([p for j,p in Q if j==a],dtype=np.int64) for a in range(k)]
 data=[set() for c in cats]
 # When a single station translate has norm 23, it is either a station or the unique s.
 for a,(_,x,nn) in enumerate(cats):
  ks=[b for b in [-1,1]if W+23*b*b-14*b*x==23]
  if not ks:continue
  keep=[]
  for p in groups[a]:
   ok=True
   for b in ks:
    h=Counter()
    h[-b*(x-3*b)]+=1
    for j,(_,y,n)in enumerate(cats):
     h[-b*y]+=n-(j==a)-int(p[j]);h[-b*(y+b)]+=int(p[j])
    hs={z:n for z,n in h.items()if n}
    if hs not in ({3:1,-1:14,0:84},{1:6,-1:17,0:76}):ok=False;break
   if ok:keep.append(p)
  if not keep:return None
  groups[a]=np.array(keep,dtype=np.int64)
 sizes=np.array(size,dtype=np.int64);eye=np.eye(k,dtype=np.int64)
 for it in range(30):
  if any(len(p)==0 for p in groups):return None
  old=list(map(len,groups));mn=np.array([x.min(0)for x in groups]);mx=np.array([x.max(0)for x in groups]);new=[]
  for a,p in enumerate(groups):
   ok=np.all((p>=sizes*mn[:,a]-(sizes[a]-1)*mx[a])&(p<=sizes*mx[:,a]-(sizes[a]-1)*mn[a]),axis=1)
   mni=[];mxi=[]
   for z in groups:
    h=z[z[:,a]>0];mni.append(h.min(0)if len(h)else [0]*k);mxi.append(h.max(0)if len(h)else [0]*k)
   goal=12*eye[a]+2*sizes-p
   ok&=np.all((p@np.array(mni)<=goal)&(goal<=p@np.array(mxi)),axis=1)
   new.append(p[ok])
  groups=new
  if list(map(len,groups))==old:break
 return groups if all(map(len,groups)) else None
import numpy as np
def single_matrix(rec,P,k,adm,fac):
 t,u,r,W,cats=rec;K=len(cats);J=K-1;ty=[x[0]for x in cats];size=np.array([x[-1]for x in cats]);I=range(J);ns=len(size)
 a=np.concatenate([[j]*len(x)for j,x in enumerate(P)]);Q=np.concatenate(P);ct=(a[:,None]==np.arange(K)[None,:]).T
 L=list(ct)+list(Q[:,:J].T);rhs=list(size)+list(14*size[:J]);pairs=list(combinations(I,2))
 for i,j in pairs:L.append(ct[i]*Q[:,j]-ct[j]*Q[:,i]);rhs.append(0)
 for i in I:L.append(Q[:,i]*(Q[:,i]-1)+ct[i]*Q[:,i]);rhs.append(2*size[i]*(size[i]-1))
 for i,j in pairs:L.append(Q[:,i]*Q[:,j]+ct[i]*Q[:,j]);rhs.append(2*size[i]*size[j])
 m=len(rhs)
 U=[i for i,s in enumerate(ty)if s=='U'];R=[i for i,s in enumerate(ty)if s=='R'];S=[0]+U+R
 inc=np.isin(a,S);isU=np.isin(a,U);isR=np.isin(a,R)
 dc=Q[:,ty.index('C')] if t else np.zeros(len(a),dtype=np.int64)
 C=ct[ty.index('C')]if t else np.zeros(len(a),dtype=np.int64)
 db=Q[:,S].sum(1)*inc;dR=Q[:,R].sum(1);dU=Q[:,U].sum(1)
 zU=np.maximum(0,dR-6)*isU;zR=np.maximum(0,dU+dR-7)*isR;cz=dc*C
 L.extend([cz,-cz]);rhs.extend([2,-2*max(t-7,0)])
 for A,B,D in fac:
  H=max(A*2*e+B*M+D*T for e,M,T in adm)
  common=6*A*db+6*B*db*db+3*D*cz
  L.append(common+2*D*(zR+zU));rhs.append(6*H-6*D*(7-t))
  if D:L.append(common+3*D*zU);rhs.append(6*H-6*D*(7-t))
 F=np.array(L,dtype=np.int64);v=np.array(rhs,dtype=np.int64)
 return F,v,m

from fractions import Fraction as F
from math import isqrt,comb
# Necessary conditions only. Subset size n, number of required -4 modes k.
def admissible(n,k):
 L=3+F(n,9);good=[]
 for e in range(n*L//2+1):
  d=F(2*e,n);b=d.numerator//d.denominator
  mlo=(2*b+1)*2*e-n*b*(b+1)
  mhi=2*(min((2*L-7)*2*e+n*L*(7-L),(L-4)*2*e+4*L*n)//2)
  for M in range(mlo,mhi+1,2):
   # Rational lower bound to sqrt(M/n); every operation checks an inequality outward.
   ell=max(d,F(isqrt(10**6*M//n),1000));s=6*e-6*n-70*k
   z=max(3*ell*ell-7*ell-6,F(s,n-k))if ell>=3 else F(s,n-k)
   rhs=4900*k+z*z+(s-z)**2/(n-k-1)
   if 27*M-10*e+36*n>=rhs:good.append((e,M,(27*M-10*e+36*n-rhs)//306))
 return good




FAC={6:[(-7, 1, 0), (-5, -6, 104), (-4, -3, 48), (-3, -4, 66), (-3, -4, 68), (-3, -3, 50), (-3, -2, 34), (-2, -3, 47), (-2, -3, 50), (-2, -3, 52), (-2, -3, 54), (-2, -2, 35), (-2, -1, 16), (-2, -1, 22), (-2, -1, 23), (-2, 0, 5), (-1, -5, 88), (-1, -4, 68), (-1, -4, 74), (-1, -3, 50), (-1, -3, 52), (-1, -3, 54), (-1, -2, 32), (-1, -2, 33), (-1, -2, 34), (-1, -2, 35), (-1, -2, 36), (-1, -1, 16), (-1, -1, 17), (-1, -1, 19), (-1, -1, 20), (-1, 0, 2), (-1, 0, 3), (-1, 0, 4), (0, -1, 15), (0, -1, 16), (0, -1, 17), (0, -1, 18), (0, -1, 19), (0, -1, 20), (0, -1, 22), (0, 0, 1), (1, -3, 54), (1, -2, 32), (1, -2, 38), (1, -2, 40), (1, -1, 14), (1, -1, 16), (1, -1, 19), (1, -1, 20), (2, -2, 37), (2, -1, 14), (2, -1, 18), (3, -1, 14), (4, -1, 12), (4, -1, 14), (5, -1, 8), (9, -1, 0), (9, -1, 6), (10, -1, 2), (10, -1, 6), (11, -1, 0), (11, -1, 2), (13, -1, 0)],7:[(-7, 1, 0), (-5, -4, 76), (-4, -3, 54), (-4, -3, 60), (-3, -3, 58), (-3, -3, 62), (-3, -2, 38), (-3, -2, 40), (-3, -2, 44), (-3, -1, 25), (-2, -3, 60), (-2, -1, 22), (-2, -1, 24), (-1, -2, 38), (-1, -2, 40), (-1, -2, 41), (-1, -1, 18), (-1, -1, 19), (-1, -1, 20), (-1, -1, 22), (-1, -1, 23), (-1, 0, 2), (-1, 0, 3), (0, -1, 18), (0, -1, 20), (0, 0, 1), (1, -2, 40), (1, -1, 18), (6, -1, 4), (7, -1, 8), (8, -1, 10), (9, -1, 4), (13, -1, 0)]}

def run():
 import base64,json,zlib
 data=json.loads(zlib.decompress(base64.b64decode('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')))
 c=Counter();rem=[];cost=[];cols=0
 ii=[q for q in configurations(8)if q[1]==(0,6,0,0,0)]
 assert len(ii)==len(data)==77
 adm=admissible(36,6)
 for k,((n,y,_),rec)in enumerate(zip(data,ii)):
  assert k==n
  P=profiles(rec)
  if y is None:
   assert P is not None and k<12
   if rec[3]==28 and (rec[2][0] or rec[2][-1]):c['nonunit']+=1;continue
   rem.append((k,rec[3],rec[2]));continue
  if not y:
   assert P is None;c['empty']+=1;continue
  F,v,m=single_matrix(rec,P,6,adm,FAC[6]);z=np.array(y,dtype=np.int64)
  assert len(y)==len(v)and max(abs(int(vv))for vv in z)*len(z)*max(int(abs(F).max()),int(abs(v).max()))<2**62
  assert all(z[m:]<=0)and np.max(z@F)<=0 and z@v>0
  cost.append(int(z@v));cols+=F.shape[1];c['strict']+=1
 print(c, 'residual',rem, 'dual cols',cols,'min strict',min(cost))
 assert c==dict(empty=25,strict=40,nonunit=3)and [t[0]for t in rem]==[0,1,2,4,7,8,9,10,11]
 print('PASS m1 t=8 scalar supports: 9 on r7 and at most 8 on r6 (w nonzero); not full exclusion')
if __name__=='__main__':run()
