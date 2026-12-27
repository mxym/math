from itertools import combinations_with_replacement as cwr,product
def roots14(m,qt,w):
 for a in cwr(tuple(cwr((-1,0,1),2)),3):
  for c3,c4 in product(cwr((-1,0,1),m),cwr((-1,0,1),4-m)):
   pp=a+tuple((u,3)for u in c3)+tuple((u,4)for u in c4);sig=tuple(x for row in pp for x in row)
   if sig.count(-1)!=1 or sig.count(1)!=3 or (1,1)in pp:continue
   v=sig[sig.index(-1)^1]
   if (v>=3)!=(qt==2) or (v if v<3 else 0)!=w:continue
   yield sig

def signednear(A,R,e,T,m,sz,y,qtype,who,sg,tau,keep=False):
 US=shore40(A,R,e,T,m,sz,sg,tau)
 if not US:return
 G=v3system(A,US,e,T,m,sz,y,True)
 if not G:return
 E,b,L,d,vmap,nv=G;bs=US[4][vmap];cs=np.asarray(US[5],np.int32)[vmap];raw=np.asarray(A[-1],np.int32)[bs]
 # qtype=1(q's mate lies in U) or 2(q's mate lies in C). who=(sign of mate), C always neutral.
 if qtype==2 and who:return
 ii=[];fac=[]
 for j,(srow,uc)in enumerate(zip(raw,cs)):
  r,F,s,k,h,_,dp,l,B,N,c,u,f=map(int,srow);st,az,nf,nc,F3,C3=map(int,uc);p=r==0;UU=r in(1,2);C=r==5;ad=UU or C;H=0<r<4;X=r<4
  if s==-1 and UU and r!=qtype:continue
  q=UU and s==-1;pu=UU and s==1;pr=H and not UU and s==1
  if m==2:
   if nv[j]!=nf+c-nc or st and(r!=3 or c!=2 or u)or UU and az:continue
   if F3 and c<1:continue
   if sz==0 and(F3 and(c!=nc or B!=2) or st and B!=2 or s==1 and az and nf!=1):continue
  for aq in ((1,)if p else(0,)if q or s==-1 and not p else(0,1)):
   if aq>N-f or aq>u or q and N!=1:continue
   if UU or C:
    if aq and((qtype==2)!=C or s!=who):continue
    if aq and C and sz==1 and st:continue
   for np0 in ((3,)if p else (who,)if q else range(min(B,u-aq,2)+1)):
    if np0>B or np0+aq>u or B-np0>k-u:continue
    nr=N-f-aq-int(ad);pr=B-np0;rr0=k-u-pr-nr
    if nr<0 or nr>11 or not 0<=rr0<=11:continue
    if np0 and s==1 or ad and np0>1 or B-np0>3:continue
    if m==2 and sz==0 and F3 and np0!=u:continue
    # each q common path in N(p) is its single mate, selected among U or C; each negative F site sees none of those negative endpoints.
    ii.append(j);fac.append((np0,aq))
 if not ii:return
 ix=np.asarray(ii);bu,aq=np.asarray(fac,np.int32).T;r,F,s,k,h,_,dp,l,B,N,c,u,f=raw[ix].T;st,az,nf,nc,F3,C3=cs[ix].T
 p=(r==0).astype(np.int32);UU=((r==1)|(r==2)).astype(np.int32);H=((r>0)&(r<4)).astype(np.int32);X=H+p;C=(r==5).astype(np.int32);P=(s==1).astype(np.int32);Q=(s==-1).astype(np.int32);q=UU*Q;V3=(1-X)*(k==3);ad=UU+C
 RR=[];bb=[];star=[(X,h,36),(UU,u,10),(C,c,4),(F,f,4),(p,ad,1),(P,B,6),(Q,N,17),(st,az,1),(F3,nf,m),(C3,nc,m),(V3,nv[ix],y)]
 for x,cx,nx in [(q,aq,1),(UU*P,bu,3),(P*(1-UU),B-bu,3)]:
  RR.extend([x,cx]);bb.extend([nx,14*nx])
  for zz,dz,nz in star+[(x,cx,nx)]:
   RR.extend([x*dz-zz*cx,cx*dz+x*dz-12*x*zz]);bb.extend([0,2*nx*nz])
  star.append((x,cx,nx))
 K=vstack([E[:,ix],csr_matrix(np.asarray(RR,np.int32))],format='csr'),np.r_[b,bb],L[:,ix],d
 return (*K,bs[ix],cs[ix],np.asarray(fac,np.int32))if keep else K

from itertools import combinations,product
from collections import Counter
def physA(A,S,m,sz,tau,ends):
 E,b,L,d,si,co,fac=S;raw=np.asarray(A[-1],np.int32)[si];N=99;pp=14;Cix=[i for i,v in enumerate(ends)if v>=3];C3=Cix[:m];C4=Cix[m:];uix=[i^1 for i in Cix];locP=[i for i,v in enumerate(ends)if v==1];q=ends.index(-1)
 spots=[(i^1,)for i in range(14)]+[tuple(range(14))]+[k for k in combinations(range(14),2)if (k[0]^1)!=k[1]]
 bits=lambda n:[j for j in range(4)if n>>j&1]
 lis={};pcs=[]
 for ip,nei in enumerate(spots):
  cm=sum(1<<k for k,v in enumerate(Cix)if v in nei);nc=(cm&((1<<m)-1)).bit_count();ca=cm.bit_count();u=len(nei)-ca;ap=int(q in nei);bu=sum(x in nei for x in locP)
  rt=[(0,-1)]if ip==pp else [(5,0)]if ip in Cix else [(2 if (ip^1)in Cix else 1,ends[ip])]if ip<14 else [(3,-1),(3,0),(3,1),(6,-1),(7,0)]
  for rr,ss in rt:lis.setdefault((rr,ss,ca,u,nc,bu,ap),[]).append(ip)
  pcs.append([int(j in nei)for j in range(14)]+[int(ip<14)])
 raws=[];positions=[];fm0=[];fi0=[]
 masklist={(s,n):[u for u in range(16)if u.bit_count()==s and (u&((1<<m)-1)).bit_count()==n]for s in range(5)for n in range(m+1)}
 for ix,((r,F,s,k,h,lb,dp,l,B,N,c,u,f),kk,fac0)in enumerate(zip(raw,co,fac)):
  r,F,s,k,h,_,_,_,B,N,c,u,f=map(int,raw[ix]);st,az,nf,nc,F3,C30=map(int,kk);bu,aq=map(int,fac0)
  po=lis.get((r,s,c,u,nc,bu,aq),())
  if not po:continue
  if m==2 and ((F and u>1) or (F3 and bu>1) or (st and r!=3)):continue
  if sz==1 and 0<r<4 and s==0 and not az and B<nf:continue
  for ip in po:
   if int(ip in C3)!=C30:continue
   if m==2 and (ip==spots.index(tuple(C4)))!=bool(st):continue
   if st and any(v in spots[ip]for v in locP):continue
   if az and not B:continue
   for fm in masklist.get((f,nf),()):
    for fi in (range(m)if F3 else range(m,4)if F else [-1]):
     if fi>=0:
      su=ends[uix[fi]]
      if (fi<m or m==2)and 1-u-su-int(fi>=m) not in(-1,0,1):continue
     raws.append(ix);positions.append(ip);fm0.append(fm);fi0.append(fi)
 if not raws:return
 jj=np.array(raws,np.int32);ip=np.array(positions,np.int32);fm0=np.asarray(fm0,np.int32);fi0=np.asarray(fi0,np.int32)
 r,F,s,k,h,lb,dp,l,B,N,c,u,f=raw[jj].T;st,az,nf,nc,F3,C30=np.asarray(co,np.int32)[jj].T;bu,aq=np.asarray(fac,np.int32)[jj].T
 pc=np.array(pcs,np.int32);I=(r<4).astype(np.int32);R=(r==3).astype(np.int32);U=((r==1)|(r==2)).astype(np.int32);C=(r==5).astype(np.int32);O=1-I;X=I;H=I*(r!=0);Q=(s==-1).astype(np.int32);P=(s==1).astype(np.int32);p=(ip==pp).astype(np.int32)
 gmask=[((fm0>>j)&1).astype(np.int32)for j in range(4)];fc=[(fi0==j).astype(np.int32)for j in range(4)];cc=[(ip==j).astype(np.int32)for j in Cix];ac=[pc[ip,j]for j in Cix]
 rows=[];bb=[];lo=[];dd=[]
 def eq(v,y):rows.append(csr_matrix(np.asarray(v,np.int32)[None,:]));bb.append(y)
 def le(v,y):lo.append(csr_matrix(np.asarray(v,np.int32)[None,:]));dd.append(y)
 for i in range(99):eq(ip==i,1)
 # physical singleton and neighborhood profiles
 base=[(I,h,36),(P,B,6),(Q,N,17),(st,az,1),(U,u,10),(C,c,4),(F,f,4),(p,pc[ip,14],1),(F3,nf,m),(C30,nc,m)]
 flags=[((ip==j).astype(np.int32),pc[ip,j],1)for j in range(14)]
 flags.extend((fc[j],gmask[j],1)for j in range(4))
 for j,(x,ax,num)in enumerate(flags):
  eq(x,1);eq(ax,14)
  for z,dz,nz in base+flags[:j+1]:
   eq(x*dz-z*ax,0);eq(ax*dz+x*dz-12*x*z,2*nz)
 # quantitative one- and two-sided f identities for known C,F markers
 for i in range(4):
  ci,fi=ac[i],gmask[i];eq(X*(ci-fi)*h,0)
  for j in range(i+1):
   cj,fj=ac[j],gmask[j];eq(X*(ci*cj-fi*fj),0)
   if i!=j:eq(X*(ci*fj-fi*cj),0)
  if i<m or m==2:
   degR=R*ci*(1-st);su=ends[uix[i]]
   for sv in (-1,0,1):
    # C_i sees p and one U_i, one physical R_i/D_i; for high C4 add the remote z+. f(C_i)=c(F_i)=2-u(F_i).
    eq(degR*(s==sv)-fc[i]*(1-u-su-int(i>=m)==sv),0)
 # all 63 ordinary sites paired, preserving each adjacency to the complete four C/F markers up to swap.
 G=0;syms={};ar=[];cl=[];wt=[]
 for ix in np.flatnonzero(O):
  a=tuple([int(ip[ix]==z)for z in Cix]+[int(pc[ip[ix],v])for v in Cix]);b0=tuple([int(fi0[ix]==j)for j in range(4)]+[(int(fm0[ix])>>j)&1 for j in range(4)])
  if a==b0:continue
  ky=(int(h[ix]),min(a,b0),max(a,b0));idx=syms.setdefault(ky,len(syms));ar.append(idx);cl.append(ix);wt.append(1 if a<b0 else -1)
 if ar:
  from scipy.sparse import coo_matrix
  rows.append(coo_matrix((np.asarray(wt,np.int32),(ar,cl)),shape=(len(syms),len(jj))).tocsr());bb.extend([0]*len(syms))
 Ex=vstack([E[:,jj],*rows],format='csr');bbx=np.r_[b,bb];comp=sum(ac[j]<<j for j in range(4));return (Ex,bbx,L[:,jj],d),(ip,fm0,fi0,comp,R,st,s,ends,Cix,uix,az,bu,u,I,h,X,F3)
def hotSelect(W,xx,nu,tab=None):
 (E,b,L,d),(ip,fm,fi,cm,R,st,s,ends,C,u0,az,bu,u,X,h,XX,F3)=W
 keep=np.ones(len(ip),bool);sU=[ends[i]for i in u0]
 for j in range(2):
  cj=((cm>>(2+j))&1).astype(bool);D=(R>0)&cj&(st==0)
  keep&=~(D&(az!=(j in xx)));keep&=~((X==0)&(az>0)&cj&(j in xx))
  fj=((fm>>j)&1).astype(bool);priv=(X>0)&fj&(s==0)
  keep&=~(priv&(az!=nu[j]));keep&=~((X==0)&fj&(az>0)&(nu[j]==1))
  if nu[j]:keep&=~((fi==j)&(u>0)&(bu==0))
 return E[:,keep],b,L[:,keep],d
