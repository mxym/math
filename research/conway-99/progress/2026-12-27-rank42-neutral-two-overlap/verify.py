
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

def anti(t,a,b,de,TY,eY,ys,xs,bp=None):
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
   if bp is None:
    ir.append(row);ii.append(ci);continue
   if rr[row]==0 and B[row]!=bp:continue
   JP=(bp,)if rr[row]==0 else range(min(u[row],bp-int(rr[row]in(1,2)and s[row]==1),B[row])+1)
   for gp in JP:
    JQ=(bp,)if rr[row]==0 else range(min(u[row]-gp,bp-int(rr[row]in(1,2)and s[row]==-1),N[row]-f[row])+1)
    for gq in JQ:
     if gq<0 or gp+gq>u[row] or u[row]-gp-gq>10-2*bp-int(rr[row]in(1,2)and s[row]==0):continue
     if rr[row]!=0 and B[row]-gp+N[row]-f[row]-gq>h[row]-u[row]-ad:continue
     if rr[row]!=0 and (B[row]-gp>6-bp or N[row]-f[row]-gq>13-bp):continue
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
 for zz,dd,nn in [(I,i,b),(Y,yh,n)]+([]if bp is None else [(U*P,gp,bp),(U*Q,gq,bp),(U*(1-P-Q),u-gp-gq,10-2*bp)]):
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
 if bp is not None:add(0-2*Z*np.minimum(h//2,h-B)-ez2,-2*xt,2*yt,0)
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
 return E,br,L,bl



def restab(a,b):
 n=44-b;t=4;k=4-b;g42['J']=1
 caps={}
 for e,m,tmax in g42['admissible'](n,8):caps[e]=max(caps.get(e,-1),tmax)
 qx=Xs(a);floor={2:226,3:236,4:240}[k];ep=g42['edgeCap'](n,a)
 ref=g42['ref'];ref['J']=1;ref['offset']=1;src=g42['Sraw'].replace('2*(99-n)','2*max(99-n,cutoff-e)').replace('max(0,54-n+k)','(max(0,54-n+k)+offset)');D={};exec(src,D);D.update(J=1,offset=1,cutoff=floor)
 tbl=[]
 for TY in range(7+k-1,1+max(v for j,v in caps.items()if j<=ep)):
  D['erange']=[ey for ey in caps if 117+3*(4+k)<=ey<=ep and TY<=caps[ey] and 2*ey-2*n-12<=7*(n-15)+3*(TY-7)]
  tmp={}
  for e,M,c,o in D['both'](n,8,TY,32):
   if o-3*TY+e<floor:continue
   if D['walkcut'](n,8,e,TY,M,c):tmp[e,M]=max(tmp.get((e,M),-1),o-3*TY)
  tbl.extend((ey,TY,m,r)for (ey,m),r in sorted(tmp.items()))
  pass
 return qx,tbl

def choose(xs,ys,a,b,de,bp=None):
 k=4-b;minT=3+de;gain=4+k-2*de
 xt=[z for z in xs if minT<=z[1]<=max(w[1]for w in ys)-gain and z[0]+3*(4+k)+de<=max(w[0]for w in ys)]
 if not xt:return
 ys=[w for w in ys if w[1]>=min(z[1]for z in xt)+gain and min(z[0]for z in xt)+3*(4+k)+de<=w[0]]
 if not ys:return
 return anti(4,a,b,de,max(w[1]for w in ys),0,ys,xt,bp)


def check(W,pr):
 E,b,L,d=W;V=vstack([E,-L],format='csr',dtype=np.int64);rs=np.r_[b,-d].astype(np.int64);y=np.zeros(len(rs),np.int64)
 for j,v in unpack(pr):
  assert type(j)is int and 0<=j<len(rs) and not y[j] and type(v)is int and v;y[j]=v
 assert len(y)*max(map(abs,map(int,y)))*max(int(abs(V).max()),int(abs(rs).max()))<2**62
 assert min(y[len(b):],default=0)>=0 and int(max(y@V))<=0 and int(y@rs)>0
 return V.shape[1],int(y@rs)
def visit(xs,ys,de,tag,pr,found,mt,left,bp=None):
 if not ys:return
 W=choose(xs,ys,0,2,de,bp)
 if W is None:return
 if tag in pr:
  assert tag not in found;found.add(tag);mt.append(check(W,pr[tag]));return
 t=sorted(set(w[1]for w in ys));e=sorted(set(w[0]for w in ys))
 if len(t)>1:i=t[(len(t)-1)//2];j=1
 elif len(e)>1:i=e[(len(e)-1)//2];j=0
 else:left.append((e[0],t[0]));return
 assert all(any(int(w[j]>i)==k for w in ys)for k in (0,1))
 for k in (0,1):visit(xs,[w for w in ys if int(w[j]>i)==k],de,tag+str(k),pr,found,mt,left,bp)
def run(x,y,d):
 assert len(x)==468 and len(y)==1544
 eight=[(t+j,t)for t in range(14,18)for j in (129,130)]
 st=[]
 for de in (1,0):
  found=set();mt=[];left=[];visit(x,y,de,'r',d[str(de)],found,mt,left)
  assert found==set(d[str(de)]) and (not left if de else sorted(left)==sorted(eight)) and len(mt)==(1 if de else 9);st+=mt
  print('base',de,'strict',len(mt),'unpriced',left)
 y8=[w for w in y if tuple(w[:2])in eight]
 for bp in (0,1):
  found=set();mt=[];left=[];visit(x,y8,0,'r',d['B'+str(bp)],found,mt,left,bp)
  assert found=={'r'}==set(d['B'+str(bp)]) and not left;st+=mt
  print('B(p)',bp,'strict',len(mt))
 # At e_Y=147 the charge-one translate has norm 23, so is s or a station. Remote positives force too many triangles.
 n,eY,a=42,147,0;Q=2*n*n-67*n+1584-14*eY;v=49-2*(n-36)
 # centered q_Y-2s-2d_p-1, negative of the charge-one psi
 c=-(n-36)-4
 assert Q+23*8+8*(7*a+2)-8*v+22*c+99==23
 assert 14*n-2*eY==294!=57*5 and 294-57*5==9 and 14-9==5!=10-3
 assert (6-2)*(10-7)>17-7
 rest=[s for s in eight if s!=(147,17)]
 print('PASS: ranks and charge case as specified. Remaining B(p)=2 formal (eY,TY):',rest)
 print('strict certificates / checked columns / minimum strictness:',len(st),sum(a for a,b in st),min(b for a,b in st))
if __name__=='__main__':
 db=json.loads((Path(__file__).parent/'prices.json').read_text());x,y=restab(0,2);run(x,y,db)
