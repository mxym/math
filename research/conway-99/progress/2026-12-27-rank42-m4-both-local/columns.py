from itertools import combinations,product
def cone(key,datum,which=1):
 import numpy as np
 from scipy.sparse import csr_matrix,coo_matrix,vstack
 sg,Y,W=datum;sr,loc,Kq,di,cc,dj,rg=key;loc=set(loc);P={1,2,5,6,9,10};vp={5,6,7};tp={3,4};p=0;allset=set(range(15));C=[{0,5,7},{0,6,7}];F=[{1,2,3},{1,2,4}];vals=[]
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
    t0=1 if who in tp else 0 if who in(1,2) else -1 if s0==1 or who in(13,14) else 3 if s0==-1 and X and who!=0 else 0 if s0==-1 else 2
    v0=1 if who in vp else -1 if who in(0,11,12) else 0 if ap else 2
    ntp=(m&tm).bit_count();nvp=(m&vm).bit_count()
    for t,w in product((-1,0)if t0==2 else(0,1)if t0==3 else[t0],(-1,0)if v0==2 else[v0]):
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
        if X and who in(3,4)and w!=0:continue
        if f<f0 or f>f0+2 or f>nn or nn-f<n0-f0:continue
        if O and CC and f>2 or X and s0==-1 and f:continue
        # The two other F physical triples (z,a,b). Their positive rare endpoints are different from v and each other; no private b in the marked pair reappears.
        for dy in ((0,)if t==1 or who in(3,4)or s0==-1 and who!=0 else(0,1)):
         if t==1 and (ntp or dy):continue
         vals.append((who,g,m,s0,bb,nn,t,w,sig,vv,c,f,umem,*natives,*mir,dy))
 if not vals:return
 # Actual matched ordinary signatures with the native formula. The two other C,F may be permuted with their own two mates, but only their group is tested.
 v=np.asarray(vals,np.int32);del vals;I=v[:,0];M=v[:,2];gs=v[:,1]
 lhs=[];rhs=[];ks=set()
 for q in range(len(I)):
  if gs[q]==0:lhs.append(None);rhs.append(None);continue
  ma=int(M[q]);wh=int(I[q]);t,w=int(v[q,6]),int(v[q,7])
  a=(1+wh-11 if wh in(11,12)else 3 if gs[q]==1 else 0,(ma>>11)&3,int(v[q,10]),*((ma&mask(z0)).bit_count()for z0 in C),*((ma>>j)&1 for j in(5,6,3,4,7,1,2)),w,t)
  b=(1+wh-13 if wh in(13,14)else 3 if gs[q]==2 else 0,(ma>>13)&3,int(v[q,11]),*((ma&mask(z0)).bit_count()for z0 in F),*(-int(z)for z in [*v[q,13:18],v[q,8],v[q,9]]),t,w)
  lhs.append(a);rhs.append(b);ks.add((a,b))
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
 dy=v[:,20];yy=(t==1).astype(np.int32)-idv(3)-idv(4);tpD=dy+A(3)+A(4);vpD=A(5)+A(6)+A(7)
 bas=[((s==1).astype(np.int32),B,6),((s==-1).astype(np.int32),N,17),((t==1).astype(np.int32),tpD,3),((w==1).astype(np.int32),vpD,3),((t==-1).astype(np.int32),tpD+4*t+4,25),((w==-1).astype(np.int32),vpD+4*w+4,25),(CO,c,4),(FO,f,4),(A(0)-CO,u,10)]
 bas +=[(yy,dy,1)]
 bas +=[(xx,-4*xx-2,-11)for xx in [*nv,sgz,sgv]]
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
 if dd:RR.append(coo_matrix((np.array(rv,np.int32),(rows,cols)),shape=(len(dd),n)).tocsr());br.extend([0]*len(dd))
 return vstack(RR,format='csr'),np.array(br,np.int32)
