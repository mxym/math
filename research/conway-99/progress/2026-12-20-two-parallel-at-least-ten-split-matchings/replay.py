# Exact small-support replay. Python standard library + numpy (integer matrices only).

from itertools import combinations,product,permutations
from functools import lru_cache
from collections import Counter,defaultdict
import numpy as np
P3=list(permutations(range(3)));PERMAT=np.array([np.eye(3,dtype=np.int8)[list(p)] for p in P3]);FULL=2*(2*np.ones((3,3),np.int8)-np.eye(3,dtype=np.int8))
# The natural four-dimensional parity block: the upper-left 2-by-2 determines all others.
def make(a):
 R=[[(a>>(2*i+j))&1 for j in (0,1)] for i in (0,1)]
 for row in R:row.append(row[0]^row[1])
 R.append([R[0][j]^R[1][j] for j in range(3)]);R=np.array(R,dtype=np.int8)
 Z=np.where(R.sum(1)==0)[0];T=np.where(R.sum(0)==0)[0]
 if a and len(Z):R[Z[0],T[0]]=2
 return R
BKS=[make(a) for a in range(16)]
def encode(R):return sum((int(R[i,j])%2)<<(2*i+j) for i,j in product(range(2),repeat=2))
def rankbin(v):
 B={}
 for x in v:
  while x:
   k=x.bit_length()-1
   if k not in B:B[k]=x;break
   x^=B[k]
 return len(B)
def graphlist(e):
 for a in range(2,e//2+1):
  for b in range(a,e//2+1):
   if a*b<e:continue
   ps=list(product(permutations(range(a)),permutations(range(b))));seen=set()
   for ch in combinations(range(a*b),e):
    if ch in seen:continue
    edges=[divmod(k,b) for k in ch]
    if min(min(sum(i==r for i,j in edges) for r in range(a)),min(sum(j==c for i,j in edges) for c in range(b)))<2:continue
    ac=[]
    for p,q in ps:
     g=tuple(sorted(p[i]*b+q[j] for i,j in edges));seen.add(g)
     if g==ch:ac.append(tuple(edges.index((p[i],q[j])) for i,j in edges))
    yield a,b,edges,ac
def assignments(a,b,E,aut):
 N=a+b;par=list(range(N));tree=[];ch=[]
 def root(i):
  while par[i]!=i:i=par[i]
  return i
 for pos,(i,j) in enumerate(E):
  j+=a;x,y=root(i),root(j)
  if x==y:ch.append(pos)
  else:tree.append(pos);par[x]=y
 gauge=[[encode(R[np.ix_(p,p)]) for R in BKS] for p in P3]
 seen=set()
 for row in product(range(1,16),repeat=len(ch)):
  u=[0]*len(E);s=[0]*N
  for j,w in zip(ch,row):
   i,k=E[j];u[j]=w;s[i]^=w;s[a+k]^=w
  rem=set(tree)
  while rem:
   deg=Counter(v for j in rem for v in (E[j][0],E[j][1]+a))
   j=next(j for j in rem if deg[E[j][0]]==1 or deg[E[j][1]+a]==1);i,k=E[j];k+=a;w=s[i] if deg[i]==1 else s[k];u[j]=w;s[i]^=w;s[k]^=w;rem.remove(j)
  if any(x==0 for x in u) or tuple(u) in seen:continue
  assert not any(s)
  for g in gauge:
   for v in aut:seen.add(tuple(g[u[j]] for j in v))
  P=np.zeros((5,5,3,3),dtype=np.int8)
  for (i,j),w in zip(E,u):P[i,j]=BKS[w]
  W=P.transpose(0,2,1,3).reshape(15,15)
  r=rankbin([sum((int(v)%2)<<j for j,v in enumerate(row)) for row in W])
  if r>=4:yield r,P
@lru_cache(None)
def rowopts(d,rr):
 rem=np.array(rr,dtype=np.int8).reshape(3,3);res=[]
 def rec(v):
  if len(v)==d:res.append(tuple(v));return
  for i,R in enumerate(PERMAT):
   if (rem>=R).all():rem[:]-=R;rec(v+[i]);rem[:]+=R
 rec([]);return res
def ff(P):
 X=P.copy();R=(FULL[None,:,:]-P.sum(1));C=(FULL[None,:,:]-P.sum(0))
 if R.min()<0 or C.min()<0 or np.any(R%2) or np.any(C%2):return
 R=R//2;C=C//2
 free=[np.where(P[i].sum((1,2))==0)[0] for i in range(5)];ls=[rowopts(len(f),tuple(R[i].flatten())) for i,f in enumerate(free)]
 if not all(ls):return
 order=sorted(range(5),key=lambda x:len(ls[x]));ordk=np.array(order)
 # last row entered by column deficits.
 def rec(t):
  i=order[t];ff=free[i]
  if t==4:
   if any(C[j].sum()!=0 for j in range(5) if j not in ff):return
   q=C[ff]
   if np.any(q.sum(1)!=1) or np.any(q.sum(2)!=1):return
   X[i,ff]=2*q
   yield X.transpose(0,2,1,3).reshape(15,15).astype(np.int64);return
  for row in ls[i]:
   q=PERMAT[list(row)];cq=C[ff]
   if np.any(cq<q):continue
   C[ff]-=q;X[i,ff]=2*q;yield from rec(t+1);C[ff]+=q
 yield from rec(0)

from math import gcd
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

U=np.kron(np.eye(5,dtype=np.int64),np.vstack([np.eye(2,dtype=np.int64),-np.ones((1,2),dtype=np.int64)]))
Rcontrast=np.kron(np.vstack([np.eye(4,dtype=np.int64),-np.ones((1,4),dtype=np.int64)]),np.vstack([np.eye(2,dtype=np.int64),-np.ones((1,2),dtype=np.int64)]))
Mt=Rcontrast.T@Rcontrast
def allcols(n):
 col=[]
 for b,t in product(range(5),range(3)):
  hits=[]
  for a in range(5):
   xs=[h for h in range(3) if n[3*a+h,3*b+t]%2]
   if xs:hits.append((a,*xs))
  if not hits:continue
  ss=[]
  for tt in product([1,-1],repeat=len(hits)-1):
   v=np.zeros(15,dtype=np.int64)
   for (a,x,y),s in zip(hits,(1,*tt)):v[3*a+x]=s;v[3*a+y]=-s
   if not np.any(v.reshape(5,3).sum(0)):ss.append(Rcontrast.T@v)
  if not ss:return None
  col.append(np.array(ss,dtype=np.int64))
 return col

def psd(q):return inertia(np.asarray(q,dtype=np.int64))[0]==0
def gap(n):
 cs=allcols(n);ds=allcols(n.T)
 if cs is None or ds is None:return False
 zero=np.zeros((8,8),dtype=np.int64)
 G=Mt;R=Rcontrast;X=n.T@R;Y=n@R;K=2*R.T@n@R
 for l,h,s in [(1,3,1),(-2,-1,1),(-4,3,-1)]:
  # PSD with positive sign: overestimate a single physical dyad by sum of all its legal dyads.
  # With negative sign: drop optional dyads; the remaining negative terms are forced.
  def cov(v):return sum((q.T@q for q in v if s==1 or len(q)==1),zero.copy())
  E=s*np.block([[X.T@X+cov(cs)+4*l*h*G,-(l+h)*K],[-(l+h)*K.T,Y.T@Y+cov(ds)+4*l*h*G]])
  if not psd(E):return False
 return True
def deficit(n):
 # y is the real hue of a prospective Z site. Counts in its two 5-tuples both have multiset 1,2,2 with y the singleton.
 # If N[i,a;j,b]=2 and both colors occur, their physical X-Y match is compulsory.
 proven=set();number=0
 for h in range(3):
  W=[u for u in product(range(3),repeat=5) if u.count(h)==1 and all(u.count(q)==2 for q in range(3) if q!=h)]
  for u in W:
   for v in W:
    c=[[n[3*i+a,3*j+b] for j,b in enumerate(v)] for i,a in enumerate(u)]
    required={(i,j) for i in range(5) for j in range(5) if c[i][j]==2}
    if len({i for i,j in required})<len(required) or len({j for i,j in required})<len(required):continue
    ok=0
    for p in permutations(range(5)):
     if all(c[i][p[i]] for i in range(5)) and all(p[i]==j for i,j in required):ok+=1
    if ok:
     number+=ok;proven.update((3*i+u[i],3*j+v[j]) for i,j in product(range(5),repeat=2))
 bad=[(i,j,int(4-n[i,j])) for i,j in product(range(15),repeat=2) if (i,j) not in proven]
 return number,bad
def check(e):
 table=[]
 for a,b,E,aut in graphlist(e):
  cnt=Counter()
  for r,Q in assignments(a,b,E,aut):
   cnt[r,0]+=1
   for n in ff(Q):
    cnt[r,1]+=1
    w=n.T@U
    if not psd(36*(U.T@U)-w.T@w):continue
    cnt[r,2]+=1
    if not gap(n):continue
    cnt[r,3]+=1
    m,bad=deficit(n)
    print('last table',e,'physical word + matchings',m,'first certified missing cell',bad[0] if bad else None,flush=True)
    assert bad
  print('support',a,b,E,'counts',sorted(cnt.items()),flush=True)
  table.append(cnt)
 nm=sum(table,Counter());return sorted(nm.items())
if __name__=='__main__':
 assert check(7)==[((4,0),5),((4,1),164),((4,2),32)]
 assert check(8)==[((4,0),56),((4,1),1036),((4,2),88),((4,3),4),((6,0),3),((6,1),156),((6,2),20)]
 assert check(9)==[((4,0),259),((4,1),570),((4,2),16),((5,0),12),((5,1),10),((6,0),10),((6,1),42),((6,2),7)]
 print('all three support sizes excluded')
