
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
     if gq<0 or gp+gq>u[row] or u[row]-gp-gq>10-2*bp-4*a-2+b-int(rr[row]in(1,2)and s[row]==0):continue
     if rr[row]!=0 and B[row]-gp-ad*int(a==1)+N[row]-f[row]-gq>h[row]-u[row]-ad:continue
     if rr[row]!=0 and (B[row]-gp-ad*int(a==1)>6-bp-int(a==1) or N[row]-f[row]-gq>13-(bp+4*a+2-b)):continue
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
 for zz,dd,nn in [(I,i,b),(Y,yh,n),(U*P,gp,bp),(U*Q,gq,bp+4*a+2-b),(U*(1-P-Q),u-gp-gq,10-2*bp-4*a-2+b)]:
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




def tbl():
 d=g42['ref'];d['J']=0;d['offset']=1;q=[];g42['J']=0;caps={}
 for e,m,t in g42['admissible'](40,7):caps[e]=max(caps.get(e,-1),t)
 for t in range(7,1+max(caps[e]for e in range(129,138))):
  d['erange']=[e for e in range(129,138)if t<=caps[e] and 2*e-92<=7*25+3*(t-7)]
  by={}
  for e,m,c,r in d['both'](40,7,t,32):
   if d['walkcut'](40,7,e,t,m,c):by[e,m]=max(by.get((e,m),-1),r-3*t)
  q.extend((e,t,m,o)for (e,m),o in sorted(by.items()))
 return q

def plus(V,xx,yy,level=1):
 E,b,L,d,info,nx,ny=V;rr,F,s,k,h,q,dp,l,B,N,c,u,f,i,Y,yh,Z,C,I,gp,gq=info;X=(rr<4).astype(int);p=(rr==0).astype(int);U=((rr==1)|(rr==2)).astype(int);P=(s==1).astype(int);Q=(s==-1).astype(int);R=(rr==3).astype(int);W=1-Y
 orig=[(U,u)]if level==0 else[(U*Q,gq),(U*(1-Q),u-gq)]
 def gr(Ix,dIx,S,ds):return S*(1-p)*(h-2+c)*dIx-Ix*(ds-1)*(ds-2)
 OX=np.array([w[3]for w in xx]);OY=np.array([w[3]for w in yy]);rows=[]
 for flag in range(1<<len(orig)):
  bX=(1-X)*(u==2)+R*(u==1);bY=W.copy()
  for j,(z,dz) in enumerate(orig):
   if flag>>j&1:bX=bX+gr(z,dz,X,h);bY=bY+gr(z,dz,Y,yh)
  rows.append(np.r_[bX,-OX,np.zeros(ny,int)])
  for v in (bY,bY+gr(C,c,Y,yh)):rows.append(np.r_[v,np.zeros(nx,int),-OY])
 L=vstack([L,csr_matrix(np.asarray(rows,np.int32))],format='csr');return E,b,L,np.r_[d,np.zeros(len(rows),int)]
import base64,zlib,json,itertools
def ppack(v):return base64.b64encode(zlib.compress(json.dumps(v,separators=(',',':')).encode(),9)).decode()
def pcheck(V,sy):
 E,b,L,d=V[:4];nx,ny=V[-2:] if len(V)>4 else (0,0)
 E=vstack([csr_matrix(np.ones((1,E.shape[1]),np.int32)),E],format='csr');b=np.r_[101,b]
 A=vstack([E,-L],format='csr',dtype=np.int64);rhs=np.r_[b,-d].astype(np.int64);ne=len(b);m=len(rhs);y=np.zeros(m,np.int64)
 for k,z in sy:
  assert type(k)is int and type(z)is int and 0<=k<len(y) and z and not y[k];y[k]=z
 assert len(y)*max(1,max(abs(int(k))for k in y))*max(int(abs(A).max()),int(abs(rhs).max()))<2**63
 assert min(y[ne:],default=0)>=0 and max(y@A)<=0 and y@rhs>0
 return A.shape[1],int(y@rhs)

def run():
 x=Xs(1);y=tbl();assert len(x)==607 and len(y)==3976 and g42['edgeCap'](40,1)==137
 db=json.loads((Path(__file__).parent/'prices.json').read_text());assert set(db)=={'0','1'};met=[]
 for de in (0,1):
  yy=[w for w in y if w[0]>=129+de];xx=[w for w in x if w[1]>=3+de and w[0]+12+de<=max(z[0]for z in yy)]
  V=anti(4,1,4,de,max(w[1]for w in yy),0,yy,xx,0);W=plus(V,xx,yy);met.append(pcheck(W,unpack(db[str(de)])))
 print('PASS invariant positive shore t4',len(x),len(y),met,'total columns',sum(z[0] for z in met),'min strict RHS',min(z[1]for z in met))
if __name__=='__main__':run()
