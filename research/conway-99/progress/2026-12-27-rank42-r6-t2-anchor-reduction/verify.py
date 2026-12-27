
from pathlib import Path
from functools import cache
from collections import Counter
import numpy as np
from scipy.sparse import csr_matrix,vstack,hstack
import sys,json,base64,zlib
def unpack(s):return json.loads(zlib.decompress(base64.b64decode(s)))
raw=(Path(sys.argv[1])/'verify.py').read_text().split("\nif __name__=='__main__':",1)[0]
assert raw.count('for e in range(n*(27+n)//18+1):')==1
exec(raw.replace('for e in range(n*(27+n)//18+1):','for e in erange:'))
g42={'__name__':'ladder'}
exec((Path(sys.argv[2])/'verify.py').read_text().rsplit("\nif __name__=='__main__':",1)[0],g42)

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
     if h>14 or l>TH or (C or F)and h<2:continue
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



@cache
def Xs(a):
 global erange
 allm=[]
 for e in range(117,123):
  if 14*(126-e)+50+14*a-84<28:continue
  erange=[e]
  for T in range(3,min(16,e-106)):
   d={}
   for _,M,q,o in both(36,7,T,32):
    if walkcut(36,7,e,T,M,q):d[M]=max(d.get(M,-1),o-3*T)
   for M in d:
    if d[M]>=16:allm.append((e,T,M,d[M]))
 return sorted(allm)

def anti(t,a,b,de,TY,eY,ys,xs,bp=0):
 k0=t-b;n=36+2*t-b;du=14-t;nu=7-t+de
 if not xs or not ys:return
 oo=10**6
 E,br,L,bl,cs=generic(6,t,de,a,b,120,40,(0,3000),10000);cs=np.array(cs,np.int32)
 rr,F,s,k,h,q,dp,l,B,N,c,u,f=cs.T;C=((rr==4)|(rr==5)).astype(int);X=(rr<4).astype(int);I=C*F
 ir=[];ii=[];plist=[];qlist=[]
 for row in range(len(cs)):
  LO=max(0,c[row]-k0,f[row]-k0,c[row]+f[row]-(14-h[row]));HI=min(int(c[row]),int(f[row]),b-I[row])
  if rr[row]==0:LO=HI=b
  for ci in range(LO,HI+1):
   hY=h[row]+c[row]+f[row]-ci;Y=X[row]+C[row]+F[row]-I[row];ad=int(rr[row]in(1,2,4,5))
   if not (0<=hY<=14) or not Y and hY<2:continue
   if Y and rr[row]>0 and hY-ad>7+TY-7:continue
   if not Y and (B[row]+N[row]>hY):continue
   if rr[row]==0 and B[row]!=bp:continue
   JP=(bp,)if rr[row]==0 else range(min(u[row],bp-int(rr[row]in(1,2)and s[row]==1),B[row])+1)
   for gp in JP:
    JQ=(bp+4*a+2-b,)if rr[row]==0 else range(min(u[row]-gp,bp+4*a+2-b-int(rr[row]in(1,2)and s[row]==-1),N[row]-f[row])+1)
    for gq in JQ:
     if gq<0 or gp+gq>u[row] or u[row]-gp-gq>du-2*bp-4*a-2+b-int(rr[row]in(1,2)and s[row]==0):continue
     if rr[row]!=0 and B[row]-gp-ad*int(a==1)+N[row]-f[row]-gq-ad*int(a==-1)>h[row]-u[row]-ad:continue
     if rr[row]!=0 and (B[row]-gp-ad*int(a==1)>6-bp-int(a==1) or N[row]-f[row]-gq-ad*int(a==-1)>(17-t)-(bp+4*a+2-b)-int(a==-1)):continue
     ir.append(row);ii.append(ci);plist.append(gp);qlist.append(gq)
 ids=np.array(ir);i=np.array(ii)
 if not len(ids):return
 ee=[];er=[]
 # Exclude fixed-e_X base rows, keeping all remaining (including redundant conservative open X rows).
 mask=np.array([not(np.array_equal(row,X*h) and b0==240 or np.array_equal(row,q*q) and b0==84)for row,b0 in zip(E,br)])
 E=E[mask];br=br[mask]
 rr,F,s,k,h,q,dp,l,B,N,c,u,f=cs[ids].T;C=((rr==4)|(rr==5)).astype(int);X=(rr<4).astype(int);I=C*F;D0=C+F-2*I;Z=C+F-I;Y=X+Z;W=1-Y;P=(s==1).astype(int);Q=(s==-1).astype(int);p=(rr==0).astype(int);U=((rr==1)|(rr==2)).astype(int);ad=U+C;R=(rr==3).astype(int);yh=h+c+f-i;dD=c+f-2*i
 def eq(z,v):ee.append(z);er.append(v)
 eq(q*q+7*X*h,1764);pass # coupled to Y selector below
 pre=[(X,h,36),(P,B,6),(Q,N,17),(C,c,t),(U,u,du),(p,ad,1),(F,f,t)]
 gp=np.asarray(plist,int);gq=np.asarray(qlist,int)
 for zz,dd,nn in [(I,i,b),(Y,yh,n),(U*P,gp,bp),(U*Q,gq,bp+4*a+2-b),(U*(1-P-Q),u-gp-gq,du-2*bp-4*a-2+b)]:
  eq(zz,nn);eq(dd,14*nn)
  for zz1,dd1,nn1 in pre+[(zz,dd,nn)]:
   eq(zz*dd1-zz1*dd,0);eq(dd*dd1+zz*dd1-12*zz*zz1,2*nn*nn1)
  pre.append((zz,dd,nn))
 # ordinary transfer of i, c,f and actual membership
 dr={}
 for j in np.flatnonzero(1-X):
  v=(C[j],F[j],c[j],f[j]);w=(F[j],C[j],f[j],c[j])
  if v==w:continue
  ky=(h[j],i[j],min(v,w));dr.setdefault(ky,[]).append((j,1 if v<w else -1))
 for ky in sorted(dr):
  ar=np.zeros(len(ids),np.int32);jj,v=zip(*dr[ky]);ar[list(jj)]=v;eq(ar,0)
 E=vstack([csr_matrix(E[:,ids]),csr_matrix(np.asarray(ee,np.int32))],format='csr');br=np.r_[br,er]
 xs=xs;ys=ys
 xe,xt,xm,xo=np.array(xs,int).T;ye,yt,ym,yo=np.array(ys,int).T;nx=len(xs);ny=len(ys)
 E=hstack([E,csr_matrix((len(br),nx+ny))],format='csr')
 L=hstack([csr_matrix(L[:,ids]),csr_matrix((len(bl),nx+ny))],format='csr')
 le=[];lr=[];eee=[];eb=[]
 def row(z,xx=0,yy=0):return np.r_[np.asarray(z)+np.zeros(len(ids),int),np.asarray(xx)+np.zeros(nx,int),np.asarray(yy)+np.zeros(ny,int)]
 def add(z,xx,yy,d=0):le.append(row(z,xx,yy));lr.append(d)
 def equal(z,xx,yy,d=0):eee.append(row(z,xx,yy));eb.append(d)
 equal(0,1,0,1);equal(0,0,1,1);equal(X*h,-2*xe,0);equal(X*h*h,-xm,0);equal(Y*yh*yh,0,-ym);equal(Y*yh,0,-2*ye)
 add(l,-3*(xt-nu),0);add(l*P,-(xt-nu),0);add(l*Q,-np.minimum(xt-nu+1,2*(xt-nu)),0)
 pay=(1-X)*(u==2);pend=R*(u==1);hx=np.maximum(0,h*(h+1)//2-35-h//2)
 for z in (pay+pend,pay+X*(1-p)*hx,pay+pend+R*hx):add(z,-xo,0)
 mR=R*(c==2);bC=(1-X)*((1-C)*(c==0)+C*(h-2+c));bF=(1-X)*((1-F)*(f==0)+F*(h-2+f))
 for M in (0,1,2,3,4):
  base=4*np.maximum(bC,bF)-(4-M)*((bC>bF)*C*(bC-bF)+(bF>bC)*F*(bF-bC))-max(0,4-2*M)*C*F*np.minimum(bC,bF)
  add(base-4*M*mR,-4*xo,0)
 # Upper triangle increments on this independent-shore pattern. Each mixed X-Z-X triangle is counted at its Z vertex.
 # Since Z = I (isolated) plus two bipartite private sides, at most e(Z) triangles with two Z points, and none with three.
 ez2=Z*(c+f-i)
 add(0-2*Z*np.minimum(h//2,h-B)-ez2,-2*xt,2*yt,0)
 ly=Y*(1-p)*np.maximum(0,yh-ad-7);add(ly,0,-3*(yt-7));add(ly*P,0,-(yt-7));add(ly*Q,0,-np.minimum(2*(yt-7),yt-6))
 # Named bins; also count all ordinary-centered opens (disjoint from the two forced physical-center bins)
 hyopen=Y*(1-p)*np.maximum(0,yh*(yh+1)//2-(n-1)-yh//2)
 add(W+W*(dD>0)+Z*hyopen,0,-yo)
 add(W+hyopen,0,-yo)
 # Stronger p-shadow triangle count: k negatively charged geometries forced at F-only sites.
 # delta=1 private endpoints could be at most two, a two-private edge accounts for at most one savings.
 add(0,xt,-yt,-(t+k0-2*de))
 E=vstack([E,csr_matrix(np.asarray(eee))],format='csr');br=np.r_[br,eb]
 L=vstack([L,csr_matrix(np.asarray(le))],format='csr');bl=np.r_[bl,lr]
 return E,br,L,bl,(rr,F,s,k,h,q,dp,l,B,N,c,u,f,i,Y,yh,Z,C,I,gp,gq),nx,ny




def birth(V,xx,yy):
 E,b,L,d,info,nx,ny=V;rr,F,s,k,h,q,dp,l,B,N,c,u,f,i,Y,yh,Z,C,I,gp,gq=info;p=(rr==0).astype(int);X=(rr<4).astype(int);R=(rr==3).astype(int);U=((rr==1)|(rr==2)).astype(int);ad=U+C;W=1-Y;n0=len(rr);P=(s==1).astype(int);Q=(s==-1).astype(int);N0=1-P-Q;a=int(s[rr==0][0])
 dRP=B-gp-ad*int(a==1);dRQ=N-f-gq-ad*int(a==-1);dR=h-2+c;dR0=dR-dRP-dRQ
 G=[(U*P,gp),(U*Q,gq),(U*N0,u-gp-gq),(R*P,dRP),(R*Q,dRQ),(R*N0,dR0),(C-I,c-i),(I,i),(F-I,f-i)]
 rx=np.array([w[3]for w in xx]);ry=np.array([w[3]for w in yy]);nY=40-int(f[rr==0][0]);rows=[];used=[];cts=[]
 for mode in (0,1):
  S=Y if mode else X;de=yh if mode else h;N1=nY if mode else 36
  A=ad*(14-de) if mode else U*np.maximum(0,12-de)+R*(u==1)
  cuts=[]
  for z,dz in (G if mode else G[:6]):
   if not np.any(z):continue
   offs=len(used);used.append(mode)
   for ep in range(0,12):
    sco=np.maximum(0,de*de+de-12-2*N1+A+ep*(14-de));w=z*sco-(1-S)*np.maximum(0,ep-de)*dz
    cuts.append((w,offs))
    # Net divergence in a physical class is exact because exterior incidence to the WHOLE class is known.
    total=z*(de*de+de-12-2*N1+A)+(1-S)*de*dz
    loss=np.maximum(0,12+2*N1-de*de-de-A-ep*(14-de))
    cuts.append((total+z*loss-(1-S)*np.maximum(0,de-ep)*dz,offs))
  cts.append(cuts)
 naux=len(used)
 for mode,arr in enumerate(cts):
  for w,t0 in arr:
   uk=np.zeros(naux,int);uk[t0]=-1;rows.append(csr_matrix(np.r_[w,np.zeros(nx+ny,int),uk][None,:]))
  bas=2*W if mode else 2*(1-X)*(u==2)
  rows.append(csr_matrix(np.r_[bas,np.zeros(nx,int)if mode else-2*rx,-2*ry if mode else np.zeros(ny,int),np.array(used)==mode][None,:]))
 E=hstack([E,csr_matrix((len(b),naux))],format='csr');L=vstack([hstack([L,csr_matrix((len(d),naux))]),*rows],format='csr')
 return E,b,L,np.r_[d,np.zeros(len(rows),int)],used
def upper(data):
 groups={}
 for e,t,m,o in data:
  tab=groups.setdefault((e,t),{});tab[m]=max(tab.get(m,-1),o)
 out=[]
 for (e,t),gg in sorted(groups.items()):
  cc=[]
  for m,o in sorted(gg.items()):
   while len(cc)>=2 and (cc[-1][0]-cc[-2][0])*(o-cc[-1][1])>=(cc[-1][1]-cc[-2][1])*(m-cc[-1][0]):cc.pop()
   cc.append((m,o))
  for m,o in cc:out.append((e,t,m,o))
 return out
from functools import cache
from math import isqrt
def divup(a,b):return -(-a//b)
def moment_window(D,n,k,j,e,t,M,S):
 r=n-k-j-1
 if M>n*(27+n)**2//81:return None
 rc=D['rc'];amin=D['amin'];ret=[]
 for u in rc(n,e,M,S):
  v=u+1;l1=(4*k-3*j)*S-v;h1=l1+1;l2=max(0,(2*e-16*k-9*j)*S**2-v**2);h2=(2*e-16*k-9*j)*S**2-u**2
  if l2>h2:continue
  l3=(6*t+64*k-27*j)*S**3-v**3;h3=(6*t+64*k-27*j)*S**3-u**3
  V=r*h2-amin(l1,h1)**2;ps=(l1*l2,l1*h2,h1*l2,h1*h2);g=amin(r*l3-max(ps),r*h3-min(ps))
  if V<0 or V==0 and g:continue
  hmn=divup(l2*l2+(divup(g*g,V)if V else 0),r)
  g0=12*S*S*r-S*l1-l2;g1=amin(12*S*S*l1-S*h2-h3,12*S*S*h1-S*l2-l3)
  if g0<0 or g0==0 and g1:continue
  lmx=12*S*S*h2-S*l3-(divup(g1*g1,g0)if g0 else 0)
  if lmx<0:continue
  g0=3*S*r-l1;g2=3*S*h2-l3;g1=amin(3*S*l1-h2,3*S*h1-l2)
  if g0<0 or g2<0 or g0*g2<g1**2:continue
  g0=4*S*r+h1;g2=4*S*h2+h3;g1=amin(4*S*l1+l2,4*S*h1+h2)
  if g0<0 or g2<0 or g0*g2<g1**2:continue
  base=256*k+81*j;s4=S**4;lo=base+divup(u**4+hmn,s4);hi=base+(v**4+lmx)//s4
  if lo<=hi:ret.append((lo,hi))
 return (min(u[0]for u in ret),max(u[1]for u in ret))if ret else None
def fastcells(D,n,k,j,e,t,minR,offset,walk):
 b=99-n;j0=2*e//n;ml=(2*j0+1)*2*e-n*j0*(j0+1);L=14*n-2*e;h=L//b
 mh=min((2*(2*(27+n)-63)*9*e+n*(27+n)*(63-(27+n)))//81,(((27+n)-36)*2*e+4*(n+27)*n)//9,12*n-2*e+2*n*n-((2*h+1)*L-b*h*(h+1)))
 for M in range(ml,mh+1,2):
  M2=196*b-28*L+12*n-2*e+2*n*n-M;eb=693-14*n+e;tb=231-7*n+e-t;ds=2079-84*n+n*(n-1)//2+11*e-(M-2*e)//2+3*t;Z0=2*M-2*e;Z1=2*M2-2*eb+8*ds
  lo=max(0,-ds);hi=min((M-2*e-6*t-2*minR)//8,(3*M2-4*eb-6*tb-Z1)//8)
  for S in [1,8,64,32]:
   if lo>hi:break
   for nn,kk,jj,ee,tt,mm,base in [(n,k,j,e,t,M,Z0),(b,max(0,45-n+j),max(0,54-n+k)+offset,eb,tb,M2,Z1)]:
    ww=moment_window(D,nn,kk,jj,ee,tt,mm,S)
    if ww is None:lo=hi+1;break
    lo=max(lo,divup(ww[0]-base,8));hi=min(hi,(ww[1]-base)//8)
  if lo>hi:continue
  if not walk:yield (e,t,M,(M-2*e)//2-3*t-4*lo);continue
  for c in range(lo,hi+1):
   if all(D['allowed'](n,k,j,e,t,M,Z0+8*c,s)and D['allowed'](b,max(0,45-n+j),max(0,54-n+k)+offset,eb,tb,M2,Z1+8*c,s)for s in (1,8,64,32))and D['walkcut'](n,k,e,t,M,c):
    yield(e,t,M,(M-2*e)//2-3*t-4*c);break
from functools import cache
from math import isqrt
def divup(a,b):return -(-a//b)
def moment_window(D,n,k,j,e,t,M,S):
 r=n-k-j-1
 if M>n*(27+n)**2//81:return None
 rc=D['rc'];amin=D['amin'];ret=[]
 for u in rc(n,e,M,S):
  v=u+1;l1=(4*k-3*j)*S-v;h1=l1+1;l2=max(0,(2*e-16*k-9*j)*S**2-v**2);h2=(2*e-16*k-9*j)*S**2-u**2
  if l2>h2:continue
  l3=(6*t+64*k-27*j)*S**3-v**3;h3=(6*t+64*k-27*j)*S**3-u**3
  V=r*h2-amin(l1,h1)**2;ps=(l1*l2,l1*h2,h1*l2,h1*h2);g=amin(r*l3-max(ps),r*h3-min(ps))
  if V<0 or V==0 and g:continue
  hmn=divup(l2*l2+(divup(g*g,V)if V else 0),r)
  g0=12*S*S*r-S*l1-l2;g1=amin(12*S*S*l1-S*h2-h3,12*S*S*h1-S*l2-l3)
  if g0<0 or g0==0 and g1:continue
  lmx=12*S*S*h2-S*l3-(divup(g1*g1,g0)if g0 else 0)
  if lmx<0:continue
  g0=3*S*r-l1;g2=3*S*h2-l3;g1=amin(3*S*l1-h2,3*S*h1-l2)
  if g0<0 or g2<0 or g0*g2<g1**2:continue
  g0=4*S*r+h1;g2=4*S*h2+h3;g1=amin(4*S*l1+l2,4*S*h1+h2)
  if g0<0 or g2<0 or g0*g2<g1**2:continue
  base=256*k+81*j;s4=S**4;lo=base+divup(u**4+hmn,s4);hi=base+(v**4+lmx)//s4
  if lo<=hi:ret.append((lo,hi))
 return (min(u[0]for u in ret),max(u[1]for u in ret))if ret else None
def xfastcells(D,n,k,j,e,t,minR,offset,walk):
 b=99-n;j0=2*e//n;ml=(2*j0+1)*2*e-n*j0*(j0+1);L=14*n-2*e;h=L//b
 mh=min((2*(2*(27+n)-63)*9*e+n*(27+n)*(63-(27+n)))//81,(((27+n)-36)*2*e+4*(n+27)*n)//9,12*n-2*e+2*n*n-((2*h+1)*L-b*h*(h+1)))
 for M in range(ml,mh+1,2):
  M2=196*b-28*L+12*n-2*e+2*n*n-M;eb=693-14*n+e;tb=231-7*n+e-t;ds=2079-84*n+n*(n-1)//2+11*e-(M-2*e)//2+3*t;Z0=2*M-2*e;Z1=2*M2-2*eb+8*ds
  lo=max(0,-ds);hi=min((M-2*e-6*t-2*minR)//8,(3*M2-4*eb-6*tb-Z1)//8)
  for S in [1,8,64,32]:
   if lo>hi:break
   for nn,kk,jj,ee,tt,mm,base in [(n,k,j,e,t,M,Z0),(b,max(0,44-n+j),max(0,54-n+k)+offset,eb,tb,M2,Z1)]:
    ww=moment_window(D,nn,kk,jj,ee,tt,mm,S)
    if ww is None:lo=hi+1;break
    lo=max(lo,divup(ww[0]-base,8));hi=min(hi,(ww[1]-base)//8)
  if lo>hi:continue
  if not walk:yield (e,t,M,(M-2*e)//2-3*t-4*lo);continue
  for c in range(lo,hi+1):
   if all(D['allowed'](n,k,j,e,t,M,Z0+8*c,s)and D['allowed'](b,max(0,45-n+j),max(0,54-n+k)+offset,eb,tb,M2,Z1+8*c,s)for s in (1,8,64,32))and D['walkcut'](n,k,e,t,M,c):
    yield(e,t,M,(M-2*e)//2-3*t-4*c);break
def native6(a,de):
 n=36;k=6;j=0;g42['J']=0;D=g42['ref'];caps={}
 for e,M,T in g42['admissible'](n,k):caps[e]=max(caps.get(e,-1),T)
 tab=[]
 for e in sorted(caps):
  if not e<=126 or e==125 or 14*(126-e)+50+14*a-140<28:continue
  for T in range(5+de,caps[e]+1):tab.extend(xfastcells(D,36,6,0,e,T,39+2*de,0,False))
 return upper(tab)


@cache
def ygenNX(n,k,j,a,emin,fl):
 d=g42['ref'];d['J']=j;d['offset']=1;g42['J']=j;caps={};tab=[]
 for e,m,T in g42['admissible'](n,k):caps[e]=max(caps.get(e,-1),T)
 ep=g42['edgeCap'](n,a)
 for e in sorted(caps):
  if not emin<=e<=ep:continue
  for T in range(7,caps[e]+1):
   if 2*e-2*n-12<=7*(n-15)+3*(T-7):tab.extend(fastcells(d,n,k,j,e,T,max(99-n,fl-e),1,False))
 return tab
from itertools import combinations_with_replacement
from collections import Counter,defaultdict
from scipy.sparse import coo_matrix
def motifs(V,xx,yy):
 E,b,L,d,inf,nx,ny=V;rr,F,s,k,h,q,dp,l,B,N,c,u,f,i,Y,yh,Z,C,I,gp,gq=inf;X=(rr<4).astype(int);p=(rr==0).astype(int);R=(rr==3).astype(int);U=((rr==1)|(rr==2)).astype(int);P=(s==1).astype(int);Q=(s==-1).astype(int);N0=1-P-Q;ad=U+C;W=1-Y;a=int(s[p==1][0]);bp=int(B[p==1][0]);b0=int(f[p==1][0]);t=int(c[p==1][0]);du=14-t;rxn=35-du;uq=bp+4*a+2-b0;un=du-uq-bp
 dRP=(1-p)*(B-gp-ad*int(a==1));dRQ=(1-p)*(N-f-gq-ad*int(a==-1));dR=(1-p)*(h-2+c);dR0=dR-dRP-dRQ
 rp=6-bp-int(a==1);rq=17-t-uq-int(a==-1)
 G=[(p,ad,1),(U*P,gp,bp),(U*Q,gq,uq),(U*N0,u-gp-gq,un),(R*P,dRP,rp),(R*Q,dRQ,rq),(R*N0,dR0,rxn-rp-rq),(C-I,c-i,t-b0),(I,i,b0),(F-I,f-i,t-b0)]
 G.append((W,14-yh,63-2*t+b0))
 ns=len(rr);n=E.shape[1];H=[j for j in range(11)if G[j][2]];near={1,2,3,7,8}
 def pair(a,b):return min(a,b),max(a,b)
 def ww(c,a,b):return(c,)+pair(a,b)
 def fits(v):return all(G[j][2]>=m for j,m in Counter(v).items())
 ps=list(combinations_with_replacement(H,2));caps={};edge={};ok={}
 for j,l1 in ps:
  z,dz,_=G[j];w,dw,_=G[l1];pk=pair(j,l1);edge[pk]=z*dw;ok[pk]=edge[pk].any() and fits((j,l1))
 for cc in H:
  for j,l1 in ps:
   v=G[cc][0]*(G[j][1]*(G[j][1]-1)//2 if j==l1 else G[j][1]*G[l1][1])
   if v.any()and fits((cc,j,l1)):caps[ww(cc,j,l1)]=v
 shapes=[];labels=[]
 for a0,b1,c1 in combinations_with_replacement(H,3):
  v=(a0,b1,c1);W3=Counter(ww(v[j],v[(j+1)%3],v[(j+2)%3])for j in range(3))
  if fits(v)and all(w in caps for w in W3):labels.append((3,v));shapes.append((3,max(v),W3,Counter(pair(v[j],v[(j+1)%3])for j in range(3))))
 for e1,e2 in combinations_with_replacement(ps,2):
  a0,c1=e1;b1,d1=e2;v=(a0,b1,c1,d1)
  if not fits(v)or any(0 in z and any(j in near for j in z)for z in (e1,e2)):continue
  if set(e1)<=near and 0 not in e2 or set(e2)<=near and 0 not in e1:continue
  W4=Counter(ww(v[j],v[(j+1)%4],v[(j-1)%4])for j in range(4))
  if all(w in caps for w in W4):labels.append((4,(e1,e2)));shapes.append((4,max(v),W4,Counter([e1,e2])))
 er=[];ee=[];lr=[];rrs=[];zero=np.zeros(ns,np.int32);xc=np.array(xx).T;yc=np.array(yy).T;zx=0*xc[0];zy=0*yc[0];kc=len(shapes);pieces=lambda rows,bs,rhs:(rows.append(bs),rhs)
 def eq(ph,vs,rh=0):er.append((ph,vs));ee.append(rh)
 def le(ph,vs,rh=0):lr.append((ph,vs));rrs.append(rh)
 for mode in (0,1,2):
  ixmax=10 if mode==2 else 9 if mode else 6;S=np.ones_like(X)if mode==2 else Y if mode else X;SH=[(j,t,wx,bb)for j,(t,ma,wx,bb)in enumerate(shapes) if ma<=ixmax];wkeys={k:v for k,v in caps.items()if max(k)<=ixmax}
  parts=defaultdict(Counter);ends=defaultdict(Counter);tris=defaultdict(Counter);st=Counter();sumw=zero.copy();tot=Counter();births=defaultdict(Counter);pb={}
  for jj,t,wx,bc in SH:
   if t==3:st[jj]=1
   for w,amt in wx.items():parts[w][jj]=amt;tot[jj]+=amt;births[w[0]][jj]+=amt
   for gg,val in bc.items():(tris if t==3 else ends)[gg][jj]+=val
  # O=raw wedge minus uses by triangles and chordless squares. O>=0, plus structural zero bins.
  for (g,j,z),cap in wkeys.items():
   row=parts[g,j,z];sumw+=cap;pb[g]=pb.get(g,0)+cap
   if mode==2 or (j in near and z in near and g!=0)or(j==0 and(z in near or mode)):
    eq(-cap,row);continue
   if g==0:
    # centered at p by any two p-neighbors; exact exterior witness with those same two colors
    dc=G[j][1];dd=G[z][1];ext=(1-S)*(dc*(dc-1)//2 if j==z else dc*dd)
    eq(ext-cap,row);continue
   if j==0: # X p endpoint with remote z, its sole common inner neighbor belongs to group g.
    A0=G[z][0]*(u==1)*G[g][1];eq(A0-cap,row);continue
   le(-cap,row)
  if mode==2:eq(zero,st,231)
  else:eq(np.r_[zero,zx if mode else -xc[1],-yc[1]if mode else zy],st)
  le(np.r_[sumw,zx if mode else -xc[3],-yc[3]if mode else zy],{j:-v for j,v in tot.items()})
  for j,z in ps:
   if max(j,z)>ixmax:continue
   ec=edge[j,z];tj=tris[j,z];nj=G[j][2];nz=G[z][2];mul=1+(j==z);(eq if mode==2 else le)(-ec,{v:mul*vv for v,vv in tj.items()})
   raw=zero.copy();C0=Counter()
   for g in H:
    if g>ixmax or (g,j,z)not in caps:continue
    raw+=caps[g,j,z];C0.subtract(parts[g,j,z])
   # Open pairs plus opposite-square pairs use disjoint nonedge pairs. Distinct outside witness capacity also holds.
   C1=C0.copy();C1.update(ends[j,z]);(eq if mode==2 else le)(mul*raw+ec,{t:mul*k for t,k in C1.items()},nj*(nz-(j==z)))
   dc=G[j][1];dw=G[z][1];ex=(1-S)*(dc*(dc-1)//2 if j==z else dc*dw);le(raw-ex,C0)
  if mode==2:continue
  # Lower budgets directly on 2*B_g, not on a sum over unrelated classes.
  degree=yh if mode else h;nS=36+2*t-b0 if mode else 36;A0=ad*(14-degree)if mode else U*np.maximum(0,du-degree)+R*(u==1)
  for j in H:
   if j==0 or j>ixmax:continue
   z,dz,_=G[j];g=degree*degree+degree-12-2*nS+A0;net=z*g+(1-S)*degree*dz;v0={a:2*vv for a,vv in births[j].items()}
   for ep in range(12):
    ph=z*np.maximum(0,g+ep*(14-degree))-(1-S)*np.maximum(0,ep-degree)*dz
    ph2=net+z*np.maximum(0,-g-ep*(14-degree))-(1-S)*np.maximum(0,degree-ep)*dz
    le(ph-2*pb.get(j,0),v0);le(ph2-2*pb.get(j,0),v0)
 def make(rows):
  al=[];rs=[];ks=[];vs=[]
  for j,(a,pr)in enumerate(rows):
   al.append(csr_matrix(a[None,:]if len(a)==n else np.r_[a,zx,zy][None,:]))
   for kk,v in pr.items():
    if v:rs.append(j);ks.append(kk);vs.append(v)
  return hstack([vstack(al),coo_matrix((vs,(rs,ks)),shape=(len(rows),kc),dtype=np.int32)],format='csr')
 E=vstack([hstack([E,csr_matrix((len(b),kc))]),make(er)],format='csr');L=vstack([hstack([L,csr_matrix((len(d),kc))]),make(lr)],format='csr');return E,np.r_[b,ee],L,np.r_[d,rrs]
def pricecheck(w,n0,pack):
 E,b,L,d=w[:4];A=vstack([E,-L],format='csr',dtype=np.int64);v=np.r_[b,-d].astype(np.int64);ne=len(b);N=len(v);es,ea,di=unpack(pack);assert type(es)is type(ea)is int and min(es,ea)>=0
 y=np.zeros(len(v),dtype=np.int64)
 for j,z in di:
  assert type(j)is int and type(z)is int and z and 0<=j<N and not y[j];y[j]=z
 assert N*max(abs(int(z))for z in y)*max(int(abs(A).max()),int(abs(v).max()))+101*es+4000*ea<2**63
 h=y@A;m=int(y@v)-101*es-4000*ea
 assert min(y[ne:],default=0)>=0 and max(h[:n0])<=es and max(h[n0:])<=ea and m>0
 return A.shape[1],m

def sixcoarse(b0,a,db):
 met=[];seen=set()
 t=2;k0=t-b0;j=int(k0!=0);n=36+t+k0;g42['J']=0;raw=g42['admissible'](36,6);emin=min(e for e,m,tt in raw if tt>=5 and e!=125 and e<=126 and 14*(126-e)+50+14*a-140>=28);assert emin==93
 fl=99-n+emin+29*k0-3*k0*k0+3*b0 if k0 else 99-n
 y=ygenNX(n,6+j,j,a,emin+2*(t+k0),fl);print('OUT6',a,b0,len(y),max(v[1]for v in y),max(tt for e,m,tt in raw),flush=True)
 for de in (0,1):
  x=native6(a,de);gain=t+k0-2*de;yy=upper([w for w in y if w[1]>=max(7,5+de+gain)and w[0]>=emin+2*(t+k0)+de]);xx=upper([v for v in x if v[1]>=5+de and v[1]<=max(w[1]for w in yy)-gain and v[0]+2*(t+k0)+de<=max(w[0]for w in yy)])
  for bp in ([0]if a==1 else[2,3]if a==-1 else[0,1,2]):
   if bp+4*a+2-b0<0 or a==-1 and de==1 and bp!=2:continue
   ky=f'{b0}/{a}/{de}/{bp}'
   if ky not in db:continue
   assert max(w[1]for w in yy)-gain<=40
   V=anti(t,a,b0,de,max(t1[1]for t1 in yy),0,yy,xx,bp);w=motifs(V,xx,yy);ff=pricecheck(w,V[0].shape[1],db[ky]);met.append(ff);seen.add(ky);print('exact',ky,ff,flush=True)
 assert seen==set(db);return met
def run(b0,a):
 assert (b0,a)in ((0,-1),(0,0),(2,0))
 db=json.loads((Path(__file__).parent/f'prices-{b0}_{a}.json').read_text())
 expected={f'{b0}/{a}/{de}/{bp}'for de in(0,1)for bp in ([2,3]if a==-1 else[0,1,2])if not(a==-1 and de==1 and bp==3 or b0==0 and a==0 and de==0 and bp==2)}
 assert set(db)==expected;met=sixcoarse(b0,a,db);print('PASS selected rank-6 t=2',b0,a,len(met),sum(v[0]for v in met),min(v[1]for v in met))
if __name__=='__main__':run(*map(int,sys.argv[3:5]))
