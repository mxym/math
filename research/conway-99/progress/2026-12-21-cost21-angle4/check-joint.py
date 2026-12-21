import numpy as np
from itertools import permutations,combinations
from collections import Counter,defaultdict
M=np.array([[w>>i&1 for w in [53,77,83,106,154,166,169,212]]for i in range(8)],int);MN=M.T
D=lambda M:[(i,j)for i,j in combinations(range(8),2)if sum(M[i]*M[j])==1]
P=D(M);N=D(MN)
adj=np.block([[np.zeros((8,8),int),M],[M.T,np.zeros((8,8),int)]])
parts=[([0,4,8,10],[1,2,3,9,12,13],[5,6,7,11,14,15]),([1,5,11,13],[2,3,4,8,9,12],[0,6,7,10,14,15]),([2,6,9,15],[3,4,5,8,11,12],[0,1,7,10,13,14]),([3,7,12,14],[0,1,2,9,10,13],[4,5,6,8,11,15])]
cs=[]
for A,B,C in parts:
 for s in (2,3):
  E=[A[0],A[s]];F=[A[1],A[5-s]]
  sg=[(1 if i<8 else -1)*((i in B)-(i in C)) for i in range(16)]
  cs.append((E,F,sg))
def vb(X):
 assert X.dtype==np.int64 and np.array_equal(X,X.T)
 # Only a directly evaluated integral negative form can reject.
 if np.linalg.eigvalsh(X)[0]>-1e-6:return True
 _,V=np.linalg.eigh(X)
 for sc in (8,32,128,512,2048,8192):
  a=np.rint(V[:,0]*sc).astype('int64')
  assert len(X)**2*int(np.abs(X).max())*(sc+1)**2<2**63
  if a@(X@a)<0:return False
 return True
def second(B):
 return 44*np.eye(len(B),dtype=np.int64)+11*B-2
def first(B,ell2):
 n=len(B);X=np.zeros((n+1,n+1),dtype=np.int64)
 X[:n,:n]=378*np.eye(n,dtype=np.int64)-126*B+14
 X[n,:n]=X[:n,n]=63*np.array(ell2,dtype=np.int64);X[n,n]=144
 return X
H=np.zeros((26,26),dtype=np.int64);H[:16,:16]=adj;H[24,25]=H[25,24]=1
co=Counter();by=Counter();mu=0;ct=Counter();dcnt=Counter()
for pp in permutations(N):
 wk=[P[i]+tuple(8+x for x in pp[i]) for i in range(8)]
 z=np.zeros((8,16),int)
 for i,w in enumerate(wk):z[i,list(w)]=1
 h=z@z.T;np.fill_diagonal(h,0)
 if h.max()>2 or any(sum(adj[np.ix_(w,w)][k])>1 for w in wk for k in range(4)):continue
 q=z.T@z
 if (q[:8,8:]+M).max()>2:continue
 H[16:24,:16]=z;H[:16,16:24]=z.T
 for ab in [None]+[(a,b)for a,b in combinations(range(8),2)if h[a,b]==0]:
  if ab:
   a,b=ab;l=[(h[i,a]+h[i,b],i)for i in range(8)if i not in ab]
   if sorted(x for x,i in l)!=[1,1,1,1,2,2]:continue
   hg=[i for x,i in l if x==2]
   if h[tuple(hg)]!=0:continue
   H[16+a,16+b]=H[16+b,16+a]=1
  val=[]
  for k,(E,F,sg) in enumerate(cs):
   H[24:26,:16]=0;H[:16,24:26]=0;H[24,E]=1;H[E,24]=1;H[25,F]=1;H[F,25]=1
   if (12*np.eye(26,dtype=np.int64)+2-H-H@H).min()<0:continue
   if vb(first(H,sg+[0]*10)) and vb(second(H)):val.append(k)
  co[len(val)]+=1
  by[('Y' if ab else 'N',len(val))]+=1
  if val:ct[tuple(val)]+=1
  if len(val)>=2:
   for u,v in combinations(val,2):
    ids=sorted(set(tuple(sorted(g)) for j in (u,v) for g in cs[j][:2]));k=len(ids);base=np.zeros((24+k,24+k),dtype=np.int64);base[:24,:24]=H[:24,:24]
    for i,g in enumerate(ids):base[24+i,list(g)]=1;base[list(g),24+i]=1
    link={tuple(sorted(ids.index(tuple(sorted(g))) for g in cs[j][:2]))for j in (u,v)};opts=[]
    for i,j in combinations(range(k),2):
     if (i,j) in link:base[24+i,24+j]=base[24+j,24+i]=1
     elif not set(ids[i])&set(ids[j]):opts.append((i,j))
    isok=False
    for sel in range(1<<len(opts)):
     B0=base.copy()
     for ix,(i,j) in enumerate(opts):
      if sel>>ix&1:B0[24+i,24+j]=B0[24+j,24+i]=1
     if (12*np.eye(len(B0),dtype=np.int64)+2-B0-B0@B0).min()<0 or not vb(second(B0)):continue
     for jj in (u,v):
      Z=cs[jj];sg=np.array(Z[2]);p,q=tuple(ids.index(tuple(sorted(g))) for g in Z[:2]);L=list(sg)+[0]*8;ok=1
      for i,g in enumerate(ids):
       t=B0[24+i,24+p]+B0[24+i,24+q]
       if i in [p,q] or t==0:L.append(0); continue
       if t!=1 or not all(sg[j]!=0 for j in g) or sg[g[0]]!=sg[g[1]]:ok=0;break
       L.append(-sg[g[0]])
      if not ok:break
      if not vb(first(B0,L)):ok=0;break
     if ok:isok=True;break
    mu+=isok
    dcnt[(u,v)]+=isok
  if ab:H[16+a,16+b]=H[16+b,16+a]=0

print(co,by,ct);print('joint pairs',mu,dcnt)

assert dict(co)=={0:7032,1:244,2:60,4:4}
edges={e for e,n in dcnt.items() if n}
assert edges=={(0,2),(0,7),(2,5),(5,7),(1,3),(1,6),(3,4),(4,6)}
assert all(not all(p in edges for p in combinations(T,2)) for T in combinations(range(8),3))
