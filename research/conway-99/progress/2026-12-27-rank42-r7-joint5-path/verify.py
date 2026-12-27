from pathlib import Path
import sys
src=(Path(sys.argv[2])/'verify.py').read_text().split('def admissible')[0];exec(src)
ref=deps(Path(sys.argv[1]))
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
from itertools import product,combinations_with_replacement
def eboards(de,ab):
 # 0 is the fixed overlap; 1,2 are C-private; 3,4 are F-private.
 for d1,d2,x in product((0,1),repeat=3):
  if not ab and d2<d1:continue
  Ed=set()
  if ab:Ed|={(0,1),(0,3)}
  if de-ab:Ed|={(1,2),(3,4)}
  if d1:Ed.add((1,3))
  if d2:Ed.add((2,4))
  if x:Ed|={(1,4),(2,3)}
  X=[sum(1<<j for j in range(5)if tuple(sorted((i,j))) in Ed)for i in range(5)]
  if any((X[i]&X[j]).bit_count()+(i<3 and j<3)>2-((X[i]>>j)&1)for i,j in combinations_with_replacement(range(5),2)if i!=j):continue
  yield tuple(X)
def l5(S,board,hs,ey,e,de,ty,T,a):
 import numpy as np
 A,b,D,t,cs=S
 C,F=7,25;sa=(0,1,2,3,4);pop=int.bit_count;nom=sum(map(pop,board))//2
 if hs[0]+2*(hs[1]+hs[2])+nom+e!=ey:return None
 u=[hs[0],hs[1],hs[2],hs[1],hs[2]]
 forced=sum(1<<i for i in range(5)if (i<3 and u[i]==4 or i>=3 and u[i]==3))
 if pop(forced&C)>2:return None
 split=[];ids=[];miss=[];forb=[]
 for i in range(5):
  for j in range(i+1,5):
   x=pop(board[i]&board[j])+int(i<3 and j<3);cap=2-((board[i]>>j)&1);assert x<=cap
   if x==cap:forb.append((1<<i)|(1<<j))
 for ii,(r,ff,s,k,h,q,dp,l,B,N,c,du,f,j,y)in enumerate(cs):
  cc=r==4 or r==5;X=r<4;hh= r in (1,2,3)
  lab=((0,)if cc and ff else (1,2)if cc else (3,4)if ff else(-1,))
  for ix in lab:
   if ix>=0 and h!=u[ix]:continue
   ptlist=[board[ix]]if ix>=0 else [7]if r==0 else range(32)
   for m in ptlist:
    if (m&1)!=j or pop(m&C)!=c or pop(m&F)!=f:continue
    if ix==-1 and r!=0 and any(m&v==v for v in forb):continue
    if hh and pop(m)>=1:
     # If a selected genuine h=3 C vertex has exactly p and two H neighbors, the signs can be forced.
     ok=True
     for z in range(3):
      if not(m>>z&1)or u[z]!=3:continue
      neg=z==0;paired=bool(board[z]&C)
      if neg:
       pc=3 if (board[z]&F)else 2 # whole F may have a Q-Q edge; when no internal F edge can still have Q neighbor in X, so lower of 2 only here!
       if pc==3 and a==1:
        if s!=1:ok=False
       if not a: # p is zero; need at least 2 H positives
        if s!=1:ok=False
     if not ok:continue
    ids.append(ii);split.append((ix,m))
 if not ids:return None
 ix=np.asarray([w[0]for w in split]);ma=np.asarray([w[1]for w in split])
 cs2=np.asarray(cs,dtype=np.int32)[ids,:];r,ff,s,k,h,q,dp,l,B,N,c,u1,f,j,y=cs2.T
 xx=(r<4).astype(np.int32);H=(r>=1)&(r<=3);uu=((r==1)|(r==2)).astype(np.int32);p=(r==0).astype(np.int32);ad=uu+((r==4)|(r==5)).astype(np.int32);Y=(xx+(ix>=0));P=(s==1).astype(np.int32);Q=(s==-1).astype(np.int32)
 E=list(A[:,ids]);bb=list(b);U=list(D[:,ids]);ur=list(t)
 def eq(rr,v):E.append(rr);bb.append(v)
 fl=[xx,P,Q,uu,p];df=[h,B,N,u1,ad];num=[36,6,17,11,1]
 n=5
 lens=[(ma>>z)&1 for z in range(n)];flags=[(ix==z).astype(np.int32)for z in range(n)]
 for z,(mask,ve)in enumerate(zip(flags,lens)):
  eq(mask,1);eq(ve,14);eq(xx*ve,u[z]);fl.append(mask);df.append(ve);num.append(1)
  for ff1,dd,n0 in zip(fl,df,num):
   eq(ve*ff1-mask*dd,0);eq(ve*dd+mask*dd-12*mask*ff1,2*n0)
 sg=(0,3,4,1,2);perm=lambda m:sum((m>>z&1)<<sg[z]for z in range(5));A0={}
 for z in np.flatnonzero(xx==0):
  ky=(int(ix[z]),int(ma[z]));sw=(sg[ky[0]]if ky[0]>=0 else -1,perm(ky[1]))
  if ky==sw:continue
  ck=(int(h[z]),min(ky,sw))
  ar=A0.setdefault(ck,np.zeros(len(split),dtype=np.int32));ar[z]=1 if ky<sw else -1
 for ky in sorted(A0):eq(A0[ky],0)
 if forced:U.append(-((ma&forced==forced)&H).astype(int));ur.append(-1)
 tri=sum(pop(board[i]&board[j])for i in range(5)for j in range(i+1,5)if board[i]>>j&1)//3
 pairedX=xx*sum(lens[i]*lens[j]for i in range(5)for j in range(i+1,5)if board[i]>>j&1)
 lo=sum(max(1 if z<3 else 0,u[z]+pop(board[z])-7)for z in range(5));hi=sum((u[z]+pop(board[z]))//2 for z in range(5))
 U.append(pairedX);ur.append(hi-(ty-T)-2*tri);U.append(-pairedX);ur.append(-lo+(ty-T)+2*tri)
 return np.asarray(E,dtype=np.int32),np.array(bb,dtype=np.int32),np.asarray(U,dtype=np.int32),np.array(ur,dtype=np.int32),(cs2,ix,ma)
import numpy as np,base64,json,zlib
def sweep(e,T,fn):
 de=ab=a=1;ey=142;ty=15
 S=joint(e,T,de,a,ey,ty,bound(36,7,0,e,T),(2116,2120),ab)
 alive=[];seen=0
 for B in eboards(de,ab):
  ec=sum(map(int.bit_count,B))//2
  same=(B[0]>>1&1)==(B[0]>>2&1)and (B[1]>>3&1)==(B[2]>>4&1)
  for b in range(3,15):
   for c in range(b if same else 3,15):
    d=ey-e-ec-2*b-2*c
    if not 3<=d<=14:continue
    Z=l5(S,B,(d,b,c),ey,e,de,ty,T,a);K=','.join(map(str,[e,T,*B,d,b,c]));seen+=1
    if not fn(seen,K,Z):alive.append(K)
 return seen,alive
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
 met=[0,2**62];pr={};seen=set();stats=[0,0]
 for i in range(4):
  z=json.loads(zlib.decompress(base64.b64decode((Path(__file__).parent/f'g{i}.b64').read_text())));assert not set(z)&set(pr);pr.update(z)
 def f(i,k,S):
  if k not in pr:return False
  assert k not in seen;seen.add(k)
  if S is None:assert pr[k]==0;stats[0]+=1;return True
  M,b,J,lb,m=S;stats[1]+=1;return claim(np.vstack((M,-J)),np.r_[b,-lb],len(b),pr[k])
 assert sweep(118,6,f)==(32,[])
 assert sweep(119,7,f)==(25,['119,7,10,17,8,5,2,3,4,4'])
 assert seen==set(pr)and len(pr)==56 and stats==[2,54]
 print('PASS: 57 configurations; 2 geometrically empty, 54 strictly excluded; only labeled path 4-1-0-3-2, degree tuple (3,4,4,4,4) survives. Columns/min RHS:',met)
