import sympy as s, itertools
from itertools import product
K=s.Matrix([[1,2,0,-2],[2,1,2,0],[0,2,1,2],[-2,0,2,1]])
def proj(n):return (14*s.eye(4)+K*s.diag(*n)).inv()*K
from itertools import combinations,permutations,product
import numpy as np
import sympy as sp
from collections import defaultdict,Counter
from fractions import Fraction as Q
def allcomp():
 N=4
 perms=list(permutations(range(N)));gp=lambda i,j:i*4+j
 match=[x for x in perms if all(x[i]!=i and x[x[i]]==i for i in range(N))]
 def make():
  for ia,ib,ic in product(match,repeat=3):
   for pc in perms:
    A=np.zeros((12,12),int)
    for j in range(4):
     for i,m in enumerate((ia,ib,ic)):A[gp(i,j),gp(i,m[j])]=1
     for i,k,l in [(0,1,j),(0,2,j),(1,2,pc[j])]:A[gp(i,j),gp(k,l)]=A[gp(k,l),gp(i,j)]=1
    yield A
 def kk(A):
  def enc(A):
   mat=tuple(tuple(np.flatnonzero(A[s:s+4,s:s+4][i])[0] for i in range(4))for s in range(0,12,4))
   bc=tuple(np.flatnonzero(A[4:8,8:][i])[0]for i in range(4))
   return mat+(bc,)
  # group-label permutations, then re-standardize cross A-B,A-C as identities.
  codes=[]
  for pp in permutations(range(3)):
   row=np.ravel([np.arange(4)+o*4 for o in pp]);q=A[np.ix_(row,row)]
   lab=np.r_[np.arange(4),4+np.argmax(q[:4,4:8],axis=1),8+np.argmax(q[:4,8:],axis=1)]
   A0=q[np.ix_(lab,lab)];C=enc(A0)
   for p in perms:
    inv=tuple(p.index(v)for v in range(4))
    codes.append(tuple(tuple(inv[c[p[i]]]for i in range(4))for c in C))
  return min(codes)
 out={};ct=Counter()
 for A in make():
  ct['all']+=1
  if np.any(np.linalg.matrix_power(np.eye(12,dtype=int)+A,11)[0]==0):continue
  ct['connected']+=1
  ok=True
  for i,j in combinations(range(12),2):
   if int(A[i]@A[j])+(i//4==j//4)>2-A[i,j]:ok=False;break
  if not ok:continue
  ct['common']+=1;x=kk(A);out[x]=A
 assert ct=={'all':648,'connected':636,'common':366} and len(out)==15
 return list(out.values())
def primal(A):
 L=np.zeros((36,36),int);lab=[];ne=[]
 for i in range(4):
  for j in range(6):
   lab.append(j//2)
   for k in range(j):
    if j//2==k//2 or j%2==k%2:L[6*i+j,6*i+k]=L[6*i+k,6*i+j]=1
 L[24:,24:]=A;lab+=list(np.repeat(range(3),4));Y=np.zeros((39,39),int);Y[:3,:3]=np.ones((3,3),int)-np.eye(3,dtype=int);Y[3:,3:]=L
 for i,t in enumerate(lab):Y[3+i,t]=Y[t,3+i]=1
 W=27*np.eye(39,dtype=int)-9*Y+np.ones((39,39),int);S=sp.Matrix(W);piv=list(S.rref()[1]);assert len(piv)==32;pi=S.extract(piv,piv).inv();den=int(sp.ilcm(*[v.q for v in pi]));V=np.array(pi*den,dtype=np.int64)
 assert max(abs(int(v))for v in V.flat)*64*39*39 < 2**63
 U=2*np.ones((39,39),int)-Y-Y@Y;H=Counter()
 for i,j in combinations(range(12),2):
  a,b=27+i,27+j;arr=list(np.repeat(range(3),2));arr.remove(lab[a-3]);arr.remove(lab[b-3])
  if U[a,b]<0:return None
  if not U[a,b]:continue
  adj=[a,b]+[3+6*k+2*v for k,v in enumerate(arr)]
  z=np.array([1-9*(i in adj)for i in piv]);d=Q(28*den-int(z@V@z),63*den)
  H[d]+=U[a,b]
 assert sum(H.values())==60 and sum(z*t for z,t in H.items())==12
 return H
def gram(p=12):
 gs=[]
 for a in range(p+1):
  for b in range(p-a+1):
   for c in range(p+1-a-b):
    n=(a,b,c,p-a-b-c);P=proj(n); de=int(s.ilcm(*[i.q for i in P]));U=np.array(P*de,dtype=np.int64);ks=Counter()
    for y in product(*(range(-v,v+1,2)for v in n)):
     if y<tuple(-v for v in y):continue
     y=np.array(y);z=int(y@U@y);ks[Q(p*de-z,56*de)]+=1
    gs.append((n,ks))
 return gs
if __name__=='__main__':
 mat=allcomp();gs=gram();good=[]
 for i,A in enumerate(mat):
  H=primal(A)
  if H is None:continue
  acc=[n for n,s in gs if all(z in s for z in H)]
  assert not acc
  good.extend((i,n)for n in acc)
 assert len(mat)==15 and not good;print('PASS 12-pair, five components: 648 -> 636 -> 366 -> 15; all diagonal lists excluded')
