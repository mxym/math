from pathlib import Path
import numpy as np,json,zlib,base64,sys
from functools import cache
src=(Path(sys.argv[2])/'verify.py').read_text().split('def admissible')[0];exec(src)
ref=deps(Path(sys.argv[1]))
from collections import Counter
def joint(e,T,de,a,ey,ty,JX,JY,ab=0,overlap=0):
 assert overlap==0 and ab==0
 nu=4+de;TH=T-nu;cols=[]
 for r in range(8):
  # p, H/U matched in U, H/U matched in C, remote H, paired-C, unpaired-C, private F, other O
  p=r==0;U=r in(1,2);C=r in(4,5);O=r>=4;X=not O;ad=U or C;H=r in(1,2,3)
  for F in (int(r==6),):
   both=C and F; S=C or F;tag= (r if r<4 else 7 if not S else (4 if both else 5 if C else 6))
   if both and int(r==4)!=ab:continue
   for s in ((-1 if F else 0,)if O else (a,)if p else (-1,0)if ad and a==1 else (-1,0,1)):
    for k in ([11]if p else range(int(r in(1,5)),15)):
     h=k+int(ad);q=h-(7 if X else 4);dp=3*p-int(ad)
     l=max(0,k-7+int(r==2))if H else 0
     if h>14 or l>TH or S and h<3:continue
     for B in range(7):
      N=B+4*s+2
      if s==0 and B>2:continue
      if N<0 or B+N>14 or s==1 and B or s==-1 and N>1:continue
      if not p and (B-int(ad and a==1)<0 or B-int(ad and a==1)>k):continue
      for c in ((3,)if p else (0,)if r in(1,5)else (1,)if r in(2,4)else range(3)):
       u=11 if p else 2-int(ad)-c
       if u<0 or u>k:continue
       for f in ((0,)if p else range(0,min(3,14-h,N)+1)):
        if c>14-h or f>14-h or N+B-f>h or O and f>(1 if F else 2):continue
        if de and s==-1 and N!= (f if F else 0):continue
        if both and (f!=ab or h==3 and a==1 and B==3 and not ab or h==3 and a==0 and ab):continue
        for d0 in (0,):
         if d0>min(c,f) or c+f>6-S:continue
         if F and f>de:continue
         if d0:continue
         y=h+c+f-d0
         if (X or S)and y>14:continue
         cols.append((r,int(F),s,k,h,q,dp,l,B,N,c,u,f,d0,y))
 if not cols:return None
 import numpy as np
 r,F,s,k,h,q,dp,l,B,N,c,u,f,j,y=np.asarray(cols,dtype=np.int32).T
 X=(r<4).astype(np.int32);C=((r==4)|(r==5)).astype(np.int32);S=np.maximum(C,F);o=C*F;p=(r==0).astype(np.int32);U=((r==1)|(r==2)).astype(np.int32);ad=U+C
 Y=X+S;P=(s==1).astype(np.int32);Q=(s==-1).astype(np.int32)
 A=[];b=[];D=[];t=[]
 def eq(z,v):A.append(z);b.append(v)
 def le(z,v):D.append(z);t.append(v)
 for role,sz in enumerate((1,2*nu,3-2*de,24,2*de,3-2*de,3,57)):
  eq(r==role,sz)
 # The other 57 ordinary vertices outside C union F; O size 63, 63−6=57.
 flags=(X,P,Q,C,U,p,F,o,Y);ds=(h,B,N,c,u,ad,f,j,y);sizes=(36,6,17,3,11,1,3,0,42)
 for i,(z,g,m)in enumerate(zip(flags,ds,sizes)):
  eq(z,m);eq(g,14*m)
  for zz,gg,mm in zip(flags[:i+1],ds[:i+1],sizes[:i+1]):
   eq(z*gg-zz*g,0);eq(g*gg+z*gg-12*z*zz,2*m*mm)
 eq((r>=1)*(r<=3)*k,2*(e-11));eq(q,0);eq(q*q,14*(126-e));eq(q*s,28);eq(q*dp,28)
 eq(F*f,2*de);eq(Q*N,2);eq(s*ad,-4*a-2);
 if ey is not None:eq(Y*y,2*ey)
 # R_p exactly equals ordinary rows outside N(p) with two U neighbors. Add all other inner-center lower bounds.
 hX=np.maximum(0,h*(h+1)//2-35-h//2);pay=((r>=4)&(u==2)).astype(np.int32)
 le(pay+X*(1-p)*hX,OPENX)
 # p as endpoint in nonadjacent 1-common pairs: one outside common C and one inside U.
 # Combining with centers other than p without double charging uses R_p + max(...).
 le(pay+((r==3)&(u==1)).astype(np.int32),OPENX)
 le(pay+X*(1-p)*np.maximum(0,h*(h+1)//2-35),OPENX+3*T-nu)
 # Existing rows in any X triangle: tri_i <= floor(h_i/2).
 le(l,3*TH);le(l*P,TH);le(l*Q,min(TH+1,2*TH))
 for z0,br in ((X*h*h,JX),(Y*y*y,JY)):
  if br is not None:le(z0,br[1]);le(-z0,-br[0])
 if ty is not None:
  tt=Y*(1-p)*np.maximum(0,y-ad-7);le(tt,3*(ty-7));le(tt*P,ty-7);le(tt*Q,1+ty-7)
 # f interchanges C,F incidence and preserves h; here j=0.
 sr={}
 for i in range(len(cols)):
  if X[i]:continue
  w=(C[i],F[i],c[i],f[i]);sw=(F[i],C[i],f[i],c[i])
  if w==sw:continue
  ky=(h[i],j[i],min(w,sw))
  a0=sr.setdefault(ky,np.zeros(len(cols),dtype=np.int32));a0[i]=1 if w<sw else -1
 for ky in sorted(sr):eq(sr[ky],0)
 return np.asarray(A,dtype=np.int32),np.asarray(b,dtype=np.int32),np.asarray(D,dtype=np.int32),np.asarray(t,dtype=np.int32),cols

def grid(op):
 global OPENX
 good=[];prices={};stats=Counter()
 for a in (0,1):
  for de in (0,1):
   for T in range(4+de,16):
    for e in range(107+T,127):
     if 14*(126-e)+50+14*a-112<22:continue
     ref['offset']=0;ref['erange']=[e]
     rs=[(m,c,b-3*T)for _,m,c,b in ref['both'](36,7,T,32)if ref['walkcut'](36,7,e,T,m,c)]
     if not rs:continue
     stats['all']+=1;OPENX=max(v[2]for v in rs)
     if OPENX<27-de:stats['pay']+=1;continue
     key=f'{a},{de},{e},{T}';Xb=(min(q[0]for q in rs),max(q[0]for q in rs))
     m=joint(e,T,de,a,None,None,Xb,None);rt=op(key,m)
     if rt:prices[key]=rt;stats['price']+=1
     else:good.append((a,de,e,T,OPENX))
 print('DGRID',stats,good,flush=True);return prices,good
def solveall(check):
 global OPENX
 def price(tag,S):
  A,b,L,v,cs=S;return check(tag,np.vstack((A,-L)),np.r_[b,-v],len(b))
 root,guards=grid(lambda key,S:price('P:'+key,S))
 assert guards==[(1,0,119,5,29),(1,0,120,6,30)]
 live=[];counts=[0,0];exact={}
 for a,de,e,T,maxr in guards:
  ref['offset']=0;ref['erange']=[e]
  for _,m,c,r in ref['both'](36,7,T,32):
   OPENX=r-3*T
   if OPENX<27 or not ref['walkcut'](36,7,e,T,m,c):continue
   counts[0]+=1
   S=joint(e,T,0,1,None,None,(m,m),None)
   ky=f'M:{e},{T},{m},{c},{OPENX}';z=price(ky,S)
   if z:exact[ky]=z;counts[1]+=1
   else:live.append((e,T,m,c,OPENX))
 print('inner M/c grid',counts,live,flush=True)
 assert live==[(120,6,1654,165,29),(120,6,1664,166,30)]
 final={}
 for e,T,m,c,OPENX in live:
  S=joint(e,T,0,1,None,None,(m,m),None);A,b,L,v,cs=S;r,F,s,k,h,q,dp,l,B,N,dc,u,f,j,y=np.asarray(cs).T
  C=((r==4)|(r==5)).astype(np.int32)
  for ss in range(9,OPENX-18+1):
   # n2 counts remote vertices joined to TWO C endpoints. The d_i=h_i−2 sum to ss−6.
   # When ss=9, all three d_i=1, so the graph of doubled remote sites on C is a matching.
   nopts=[n2 for n2 in range(4) if 2*n2<=ss-6 and (ss!=9 or n2<=1) and 15+2*ss-3*n2<=OPENX]
   if not nopts:continue
   E=np.vstack((A,C*h));bb=np.r_[b,ss];D=L;lb=v
   if m==1654:
    assert ss==10 and nopts==[2] and 21+ss-nopts[0]==29 and ss-6-2*nopts[0]==0
    D=np.vstack((L,(r==2)*h));lb=np.r_[v,13]
   ky=f'F:{m},{ss}';hit=check(ky,np.vstack((E,-D)),np.r_[bb,-lb],len(bb));assert hit;final[ky]=hit
 print('final exact',list(final),flush=True)
 return len(root),len(exact),len(final),counts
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
 Z=json.loads(zlib.decompress(base64.b64decode((Path(__file__).parent/'prices.b64').read_text())));seen=set();met=[0,2**62]
 def check(key,A,b,n):
  if key not in Z:return None
  assert key not in seen;seen.add(key);return claim(A,b,n,Z[key])
 assert solveall(check)==(23,16,4,[18,16])
 assert seen==set(Z)and len(Z)==43
 print('PASS: entire t=3 disjoint-shore case excluded. Prices, true point columns and least strict RHS:',len(Z),met)
