"""The four actual mother fields on the ten kernel roots, their four leaves, and the parity support."""
import itertools,collections
import numpy as np
pc=int.bit_count; L=set((0,2,4,5,6))
def prepare(i,up,board,row):
 n0=list(board.values());S=list(board);N=len(S);raw=list(map(int,row.split()[-1]));E=np.zeros((N,N),int);E[np.tril_indices(N)]=raw;E+=np.tril(E,-1).T
 ff=[];cnt=[];g=[]
 def add(k,s,n):
  if n:ff.append(tuple(S[k])+tuple(s));cnt.append(n);g.append(k)
 for k,(s,n)in enumerate(board.items()):
  if k<4:add(k,[-int(k in(h,(h+1)%4))for h in range(4)],n);continue
  if k<8:add(k,[3*int(k==4+h)for h in range(4)],n);continue
  if not any(s):continue
  wing=[c for c in range(4)if s[c]<0];bits=[c for c in range(4)if s[4+c]<0]
  p=[-int(len(wing)==len(bits)==1 and (wing[0],bits[0])in(((h+3)%4,h),((h+2)%4,(h+1)%4)))for h in range(4)]
  if any(p):assert sum(p)==-1;add(k,p,1);n-=1
  add(k,[0]*4,n)
 f=np.array(ff);n=np.array(cnt);E=E[np.ix_(g,g)].copy();E[np.diag_indices_from(E)]|=1;T=f[:,[0,2,4,6]].sum(1)-f[:,[1,3,5,7]].sum(1);X=f[:,0]+f[:,2]-T;Y=f[:,1]+f[:,3]+T;order=[0,1,2,3]
 for sign in(1,-1):
  js=np.flatnonzero((T==2*sign)&(np.arange(len(T))>=8));js=np.repeat(js,n[js]);assert len(js)==3;order+=sorted(js,key=lambda j:int((f[j,:4]<0).astype(int)@(1<<np.arange(4))))
 order.extend(range(4,8));keys=[(int((f[u,:4]<0).astype(int)@(1<<np.arange(4))),int(X[u]),int(Y[u]))for u in range(len(f))]
 return f,n,E,T,np.array(order),keys
def charts(ctx,geom):
 f,n,E,T,orig,keys=ctx;sh,K,pop=geom;K=np.array(K);A=np.zeros((14,14),int);A[:10,:10]=K[:,None]>>np.arange(10)&1;A[:10,10:]=f[orig[:10],8:]<0;A[10:,:10]=A[:10,10:].T;HV=np.zeros((14,2),int);p=collections.Counter({(m,h,j):v for m,h,j,v in pop})
 for a in range(10):HV[a]=[1,2-pc(int(K[a]))]if a in L else [2-pc(int(K[a])),1]
 for a in range(10,14):
  m=int(A[a,:10]@(1<<np.arange(10)));v=[z for z,t in p.items()if t and z[0]==m]
  if len(v)!=1 or p[v[0]]!=1:return
  HV[a]=v[0][1:];p[v[0]]-=1
 roles=collections.Counter({u:int(n[u])for u in range(len(n))if T[u]%2});assert sum(roles.values())==12
 bags=sorted((m,h,j)for (m,h,j),k in p.items()if (h+pc(m&117))%2 for _ in range(k));assert len(bags)==12
 opt=[[u for u in roles if keys[u]==(m&15,h+pc(m&112),j+pc(m&896))]for m,h,j in bags]
 if not all(opt):return
 NE=[None]*12;base=np.c_[f[orig,4:8],HV];qs=[2]*4+[5]*2
 def rec(k):
  if k<12:
   for u in opt[k]:
    if roles[u] and (not k or bags[k]!=bags[k-1]or NE[k-1]<=u):
     NE[k]=u;roles[u]-=1;yield from rec(k+1);roles[u]+=1
   return
  z=np.array(NE,int);fp=np.array([list((m>>np.arange(10))&1)+list((f[u,8:]<0).astype(int))for u,(m,h,j)in zip(z,bags)])
  G=np.block([[A,fp.T],[fp,np.zeros((12,12),int)]]);S=np.vstack((base,np.c_[f[z,4:8],np.array(bags)[:,1:]]))
  assert not np.any(S[14:]>0)
  bal=2*np.array(qs)+4*S+G@(S>0).astype(int)-G@np.maximum(-S,0)
  if np.min(bal)<0:return
  Y=G@G+G;np.fill_diagonal(Y,0)
  if np.any(Y>2):return
  tk=np.r_[np.array([2,-2,2,-2,2,2,2,-2,-2,-2,0,0,0,0]),T[z]];st=G@tk
  if np.any((st+4*tk)[:14]):return
  opts=np.where(E[np.ix_(z,z)]&2,1,0);baseMasks=A@(1<<np.arange(14));fpMasks=fp@(1<<np.arange(14));optMasks=opts@(1<<np.arange(12))
  pnt=np.column_stack((T[z],-st[14:]-4*tk[14:])).ravel()
  yield [*baseMasks,*fpMasks,*optMasks,*pnt,*bal[14:].ravel(),*np.maximum(-S[14:],0).ravel()]
 yield from rec(0)
