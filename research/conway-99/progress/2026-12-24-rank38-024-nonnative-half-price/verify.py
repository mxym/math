from itertools import product,combinations
from collections import Counter
def dot(a,b):return sum(x*y for x,y in zip(a,b))%7
def sgn2(x):return 1 if x==2 else -1
def walk(alpha):
 out=[]
 av=range(alpha)
 V=[v for v in product(range(7),repeat=5) if next((x for x in v if x),7)<=3 and dot(v,v)==1 and all(v[i]in (0,2,5)for i in av)and any(v[i]for i in av)]
 n=len(V);ms=[sum(1<<i for i in av if v[i])for v in V]
 NN=[];PL=[];MI=[];O=[]
 for i,v in enumerate(V):
  nbs=pl=mi=o=0
  for j,w in enumerate(V):
   if i==j:continue
   u=dot(v,w)
   if not u:o|=1<<j
   elif u not in (2,5)or any(v[k] and w[k]and sgn2(v[k])*sgn2(w[k])*sgn2(u)>0 for k in av):continue
   elif u==2:pl|=1<<j
   else:mi|=1<<j
   nbs|=1<<j
  NN.append(nbs);PL.append(pl);MI.append(mi);O.append(o)
 D=Counter();best=[]
 def dfs(K,C):
  nonlocal best
  D[len(K)]+=1
  if alpha+len(K)>=7:out.append(tuple(tuple(int(j==i)for i in range(5))for j in range(alpha))+tuple(V[j]for j in K))
  if len(K)>len(best):best=K
  while C:
   z=C&-C;i=z.bit_length()-1;C^=z
   W=C&NN[i];bad=False
   for j in K:
    if PL[i]>>j&1:W&=~((PL[i]&PL[j])|(MI[i]&MI[j]))
    if MI[i]>>j&1:W&=~((PL[i]&MI[j])|(MI[i]&PL[j]))
   # independent subset uses at least its size many removed basis axes
   Osel=[j for j in K if O[i]>>j&1]
   for l in range(1,min(alpha+1,len(Osel))+1):
    for T in combinations(Osel,l):
     if all(O[j]>>k&1 for j,k in combinations(T,2)):
      union=ms[i]
      for j in T:union|=ms[j]
      if union.bit_count()<l+1:bad=True;break
    if bad:break
   if not bad:dfs(K+[i],W)
 dfs([],2**n-1)
 assert (n,alpha+len(best))=={5:(20,9),4:(20,8),3:(62,7),2:(182,8)}[alpha]
 print("base",alpha,n,alpha+len(best),sorted(D.items()),flush=True);return out

# Distinct projective lifts only; a coincident line is a native-box duplicate dealt with first.
Z=[v for v in product(range(7),repeat=5) if next((x for x in v if x),7)<=3 and dot(v,v)==1]
assert len(Z)==1225
idx={v:i for i,v in enumerate(Z)};zlen=len(Z)
SG=[(0,1,2,3,-3,-2,-1)[i] for i in range(7)]
X=[bytes(SG[dot(j,k)]+3 for k in Z)for j in Z]
# x dot y: byte 3 is zero, 5/1 are the signed real ±3, 4/2 are tangent.
def masks(c,T):return sum(1<<i for i,x in enumerate(c)if x in T)
NN=[masks(x,(1,3,5))for x in X];TA=[masks(x,(2,4))&~(1<<i)for i,x in enumerate(X)]
pos=[masks(x,(5,))for x in X];neg=[masks(x,(1,))for x in X]
def nxt(js,y,C): # filter candidates C for positive nonzero triangle with y and any prior point j
 for j in js:
  if X[j][y]==5:C&=~((pos[j]&pos[y])|(neg[j]&neg[y]))
  if X[j][y]==1:C&=~((pos[j]&neg[y])|(neg[j]&pos[y]))
 return C
def cand(B):
 # For one matching partner exactly one tangent base neighbor, and all other products allowed.
 Q=(1<<zlen)-1
 for i,j in enumerate(B):Q=nxt(B[:i],j,Q)
 for k,v in enumerate(B):
  C=Q&TA[v]
  for j in B:
   if j!=v:C &= NN[j]
  yield C
def maxmates(B,cols):
 # no two candidates tangent: restrict to different partner colors as the other endpoint is in a matching.
 im=[0]*zlen;P=0
 for col in cols:
  Q=col;P|=Q
  while Q:
   z=Q&-Q;Q^=z;u=z.bit_length()-1;im[u]=col
 def dfs(P,J):
  mx=0
  while P:
   z=P&-P;P^=z;u=z.bit_length()-1
   mx=max(mx,1+dfs(nxt(B+J,u,P & ~im[u] & NN[u]),J+[u]))
  return mx
 return dfs(P,[])
hist=Counter();raw=Counter()
for a in (5,4,3,2):
 for base in walk(a):
  B=list(map(idx.__getitem__,base));cols=list(cand(B));N=sum(bool(x)for x in cols);raw[len(B),N]+=1
  m=maxmates(B,cols) if N>4 else N
  hist[len(B),m]+=1
print('unswapped candidate colors:',sorted(raw.items()))
print('joint compatibility upper counts:',sorted(hist.items()))

from fractions import Fraction as F
from math import ceil
assert hist==Counter({(7,0):130,(7,2):1344,(7,3):9408,(7,4):12096,(8,0):2079,(9,0):15})
for (k,m),cnt in hist.items():assert 2*k+m<=18
W=F(182255500,2160231);p0=F(2239139,2160231);p1=F(162274,2160231)-W*16*99/(2*17200*140)
C=F(843941271446,71287623);e=F(11867800,213862869)
assert p1==F(204659,4320462)
assert ceil((C+281*e)/p0)==11437
assert ceil((C+281*e)/p1)==250248
assert ceil(C/(p1-e/24))==262743
print('PASS: E6 <= 9 G024/2 + T0 + T1/2; no native boxes => at least 262743 nonnative boxes.')
