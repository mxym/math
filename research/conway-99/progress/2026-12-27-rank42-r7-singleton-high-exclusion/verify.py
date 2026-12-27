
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
 E,br,L,bl,cs=generic(7,t,de,a,b,120,15,(0,3000),10000);cs=np.array(cs,np.int32)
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
     if rr[row]!=0 and B[row]-gp-ad*int(a==1)+N[row]-f[row]-gq>h[row]-u[row]-ad:continue
     if rr[row]!=0 and (B[row]-gp-ad*int(a==1)>6-bp-int(a==1) or N[row]-f[row]-gq>17-t-(bp+4*a+2-b)):continue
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
def biggen(n,a,walk):
 k=8;j=1;dd=n-36;k0=n-40;b=4-k0;D=g42['ref'];D['J']=j;D['offset']=1;g42['J']=j;caps={}
 for e,m,t in g42['admissible'](n,k):caps[e]=max(caps.get(e,-1),t)
 ep=g42['edgeCap'](n,a);floor={2:226,3:236,4:240}[k0];table=[]
 for t in range(7,1+max(v for e,v in caps.items()if e<=ep)):
  for e in sorted(caps):
   if not 117+3*(4+k0)<=e<=ep or t>caps[e] or 2*e-2*n-12>7*(n-15)+3*(t-7):continue
   table.extend(fastcells(D,n,k,j,e,t,max(99-n,floor-e),1,walk))
 return table
def birth(V,xx,yy):
 E,b,L,d,info,nx,ny=V;rr,F,s,k,h,q,dp,l,B,N,c,u,f,i,Y,yh,Z,C,I,gp,gq=info;p=(rr==0).astype(int);X=(rr<4).astype(int);R=(rr==3).astype(int);U=((rr==1)|(rr==2)).astype(int);ad=U+C;W=1-Y;n0=len(rr);P=(s==1).astype(int);Q=(s==-1).astype(int);N0=1-P-Q;a=int(s[rr==0][0])
 dRP=B-gp-ad*int(a==1);dRQ=N-f-gq-ad*int(a==-1);dR=h-2+c;dR0=dR-dRP-dRQ
 G=[(U*P,gp),(U*Q,gq),(U*N0,u-gp-gq),(R*P,dRP),(R*Q,dRQ),(R*N0,dR0),(C-I,c-i),(I,i),(F-I,f-i)]
 rx=np.array([w[3]for w in xx]);ry=np.array([w[3]for w in yy]);nY=44-int(f[rr==0][0]);rows=[];used=[];cts=[]
 for mode in (0,1):
  S=Y if mode else X;de=yh if mode else h;N1=nY if mode else 36
  A=ad*(14-de) if mode else U*np.maximum(0,10-de)+R*(u==1)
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
import base64,zlib,json,itertools
def ppack(v):return base64.b64encode(zlib.compress(json.dumps(v,separators=(',',':')).encode(),9)).decode()
def deltapack(w,V,xx,yy,shapes,caps,G,stab,Hs):
 E,b,L,d=w;in0=V[4];rr,F,s,k,h,q,dp,l,B,N,c,u,f,i,Y,yh,Z,C,I,gp,gq=in0[:21];X=(rr<4).astype(int);p=(rr==0).astype(int);U=((rr==1)|(rr==2)).astype(int);ad=U+C;tt=int(c[p==1][0]);b0=int(f[p==1][0]);nS=36+2*(tt-b0);S=X+C+F-2*I;ks=h+c+f-2*i
 ss=upper(stab);nd=len(ss);se,st,sm,so=np.array(ss,dtype=int).T if ss else [np.array([],int)]*4
 n0=len(rr);orig=V[0].shape[1];aux=E.shape[1]-orig;er=[];be=[];lr=[];ll=[];ix=[j for j in Hs if j in range(8)or j==9];ixset=set(ix);near={1,2,3,7,8}
 def row(qv=0,auxv=None,sp=0,xxv=0,yyv=0):
  zz=np.zeros(aux,int)
  if auxv:
   for j,v in auxv.items():zz[j]=v
  return csr_matrix(np.r_[np.zeros(n0,int)+qv,np.zeros(len(xx),int)+xxv,np.zeros(len(yy),int)+yyv,zz,np.zeros(nd,int)+sp][None,:])
 def eq(z,v=0):er.append(z);be.append(v)
 def le(z,v=0):lr.append(z);ll.append(v)
 eq(row(sp=1),1);eq(row(S*ks,sp=-2*se));eq(row(S*ks*ks,sp=-sm))
 sh=[(j,t0,wc,bc)for j,(t0,_m,wc,bc)in enumerate(shapes)if all(all(z in ixset for z in w1)for w1 in wc)]
 parts=defaultdict(Counter);ends=defaultdict(Counter);tris=defaultdict(Counter);stc=Counter();sw=np.zeros(n0,int);tot=Counter();births=defaultdict(Counter);cb={}
 for jj,t0,wc,bc in sh:
  if t0==3:stc[jj]=1
  for key,v in wc.items():parts[key][jj]=v;tot[jj]+=v;births[key[0]][jj]+=v
  for key,v in bc.items():(tris if t0==3 else ends)[key][jj]+=v
 for (g0,j,z),ar in caps.items():
  if not {g0,j,z}<=ixset:continue
  sw+=ar;cb[g0]=cb.get(g0,0)+ar;ct=parts[g0,j,z]
  if j in near and z in near and g0!=0 or(j==0 and z in near):eq(row(-ar,ct));continue
  if g0==0:
   j0=G[j][1];z0=G[z][1];ext=(1-S)*(j0*(j0-1)//2 if j==z else j0*z0);eq(row(ext-ar,ct));continue
  if j==0:eq(row(G[z][0]*(i==1)*G[g0][1]-ar,ct));continue
  le(row(-ar,ct))
 eq(row(auxv=stc,sp=-st));le(row(sw,{j:-v for j,v in tot.items()},-so))
 for j,z in combinations_with_replacement(ix,2):
  nj=G[j][2];nz=G[z][2];mul=1+(j==z);ec=G[j][0]*G[z][1];le(row(-ec,{x:mul*v for x,v in tris[j,z].items()}))
  rw=np.zeros(n0,int);ct=Counter()
  for g0 in ix:
   if (g0,j,z)not in caps:continue
   rw+=caps[g0,j,z];ct.subtract(parts[g0,j,z])
  c1=ct.copy();c1.update(ends[j,z]);le(row(mul*rw+ec,{x:mul*v for x,v in c1.items()}),nj*(nz-(j==z)))
  dj=G[j][1];dz=G[z][1];ex=(1-S)*(dj*(dj-1)//2 if j==z else dj*dz);le(row(rw-ex,ct))
 A0=(S*ad)*np.maximum(0,(14-b0)-ks)+S*(1-ad)*(1-p)*(i==1)
 for j in ix:
  if j==0:continue
  z,dz,_=G[j];g=ks*ks+ks-12-2*nS+A0;net=z*g+(1-S)*ks*dz;v0={a:2*vv for a,vv in births[j].items()}
  for ep in range(12):
   ph=z*np.maximum(0,g+ep*(14-ks))-(1-S)*np.maximum(0,ep-ks)*dz;ph2=net+z*np.maximum(0,-g-ep*(14-ks))-(1-S)*np.maximum(0,ks-ep)*dz
   le(row(ph-2*cb.get(j,0),v0));le(row(ph2-2*cb.get(j,0),v0))
 E=vstack([hstack([E,csr_matrix((len(b),nd))]),*er],format='csr');L=vstack([hstack([L,csr_matrix((len(d),nd))]),*lr],format='csr')
 return E,np.r_[b,be],L,np.r_[d,ll]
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
 # Exact pointwise link matching cuts, pooled by A and center color; every full link is seven independent edges.
 groups={j:[]for j in H}
 for jj,(t,v)in enumerate(labels):
  if t==3:
   for k0,g0 in enumerate(v):
    others=tuple(sorted([v[(k0+1)%3],v[(k0+2)%3]]));groups[g0].append((jj,others))
 from itertools import combinations
 for cc in H:
  hd=G[cc][0]
  for m0 in range(1,5):
   for keys in combinations([j for j in H if j!=10],m0):
    vset=set(keys);da=sum(G[j][1]for j in keys);pp=hd*(da//2);qq=hd*np.maximum(0,da-7);dd=Counter(idx for idx,(x,y)in groups[cc]if x in vset and y in vset)
    if not dd and not qq.any():continue
    le(-pp,dd)
    if qq.any():le(qq,{k:-v for k,v in dd.items()})
 # Coarsen every physical vertex to a single symbol -1. Four-cycle diagonals retain position.
 def mk(w,fun,t):
  if t==3:return tuple(sorted(map(fun,w)))
  return tuple(sorted(tuple(sorted(map(fun,z)))for z in w))
 refl=lambda j:9 if j==7 else 7 if j==9 else j
 gc=defaultdict(Counter)
 for jj,(typ,w)in enumerate(labels):gc[typ,mk(w,lambda j:-1 if j<7 else j,typ)][jj]+=1
 for (typ,key),dd in sorted(gc.items()):
  sk=mk(key,refl,typ)
  if sk<=key:continue
  ct=dd.copy();ct.subtract(gc.get((typ,sk),{}));eq(zero,ct)
 def make(rows):
  al=[];rs=[];ks=[];vs=[]
  for j,(a,pr)in enumerate(rows):
   al.append(csr_matrix(a[None,:]if len(a)==n else np.r_[a,zx,zy][None,:]))
   for kk,v in pr.items():
    if v:rs.append(j);ks.append(kk);vs.append(v)
  return hstack([vstack(al),coo_matrix((vs,(rs,ks)),shape=(len(rows),kc),dtype=np.int32)],format='csr')
 E=vstack([hstack([E,csr_matrix((len(b),kc))]),make(er)],format='csr');L=vstack([hstack([L,csr_matrix((len(d),kc))]),make(lr)],format='csr');return deltapack((E,np.r_[b,ee],L,np.r_[d,rrs]),V,xx,yy,shapes,caps,G,DSTAB,H)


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
from itertools import product
from functools import cache
def pfloor(c,n):
 d=(c+4)//9;a=abs(c-9*d);N=n-22*c*d+99*d*d
 return N>=0 and (N==0 if a==0 and N==0 else N>=[22,23,28,33,46][a]) and N%2==a%2 and (a,N)not in {(0,14),(0,16),(0,18),(0,20),(0,24),(1,21),(1,25),(1,27),(2,22),(2,24),(2,26),(3,35),(3,37),(4,44)}
@cache
def lvec(m):
 return [v for v in product(range(-2,3),repeat=m)if any(v) and next(x for x in v if x)>0]
def nativeok(E,t,a,s,dp,q,p,ad):
 # q_X,s,d_p linear combo plus k*d_v, all are integral fields on the selected palette.
 N=14*(126-E);d=7-t;y0=23 if p else 2-7*ad
 for u,v,w in lvec(3):
  h=u*u*N+23*(v*v+w*w)+14*u*(v+w)*d+2*v*w*(7*a+2)
  if not pfloor(v+w,h):return False
  z=7*u*q+v*(7*s+2)+w*y0
  for k in (-2,-1,1,2):
   if not pfloor(v+w+k,h+2*k*z+23*k*k):return False
 return True

def only(V,xx,yy,t,a,ex):
 E,b,L,d,I,nx,ny=V;r,F,s,k,h,q,dp,l,B,N,c,u,f,i,Y,yh,Z,C,J,gp,gq=I;p=(r==0);ad=((r==1)|(r==2)|(r==4)|(r==5));aa=cache(nativeok)
 ids=np.array([j for j in range(len(r))if aa(ex,t,a,int(s[j]),int(dp[j]),int(q[j]),int(p[j]),int(ad[j]))],dtype=int);ispec=np.array([j for j,x in enumerate(xx)if x[0]==ex],int)
 ind=np.r_[ids,len(r)+ispec,np.arange(len(r)+nx,E.shape[1])];return (E[:,ind],b,L[:,ind],d,tuple(uu[ids]for uu in I),len(ispec),ny)
def hfsel(D,n,k,j,e,t,minR,offset,walk):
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
@cache
def deltastat(t,b0,a,emin):
 z0=t-b0;assert z0>0;n=36+2*z0;m=n-36;cc=2*n*n-67*n+1584;d=g42['ref'];g42['J']=1;caps={}
 for e,M,T in g42['admissible'](n,8):caps[e]=max(caps.get(e,-1),T)
 def capok(e):
  qs=49-7*b0-2*m;Q=cc-14*e
  for v in range(-4,5):
   for w in range(-4,5):
    c=-m+v+w;nn=Q+23*(v*v+w*w)+2*(7*a+2)*v*w+2*(v+w)*qs
    if not pfloor(c,nn):return False
    for sh in range(-2,3):
     yp=7-b0+v*a+3*w+sh;c1=c-9*sh
     if nn-22*c*sh+99*sh*sh<abs(11*c1+yp)+yp*yp:return False
  return True
 tab=[]
 for e in sorted(caps):
  if e<emin+6*z0 or not capok(e):continue
  for T in range(max(0,7-t,(2*e-7*n+2)//3),caps[e]+1):tab.extend(hfsel(d,n,8,1,e,T,0,0,False))
 return upper(tab)
def shortaxes(V,t,b0):
 E,b,L,d,I,nx,ny=V;rr,F,s,k,h,q,dp,l,B,N,c,u,f,i,Y,yh,Z,C,J,gp,gq=I;X=(rr<4).astype(int);p=(rr==0).astype(int);k0=t-b0
 sz=14-h+t-2*f;sa=(sz==1).astype(int);sb=(sz==2).astype(int);s0=(sz==0).astype(int);small=sa+sb
 # All statements used here need t>=5; N_O then has >=3 points for any footprint at distance<=2 from F.
 assert t>=5
 ex=14-h-c-f+i;mask=np.ones(len(rr),dtype=bool)
 if k0==1:
  mask &= ~((X==1)&(p==0)&(small==1)&((c-i!=0)|(f-i!=k0)))
  mask &= ~((X==1)&(p==0)&(s0==0)&(ex+b0-i+2*k0<4))
 # Y plus additional neighbor sites contains genuine 9 minus / 2 plus for each independent pair g_p,g_x.
 if k0:
  mask &= ~((X==1)&(p==0)&(s0==0)&(36+t+k0+ex<44))
 else:mask &= ~((X==1)&(p==0)&(s0==0)&(36+t+ex<42))
 ids=np.flatnonzero(mask);sp=np.arange(len(rr),E.shape[1]);ind=np.r_[ids,sp];tbl=[(X*s0,1),(X*(3*sa+sb),3),(X*small*(b0-i),b0),(X*small*(k0-f+i),k0),(X*small*(c-i),k0),(X*small*ex,63-t-k0)]
 K=csr_matrix(np.array([np.r_[w[ids],np.zeros(nx+ny,int)]for w,_ in tbl]));return E[:,ind],b,vstack([L[:,ind],K],format='csr'),np.r_[d,[m for _,m in tbl]],tuple(v[ids]for v in I),nx,ny
NATIVE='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'
def check_native():
 global erange
 g42['J']=0;sa=g42['admissible'](36,7);assert min(v[0]for v in sa)>=107 and max(v[2]for v in sa)<=15 and all(t<=e-107 for e,m,t in sa)
 tab={}
 for e in range(107,127):
  if e==125:continue
  erange=[e]
  for T in range(min(15,e-107)+1):
   for _,M,c,o in both(36,7,T,32):
    if walkcut(36,7,e,T,M,c):tab[e,T,M]=max(tab.get((e,T,M),-1),o-3*T)
 actual=sorted([*k,o]for k,o in tab.items());assert actual==unpack(NATIVE);print('PASS rebuilt native (e,T,M) entries',len(actual),flush=True)
def pricecheck(w,n0,pack):
 E,b,L,d=w[:4];A=vstack([E,-L],format='csr',dtype=np.int64);v=np.r_[b,-d].astype(np.int64);ne=len(b);N=len(v);es,ea,di=unpack(pack);assert type(es)is type(ea)is int and min(es,ea)>=0
 y=np.zeros(len(v),dtype=np.int64)
 for j,z in di:
  assert type(j)is int and type(z)is int and z and 0<=j<N and not y[j];y[j]=z
 assert N*max(abs(int(z))for z in y)*max(int(abs(A).max()),int(abs(v).max()))+101*es+4000*ea<2**63
 h=y@A;m=int(y@v)-101*es-4000*ea
 assert min(y[ne:],default=0)>=0 and max(h[:n0])<=es and max(h[n0:])<=ea and m>0
 return A.shape[1],m

def trial(t,b0,a):
 global DSTAB
 met=[];seen=set();db=json.loads((Path(__file__).parent/f"prices-{t}_{b0}_{a}.json").read_text())
 assert (t,b0,a) in ((5,4,0),(5,4,1),(6,5,1),(7,6,1))
 k0=t-b0;j=int(k0!=0);n=36+t+k0;i0=107;minex=107;nu0=7-t
 eps=g42['edgeCap'](n,a);f0=99-n+minex+3*b0+29*k0-3*k0*k0 if k0 else 99-n
 x0=unpack(NATIVE);x=upper([v for v in x0 if v[1]>=max(nu0,0) and 14*(126-v[0])+50+14*a-28*(7-t)>=28]);minex=min(v[0]for v in x);f0=99-n+minex+3*b0+29*k0-3*k0*k0 if k0 else 99-n;y=ygenNX(n,7+j,j,a,minex+3*(t+k0),f0);DSTAB=deltastat(t,b0,a,minex);print('DSTAT',len(DSTAB),flush=True);print('NYX',t,b0,a,len(x),len(y),flush=True)
 for de in (0,1):
  if nu0+de<0:continue
  if b0>0 and a==-1 and de==1:continue
  for bp in ([0]if a==1 else[2,3]if a==-1 else[0,1,2]):
   uq=bp+4*a+2-b0
   if not 0<=uq<=14-t-bp:continue
   gain=t+k0-2*de;yy=upper([w for w in y if w[1]>=max(7,nu0+de+gain) and w[0]>=minex+3*(t+k0)+de]);xx=upper([v for v in x if v[1]>=max(0,nu0+de) and v[1]<=max(w[1]for w in yy)-gain and v[0]+3*(t+k0)+de<=max(w[0]for w in yy)])
   V=anti(t,a,b0,de,max(z[1]for z in yy),0,yy,xx,bp)
   if V is None:print('EMPTY',t,b0,a,de,bp,flush=True);continue
   V=shortaxes(V,t,b0);w=motifs(V,xx,yy);ky=f'{t}/{b0}/{a}/{de}/{bp}';met.append(pricecheck(w,V[0].shape[1],db[ky]));seen.add(ky);print('exact',ky,met[-1],flush=True)
 assert seen==set(db)and len(db)==2
 print('PASS selected r7 singleton shore exchange',t,b0,a,len(met),sum(w[0]for w in met),min(w[1]for w in met),flush=True)
if __name__=='__main__':
 if sys.argv[3]=='--native':check_native()
 else:trial(*map(int,sys.argv[3:6]))
