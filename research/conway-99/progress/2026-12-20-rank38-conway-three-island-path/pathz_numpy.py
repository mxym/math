"""Independent 44-site RREF and quadratic tests for the four mandatory zero sites."""
import sys,itertools,collections,numpy as np
p,q=map(int,sys.argv[1:3]);H=((1,4),(1,5),(2,3),(2,6),(3,5),(4,6),(5,6));P=list(itertools.permutations(range(7)));U=np.uint8
pairs=list(itertools.combinations(range(8),2))
anc=np.zeros((784,44),dtype=np.int16)
for i,(a,b) in enumerate(itertools.product(pairs,repeat=2)):
 anc[i,28+np.array(a)]=1;anc[i,36+np.array(b)]=1
def rref(M):
 n=len(M);T=np.c_[M.copy().astype(np.int16),np.eye(n,dtype=np.int16)];r=0;piv=[]
 for j in range(n):
  nz=np.flatnonzero(T[r:,j]%7)
  if not len(nz):continue
  i=r+int(nz[0]);T[[i,r]]=T[[r,i]];T[r]=T[r]*pow(int(T[r,j]),-1,7)%7;v=T[:,j].copy();v[r]=0;T=(T-v[:,None]*T[r])%7;r+=1;piv.append(j)
 return np.array(piv),T[:,n:]
def check(src):
 a=src.split();d=int(a[1]);dm=list(map(int,a[2:9]));h=[int(v,16) for v in a[9:]];assert len(h)==16
 A=np.zeros((44,44),dtype=np.int16)
 def ed(i,j):A[i,j]=A[j,i]=1
 for k in range(3):
  for i,j in [(0,1),(0,2),(0,3),(0,4),(1,2),(3,4),(5,6),(1,5),(3,5),(2,6),(4,6)]:ed(7*k+i,7*k+j)
 for i,j in itertools.combinations((0,7,14),2):ed(i,j)
 for i,dd in enumerate(dm):
  for j in range(i):
   if dd>>j&1:ed(21+i,21+j)
  for k,u in enumerate((i,P[p][i],P[q][i])):
   for v in H[u]:ed(21+i,7*k+v)
 for i,word in enumerate(h,28):
  for j in range(i):
   if word>>j&1:ed(i,j)
 for i,word in enumerate(h,28):assert sum(int(x)<<j for j,x in enumerate(A[i]))==word
 caps=2-A-A@A;np.fill_diagonal(caps,2);assert caps.min()>=0
 M=(4+3*np.eye(44,dtype=np.int16)-A)%7;pivot,E=rref(M);r=len(pivot);assert r<=38
 ends=[i for i in range(7) if dm[d]>>i&1]
 groups=[]
 for z in range(3):
  B=anc.copy();B[:,21+d]=1
  if z<2:B[:,21+ends[z]]=1
  leg=np.all(B@A+B<=2,axis=1)&(~np.any((B@(caps==0).astype(np.int16))*B>0,axis=1))
  B=B[leg];b=(4-B)%7;y=b@E.T%7;in0=np.all(y[:,r:]==0,axis=1)
  if r>=37:
   if r==38:in0&=np.sum(b[:,pivot]*y[:,:r],axis=1)%7==0
   B=B[in0]
  groups.append(B)
 if all(len(g) for g in groups):
  metrics=collections.Counter(); print('joint source',src.strip())
  for gi,group in enumerate(groups):print('kind',gi,'size',len(group),'two-wing masks',[hex(sum(int(a)<<(i-28) for i,a in enumerate(z) if i>=28)) for z in group])
  # A slower direct 48-site check is needed only if each of the three mandatory kinds has at least one label.
  for u,v in itertools.product(groups[0],groups[1]):
   for w,t in itertools.combinations(groups[2],2):
    B=np.vstack((u,v,w,t));Z=np.zeros((4,4),dtype=np.int16);Z[2,3]=Z[3,2]=1
    G=np.block([[A,B.T],[B,Z]])
    upper=G@G+G
    if np.max(np.triu(upper,1))>2:
     i,jj=map(int,np.argwhere(np.triu(upper,1)>2)[0]);metrics['pair violation']+=1;print('four masks',*[hex(sum(int(a)<<(i-28)for i,a in enumerate(z)if i>=28))for z in B],'old/new pair',i,jj,'common+edge',int(upper[i,jj]));continue
    rr=len(rref((4+3*np.eye(48,dtype=np.int16)-G)%7)[0]);assert rr>38;metrics['rank %s'%rr]+=1;print('four masks',*[hex(sum(int(a)<<(i-28)for i,a in enumerate(z)if i>=28))for z in B],'full rank',rr)
  print('quartets',dict(metrics))
 return r,tuple(map(len,groups))
Hh=collections.Counter();ind=0;total=0
for l in sys.stdin:
 if not l.startswith('G44 '):continue
 r,counts=check(l);Hh[r]+=1;total+=1;ind+=int(all(counts))
print('checked',total,'source ranks',dict(sorted(Hh.items())),'each kind individually nonempty',ind)
