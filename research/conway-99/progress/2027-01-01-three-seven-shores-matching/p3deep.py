from p3 import *
def choices(f,prof):
 K=graph(f);bl,ls=prof;d=K[21:,21:].sum(axis=1);x=int(np.argmax(d));assert d[x]==2
 KM=(2+12*np.eye(28,dtype=int)-K-K@K)[x+21];ar=[[j+7*l for j in I for _ in range(KM[7*l+j])] for l in range(3)]
 assert all(len(v)==2 for v in ar);ms=[m for m in ls if m>>x&1];assert len(ms)==2
 classes=set()
 for v,w,z in product([0,1],repeat=3):
  item=[(ar[0][t],ar[1][t^v],ar[2][t^w],ms[t^z]) for t in [0,1]]
  item=tuple(sorted(item))
  if item[0][:3]==item[1][:3]:continue
  if any(sum(j%7==0 for j in t[:3])>=2 for t in item):continue
  for e in [0,1]:classes.add((item,e))
 for it,e in sorted(classes):
  A=np.zeros((30,30),dtype=int);A[:28,:28]=K;A[28,29]=A[29,28]=e
  for i,(a,b,c,m) in enumerate(it):
   jj=[a,b,c]+[u+21 for u in I if m>>u&1]
   A[28+i,jj]=1;A[jj,28+i]=1
  M=2+12*np.eye(30,dtype=int)-A-A@A
  if min(M.ravel())<0:continue
  yield it,e,A,M
def deepmodel(f,profile,choice):
 it,e,A,M=choice;b,l=profile;lc=Counter(l);bc=Counter(b)
 for t in it:lc[t[-1]]-=1
 lc={m:n for m,n in lc.items() if n};groups=[(False,m,n) for m,n in sorted(lc.items())]+[(True,m,n) for m,n in sorted(bc.items())];V=[];hub=[];upp=[]
 for h,(blind,m,n) in enumerate(groups):
  tr=[()] if blind else list(product(I,[7+i for i in I],[14+i for i in I]))
  for T in tr:
   if tuple(T) in [z[:3] for z in it]:continue
   if sum(q%7==0 for q in T)>1:continue
   ix=list(T)+[j+21 for j in I if m>>j&1]
   for mask in range(4):
    jj=ix+[28+i for i in range(2) if mask>>i&1];v=np.zeros(30,dtype=np.int8);v[jj]=1
    if any(M[i,j]<=0 for i,j in combinations(jj,2)) or (v+A@v>2).any():continue
    V.append(v);hub.append(h);upp.append(min(n,1 if len(jj)>=3 else 11))
 V=np.array(V);pi,pj=np.triu_indices(30)
 H=csr_matrix((V[:,pi]*V[:,pj]).T);r=M[pi,pj];G=csr_matrix((np.ones(len(hub),int),(hub,np.arange(len(hub)))),shape=(len(groups),len(hub)))
 H=vstack([H,G]);r=np.r_[r,[n for _,m,n in groups]];z=V[:,:21]@np.array([1<<i for i in range(21)]);keep=np.flatnonzero(z)
 keys,idx=np.unique(z[keep],return_inverse=True);Z=csr_matrix((np.ones(len(keep),int),(idx,keep)),shape=(len(keys),len(hub)))
 H=vstack([hstack([H,csr_matrix((len(r),len(keys)),dtype=int)]),hstack([Z,eye(len(keys),format='csr',dtype=int)])]).tocsr()
 return H,np.r_[r,np.ones(len(keys),int)],np.r_[upp,np.ones(len(keys),int)]
