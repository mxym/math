from pathlib import Path
from functools import cache
import sys,json,zlib,base64
from collections import Counter
import numpy as np
from scipy.sparse import csr_matrix,vstack,issparse
base=(Path(sys.argv[1])/'verify.py').read_text().split("if __name__=='__main__':")[0]
ref={};exec(base.replace('for e in range(n*(27+n)//18+1):','for e in erange:').replace('max(0,54-n+k)','(max(0,54-n+k)+offset)'),ref)
D={'__name__':'up'};exec((Path(sys.argv[2])/'verify.py').read_text().rsplit("\nif __name__=='__main__':",1)[0],D)
@cache
def aff40(e,T):
 d=D['ref'];d['J']=0;d['offset']=1;d['erange']=[e];ms=[m for ee,m,c,rr in d['both'](40,7,T,32)if d['walkcut'](40,7,e,T,m,c)]
 return min(ms),max(ms)
def read(name):return json.loads(zlib.decompress(base64.b64decode((Path(__file__).parent/(name+'.b64')).read_text())))
def ck(A,b,ne,pr):
 A=csr_matrix(A,dtype=np.int64);b=np.asarray(b,dtype=np.int64);y=np.zeros(len(b),np.int64)
 for i,v in pr:
  assert type(i)is int and 0<=i<len(b)and not y[i]and type(v)is int and v;y[i]=v
 assert np.min(y[ne:],initial=0)>=0 and len(b)*max(map(abs,map(int,y)))*max(int(abs(A).max()),int(abs(b).max()))<2**62
 assert np.max(y@A)<=0 and y@b>0
 return (A.shape[1],int(y@b))

import numpy as np
from collections import Counter
def generic(nrk,t,de,a,b,e,T,Xb,OX):
 # t exterior p-neighbors, 0/1 edge in C and its image F, b=|C intersect F|. X=36, p sole native zero.
 du=14-t;nu=7-t+de;TH=T-nu
 if min(nu,TH,t-2*de)<0:return
 cols=[]
 for r in range(8):
  p=r==0;U=r in(1,2);C=r in(4,5);O=r>=4;X=not O;ad=U or C;H=0<r<4
  for F in ((0,1)if C and b not in(0,t)else (int(C and b==t or r==6),)):
   if r==6 and b==t or r==4 and de==0:continue
   for s in ((-1 if F else 0,)if O else(a,)if p else(-1,0)if ad and a==1 else(-1,0,1)):
    for k in ([du]if p else range(int(r in(1,5)),15)):
     h=k+int(ad);q=h-(7 if X else 4);dp=3*p-int(ad)
     l=max(0,k-7+int(r==2))if H else 0
     if h>14 or l>TH or (C or F)and h<3:continue
     for B in range(7):
      N=B+4*s+2
      if s==0 and B>2 or N<0 or B+N>14 or s==1 and B or s==-1 and N>1:continue
      if not p and not 0<=B-int(ad and a==1)<=k:continue
      for c in ((t,)if p else(0,)if r in(1,5)else(1,)if r in(2,4)else range(3)):
       u=du if p else 2-int(ad)-c
       if u<0 or u>k:continue
       for f in ((b,)if p else range(min(t,14-h,N)+1)):
        if c>14-h or f>14-h or B+N-f>h or O and f>(de if F else 2):continue
        if F and de==0 and f:continue
        if de==1 and s==-1 and N!=(f if F else 0):continue
        if b==0 and c+f>14-h or b==t and c!=f:continue
        if abs(c-f)>t-b:continue
        cols.append((r,int(F),s,k,h,q,dp,l,B,N,c,u,f))
 if not cols:return
 r,F,s,k,h,q,dp,l,B,N,c,u,f=np.asarray(cols,dtype=np.int32).T
 X=(r<4).astype(np.int32);C=((r==4)|(r==5)).astype(np.int32);I=C*F;p=(r==0).astype(np.int32);U=((r==1)|(r==2)).astype(np.int32);ad=U+C;P=(s==1).astype(np.int32);Q=(s==-1).astype(np.int32)
 E=[];bb=[];L=[];lb=[]
 def eq(row,d):E.append(row);bb.append(d)
 def le(row,d):L.append(row);lb.append(d)
 for i,count in enumerate((1,2*nu,t-2*de,21+t,2*de,t-2*de,t-b,63-2*t+b)):eq(r==i,count)
 eq(I,b);eq(F*f,2*de)
 flags=(X,P,Q,C,U,p,F);ds=(h,B,N,c,u,ad,f);num=(36,6,17,t,du,1,t)
 for i,(z,d,m)in enumerate(zip(flags,ds,num)):
  eq(z,m);eq(d,14*m)
  for z1,d1,m1 in zip(flags[:i+1],ds[:i+1],num[:i+1]):
   eq(z*d1-z1*d,0);eq(d*d1+z*d1-12*z*z1,2*m*m1)
 eq(X*h,2*e);eq(q,0);eq(q*q,14*(126-e));eq(q*s,7*(7-t));eq(q*dp,7*(7-t));eq(Q*N,2);eq(s*ad,-4*a-2)
 le(l,3*TH);le(l*P,TH);le(l*Q,min(TH+1,2*TH));le(X*h*h,Xb[1]);le(-X*h*h,-Xb[0])
 pay=((r>=4)&(u==2)).astype(np.int32);pend=((r==3)&(u==1)).astype(np.int32);hx=np.maximum(0,h*(h+1)//2-35-h//2)
 le(pay+X*(1-p)*hx,OX);le(pay+pend,OX);le(pay+pend+(r==3)*hx,OX)
 le(pay+X*(1-p)*np.maximum(0,h*(h+1)//2-35-(r==1)),OX+3*TH)
 le(pay+pend+(r==3)*np.maximum(0,h*(h+1)//2-35),OX+3*TH)
 sr={}
 for i in np.flatnonzero(r>=4):
  w=(C[i],F[i],c[i],f[i]);sw=(F[i],C[i],f[i],c[i])
  if w==sw:continue
  ky=(h[i],min(w,sw));v=sr.setdefault(ky,np.zeros(len(cols),dtype=np.int32));v[i]=1 if w<sw else -1
 for ky in sorted(sr):eq(sr[ky],0)
 return np.asarray(E,np.int32),np.asarray(bb,np.int32),np.asarray(L,np.int32),np.asarray(lb,np.int32),cols

from functools import cache
@cache
def spect(k,e,T):
 ref['offset']=0;ref['erange']=[e];return [(m,c,r-3*T)for _,m,c,r in ref['both'](36,k,T,32)if ref['walkcut'](36,k,e,T,m,c)]


def first(k,t,de,b,beta,e,T,rr):
 aa=-1;A=generic(k,t,de,aa,b,e,T,(min(z[0]for z in rr),max(z[0]for z in rr)),max(z[2]for z in rr))
 if A is None:return
 E,bb,L,z,cc=A;r,F,s,j,h,q,dp,l,B,N,c,u,f=np.array(cc,dtype=np.int32).T;X=(r<4).astype(np.int32);C=((r==4)|(r==5)).astype(np.int32);R=(r==3).astype(np.int32);p=(r==0).astype(np.int32);ad=((r==1)|(r==2)).astype(np.int32)+C
 keep=(N-f>=ad)&((p==0)|(B==beta))&((s!=-1)|(N==0)|(beta!=3)|(p+ad>0))
 if not any(keep):return
 pair=sorted(set((m,rr)for m,_,rr in rr))
 E=np.c_[E[:,keep],np.zeros((len(E),len(pair)),np.int32)];E=np.vstack((E,np.r_[np.zeros(sum(keep),int),np.ones(len(pair),int)],np.r_[(X*h*h)[keep],-np.array([v[0]for v in pair])]))
 bb=np.r_[bb,1,0];L=list(np.c_[L[:,keep],np.zeros((len(L),len(pair)),np.int32)]);z=list(z)
 for cost in [((r>=4)&(u==2))+R*(u==1),((r>=4)&(u==2))+X*(1-p)*np.maximum(0,h*(h+1)//2-35-h//2),((r>=4)&(u==2))+R*(u==1)+R*np.maximum(0,h*(h+1)//2-35-h//2)]:
  L.append(np.r_[cost[keep],-np.array([v[1]for v in pair])]);z.append(0)
 return np.vstack((E,-np.array(L))),np.r_[bb,-np.array(z)],len(bb)
def firstdo(solver):
 out=[];prices={};stats=Counter()
 for b,de in [(0,0),(0,1),(1,0)]:
  nu=3+de
  for T in range(nu,16):
   for e in range(107+T,127):
    if 14*(126-e)+36-84<22:continue
    xx=spect(7,e,T)
    if not xx:continue
    if max(v[2]for v in xx)<max(0,55-35-nu):continue
    for beta in (2,3):
     if b and beta==2:continue
     key=(b,de,e,T,beta);stats['all']+=1
     W=first(7,4,de,b,beta,e,T,xx)
     if W is None:stats['empty']+=1;continue
     vk=','.join(map(str,key));cert=solver(vk,*W)
     if cert:prices[vk]=cert;stats['strict']+=1
     else:out.append(key)
 print('A47ROOT',stats,out,flush=True)
 return prices,out


from scipy.sparse import vstack,csr_matrix
def uniqueM(A,beta,m,sz):
 E,b,L,d,cc=A;cols=[];orig=[];ids=[]
 for ii,(r,F,s,k,h,q,dp,l,B,N,c,u,f)in enumerate(cc):
  p=r==0;U=r in(1,2);O=r>=4;C=r in(4,5);X=not O;H=0<r<4;Q=s==-1;S3=(C or F) and h==3;F3=F and S3;C3=C and S3
  if p and B!=beta or N-f<int(U or C) or beta==3 and Q and N and not(p or U):continue
  if m==0 and S3:continue
  if m==4 and(C or F)and not S3:continue
  if F3 and B!=2:continue
  for star in ((0,1)if H and s==sz else(0,)):
   for az in ((0,)if star or C3 else(1,)if F3 else(0,1)):
    if az and X and sz==1 and s==1 or az and Q and sz==-1 and (not N or beta==3 and not(p or U)):continue
    if az and sz==1 and not B or az and sz==-1 and N<=f or az and sz==0 and h<=B+N-f:continue
    for nf in ((m,)if star else range(max(0,f-(4-m)),min(m,f,2-az)+1)):
     if nf and X and s<0 or nf<m and star or nf and X and sz==0 and s==0 and not star:continue
     for nc in ((m,)if p else (0,)if star else range(max(0,c-(4-m)),min(c,m)+1)):
      if not 0<=f-nf<=4-m or not 0<=c-nc<=4-m or nc>c or nf>f:continue
      if F3 and sz==-1:continue
      if p and az and sz==1 and B==0:continue
      cols.append((star,az,nf,nc,F3,C3));orig.append(ii)
 if not orig:return
 ids=np.array(orig);r,F,s,k,h,q,dp,l,B,N,c,u,f=np.asarray(cc,np.int32)[ids].T;star,az,nf,nc,F3,C3=np.asarray(cols,np.int32).T
 X=(r<4).astype(np.int32);C=((r==4)|(r==5)).astype(np.int32);p=(r==0).astype(np.int32);U=((r==1)|(r==2)).astype(np.int32);ad=U+C;P=(s==1).astype(np.int32);Q=(s==-1).astype(np.int32)
 rows=[];rhs=[]
 pre=[(X,h,36),(P,B,6),(Q,N,17),(C,c,4),(F,f,4),(p,ad,1),(U,u,10)]
 for z,dc,num in [(F3,nf,m),(C3,nc,m),(star,az,1)]:
  rows.extend([z,dc]);rhs.extend([num,14*num])
  for zz,dd,nn in pre+[(z,dc,num)]:
   rows.extend([z*dd-zz*dc,dc*dd+z*dd-12*z*zz]);rhs.extend([0,2*num*nn])
  pre.append((z,dc,num))
 # positive at a neutral star can support at most two triangles of F3; all four F3 contain two positive sites, zero site when star neutral.
 if sz==0 and m>2:return
 # Exact ordinary f preserves h and exchanges four distinguished degrees, including C3 and F3. 
 sr={}
 for i in np.flatnonzero(~(X.astype(bool))):
  v=(C[i],F[i],c[i],f[i],nc[i],nf[i]);sw=(F[i],C[i],f[i],c[i],nf[i],nc[i])
  if v==sw:continue
  key=(h[i],min(v,sw));z=sr.setdefault(key,np.zeros(len(ids),np.int32));z[i]=1 if v<sw else -1
 for v in sr.values():rows.append(v);rhs.append(0)
 return vstack([csr_matrix(E[:,ids]),csr_matrix(np.array(rows,dtype=np.int32))],format='csr'),np.array([*b,*rhs]),csr_matrix(L[:,ids]),d,ids,cols

def earlyU(pool,solver):
 out=[];pr={};stats=Counter()
 for e,T,beta in pool:
  xx=spect(7,e,T);A=generic(7,4,0,-1,0,e,T,(min(z[0]for z in xx),max(z[0]for z in xx)),max(z[2]for z in xx))
  for m in range(5):
   for sz in ([1]if m>=3 else [0,1]if m else [-1,0,1]):
    W=uniqueM(A,beta,m,sz);key=(e,T,beta,m,sz);vk=','.join(map(str,key));stats['all']+=1
    if W is None:stats['empty']+=1;continue
    E,b,L,z,ids,cs=W;y=solver(vk,E,b,L,z)
    if y=='MISS':print('NUMMIS',vk,flush=True)
    if y and y!='MISS':pr[vk]=y;stats['strict']+=1
    else:out.append(key)
  print('ucell',e,T,beta,len(pr),len(out),flush=True)
 print('USURV',stats,out,flush=True)
 return pr,out

from scipy.sparse import csr_matrix,vstack
def m4simple(W,A,e,T,beta,br,stage=0):
 E,b,L,z,ids,zc=W;cc=np.asarray(A[-1],dtype=np.int32)[ids];r,F,s,k,h,q,dp,l,B,N,c,u,f=cc.T;star,az,nf,nc,F3,C3=np.array(zc,np.int32).T
 X=(r<4).astype(np.int32);C=((r==4)|(r==5)).astype(np.int32);P=(s==1).astype(np.int32);Q=(s==-1).astype(np.int32);U=((r==1)|(r==2)).astype(np.int32);p=(r==0).astype(np.int32);A0=X+C;Y=X+C+F;v0=h+c;vy=h+c+f;ad=U+C
 M0=A0*v0*v0;M0f=(X+F)*(h+f)**2
 E=vstack([E,csr_matrix((M0-M0f)[None,:])],format='csr');b=np.r_[b,0]
 tt=A0*(1-p)*np.maximum(0,v0-ad-7)
 if stage==0:return E,b,vstack([L,csr_matrix(np.array([M0,-M0,tt]))],format='csr'),np.r_[z,br[1],-br[0],3*(T-3)]
 if stage==1:
  M1=Y*vy*vy;ttY=Y*(1-p)*np.maximum(0,vy-ad-7);g=C*f
  # T44 <=T+8+g, every C/F has one internal X edge and the cross edges contribute <=g.
  ex=e+24
  return E,b,vstack([L,csr_matrix(np.array([M0,-M0,tt,ttY-3*g,ttY*P-g,ttY*Q-g]))],format='csr'),np.r_[z,br[1],-br[0],3*(T-3),3*(T+1),T+1,T+2]


if __name__=='__main__':
 tables=[read(z)for z in ('roots','star','h3')];seen=[set()for _ in tables];met=[]
 def ckstep(i,ky,M,b,ne):
  if ky not in tables[i]:return None
  assert ky not in seen[i];seen[i].add(ky);met.append(ck(M,b,ne,tables[i][ky]));return True
 def sparse(i,ky,E,b,L,z):return ckstep(i,ky,vstack([E,-L],format='csr'),np.r_[b,-np.asarray(z,dtype=np.int64)],len(b))
 k1,g=firstdo(lambda ky,M,b,ne:ckstep(0,ky,M,b,ne))
 assert g==[(0,0,118,4,3),(0,0,119,5,3),(0,0,120,5,3),(0,0,120,6,2),(0,0,120,6,3)]
 pool=[(e,T,be)for _,_,e,T,be in g];_,u=earlyU(pool,lambda ky,E,b,L,z:sparse(1,ky,E,b,L,z))
 assert u==[(118,4,3,4,1),(119,5,3,3,1),(119,5,3,4,1),(120,5,3,4,1),(120,6,2,4,1),(120,6,3,2,0),(120,6,3,2,1),(120,6,3,3,1),(120,6,3,4,1)]
 out=[];done=[]
 for e,T,be,m,sz in u:
  if m!=4:out.append((e,T,be,m,sz));continue
  xx=spect(7,e,T);A=generic(7,4,0,-1,0,e,T,(min(z[0]for z in xx),max(z[0]for z in xx)),max(z[2]for z in xx));R=uniqueM(A,be,m,sz)
  br=aff40(e+12,T+4);E,b,L,z=m4simple(R,A,e,T,be,br,1);ky=','.join(map(str,(e,T,be)))
  if not sparse(2,ky,E,b,L,z):out.append((e,T,be,m,sz))
  else:done.append((e,T,be,*br))
 assert all(set(t)==w for t,w in zip(tables,seen))and list(map(len,tables))==[70,36,4]
 assert out==[(119,5,3,3,1),(120,6,3,2,0),(120,6,3,2,1),(120,6,3,3,1),(120,6,3,4,1)]
 print('PASS roots 75 to 5; heavy-star 45 to 9; final four strict; residual tuples:',out)
 print('Exact h3 endpoint cuts and 40-site moments:',done)
 print('Actual point/spectrum columns; minimum strict margin:',sum(p[0]for p in met),min(p[1]for p in met))
