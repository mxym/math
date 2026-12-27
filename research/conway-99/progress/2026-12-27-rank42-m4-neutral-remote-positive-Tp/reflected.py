from itertools import combinations,product
def cone(key,datum,which=(9,10)):
 import numpy as np
 from scipy.sparse import csr_matrix,coo_matrix,vstack
 sg,Y,W=datum;sr,loc,Kq,di,cc,dj=key;loc=set(loc);P={1,2,5,6,9,10};vp={5,6,7};tp={0,3,4};p=0;allset=set(range(15));C=[{0,5,7},{0,6,7}];F=[{1,2,3},{1,2,4}];vals=[]
 def mask(S):return sum(1<<v for v in S)
 pm,vm,tm,um,cm,fm,xm=map(mask,(P,vp,tp,loc,{11,12},{13,14},range(11)))
 neg={i for i in range(15)if sg[i]<0};nm=mask(neg);rrng=range(15)
 def co(who,g):
  force=Y[who]if who!=-1 else 0;omit=(W[who]|(1<<who))if who!=-1 else(cm|fm)if g==0 else 0
  caps=[Y[i]|1<<i for i in rrng if i!=who]
  conf=[0]*15
  for i,j in combinations(rrng,2):
   nc=(Y[i]&Y[j]).bit_count()-int(who>=0 and Y[who]>>i&1 and Y[who]>>j&1);e=Y[i]>>j&1
   if nc==2-e:conf[i]|=1<<j;conf[j]|=1<<i
  if any((force&q).bit_count()>2 for q in caps):return
  if any(force>>i&1 and(force&conf[i])for i in rrng):return
  ban=omit|force
  for i in rrng:
   if force>>i&1:ban|=conf[i]
  def rec(m,avail):
   if not avail:yield m;return
   a=avail&-avail;i=a.bit_length()-1;rem=avail^a;yield from rec(m,rem)
   mx=m|a
   if all((mx&q).bit_count()<=2 for q in caps if a&q):yield from rec(mx,rem&~conf[i])
  yield from rec(force,((1<<15)-1)&~ban)
 # category g: physical 0, ordinary C=1,F=2,ordinary other=3; all C and F disjoint.
 for who,g in [(j,0 if j<11 else 1 if j<13 else 2)for j in rrng]+[(-1,g)for g in range(4)]:
  X=g==0;O=not X;CC=g==1;FF=g==2
  for m in co(who,g):
   has=lambda x:(m>>x)&1
   ap=has(0);qc=has(8);bb=(m&pm).bit_count();np0=(m&pm&um).bit_count()
   if O and ap!=CC:continue
   if who==-1 and X and bb>0 and False:continue
   if who==0 and(bb,np0,qc)!=(3,3,1):continue
   n0=(m&nm).bit_count();c0=(m&cm).bit_count();f0=(m&fm).bit_count();mmu=(m&um).bit_count()
   if who!=0 and ap+c0+mmu>2:continue
   if who==-1 and X and ap and c0:continue
   # All s positives named. p and q are the only negative-negative edge.
   ss=(sg[who],)if who!=-1 else(-1,0)if X else(-1,)if FF else(0,)
   for s0 in ss:
    nn=bb+4*s0+2
    if s0==1 and bb or s0==0 and bb>2 or s0==-1 and(bb!=3 if who in(0,8)else bb!=2):continue
    if nn<n0 or nn>14-bb or nn>n0+17-len(neg)-int(who==-1 and s0==-1):continue
    if s0==-1 and who not in(0,8) and(ap or qc):continue
    # s(U/V) known; all physical s-negative cannot be T-negative (only F1,F2 do both).
    t0=1 if who in tp else 0 if who in(1,2) else -1 if s0==1 or who in(13,14) else 0 if s0==-1 else 2
    v0=1 if who in vp else -1 if who in(0,11,12) else 0 if ap else 2
    ntp=(m&tm).bit_count();nvp=(m&vm).bit_count()
    for t,w in product((-1,0)if t0==2 else[t0],(-1,0)if v0==2 else[v0]):
     if t==1 and ntp or w==1 and nvp:continue
     if O and(t>0 or w>0):continue
     if who!=0 and O and(w!=-1 and(has(5)or has(6))or t!=-1 and(has(3)or has(4))):continue
     if who not in(11,12)and O and(w==-1)and not(has(5)or has(6)or has(7)):continue # true V-negative outside p arms requires R if both U missed by matched footprint Gram
     if CC and (w==-1)!=(who in(11,12)):continue
     if FF and (t==-1)!=(who in(13,14)):continue
     dv=lambda j:3*int(who==j)-has(j)
     natives=[t-dv(4),t-dv(3),w-dv(6),w-dv(5),sum(dv(i)for i in(1,2,3,4))-s0-t]
     sm=dv(0)+dv(7)+dv(5)+dv(6)-w
     if min(natives)<(-2 if X else -1)or max(natives)>(1 if X else 0):continue
     if who>=0 and X and who==0 and natives!=[1,1,0,0,sr]:continue
     # -2 at the known twin tips is unique, for each of the first four native fields.
     if any((a==-2)!=(who==j)for a,j in zip(natives[:4],(4,3,6,5))):continue
     if any(j in P and who==j and a==1 and j!=pi for a,pi in zip(natives[:2],(1,2))for j in P):continue
     for sig in (range(-2,3 if who==1 else 2)if X else[-1]if CC else[0]if FF else[-1,0]):
      vv=sm-sig
      if vv<(-2 if X else-1)or vv>(1 if X else 0):continue
      if O and CC and vv!=-int(who in(11,12)):continue
      if who==0 and(sig,vv)!=(1,1):continue
      if who>=0 and who in(5,6,7)and (sig,vv)!=({5:(1,0),6:(0,1),7:(1,1)}[who]):continue
      mir=[s0+natives[0]-dv(1),s0+natives[1]-dv(2)]
      if min(mir)<-2 or max(mir)>1 or O and min(mir)<-1:continue
      for c in ((4,)if who==0 else(2,)if who==7 else(1,)if who in(5,6)else(0,)if CC else range(c0,min(2-ap,1 if X else 2)+1)):
       if c<c0 or c>c0+2 or who!=0 and 2-ap-c<mmu:continue
       umem=10 if who==0 else 2-ap-c
       for f in ((4,)if who==1 else(2,)if who==2 else(1,)if who in(3,4)else(0,)if FF else range(f0,min(1 if X else 2,nn,f0+2)+1)):
        if f<f0 or f>f0+2 or f>nn or nn-f<n0-f0:continue
        if O and CC and f>2 or X and s0==-1 and f:continue
        # The two other F physical triples (z,a,b). Their positive rare endpoints are different from v and each other; no private b in the marked pair reappears.
        vals.append((who,g,m,s0,bb,nn,t,w,sig,vv,c,f,umem,*natives,*mir))
 if not vals:return

 if sr!=0:raise ValueError('only zero remote T(p)=+ subcase')
 a3,a4=which[:2];zb=which[2]
 aa=(a3,a4); positive={1,2,5,6,9,10};labels=(5,6,3,4,7,1,2)
 out=[]
 for row in vals:
  wi,g,ma,s0,nP,nN,t0,w0,dz,dv,c,f,u,*nvv=row;x=g==0; cc=g==1;ff=g==2;ap=ma&1
  adj=lambda j:ma>>j&1
  if wi in positive and f!={1:4,2:2,a3:1,a4:1}.get(wi,0):continue
  if x and ap and c==1 and wi not in(5,6)and (dz+dv!=-1 or dv not in(-2,-1)):continue
  # The only -2 of a physical native, even if cost eight, and its two other outside positives.
  kj=[*nvv[:5],dz,dv]
  if sum(z==-2 for z in kj)>1:continue
  if -2 in kj:
   jj=labels[kj.index(-2)]
   if any(z<0 and Y[jj]>>q&1 for q,z in zip(labels,kj)):continue
   pos=[q for q,z in zip(labels,kj) if z==1 and W[jj]>>q&1]
   if len(pos)>2+(wi==1):continue
   if wi!=1 and any(Y[k]>>l&1 for k,l in combinations(pos,2)):continue
  cc34=c-((ma>>11)&1)-((ma>>12)&1);ff34=f-((ma>>13)&1)-((ma>>14)&1)
  ciopt=(1,0)if cc and wi==-1 else(0,)
  fiopt=(adj(a3),)if ff and wi==-1 else(0,)
  if ff and wi==-1 and adj(a3)+adj(a4)!=1:continue
  if cc and wi==-1 and a3 in(5,6):ciopt=(adj(a3-2),)
  for ci,fi,c3,f3 in product(ciopt,fiopt,range(max(0,cc34-1),min(1,cc34)+1),range(max(0,ff34-1),min(1,ff34)+1)):
   if cc and c3 or ff and f3:continue
   if cc and wi==-1 and a3 in(5,6)and ci!=int(nvv[a3-5]==-1):continue # C_h=f(F_h), force both on exact native marked station
   if cc and wi==-1 and a4 in(5,6)and 1-ci!=int(nvv[a4-5]==-1):continue
   c4=cc34-c3;f4=ff34-f3
   if x:
    ok=True
    for ai,ch,fh in ((a3,c3,f3),(a4,c4,f4)):
     if wi==0 and ch!=1 or wi in positive and fh!=int(wi in(1,ai)):ok=False
     if wi in(3,4,7)and fh and wi!=7:ok=False
     if ch and wi!=0 and not ap:
      if wi in(1,7):ok=False
      if ai in(5,6)and wi!=ai-2:ok=False
      if ai not in(5,6)and wi in(3,4):ok=False
     if ch and ap and wi!=0:
      if ai in(5,6):
       other=9-ai # 4 if ai5 else3
       if not(adj(other) and dv==-2 and dz==1 and t0==-1 and s0==0 and nvv[ai-5]==0):ok=False
     if wi==7 and fh and ai in(5,6):ok=False
    if not ok:continue

   dux=3*int(wi==5)-adj(5)+3*int(wi==6)-adj(6)
   hy=w0-s0 if zb==0 else w0+s0-dux
   if not -2<=hy<=1:continue
   for zz in ((3,)if wi==0 else(-int(cc),)if not x else (-1,)if ap and c else (0,)if c and not ap else range(-2,3 if wi==1 else 2)):
    if wi in (3,4)and zz!=zb:continue
    # ζ=(Δs-2·1)/7. At C/F arms ζ=-1/0 on their physical U/R. It agrees with d_p on all ordinary sites.
    km={**dict(zip(labels,kj)),0:s0}; ok=True; floorx=23 if wi==0 or not x else 31 if wi==1 else 29
    def graph(k,j):
     if k==j:return 0
     return 1 if Y[k]>>j&1 else 0 if W[k]>>j&1 else None
    if zz==-2:
     if c or any(not -1<=zt+sg[j]<=1 for j,zt in km.items()):continue
    if zz==2 and any(not -1<=zt-sg[j]<=1 for j,zt in km.items()):continue
    for yy in [1,2,5,6]:
     zz0=zz-km[yy]
     if abs(zz0)>2:ok=False;break
     if abs(zz0)==2 and floorx==29:
      sign=zz0//2;vk=[]
      for j,zt in km.items():
       ed=graph(j,yy)
       if ed is not None:vk.append(zt-sign*(sg[j]-3*int(j==yy)+ed))
      if any(vv<(-2 if floorx==29 else -1)or vv>1 for vv in vk)or vk.count(-2)>1:ok=False;break
    if not ok:continue
    out.append((*row,ci,fi,c3,f3,zz,hy))
 vals=out
 if not vals:return
 # Actual matched ordinary signatures with the native formula. The two other C,F may be permuted with their own two mates, but only their group is tested.
 v=np.asarray(vals,np.int32);del vals;I=v[:,0];M=v[:,2];gs=v[:,1]
 lhs=[];rhs=[];ks=set()
 for q in range(len(I)):
  if gs[q]==0:lhs.append(None);rhs.append(None);continue
  ma=int(M[q]);wh=int(I[q]);t,w=int(v[q,6]),int(v[q,7])
  a=(1+wh-11 if wh in(11,12)else 3 if gs[q]==1 else 0,(ma>>11)&3,int(v[q,10]),*((ma&mask(z0)).bit_count()for z0 in C),*((ma>>j)&1 for j in(5,6,3,4,7,1,2)),w,t)
  b=(1+wh-13 if wh in(13,14)else 3 if gs[q]==2 else 0,(ma>>13)&3,int(v[q,11]),*((ma&mask(z0)).bit_count()for z0 in F),*(-int(z)for z in [*v[q,13:18],v[q,8],v[q,9]]),t,w)
  a+=tuple(map(int,v[q,[20,22]]));b+=tuple(map(int,v[q,[21,23]]));lhs.append(a);rhs.append(b);ks.add((a,b))
 take=[i for i,(a,b)in enumerate(zip(lhs,rhs))if a is None or (b,a)in ks]
 rows=[];cols=[];rv=[];dd={}
 for j,i in enumerate(take):
  a,b=lhs[i],rhs[i]
  if a is None or a==b:continue
  ky=(min(a,b),max(a,b));rows.append(dd.setdefault(ky,len(dd)));cols.append(j);rv.append(1 if a<b else-1)
 v=v[take];n=len(v);I=v[:,0];gg=v[:,1];M=v[:,2];s,B,N,t,w,sgz,sgv,c,f,u=v[:,3:13].T;nv=[*v[:,13:20].T];X=(gg==0).astype(np.int32);CO=(gg==1).astype(np.int32);FO=(gg==2).astype(np.int32)
 if min(np.sum(I==j)for j in range(15))<1:return
 idv=lambda j:(I==j).astype(np.int32);A=lambda j:(M>>j)&1
 RR=[];br=[]
 def eq(vv,bb=0):RR.append(csr_matrix(np.asarray(vv,np.int32)[None,:]));br.append(bb)
 eq(np.ones(n,np.int32),99);eq(X,36)
 for j in rrng:eq(idv(j),1)
 eq((s==-1)*N,2);eq(A(0)*(s==1),3);eq(s*t,-3);eq(s*nv[0],-5);eq(s*nv[1],-5);eq(s*nv[4],2);eq(s*nv[5],9);eq(s*nv[6],9)
 for j in range(7):eq(nv[j]*nv[j],29)
 eq(sgz**2,31);eq(sgv**2,29)
 # exact signed supports include the synthetic field overlaps drawn conditionally neither counted as extra minimum nor assumed negative locations.
 for i,org in enumerate((5,6,3,4,7,1,2)):
  aa=[*nv[:5],sgz,sgv]
  for j in range(i):eq(idv(org)*aa[j]-idv((5,6,3,4,7,1,2)[j])*aa[i])
 tpD=A(0)+A(3)+A(4);vpD=A(5)+A(6)+A(7)
 bas=[((s==1).astype(np.int32),B,6),((s==-1).astype(np.int32),N,17),((t==1).astype(np.int32),tpD,3),((w==1).astype(np.int32),vpD,3),((t==-1).astype(np.int32),tpD+4*t+4,25),((w==-1).astype(np.int32),vpD+4*w+4,25),(CO,c,4),(FO,f,4),(A(0)-CO,u,10)]
 bas +=[(xx,-4*xx-2,-11)for xx in [*nv,sgz,sgv]]
 ci,fi,c3,f3=v[:,20:24].T;c4=c-A(11)-A(12)-c3;f4=f-A(13)-A(14)-f3
 zz=v[:,24];bas.extend([(ci,c3,1),(fi,f3,1),(zz,-4*zz-2,-11)])
 for y in (5,6,3,4,7,1,2):
  nx={3:nv[2],4:nv[3],5:nv[0],6:nv[1],7:nv[4],1:sgz,2:sgv}[y];eq(s*nx-7*idv(y)*zz,2)
 # ordinary f maps C↔F, w=ζ−d_p vanishes there, and all F triples yield local zero sums
 eq(idv(3)*zz-idv(4)*zz)
 for j in rrng:
  v1=idv(j);d1=A(j);eq(d1,14)
  for z0 in range(j):eq(v1*A(z0)-idv(z0)*d1);eq(d1*A(z0)+v1*A(z0),2)
  for v2,d2,n2 in bas:eq(v1*d2-v2*d1);eq(d1*d2+v1*d2-12*v1*v2,2*n2)
 for z0,(v1,d1,m1)in enumerate(bas):
  eq(v1,m1);eq(d1,14*m1)
  for v2,d2,n2 in bas[:z0+1]:eq(v1*d2-v2*d1);eq(d1*d2+v1*d2-12*v1*v2,2*m1*n2)
 cv=[sum(idv(j)for j in v0)for v0 in C];fv=[sum(idv(j)for j in v0)for v0 in F];ca=[sum(A(j)for j in v0)for v0 in C];fa=[sum(A(j)for j in v0)for v0 in F]
 for i,j in product(range(2),repeat=2):
  for x,y,xx,yy in [(cv[i],ca[j],fv[i],fa[j]),(cv[i],fa[j],fv[i],ca[j])]:eq(x*y-xx*yy)
  eq(X*(ca[i]*ca[j]-fa[i]*fa[j]));eq(X*(ca[i]*fa[j]-fa[i]*ca[j]))
 # X incidence rows for all four paired footprints on the two shores
 cx=[A(11),A(12),c3,c4];fx=[A(13),A(14),f3,f4]
 for i,j in product(range(4),repeat=2):
  eq(X*(cx[i]*cx[j]-fx[i]*fx[j]));eq(X*(cx[i]*fx[j]-fx[i]*cx[j]))
 for i,(ch,fh,ai) in enumerate(zip(cx[2:],fx[2:],which)):
  uh=X*A(0)*ch;rh=X*(1-A(0)-idv(0))*ch;bh=X*fh*(1-idv(1)-idv(ai));eq(uh,1);eq(rh,1);eq(bh,1)
  eq(uh*s+rh*s+fh*X*A(0),1)
  if ai not in(5,6):eq(rh*idv(2)-bh*idv(7))
  # closed-star products on 4 arm elements; exact row of any nonp e_X column against its own physical triples
  for j in (3,4,5,6,7,1,2):
   ncj={3:nv[2],4:nv[3],5:nv[0],6:nv[1],7:nv[4],1:sgz,2:sgv}[j]
   # Delta S(C_h) = D S(F_h) and reverse
   eq(X*ch*ncj + X*fh*A(j)-3*idv(j)*fh)
   eq(X*fh*ncj + X*ch*A(j)-3*idv(j)*ch)
 if dd:RR.append(coo_matrix((np.array(rv,np.int32),(rows,cols)),shape=(len(dd),n)).tocsr());br.extend([0]*len(dd))

 from scipy.sparse import hstack,eye
 base=vstack(RR,format='csr');rhs=np.array(br,np.int32)
 leq=[(q0==-2).astype(np.int32) for q0 in [nv[4],nv[5],nv[6],sgz,sgv,v[:,25]]]
 # every named native and these mirrors has at most one doubled-negative; p,ordinary fields excluded as not needed. 
 m=len(leq);return vstack([hstack([base,csr_matrix((len(br),m),dtype=np.int32)]),hstack([csr_matrix(np.array(leq,np.int32)),eye(m,dtype=np.int32)])],format='csr'),np.r_[rhs,np.ones(m,np.int32)]
