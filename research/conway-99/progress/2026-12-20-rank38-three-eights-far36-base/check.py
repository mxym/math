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
 assert len(C)==z['cc'] and all(len(c)%6==0 and len(c)%7!=0 for c in C)
 G=(3*np.eye(39,dtype=int)-A+4)%7
 assert len(mat_rank(G)[1])==z['r']
 E=np.kron(np.eye(3,dtype=int),np.ones((1,12),int));co=np.zeros((len(C),36),int)
 for j,c in enumerate(C):co[j,c]=1
 L=3*np.eye(36,dtype=int)-W;h=kin(np.r_[L,E,co]).T;d=len(h)
 if d==0:return [d,0,0,0],36
 ax=(h@h.T)%7
 t=(h@L@h.T);assert not (t%7).any(); bx=(t//7)%7
 v=np.array([x for u in range(d) for xx in product(range(7),repeat=d-1-u) for x in [[0]*u+[1]+list(xx)]],dtype=np.int16)
 T=v[(np.sum((v@ax)*v,axis=1)%7==0)];T=T[np.sum((T@bx)*T,axis=1)%7==0];hits=(T@h)%7;nq=len(T);keep=[]
 for w in hits:
  # No nonzero actual ordinary relation can have a representative on just two shores.
  auto=any(all(len(set(int(w[i])for i in c if i//12==k))==1 for c in C) for k in range(3))
  if auto:continue
  keep.append(1)
 # A native deficit subspace injects into each shore modulo its component constants.
 rr=[]
 for k in range(3):
  rows=[]
  for c in C:
   ii=[i for i in c if i//12==k]
   rows.extend((h[:,ii[1:]]-h[:,[ii[0]]]).T.tolist())
  rr.append(len(mat_rank(np.array(rows,dtype=int))[1]))
 return [d,len(v),nq,len(keep)],36-(min(rr) if keep else 0)

def mates(rem,p=()):
 if not rem:
  h=[None]*12
  for x,y in p:h[x],h[y]=y,x
  yield h
  return
 i=rem[0]
 for j in rem[1:]:yield from mates(tuple(k for k in rem if k not in (i,j)),p+((i,j),))

def main(data):
 match=list(mates(tuple(range(12))))
 assert len(match)==10395
 out=Counter(); groups=Counter(); zero=[]; lower=Counter()
 for k,j,c,r,disc,expected in data['charts']:
  pi=data['pi'][str(k)]
  assert sorted(pi)==list(range(12))
  row,lb=run(dict(k=k,j=j,cc=c,r=r,pi=pi,h=match[j]))
  lower[lb]+=1
  assert row==expected,(k,j,row,expected)
  out[row[-1]]+=1
  if not row[-1]:zero.append((k,j));groups[(r,c)]+=1
 assert len(set((k,j) for k,j,*_ in data['charts']))==89
 assert dict(sorted(out.items()))=={0:35,42:36,56:4,392:11,2826:2,2842:1}
 print("residual ray counts and chart multiplicities:",sorted(out.items()))
 print("certified t=36:",len(zero),"; ranks and component counts:",sorted(groups.items()))
 assert dict(lower)=={36:35,35:38,34:13,33:3}
 print("lower bounds for t:",sorted(lower.items()))
 print("old chart IDs with t=36:",zero)
if __name__=='__main__':
 from pathlib import Path
 main(json.loads(Path(__file__).with_name('charts.json').read_text()))
