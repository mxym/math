from itertools import combinations
from collections import Counter
import time,zlib,base64,json
target=10;start=time.time()
def canon(cols,j):
 # color refinement on the two named sides; branch only on (partial) row side.
 n=len(cols);rws=[[l for l,v in enumerate(cols)if v>>i&1]for i in range(j)];cws=[[i for i in range(j)if v>>i&1]for v in cols]
 def rec(p):
  while True:
   cp=[tuple(sorted(p[i]for i in c))for c in cws];tc={v:i for i,v in enumerate(sorted(set(cp)))};cp=[tc[v]for v in cp]
   q=[(p[i],tuple(sorted(cp[l]for l in v)))for i,v in enumerate(rws)];tr={v:i for i,v in enumerate(sorted(set(q)))};q=[tr[v]for v in q]
   if len(set(q))==len(set(p)):p=q;break
   p=q
  cells={}
  for i,c in enumerate(p):cells.setdefault(c,[]).append(i)
  if len(cells)==j:
   return tuple(sorted(sum(1<<p[i]for i in vs)for vs in cws))
  _,c=min((len(v),c)for c,v in cells.items()if len(v)>1)
  return min(rec([2*t+int(i==v)for i,t in enumerate(p)])for v in cells[c])
 return rec([0]*j)
layer={(0,)*10}
for j in range(target):
 new=set();raw=0
 for cv in layer:
  z=list(cv);uniq=set();zz=[i for i,c in enumerate(z)if c.bit_count()<3]
  for inds in combinations(zz,3):
   vals=tuple(z[i]for i in inds)
   if vals in uniq:continue
   uniq.add(vals)
   if j and not any(vals):continue
   if vals[0]&vals[1]&vals[2]:continue
   q=list(z)
   for i in inds:q[i]|=1<<j
   if min(t.bit_count()for t in q)<3-(target-j-1):continue
   full=[t for t in q if t.bit_count()==3]
   if len(set(full))<len(full):continue
   raw+=1;new.add(canon(q,j+1))
 layer=new;print('gen',j+1,len(layer),'raw',raw,'time',round(time.time()-start,1),flush=True)

V=sorted(layer)
from fractions import Fraction as F
from math import isqrt
from collections import Counter
from itertools import combinations
from math import gcd,lcm
from functools import cache
@cache
def mt(S):
 if not S:return [()]
 a,*t=S;t=tuple(t);return [((a,b),)+s for b in t for s in mt(tuple(z for z in t if z!=b))]
Ms=mt(tuple(range(10)));assert len(V)==667 and len(Ms)==945
def denot(n):
 for p in (2,3,5):
  while n%p==0:n//=p
 return n
def inv(a):
 n=len(a);A=[[F(v)for v in row]+[F(i==j)for j in range(n)]for i,row in enumerate(a)]
 for i in range(n):
  k=next(k for k in range(i,n)if A[k][i]);A[i],A[k]=A[k],A[i];d=A[i][i];A[i]=[v/d for v in A[i]]
  for k in range(n):
   if k!=i:
    d=A[k][i];A[k]=[u-d*v for u,v in zip(A[k],A[i])]
 return [r[n:]for r in A]

def board(cols):
 B=[[((c>>i)&1)for c in cols]for i in range(10)]
 BB=[[sum(B[k][i]*B[k][j]for k in range(10))for j in range(10)]for i in range(10)]
 c=inv([[9*(i==j)-BB[i][j]+F(1,10)for j in range(10)]for i in range(10)])
 Y=[[3*(t-F(1,10))+F(1,120)for t in row]for row in c]
 M={(a,b):Y[a][a]+2*Y[a][b]+Y[b][b]+F(227,660)for a,b in combinations(range(10),2)if BB[a][b]<2}
 return M
ALL=Counter();weak=Counter();ept=Counter()
for j,cols in enumerate(V):
 M=board(cols)
 w={p for p,z in M.items()if denot(z.denominator)==1}
 weak[sum(all(p in w for p in h)for h in Ms)]+=1
 # Compare the full finite denominator bound directly, not only prime support.
 good={p for p,v in M.items()if (1500*(F(261,100)-v)).denominator==1}
 ALL[sum(all(p in good for p in h)for h in Ms)]+=1
 # M=17 endpoint. Unknown exclusive X-incidence counts k have multiset 0,0,1,1,2.
 vals={};cl={};zeros=set()
 for p,z in M.items():
  for k in (0,1,2):
   v=F(189,100)-F(4*k,15)-z
   if v<0:continue
   if v==0:zeros.add((p,k));continue
   u=v.numerator*v.denominator
   a=next((t for t in cl if isqrt(t*u)**2==t*u),u)
   cl.setdefault(a,set()).add((p,k))
 # If all the residuals vanish, use the independent all-zero group as well.
 found=0
 for group in [set()]+list(cl.values()):
  ed=group|zeros;P={p for p,k in ed}
  if len(P)<5 or len({i for p in P for i in p})<10:continue
  for h in Ms:
   if not all(p in P for p in h):continue
   vals=[[k for k in (0,1,2)if(p,k)in ed]for p in h]
   if any(sorted(t)==[0,0,1,1,2]for t in __import__('itertools').product(*vals)):found+=1
 ept[found]+=1
print('Weak prime-only check',weak,'all exact full-span checks',ALL,'rank-one endpoint',ept)
assert weak=={0:666,8:1} and ALL=={0:667}and ept=={0:667}
print('PASS: all 667 named-shore boards exclude saturation and the M=17 endpoint.')

