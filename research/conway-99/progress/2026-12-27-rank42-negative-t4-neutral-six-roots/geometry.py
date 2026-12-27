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

def richA(A,S,tau,neutralMates=False):
 E,b,L,d,ids,cs,fac=S;r,F,s,k,h,_,dp,l,B,N,c,u,f=np.asarray(A[-1],np.int32)[ids].T;st,az,nf,nc,F3,C3=cs.T
 H=((r>0)&(r<4)).astype(np.int32);O=(r>=4).astype(np.int32);P=(s==1).astype(np.int32);U=((r==1)|(r==2)).astype(np.int32);C=(r==5).astype(np.int32);C4=C-C3;F4=F-F3;dc=c-nc;nV=nf+dc
 g=np.ones(len(ids),bool);eq=[H*az*dc];bs=[tau-4];ls=[F4*az,P*az*(f-nf)+2*F4*az];ds=[6-tau,4]
 if neutralMates:ls.append(C4*(f>=2));ds.append(6-tau)
 if tau==6:g&=~((F4>0)&(az>0))&~((O>0)&(az>0)&(nV>0))
 # An H vertex adjacent to z and C4 is that edge's triangle partner; these vertices cannot be positive.
 g&=~((H>0)&(az>0)&(dc>0)&(P>0))
 return vstack([E,csr_matrix(np.asarray(eq,np.int32))],format='csr')[:,g],np.r_[b,bs],vstack([L,csr_matrix(np.asarray(ls,np.int32))],format='csr')[:,g],np.r_[d,ds],ids[g],cs[g],fac[g]

from itertools import combinations,combinations_with_replacement as cwr,permutations,product
from collections import Counter
def p2cases():
 # U endpoint values -1/0/+1, C3=3, C4=4. Exactly 3 U-U pairs and two C3/two C4 in U-C pairs.
 for w in cwr(tuple(cwr((-1,0,1),2)),3):
  for c3,c4 in product(cwr((-1,0,1),2),repeat=2):
   pairs=w+tuple((u,3)for u in c3)+tuple((u,4)for u in c4);ends=tuple(a for e in pairs for a in e)
   if ends.count(1)!=3 or ends.count(-1)!=1 or (1,1)in pairs:continue
   L3=tuple(i for i,j in enumerate(ends)if j==3);L4=tuple(i for i,j in enumerate(ends)if j==4);z=L4;Ls=[]
   for pair in combinations(range(14),2):
    if pair[0]^1==pair[1]or not all(ends[x]in(1,3)for x in pair)or not any(x in L3 for x in pair):continue
    Ls.append(pair)
   # labeled 2-by-2 C3/F3 must be symmetric under f. Avoid duplicate ordered cells by equivalent automorphisms of the p local matching preserving types.
   seen={}
   for A1,A2 in permutations(Ls,2):
    if (L3[0]in A2)!=(L3[1]in A1):continue
    if (not any(ends[x]==1 for x in A1))and(not any(ends[x]==1 for x in A2)):continue
    # Graph automorphism of colored matched pairs also permits exchanging the two named f-pairs.
    keys=[]
    for sw in (0,1):
     AA=(A2,A1) if sw else(A1,A2);ll=L3[::-1]if sw else L3;spec=[]
     for i in range(0,14,2):
      val=lambda x:(ends[x],int(x==ll[0]),int(x==ll[1]),int(x in AA[0]),int(x in AA[1]))
      spec.append(tuple(sorted((val(i),val(i+1)))))
     keys.append(tuple(sorted(spec)))
    key=min(keys);seen.setdefault(key,(ends,L3,L4,(A1,A2)))
   yield from seen.values()
def pairedP(A,sv,case,hot,mode=0):
 E,b,L,d,ids,cs,si0=sv;bx,qx=si0.T;v0=np.array(A[-1],np.int32)[ids];r,F,s,k,h,q,dp,l,B,N,c,u,f=v0.T;st,az,nf,nc,F3,C3=np.array(cs,np.int32).T
 qq=np.array([r,F,s,k,h,c,u,st,az,nf,nc,F3,C3,bx,qx,*([B,N,f] if mode else [])],np.int32).T
 uniq,gid=np.unique(qq,axis=0,return_inverse=True);r,F,s,k,h,c,u,st,az,nf,nc,F3,C3=uniq.T[:13]
 bx,qx=uniq.T[13:15]
 if mode:B,N,f=uniq.T[15:18]
 ends,L3,L4,FF=case;cf=[sum(ends[j]>=3 for j in row)for row in FF];sr3=[cf[i]-1-ends[L3[i]^1]for i in range(2)];shared=bool({v for v in FF[0]if ends[v]==1}&{v for v in FF[1]if ends[v]==1});hot=tuple(hot)
 if min(sr3)<-1 or max(sr3)>1 or shared and sr3[0]!=sr3[1]:return
 if sr3[0]!=1 and sr3[1]!=1 and int((L3[0]^1)in FF[1])!=int((L3[1]^1)in FF[0]):return
 rem=[v for v in combinations(range(14),2)if v[0]^1!=v[1]]
 slots=[tuple(range(14))]+[(i^1,)for i in range(14)]+rem;markz=slots.index(L4);marks=[slots.index(v)for v in FF];markc=[1+j for j in L3]
 ztp=np.zeros(99,np.int32);ftp=np.zeros((2,99),np.int32);ctp=np.zeros((2,99),np.int32);ctp[0,markc[0]]=1;ctp[1,markc[1]]=1;ftp[0,marks[0]]=1;ftp[1,marks[1]]=1;ztp[markz]=1
 pos=[];src=[];aa=[];bb=[];pc=np.zeros((99,14),np.int32)
 for ii,pa in enumerate(slots):
  pc[ii,list(pa)]=1;endpoint=1<=ii<=14;ei=ii-1
  rc=(0 if ii==0 else 5 if ends[ei]>=3 else 2 if ends[ei^1]>=3 else 1)if ii<=14 else -1
  c0=sum(ends[x]>=3 for x in pa);n0=sum(ends[x]==3 for x in pa);u0=len(pa)-c0;pu=sum(ends[x]==1 for x in pa);nu=sum(ends[x]==-1 for x in pa)+int(endpoint)
  g=(bx==pu)&(qx==nu-int(endpoint))&(c==c0)&(nc==n0)&(u==u0)&(st==ztp[ii])&(F3==sum(ftp[:,ii]))&(C3==sum(ctp[:,ii]))
  if mode:g&=(B>=pu)&(N-f>=nu)
  else:g&=(np.where(s==1,0,np.where(s==-1,3,2))>=pu)&(np.where(s==1,6,np.where(s==-1,1,4))>=nu)
  if ii>14:
   for j in range(2):
    if L3[j]in pa:g&=((r!=3)|(s==sr3[j]))
    if L4[j]in pa and ii!=markz:g&=((r!=3)|(az==int(j in hot)))
   if set(pa)==set(L3):g&=((r==3)==shared)
  if mode and endpoint and ei in L3:g&=f==cf[L3.index(ei)]
  if mode and endpoint and ei in L4 and L4.index(ei)in hot:g&=f<=1+ends[ei^1]
  if rc>=0:g&=(r==rc)
  else:g&=((r==3)|(r==6)|(r==7))
  if endpoint:g&=(s==(0 if ends[ei]>=3 else ends[ei]))
  if ii<=14:g&=(az==int(endpoint and ei in L4))
  if ii in marks:g&=(az==1)
  if ii==markz:g&=(r==3)
  for b1,b2 in product(range(2),repeat=2):
   bm=(b1,b2)
   if ii<=14 and any(bm[j]!=int(endpoint and ei in FF[j])for j in range(2)):continue
   if ii==markz and min(bm)!=1 or ii in marks and max(bm)!=0:continue
   # any two distinct true sites share exactly 2-adj common neighbors. Known contributions: p local anchors, z if adjacent to F3 (both always), and the other F3 when both endpoint nodes see it.
   gg=g & (nf==b1+b2)
   for j,mark in enumerate(marks):
    if ii!=mark:gg&=((bm[j]+az+sum(x in FF[j]for x in pa)if ii>14 else bm[j]+az+int(endpoint and (ei^1)in FF[j]))<=2)
   # For endpoint e, the common-neighbor count above must also include p iff F3 is adjacent to p (never); OK. For other named F3 its own anchor pair counted.
   ii0=np.flatnonzero(gg)
   if len(ii0):pos.extend([ii]*len(ii0));src.extend(ii0);aa.extend([b1]*len(ii0));bb.extend([b2]*len(ii0))
 if len(set(pos))!=99:return
 pos=np.asarray(pos);si=np.asarray(src);a1=np.asarray(aa,np.int32);a2=np.asarray(bb,np.int32);one=np.ones(len(si),np.int32)
 rt,F,s,k,h,c,u,st,az,nf,nc,F3,C3=uniq[si].T[:13]
 if mode:B,N,f=uniq[si].T[15:18]
 else:f=-100+0*s

 rr=[(pos==i).astype(np.int32)for i in range(99)];rb=[1]*99;P=(s==1).astype(np.int32);S=(s==-1).astype(np.int32);X=(rt<4).astype(np.int32);C=(rt==5).astype(np.int32);UU=((rt==1)|(rt==2)).astype(np.int32)
 flags=[(X,h,36),(C,c,4),(UU,u,10),(C3,nc,2),(F3,nf,2),(st,az,1)]
 flags.extend([(UU*P,bx[si],3),(UU*S,qx[si],1)])
 if mode:flags.extend([(P,B,6),(S,N,17),(F,f,4)])
 pre=len(flags)
 for i in range(14):
  z=(pos==i+1).astype(np.int32);dg=pc[pos,i];flags.append((z,dg,1))
 for j,dg in enumerate((a1,a2)):
  flags.append(((pos==marks[j]).astype(np.int32),dg,1))
 for j in range(pre,len(flags)):
  z,dg,n0=flags[j]
  # identities with all pre-existing populations (and with each other; for two p endpoints auto), including named z and both actual F3.
  for v,dv,nw in flags[:j+1]:
   rr.extend([z*dv-v*dg,dg*dv+z*dv-12*z*v]);rb.extend([0,2*nw])
 # exact f-involution transports the two ordinary C3/F3 neighborhoods, not just their sums.
 sr={}
 for ii in np.flatnonzero(1-X):
  ix=pos[ii];v=(C[ii],F[ii],c[ii] if mode else 0,f[ii] if mode else 0,int(ix==markc[0]),int(ix==marks[0]),int(pc[ix,L3[0]]),int(a1[ii]),int(ix==markc[1]),int(ix==marks[1]),int(pc[ix,L3[1]]),int(a2[ii]));sw=(v[1],v[0],v[3],v[2],v[5],v[4],v[7],v[6],v[9],v[8],v[11],v[10])
  if v==sw:continue
  ky=(int(h[ii]),min(v,sw));g=sr.setdefault(ky,np.zeros(len(si),np.int32));g[ii]=1 if v<sw else -1
 rr.extend(sr.values());rb.extend([0]*len(sr))
 h3=[(rt==3)*pc[pos,l]for l in L3];h4=[(rt==3)*(1-st)*pc[pos,l]for l in L4]
 rr.append(h3[0]*a2-h3[1]*a1);rb.append(int((L3[1]^1)in FF[0])-int((L3[0]^1)in FF[1]))
 if mode:
  for j in range(2):
   for ss in [-1,0,1]:
    rr.append(h4[j]*(s==ss)-(pos==1+L4[j])*(f==1+ends[L4[j]^1]+ss));rb.append(0)
 
 from scipy.sparse import coo_matrix,block_diag,hstack
 ng=len(uniq);AC=coo_matrix((np.ones(len(gid),np.int32),(gid,range(len(gid)))),shape=(ng,len(gid)));BC=coo_matrix((-np.ones(len(si),np.int32),(si,range(len(si)))),shape=(ng,len(si)))
 return vstack([block_diag([E,csr_matrix(np.asarray(rr,np.int32))],format='csr'),hstack([AC,BC],format='csr')],format='csr'),np.r_[b,rb,np.zeros(ng,np.int32)],hstack([L,csr_matrix((L.shape[0],len(si)),dtype=np.int32)],format='csr'),d

def trans(A,sv,case,hot):
 E,b,L,d,ids,cs,ax=sv;bx,qx=ax.T;v0=np.array(A[-1],np.int32)[ids];r,F,s,k,h,q,dp,l,B,N,c,u,f=v0.T;st,az,nf,nc,F3,C3=np.array(cs,np.int32).T
 ends,L3,L4,FF=case;cf=[sum(ends[j]>=3 for j in row)for row in FF];sr3=[cf[i]-1-ends[L3[i]^1]for i in range(2)];shared=bool({v for v in FF[0]if ends[v]==1}&{v for v in FF[1]if ends[v]==1});hot=tuple(hot)
 if min(sr3)<-1 or max(sr3)>1 or shared and sr3[0]!=sr3[1]:return
 if sr3[0]!=1 and sr3[1]!=1 and int((L3[0]^1)in FF[1])!=int((L3[1]^1)in FF[0]):return
 rem=[v for v in combinations(range(14),2)if v[0]^1!=v[1]]
 slots=[tuple(range(14))]+[(i^1,)for i in range(14)]+rem;markz=slots.index(L4);marks=[slots.index(v)for v in FF];markc=[1+j for j in L3]
 ztp=np.zeros(99,np.int32);ftp=np.zeros((2,99),np.int32);ctp=np.zeros((2,99),np.int32);ctp[0,markc[0]]=1;ctp[1,markc[1]]=1;ftp[0,marks[0]]=1;ftp[1,marks[1]]=1;ztp[markz]=1
 pos=[];src=[];aa=[];bb=[];ra=[];rbx=[];rcx=[];pc=np.zeros((99,14),np.int32)
 for ii,pa in enumerate(slots):
  pc[ii,list(pa)]=1;endpoint=1<=ii<=14;ei=ii-1
  rc=(0 if ii==0 else 5 if ends[ei]>=3 else 2 if ends[ei^1]>=3 else 1)if ii<=14 else -1
  c0=sum(ends[x]>=3 for x in pa);n0=sum(ends[x]==3 for x in pa);u0=len(pa)-c0;pu=sum(ends[x]==1 for x in pa);nu=sum(ends[x]==-1 for x in pa)+int(endpoint)
  g=(bx==pu)&(qx==nu-int(endpoint))&(c==c0)&(nc==n0)&(u==u0)&(st==ztp[ii])&(F3==sum(ftp[:,ii]))&(C3==sum(ctp[:,ii]))&(B>=pu)&(N-f>=nu)
  if ii>14:
   for j in range(2):
    if L3[j]in pa:g&=((r!=3)|(s==sr3[j]))
    if L4[j]in pa and ii!=markz:g&=((r!=3)|(az==int(j in hot)))
   if set(pa)==set(L3):g&=((r==3)==shared)
  if endpoint and ei in L3:g&=f==cf[L3.index(ei)]
  if endpoint and ei in L4 and L4.index(ei)in hot:g&=f<=1+ends[ei^1]
  if rc>=0:g&=(r==rc)
  else:g&=((r==3)|(r==6)|(r==7))
  if endpoint:g&=(s==(0 if ends[ei]>=3 else ends[ei]))
  if ii<=14:g&=(az==int(endpoint and ei in L4))
  if ii in marks:g&=(az==1)
  if ii==markz:g&=(r==3)
  for b1,b2 in product(range(2),repeat=2):
   bm=(b1,b2)
   if ii<=14 and any(bm[j]!=int(endpoint and ei in FF[j])for j in range(2)):continue
   if ii==markz and min(bm)!=1 or ii in marks and max(bm)!=0:continue
   # any two distinct true sites share exactly 2-adj common neighbors. Known contributions: p local anchors, z if adjacent to F3 (both always), and the other F3 when both endpoint nodes see it.
   gg=g & (nf==b1+b2)
   for j,mark in enumerate(marks):
    if ii!=mark:gg&=((bm[j]+az+sum(x in FF[j]for x in pa)if ii>14 else bm[j]+az+int(endpoint and (ei^1)in FF[j]))<=2)
   # For endpoint e, the common-neighbor count above must also include p iff F3 is adjacent to p (never); OK. For other named F3 its own anchor pair counted.
   rp=B-pu
   for d1,d2,d3 in product(range(2),repeat=3):
    vv=gg&(rp==d1+d2+d3)
    if ii==0 and d1+d2+d3:continue
    if ii in marks:
     j0=marks.index(ii)
     if (d2 if j0==0 else d1)!=0 or (d1 if j0==0 else d2)!=1:continue
    if ii==markz and (d1,d2,d3)!=(1,1,0):continue
    # All three remote positive sites Q1,Q2,Q3 are independent; Qj is the true triangle point of z and Fj (j=1,2).
    if d1 or d2 or d3:vv&=(s!=1)
    # If x sees z and Fj simultaneously its common neighbor with z/Fj is Qj. For Qj adjacent to z and Fj any other x seeing either/both cannot exceed their SRG common-neighbor bound with Qj.
    vv&= (d1+az+b1<=2) | ((s==1)&(az==1)&(b1==1))
    vv&= (d2+az+b2<=2) | ((s==1)&(az==1)&(b2==1))
    if ii>14:
     # Qj is adjacent to z and Fj, whose unique common vertex with Qj is respectively Fj and z (both remote).
     for j0 in range(2):
      if set(pa)&(set(L4)|set(FF[j0])):vv&=~((s==1)&(az==1)&(bm[j0]==1))
    ii0=np.flatnonzero(vv)
    if len(ii0):pos.extend([ii]*len(ii0));src.extend(ii0);aa.extend([b1]*len(ii0));bb.extend([b2]*len(ii0));ra.extend([d1]*len(ii0));rbx.extend([d2]*len(ii0));rcx.extend([d3]*len(ii0))
 if len(set(pos))!=99:return
 pos=np.asarray(pos);si=np.asarray(src);a1=np.asarray(aa,np.int32);a2=np.asarray(bb,np.int32);one=np.ones(len(si),np.int32)
 rt,F,s,k,h,q,dp,l,B,N,c,u,f=v0[si].T;st,az,nf,nc,F3,C3=np.array(cs,np.int32)[si].T
 rr=[csr_matrix((pos==i).astype(np.int32)[None,:])for i in range(99)];rb=[1]*99;P=(s==1).astype(np.int32);S=(s==-1).astype(np.int32);X=(rt<4).astype(np.int32);C=(rt==5).astype(np.int32);UU=((rt==1)|(rt==2)).astype(np.int32)
 flags=[(X,h,36),(P,B,6),(S,N,17),(C,c,4),(UU,u,10),(F,f,4),(C3,nc,2),(F3,nf,2),(st,az,1)]
 for i in range(14):
  z=(pos==i+1).astype(np.int32);dg=pc[pos,i];flags.append((z,dg,1))
 for j,dg in enumerate((a1,a2)):
  flags.append(((pos==marks[j]).astype(np.int32),dg,1))
 aQ1=P*az*a1;aQ2=P*az*a2;aQ3=P*(rt==3)*(1-az)
 for z,dg in [(aQ1,np.array(ra,np.int32)),(aQ2,np.array(rbx,np.int32)),(aQ3,np.array(rcx,np.int32))]:flags.append((z,dg,1))
 for j in range(9,len(flags)):
  z,dg,n0=flags[j]
  # identities with all pre-existing populations (and with each other; for two p endpoints auto), including named z and both actual F3.
  for v,dv,nw in flags[:j+1]:
   rr.extend([csr_matrix((z*dv-v*dg)[None,:]),csr_matrix((dg*dv+z*dv-12*z*v)[None,:])]);rb.extend([0,2*nw])
 # exact f-involution transports the two ordinary C3/F3 neighborhoods, not just their sums.
 sr={}
 for ii in np.flatnonzero(1-X):
  ix=pos[ii];v=(C[ii],F[ii],c[ii],f[ii],int(ix==markc[0]),int(ix==marks[0]),int(pc[ix,L3[0]]),int(a1[ii]),int(ix==markc[1]),int(ix==marks[1]),int(pc[ix,L3[1]]),int(a2[ii]));sw=(v[1],v[0],v[3],v[2],v[5],v[4],v[7],v[6],v[9],v[8],v[11],v[10])
  if v==sw:continue
  ky=(int(h[ii]),min(v,sw));g=sr.setdefault(ky,np.zeros(len(si),np.int32));g[ii]=1 if v<sw else -1
 rr.extend(csr_matrix(v[None,:])for v in sr.values());rb.extend([0]*len(sr))

 Ex=vstack([E[:,si],vstack(rr,format='csr')],format='csr');bx=np.r_[b,rb];Lu=L[:,si]
 from scipy.sparse import coo_matrix,hstack,block_diag
 z1=np.asarray(ra,np.int32);z2=np.asarray(rbx,np.int32);z3=np.asarray(rcx,np.int32)
 p2=[next((j for j in ff if ends[j]==1),-1)for ff in FF]
 dxF=[az+(z1 if j==0 else z2)+(pc[pos,p2[j]]if p2[j]>=0 else z3)for j in range(2)]
 bC=[C+pc[pos,L3[i]^1] for i in range(2)]
 keys={};typ=np.full(len(si),-1,np.int32);sh={}
 for i in np.flatnonzero(1-X):
  k0=(C[i],F[i],c[i],f[i],int(pos[i]==markc[0]),int(pos[i]==marks[0]),int(pc[pos[i],L3[0]]),a1[i],int(pos[i]==markc[1]),int(pos[i]==marks[1]),int(pc[pos[i],L3[1]]),a2[i]);sw=(k0[1],k0[0],k0[3],k0[2],k0[5],k0[4],k0[7],k0[6],k0[9],k0[8],k0[11],k0[10])
  allow=0
  for m0,m1 in product(range(2),repeat=2):
   if shared and m0!=m1:continue
   if any(pos[i]==markc[j] and (m0,m1)!=(int(j==0 or shared),int(j==1 or shared))for j in range(2)):continue
   if pos[i]in marks and any(mt and s0!=1 for mt,s0 in zip((m0,m1),sr3)):continue
   allow|=1<<(2*m0+m1)
  key=(h[i],k0,sw,bC[0][i],bC[1][i],dxF[0][i],dxF[1][i],allow)
  if key not in keys:keys[key]=len(keys);sh.setdefault((h[i],k0),[]).append(key)
  typ[i]=keys[key]
 edges=[]
 for v,ix1 in keys.items():
  for w in sh.get((v[0],v[2]),[]):
   iy=keys[w]
   if iy<ix1:continue
   u0,u1=w[5]-v[3],w[6]-v[4];v0,v1=v[5]-w[3],v[6]-w[4]
   if u0 not in(0,1)or u1 not in(0,1)or v0 not in(0,1)or v1 not in(0,1):continue
   if not(v[7]>>(2*u0+u1)&1)or not(w[7]>>(2*v0+v1)&1):continue
   edges.append((ix1,iy))
 ng=len(keys);ngood=set(ii for ab in edges for ii in ab);keep=(typ<0)|np.isin(typ,list(ngood));tt=typ[keep];nb=keep.sum();a=np.flatnonzero(tt>=0)
 A0=coo_matrix((np.ones(len(a),np.int32),(tt[a],a)),shape=(ng,nb));ro=[];jo=[]
 for j,(i,k0)in enumerate(edges):
  ro.append(i);jo.append(j)
  if k0!=i:ro.append(k0);jo.append(j)
 AC=coo_matrix((-np.ones(len(jo),np.int32),(ro,jo)),shape=(ng,len(edges)))
 EE=vstack([hstack([Ex[:,keep],csr_matrix((Ex.shape[0],len(edges)),dtype=np.int32)]),hstack([A0,AC])],format='csr');LL=hstack([Lu[:,keep],csr_matrix((Lu.shape[0],len(edges)),dtype=np.int32)],format='csr')
 # Equality rows on categories without any live graph column can be dropped; the full physical graph still supplies the projected state.
 erow=hstack([csr_matrix((1,nb),dtype=np.int32),csr_matrix(np.asarray([1+int(i!=j)for i,j in edges],np.int32)[None,:])],format='csr')
 return vstack([EE,erow],format='csr'),np.r_[bx,np.zeros(ng,np.int32),63],LL,d

