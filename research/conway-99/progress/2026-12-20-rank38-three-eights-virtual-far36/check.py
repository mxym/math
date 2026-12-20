"""Verify both old charts, harmonic spaces, native rays and the orbit coverage."""
import numpy as np,sys,json
from collections import Counter
from itertools import combinations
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
def adj(pi,h):
 t=39;n=12;A=np.zeros((t,t),int);P=np.array([1,0,3,2,5,4,7,6,9,8,11,10]);Q=np.array([3,2,1,0,7,6,5,4,11,10,9,8])
 for i,j in combinations(range(3),2):A[i,j]=A[j,i]=1
 for i in range(12):
  for k,l in [(0,3+i),(1,15+i),(2,27+i),(3+i,15+i),(3+i,27+i),(3+i,3+P[i]),(15+i,15+Q[i]),(27+i,15+pi[i]),(27+i,27+h[i])]:A[k,l]=A[l,k]=1
 return A
from itertools import product
def run(z):
 A=adj(z['pi'],z['h']);W=A[3:,3:];C=[];left=set(range(36))
 while left:
  t=[min(left)];s=set(t)
  for u in t:
   for v in np.flatnonzero(W[u]):
    if v not in s:s.add(int(v));t.append(int(v))
  C.append(sorted(s));left-=s
 E=np.kron(np.eye(3,dtype=int),np.ones((1,12),int));co=np.zeros((len(C),36),int)
 for j,c in enumerate(C):co[j,c]=1
 L=3*np.eye(36,dtype=int)-W;h=kin(np.r_[L,E,co]).T;d=len(h)
 if d==0:return [z['k'],z['j'],z['cc'],z['r'],d,0,0,[]]
 ax=(h@h.T)%7
 t=(h@L@h.T);assert not (t%7).any(); bx=(t//7)%7
 v=np.array([x for u in range(d) for xx in product(range(7),repeat=d-1-u) for x in [[0]*u+[1]+list(xx)]],dtype=np.int16)
 T=v[(np.sum((v@ax)*v,axis=1)%7==0)];T=T[np.sum((T@bx)*T,axis=1)%7==0];hits=(T@h)%7;nq=len(T);keep=[]
 for w in hits:
  # No nonzero actual ordinary relation can have a representative on just two shores.
  auto=any(all(len(set(int(w[i])for i in c if i//12==k))==1 for c in C) for k in range(3))
  if auto:continue
  keep.append(w.tolist())
 return [z['k'],z['j'],z['cc'],z['r'],d,len(v),nq,keep]
def mates(rem,p=()):
 if not rem:
  h=[None]*12
  for x,y in p:h[x],h[y]=y,x
  yield h
  return
 i=rem[0]
 for j in rem[1:]:yield from mates(tuple(k for k in rem if k not in (i,j)),p+((i,j),))


from itertools import permutations,product
def local_group(H):
 W=H[3:,3:];N=np.array([[next(i for i in range(12*j,12*j+12)if W[k,i])for j in range(3)]for k in range(36)],int)
 todo=set(range(36));cc=[]
 while todo:
  q=[min(todo)];v={q[0]}
  for a in q:
   for u in N[a]:
    if u not in v:q.append(int(u));v.add(u)
  todo-=v;cc.append(sorted(v))
 cc.sort(key=len);FS=[]
 for perm in permutations(range(3)):
  choices=[]
  for comp in cc:
   maps=[]
   for j in comp:
    if j//12!=perm[comp[0]//12]:continue
    t={comp[0]:j};q=[comp[0]];ok=True
    for a in q:
     for c in range(3):
      u=N[a,c];v=N[t[a],perm[c]]
      if u in t:
       if t[u]!=v:ok=False
      else:t[u]=v;q.append(u)
    if ok:maps.append(t)
   choices.append(maps)
  for opts in product(*choices):
   f=dict((int(i),int(j))for dic in opts for i,j in dic.items());assert len(set(f))==len(set(f.values()))==36
   FS.append([f[i]for i in range(36)])
 return FS


from collections import Counter

from pathlib import Path
def verify(entry):
 A=adj(entry['pi'],entry['h'])
 L=3*np.eye(36,dtype=int)-A[3:,3:];E=np.kron(np.eye(3,dtype=int),np.ones((1,12),int))
 def normal(v):
  i=next(int(j)for j in v if j);return tuple((int(x)*pow(i,-1,7))%7 for x in v)
 H={normal(v) for v in run(dict(k=36,j=entry['j'],cc=1,r=32,pi=entry['pi'],h=entry['h']))[-1]}
 GP=np.array(local_group(A));covered=set()
 for _,m,v in entry['native']:
  assert normal(v) in H
  orb={normal(u)for u in np.array(v)[GP]};assert len(orb)==m and not covered&orb;covered|=orb
 assert H==covered and len(H)==56 and len(entry['native'])==16
 assert len(mat_rank(3*np.eye(39,dtype=int)-A+4)[1])==32
 assert kin(np.r_[L,E][:,:24]).shape==(24,3)
 print('chart, automorphisms, rays, orbits:',entry['j'],len(GP),len(H),len(entry['native']))
if __name__=='__main__':
 data=json.loads(Path(__file__).with_name('charts.json').read_text());[verify(e) for e in data]
