from itertools import combinations
from itertools import product
from collections import Counter
g=(1,1,1);F=list(product(range(7),repeat=3))
def dot(x,y):return sum(a*b*c for a,b,c in zip(x,y,g))%7
O=[x for x in F if next((i for i in x if i),0)==1 and not dot(x,x)]
V=[i for i,x in enumerate(F)if all(dot(x,y)for y in O)];assert len(O)==8
def diff(x,y):return tuple((a-b)%7 for a,b in zip(x,y))
Z={F[i]for i in V};G=[sum(1<<j for j,x in enumerate(F)if diff(x,y)in Z)for y in F];print("deg",len(V),flush=True)
def rank(t):
 a=[list(F[i])for i in t];d=0
 for j in range(3):
  i=next((i for i in range(d,len(a))if a[i][j]%7),None)
  if i is None:continue
  a[i],a[d]=a[d],a[i];u=pow(a[d][j],-1,7);a[d]=[(z*u)%7 for z in a[d]]
  for i in range(d+1,len(a)):
   f=a[i][j];a[i]=[(x-y*f)%7 for x,y in zip(a[i],a[d])]
  d+=1
 return d

def econfig(S,P,r):
 if not r:yield tuple(S);return
 while P.bit_count()>=r:
  b=P&-P;P^=b;i=b.bit_length()-1
  yield from econfig(S+[i],P&G[i],r-1)
rep=V[0];sets=list(econfig([0,rep],G[0]&G[rep],5))
def scalar(x,y):return (x[0]*y[0]+x[1]*y[2]+x[2]*y[1]+3*sum(x[i]*y[i]for i in (3,4,5)))%7
def ray(x):return min(tuple(x),tuple((-u)%7 for u in x))
def orb(x0):return sorted(set(ray(x)for x in x0))
def classify(x):return ('t' if x*x%7==1 else 'z' if x*x%7==2 else 'g')
X=(1,0,0,0,0,0)
U=orb(x for x in product(range(7),repeat=6)if scalar(x,x)==1)

def det(a,b,c):return (1-a*a-b*b-c*c+2*a*b*c)%7
def good(a):return a in(0,2,5)
def zero(a):return a in(3,4)
def tan(a):return a in (1,6)
def compatible(a,b,c):return not any(good(z)for z in(a,b,c))or det(a,b,c)!=0
def bitmask(it):return sum(1<<i for i,v in enumerate(it)if v)
def metrics(A):
 G=[[scalar(y,z)for z in A]for y in A]
 return G

from itertools import permutations
seen=set();repBs=[]
for k,C in enumerate(sets):
 for beta in range(1,7):
  V0=[tuple(d*pow(beta,-1,7)%7 for d in F[i]) for i in C];G0=[[dot(diff(i,j),diff(i,j)) for i in V0]for j in V0]
  key=min(tuple(G0[p[i]][p[j]]for i,j in combinations(range(7),2)) for p in permutations(range(7)))
  if key not in seen:seen.add(key);repBs.append((k,beta))
assert repBs==[(0,1),(1,1),(1,2),(1,3)]
print('90 candidate seeds reduce to four isometry types',repBs,flush=True)

import numpy as np

Gm=np.diag([1,0,0,3,3,3]).astype(np.int16);Gm[1,2]=Gm[2,1]=1
VP=np.array([w for i in range(6)for t in product(range(7),repeat=5-i) for w in [(0,)*i+(1,)+t]],dtype=np.int16);OV=VP[np.sum((VP@Gm)*VP,axis=1)%7==0]
ids={tuple(x):i for i,x in enumerate(OV)};OG=OV@Gm;ip=(OG@OV.T)%7;head=[]
for i in range(len(OV)):
 seen=set()
 for j in np.flatnonzero(ip[i]==0):
  if j<=i or j in seen:continue
  zz=[i,j]
  for k in range(1,7):
   u=(OV[i]+k*OV[j])%7;v=pow(int(next(z for z in u if z)),-1,7);zz.append(ids[tuple(u*v%7)])
  seen.update(zz)
  if min(zz)==i:head.append([i,j])
head=np.array(head);assert head.shape==(17200,2);print('has lines',head.shape,flush=True)

# A fixed subset of genuine even-height generator constraints suffices if inconsistent.
import random
head=head[sorted(random.Random(99).sample(range(17200),1200))]
def packed(uu):
 A=np.array(uu,dtype=np.int16);o=A@OG.T%7==0
 bs=np.packbits(o[:,head[:,0]]&o[:,head[:,1]],axis=1,bitorder='little')
 return [int.from_bytes(x.tobytes(),'little') for x in bs]
def absent(P,rows,v):
 piv={}
 while P:
  b=P&-P;P^=b;r=rows[b.bit_length()-1]
  while r:
   k=r.bit_length()
   if k not in piv:piv[k]=r;break
   r^=piv[k]
 while v:
  k=v.bit_length()
  if k not in piv:return True
  v^=piv[k]
 return False

for ci,C in enumerate(sets):
 E=[(0,1,0,0,0,0)]+[(0,-3*dot(F[i],F[i])*4%7,1,*F[i])for i in C]
 O=[z for z in U if good(scalar(z,X)) and all(scalar(z,e)for e in E[1:])]
 for beta in range(1,7):
  if (ci,beta) not in repBs:continue
  y=tuple((a+beta*b)%7 for a,b in zip(X,E[0]))
  O1=[z for z in O if not zero(scalar(y,z))];e0=bitmask(not scalar(z,E[0])for z in O1);n=len(O1);ms=(1<<n)-1
  Y=[tuple((a+k*b)%7 for a,b in zip(X,e)) for e in E[1:] for k in range(1,7)]
  G=metrics(Y);xi=[scalar(y,i)for i in Y];xs=[scalar(y,z)for z in O1];sig=[[scalar(Y[i],z)for z in O1]for i in range(42)]
  ya=[bitmask(compatible(xi[i],xs[k],sig[i][k]) for k in range(n))for i in range(42)]
  zb=[bitmask(zero(w)for w in q)for q in sig];tt=[bitmask(tan(w)for w in q)for q in sig];yt=bitmask(tan(w)for w in xs)
  # i/j with a spent zero must be d0: prove no high thru either.
  edge={(i,j):bitmask(compatible(G[i][j],a,b)for a,b in zip(sig[i],sig[j])) for i,j in combinations(range(42),2)}
  bx,by,*cycols=packed([X,y,*Y]);outcols=packed(O1)
  count=Counter()
  def rec(A,P,M,T):
   if (P&e0).bit_count()<8 or (P&~e0).bit_count()<14 or (P&yt).bit_count()+T<7:return
   count['d',len(A)]+=1
   if len(A)==7:
    if any(1+int(tan(xi[i]))+sum(tan(G[i][j])for j in A if j!=i)+(P&tt[i]).bit_count()<8 for i in A):return
    count['preGF2']+=1;target=bx^by
    for i in A:target^=cycols[i]
    if absent(P,outcols,target):return
    count['end']+=1;return
   for j in range(6*len(A),6*len(A)+6):
    if zero(xi[j]):continue
    I=[i for i in A if zero(G[i][j])]
    if len(I)>1 or any(i in M for i in I):continue
    if any(not compatible(G[i][j],xi[i],xi[j])for i in A):continue
    m=(M|set([*I,j])) if I else M
    p=P&ya[j]
    if I:p&=~(zb[I[0]]|zb[j])
    V=A+[j]
    for i,k in combinations(V,2):
     if i in m or k in m:p&=edge[i,k]
    if any(not compatible(G[i][k],G[i][l],G[k][l])for i,k,l in combinations(V,3)if i in m or k in m or l in m):continue
    rec(V,p,m,T+int(tan(xi[j])))
  rec([],ms,set(),0)
  j=repBs.index((ci,beta));assert n==[786,712,690,716][j]
  assert count['preGF2']==[0,74,52,149][j] and count['end']==0
  print('PASS',ci,beta,n,[count['d',i]for i in range(8)],count['preGF2'],count['end'],flush=True)
