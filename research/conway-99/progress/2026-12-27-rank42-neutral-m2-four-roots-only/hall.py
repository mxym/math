def hallform(A,sv,case,hot):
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
    # If p-mate and remote H neighbor of a diagonal C3 are both nonpositive, its X common count with F3_i is zero.
    # When that diagonal is an edge its unique common point is ordinary and fixed by f, so all ordinary incidence and shore degrees agree there.
    for j0 in range(2):
     if L3[j0]in FF[j0] and (L3[j0]^1)not in FF[j0] and sr3[j0]!=1 and L3[j0]in pa and bm[j0]:
      # On remote cells pa lists both p-local neighbors; ordinary endpoints can never lie in both C3 and F3 neighborhoods in this situation.
      if ii>14:
       vg=(r<4)|((c==f)&(int(L3[0]in pa)==b1)&(int(L3[1]in pa)==b2));vv&=vg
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
 ng=len(keys);nbh=[set()for _ in range(ng)]
 for i,j in edges:nbh[i].add(j);nbh[j].add(i)
 ngood={i for i in range(ng)if nbh[i]};keep=(typ<0)|np.isin(typ,list(ngood));tt=typ[keep];nb=keep.sum();a=np.flatnonzero(tt>=0)
 A0=coo_matrix((np.ones(len(a),np.int32),(tt[a],a)),shape=(ng,nb)).tocsr();hr=[];hc=[];hv=[];hs=0
 for group in sh.values():
  rr=[keys[u]for u in group if keys[u]in ngood];nbsets={frozenset(nbh[i])for i in rr}
  if len(nbsets)<=8:
   sets={frozenset()}
   for s0 in nbsets:sets|={s0|s1 for s1 in sets}
  else:
   sets=nbsets|{x|y for x,y in combinations(nbsets,2)}
  for tar in sets:
   if not tar:continue
   src={i for i in rr if nbh[i]<=tar};pl=src-tar;mi=tar-src
   if not pl:continue
   hr.extend([hs]*(len(pl)+len(mi)));hc.extend(sorted(pl));hc.extend(sorted(mi));hv.extend([1]*len(pl)+[-1]*len(mi));hs+=1
 H=coo_matrix((np.array(hv,np.int32),(hr,hc)),shape=(hs,ng)).tocsr();return Ex[:,keep],bx,vstack([Lu[:,keep],H@A0],format='csr'),np.r_[d,np.zeros(hs,np.int32)]
