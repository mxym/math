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

from itertools import product
def induced(a,S):
 return [sum(((a[i]>>j)&1)<<k for k,j in enumerate(S)) for i in S]
allw=[]
for cs in product(range(3),repeat=6):
 if any(cs.count(c)!=2 for c in range(3)):continue
 for sg in product(range(2),repeat=6):allw.append(tuple(site(i,2*c+s) for i,(c,s) in enumerate(zip(cs,sg))))
def go(ix):
 m=len(ix);G=induced(H49,list(range(39))+[39+i for i in ix]);n=len(G);H=matrix(G).astype(np.int64);gram=np.array(intmat(G,-1,3,4));p=np.array(p7(gram.tolist())[0]); assert len(p)==38
 dep=[i for i in range(n) if i not in p];inv=np.array([r[38:] for r in p7([list(r)+[int(i==j) for j in range(38)] for i,r in enumerate(gram[np.ix_(p,p)].tolist())])[2]],dtype=np.int64)
 K=np.array(budgets(G));v=np.zeros((len(allw),n),dtype=np.int64);v[np.arange(len(allw))[:,None],np.array(allw)]=1;seen=set(); profiles=0;orig=set()
 for q in range(3):
  for sub in combinations(range(39,n),q):
   x=v.copy();x[:,sub]=1;g=(x@H+x<=2).all(1)&((x*(x@(K==0))).sum(1)==0)
   idx=np.flatnonzero(g);u=4-x[idx];c=u[:,p]@inv%7
   mask=(((c* u[:,p]).sum(1)%7)==0)&((c@gram[np.ix_(p,dep)]%7)==u[:,dep]).all(1)
   for wi in idx[mask]:
    seen.add(int(wi));profiles+=1
    for i in set(range(10))-set(ix):
     if allw[wi]==tuple(site(a,letter) for a,letter in enumerate(w[i])) and set(sub)=={39+j for j,x0 in enumerate(ix) if H49[39+i]>>(39+x0)&1}:orig.add(i)
 print('included',ix,'profiles',profiles,'words',len(seen),'omitted reappears',sorted(orig),flush=True);assert orig==set(range(10))-set(ix)
 return profiles,len(seen)
out=[go([i for i in range(10) if i!=dro]) for dro in range(10)];eight=go(list(range(8)))
assert [r[0] for r in out]==[43,49,39,41,36,43,43,43,32,42] and max(r[1] for r in out)==48 and eight==(321,293)
