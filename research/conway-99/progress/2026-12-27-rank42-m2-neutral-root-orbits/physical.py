def scoped(A,R,m,sz,y):
 E,b,L,d,ui,up=R;W=v3system(A,R,120,6,m,sz,y,True);EE,bb,LL,dd,rr,nv=W
 ids=ui[rr];cs=np.asarray(up,np.int32)[rr];r,F,s,k,h,q,dp,l,B,N,c,u,f=np.asarray(A[-1],np.int32)[ids].T;st,az,nf,nc,F3,C3=cs.T
 good=(nv==nf+c-nc)&((st==0)|((r==3)&(u==0)&(c==2)&(B==2)))&((F3==0)|((c>=1)&(c==nc)))&((az==0)|(r!=1)&(r!=2))&((C3==0)|(az==0))&((s!=1)|(az==0)|(nf==1))&((F3==0)|(u<=1))& ((r>=4)|(az==0)|(s!=1)|(nf==1))
 return EE[:,good],bb,LL[:,good],dd,ids[good],cs[good]
def jointS(A,R,e,T,m,sz,y,qtype,who,sg,tau,keep=False):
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
from itertools import combinations,combinations_with_replacement as cwr,permutations,product
from collections import Counter
def rootLayout(m,sz,qt,who):
 for ux in cwr(tuple(cwr((-1,0,1),2)),3):
  for l3,l4 in product(cwr((-1,0,1),m),cwr((-1,0,1),4-m)):
   pairs=ux+tuple((a,3)for a in l3)+tuple((a,4)for a in l4);ee=tuple(i for p in pairs for i in p)
   if ee.count(1)!=3 or ee.count(-1)!=1 or (1,1)in pairs:continue
   q=ee.index(-1);qe=ee[q^1]
   if (qt,who)!=((2,0)if qe>1 else(1,qe)):continue
   L3=set(i for i,u in enumerate(ee)if u==3);L4=set(i for i,u in enumerate(ee)if u==4)
   keys=set()
   for z in list((j,)for j,v in enumerate(ee)if v==sz and v in(0,1))+list(j for j in combinations(range(14),2)if j[0]^1!=j[1]):
    if len(z)==1:
     if sz==0 and m==2:continue
     if not L4.issubset({z[0]^1}) or (z[0]^1)in L3:continue
    else:
     if len(L4-set(z)) or L3.intersection(z) or sz==1 and any(ee[j]==1 for j in z):continue
    # Full automorphism group of signed, shore-colored p-neighborhood matching. z a marked vertex or marked pair.
    key=tuple(sorted(tuple(sorted((ee[j],int(j in z))for j in (k,k+1)))for k in range(0,14,2)))
    if key in keys:continue
    keys.add(key);yield ee,z
def rootShelf(A,sv,case,near=True):
 E,b,L,d,ids,cs,fac=sv;raw=np.asarray(A[-1],np.int32)[ids];r,F,s,k,h,_,dp,l,B,N,c,u,f=raw.T;st,az,nf,nc,F3,C3=cs.T;bu,aq=fac.T
 # Spatial assignment is represented on a reduced projection of the full source population. Expensive field moments remain on the original variables.
 if near:low=np.array([r,s,h,B,c,u,f,st,az,nf,nc,F3,C3,bu,aq],np.int32).T
 else:low=np.array([r,s,h,c,u,st,az,nf,nc,F3,C3,bu,aq],np.int32).T
 un,gid=np.unique(low,axis=0,return_inverse=True)
 if near:r,s,h,B,c,u,f,st,az,nf,nc,F3,C3,bu,aq=un.T;N=B+4*s+2
 else:r,s,h,c,u,st,az,nf,nc,F3,C3,bu,aq=un.T
 ee,z=case;L3=[i for i in range(14)if ee[i]==3];L4=[i for i in range(14)if ee[i]==4];rem=[p for p in combinations(range(14),2)if p[0]^1!=p[1]]
 slots=[tuple(range(14))]+[(i^1,)for i in range(14)]+rem;szL=len(z)==1;zi=z[0]+1 if szL else slots.index(z)
 def label(j):return (ee[j],ee[j^1],int(j in z),int((j^1)in z))
 # For the purposes of this reduced table it is enough to group 99 positions by all anchor-class incidences and their type. Equal local types have identical row masks here.
 labels=sorted(set(map(label,range(14))));signs=[ee];groups=Counter()
 for a,pa in enumerate(slots):
  ep=0<a<15;j=a-1
  rc=(0 if a==0 else 5 if ee[j]>1 else 2 if ee[j^1]>1 else 1)if a<15 else -1
  my=label(j)if ep else ();myclass=labels.index(my)if ep else -1
  word=tuple(sum(label(t)==c0 for t in pa)for c0 in labels)
  zz=(int(z[0]in pa)if szL else 0 if a==0 or a==zi else int(j in z)if ep else -1)
  alen=0 if szL else len(set(pa)&set(z))
  groups[(rc,ee[j]if ep else 10,myclass,word,int(a==zi),zz,alen)]+=1
 pos=[];src=[];ws=[];classes=[];nums=[];org=[]
 for i,(key,n)in enumerate(sorted(groups.items())):
  rc,me,cl,word,star,zz,alen=key;pu=sum(word[j]for j,tt in enumerate(labels)if tt[0]==1);qu=sum(word[j]for j,tt in enumerate(labels)if tt[0]==-1);c0=sum(word[j]for j,tt in enumerate(labels)if tt[0]>1);n0=sum(word[j]for j,tt in enumerate(labels)if tt[0]==3);u0=sum(word)-c0
  mask=(st==star)&(bu==pu)&(aq==qu)&(c==c0)&(nc==n0)&(u==u0)
  if zz>=0:mask&=az==zz
  if rc==-1:mask&=(r==3)|(r==6)|(r==7)
  else:mask&=(r==rc)
  if me!=10:mask&=s==min(me,1)if me<3 else s==0
  if not szL and rc==-1 and not star:
   mask&=(az+alen<=2)
   if u0==2 and alen==0:mask&=(F3==0)
  jj=np.flatnonzero(mask)
  if not len(jj):return
  pos.extend([i]*len(jj));src.extend(jj);nums.append(n);classes.append(cl);ws.append(word);org.append(key)
 ix=np.asarray(src);j=np.asarray(pos,np.int32)
 if near:r,s,h,B,c,u,f,st,az,nf,nc,F3,C3,bu,aq=un[ix].T;N=B+4*s+2
 else:r,s,h,c,u,st,az,nf,nc,F3,C3,bu,aq=un[ix].T
 X=(r<4).astype(np.int32);C=(r==5).astype(np.int32);F=(r==6).astype(np.int32);U=((r==1)|(r==2)).astype(np.int32);p=(r==0).astype(np.int32);P=(s==1).astype(np.int32);Q=(s==-1).astype(np.int32);assert len(nums)==len(ws)
 flags=[(X,h,36),(U,u,10),(C,c,4),(p,U+C,1),(st,az,1),(F3,nf,len(L3)),(C3,nc,len(L3)),(U*P,bu,3),(U*Q,aq,1)]
 if near:flags.extend([(P,B,6),(Q,N,17),(F,f,4)])
 R=[(j==i).astype(np.int32)for i in range(len(nums))];rb=list(nums);zlab=np.asarray(classes,np.int32);dlab=np.asarray(ws,np.int32)
 for k,lab in enumerate(labels):
  v=(zlab[j]==k).astype(np.int32);dv=dlab[j,k];num=sum(label(i)==lab for i in range(14))
  for x,dx,nx in flags+[(v,dv,num)]:
   R.extend([v*dx-x*dv,dv*dx+v*dx-12*v*x]);rb.extend([0,2*num*nx])
  flags.append((v,dv,num))
 from scipy.sparse import coo_matrix,block_diag,hstack
 ng=len(un);AC=coo_matrix((np.ones(len(gid),np.int32),(gid,range(len(gid)))),shape=(ng,len(gid)));BC=coo_matrix((-np.ones(len(ix),np.int32),(ix,range(len(ix)))),shape=(ng,len(ix)))
 return vstack([block_diag([E,csr_matrix(np.asarray(R,np.int32))],format='csr'),hstack([AC,BC],format='csr')],format='csr'),np.r_[b,rb,np.zeros(ng,np.int32)],hstack([L,csr_matrix((L.shape[0],len(ix)),dtype=np.int32)],format='csr'),d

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
def p2grid(A,sv,case):
 E,b,L,d,ids,cs=sv;v0=np.array(A[-1],np.int32)[ids];r,F,s,k,h,q,dp,l,B,N,c,u,f=v0.T;st,az,nf,nc,F3,C3=np.array(cs,np.int32).T
 ends,L3,L4,FF=case;rem=[v for v in combinations(range(14),2)if v[0]^1!=v[1]]
 slots=[tuple(range(14))]+[(i^1,)for i in range(14)]+rem;markz=slots.index(L4);marks=[slots.index(v)for v in FF];markc=[1+j for j in L3]
 ztp=np.zeros(99,np.int32);ftp=np.zeros((2,99),np.int32);ctp=np.zeros((2,99),np.int32);ctp[0,markc[0]]=1;ctp[1,markc[1]]=1;ftp[0,marks[0]]=1;ftp[1,marks[1]]=1;ztp[markz]=1
 pos=[];src=[];aa=[];bb=[];pc=np.zeros((99,14),np.int32)
 for ii,pa in enumerate(slots):
  pc[ii,list(pa)]=1;endpoint=1<=ii<=14;ei=ii-1
  rc=(0 if ii==0 else 5 if ends[ei]>=3 else 2 if ends[ei^1]>=3 else 1)if ii<=14 else -1
  c0=sum(ends[x]>=3 for x in pa);n0=sum(ends[x]==3 for x in pa);u0=len(pa)-c0;pu=sum(ends[x]==1 for x in pa);nu=sum(ends[x]==-1 for x in pa)+int(endpoint)
  g=(c==c0)&(nc==n0)&(u==u0)&(st==ztp[ii])&(F3==sum(ftp[:,ii]))&(C3==sum(ctp[:,ii]))&(B>=pu)&(N-f>=nu)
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
 rt,F,s,k,h,q,dp,l,B,N,c,u,f=v0[si].T;st,az,nf,nc,F3,C3=np.array(cs,np.int32)[si].T
 rr=[(pos==i).astype(np.int32)for i in range(99)];rb=[1]*99;P=(s==1).astype(np.int32);S=(s==-1).astype(np.int32);X=(rt<4).astype(np.int32);C=(rt==5).astype(np.int32);UU=((rt==1)|(rt==2)).astype(np.int32)
 flags=[(X,h,36),(P,B,6),(S,N,17),(C,c,4),(UU,u,10),(F,f,4),(C3,nc,2),(F3,nf,2),(st,az,1)]
 for i in range(14):
  z=(pos==i+1).astype(np.int32);dg=pc[pos,i];flags.append((z,dg,1))
 for j,dg in enumerate((a1,a2)):
  flags.append(((pos==marks[j]).astype(np.int32),dg,1))
 for j in range(9,len(flags)):
  z,dg,n0=flags[j]
  # identities with all pre-existing populations (and with each other; for two p endpoints auto), including named z and both actual F3.
  for v,dv,nw in flags[:j+1]:
   rr.extend([z*dv-v*dg,dg*dv+z*dv-12*z*v]);rb.extend([0,2*nw])
 # exact f-involution transports the two ordinary C3/F3 neighborhoods, not just their sums.
 sr={}
 for ii in np.flatnonzero(1-X):
  ix=pos[ii];v=(C[ii],F[ii],c[ii],f[ii],int(ix==markc[0]),int(ix==marks[0]),int(pc[ix,L3[0]]),int(a1[ii]),int(ix==markc[1]),int(ix==marks[1]),int(pc[ix,L3[1]]),int(a2[ii]));sw=(v[1],v[0],v[3],v[2],v[5],v[4],v[7],v[6],v[9],v[8],v[11],v[10])
  if v==sw:continue
  ky=(int(h[ii]),min(v,sw));g=sr.setdefault(ky,np.zeros(len(si),np.int32));g[ii]=1 if v<sw else -1
 rr.extend(sr.values());rb.extend([0]*len(sr))
 return vstack([E[:,si],csr_matrix(np.asarray(rr,np.int32))],format='csr'),np.r_[b,rb],L[:,si],d

def smallp2(A,sv,case,mode=0):
 E,b,L,d,ids,cs=sv;v0=np.array(A[-1],np.int32)[ids];r,F,s,k,h,q,dp,l,B,N,c,u,f=v0.T;st,az,nf,nc,F3,C3=np.array(cs,np.int32).T
 qq=np.array([r,F,s,k,h,c,u,st,az,nf,nc,F3,C3,*([B,N,f] if mode else [])],np.int32).T
 uniq,gid=np.unique(qq,axis=0,return_inverse=True);r,F,s,k,h,c,u,st,az,nf,nc,F3,C3=uniq.T[:13]
 if mode:B,N,f=uniq.T[13:16]
 ends,L3,L4,FF=case;rem=[v for v in combinations(range(14),2)if v[0]^1!=v[1]]
 slots=[tuple(range(14))]+[(i^1,)for i in range(14)]+rem;markz=slots.index(L4);marks=[slots.index(v)for v in FF];markc=[1+j for j in L3]
 ztp=np.zeros(99,np.int32);ftp=np.zeros((2,99),np.int32);ctp=np.zeros((2,99),np.int32);ctp[0,markc[0]]=1;ctp[1,markc[1]]=1;ftp[0,marks[0]]=1;ftp[1,marks[1]]=1;ztp[markz]=1
 pos=[];src=[];aa=[];bb=[];pc=np.zeros((99,14),np.int32)
 for ii,pa in enumerate(slots):
  pc[ii,list(pa)]=1;endpoint=1<=ii<=14;ei=ii-1
  rc=(0 if ii==0 else 5 if ends[ei]>=3 else 2 if ends[ei^1]>=3 else 1)if ii<=14 else -1
  c0=sum(ends[x]>=3 for x in pa);n0=sum(ends[x]==3 for x in pa);u0=len(pa)-c0;pu=sum(ends[x]==1 for x in pa);nu=sum(ends[x]==-1 for x in pa)+int(endpoint)
  g=(c==c0)&(nc==n0)&(u==u0)&(st==ztp[ii])&(F3==sum(ftp[:,ii]))&(C3==sum(ctp[:,ii]))
  if mode:g&=(B>=pu)&(N-f>=nu)
  else:g&=(np.where(s==1,0,np.where(s==-1,3,2))>=pu)&(np.where(s==1,6,np.where(s==-1,1,4))>=nu)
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
 if mode:B,N,f=uniq[si].T[13:16]
 else:f=-100+0*s

 rr=[(pos==i).astype(np.int32)for i in range(99)];rb=[1]*99;P=(s==1).astype(np.int32);S=(s==-1).astype(np.int32);X=(rt<4).astype(np.int32);C=(rt==5).astype(np.int32);UU=((rt==1)|(rt==2)).astype(np.int32)
 flags=[(X,h,36),(C,c,4),(UU,u,10),(C3,nc,2),(F3,nf,2),(st,az,1)]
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
 from scipy.sparse import coo_matrix,block_diag,hstack
 ng=len(uniq);AC=coo_matrix((np.ones(len(gid),np.int32),(gid,range(len(gid)))),shape=(ng,len(gid)));BC=coo_matrix((-np.ones(len(si),np.int32),(si,range(len(si)))),shape=(ng,len(si)))
 return vstack([block_diag([E,csr_matrix(np.asarray(rr,np.int32))],format='csr'),hstack([AC,BC],format='csr')],format='csr'),np.r_[b,rb,np.zeros(ng,np.int32)],hstack([L,csr_matrix((L.shape[0],len(si)),dtype=np.int32)],format='csr'),d

def plusgrid(A,sv,case):
 E,b,L,d,ids,cs,ax=sv;bx,qx=ax.T;v0=np.array(A[-1],np.int32)[ids];r,F,s,k,h,q,dp,l,B,N,c,u,f=v0.T;st,az,nf,nc,F3,C3=np.array(cs,np.int32).T
 ends,L3,L4,FF=case;rem=[v for v in combinations(range(14),2)if v[0]^1!=v[1]]
 slots=[tuple(range(14))]+[(i^1,)for i in range(14)]+rem;markz=slots.index(L4);marks=[slots.index(v)for v in FF];markc=[1+j for j in L3]
 ztp=np.zeros(99,np.int32);ftp=np.zeros((2,99),np.int32);ctp=np.zeros((2,99),np.int32);ctp[0,markc[0]]=1;ctp[1,markc[1]]=1;ftp[0,marks[0]]=1;ftp[1,marks[1]]=1;ztp[markz]=1
 pos=[];src=[];aa=[];bb=[];ra=[];rbx=[];rcx=[];pc=np.zeros((99,14),np.int32)
 for ii,pa in enumerate(slots):
  pc[ii,list(pa)]=1;endpoint=1<=ii<=14;ei=ii-1
  rc=(0 if ii==0 else 5 if ends[ei]>=3 else 2 if ends[ei^1]>=3 else 1)if ii<=14 else -1
  c0=sum(ends[x]>=3 for x in pa);n0=sum(ends[x]==3 for x in pa);u0=len(pa)-c0;pu=sum(ends[x]==1 for x in pa);nu=sum(ends[x]==-1 for x in pa)+int(endpoint)
  g=(bx==pu)&(qx==nu-int(endpoint))&(c==c0)&(nc==n0)&(u==u0)&(st==ztp[ii])&(F3==sum(ftp[:,ii]))&(C3==sum(ctp[:,ii]))&(B>=pu)&(N-f>=nu)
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
 return vstack([E[:,si],vstack(rr,format='csr')],format='csr'),np.r_[b,rb],L[:,si],d
