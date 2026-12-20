# Standalone integer replay for e=10. The saved final matrices can be checked separately using --quick.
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

def capmat(n):
 HOMS=[tuple(w) for w in product(range(3),repeat=5) if sorted(Counter(w).values())==[1,2,2]]
 idx=lambda i,j,a,b:15*(3*i+a)+3*j+b
 b=[10]*3+[4-int(t) for t in n.flatten()]+[4-2*int(a==h) for _ in range(10) for a,h in product(range(3),repeat=2)]+[int(t) for t in n.flatten()]
 C=[]
 for h in range(3):
  W=[u for u in HOMS if u.count(h)==1]
  for u in W:
   for v in W:
    c=[[n[3*i+a,3*j+b] for j,b in enumerate(v)] for i,a in enumerate(u)]
    must={(i,j) for i in range(5) for j in range(5) if c[i][j]==2}
    if len({i for i,j in must})<len(must) or len({j for i,j in must})<len(must):continue
    base=[h]+[3+idx(i,j,u[i],v[j]) for i,j in product(range(5),repeat=2)]+[228+i*9+3*a+h for i,a in enumerate(u+v)]
    for p in permutations(range(5)):
     if any(not c[i][p[i]] for i in range(5)) or any(p[i]!=j for i,j in must):continue
     C.append(tuple(base+[318+idx(i,p[i],u[i],v[p[i]]) for i in range(5)]))
 return C,b

import sys,json,zlib,base64
DATA='eJztlkuOgzAQRC/EgnAdxP2vMRAHu35ELGJFYVgEBXCX3X7dZeZ5fgzjUH6PAf+PwzSMyzDz0/Z/3Eas7/fn5Un7P233z3jRLJHlXvTLm33M+kb0W/Qr4vkeNXGlRR81ea6ij5o4F+vvo/huqvo+as/fI2FGiTcVixcVWZ/NtawDbsKnCOMsTAD3HrWYMM/SCPD6bC5bn8wl+dtcN+FThHsS6F1BN+GzhHu5aO9TYCPc8uYrE/KrVoBeuQJAUzIwTcnANKUHnFCrgVwB+0jvUYk+JFDXFAlARpEAZCQ96oS0R1MFxNp77d8VCHNuiTDurRPGXUmEk/8xYfVXJmxr/heE0aWcMLugE07nEO9e7UipADwLkgtL9OGXEBL2ClDCXgFMeJJ4zh8rAOfi/FMdftOlP0mYc3fC3D2JMLJxwql7vIfZCbyHY/QFCWeCqOkENVorJHUXu7R2F7u0dxe7tBPsdw5zLsmlZcSbCvmOS/cgzJq/fQ5fgbDkIfqWh7m05HGxc5hzcZfGUdmlZcQlCLPmb5/DfQinLxl2Qf1SeueystpKCHeQCaKy1UHVd5dt64v+WvUP/BsqJPq36JvyQQVILgceUmeUCsNckodwLslDWi5Ff1n+AP/auRM='
CERT=[[318], [322], [322], [318], [159, 319], [159, 322], [174, 320], [174, 323], [117, 322], [117, 319], [132, 323], [132, 320], [0, 1, 2, 5, 7, 9, 12, 13, 19, 25, 27, 36, 37, 39, 40, 43, 49, 51, 52, 55, 64, 65, 67, 69, 93, 100, 110, 114]]
ARCHIVE=json.loads(zlib.decompress(base64.b64decode(DATA)))
def verify():
 assert len(ARCHIVE)==len(CERT)==13
 for i,(n,y) in enumerate(zip(ARCHIVE,CERT)):
  C,b=capmat(np.array(n,dtype=np.int64));d=set(y)
  assert len(b)==543 and len(C)==[66,48,48,66,78,78,78,78,78,78,78,78,60][i]
  assert sum(b[j] for j in d)%2==1 and all(len(d.intersection(c))%2==0 for c in C)
  print('matrix',i,'columns',len(C),'inconsistent XOR rows',y)
def census():
 cnt=Counter();live=[]
 for a,b,E,aut in graphlist(10):
  for r,Q in assignments(a,b,E,aut):
   cnt[r,0]+=1
   for n in ff(Q):
    cnt[r,1]+=1;w=n.T@U
    if not psd(36*(U.T@U)-w.T@w):continue
    cnt[r,2]+=1
    if not gap(n):continue
    cnt[r,3]+=1
    _,bad=deficit(n)
    if not bad:cnt[r,4]+=1;live.append(n.tolist())
  print('support',a,b,E,'running',sorted(cnt.items()),flush=True)
 assert sorted(cnt.items())==[((4,0),2966),((4,1),1173),((4,2),59),((4,3),8),((4,4),4),((5,0),552),((5,1),120),((5,2),6),((6,0),200),((6,1),554),((6,2),156),((6,3),12),((6,4),8),((8,0),3),((8,1),121),((8,2),82),((8,3),3),((8,4),1)]
 assert sorted(live)==sorted(ARCHIVE)
if __name__=='__main__':
 verify()
 if '--quick' not in sys.argv:census()
 print('all 13 exact certificates passed; full census requires running without --quick')
