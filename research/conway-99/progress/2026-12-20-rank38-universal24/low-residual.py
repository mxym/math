from itertools import combinations,product
from collections import Counter,defaultdict
import numpy as np
import sys
CASES='''PASS 39 2 04c1de5 021ab3e 070eea8 1 0
PASS 42 3 04c1de5 02254fe 07af08c 3 0
PASS 51 3 04c1de5 0977053 073d382 3 0
PASS 52 2 04c1de5 097e05a 06b722c 1 0
PASS 52 2 04c1de5 097e05a 0774e50 1 0
PASS 56 3 05063dd 021ab3e 078ce2a 2 0
PASS 58 2 05063dd 021afac 0547ce1 1 0
PASS 59 3 05063dd 02254fe 07af08c 3 0
PASS 62 3 05063dd 022c6be 07a5e50 2 0
PASS 62 3 05063dd 022c6be 0be1cc2 2 0
PASS 75 2 05063dd 0688fac 0547ce1 1 0
PASS 84 2 05063dd 0dec681 023dcd4 1 0
PASS 84 2 05063dd 0dec681 07af08c 1 0
PASS 85 2 05063dd 0fac688 023dcd4 1 0
PASS 85 2 05063dd 0fac688 0be1cc2 1 0'''.splitlines()
def decode(x):
 a=int(x,16);return [(a>>(3*(7-i)))&7 for i in range(8)]
def null(A):
 A=np.array(A,dtype=int)%7; m,n=A.shape;k=0;p=[]
 for j in range(n):
  zz=np.where(A[k:,j]!=0)[0]
  if not len(zz):continue
  z=k+zz[0];A[[k,z]]=A[[z,k]];A[k]=(A[k]*pow(int(A[k,j]),-1,7))%7
  c=A[:,j].copy();c[k]=0;A=(A-c[:,None]*A[k])%7;p+=[j];k+=1
 out=np.zeros((n-k,n),dtype=int);f=sorted(set(range(n))-set(p));out[:,f]=np.eye(n-k,dtype=int);out[:,p]=-A[:k,f].T%7;return out
def matrix(s):
 _,h,d,a,b,t,n,_=s.split();a,b,t=map(decode,(a,b,t));N=np.zeros((24,24),dtype=int)
 for i in range(8):
  for v,w in [(i,i^1),(i+8,a[i]+8),(i+16,b[i]+16),(i,i+8),(i+8,i+16),(i+16,t[i])]:N[v,w]=N[w,v]=1
 I=np.eye(24,dtype=int);Q=2-N-N@N-np.equal.outer(np.arange(24)//8,np.arange(24)//8)+12*I
 assert np.min(Q)>=0 and np.all(Q.diagonal()==10) and np.all(Q.sum(1)==40)
 H=null(np.vstack([3*I-N,np.ones(24,dtype=int)]));assert len(H)==int(d);return Q,H,N,int(n),int(h),t
def lp(words,Q):
 ids=list(combinations(range(24),2));mp={t:v for v,t in enumerate(ids)};m=276;A=np.zeros((m,len(words)),dtype=int)
 for i,w in enumerate(words):
  for q in combinations(w,2):A[mp[q],i]=1
 b=np.array([Q[i,j]for i,j in ids]);assert b.sum()==360
 if np.min(A.sum(1)-b)<0:return False
 # exact binary propagation on local pair capacities, and triple disjointness
 blocks=[tuple(k) for k in words]; trip=defaultdict(list)
 for i,w in enumerate(blocks):
  for t in combinations(w,3):trip[t].append(i)
 used0=set();used1=set()
 while True:
  cols=[i for i in range(len(words))if i not in used0|used1]
  V=A[:,cols];y=b-A[:,sorted(used1)].sum(1);size=V.sum(1)
  if np.any(y<0)|np.any(size<y):return 'PROP'
  a1={cols[i]for i in np.where(V[(size==y)&(y>0)].sum(0)>0)[0]}
  a0={cols[i]for i in np.where(V[y==0].sum(0)>0)[0]};a1-=used1;a0-=used0
  for ee in trip.values():
   if len(set(ee)&used1)>1:return 'TRI'
   if len(set(ee)&used1):a0.update(set(ee)-used1-used0)
  if not (a1|a0):break
  if a1&a0:return 'CONFLICT'
  used1|=a1;used0|=a0
 cols=[i for i in range(len(words))if i not in used0|used1];V=A[:,cols];b=b-A[:,sorted(used1)].sum(1)
 return 'OPEN'
def solve(index,s):
 Q,H,N,n,h,t=matrix(s);d=len(H);good=[]
 for w in combinations(range(24),4):
  if max(Counter(x//8 for x in w).values())>2 or any(Q[v,z]==0 for v,z in combinations(w,2)):continue
  q=N[list(w)].sum(0);q[list(w)]+=1
  if np.max(q)>2:continue
  good.append(w)
 X=np.array(good);vec=H[:,X].sum(2).T%7;ans=[]
 types=[(0,)*d]if d==2 else [v for v in product(range(7),repeat=3)if any(v)and next(z for z in v if z)==1]
 for v in types:
  if d==2:yes=np.all(vec==0,axis=1)
  else:
   j=next(i for i,x in enumerate(v)if x);yes=np.all((vec-vec[:,j,None]*np.array(v))%7==0,axis=1)
  w=[good[i]for i in np.flatnonzero(yes)];r=lp(w,Q)
  if r is not False:
   print('CASE',index,h,d,v,len(w),r,flush=True);ans.append(r)
 assert len(ans)==n
if __name__=='__main__':
 for i,s in enumerate(CASES):solve(i,s)
