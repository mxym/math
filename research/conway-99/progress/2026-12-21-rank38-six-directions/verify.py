"""Remaining septets. Python >=3.9 and NumPy, integer verification only."""
from itertools import combinations,permutations
from fractions import Fraction as F
from collections import Counter
import numpy as np
import sys
c=tuple(map(int,sys.argv[1:]));m=len(c);dims=2*m
S=np.array([[1-2*((w>>(x//2)^x)&1)for x in range(12)]for w in c],dtype=np.int64)
def val(wing,i,x):
 # An X parent on line j has sign -s_j(x), a Y parent has sign +s_j(x).
 return int((-1 if wing==0 else 1)*S[i//2,x]==1-2*(i%2))
A=np.zeros((27+dims,27+dims),dtype=np.int64)
def edge(i,j,w=1):A[i,j]=A[j,i]=w
for i,j in combinations(range(3),2):edge(i,j)
for x in range(12):
 edge(0,3+x);edge(1,15+x);edge(3+x,3+(x^1));edge(15+x,15+(x^1));edge(3+x,15+x)
 for wing in (0,1):
  for i in range(dims):
   if val(wing,i,x):edge(27+i,3+12*wing+x)
for i,j in combinations(range(dims),2):
 u,h=divmod(i,2);v,k=divmod(j,2)
 edge(27+i,27+j,6 if u==v else 2 if int(S[u]@S[v])*(1-2*h)*(1-2*k)>0 else 0)
N=np.array([1]*27+[3]*dims,dtype=np.int64)
G=27*np.diag(N)-9*A+np.outer(N,N)
ids=[i for i in range(27+dims)if i not in (2,25)];I=G[np.ix_(ids,ids)];den=1;n=len(ids)

def adj(M):
 a=[[F(int(v))for v in row]+[F(i==j)for j in range(n)]for i,row in enumerate(M)]
 for i in range(n):
  t=next(k for k in range(i,n)if a[k][i]);a[i],a[t]=a[t],a[i];v=a[i][i];a[i]=[z/v for z in a[i]]
  for j in range(n):
   if i!=j and (t:=a[j][i]):a[j]=[x-t*y for x,y in zip(a[j],a[i])]
 from math import lcm
 D=lcm(*(v.denominator for ri in a for v in ri[n:]));return D,np.array([[int(v*D)for v in ri[n:]]for ri in a],dtype=np.int64)
den,R=adj(I);assert len(ids)==39 and np.array_equal(I@R,den*np.eye(n,dtype=np.int64));assert n*n*30*30*int(np.abs(R).max())<2**60
ab=[v for v in combinations(range(12),2)if v[1]!=(v[0]^1)]
from collections import defaultdict
gvec=[];meta=[];ds=[];pt={};counts=defaultdict(list)
def data(j,a,b):
 sig=-int(S[j,a[0]])
 if len({-int(S[j,x])for x in a}|{int(S[j,y])for y in b})>1:return
 if any((x^1) in b for x in a):return
 nn=tuple(int(z)for z in ((sum(S[:,y]for y in b)-sum(S[:,x]for x in a))//2))
 if sum(abs(q)for i,q in enumerate(nn)if i!=j)>6:return
 if any(nn[i]and int(S[i]@S[j])*nn[i]*sig<0 for i in range(m)if i!=j):return
 kk=2*j+int(sig<0);d=[2*int(i==(kk^1)) if i//2==j else max(0,(1-2*(i%2))*nn[i//2])for i in range(dims)]
 pre=[1]*3+[1-9*int(x in a)for x in range(12)]+[1-9*int(y in b)for y in range(12)]
 g=np.array(pre+[3-9*n+27*(i==kk)for i,n in enumerate(d)])[ids]
 res=28*den-g@R@g
 if res<0:return
 k=len(gvec);counts[kk].append(k);pt[j,a,b]=k;gvec.append(g);ds.append(d);meta.append((j,a,b,kk))
for j in range(m):
 for a in ab:
  for b in ab:data(j,a,b)
gvec=np.array(gvec);ds=np.array(ds);pred=gvec@R@gvec.T;res=28*den-np.diag(pred)
configs={}
for kk,parts in counts.items():
 j=kk//2;X={u for u in range(12)if val(0,kk,u)};Y={u for u in range(12)if val(1,kk,u)}
 z=[]
 for i,l in combinations(parts,2):
  _,a,b,_=meta[i];_,aa,bb,_=meta[l]
  if set(a)&set(aa)or set(b)&set(bb):continue
  key=j,tuple(sorted(X-set(a)-set(aa))),tuple(sorted(Y-set(b)-set(bb)));k=pt.get(key,-1)
  if k>l:z.append((i,l,k))
 configs[kk]=np.array(z,int)

from itertools import product
from collections import Counter
af=2 if c[0]==0 else 0
def det(A):
 A=[list(map(int,row))for row in A];sg=1;p=1;n=len(A)
 for k in range(n-1):
  if not A[k][k]:
   i=next((i for i in range(k+1,n)if A[i][k]),None)
   if i is None:return 0
   A[k],A[i]=A[i],A[k];sg*=-1
  v=A[k][k]
  for i in range(k+1,n):
   u=A[i][k]
   for j in range(k+1,n):
    A[i][j],rem=divmod(v*A[i][j]-u*A[k][j],p)
    assert rem==0
  p=v
 return sg*A[-1][-1]
def psd4(A):
 # Try the four natural positive leading pivots first. Only singular cases need all minors.
 for h in range(1,len(A)+1):
  x=det(A[:h,:h])
  if x<0:return False
  if not x:return all(det(A[np.ix_(a,a)])>=0 for k in range(1,len(A)+1)for a in combinations(range(len(A)),k))
 return True
A0=np.array([sum(1<<u for u in a)for j,a,b,kk in meta]);B0=np.array([sum(1<<u for u in b)for j,a,b,kk in meta])
def common(i,j):return int(A0[i]&A0[j]).bit_count()+int(B0[i]&B0[j]).bit_count()
# Every other signed half crosses the anchor cycle by exactly two compatible edges.
# Enumerate each 3x6 cross matrix having its exact three row and six column sums.
def arcs(T,U,k):
 # Row margins are directed to a +/- half of T separately; only the appropriate sign is nonzero.
 aa=ds[np.array(U),af];bb=ds[np.array(U),af^1];cols=ds[np.array(T),k]
 if aa.sum()+bb.sum()!=2 or cols.sum()!=2:return
 x=[(i,j)for i in range(3)for j in range(6)if cols[j] and (aa if j<3 else bb)[i]]
 for (i,j),(u,v)in combinations(x,2):
  mm=np.zeros((3,6),dtype=np.int64);mm[i,j]=mm[u,v]=1
  if np.array_equal(mm[:,:3].sum(axis=1),aa)and np.array_equal(mm[:,3:].sum(axis=1),bb) and np.array_equal(mm.sum(axis=0),cols):yield mm
def has_half(T,Vc,B4,k):
 for U in configs[k]:
  U=list(U);Q=(27*np.eye(2,dtype=np.int64)+1)*den-pred[np.ix_(U[:2],U[:2])]
  for W in arcs(T,U,k):
   # A pair with too many common wing sites cannot be a graph pair in this incidence pattern.
   if any(common(i,j)+W[u,v]>2 for u,i in enumerate(U)for v,j in enumerate(T)):continue
   X=(1-9*W[:2,[0,1,3,4]])*den-pred[np.ix_(U[:2],Vc)]
   T6=np.block([[B4,X.T],[X,Q]])
   if det(T6)!=0:continue  # 39 independent old vectors plus 6 cannot fit in 44
   if not psd4(T6):continue
   return True
 return False
from itertools import permutations
st=Counter();live=[]
for iii,t in enumerate(configs[af]):
 for opp in configs[af^1]:
  T=list(t)+list(opp);Vc=[T[i]for i in (0,1,3,4)];base=(27*np.eye(4,dtype=np.int64)+1)*den-pred[np.ix_(Vc,Vc)]
  if not psd4(base[:2,:2])or not psd4(base[2:,2:]):st['individual-half']+=6;continue
  for perm in permutations(range(3)):
   graph=np.zeros((6,6),dtype=np.int64)
   for x in range(3):
    for y in range(3):graph[x,3+y]=graph[3+y,x]=int(perm[x]!=y)
   ix=[0,1,3,4];B4=base-9*den*graph[np.ix_(ix,ix)]
   if not psd4(B4):st['resolved-gram']+=1;continue
   for k in sorted(configs,key=lambda k:len(configs[k])):
    if k//2==af//2:continue
    if not has_half(T,Vc,B4,k):st['cannot fit a second half']+=1;break
   else:st['surviving']+=1;live.append((iii,T,perm))
print('FINAL',c,den,len(configs[af]),len(configs[af^1]),st,live[:2],flush=True)

expected={(0,3,5,6,10,12,17):(103683510,40,4200,5200,200),(3,5,6,9,10,12,17):(515970,70,0,29200,200)}[c]
assert not live and (den,len(configs[af]),st['individual-half'],st['resolved-gram'],st['cannot fit a second half'])==expected


assert len(configs[af^1])==expected[1]
