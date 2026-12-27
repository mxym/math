def charts6(hc,tt):
 # Unique negative edge classes: c with mate U, two other U, c with remote, U with remote, or two remote.
 for mode in ('cu','uu','cr','ur','rr'):
  nc=int(mode in('cu','cr'));sgu=-int(mode=='cu')
  # p-star tags: 0=c,1=u*,2=other U-,3=other U0. The (0,1) edge is compulsory.
  np0=5+sgu;z0=7-sgu;pa=[(0,1)];qq=int(mode=='uu');pa += [(2,2)]*qq+[(2,3)]*(np0-2*qq)+[(3,3)]*((z0-np0+2*qq)//2);assert len(pa)==7
  # c-star tags: 0=p,1=u*,2=other positive,3=other X-,4=other X0,5=ordinary neutral.
  nn=[0,0,1+nc,nc+sgu,hc-2-2*nc-int(sgu==0),14-hc]
  if min(nn)<0:continue
  def gen(a,z):
   if not any(a):
    if sum(j<5 for i,j in z)==tt:yield tuple(z)
    return
   i=next(j for j,n in enumerate(a)if n);b=list(a);b[i]-=1
   for j in range(z[-1][1]if z and z[-1][0]==i else i,6):
    if not b[j]or i==j==2:continue
    b[j]-=1;yield from gen(b,z+[(i,j)]);b[j]+=1
  for ca in gen(nn,[(0,1)]):yield mode,sgu,tuple(pa),ca
def zslot(ch,nt):
 labels=tuple(j for v in ch for j in v);tf=lambda x:tuple(x.count(i)for i in range(nt));di=Counter()
 for i,l in enumerate(labels):di[(1,l,tf((labels[i^1],)))]+=1
 for i,j in combinations(range(14),2):
  if i^1!=j:di[(0,-1,tf((labels[i],labels[j])))]+=1
 di[(2,-1,tf(labels))]+=1;return sorted(di),di
def pair6(M,bc,ne,cs,hc,mode,sgu,pa,ca):
 r,s,k,h,q,dp,l,B,N,c,u,y,da=cs.T;p=r==0;U=(r==1)|(r==2);C=r==4;X=r<4;R=r==3;ad=U|C;S=r==2;O=(r>=4);Y=X|C
 # c has exactly nc neighbors of sign minus, u* is its unique p-neighbor other than c itself.
 nc=int(mode in('cu','cr'));ky,zp=zslot(pa,4);lz,zc=zslot(ca,6);npa=len(ky)
 bp=(~(s==-1)|((N<=1)&(~C|(N==nc))))&(~S|(s==sgu))
 q1=(s==-1)&(N==1);kind=('c'if 'c'in mode else'')+('u'if 'u'in mode else'')+('r'if 'r'in mode else'')
 bp&=~(q1&((C&('c'not in kind))|(U&('u'not in kind))|(R&('r'not in kind))))
 if mode in ('cu','uu'):bp&=~((mode=='cu')&q1&U&~S)
 if mode=='cr':bp&=~(q1&R&(c==0))
 if mode=='ur':bp&=~(q1&R&(c!=0))
 ptag=np.select([C,S,U&(s==-1),U&(s==0)], [0,1,2,3],default=-2)
 ctag=np.select([p,S,X&(s==1),X&(s==-1),X&(s==0),O&(s==0)],range(6),default=-2)
 outs=[];pk=[];ck=[]
 def stage(tag,nn,ed,mode,where):
  return bp&(np.where(where,2,np.where(ed,1,0))==mode)&((tag==nn)if mode==1 else True)
 for ja,(st,t0,v)in enumerate(ky):
  c0,u0,qn,nn=v;g0=stage(ptag,t0,ad,st,p)&(c==c0)&(u==u0+qn+nn)
  if not g0.any():continue
  for jb,(zt,tt,w)in enumerate(lz):
   pp,uc,apos,qu,nu,ou=w
   if u0!=uc:continue
   # p and c each see itself 0: pp is actual adjacency to p, c0 to c.
   g=g0&stage(ctag,tt,c>0,zt,C)&(ad==pp)&(da==pp+uc+apos+qu+nu)
   # u* is the unique overlap of N(p),N(c), so count it ONCE below. p positive, c negative and u* is nonpositive.
   QX=qn+qu+(u0 if sgu==-1 else 0);NX=(nn+nu+(u0 if sgu==0 else 0));PX=pp+apos
   g&=(QX+c0<=N)&(PX<=B)&(N-c+B+NX<=h)&(c0+ou<=14-h)
   # each active negative edge has its true partner in the indicated shell of p.
   if mode=='uu':g&=~(q1&U&(qn==0))
   if mode=='ur':g&=~(q1&R&(qn==0))
   if mode=='cu':g&=~(q1&C&(uc==0))
   # c's p mate is situated in both neighborhoods; N=1 only at physical edge endpoints (negative star outside populations).
   ix=np.flatnonzero(g);outs.extend(ix);pk.extend([ja]*len(ix));ck.extend([jb]*len(ix))
 if not outs:return
 ii=np.asarray(outs,np.int32);ip=np.asarray(pk,np.int32);ic=np.asarray(ck,np.int32);t=lambda v:np.asarray(v[ii],np.int32)
 rows=[];rhs=[];le=[];d=[];e=lambda v,b:(rows.append(csr_matrix(np.asarray(v,np.int32)[None,:])),rhs.append(b))
 for j,el in enumerate(ky):e(ip==j,zp[el])
 for j,el in enumerate(lz):e(ic==j,zc[el])
 pgrp=[(np.array([k[0]==1 and k[1]==j for k in ky],np.int32)[ip],np.array([k[2][j]for k in ky],np.int32)[ip],sum(i==j for v in pa for i in v))for j in range(4)]
 cgrp=[(np.array([k[0]==1 and k[1]==j for k in lz],np.int32)[ic],np.array([k[2][j]for k in lz],np.int32)[ic],sum(i==j for v in ca for i in v))for j in range(6)]
 base=[(t(X),t(h),36),(t(s==1),t(B),6),(t(s==-1),t(N),17),(t(C),t(c),1),(t(U),t(u),13),(t(p),t(ad),1),(t(Y),t(y),37),(t(X*c),t(da),hc)]
 for v,dc,sz in pgrp+cgrp:
  e(v,sz);e(dc,14*sz)
  for w,ad,sw in base+[(v,dc,sz)]:
   e(v*ad-w*dc,0);e(dc*ad+v*ad-12*v*w,2*sz*sw)
  base.append((v,dc,sz))
 for w,sz in [('c',mode.count('c')),('u',mode.count('u')),('r',mode.count('r'))]:
  e(t(q1&(C if w=='c'else U if w=='u'else R)),sz)
 return vstack([csr_matrix(M[:ne,ii]),*rows],format='csr'),np.r_[bc[:ne],rhs],csr_matrix(-M[ne:,ii]),-np.array(bc[ne:])
