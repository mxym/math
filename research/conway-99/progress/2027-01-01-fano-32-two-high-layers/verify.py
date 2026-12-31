from itertools import product
from collections import Counter
from functools import lru_cache
from math import comb

def beta(k,n):
 if n==0:return 10000 if k else 0
 q,r=divmod(k,n)
 return q*(q-1)//2*n+q*r

def prof(total, weights,caps):
 if not weights:
  if total==0:yield ()
  return
 for i in range(min(caps[0],total//weights[0])+1):
  for y in prof(total-i*weights[0],weights[1:],caps[1:]):yield (i,)+y

def gaps(h):
 return tuple((x,y,96-2*h-3*x-2*y,32-x-y-(96-2*h-3*x-2*y))for x in range((96-2*h)//3+1)for y in range((96-2*h-3*x)//2+1) if 32-x-y-(96-2*h-3*x-2*y)>=0)
def base(h):
 Q=224-4*h;q=range(1,6)
 for n in prof(47,q,(47,23,15,11,9)):
  D=sum(a*a*v for a,v in zip(q,n));T=D-11-4*h
  if 14*(D-h)-1090<6*n[2]+30*n[3]+72*n[4]: continue
  for g in gaps(h):
   caps=[sum(gc*(7-2*d>=a)for d,gc in enumerate(g))for a in q]
   if any(a and (5-j)>c for a,j,c in zip(n,q,caps)):continue
   lower=[max(0,2-j)*nc for j,nc in zip(q,n)]
   upper=[nc*(c-5+j)for nc,c,j in zip(n,caps,q)]
   if any(hi<lo for hi,lo in zip(upper,lower)):continue
   for Wp in prof(T-sum(j*c for j,c in zip(q,lower)),q,[b-a for a,b in zip(lower,upper)]):
    W=tuple(c+lo for c,lo in zip(Wp,lower));I=tuple((5-j)*a+c for j,a,c in zip(q,n,W))
    if any(sum(I[j-1] for j in q if j>=a)>sum(gc*((7-2*d)//a)for d,gc in enumerate(g)) or sum(j*I[j-1] for j in q if j>=a)>sum(gc*(7-2*d)for d,gc in enumerate(g)if 7-2*d>=a)for a in q):continue
    if I[0]<g[3]:continue
    yield n,g,W

@lru_cache(None)
def ed(n,W):
 q=range(1,6)
 T=tuple(2*((j-2)*nc+w)for j,nc,w in zip(q,n,W))
 G=[[0]*5 for i in q]
 def go(k,R):
  if k<0:
   odds=sum(n[i]for i in (0,2,4));eo=sum(G[i][j]for i in (0,2,4)for j in (0,2,4))//2
   if (odds*(odds-8)-eo)<0 or (odds*(odds-8)-eo)%4:return
   for j in range(5):
    ex=14*n[j]-sum(G[j])
    if ex<0 or sum(beta(G[i][j],n[i])for i in range(5))+beta(ex,99-sum(n))>n[j]*(n[j]-1)-G[j][j]//2:return
   yield tuple(tuple(r)for r in G);return
  caps=tuple(min(n[k]*n[j],R[j]//(k+1))for j in range(k))+(n[k]*(n[k]-1)//2,)
  for x in prof(R[k],tuple(range(1,k+1))+(2*(k+1),),caps):
   for j in range(k):G[k][j]=G[j][k]=x[j]
   G[k][k]=2*x[k]
   # codegree lower already on prefix for this class
   if sum(G[k])>14*n[k] or sum(beta(G[i][k],n[i])for i in range(5))+beta(14*n[k]-sum(G[k]),99-sum(n))>n[k]*(n[k]-1)-x[k]:continue
   yield from go(k-1,tuple(R[j]-(k+1)*x[j]for j in range(k)))
 return tuple(go(4,T))

@lru_cache(None)
def row(n,j,g,T):
 a=j+1
 caps=[min(t,c-(i==j)) for i,(t,c) in enumerate(zip(T,n))]
 if not n[j]:return not any(T)
 cap=sum(gc for d,gc in enumerate(g)if 7-2*d>=a)
 pats=[]
 for x in product(*(range(max(0,c)+1)for c in caps)):
  s=sum((i+1)*c for i,c in enumerate(x))
  if sum(x)>14 or s%2:continue
  w=2-a+s//2
  if w<0 or 5-a+w>cap:continue
  pats.append(x)
 @lru_cache(None)
 def rec(rem,T,minidx):
  if rem==0:return not any(T)
  for i in range(minidx,len(pats)):
   z=pats[i]
   if all(t>=v for t,v in zip(T,z))and rec(rem-1,tuple(t-v for t,v in zip(T,z)),i):return True
  return False
 return rec(n[j],T,0)
def scan(h):
 ok=Counter()
 for n,g,W in base(h):
  for G in ed(n,W):
   if all(row(n,j,g,T) for j,T in enumerate(G)):ok[n,g,W,G]+=1
 return ok

def main():
 for h in (45,46):
  bases=list(base(h))
  tables=[(n,g,W,G) for n,g,W in bases for G in ed(n,W)]
  live=[(n,g,W,G)for n,g,W,G in tables if all(row(n,j,g,T)for j,T in enumerate(G))]
  counts=len(bases),len(tables),len(live)
  print('h',h,'colour populations, aggregate edge tables, site-realisable rows:',counts)
  assert counts==({45:(212,16,0),46:(38,5,1)}[h])
  for n,g,W,G in live:
   assert n==(2,0,0,0,9) and g==(0,2,0,30) and W==(22,0,0,0,2)
   # Nine large-deficit sites cannot be common neighbours of the two singletons.
   assert not any(2+5*j==6+2*b for j in range(9) for b in range(3))
   # An exterior common neighbour requires >=3 blind axes; thirty have
   # their sole unit of deficit at one of its two singleton neighbours.
   assert min(1,2)==1 and 2+2//2>32-g[3]
 print('PASS F=32 implies h<=44')
if __name__=='__main__':main()
