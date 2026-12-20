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
def pairaccept(N,k1,k2):
 gram=(N.T@U).T@(N.T@U)
 if not positive_definite(36*U.T@U-gram):return False
 lo,zero,hi=inertia(gram-4*U.T@U)
 return hi<=k1+k2 and lo<=min(k1,k2)
@lru_cache(None)
def sfills(i,j,m):
 N=Kbase[m][T[i][:,None],T[j][None,:],:,:]
 slots=[[(a,b),sum(N[a,b].flat)==0] for a,b in product(range(5),repeat=2)]
 unknown=tuple(pair for pair,b in slots if b)
 R=(W-N.sum(axis=1))//2; C=(W-N.sum(axis=0))//2
 assert R.min()>=0 and C.min()>=0
 perms=list(permutations(range(3)))
 rr=[[[int(v) for v in row] for row in A] for A in R];cc=[[[int(v) for v in row] for row in A] for A in C]
 def side(A):
  colors=[set() for _ in range(5)]
  for x,y,t in product(range(5),range(5),range(3)):
   rows=tuple(s for s in range(3) if A[x,y,s,t]%2)
   if rows:colors[x].add(rows)
  return sum(min(2,len(c)) for c in colors)-min(2,len(set.union(*colors)))
 k1=side(N);k2=side(N.transpose(1,0,3,2))
 fixed=[];solutions=[]
 def rec(unk):
  if not unk:
   w=np.array(N)
   for a,b,p in fixed:
    for h in range(3):w[a,b,h,p[h]]=2
   v=w.transpose(0,2,1,3).reshape(15,15).astype(np.int64)
   return pairaccept(v,k1,k2)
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
 return worked
def spec(i,j,m):
   N=Kbase[m][T[i][:,None],T[j][None,:],:,:]
   m1=int(((N%2).sum(axis=(2,3))==4).sum());m2=int(((N%2).sum(axis=(2,3))==6).sum())
   def side(A):
    colors=[set() for _ in range(5)]
    for x,y in product(range(5),repeat=2):
     for t in range(3):
      rows=tuple(s for s in range(3) if A[x,y,s,t]%2)
      if rows: assert len(rows)==2;colors[x].add(rows)
    return sum(min(2,len(c)) for c in colors)-min(2,len(set.union(*colors)))
   k=side(N)+side(N.transpose(1,0,3,2)); return 100-2*m1-3*m2<20+16*k if k else 100-2*m1-3*m2==20
def isinv(m):return len({app(m,x) for x in range(4)})==4
def rk(ar):
 B={}
 for r in ar:
  while r:
   k=r.bit_length()
   if k in B:r^=B[k]
   else:B[k]=r;break
 return len(B)
def validtri(a,b,c):
 e1=[(app(a,1<<i)<<2)|(app(b,1<<i)<<4) for i in range(2)]
 e2=[app(tr(a),1<<i)|(app(c,1<<i)<<4) for i in range(2)]
 e3=[app(tr(b),1<<i)|(app(tr(c),1<<i)<<2) for i in range(2)]
 return rk(e1+e2+e3)==4
def fullrank2triples():
 bs=basic();edge={};raw=0
 for mm,i,j in np.argwhere(bs):
  m=int(mm)+1;i=int(i);j=int(j)
  if not isinv(m) or j<i or j==i and tr(m)<m:continue
  if not fills(i,j,m):continue
  k=1 if i==j and tr(m)==m else 2;raw+=k
  if not spec(i,j,m) or not sfills(i,j,m):continue
  edge.setdefault((i,j),[]).append(m)
  if k==2:edge.setdefault((j,i),[]).append(tr(m))
 rr=[]
 for (i,j),A in edge.items():
  for k in range(len(Ts)):
   for a,b,c in product(A,edge.get((i,k),[]),edge.get((j,k),[])):
    if validtri(a,b,c):rr.append((i,j,k,a,b,c))
 print('full pair',raw,'after spec',sum(map(len,edge.values())),'triples',len(rr),'type triples',len(set(tuple(sorted(x[:3])) for x in rr)),flush=True)
 return rr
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
@lru_cache(None)
def goodfills(i,j,m):
 P=Kbase[m][T[i][:,None],T[j][None,:],:,:]
 l=dirleak(P); r=dirleak(P.transpose(1,0,3,2))
 return [w for h in fills(i,j,m,True) if pairaccept((w:=basew(i,j,m,h)),l,r)]
Hcontrast=np.kron(np.vstack([np.eye(4,dtype=np.int64),-np.ones((1,4),dtype=np.int64)]),np.vstack([np.eye(2,dtype=np.int64),-np.ones((1,2),dtype=np.int64)]))
H3=np.kron(np.eye(3,dtype=np.int64),Hcontrast)
def det_exact(m):
 a=m.tolist();d=1;s=1
 while len(a)>1:
  j=next((j for j in range(len(a)) if a[j][0]),None)
  if j is None:return 0
  if j:a[0],a[j]=a[j],a[0];s=-s
  p=a[0][0]
  a=[[(p*a[i][j]-a[i][0]*a[0][j])//d for j in range(1,len(a))] for i in range(1,len(a))];d=p
 return s*a[0][0]
def final_run():
 triples=fullrank2triples();rr=0;cnt=Counter()
 # Sort by type to remove only named group permutations, leave every within-type alignment.
 keep={r for r in triples if r[0]<=r[1]<=r[2]}
 for i,j,k,a,b,c in sorted(keep):
  A=goodfills(i,j,a);B=goodfills(i,k,b);C=goodfills(j,k,c);local=Counter()
  for x,y,z in product(A,B,C):
   Q=np.zeros((45,45),dtype=np.int64);Q[:15,15:30]=x;Q[:15,30:]=y;Q[15:30,30:]=z
   Q+=Q.T.copy()
   # Actual full-graph Rayleigh quotient on these contrast vectors is <=3.
   H=H3[:,:17]
   minor=det_exact(H.T@(6*np.eye(45,dtype=np.int64)-Q)@H)
   assert minor<0,(i,j,k,a,b,c,minor)
   local[minor]+=1;cnt[minor]+=1;rr+=1
  print('core',i,j,k,a,b,c,'unsigned',len(A),len(B),len(C),'negative minors',dict(local),flush=True)
 print('failed',rr,'survivors',0,flush=True)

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
def leakcols(N):
 n=N.tolist() if hasattr(N,'tolist') else N
 cols=[]
 for b,t in product(range(5),range(3)):
  hits=[]
  for a in range(5):
   ss=[h for h in range(3) if n[3*a+h][3*b+t]%2]
   assert len(ss) in (0,2)
   if ss:hits.append((a,*ss))
  if not hits:continue
  for rest in product([1,-1],repeat=len(hits)-1):
   v=[0]*15
   for (a,x,y),z in zip(hits,[1,*rest]):v[3*a+x]=z;v[3*a+y]=-z
   if not any(sum(v[g::3]) for g in range(3)):cols.append(v)
 return spanbasis(cols)
def transpose(x):return list(map(list,zip(*x)))
def mult(x,v):return [sum(a*b for a,b in zip(row,v)) for row in x]
def protected_test(N, target=4):
 n=N.tolist() if hasattr(N,'tolist') else N;m=transpose(n)
 complement=[[int(i//3==j) for i in range(15)] for j in range(5)]+[[int(i%3==j) for i in range(15)] for j in range(3)]
 A=spanbasis(complement+leakcols(n));B=spanbasis(complement+leakcols(m))
 while True:
  C=spanbasis(A+[mult(n,z) for z in B]);D=spanbasis(B+[mult(m,z) for z in A])
  if (len(C),len(D))==(len(A),len(B)):break
  A,B=C,D
 I=[[int(i==j) for i in range(15)] for j in range(15)]
 for O,x,y in [(A,n,m),(B,m,n)]:
  pow2=[[a-target*b for a,b in zip(mult(x,mult(y,col)),col)] for col in I]
  if len(spanbasis(O+pow2))>len(O):return False,(15-len(A),15-len(B))
 return True,(15-len(A),15-len(B))

def run_rank2_pairs():
 for i,j,m in [(0,51,6),(0,51,13),(51,51,6)]:
  n=0
  for w in goodfills(i,j,m):
   assert protected_test(w)==(False,(4,4))
   assert protected_test(w,24)==(True,(4,4))
   n+=1
  print('forbidden four pairs at plus/minus sqrt(6)',i,j,m,n)
if __name__=='__main__':run_rank2_pairs()
