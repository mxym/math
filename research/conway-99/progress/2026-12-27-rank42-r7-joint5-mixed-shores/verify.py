from pathlib import Path
import sys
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
   z=max(3*ell*ell-7*ell-6,F(s,n-k-J))if ell>=3 else F(s,n-k-J)
   rhs=4900*k+z*z+(s-z)**2/(n-k-J-1)
   if 27*M-10*e+36*n>=rhs:good.append((e,M,(27*M-10*e+36*n-rhs)//306))
 return good


from math import isqrt
from functools import cache
from pathlib import Path
Sraw=(Path(sys.argv[1])/'verify.py').read_text().split("if __name__=='__main__':")[0]
Sraw=Sraw.replace('for e in range(n*(27+n)//18+1):','for e in erange:')
Sraw=Sraw.replace('allowed(n,k,0,e,','allowed(n,k,J,e,').replace('comp4(n,k,0,e,','comp4(n,k,J,e,').replace('max(0,44-n)','max(0,45-n+J)')
ref={};exec(Sraw.replace('max(0,54-n+k)','(max(0,54-n+k)+offset)'),ref)
@cache
def bound(n,k,off,e,T):
 ref['offset']=off;ref['erange']=[e];vals=[]
 for _,M,c,z in ref['both'](n,k,T,32):
  if ref['walkcut'](n,k,e,T,M,c):vals.append(M)
 return None if not vals else (min(vals),max(vals))
from math import gcd,lcm
from collections import Counter
def sysN(n,e,T,a,lo,hi):
 d=7;m=n-36;Q=2*n*n-67*n+1584-14*e;TH=T-7
 cs=[]
 for r in range(4):
  # 0=p;1=U;2=R;3=O. k is d_H, h=d_X. P⊂X.
  for s in (-1,0,1):
   if (r==0 and s!=a) or (r==3 and s) or (r==1 and s==1 and a==1):continue
   for k in ((14,) if r==0 else range(1 if r==1 else 2,15)):
    h=k+int(r==1);q=h-(7 if r<3 else 4);pval=(3,-1,0,0)[r];l=max(0,k-7) if r in (1,2)else 0
    if h>14 or l>TH:continue
    for B in range(7):
     N=B+4*s+2
     if N<0 or B+N>14 or (s==1 and B!=0)or(s==-1 and N>1):continue
     if B+N>h:continue
     if r==1 and (B<int(a==1)or N<int(a==-1)):continue
     cs.append((r,s,k,h,q,pval,l,B,N))
 M=[];rhs=[]
 def add(f,b):M.append([f(*x)for x in cs]);rhs.append(b)
 for i,z in enumerate((1,14,n-15,99-n)):add(lambda r,*_:int(r==i),z)
 add(lambda r,s,*_:int(s==1),6);add(lambda r,s,*_:int(s==-1),17)
 add(lambda r,s,k,h,q,j,l,B,N:(r==1)*s,-4*a-2)
 add(lambda r,s,k,h,q,j,l,B,N:(r==1)*(B+int(s==1)),12*int(a==1)+12)
 add(lambda r,s,k,h,q,j,l,B,N:(r==0)*B-(r==1 and s==1),0)
 add(lambda r,s,k,h,q,j,l,B,N:(r in(1,2))*k,2*(e-14))
 add(lambda r,s,k,h,q,j,l,B,N:q,11*m);add(lambda r,s,k,h,q,j,l,B,N:q*q,Q)
 add(lambda r,s,k,h,q,j,l,B,N:q*s,49-2*m);add(lambda r,s,k,h,q,j,l,B,N:q*j,49-2*m)
 add(lambda r,s,k,h,q,j,l,B,N:B,84);add(lambda r,s,k,h,q,j,l,B,N:B*(B-1),60)
 add(lambda r,s,k,h,q,j,l,B,N:h*B+(s==1)*h,72+12*n)
 add(lambda r,s,k,h,q,j,l,B,N:h*N+(s==-1)*h,204+34*n)
 add(lambda r,s,k,h,q,j,l,B,N:(s==-1)*N,2)
 add(lambda r,s,k,h,q,j,l,B,N:(r<3)*B-(s==1)*h,0)
 add(lambda r,s,k,h,q,j,l,B,N:(r<3)*N-(s==-1)*h,0)
 ne=len(M)
 add(lambda r,s,k,h,q,j,l,B,N:-l,-3*TH)
 add(lambda r,s,k,h,q,j,l,B,N:-l*(s==1),-TH)
 add(lambda r,s,k,h,q,j,l,B,N:-l*(s==-1),-(TH+1))
 add(lambda r,s,k,h,q,j,l,B,N:(r<3)*h*h,lo);add(lambda r,s,k,h,q,j,l,B,N:-(r<3)*h*h,-hi)
 return M,rhs,ne
def edgeCap(n,a):
 m=n-36;qs=49-2*m;cend=2*n*n-67*n+1584
 def ok(e):
  Q=cend-14*e
  for B in range(-4,5):
   for C in range(-4,5):
    for shift in range(-2,3):
     c=-m+B+C;g=Q+23*(B*B+C*C)+2*(7*a+2)*B*C+2*(B+C)*qs-22*c*shift+99*shift*shift
     c-=9*shift;gp=7+B*a+3*C+shift
     if g<abs(11*c+gp)+gp*gp:return False
  return True
 return max(e for e in range(n*(n+27)//18+1)if ok(e))

def ysweep(solver):
 global J
 n,k,J=41,8,1;ref['J']=1;ref['offset']=1;caps={}
 for e,M,T in admissible(n,k):caps[e]=max(caps.get(e,-1),T)
 mx={a:edgeCap(n,a)for a in [0,1]};assert mx=={0:142,1:144}
 stats=Counter();prices={};allow=[];listed=[]
 for T in range(7,max(caps.values())+1):
  ref['erange']=[e for e in caps if T<=caps[e] and e<=144]
  by={}
  for e,M,c,r in ref['both'](41,8,T,32):
   if ref['walkcut'](41,8,e,T,M,c):by.setdefault(e,[]).append(M)
  for e,Ms in sorted(by.items()):
   for a,cap in mx.items():
    if e>cap:continue
    stats['all']+=1
    if 2*e-94>182+3*(T-7):stats['remote']+=1;continue
    M,b,ne=sysN(41,e,T,a,min(Ms),max(Ms));key=f'{a},{e},{T}';s=solver(key,M,b,ne)
    if s:prices[key]=s;stats['price']+=1
    else:allow.append((a,e,T,min(Ms),max(Ms)))
 print('YSWEEP',stats,allow,flush=True)
 return prices,allow
from collections import Counter
def joint(e,T,de,a,ey,ty,JX,JY,ab,overlap=1):
 assert overlap==1 and 0<=ab<=de<=1
 nu=4+de;TH=T-nu;cols=[]
 for r in range(8):
  # p, H/U matched in U, H/U matched in C, remote H, paired-C, unpaired-C, private F, other O
  p=r==0;U=r in(1,2);C=r in(4,5);O=r>=4;X=not O;ad=U or C;H=r in(1,2,3)
  for F in ((0,1)if C else (int(r==6),)):
   both=C and F; S=C or F;tag= (r if r<4 else 7 if not S else (4 if both else 5 if C else 6))
   if both and int(r==4)!=ab:continue
   for s in ((-1 if F else 0,)if O else (a,)if p else (-1,0)if ad and a==1 else (-1,0,1)):
    for k in ([11]if p else range(int(r in(1,5)),15)):
     h=k+int(ad);q=h-(7 if X else 4);dp=3*p-int(ad)
     l=max(0,k-7+int(r==2))if H else 0
     if h>14 or l>TH or S and h<3:continue
     for B in range(7):
      N=B+4*s+2
      if N<0 or B+N>14 or s==1 and B or s==-1 and N>1:continue
      if not p and (B-int(ad and a==1)<0 or B-int(ad and a==1)>k):continue
      for c in ((3,)if p else (0,)if r in(1,5)else (1,)if r in(2,4)else range(3)):
       u=11 if p else 2-int(ad)-c
       if u<0 or u>k:continue
       for f in ((1,)if p else range(0,min(3,14-h,N)+1)):
        if c>14-h or f>14-h or N+B-f>h or O and f>(1 if F else 2):continue
        if de and s==-1 and N!= (f if F else 0):continue
        if both and (f!=ab or h==3 and a==1 and B==3 and not ab or h==3 and a==0 and ab):continue
        for d0 in ((1,)if p else(0,)if both else(0,1)):
         if d0>min(c,f) or max(c,f)-d0>2 or c+f-d0>5-S:continue
         if C!=F and(c if C else f)!=d0+de-ab:continue
         if C!=F and d0 and not ab:continue
         y=h+c+f-d0
         if (X or S)and(y>14 or s==-1 and y==14):continue
         cols.append((r,int(F),s,k,h,q,dp,l,B,N,c,u,f,d0,y))
 if not cols:return None
 import numpy as np
 r,F,s,k,h,q,dp,l,B,N,c,u,f,j,y=np.asarray(cols,dtype=np.int32).T
 X=(r<4).astype(np.int32);C=((r==4)|(r==5)).astype(np.int32);S=np.maximum(C,F);o=C*F;p=(r==0).astype(np.int32);U=((r==1)|(r==2)).astype(np.int32);ad=U+C
 Y=X+S;P=(s==1).astype(np.int32);Q=(s==-1).astype(np.int32)
 A=[];b=[];D=[];t=[]
 def eq(z,v):A.append(z);b.append(v)
 def le(z,v):D.append(z);t.append(v)
 for role,sz in enumerate((1,2*nu,3-2*de,24,2*de,3-2*de,2,58)):
  eq(r==role,sz)
 # The other 58 ordinary vertices outside C union F; O size 63, 63-5=58.
 flags=(X,P,Q,C,U,p,F,o,Y);ds=(h,B,N,c,u,ad,f,j,y);sizes=(36,6,17,3,11,1,3,1,41)
 for i,(z,g,m)in enumerate(zip(flags,ds,sizes)):
  eq(z,m);eq(g,14*m)
  for zz,gg,mm in zip(flags[:i+1],ds[:i+1],sizes[:i+1]):
   eq(z*gg-zz*g,0);eq(g*gg+z*gg-12*z*zz,2*m*mm)
 eq((r>=1)*(r<=3)*k,2*(e-11));eq(q,0);eq(q*q,14*(126-e));eq(q*s,28);eq(q*dp,28)
 eq(Q*N,2);eq(s*ad,-4*a-2);eq(Y*y,2*ey)
 le(l,3*TH);le(l*P,TH);le(l*Q,min(TH+1,2*TH))
 for z0,br in ((X*h*h,JX),(Y*y*y,JY)):
  le(z0,br[1]);le(-z0,-br[0])
 tt=Y*(1-p)*np.maximum(0,y-ad-7);le(tt,3*(ty-7));le(tt*P,ty-7);le(tt*Q,1+ty-7)
 # Fixed common point: f interchanges C,F incidence, preserving h,j.
 sr={}
 for i in range(len(cols)):
  if X[i]:continue
  w=(C[i],F[i],c[i],f[i]);sw=(F[i],C[i],f[i],c[i])
  if w==sw:continue
  ky=(h[i],j[i],min(w,sw))
  a0=sr.setdefault(ky,np.zeros(len(cols),dtype=np.int32));a0[i]=1 if w<sw else -1
 for ky in sorted(sr):eq(sr[ky],0)
 return np.asarray(A,dtype=np.int32),np.asarray(b,dtype=np.int32),np.asarray(D,dtype=np.int32),np.asarray(t,dtype=np.int32)
SC=[(1,137,11,2018,2020),(1,138,11,2022,2040),(1,139,11,2032,2060),(1,138,12,2038,2040),(1,139,12,2046,2060),(1,140,12,2056,2080),(0,139,13,2060,2060),(1,139,13,2060,2060),(1,140,13,2070,2080),(1,141,13,2078,2100),(1,141,14,2092,2100),(1,142,15,2116,2120)]
def crossGrid(SC,sol,mode=1):
 good=[];out=[]
 for a in (0,1):
  for de in (0,1):
   if mode==1 and a!=0 and not de:continue
   for T in range(4+de,16):
    for e in range(107+T,127):
     if 14*(126-e)+50+14*a-112<22:continue
     br=bound(36,7,0,e,T)
     if not br:continue
     batch=[]
     for a0,ey,ty,ly,hy in SC:
      if a!=a0:continue
      for ab in range(de+1):
       ky=f'{a},{de},{T},{e},{ey},{ty},{ab}';S=joint(e,T,de,a,ey,ty,br,(ly,hy),ab)
       y=sol(ky,S)
       if y:good.append(ky)
       else:out.append(ky);batch.append((ey,ty,ab))
     print('grid',a,de,e,T,len(batch),batch,flush=True)
 print('final',len(good),len(out),out[:5],flush=True)
 return good,out
import numpy as np,json,base64,zlib
def read(name):return json.loads(zlib.decompress(base64.b64decode((Path(__file__).parent/name).read_text())))
def claim(A,b,ne,rows):
 M=np.asarray(A,dtype=np.int64);b=np.asarray(b,dtype=np.int64);p=np.zeros(len(b),dtype=np.int64)
 for i,v in rows:
  assert type(i) is type(v) is int and 0<=i<len(b) and not p[i] and v and abs(v)<2**47
  p[i]=v
 assert int(np.max(np.abs(p)))*max(int(abs(M).max()),int(abs(b).max()))*len(b)<2**62
 rhs=int(p@b);assert min(p[ne:],default=0)>=0 and max(p@M)<=0<rhs
 met[0]+=M.shape[1];met[1]=min(met[1],rhs)
 return True
if __name__=='__main__':
 met=[0,2**62];Y=read('Y.b64');seen=set()
 def yc(key,M,b,ne):
  if key not in Y:return False
  assert key not in seen;seen.add(key);return claim(M,b,ne,Y[key])
 yp,allow=ysweep(yc);assert len(Y)==len(seen)==87
 # SC widens lower M=2024 to 2022 only in the (1,138,11) cell; doing so is safe.
 assert len(allow)==len(SC)==12 and all(any(R[:3]==q[:3]and R[3]<=q[3]<=q[4]<=R[4]for R in SC)for q in allow)
 raw=(Path(sys.argv[1])/'verify.py').read_text().split("if __name__=='__main__':")[0]
 raw=raw.replace('for e in range(n*(27+n)//18+1):','for e in erange:').replace('max(0,54-n+k)','(max(0,54-n+k)+offset)')
 ref={};exec(raw,ref);bound.cache_clear()
 prices={}
 for j in range(8):
  D=read(f'group{j}.b64');assert not set(prices)&set(D);prices.update(D)
 hit=set()
 def pc(key,S):
  if key not in prices:return False
  assert key not in hit;hit.add(key)
  if S is None:assert prices[key]==0;return True
  M,b,L,u=S;return claim(np.vstack((M,-L)),np.r_[b,-u],len(b),prices[key])
 good,pending=crossGrid(SC,pc,1)
 assert set(good)==hit==set(prices) and len(good)==337 and pending==['1,1,6,118,142,15,1','1,1,7,119,142,15,1']
 print('PASS: mixed one intersection; no zero p, and delta=1 only two spectral tuples. Checked columns / smallest strict RHS:',met)
