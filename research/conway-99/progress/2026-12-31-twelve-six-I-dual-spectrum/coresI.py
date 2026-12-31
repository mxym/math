from pathlib import Path as P
import itertools,sys,numpy as np,collections, functools
def sectors(i,data):
 F,n,E,pool=data;n=n.copy();sp=len(n)-(16 if pool>=41 else 15);n[sp:]=0;assert sum(n)+pool==99
 W=F[:,4:8].sum(1)-F[:,:4].sum(1);I=np.repeat(np.flatnonzero(W==-2),n[W==-2]);wh=np.r_[np.arange(4),I];T=F[wh];A=np.zeros((26,26),int);A[:,:4]=(T[:,:4]<0);A[:4,:]=A[:,:4].T;wing=(T[:,:4]<0)@(1<<np.arange(4));bm=(T[:,4:8]<0)@(1<<np.arange(4));se=[]
 # Verify that all odd vertices avoid the four actual triangle partners, wh[4:8].
 assert np.array_equal(wh[:8],np.arange(8)) and not np.any(F[(abs(W)==1)&(n>0),8:12])
 assert sorted(sum(wing==z)for z in (1,2,4,8))==[2,2,3,3]
 for z0 in (1,2,4,8):assert len(set(wh[(wing==z0)&(np.arange(26)>=8)]))<=1
 for m0 in (3,5,6,9,10,12):assert len(set(wh[(wing==0)&(bm==m0)&(np.arange(26)>=8)]))<=1
 pos=(F[:4,4:8]>0).astype(int);ds=(T[:,:4]<0).astype(int)@pos
 for a in range(8,26):
  for b in range(a):
   if b<8:continue
   A1=wing[a];A2=wing[b];v1=bm[a];v2=bm[b];s=v1&v2
   ok=not any((s>>k&1) and (ds[a,k]==0 or ds[b,k]==0)for k in range(4))
   sector=(A1,A2)in[(1,4),(4,1),(2,8),(8,2)]or A1==A2==0 and v1+v2==15
   assert not ok or sector
 for a in range(8,26):
  c=wing[a]
  if not c:continue
  # Every same-wing ordinary vertex escaping all three negative labels must have W=+1.
  for h in range(8,len(F)):
   if not n[h] or int((F[h,:4]<0)@(1<<np.arange(4)))!=c:continue
   if not np.any((T[a,4:8]<0)&(F[h,4:8]<0)):assert W[h]==1
 assert [sum(n[(W==1)&((F[:,:4]<0)@(1<<np.arange(4))==m)])for m in (1,2,4,8)]==[2,2,1,1]
 for l,r,wingp in [(1,4,1),(2,8,1),(3,12,0),(5,10,0),(6,9,0)]:
  L=np.flatnonzero(wing==l)if wingp else np.flatnonzero((wing==0)&(bm==l));R=np.flatnonzero(wing==r)if wingp else np.flatnonzero((wing==0)&(bm==r));opt=set()
  for mask in range(1<<(len(L)*len(R))):
   ed=[(a,b)for j,(a,b)in enumerate(itertools.product(range(len(L)),range(len(R))))if mask>>j&1];du=collections.Counter(x for x,y in ed);dv=collections.Counter(y for x,y in ed)
   if wingp and len(ed)>1 or max(du.values(),default=0)>2 or max(dv.values(),default=0)>2 or any(du[a]==dv[b]==2 for a,b in ed):continue
   key=min(tuple(sorted((p[a],q[b])for a,b in ed))for p in itertools.permutations(L)for q in itertools.permutations(R));opt.add(key)
  se.append(sorted(opt))
 for ed in itertools.product(*se):
  k=sum(map(len,ed))
  if k not in (4,5,6):continue
  g=A.copy()
  for a,b in itertools.chain.from_iterable(ed):g[a,b]=g[b,a]=1
  yield k,g,wh,F,n,sp,pool
