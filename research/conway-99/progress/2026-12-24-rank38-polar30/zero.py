from itertools import combinations,product,permutations
from collections import Counter
def d(x,y):return sum(a*b*c for a,b,c in zip(x,y,[1,1,1,3]))%7
def canon(a):return next((x for x in a if x),0)==1
W=list(product(range(7),repeat=4));O=[x for x in W if d(x,x)==0 and canon(x)]
C=[x for x in W if d(x,x)==1 and x<=tuple(-v%7 for v in x)]
B=[sum(1<<i for i,o in enumerate(O)if not d(o,u)) for u in C]
pair={x^y:(i,j)for (i,x),(j,y)in combinations(enumerate(B),2)}
assert len(C)==175 and len(O)==50 and len(pair)==175*174//2
used=set();reps=[];pentads=set()
def rank(A):
 A=[list(x)for x in A];r=0
 for j in range(4):
  i=next((i for i in range(r,len(A))if A[i][j]%7),None)
  if i is None:continue
  A[r],A[i]=A[i],A[r];v=pow(A[r][j]%7,-1,7);A[r]=[w*v%7 for w in A[r]]
  for i in range(r+1,len(A)):
   t=A[i][j];A[i]=[(u-v*t)%7 for u,v in zip(A[i],A[r])]
  r+=1
 return r
for a,ts in pair.items():
 js=pair.get(a^B[0])
 if js is None or ts>=js:continue
 I=[0,*ts,*js];assert len(set(I))==5;pentads.add(tuple(sorted(I)));V=[C[i]for i in I];T=[[d(i,j)for i in V]for j in V];edges=list(combinations(range(5),2));key=tuple(T[i][j]for i,j in edges)
 if key in used:continue
 for perm in permutations(range(5)):
  for sg in product([1,-1],repeat=4):
   sg=(1,*sg);used.add(tuple(sg[i]*sg[j]*T[perm[i]][perm[j]]%7 for i,j in edges))
 for perm in permutations(range(5)):
  z=[V[i]for i in perm]
  if rank(z[:4])==4:reps.append(z);break
 else:assert False
assert len(reps)==2 and len(pentads)==98
print("classes",len(reps),reps,flush=True)
def D(x,y):
 a,b,p=x;c,e,q=y
 return (a*e+b*c+d(p,q))%7
def det(a,b,c):return (1-a*a-b*b-c*c+2*a*b*c)%7
Q=[d(x,x)for x in W]

import numpy as np
Gm=np.diag([0,0,1,1,1,3]).astype(np.int16);Gm[0,1]=Gm[1,0]=1
VP=np.array([w for i in range(6)for t in product(range(7),repeat=5-i) for w in [(0,)*i+(1,)+t]],dtype=np.int16);OV=VP[np.sum((VP@Gm)*VP,axis=1)%7==0]
ids={tuple(x):i for i,x in enumerate(OV)};OG=OV@Gm;ip=(OG@OV.T)%7;head=[]
for i in range(len(OV)):
 seen=set()
 for j in np.flatnonzero(ip[i]==0):
  if j<=i or j in seen:continue
  zz=[i,j]
  for k in range(1,7):
   u=(OV[i]+k*OV[j])%7;v=pow(int(next(z for z in u if z)),-1,7);zz.append(ids[tuple(u*v%7)])
  seen.update(zz)
  if min(zz)==i:head.append([i,j])
head=np.array(head);assert head.shape==(17200,2);print('has lines',head.shape,flush=True)
def cover(core,opt):
 def mat(U):
  z=np.array([(a,b,*u)for a,b,u in U],dtype=np.int16)
  ort=(z@OG.T)%7==0
  return ort[:,head[:,0]]&ort[:,head[:,1]]
 inc0=mat(core).sum(axis=0);inc=mat(opt)[:,inc0==1];assert inc.shape[1]==1680
 case=(reps.index(V),off);idx=2*case[0]+case[1]
 assert len(opt)==[591,448,543,511][idx]
 cc=np.array([z.bit_count() for z in zdeg])
 counts=np.stack([inc[cc==k,:].sum(axis=0) for k in sorted(set(cc))]).T
 _,labels=np.unique(counts,axis=0,return_inverse=True)
 SS=np.stack([inc[:,labels==k].sum(axis=1) for k in range(max(labels)+1)]).T
 nums=np.bincount(labels)
 prices=[[-62500,-20833,-354167,333333,312500,375000,-62500,-1000000],[388480,-1000000,-158088,-279412,1000000,-2451,803922,-709559,-1000000,812500,-1000000,-1000000,-1000000,-553922,959559,-225490,-399510,1000000,-1000000,1000000,-545343,-1000000,-1000000,-359069,1000000,-1000000,1000000,1000000,875000,-931373,1000000,1000000,1000000,963235,1000000,-910539,1000000,-1000000,1000000,875000,-500000,1000000,387255,-1000000,-1000000,-171569,875000,-1000000,838235,-1000000],[-20833,0],[1000000,-122222,38889,-1000000,705556,-1000000,-1000000,-627778,113889,-377778,-80556,1000000,-1000000,975000,1000000,-1000000,808333,-1000000]]
 y=np.array(prices[idx],dtype=np.int64);beta=int(min(SS@y));margin=25*beta-int(nums@y)
 assert margin==[1999840,39999672,4999920,999840][idx]
 print("PASS integer certificate",case,"candidates",len(opt),"price classes",len(y),"margin",margin,flush=True)
for V in reps:
 for off in [0,1]:
  core=[(0,0,v)for v in V[:4]]+[(0,off,V[4])]
  Cg=[[D(i,j)for j in core]for i in core]
  opt=[];sig=[];zdeg=[]
  for j,v in enumerate(W):
   for b in [1,2,3]:
    y=(b,(1-Q[j])*pow(2*b,-1,7)%7,v);g=[D(y,c)for c in core]
    if any(x in (1,6)for x in g):continue
    if any(not det(g[a],g[b],Cg[a][b])for a,b in combinations(range(5),2)):continue
    z=sum(1<<i for i,w in enumerate(g)if w in(3,4))
    if z.bit_count()>4:continue
    opt.append(y);sig.append(g);zdeg.append(z)
  prof=Counter(z.bit_count()for z in zdeg)
  print('testing',off,'rays',len(opt),'bad counts',prof,flush=True)
  cover(core,opt)
