from itertools import combinations_with_replacement as cwr, product,permutations
from collections import Counter
from functools import lru_cache
G=[(0,)+tuple(t) for t in permutations((1,2,3))]
G.sort()
S=list(product(range(4),repeat=2));S=[(a,b,a^b) for a,b in S]
D=set(S)
def canon(rows):
 return min(tuple(sorted(tuple(g[x] for x in row) for row in rows)) for g in G)
def types():
 out=set()
 for x in cwr(S,5):
  if len({v for y in x for v in y if v})<2:continue
  if any(x[0][j]^x[1][j]^x[2][j]^x[3][j]^x[4][j] for j in range(2)):continue
  out.add(canon(x))
 return sorted(out)
Ts=types()
print('group',len(Ts),Counter((sum(any(r) for r in x),sum(len(set(r))==3 for r in x)) for x in Ts),flush=True)
import numpy as np
T=np.array([[S.index(v) for v in row] for row in Ts],dtype=np.int8)
W=np.array([[2 if c==d else 4 for d in range(3)] for c in range(3)],dtype=np.int8)
def app(m,x):
 return (m&3 if x&1 else 0)^(m>>2 if x&2 else 0)
def Nfix(m,u,v):
 tab=np.array([[(app(m,x)&y).bit_count()%2 for y in v] for x in u],dtype=np.int8)
 wt=tab.sum()
 if wt==4:
  i=(tab.sum(axis=1)==0).argmax();j=(tab.sum(axis=0)==0).argmax()
  tab[i,j]=2
 assert wt in [0,4,6]
 return tab
Kbase=np.array([[[Nfix(m,u,v) for v in S] for u in S] for m in range(16)],dtype=np.int8)
tr=lambda m:((m&1)|(m>>1&2)|(m<<1&4)|(m&8))
def basic():
 ans=[]
 for m in range(1,16):
  P=Kbase[m]
  X=P[T,:,:,:].sum(axis=1)
  ca=(X<=W).all(axis=(2,3))&((X%2==0).all(axis=(2,3)))
  # each fixed source group and target slab: available zero cells require remaining colors (even)
  f=ca[:,T].all(axis=2)
  Y=P[:,T,:,:].sum(axis=2)
  cb=(Y<=W).all(axis=(2,3))&((Y%2==0).all(axis=(2,3)))
  f &= cb[T,:].all(axis=1)
  ans.append(f)
 return np.array(ans)
@lru_cache(None)
def fills(i,j,m,full=False):
 N=Kbase[m][T[i][:,None],T[j][None,:],:,:]
 slots=[[(a,b),sum(N[a,b].flat)==0] for a,b in product(range(5),repeat=2)]
 unknown=tuple(pair for pair,b in slots if b)
 R=(W-N.sum(axis=1))//2; C=(W-N.sum(axis=0))//2
 assert R.min()>=0 and C.min()>=0
 perms=list(permutations(range(3)))
 rr=[[[int(v) for v in row] for row in A] for A in R];cc=[[[int(v) for v in row] for row in A] for A in C]
 fixed=[];solutions=[]
 def rec(unk):
  if not unk:
   if full:solutions.append(fixed[:]);return False
   return True
  best=None
  for a,b in unk:
   possible=[p for p in perms if all(rr[a][h][p[h]] and cc[b][h][p[h]] for h in range(3))]
   if not possible:return False
   if best is None or len(possible)<len(best[2]):best=a,b,possible
  a,b,ps=best;rem=tuple(ab for ab in unk if ab!=(a,b))
  for p in ps:
   for h,t in enumerate(p):rr[a][h][t]-=1;cc[b][h][t]-=1
   fixed.append((a,b,p)); ret=rec(rem);fixed.pop()
   for h,t in enumerate(p):rr[a][h][t]+=1;cc[b][h][t]+=1
   if ret:return True
  return False
 worked=rec(unknown)
 return (solutions if full else worked)
def stats():
 bs=basic();ans=Counter();allOK=[]
 for mm,i,j in np.argwhere(bs):
  m=int(mm)+1;i=int(i);j=int(j)
  if j<i:continue
  if j==i and tr(m)<m:continue
  if fills(i,j,m):
   k=1 if i==j and tr(m)==m else 2
   ans[(2 if len({app(m,x) for x in range(4)})==4 else 1)]+=k
   allOK.append((i,j,m))
   if k==2:allOK.append((j,i,tr(m)))
 print('basic',len(np.argwhere(bs)),'exact',ans,flush=True)
 return sorted(allOK)
# Exact arithmetic: all products forming the small matrices below are bounded well inside int64.
# Determinants and congruence then use Python's unlimited integers.
from math import gcd
U=np.kron(np.eye(5,dtype=np.int64),np.vstack([np.eye(2,dtype=np.int64),-np.ones((1,2),dtype=np.int64)]))
def positive_definite(R):
 a=R.tolist();d=1
 while a:
  z=a[0][0]
  if z<=0:return False
  a=[[(z*a[i][j]-a[i][0]*a[0][j])//d for j in range(1,len(a))] for i in range(1,len(a))]
  d=z
 return True
def inertia(R):
 a=R.tolist();out=[0,0,0]
 while a:
  n=len(a)
  i=next((i for i in range(n) if a[i][i]),None)
  if i is None:
   pair=next(((i,j) for i in range(n) for j in range(i) if a[i][j]),None)
   if pair is None:out[1]+=n;break
   i,j=pair
   for k in range(n):a[i][k]+=a[j][k]
   for k in range(n):a[k][i]+=a[k][j]
  z=a[i][i];out[2 if z>0 else 0]+=1;ri=[k for k in range(n) if k!=i]
  a=[[abs(z)*a[k][l]-(1 if z>0 else -1)*a[k][i]*a[l][i] for l in ri] for k in ri]
  g=gcd(*(v for row in a for v in row))
  if g>1:a=[[v//g for v in row] for row in a]
 return tuple(out)
def isinv(m):return len({app(m,x) for x in range(4)})==4
def basew(i,j,m,sol):
 n=Kbase[m][T[i][:,None],T[j][None,:],:,:].copy()
 for a,b,p in sol:
  for h,t in enumerate(p):n[a,b,h,t]=2
 return n.transpose(0,2,1,3).reshape(15,15).astype(int)
def dirleak(N):
 dirs=[set() for _ in range(5)]
 for a,b,t in product(range(5),range(5),range(3)):
  rows=tuple(s for s in range(3) if N[a,b,s,t]%2)
  if rows:dirs[a].add(rows)
 return sum(min(2,len(z)) for z in dirs)-min(2,len(set.union(*dirs)))
# An exact local test on one concrete 15-by-15 integer color-count matrix N.
# Rows/cols are in prism-major, global hue-minor order.
from itertools import product
from math import gcd
def spanbasis(columns):
 B={}
 for col in columns:
  v=list(map(int,col))
  for p,u in sorted(B.items()):
   if v[p]:
    left=u[p];right=v[p]
    v=[left*x-right*y for x,y in zip(v,u)]
    d=gcd(*v)
    if d>1:v=[x//d for x in v]
  p=next((p for p,x in enumerate(v) if x),None)
  if p is not None:
   d=gcd(*v);B[p]=[x//d for x in v]
 return list(B.values())
def transpose(x):return list(map(list,zip(*x)))
def mult(x,v):return [sum(a*b for a,b in zip(row,v)) for row in x]
def h2all2():
 bs=basic();cc=Counter();hist=Counter();survs=[]
 for mm,i,j in np.argwhere(bs):
  m=int(mm)+1;i=int(i);j=int(j)
  if not isinv(m) or j<i or j==i and tr(m)<m:continue
  sols=fills(i,j,m,True);coun=1 if i==j and tr(m)==m else 2
  for sol in sols:
   n=basew(i,j,m,sol);P4=Kbase[m][T[i][:,None],T[j][None,:],:,:]
   g=(n.T@U).T@(n.T@U);neg,g3,_=inertia(36*U.T@U-g)
   cc['fill']+=coun
   if neg:continue
   cc['psd']+=coun
   lo,one,hi=inertia(g-4*U.T@U)
   k1=dirleak(P4);k2=dirleak(P4.transpose(1,0,3,2))
   if hi-g3>k1+k2:continue
   cc['gap inertia']+=coun
   survs.append((i,j,m,sol,g3,k1,k2,n))
   hist[g3]+=coun
 print('rank2 (two highs) census',cc,'forced C multiplicity upper tests',hist,flush=True)
 return survs
def h2cols(n):
 W=36*np.eye(15,dtype=np.int64)-n@n.T
 # W symmetric; d has no component at its eigenspace 0 iff d in im W.
 base=spanbasis(W.tolist());cols=[]
 for b,t in product(range(5),range(3)):
  hits=[]
  for a in range(5):
   rr=[h for h in range(3) if n[3*a+h,3*b+t]%2]
   if rr:hits.append((a,*rr))
  if not hits:continue
  cur=[]
  for sg in product([-1,1],repeat=len(hits)-1):
   v=[0]*15
   for (a,x,y),z in zip(hits,[1,*sg]):v[3*a+x]=z;v[3*a+y]=-z
   if any(sum(v[h::3]) for h in range(3)):continue
   if len(base)<15 and len(spanbasis(base+[v]))>len(base):continue
   cur.append(v)
  if not cur:return None
  cols.extend(cur)
 return spanbasis(cols)
def h2protect(n):
 A=h2cols(n);B=h2cols(n.T)
 if A is None or B is None:return 'top-leak',()
 com=[[int(i//3==j) for i in range(15)] for j in range(5)]+[[int(i%3==j) for i in range(15)] for j in range(3)]
 A=spanbasis(A+com);B=spanbasis(B+com)
 m=n.T.tolist();nl=n.tolist()
 while True:
  C=spanbasis(A+[mult(nl,w) for w in B]);D=spanbasis(B+[mult(m,w) for w in A])
  if (len(A),len(B))==(len(C),len(D)):break
  A,B=C,D
 dims=[]
 for G,gg in [(A,n@n.T),(B,n.T@n)]:
  M=gg.astype(object);I=np.eye(15,dtype=object);poly=M@(M-4*I)@(M-36*I)
  if len(spanbasis(G+poly.tolist()))>len(G):return 'irrational',()
  dim=15-len(G)
  # on protected space multiplicity of t is dim minus ranks of M-tI modulo nuisance space.
  eig=tuple(dim-(len(spanbasis(G+(M-t*I).tolist()))-len(G)) for t in (0,4,36))
  dims.append(eig)
 return 'survive',tuple(dims)
def h2bigrun():
 rows=h2all2();h=Counter()
 for i,j,m,sol,g3,k1,k2,n in rows:
  alg,dim=h2protect(n);h[(alg,g3,dim)]+=(1 if i==j and tr(m)==m else 2)
 print('stage',h,flush=True)

if __name__=='__main__': h2bigrun()
