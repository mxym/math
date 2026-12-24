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
  if alpha+len(K)>=5:out.append(tuple(tuple(int(j==i)for i in range(5))for j in range(alpha))+tuple(V[j]for j in K))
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
def norm(v):return v if next(i for i in v if i)<=3 else tuple(-i%7 for i in v)
def getgens(a):
 out=[]
 for i in range(5):out.append([idx[norm(tuple((-x)%7 if j==i else x for j,x in enumerate(v)))]for v in Z])
 for i in range(4):
  if i+1!=a:out.append([idx[norm(tuple(v[i+1] if j==i else v[i] if j==i+1 else x for j,x in enumerate(v)))]for v in Z])
 for v in [(1,2),(1,1,1)]:
  if len(v)>5-a:continue
  g=(0,)*a+v+(0,)*(5-a-len(v));q=2*pow(dot(g,g),-1,7)%7
  out.append([idx[norm(tuple((x-q*dot(w,g)*g[j])%7 for j,x in enumerate(w)))]for w in Z])
 return out

def orbitB(a):
 B={tuple(sorted(idx[v]for v in L))for L in walk(a)}
 gens=getgens(a);out=[]
 while B:
  v=B.pop();todo=[v];size=1
  for x in todo:
   for g in gens:
    y=tuple(sorted(g[v]for v in x))
    if y in B:B.remove(y);todo.append(y);size+=1
  out.append((v,size))
 return sorted(out)

def cand2(B):
 import itertools as it
 Q=(1<<zlen)-1
 for i,j in enumerate(B):Q=nxt(B[:i],j,Q)
 out={}
 for l in (1,2):
  for key in it.combinations(range(len(B)),l):
   C=Q
   for k,b in enumerate(B):C&=TA[b]if k in key else NN[b]
   while C:
    z=C&-C;C^=z;x=z.bit_length()-1;out[x]=key
 return out

def extra(B,view=False):
 dic=cand2(B);return(len(B),len(dic),sum(len(k)==1 for k in dic.values()))

ALL=[g|t for g,t in zip(NN,TA)]
def indep(R):
 n=len(R);left=(1<<n)-1;v=0
 while left:
  seed=left&-left;cur=seed;seen=0;s=0;degs=0
  while cur:
   z=cur&-cur;cur^=z;j=z.bit_length()-1
   seen|=z;s+=1;degs+=R[j].bit_count();cur|=R[j]&~seen
  left &= ~seen
  v+=s//2 if degs==2*s else (s+1)//2
 return v
def exact(B,deg2_only=True):
 k=len(B);d0=cand2(B);P=sum(1<<x for x in d0)
 # P does not include existing projectively equal points.
 assert not any((P>>x)&1 for x in B)
 old=[0]*k;vis=0;best=3*k;arg=[]
 def go(L,R,P,score):
  nonlocal vis,best,arg
  vis+=1
  if score>best:best=score;arg=L
  while P:
   z=P&-P;P^=z;u=z.bit_length()-1
   neigh=d0[u]+tuple(k+i for i,x in enumerate(L) if (TA[u]>>x)&1)
   if len(neigh)>2 or any(R[j].bit_count()>=2 for j in neigh):continue
   new=R.copy()
   for j in neigh:new[j]|=1<<len(R)
   new.append(sum(1<<j for j in neigh))
   if indep(new)>k:continue
   W=nxt(list(B)+L,u,P&ALL[u])
   go(L+[u],new,W,score+3-len(neigh))
 go([],old,P,3*k);return best,vis,arg
def orth1():
 # Max independent base size is <=5 when it has no orthogonal pair.
 # At size 5 it has signed Gram 3I-2J, rank four, nullspace 1, hence spans
 # a nondegenerate four-space and every realization is Witt equivalent.
 def search(K,C):
  if len(K)==5:return K
  while C:
   z=C&-C;C^=z;i=z.bit_length()-1
   W=nxt(K,i,C&(neg[i]|pos[i]))
   y=search(K+[i],W)
   if y:return y
 start=idx[(1,0,0,0,0)]
 return search([start],pos[start]|neg[start])
all_nodes=0;all_orbs=0; maxima=[]
for a in (5,4,3,2,1):
 reps=orbitB(a)if a>1 else [(tuple(orth1()),1)]
 h=Counter();tot=0
 for i,(B,m)in enumerate(reps):
  s,n,arg=exact(B);h[len(B),s]+=1;tot+=n
  assert s<=27
  maxima.append(s)
 print('EXACT',a,h,tot,flush=True);all_nodes+=tot;all_orbs+=len(reps)

from fractions import Fraction as F
from math import ceil
assert len(maxima)==all_orbs==93 and all_nodes==158585 and max(maxima)==27
W=F(182255500,2160231);p1=F(162274,2160231)-F(2,3)*W*16*99/(17200*140)
e=F(11867800,213862869);C=F(843941271446,71287623)
assert p1==F(82348,2160231)and ceil(C/(p1-e/24))==330614
print('PASS: 93 base orbits, 158585 augmented states; one-third nonnative price; 330614 lower bound.')
