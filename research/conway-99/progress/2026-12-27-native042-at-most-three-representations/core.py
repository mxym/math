import numpy as np,itertools as it,collections,sys
P=list(it.permutations(range(3)));N=24
left=range(4);right=range(4,8)
allE=[(i,j)for i in left for j in right if j!=4+i]
# Spanning tree of the crown graph; normalize labels along seven edges.
baseE=[(0,5),(0,6),(0,7),(1,6),(2,5),(3,5),(1,4)];freeE=[e for e in allE if e not in baseE]
def core(pars):
 A=np.zeros((24,24),int)
 def put(i,j):A[i,j]=A[j,i]=1
 for i in range(8):
  for j in range(3):put(3*i+j,3*i+(j+1)%3)
 for fi,fj in baseE:
  for k in range(3):put(3*fi+k,3*fj+k)
 for (fi,fj),p in zip(freeE,pars):
  for k,l in enumerate(P[p]):put(3*fi+k,3*fj+l)
 return A
cpairs=list(it.combinations(range(4),2))
cats=[tuple(range(4)),tuple(range(4,8))]+[(i,4+i)for i in range(4)]+[(i,i+4,j,j+4)for i,j in cpairs]+[()]
tots=[9,9]+[9]*4+[3]*6+[3]
def words():
 V=[];tt=[]
 for i,ff in enumerate(cats):
  for kk in it.product(range(3),repeat=len(ff)):
   r=np.zeros(N,int);r[[3*f+k for f,k in zip(ff,kk)]]=1;V.append(r);tt.append(i)
 return np.array(V),np.array(tt)
V,ty=words();ix,iy=np.triu_indices(N);R=np.vstack((V[:,ix].T*V[:,iy].T,[(ty==i)for i in range(len(cats))]))
def getinfo(pars):
 A=core(pars);Q=12*np.eye(N,dtype=int)+2-A-A@A
 if Q.min()<0:return
 ok=~(np.any(V@A>2-V,axis=1));z=(Q[ix,iy]==0);ok&=~R[:len(ix)][z].any(axis=0)
 b=np.r_[Q[ix,iy],tots];return A,V[ok],ty[ok],R[:,ok],b
def orbs():
 pars=np.array(list(it.product(range(6),repeat=5)),int);n=len(pars);mul=np.array([[P.index(tuple(p[k]for k in q))for q in P]for p in P]);inv=np.array([next(i for i in range(6)if mul[j,i]==0)for j in range(6)]);W=6**np.arange(4,-1,-1);edge={}
 def put(i,j,k):edge[i,j]=k;edge[j,i]=inv[k]
 for i,j in baseE:put(i,j,0)
 for k,(i,j)in enumerate(freeE):put(i,j,pars[:,k])
 def perm(p,rev,s):
  f=[p[i%4]+(4 if ((i>=4)^rev)else 0)for i in range(8)];g={0:s};q=[0]
  while q:
   a=q.pop()
   for i,j in baseE:
    if j==a:i,j=j,i
    if i==a and j not in g:g[j]=mul[edge[f[i],f[j]],g[i]];q.append(j)
  return sum(W[k]*mul[inv[g[j]],mul[edge[f[i],f[j]],g[i]]]for k,(i,j)in enumerate(freeE))
 ix=np.arange(n);mn=ix.copy()
 for p,r,s in it.product(it.permutations(range(4)),(False,True),range(6)):mn=np.minimum(mn,perm(p,r,s))
 assert np.all(mn[mn]==mn)
 return pars,mn
from math import comb
def ipsearch(xx,bb,v,cap=None,solution=None,explicit=None,ovcap=2):
 # Remove duplicate equations and zero rows.
 sel=np.any(xx,axis=1);
 if np.any(bb[~sel]):return 1,0,0,None
 X=xx[sel].astype(np.int16);b=bb[sel].astype(np.int16)
 eq,ii=np.unique(X,axis=0,return_index=True);br=b[ii];
 if not np.array_equal(br[np.unique(X,axis=0,return_inverse=True)[1]],b):return 1,0,0,None
 X=eq;b=br;rows=[np.flatnonzero(c) for c in X];cols=[np.flatnonzero(x) for x in X.T]
 ub=np.min(np.where(X,b[:,None],124),axis=0)
 overlap=v@v.T;incomp=(overlap>ovcap);ub=np.minimum(ub,np.where(incomp.diagonal(),1,99));np.fill_diagonal(incomp,False)
 if explicit is not None:ub=np.minimum(ub,explicit)
 nnode=0;nsol=0;exitcount=0;example=None
 def find(ll,uu):
  nonlocal nnode,nsol,exitcount,example
  nnode+=1
  if cap is not None and nsol>=cap:return
  while True:
   lo=X@ll;hi=X@uu
   if np.any(lo>b)or np.any(hi<b):return
   l2=np.amax(np.where(X,b[:,None]-hi[:,None]+uu[None,:],0),axis=0);l2=np.maximum(ll,l2)
   if (incomp[l2>0]).any(axis=0).any():u0=np.where(incomp[l2>0].any(axis=0),0,uu)
   else:u0=uu
   u2=np.amin(np.where(X,b[:,None]-lo[:,None]+ll[None,:],124),axis=0);u2=np.minimum(u0,u2)
   if np.any(u2<l2):return
   if np.array_equal(ll,l2)and np.array_equal(uu,u2):break
   ll,uu=l2,u2
  fr=ll<uu
  if not fr.any():
   nsol+=1
   if solution is not None and solution(ll):exitcount+=1;example=ll
   return
  d=hi-lo;gap=np.minimum(b-lo,hi-b);nx=X@fr.astype(int)
  # choose a minimal exact row stage; cheap bit cost heuristic
  cand=np.flatnonzero(nx)
  score=gap[cand]*np.log2(nx[cand]+1);ii=cand[np.argmin(score)]
  jj=[j for j in rows[ii]if fr[j]];cn=[sum(1/nx[r] for r in cols[j]if nx[r]) for j in jj];j=jj[int(np.argmax(cn))]
  a=ll[j];t=uu[j]
  for val in range(int(a),int(t)+1):
   ll1=ll.copy();uu1=uu.copy();ll1[j]=uu1[j]=val;find(ll1,uu1)
   if cap is not None and nsol>=cap:break
 find(np.zeros(X.shape[1],np.int16),ub.astype(np.int16))
 return nnode,nsol,exitcount,example
def lc_orb(A,v,t,ls):
 nn=len(A);nb=nn//3
 E={(u,w):tuple(A[u*3:u*3+3,w*3:w*3+3].argmax(axis=1)) for u in range(nb) for w in range(nb) if u!=w and np.any(A[u*3:u*3+3,w*3:w*3+3])}
 L={tuple(map(int,z)):j for j,z in enumerate(v)};mult={}
 for si in range(len(ls)):mult[tuple(ls[si])]=si
 sig=np.arange(len(ls));na=0
 for perm,rev,s in it.product(it.permutations(range(4)),(0,1),P):
  f=[perm[j%4]+4*((j>=4)^rev) for j in range(8)];g={0:s};q=[0]
  while q:
   a=q.pop()
   for u,w in baseE:
    if w==a:u,w=w,u
    if u==a and w not in g:g[w]=tuple(E[f[u],f[w]][g[u][k]]for k in range(3));q.append(w)
  o=np.array([f[a]*3+g[a][k] for a in range(8)for k in range(3)])
  if not np.array_equal(A[o][:,o],A):continue
  na+=1
  m=[L[tuple(z[o])]for z in v]
  for i,d in enumerate(ls):
   arr=np.zeros_like(d);arr[m]=d;sig[i]=min(sig[i],mult[tuple(arr)])
 assert np.all(sig[sig]==sig)
 return [i for i,j in enumerate(sig)if i==j],list(sig),na
