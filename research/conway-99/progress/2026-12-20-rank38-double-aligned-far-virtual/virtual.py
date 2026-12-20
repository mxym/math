"""Fixed 99-point graph check. NumPy and Node.js; no numerical solvers."""
from itertools import combinations,product
from pathlib import Path
import numpy as np,sys,json
data=json.loads(Path(__file__).with_name('virtual-data.json').read_text())
DATA=data['catalogue']; KEEP=set(data['keep'])
LA=np.array([z for z in combinations(range(12),2) if z[0]^1!=z[1]],int);ix=np.array([p+(12+b,12+c)+(24+d,24+e) for p in map(tuple,LA.tolist()) for b,c in LA.tolist() for d,e in LA.tolist()],int)

def mat_rank(A):
 A=A.copy()%7;n,d=A.shape;I=[];r=0
 for j in range(d):
  opt=np.flatnonzero(A[r:,j])
  if not len(opt):continue
  k=r+int(opt[0]);A[[k,r]]=A[[r,k]];A[r]=A[r]*pow(int(A[r,j]),-1,7)%7
  for i in range(n):
   if i!=r and A[i,j]:A[i]=(A[i]-A[i,j]*A[r])%7
  I.append(j);r+=1
  if r==n:break
 return A,I
def kin(A):
 R,pi=mat_rank(A);F=sorted(set(range(A.shape[1]))-set(pi));B=np.zeros((A.shape[1],len(F)),int)
 for i,j in enumerate(F):B[j,i]=1
 for i,p in enumerate(pi):B[p]=-R[i,F]%7
 assert not np.any(A@B%7);return B
def inv(A):
 n=A.shape[0];R,pi=mat_rank(np.c_[A,np.eye(n,dtype=int)]);assert pi==list(range(n));return R[:,n:]
def batrank(R):
 A=R.copy()%7;n,d,_=A.shape;rank=np.zeros(n,int);det=np.ones(n,int);idx=np.arange(n);iv=np.array([0,1,4,5,2,3,6],int)
 for k in range(d):
  diag=np.diagonal(A[:,k:,k:],axis1=1,axis2=2);sel=np.any(diag,axis=1);p=k+np.argmax(diag!=0,axis=1)
  nz=np.any(A[:,k:,k:]!=0,axis=(1,2))
  # At a zero diagonal remainder, add one off-diagonal coordinate to another by congruence.
  hard=np.flatnonzero((~sel)&nz)
  if len(hard):
   m=d-k;where=np.argmax((A[hard,k:,k:]!=0).reshape(len(hard),-1),axis=1);u=k+where//m;v=k+where%m
   A[hard,u,:]=(A[hard,u,:]+A[hard,v,:])%7
   A[hard,:,u]=(A[hard,:,u]+A[hard,:,v])%7
   p[hard]=u
  t=A[idx,k,:].copy();A[idx,k,:]=A[idx,p,:];A[idx,p,:]=t
  t=A[idx,:,k].copy();A[idx,:,k]=A[idx,:,p];A[idx,:,p]=t
  z=A[:,k,k].copy();assert np.array_equal(z!=0,nz)
  det=det*np.where(nz,z,1)%7;rank+=nz
  if k+1<d:A[:,k+1:,k+1:]=(A[:,k+1:,k+1:]-A[:,k+1:,k,None]*A[:,None,k,k+1:]*iv[z,None,None])%7
 return rank,det


def star(pi,h,gamma,ss):
 h=np.array(h,int);pi=np.array(pi);W=np.zeros((39,39),int)
 for i,j in combinations(range(3),2):W[i,j]=W[j,i]=1
 for i in range(36):W[i//12,i+3]=W[i+3,i//12]=1;W[i+3,3+(i^1)]=1
 for i,p in enumerate(pi):
  for a,b in [(3+i,15+i),(15+i,27+i),(27+i,3+p)]:W[a,b]=W[b,a]=1
 D=(12*np.eye(39,dtype=int)+2-W-W@W)[3:,3:];A=W[3:,3:]
 kk=(h+3)%7-3
 for i in range(3):kk[12*i]-=sum(kk[12*i:12*i+12])
 k=np.r_[np.zeros(3,int),kk];T=3*np.eye(39,dtype=int)-W;Tk=T@k;assert not any(Tk%7)
 m=Tk//7;n=k-m;Nm=int(k@Tk//7);Nn=int(k@k-Nm);assert Nm%14==Nn%14==0
 v=ix[(np.sum(h[ix],axis=1)%7==0)&np.any(ix==ss,axis=1)]
 for a,b in combinations(range(6),2):v=v[D[v[:,a],v[:,b]]>0]
 cap=np.eye(36,dtype=np.int8)+A.astype(np.int8);v=v[(cap[v].sum(axis=1)<=2).all(1)]
 nrows=len(v);vm=-(kk[v].sum(1))//7;V=np.zeros((nrows,36),np.int8);V[np.arange(nrows)[:,None],v]=1
 B=np.c_[4-np.c_[np.zeros((len(v),3),int),V],vm,-vm]%7;G=np.empty((41,41),int);G[:39,:39]=T+4;G[:39,39]=G[39,:39]=m;G[:39,40]=G[40,:39]=n;G[39,39]=Nm//7;G[40,40]=-Nn//7;G[39,40]=G[40,39]=gamma
 _,p=mat_rank(G);r=len(p);J=G[np.ix_(p,p)];ds=int(batrank(J[None])[1][0]);qc=ds in (1,2,4)
 if r>38 or r==38 and not qc:return ['bad',r,ds]
 if r<37:return ['openResidual',r,ds]
 IF=inv(J);Y=B[:,p]@IF%7;delta=(B-Y@G[p,:])%7;rno=-(Y*B[:,p]).sum(1)%7;zero=np.all(delta==0,axis=1)
 X,Ys=np.where((zero[:,None])&((ds*np.arange(7 if r==37 else 1)**2%7)[None,:]==rno[:,None]))
 BB=B[X][:,p].astype(np.int16);y=Y[X].astype(np.int16);xy=Ys.astype(np.int16);V=V[X];v=v[X];NN=len(X);E=(y@BB.T+ds*xy[:,None]*xy[None,:])%7;ov=V@V.T
 kap=(V@A[ss].astype(np.int8))>0;C=(E==4)&(ov<=2);ee=(E==3)&(ov==1)&(~kap[:,None])&(~kap[None,:]);C|=ee;np.fill_diagonal(C,False)
 rm=np.packbits(C,axis=1,bitorder='little');em=np.packbits(ee,axis=1,bitorder='little');bc=[int.from_bytes(q.tobytes(),'little')for q in rm];be=[int.from_bytes(q.tobytes(),'little')for q in em]
 lab=[j for j in range(ss//12*12,ss//12*12+12)if j not in(ss,ss^1)]
 slots=[int.from_bytes(np.packbits(V[:,j],bitorder='little').tobytes(),'little')for j in lab]
 by=[int.from_bytes(np.packbits(V[:,j],bitorder='little').tobytes(),'little')for j in range(36)]
 cand=(1<<NN)-1;K=D[ss].copy().tolist();nodes=[0]*11;state=[]
 def dfs(mask,count,free,byneed):
  nodes[count]+=1
  if not mask:return not any(K) and all(kk in (0,1) for kk in byneed) and all(byneed[l]==(not kap[iv]) for l,iv in enumerate(state))
  options=[(free&slots[i],i)for i in range(10)if mask>>i&1]
  if any(not x for x,i in options):return False
  for l,z in enumerate(state):
   if not kap[z] and byneed[l]==0 and not(be[z]&free):return False
  x,i=min(options,key=lambda o:o[0].bit_count())
  while x:
   bit=x&-x;x-=bit;idx0=bit.bit_length()-1;inc=v[idx0];updates=[int(bool(be[z]&bit))for z in state];nd=sum(updates)
   if nd>(not kap[idx0]) or any(d and b for d,b in zip(updates,byneed)) or any(K[j]<=0 for j in inc):continue
   yf=free&bc[idx0]&~slots[i];new=byneed[:]
   if nd or kap[idx0]:yf&=~be[idx0]
   for at,ad in enumerate(updates):
    if ad:new[at]+=1;yf&=~be[state[at]]
   for j in inc:
    K[j]-=1
    if K[j]==0:yf&=~by[j]
   state.append(idx0)
   if dfs(mask^(1<<i),count+1,yf,new+[nd]):return True
   state.pop()
   for j in inc:K[j]+=1
  return False
 ans=dfs(1023,0,cand,[]);return [r,ds,NN,nodes,ans]

def vp(nam,pi,h,cs,ss):
 h=np.array(h,int);pi=np.array(pi);W=np.zeros((39,39),int)
 for i,j in combinations(range(3),2):W[i,j]=W[j,i]=1
 for i in range(36):W[i//12,i+3]=W[i+3,i//12]=1;W[i+3,3+(i^1)]=1
 for i,p in enumerate(pi):
  for a,b in [(3+i,15+i),(15+i,27+i),(27+i,3+p)]:W[a,b]=W[b,a]=1
 D=(12*np.eye(39,dtype=int)+2-W-W@W)[3:,3:];A=W[3:,3:]
 kk=(h+3)%7-3
 for i in range(3):kk[12*i]-=sum(kk[12*i:12*i+12])
 k=np.r_[np.zeros(3,int),kk];T=3*np.eye(39,dtype=int)-W;Tk=T@k;assert not any(Tk%7)
 m=Tk//7;n=k-m;Nm=int(k@Tk//7);Nn=int(k@k-Nm);assert Nm%14==Nn%14==0
 v=ix[(np.sum(h[ix],axis=1)%7==0)&np.any(ix==ss,axis=1)]
 for a,b in combinations(range(6),2):v=v[D[v[:,a],v[:,b]]>0]
 cap=np.eye(36,dtype=np.int8)+A.astype(np.int8);v=v[(cap[v].sum(axis=1)<=2).all(1)]
 nrows=len(v);vm=-(kk[v].sum(1))//7;V=np.zeros((nrows,36),np.int8);V[np.arange(nrows)[:,None],v]=1
 B=np.c_[4-np.c_[np.zeros((len(v),3),int),V],vm,-vm]%7;Dold=T+4;G=np.empty((41,41),int);G[:39,:39]=Dold;G[:39,39]=G[39,:39]=m;G[:39,40]=G[40,:39]=n;G[39,39]=Nm//7;G[40,40]=-Nn//7

 qr={1,2,4}
 for gamma in cs:
  G[39,40]=G[40,39]=gamma;_,p=mat_rank(G);r=len(p);J=G[np.ix_(p,p)];ds=int(batrank(J[None])[1][0]);d=38-r
  if r not in (35,36):continue
  I=inv(J);Y=B[:,p]@I%7;delta=(B-Y@G[p,:])%7;nr=-(Y*B[:,p]).sum(1)%7;zero=np.all(delta==0,axis=1);witt=d//2-int(d%2==0 and ((ds in qr)!=(d//2%2==0)))
  wide=np.zeros_like(B);wide[:,p]=Y;cands=[(np.flatnonzero(zero),-1)]
  if witt:
   pvs=np.flatnonzero(~zero);q=np.argmax(delta[pvs]!=0,axis=1);iv=np.array([0,1,4,5,2,3,6]);rr=delta[pvs]*iv[delta[pvs,q],None]%7
   rr,ids=np.unique(rr,axis=0,return_inverse=True)
   good0=(nr==0) if d==2 else np.isin((-ds)*nr%7,[0,1,2,4])
   for a,ray in enumerate(rr):cands.append((np.r_[np.flatnonzero(zero&good0),pvs[ids==a]],int(np.flatnonzero(ray)[0])))
  tt=ss+3;cap=[z for z in np.where(W[tt])[0]if z>=3 and (z-3)//12!=ss//12];assert len(cap)==2
  KL=(12*np.eye(39,dtype=int)+2-W-W@W)[tt]
  if W[cap[0],cap[1]]:raise AssertionError('expected nontriangle')
  nrays=len(cands)
  if not witt and np.any(~zero):pass
  for rid,(ids,tag) in enumerate(cands):
   ids=np.sort(ids);ww=v[ids]+3;VV=np.c_[np.zeros((len(ids),3),np.int16),V[ids]];ssq=wide[ids]
   def enc(x):
    lo=[];hi=[]
    for row in x:
     nm=sum(1<<int(i)for i in np.flatnonzero(row));lo.append(nm&((1<<32)-1));hi.append(nm>>32)
    return [lo,hi]
   prefix=[nam,ray0,int(gamma),rid,nrays]
   if len(ids)<10 or np.any(VV.sum(0)<KL):print(json.dumps({'bad':1,'prefix':prefix}),flush=True);continue
   capmin=min(cap,key=lambda q:int(sum(VV[:,q])));oc=[(int(j),1) for j in np.flatnonzero(VV[:,capmin])]
   D={'s':tt,'caps':list(map(int,cap)),'idx':list(range(len(ids))),'w':ww.tolist(),'nr':nr[ids].tolist(),'K':KL.tolist(),'Y':ssq[:,:39].tolist(),'base':(4*ssq[:,:39].sum(1)%7).tolist(),'tc':((ssq[:,39]-ssq[:,40])%7).tolist(),'vv':(vm[ids]%7).tolist(),
   'mask':enc(VV),'sat':enc(VV@(W+np.eye(39,dtype=int))>=2),'one':enc((KL==1)[None,:]),'forms':[],'radtag':tag>=0,'old_extra':(delta[ids,tag] if tag>=0 else np.zeros(len(ids),int)).tolist(),'rank':r,'disc':ds,'classes':oc,'capmin':int(capmin),'prefix':prefix}
   print(json.dumps(D,separators=(',',':')),flush=True)

def star34(pi,h,ss,mode_want,which):
 gamma=2
 h=np.array(h,int);pi=np.array(pi);W=np.zeros((39,39),int)
 for i,j in combinations(range(3),2):W[i,j]=W[j,i]=1
 for i in range(36):W[i//12,i+3]=W[i+3,i//12]=1;W[i+3,3+(i^1)]=1
 for i,p in enumerate(pi):
  for a,b in [(3+i,15+i),(15+i,27+i),(27+i,3+p)]:W[a,b]=W[b,a]=1
 D=(12*np.eye(39,dtype=int)+2-W-W@W)[3:,3:];A=W[3:,3:]
 kk=(h+3)%7-3
 for i in range(3):kk[12*i]-=sum(kk[12*i:12*i+12])
 k=np.r_[np.zeros(3,int),kk];T=3*np.eye(39,dtype=int)-W;Tk=T@k;assert not any(Tk%7)
 m=Tk//7;n=k-m;Nm=int(k@Tk//7);Nn=int(k@k-Nm);assert Nm%14==Nn%14==0
 v=ix[(np.sum(h[ix],axis=1)%7==0)&np.any(ix==ss,axis=1)]
 for a,b in combinations(range(6),2):v=v[D[v[:,a],v[:,b]]>0]
 cap=np.eye(36,dtype=np.int8)+A.astype(np.int8);v=v[(cap[v].sum(axis=1)<=2).all(1)]
 nrows=len(v);vm=-(kk[v].sum(1))//7;V=np.zeros((nrows,36),np.int8);V[np.arange(nrows)[:,None],v]=1
 B=np.c_[4-np.c_[np.zeros((len(v),3),int),V],vm,-vm]%7;G=np.empty((41,41),int);G[:39,:39]=T+4;G[:39,39]=G[39,:39]=m;G[:39,40]=G[40,:39]=n;G[39,39]=Nm//7;G[40,40]=-Nn//7;G[39,40]=G[40,39]=gamma
 _,p=mat_rank(G);r=len(p);J=G[np.ix_(p,p)];ds=int(batrank(J[None])[1][0]);qc=ds in (1,2,4)

 assert r==34 and qc
 IF=inv(J);Y=B[:,p]@IF%7;delta=(B-Y@G[p,:])%7;rno=-(Y*B[:,p]).sum(1)%7
 # The three selected old-null coordinates have rank 3 on the full physical bank (checked separately). Use an over-cover of every actually attained subspace.
 p0=[35,39,40];Z=delta[:,p0];vv_orig=v;V_orig=V
 for mode in [mode_want]:
  if mode==2 and ss<0:continue
  for aa in product(range(7),repeat=3):
   if (mode==0 and any(aa)) or (mode>0 and (not any(aa) or next(v for v in aa if v)!=1)):continue
   if list(aa)!=list(which):continue
   aa=np.array(aa,int)
   if mode==2:
    b0=max(np.where(aa)[0]);two=[i for i in range(3)if i!=b0];idx=np.flatnonzero((Z@aa)%7==0)
    xx=Z[idx][:,two]; yy=np.array(list(product(range(7),repeat=2)),int)
    m0,j=np.where(2*(xx@yy.T)%7==rno[idx,None]);X=idx[m0];coordsA=xx[m0];coordsB=yy[j]
   elif mode==1:
    b0=np.flatnonzero(aa)[0];idx=np.flatnonzero(np.all(Z%7==Z[:,b0,None]*aa[None,:]%7,axis=1))
    if len(idx)<10:print('F34ST',mode,aa.tolist(),len(idx),'capacity',flush=True);continue
    # In split4 with one prescribed isotropic direction, the residual quotient is the split plane. Parameterization (x,y,z,w) has norm 2xy+2zw; x is the pairing against the invisible line.
    yy=np.array(list(product(range(7),repeat=3)),int);xx=Z[idx,b0];m0,j=np.where(2*(xx[:,None]*yy[:,0]+(yy[:,1]*yy[:,2])[None,:])%7==rno[idx,None]);X=idx[m0];coordsA=np.c_[xx[m0],yy[j,1]];coordsB=np.c_[yy[j,0],yy[j,2]]
   else:
    # No image of the old coefficient radical in the ambient: it is enough to show no ten distinct physical words in the zero signature bank can supply the fixed station quotas.
    idx=np.flatnonzero(np.all(Z==0,axis=1))
    if len(idx)<10 or np.any(V_orig[idx].sum(0)<D[ss]):print('F34ST',mode,aa.tolist(),len(idx),'capacity',flush=True);continue
    print('F34ST',mode,aa.tolist(),len(idx),'zero-open',flush=True);continue
   assert len(X)<=4800,('unexpected size',len(X))
   BB=B[X][:,p].astype(np.int16);y=Y[X].astype(np.int16);ca=coordsA.astype(np.int16);cb=coordsB.astype(np.int16);V=V_orig[X];v=vv_orig[X];NN=len(X);dl=ca@cb.T;E=(y@BB.T+dl+dl.T)%7;ov=V@V.T
   kap=(V@A[ss].astype(np.int8))>0;C=(E==4)&(ov<=2);ee=(E==3)&(ov==1)&(~kap[:,None])&(~kap[None,:]);C|=ee;np.fill_diagonal(C,False)
   rm=np.packbits(C,axis=1,bitorder='little');em=np.packbits(ee,axis=1,bitorder='little');bc=[int.from_bytes(q.tobytes(),'little')for q in rm];be=[int.from_bytes(q.tobytes(),'little')for q in em]
   lab=[j for j in range(ss//12*12,ss//12*12+12)if j not in(ss,ss^1)]
   slots=[int.from_bytes(np.packbits(V[:,j],bitorder='little').tobytes(),'little')for j in lab]
   by=[int.from_bytes(np.packbits(V[:,j],bitorder='little').tobytes(),'little')for j in range(36)]
   cand=(1<<NN)-1;K=D[ss].copy().tolist();nodes=[0]*11;state=[]
   def dfs(mask,count,free,byneed):
    nodes[count]+=1
    if not mask:return not any(K) and all(kk in (0,1) for kk in byneed) and all(byneed[l]==(not kap[iv]) for l,iv in enumerate(state))
    options=[(free&slots[i],i)for i in range(10)if mask>>i&1]
    if any(not x for x,i in options):return False
    for l,z in enumerate(state):
     if not kap[z] and byneed[l]==0 and not(be[z]&free):return False
    x,i=min(options,key=lambda o:o[0].bit_count())
    while x:
     bit=x&-x;x-=bit;idx0=bit.bit_length()-1;inc=v[idx0];updates=[int(bool(be[z]&bit))for z in state];nd=sum(updates)
     if nd>(not kap[idx0]) or any(d and b for d,b in zip(updates,byneed)) or any(K[j]<=0 for j in inc):continue
     yf=free&bc[idx0]&~slots[i];new=byneed[:]
     if nd or kap[idx0]:yf&=~be[idx0]
     for at,ad in enumerate(updates):
      if ad:new[at]+=1;yf&=~be[state[at]]
     for j in inc:
      K[j]-=1
      if K[j]==0:yf&=~by[j]
     state.append(idx0)
     if dfs(mask^(1<<i),count+1,yf,new+[nd]):return True
     state.pop()
     for j in inc:K[j]+=1
    return False

   ans=dfs(1023,0,cand,[]);assert not ans;print('F34ST',mode,','.join(map(str,aa)),len(idx),NN,nodes,int(ans),flush=True)

def exc34(pi,h):
 h=np.array(h,int);pi=np.array(pi);W=np.zeros((39,39),int)
 for i,j in combinations(range(3),2):W[i,j]=W[j,i]=1
 for i in range(36):W[i//12,i+3]=W[i+3,i//12]=1;W[i+3,3+(i^1)]=1
 for i,p in enumerate(pi):
  for a,b in [(3+i,15+i),(15+i,27+i),(27+i,3+p)]:W[a,b]=W[b,a]=1
 D=(12*np.eye(39,dtype=int)+2-W-W@W)[3:,3:];A=W[3:,3:]
 kk=(h+3)%7-3
 for i in range(3):kk[12*i]-=sum(kk[12*i:12*i+12])
 k=np.r_[np.zeros(3,int),kk];T=3*np.eye(39,dtype=int)-W;Tk=T@k;assert not any(Tk%7)
 m=Tk//7;n=k-m;Nm=int(k@Tk//7);Nn=int(k@k-Nm);assert Nm%14==Nn%14==0
 v=ix[np.sum(h[ix],axis=1)%7==0]
 for a,b in combinations(range(6),2):v=v[D[v[:,a],v[:,b]]>0]
 cap=np.eye(36,dtype=np.int8)+A.astype(np.int8);v=v[(cap[v].sum(axis=1)<=2).all(1)]
 nrows=len(v);vm=-(kk[v].sum(1))//7;V=np.zeros((nrows,36),np.int8);V[np.arange(nrows)[:,None],v]=1
 B=np.c_[4-np.c_[np.zeros((len(v),3),int),V],vm,-vm]%7;Dold=T+4;G=np.empty((41,41),int);G[:39,:39]=Dold;G[:39,39]=G[39,:39]=m;G[:39,40]=G[40,:39]=n;G[39,39]=Nm//7;G[40,40]=-Nn//7

 G[39,40]=G[40,39]=2;_,p=mat_rank(G);r=len(p);assert r==34;J=G[np.ix_(p,p)];Y=B[:,p]@inv(J)%7;delta=(B-Y@G[p,:])%7;_,q=mat_rank(delta);assert len(v)==11336 and q==[35,39,40];x=delta[:,q]
 
 info=[]
 for mode in range(3):
  for aa in product(range(7),repeat=3):
   if mode==0 and any(aa) or mode>0 and (not any(aa) or next(y for y in aa if y)!=1):continue
   if mode==0:ok=np.all(x==0,axis=1)
   elif mode==1:
    j=next(i for i in range(3)if aa[i]);ok=np.all((x-x[:,j,None]*aa)%7==0,axis=1)
   else:ok=(x@aa)%7==0
   vv=V[ok].astype(np.int16);bad=np.flatnonzero((vv.T@vv-D).ravel()<0);bc=vv.sum(0)
   info.append((mode,aa,int(ok.sum()),len(bad),int(np.argmin(bc)),int(bc.min())))
 assert [sum(m==e and not nb for m,a,n,nb,s,bs in info) for e in range(3)]==[0,4,57]
 print('exceptional full pair capacity:',[sum(m==e and not nb for m,a,n,nb,s,bs in info) for e in range(3)],flush=True)
 for md,aa,n,nb,s,bs in info:
  if nb:continue
  star34(pi,h,0 if md==2 else s,md,aa)


if len(sys.argv)<2:raise SystemExit('use high, inputs, or exceptional; optionally append family#ray keys')
mode=sys.argv[1];given=set(sys.argv[2:]);assert given<=KEEP
for nam,(pi,hs) in DATA:
 for ray0,h in enumerate(hs):
  key=nam+'#'+str(ray0)
  if key not in KEEP or given and key not in given:continue
  if mode=='high':
   for gamma in range(7):
    ans=star(pi,h,gamma,0);assert ans[0]=='openResidual' or len(ans)==5 and ans[-1] is False
    print('VSTAR',nam,ray0,gamma,json.dumps(ans,separators=(',',':'),default=int),flush=True)
  elif mode=='inputs':vp(nam,pi,h,range(7),0)
  elif mode=='exceptional':
   if key=='35_51#7':exc34(pi,h)
  else:raise SystemExit('unknown mode')
