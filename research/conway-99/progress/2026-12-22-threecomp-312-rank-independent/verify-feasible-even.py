"""Imports the earlier 312 capsule as a mathematical library; no rank filtering of the near inventory."""
import runpy,sys
if len(sys.argv)<2:raise SystemExit('usage: python verify-all312.py PATH_TO_312_NEAR_RANK40_VERIFIER [--frontier] [--jobs N]')
base=runpy.run_path(sys.argv[1]);globals().update({k:v for k,v in base.items() if not k.startswith('__')});
def every_near_312():
 ix=(3,1,2);gs,inp,P=four(ix,0);_,_,R=four(ix,1);fa=np.array(P,dtype=np.int64);fb=np.array(R,dtype=np.int64)
 A,p,q,zp,zq,zf,K,_=inp; G=np.block([[A,p[:,None],q[:,None]],[p[None,:],np.array([[0,0]])],[q[None,:],np.array([[0,0]])]])
 Q=27*np.eye(37,dtype=np.int64)-9*G+1;den,IQ=rational_inv(Q)
 sel=pkeep(gs,fa);fa=fa[sel]
 a,ia=np.unique(fa.ravel(),return_inverse=True);ia=ia.reshape(fa.shape)
 b,ib=np.unique(fb.ravel(),return_inverse=True);ib=ib.reshape(fb.shape)
 atext=((a[:,None]>>np.arange(35))&1).astype(np.int64); btext=((b[:,None]>>np.arange(35))&1).astype(np.int64)
 X=1-9*np.column_stack((atext,np.ones(len(a),dtype=int),np.zeros(len(a),dtype=int)));Y=1-9*np.column_stack((btext,np.zeros(len(b),dtype=int),np.ones(len(b),dtype=int)))
 exact=np.array(sorted((1<<i)|(1<<j) for i,j in combinations(range(35),2) if K[i,j]==2),dtype=np.int64)
 xp=X@IQ;yp=Y@IQ;dx=28*den-(xp*X).sum(1);dy=28*den-(yp*Y).sum(1)
 gd=np.empty((len(a),len(b)),dtype=bool)
 for i in range(0,len(a),64):
  t=a[i:i+64,None]&b; wt=np.bitwise_count(t);dot=den-xp[i:i+64]@Y.T;assert np.max(abs(dot))<=29*den
  gd[i:i+64]=((wt<2)|((wt==2)&np.isin(t,exact)))&(dot*dot<=dx[i:i+64,None]*dy)
 rows=ia[:,:3];qs=ib[:,:3];P3=(den*(27*np.eye(3,dtype=np.int64)+1))-(xp[rows]@X[rows].transpose(0,2,1));Q3=(den*(27*np.eye(3,dtype=np.int64)+1))-(yp[qs]@Y[qs].transpose(0,2,1));PQ=den-xp@Y.T
 qa=np.empty((len(a),(len(fb)+7)//8),dtype=np.uint8)
 for t in range(0,len(a),8):qa[t:t+8]=np.packbits(gd[t:t+8][:,ib].all(2),axis=1)
 count=Cpass=0;S=[]
 for k,ids in enumerate(ia):
  ixq=np.flatnonzero(np.unpackbits(np.bitwise_and.reduce(qa[ids],axis=0))[:len(ib)])
  count+=len(ixq)
  for z in range(0,len(ixq),256):
   iq=ixq[z:z+256];cross=PQ[ids[:3][None,:,None],qs[iq][:,None,:]];Z=np.empty((len(iq),6,6),dtype=np.int64);Z[:,:3,:3]=P3[k];Z[:,3:,3:]=Q3[iq];Z[:,:3,3:]=cross;Z[:,3:,:3]=cross.transpose(0,2,1)
   # Floating eigenvectors PROPOSE cheap integer certificates only. Nothing
   # is removed for a floating eigenvalue. Every negative quadratic form
   # is recomputed exactly with |w_j|<=1025 and |Zij|<=29*den.
   assert np.max(abs(Z))<=29*den
   vals,vecs=np.linalg.eigh(Z.astype(np.float64)); w=np.rint(1024*vecs[:,:,0]).astype(np.int64);assert np.max(abs(w))<=1025 and 6*6*1025**2*(29*den)<2**63
   negative=((w[:,None,:]@Z@w[:,:,None]).ravel()<0)
   for j in np.flatnonzero(~negative):
    if psd_exact(Z[j]):
     S.append([fa[k].tolist(),fb[iq[j]].tolist()]);Cpass+=1
  if (k+1)%2500==0:print('p-decks',k+1,'per-pair candidates',count,'exact PSD',Cpass,flush=True)
 print('rank-independent frontier',len(ia),len(ib),count,Cpass,flush=True)
 assert Cpass==352852
 return S
def full312(argv):
 import hashlib,json,sys
 from collections import Counter
 import multiprocessing as mp,time
 global REPSFULL
 start=time.monotonic();S=every_near_312();REPSFULL,full,order=orbit_subset(getgs((3,1,2)),S);assert (len(REPSFULL),full,order)==(176493,705704,4)
 sig=hashlib.sha256(json.dumps(sorted(REPSFULL),separators=(',',':')).encode()).hexdigest();assert sig=='8edb3d30847bb140a8ef4e09425e04fb8ba6f92df294d04aa9f645b6fb273647'
 print('ALL NEAR',len(REPSFULL),full,order,sig,'seconds',round(time.monotonic()-start,2),flush=True)
 if '--frontier' in argv:return
 workers=int(argv[argv.index('--jobs')+1]) if '--jobs' in argv else 1
 spans=[(j,min(j+200,len(REPSFULL))) for j in range(0,len(REPSFULL),200)]; H=Counter();bad=[];done=0
 if workers>1:
  pool=mp.get_context('fork').Pool(workers);it=pool.imap_unordered(fullcheck,spans)
 else:pool=None;it=map(fullcheck,spans)
 for z,bb in it:
  H.update(z);bad+=bb;done+=sum(z.values())
  if done%5000==0 or bb:print('far-anchors',done,dict(H),'open',bad[:4],flush=True)
 if pool:pool.close();pool.join()
 print('ALL DONE',done,sorted(H.items(),key=str),'open',bad,'seconds',round(time.monotonic()-start,2),flush=True)
 assert done==176493 and not bad
def fullcheck(pair):
 q=Counter();bad=[]
 for j in range(*pair):
  r,u,v,g,p,st=test_anchor_ix((3,1,2),REPSFULL[j]);q[r]+=1
  if u is None or st!=0:bad.append((j,r,u,st))
 return dict(q),bad
if __name__=='__main__':full312(sys.argv[1:])
