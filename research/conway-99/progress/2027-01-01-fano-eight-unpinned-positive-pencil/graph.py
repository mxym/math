"""Build the adjacency relaxation on all named physical sites of the eight cores."""
from itertools import combinations as cb
class CNF:
 def __init__(self):
  self.n=1;self.c=[[1]];self.dd={}
 def new(self):self.n+=1;return self.n
 def clause(self,vs):self.c.append(list(vs))
 def both(self,a,b):
  if a==1 or a==b:return b
  if b==1:return a
  if a==-1 or b==-1 or a==-b:return -1
  s=tuple(sorted((a,b)))
  if s not in self.dd:
   n=self.new();self.dd[s]=n
   self.c.extend(([-n,a],[-n,b],[n,-a,-b]))
  return self.dd[s]
 def either(self,vs):
  if 1 in vs:return 1
  vs=sorted(set(v for v in vs if v!=-1))
  if not vs:return -1
  if len(vs)==1:return vs[0]
  n=self.new();self.c.append([-n]+vs)
  self.c.extend(([-v,n] for v in vs));return n
 def atmost(self,vs,k):
  vs=list(vs);k-=vs.count(1);vs=[v for v in vs if abs(v)!=1]
  if k<0:self.c.append([]);return
  if k>=len(vs):return
  if k<=1 and len(vs)<=17 or len(vs)<=7:
   for row in cb(vs,k+1):self.c.append([-u for u in row])
   return
  # unary prefixes, using only implications needed for upper bound
  prev=[]
  for v in vs:
   if len(prev)==k:self.c.append([-v] if not k else [-prev[-1],-v])
   new=[self.new() for i in range(min(k,len(prev)+1))]
   if new:self.c.append([-v,new[0]])
   for i,u in enumerate(prev):
    self.c.append([-u,new[i]])
    if i+1<len(new):self.c.append([-u,-v,new[i+1]])
   prev=new
 def card(self,vs,lo,hi):
  v=list(vs);self.atmost(v,hi);self.atmost([-t for t in v],len(v)-lo)
def make(nm,level=2,fix8=False,odd12=True):
 n=len(nm);e={};C=CNF();k=len(nm[0]);O=[x for x,row in enumerate(nm)if sum(v!=0 for v in row)%2]
 for x,y in cb(range(n),2):
  if (fix8 and x in O and y in O) or any(a==b!=0 for a,b in zip(nm[x],nm[y])):t=-1
  elif sum(a*b!=0 for a,b in zip(nm[x],nm[y]))>=2:t=1
  else:t=C.new()
  e[x,y]=e[y,x]=t
 for x in range(n):e[x,x]=-1
 blind={}
 for i in range(k):
  P=[y for y in range(n) if nm[y][i]>0];N=[y for y in range(n)if nm[y][i]<0]
  for x in range(n):
   if x in P+N:C.card([e[x,y]for y in P+N],4,4);continue
   U=[e[x,y]for y in P];V=[e[x,y]for y in N];C.atmost(U,1);C.atmost(V,1)
   a,b=C.either(U),C.either(V);C.c.extend(([-a,b],[-b,a]));blind[i,x]=-a
  if level>=1:
   for S,T in ((P,N),(N,P)):
    for x,y in cb(S,2):C.card([C.both(e[x,z],e[y,z])for z in T],2,2)
  for j in range(k):
   if j==i:continue
   for s in(-1,1):C.card([blind[i,x]for x in range(n)if nm[x][j]==s and not nm[x][i]],1,1)
  if level>=2:
   K=[x for x in range(n)if not nm[x][i]]
   C.atmost([blind[i,x]for x in K],15)
   for x,y in cb(K,2):C.clause([-blind[i,x],-blind[i,y],-e[x,y]])
 if level>=2:
  for i,j in cb(range(k),2):
   C.atmost([C.both(blind[i,x],blind[j,x])for x in range(n)if not nm[x][i] and not nm[x][j]],2)
 if fix8:
  assert len(O)==8
  for x in range(n):
   if x in O:continue
   vs=[e[x,r]for r in O];C.atmost(vs,2)
   for i,v in enumerate(vs):C.clause([-v]+vs[:i]+vs[i+1:])
 elif odd12 and len(O)<=22:
  # All parities already follow from the signed star balance on all labelled Fanos.
  globalcost=[e[x,y] for x,y in cb(O,2)]
  for x in range(n):
   ds=[e[x,r] for r in O]; parity=-1
   for a in ds:
    v=C.new();C.c.extend(([-a,-parity,-v],[a,parity,-v],[-a,parity,v],[a,-parity,v]));parity=v
   C.clause([-parity])
   for t in range(4,min(14,len(O))+1,2):
    kx=C.new(); # ds>=t forces kx
    old=len(C.c);C.atmost(ds,t-1);C.c[old:]=[c+[kx] for c in C.c[old:]]
    globalcost.extend([kx]*(4*(t//2-1)))
  C.atmost(globalcost,len(O)*(len(O)-8))
 for x in range(n):C.atmost([e[x,y]for y in range(n)],14)
 for x,y in cb(range(n),2):
  vs=[e[x,y]]
  for z in range(n):
   a,b=e[x,z],e[y,z]
   if level>=3 or a==1 or b==1 or (fix8 and x in O and y in O):vs.append(C.both(a,b))
  C.atmost(vs,2)
 return C
