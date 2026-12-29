"""Integer columns, dimensions, and sparse exact-dual checks. No solver in replay."""
import collections,itertools as it,json
from functools import lru_cache
from pathlib import Path
@lru_cache(None)
def bits(x):return tuple(i for i in range(18)if x>>i&1)
def bts(a):return sum(1<<i for i in a)
def columns(ms):
 A=list(w<<9 for w in ms)+[sum((w>>i&1)<<j for j,w in enumerate(ms))for i in range(9)]
 E=tuple((i,j)for i in range(18)for j in range(i,18))
 rhs=(81,*(10 if i==j else 2-(A[i]>>j&1)-(A[i]&A[j]).bit_count() for i,j in E))
 eid={v:i+1 for i,v in enumerate(E)}
 def cap(i,j):return rhs[eid[min(i,j),max(i,j)]]
 P=[];r=[]
 for h in range(4):
  a=[[bts(b)for b in it.combinations(range(d,d+9),h)if all(cap(i,j)>0 for i,j in it.combinations(b,2))]for d in (0,9)]
  for p,m in it.product(*a):
   v=p|m
   if any((x&v).bit_count()+(v>>i&1)>2 for i,x in enumerate(A)):continue
   P.append(v);r.append(((0,1),*((eid[i,j],1)for i,j in it.combinations_with_replacement(bits(v),2))))
 K=[]
 for p0 in it.combinations(range(9),3):
  p=bts(p0)
  for m0 in it.combinations(range(9,18),3):
   m=bts(m0)
   if any((A[x]&m).bit_count()!=(1 if p>>x&1 else max(1,min(2,(A[x]&m).bit_count())))for x in range(9)):continue
   if any((A[x]&p).bit_count()!=(1 if m>>x&1 else max(1,min(2,(A[x]&p).bit_count())))for x in range(9,18)):continue
   K.append((p,m))
 return A,cap,P,r,rhs,K
def solo(b,ix):
 A,cap,P,base,rhs,K=b;p,m=K[ix];r=[]
 nr=len(rhs)
 for j,z in enumerate(P):
  pp=(z&p).bit_count();mm=(z&m).bit_count()
  for g in (-1,0,1):
   if not (pp==0 and 1<=mm<=2 if g==1 else mm==0 and 1<=pp<=2 if g==-1 else max(pp,mm)<=1):continue
   r.append((*base[j],*(([(nr,1)] if g>0 else [(nr+1,1)])if g else []),*((nr+2+i,g)for i in bits(z)if g)))
 Q=tuple((p>>i&1)-(m>>i&1)for i in range(18))
 return r,(*rhs,6,6,*(-4*Q[i]-sum(Q[x] for x in bits(A[i]))for i in range(18)))
def joint(b,allow,ab,fix):
 A,cap,P,base,rhs,K=b;L=[K[j]for j in allow];r=[[]for k in allow]+[list(v)for v in base]
 nr=len(rhs); bb=[];n=len(L)
 def allrow(row,val):
  k=nr+len(bb);bb.append(val)
  for i,c in row:
   if c:r[i].append((k,c))
 for i in range(n):allrow([(i,1)],1)
 for i,(p,m) in enumerate(L):
  for h,z in [(p,m),(m,p)]:
   for x,y in it.combinations(bits(h),2):
    if not cap(x,y):continue
    xy=(1<<x)|(1<<y)
    allrow([(i,cap(x,y))]+[(n+j,-1)for j,q in enumerate(P)if q&xy==xy and (q&h).bit_count()==2 and not(q&z)],0)
 for i,(p,m) in enumerate(L):
  for j,(q,v) in enumerate(L[:i]):
   samep=bits(p&q);samem=bits(m&v)
   a=len(samep)+sum(cap(x,y)for x,y in it.combinations(samem,2));d=len(samem)+sum(cap(x,y)for x,y in it.combinations(samep,2))
   if max(a,d)>5 or max(a,d)>=4 and a+d>ab:allrow([(i,1),(j,1)],1)
 for i,z in fix:allrow([(i,1 if z==0 else -1)],0 if z==0 else -1)
 return r,tuple(rhs)+tuple(bb),nr
def prices(y,cols):return [sum(y.get(k,0)*v for k,v in c)for c in cols]
def dual(rhs,cols,nr,proof,m):
 y=dict(proof);assert all(isinstance(k,int) and isinstance(v,int) and 0<=k<len(rhs)for k,v in proof) and len(y)==len(proof)
 assert all(v>=0 for k,v in proof if k>=nr)
 V=prices(y,cols)
 u=min(V[m:]);v=min(V[:m],default=0)
 return sum(rhs[k]*z for k,z in proof),u,v
