from itertools import permutations,product
from collections import defaultdict,Counter
from functools import lru_cache
from fractions import Fraction
from math import lcm
P=[{8,9,2},{8,9,6},{10,11,3},{10,11,7}]
N=[{4,5,7},{0,1,3},{4,5,6},{0,1,2}]
def mask(s):return sum(1<<x for x in s)
def ids(s):
 while s:
  z=s&-s;yield z.bit_length()-1;s-=z
def board(c):
 B=[mask(x)for x in [(0,1,4,5),(8,9,10,11),(0,1),(4,5),(8,9),(10,11)]]
 for x,y,z in [(0,2,3),(4,6,7),(8,2,6),(10,3,7)]:
  for i in range(2):B.append(mask([x+i,y,z]))
 for j,(x,y,z)in enumerate([(0,8,2),(0,10,3),(4,8,6),(4,10,7)]):
  for i in range(2):B.append(mask([x+i,y+(i^(c>>j&1)),z]))
 return B
def vals(b):return tuple(int((b&mask(n)).bit_count()==2)-int((b&mask(p)).bit_count()==2)for p,n in zip(P,N))
def tabs():
 z=defaultdict(list)
 for i in range(12):z[tuple(int(i in p)-int(i in n)for p,n in zip(P,N))].append(i)
 for perm in permutations(range(4)):
  for signs in product((-1,1),repeat=4):
   send={a: tuple(signs[i]*a[perm[i]]for i in range(4))for a in z}
   if not all(a1 in z and len(z[a1])==len(z[a])for a,a1 in send.items()):continue
   for maps in product(*(permutations(z[a1])for a1 in send.values())):
    m={x:y for X,Y in zip(z.values(),maps)for x,y in zip(X,Y)}
    yield tuple(m[i]for i in range(12))
@lru_cache(None)
def bm(c,d):
 L,M=board(c),board(d);ix={a:i for i,a in enumerate(M)}
 alph=[]
 for m in set(tabs()):
  T=[mask(m[j]for j in ids(b))for b in L]
  if all(a in ix for a in T):alph.append(tuple(ix[a]for a in T))
 return sorted(set(alph))
def transfer(c,A,d,J):
 for m in bm(c,d):
  if all(mask(m[k]for k in ids(A[j]))==J[m[j]]for j in range(22)):return True
 return False
def read(lgs):
 for l in lgs:
  a=l.split()
  if a[0]=='board':c=int(a[1])
  if a[0]=='sol':yield c,tuple(map(int,a[1:]))
def ginv(A):
 n=len(A);a=[[Fraction(x)for x in r]+[Fraction(int(i==j))for j in range(n)]for i,r in enumerate(A)]
 for i in range(n):
  z=a[i][i];assert z>0
  a[i]=[x/z for x in a[i]]
  for j in range(n):
   if j!=i:
    t=a[j][i]
    if t:a[j]=[v-t*w for v,w in zip(a[j],a[i])]
 b=[r[n:]for r in a];D=lcm(*(x.denominator for r in b for x in r))
 return D,[[int(x*D)for x in r]for r in b]
def rank7(A):
 a=[[v%7 for v in r]for r in A];n=len(a);i=0
 for j in range(n):
  k=next((k for k in range(i,n)if a[k][j]),None)
  if k is None:continue
  a[k],a[i]=a[i],a[k];p=pow(a[i][j],-1,7);row=a[i]
  for k in range(i+1,n):
   if a[k][j]:
    t=a[k][j]*p%7;a[k]=[(v-t*w)%7 for v,w in zip(a[k],row)]
  i+=1
 return i
def cycle(c,A):
 B=board(c);f=[vals(b)for b in B];bC=[mask(i for i,b in enumerate(B)if b>>h&1)for h in range(12)]
 M=22;bb=[r<<12 for r in bC]+[r+(s<<12)for r,s in zip(B,A)]
 K=[[27*int(i==j)+1-9*(r>>j&1)for j in range(34)]for i,r in enumerate(bb)]
 cc=[49]*12+[-14]*22;G=[r+[v]for r,v in zip(K,cc)]+[cc+[1078]]
 den,U=ginv(G)
 rest=[i for i,b in enumerate(B)if b.bit_count()<4]
 def halves(I):
  bank=defaultdict(list)
  for w in range(1<<len(I)):
   ix=[I[j]for j in ids(w)]
   t=tuple(sum(f[j][k]for j in ix)for k in range(4));bank[t].append(mask(ix))
  return bank
 X,Y=halves(rest[:10]),halves(rest[10:])
 R=[];n0=n1=0
 for t,ss in X.items():
  for u,v in product(ss,Y[tuple(-x for x in t)]):
   s=u|v;n0+=1
   if any((r&s).bit_count()>2 for r in bC)or any((r&s).bit_count()>2-(s>>i&1)for i,r in enumerate(A)):continue
   n1+=1;x=[1]*12+[1-9*(s>>i&1)for i in range(22)]+[49]
   if sum(h*sum(a*b for a,b in zip(r,x))for h,r in zip(x,U))<=28*den:R.append(s)
 R=sorted(R);assert R[0]==0;N0=[4-r.bit_count()for r in B]
 rem=[[2-(A[i]>>j&1)-(B[i]&B[j]).bit_count()-(A[i]&A[j]).bit_count()for j in range(22)]for i in range(22)]
 seen=set();rks=[]
 def go(t,need,k):
  t=tuple(sorted(t))
  if t in seen:return
  seen.add(t)
  if max(need)==0:
   rr=list(t)+[0]*(10-len(t));V=[[1-9*(s>>i&1)for i in range(22)]for s in rr];T=[[1]*12+v for v in V]
   Q=[r+[v[i]for v in T]for i,r in enumerate(K)]+[v+[1+27*(i==j)for j in range(10)]for i,v in enumerate(T)]
   r=rank7(Q);rks.append(r);assert r>38
   return
  if len(t)==10:return
  poss=[s for s in R if s and all(need[i]for i in ids(s))and all(k[i][j]>0 for i in ids(s)for j in ids(s)if i<j)and all((s&a).bit_count()<=2 for a in t)]
  cand=min(([s for s in poss if s>>i&1]for i,v in enumerate(need)if v),key=len)
  for s in cand:
   m=[row[:]for row in k];a=list(need)
   for i in ids(s):
    a[i]-=1
    for j in ids(s):
     if i<j:m[i][j]-=1
   go([*t,s],a,m)
 go([],N0,rem)
 print('44-site',c,n0,n1,len(R),len(seen),rks,flush=True)
 return tuple(rks)
def allverify(logs):
 rep=[];mult=[]
 for c,A in read(logs):
  k=next((j for j,(d,B)in enumerate(rep)if transfer(c,A,d,B)),None)
  if k is None:rep.append((c,A));mult.append(1)
  else:mult[k]+=1
 print('34-site orbits',mult,flush=True)
 for c,A in rep:cycle(c,A)
 return mult
if __name__=='__main__':allverify(open('t4all.log'))

