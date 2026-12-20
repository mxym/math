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
def run(k):
 c=Counter();tab=Counter();left=[];fit=None
 for t in range(10):
  for (a,b),(s,d) in itertools.product(itertools.combinations(range(10),2),repeat=2):
   c['fibre_tables']+=1;ll=generate(t,a,b,s,d,k);c['with_patch']+=bool(ll);good=0
   for A in ll:
    c['charts']+=1
    if A is None:continue
    c['simple']+=1
    if any((A[i]&A[j]).bit_count()>2-(A[i]>>j&1) for i,j in pairs):continue
    c['physical']+=1;good+=1;r=rank(A);tab[r]+=1
    if r<=38:left.append([t,a,b,s,d,r,A])
   c['with_physical']+=bool(good)
  print('step',k,t,dict(c),dict(tab),flush=True)
 print('DIRECT',k,json.dumps(c),json.dumps(tab),json.dumps(left),flush=True)
if __name__=='__main__':
 k=int(sys.argv[1]);assert k in (0,1);run(k)
