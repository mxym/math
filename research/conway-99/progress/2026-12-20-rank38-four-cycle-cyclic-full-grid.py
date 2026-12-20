"""Independent physical-first check: no Fourier/GF(7^4), no earlier profile/cap list.
Requires NumPy; all branch decisions are integer arithmetic, no real eigenvalues.
"""
import itertools,json,sys,numpy as np,time
from collections import Counter
I=range(4);V=range(48);pairs=list(itertools.combinations(V,2))
def edge(G,a,b):
 assert not G[a]>>b&1;G[a]|=1<<b;G[b]|=1<<a
def bits(x):
 while x:
  h=(x&-x).bit_length()-1;yield h;x^=1<<h
def generate(t,a,b,c,d,k):
 s=[[8+i*10+h for h in range(10)] for i in I];m=[sum(1<<h for h in g) for g in s];G=[0]*48
 for i in I:
  edge(G,i,(i+1)%4);edge(G,i,4+i);edge(G,4+i,(i+1)%4)
  for h in range(10):
   edge(G,i,s[i][h]);edge(G,s[i][h],s[(i+1)%4][(h+(t if i==3 else 0))%10])
  for h in range(5):edge(G,s[i][h],s[i][h+5])
 for i in range(k):edge(G,4+i,6+i)
 for i,P in [(0,(a,b)),(1,(c,d))]:
  for l in P:
   for h in range(10):edge(G,s[i][h],s[i+2][(h+l)%10])
 # Literal intersection of adjacency rows, not congruence formulas. A normalization
 # via the given cyclic action may move the X0 vertex of ONE selected broken K2,2 to 0.
 def repairs(p,fix):
  if p==0: left=1;right=(2,3) # h0 joins X2/3, h2 joins X0/1
  else:left=3;right=(1,2) # h1 joins X0/3, h3 joins X1/2
  out=[]
  for v0 in (s[0][:1] if fix else s[0]):
   for u in bits(G[v0]&m[right[0]]):
    for v in bits(G[v0]&m[right[1]]):
     for w in bits(G[u]&G[v]&m[left]):
      f=(4+p if p==1 else 6+p);h=4+p if p==0 else 6+p
      cuts=[(v0,u),(v0,v),(w,u),(w,v)];add=[(f,v0),(f,w),(h,u),(h,v)]
      out.append((cuts,add))
  return out
 menus=[repairs(p,p==1) for p in range(k,2)]
 out=[]
 for option in itertools.product(*menus):
  A=G.copy();ok=True
  for cut,add in option:
   for u,v in cut:
    if not A[u]>>v&1:ok=False;break
    A[u]^=1<<v;A[v]^=1<<u
   if not ok:break
   for u,v in add:edge(A,u,v)
  out.append(A if ok else None)
 return out
def rank(a):
 A=np.array([[(v>>i)&1 for i in range(48)] for v in a],dtype=np.int16);K=(3*np.eye(48,dtype=np.int16)-A+4)%7;r=0
 for j in V:
  z=np.flatnonzero(K[r:,j]);
  if not len(z):continue
  b=r+z[0];K[[b,r]]=K[[r,b]];iv=pow(int(K[r,j]),-1,7)
  K[r+1:,j:]=(K[r+1:,j:]-K[r+1:,j,None]*iv*K[r,j:])%7;r+=1
 return r

def inv7(M,p):
 A=np.concatenate([M%p,np.eye(len(M),dtype=np.int64)],axis=1);n=len(A);J=[]
 for j in range(n):
  r=len(J);v=np.flatnonzero(A[r:,j]%p)
  if not len(v): continue
  h=r+int(v[0]);A[[r,h]]=A[[h,r]];A[r]=A[r]*pow(int(A[r,j])%p,-1,p)%p;u=A[:,j].copy();u[r]=0;A=(A-u[:,None]*A[r])%p;J.append(j)
 return J,A[:,n:]
def disc(M):
 A=M.copy()%7;v=1
 for j in range(len(A)):
  h=j+int(np.flatnonzero(A[j:,j])[0])
  if h!=j:A[[j,h]]=A[[h,j]];v=-v
  u=int(A[j,j]);v=v*u%7;A[j]=A[j]*pow(u,-1,7)%7;A[j+1:]=(A[j+1:]-A[j+1:,j,None]*A[j])%7
 return v%7

def audit():
 c=Counter();ct=Counter();disc7=Counter()
 for t in range(10):
  for (a,b),(d,e) in itertools.product(itertools.combinations(range(10),2),repeat=2):
   G,=generate(t,a,b,d,e,2);c['tables']+=1
   if any((G[i]&G[j]).bit_count()>2-(G[i]>>j&1) for i,j in pairs):continue
   c['physical']+=1;r=rank(G);ct[r]+=1
   if r<=38:
    D=np.array([[int(v>>i)&1 for i in range(48)] for v in G],dtype=np.int64);Q=3*np.eye(48,dtype=np.int64)-D+4;J,_=inv7(Q,7);assert len(J)==r;z=disc(Q[np.ix_(J,J)]);disc7[r,z]+=1
  print('step',t,dict(c),dict(ct),dict(disc7),flush=True)
 assert not any(r<38 or z in [1,2,4] for r,z in disc7)
 print('FINAL',dict(c),dict(ct),dict(disc7))
audit()