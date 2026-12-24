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
from math import isqrt
from itertools import product
from functools import cache
def sq(n):return isqrt(n)**2==n
@cache
def signf(n):
 t=0
 for p in (2,3,5,7,11,13):
  z=n;a=0
  while z%p==0:z//=p;a^=1
  if p==2:l=z%8
  else:l=pow(z,(p-1)//2,p)
  t=t*(p*2+10)+p*a+l
 return t
@cache
def costs(degs):
 ns=sum(degs);C0=[[F(0)for i in range(ns)]for j in range(ns)];off=0
 for k in degs:
  B=inv([[2*(i==j)-int(abs(i-j)==1)for i in range(k)]for j in range(k)])
  for i,j in product(range(k),repeat=2):C0[off+i][off+j]=B[i][j]
  off+=k
 masks=[]
 for mask in range(1<<ns):
  u=[F((mask>>i)&1)-F(1,5)for i in range(ns)];fee=sum(u[i]*u[j]*C0[i][j]for i,j in product(range(ns),repeat=2))
  for k in(0,1,2):masks.append((mask,k,F(229,100)-F(4*k,15)-fee))
 return masks
def offers(M,degs):
 ns=sum(degs);masks=costs(degs)
 D=lcm(*[f.denominator for _,_,f in masks],*[b.denominator for b in M.values()]);mw=[(m,k,int(w*D))for m,k,w in masks]
 ncol={};zeros=set()
 for pair,w in M.items():
  w=int(w*D)
  for m,k,f in mw:
   X=f-w
   if X<0:continue
   tag=(pair,m,k)
   if X==0:zeros.add(tag);continue
   sig=signf(X);arr=ncol.setdefault(sig,[])
   cl=next((v for u,v in arr if sq(u*X)),None)
   if cl is None:cl=set();arr.append((X,cl))
   cl.add(tag)
 groups=[set()] +[cl for arr in ncol.values()for v,cl in arr]
 good=[]
 for cl in groups:
  if not any(m==0 for _,m,k in cl|zeros):continue
  tab={}
  for p,m,k in cl|zeros:tab.setdefault(p,[]).append((m,k))
  if len(tab)<5:continue
  pairmask=sum(1<<(a*10+b)for a,b in tab)
  for h,hz in MP:
   if hz&pairmask!=hz:continue
   def dfs(j,s,co):
    if j==5:return s==((1<<ns)-1)
    return any(not m&s and co[k]>0 and dfs(j+1,s|m,tuple(u-int(i==k)for i,u in enumerate(co)))for m,k in tab[h[j]])
   if dfs(0,0,(2,2,1)):good.append(h)
 return set(good)
MP=[(h,sum(1<<(a*10+b)for a,b in h))for h in Ms]
C=Counter();ls=[]
for j,z in enumerate(V):
 M=board(z)
 for part in [(3,1),(2,2),(2,1,1),(1,1,1,1)]:
  g=offers(M,part);C[part,len(g)]+=1
  if g:ls.append((j,part,len(g)))
 if j%100==0:print('p',j,ls[-5:],flush=True);signf.cache_clear()
print('ALL',C,ls,flush=True)

assert not ls and all(C[p,0]==667 for p in ((3,1),(2,2),(2,1,1),(1,1,1,1)))
print('PASS: the M=16 endpoint fails for every two-component board.')

