from itertools import product,permutations
from pathlib import Path
import subprocess,tempfile,hashlib
def dot(x,y):return sum(a*b for a,b in zip(x,y))%7
def neg(x):return tuple(-a%7 for a in x)
V=product(range(7),repeat=6);F=[x for x in V if dot(x,x)==2 and next(a for a in x if a) in (1,2,3)];assert len(F)==8428
def rref(A):
 A=[list(x) for x in A];r=0
 for j in range(len(A[0])):
  i=next((i for i in range(r,len(A))if A[i][j]),None)
  if i is None:continue
  A[r],A[i]=A[i],A[r];v=A[r]=[t*pow(A[r][j],-1,7)%7 for t in A[r]]
  for i,p in enumerate(A):
   if i!=r and p[j]:A[i]=[(a-p[j]*b)%7 for a,b in zip(p,v)]
  r+=1
 return tuple(tuple(v)for v in A[:r])
def key(A):
 n=len(A);B=[[dot(x,y)for y in A]for x in A];K=rref(zip(*A));dep=len(K)!=n;res=[]
 for p in permutations(range(n)):
  s=[1]+[1 if B[p[0]][j]<4 else -1 for j in p[1:]]
  gram=tuple((s[i]*s[j]*B[p[i]][p[j]])%7 for i in range(n) for j in range(i+1,n))
  rel=rref([tuple((z[i]*v[j])%7 for j,i in enumerate(p))for z in K for v in [s]])if dep else ()
  res.append((gram,rel))
 return min(res)
U=[(F[0],)]
for n,count in [(1,2),(2,10),(3,66)]:
 seen={}
 for A in U:
  span={tuple(sum(a*b for a,b in zip(x,col))%7 for col in zip(*A))for x in product(range(7),repeat=n)}
  sig=set()
  for w in F:
   if w in A or neg(w)in A:continue
   dots=tuple(dot(x,w)for x in A)
   if any(not 2<=t<=5 for t in dots):continue
   if dots[0]>3:w=neg(w);dots=neg(dots)
   h=dots,(w if w in span else ())
   if h in sig:continue
   sig.add(h);V=A+(w,);c=key(V)
   if c not in seen:seen[c]=V
 U=list(seen.values());assert len(U)==count;print('orbit length',n+1,count,flush=True)
p=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory()as t:
 e=Path(t)/'check';subprocess.run(['c++','-O3','-std=c++17',str(p/'sixcount.cpp'),'-o',str(e)],check=True)
 raw=''.join(' '.join(str(z)for v in a for z in v)+'\n'for a in U)
 out=subprocess.run([str(e)],input=raw,text=True,capture_output=True,check=True).stdout
 T=[tuple(map(int,q.split()))for q in out.splitlines()];assert len(T)==66 and all(len(x)==22 for x in T)
 mx=[max(q[i]for q in T)for i in range(3,22)];assert mx[:3]==[686,686,686]
 assert sum(r[6]for r in T)==28741171 and sum(r[7]for r in T)==16590482
 assert mx[5:]==[686,686,539,539,490,490,490,490,490,490,441,441,392,392]
print('PASS 66 quadruples; 28741171 extension pairs, 16590482 finite-compatible. Cardinalities for 6,8,10,17,25: 686,539,490,441,392.')
