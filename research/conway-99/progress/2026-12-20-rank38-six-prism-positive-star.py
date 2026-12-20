"""Exact 49-site positive and parabolic continuation check. Python 3.10+, NumPy."""
import numpy as np
from itertools import combinations
def bits(w):
 while w:
  b=w&-w;yield b.bit_length()-1;w-=b
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def intmat(adj,scale,diag,unit):
 return [[diag*(i==j)+scale*(adj[i]>>j&1)+unit for j in range(len(adj))] for i in range(len(adj))]
def p7(A):
 t=[[x%7 for x in r] for r in A];p=[];d=1;n=len(A)
 for j in range(len(t[0])):
  k=len(p);rs=[i for i in range(k,n) if t[i][j]]
  if not rs:continue
  i=rs[0];t[i],t[k]=t[k],t[i];d=d*(1 if i==k else -1)*t[k][j]%7
  z=pow(t[k][j],-1,7);t[k]=[a*z%7 for a in t[k]]
  for i in range(n):
   if i!=k and t[i][j]:z=t[i][j];t[i]=[(a-z*b)%7 for a,b in zip(t[i],t[k])]
  p.append(j)
  if len(p)==n:break
 return p,d,t
def submatrix(A,p):return [[A[i][j] for j in p] for i in p]
def gramrank(A):
 p,_,_=p7(A);_,disc,_=p7(submatrix(A,p));return len(p),disc
def dots(v,n):return [(v>>i)&1 for i in range(n)]
def budgets(adj):
 n=len(adj)
 return [[(14 if i==j else 2)-(adj[i]>>j&1)-(adj[i]&adj[j]).bit_count() for j in range(n)] for i in range(n)]
def eligible(adj):
 n=len(adj);return all(not(adj[i]>>i&1) and all((adj[i]>>j&1)==(adj[j]>>i&1) for j in range(i)) for i in range(n)) and min(min(r) for r in budgets(adj))>=0

def psd_profile(t):
 # Fraction-free symmetric Schur elimination; a zero diagonal of a PSD
 # remainder forces a zero row. Every negative and such nonzero row is a NO.
 A=[r.copy() for r in t];piv=[];den=1;n=len(A)
 for i in range(n):
  h=A[i][i]
  if h<0:return None
  if h==0:
   if any(A[i][j] for j in range(i+1,n)):return None
   continue
  piv.append(i)
  for j in range(i+1,n):
   for l in range(j,n):
    z=h*A[j][l]-A[j][i]*A[i][l];assert z%den==0
    A[j][l]=A[l][j]=z//den
  den=h
 return piv

def matrix(a):return np.array([dots(v,len(a)) for v in a],np.int16)
def build(ar):
 assert len(ar)==3 and all(sorted(m)==list(range(12)) for m in ar)
 a=[0]*39
 def edge(i,j):
  assert i!=j and not a[i]>>j&1
  a[i]|=1<<j;a[j]|=1<<i
 for i,j in combinations(range(3),2):edge(i,j)
 for h,m in enumerate(ar):
  for i,z in enumerate(m):
   edge(h,3+12*h+i)
   if not i%2:edge(3+12*h+i,4+12*h+i)
   edge(3+12*h+i,3+12*((h+1)%3)+z)
 return a

def augment(adj,vs,es):
 n=len(adj);t=adj.copy()+list(vs)
 for j,v in enumerate(vs):
  for i in bits(v):t[i]|=1<<(n+j)
 for (i,j),e in zip(combinations(range(len(vs)),2),es):
  if e:t[n+i]|=1<<(n+j);t[n+j]|=1<<(n+i)
 return t

w=[[0,0,2,2,4,4],[0,1,3,4,2,5],[0,5,4,1,2,2],[0,2,2,5,5,0],[0,3,4,5,3,1],[0,2,5,3,0,4],[0,4,5,2,1,2],[0,4,3,0,5,3],[0,3,1,3,4,5],[0,5,0,4,3,3]];mate=[1,0,7,4,3,8,9,2,5,6]
def site(i,c):return 3+12*(c//2)+2*i+c%2
def port(v):return next(2*(i-1)+c for i,c in enumerate(v) if i and c<2)
a=build([list(range(12))]*3)
words=[sum(1<<site(i,c) for i,c in enumerate(row)) for row in w]
H49=augment(a,words,[int(mate[port(w[i])]==port(w[j])) for i,j in combinations(range(10),2)])
ga=gramrank(intmat(H49,-1,3,4));pa=[len(psd_profile(intmat(H49,k,d,u))) for k,d,u in [(-9,27,1),(11,44,-2)]];print('physical',eligible(H49),'finite',ga,'real',pa,flush=True);print('adjacency masks',H49);assert eligible(H49) and ga==(38,4) and pa==[40,45]
import itertools
W=[]
for choices in itertools.product(range(3),repeat=6):
 if any(choices.count(c)!=2 for c in range(3)):continue
 for signs in itertools.product(range(2),repeat=6):
  row=[site(i,2*c+t) for i,(c,t) in enumerate(zip(choices,signs))]
  if row[0]!=3:W.append(row)
n=49;H=matrix(H49).astype(np.int64);K=12*np.eye(n,dtype=np.int64)+2-H-H@H;M=intmat(H49,-1,3,4);p,_,_=p7(M);o=[i for i in range(n) if i not in p];p=np.array(p);o=np.array(o)
V0,S=np.zeros((len(W),n),dtype=np.int16),np.array(W,dtype=np.int16);V0[np.arange(len(W))[:,None],S]=1
MM=np.array(M,dtype=np.int64);Bp=MM[np.ix_(p,p)].tolist();B1=p7([r+[int(i==j) for j in range(38)] for i,r in enumerate(Bp)])[2];B1=np.array([r[38:] for r in B1],dtype=np.int64)
raw=phys=lin=good=0;out=[];p38=[]
for b in [1,2]:
 for sub in combinations(range(39,49),b):
  v=np.copy(V0);v[:,sub]=1;u=v@H+v
  ok=(v[:,:39]@H[:39,3]+b==2)&(u<=2).all(1)&((v@np.array(K==0,dtype=np.int16)*v).sum(1)==0)
  # Each old-neighbour count is nonnegative, so no cancellation in the same-word K=0 test.
  raw+=int(np.sum((v[:,:39]@H[:39,3]+b)==2));ids=np.where(ok)[0];phys+=len(ids)
  uu=4-v[ids].astype(np.int64);Y=uu[:,p]@B1%7
  sel=(Y@MM[np.ix_(p,o)]%7==uu[:,o]).all(1);lin+=int(sel.sum())
  sel &= ((Y*uu[:,p]).sum(1)%7==0);good+=int(sel.sum())
  for i in ids[sel]:p38.append([W[i],sub]);out.extend([])
print('full-star exterior: raw',raw,'physical',phys,'projective agreement on dependent rows',lin,'norm-zero',good,flush=True)
# These compulsory within-wing pairs NOT seen in the fixed star and so needing an extension.
seen={tuple(sorted((i,j))) for w0 in w for i,j in combinations([site(k,c) for k,c in enumerate(w0)],2)};cov={tuple(sorted((i,j))) for row,_ in p38 for i,j in combinations(row,2)}
missing=[(i,j) for wing in range(3) for i,j in combinations(range(3+12*wing,15+12*wing),2) if (i-3)//2!=(j-3)//2 and (i,j) not in seen and (i,j) not in cov]
print('missing compulsory old pairs',len(missing),missing[:12],flush=True);assert (raw,phys,lin,good,len(missing))==(115200,7931,158,16,107)
