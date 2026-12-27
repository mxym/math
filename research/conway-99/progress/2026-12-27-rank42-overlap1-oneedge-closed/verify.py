from pathlib import Path
import numpy as np,json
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
 return np.asarray(A,dtype=np.int32),np.asarray(b,dtype=np.int32),np.asarray(D,dtype=np.int32),np.asarray(t,dtype=np.int32),cols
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
 Z=json.loads((Path(__file__).parent/'prices.json').read_text());assert set(Z)=={'118','119'}
 met=[0,2**62];counts=[]
 for e,T,Mlo,Mhi in [(118,6,1632,1632),(119,7,1632,1650)]:
  A,b,D,t,roles=joint(e,T,1,1,142,15,(Mlo,Mhi),(2116,2120),1)
  roles=np.asarray(roles);keep=(roles[:,2]!=0)|(roles[:,8]<=2)
  counts.append(int(np.sum(keep)));claim(np.vstack((A[:,keep],-D[:,keep])),np.r_[b,-t],len(b),Z[str(e)])
 print('PASS: both residual mixed-shore delta-one spectra strictly excluded. Columns per cell, total & minimum margin:',counts,met)
