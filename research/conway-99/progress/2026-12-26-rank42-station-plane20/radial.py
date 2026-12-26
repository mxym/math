from itertools import combinations,product
from collections import Counter
import json
lines=[(1,i)for i in range(7)]+[(0,1)]
cells=list(product(range(7),repeat=2));u=19
n17=[[0,2,3,5,5,2],[0,2,4,4,4,3],[0,3,4,2,4,4],[0,4,4,4,3,2],[1,1,3,5,4,3],[1,2,3,3,4,4],[1,3,3,4,5,1],[1,3,4,3,4,2],[1,5,5,2,2,2],[2,2,3,5,2,3],[2,2,4,3,3,3]]
n16=[(1,4,3,3,4,1),(2,3,3,3,3,2)]
def forms(v,c):return (v[0]*c[0]+v[1]*c[1])%7
def opts(t,h,k):
 mom=(t[0]**2+t[1]**2)%7;out=set()
 for n in h:
  for s in range(1,7):
   b=[k]+[0]*6
   for i,x in enumerate(n,1):b[i*s%7]=x
   if sum(i*i*x for i,x in enumerate(b))%7==mom:out.add(tuple(b))
 return sorted(out)
ww={(j,k):opts(t,n16 if k==3 else n17,k)for j,t in enumerate(lines)for k in [2,3]}

from functools import cache
def radial(t,r):
 T=[p for p in cells if sum(x*x for x in p)%7==t and p<tuple(-x%7 for x in p)]
 p=next(p for p in cells if sum(x*x for x in p)%7==r)
 return tuple(sum(min(forms(q,p),(-forms(q,p))%7)==j for q in T)for j in range(4))
rs=[1,2,3,4,5,6];cost=[8,16,10,18,12,6]
deck={(t,r):radial(t,r)for r in rs for t in [1,6]}
@cache
def weight(u,t,w):
 if w==16 or w==17:
  v=next(p for p in cells if sum(i*i for i in p)%7==t);l=opts(v,n16 if w==16 else n17,0)
  return sorted({(u-w,z[1]+z[6],z[2]+z[5],z[3]+z[4])for z in l})
 return [(u-w,x,y,w-x-y)for x in range(w+1)for y in range(w+1-x)if (x+4*y+2*(w-x-y))%7==t]
def two(u,t,nums):
 H=tuple(sum(n*deck[t,r][j]for r,n in zip(rs,nums))for j in range(4))
 if H[0]>4*(u-16):return False
 @cache
 def go(k,cap,mn):
  if k==0:return not any(cap)
  if cap[0]>k*(u-mn):return False
  for w in range(mn,u+1):
   for h in weight(u,t,w):
    if all(x<=y for x,y in zip(h,cap)):
     cc=tuple(y-x for x,y in zip(h,cap))
     if go(k-1,cc,w):return True
  return False
 return go(4,H,16)
PR=[p for p in cells if p<tuple(-x%7 for x in p)]
def partitions(n,cap,pc=4):
 if pc==0:
  if not n:yield ()
 else:
  for k in range(min(n,cap)+1):yield from ((k,)+v for v in partitions(n-k,cap,pc-1))
def uns(u,rad):
 C=[[p for p in PR if sum(x*x for x in p)%7==k]for k in rs];S=[(c,list(partitions(n,u-16)))for c,n in zip(C,rad)if n]
 opts0={}
 for t in lines:
  mom=sum(x*x for x in t)%7
  for w in [16,17]:
   h=opts(t,n16 if w==16 else n17,u-w)
   opts0[t,w]={(u-w,z[1]+z[6],z[2]+z[5],z[3]+z[4])for z in h}
 for a in product(*[ls for c,ls in S]):
  f=[(p,m)for (c,ls),ms in zip(S,a)for p,m in zip(c,ms)if m]
  if sum(p[0]**2*m for p,m in f)%7!=1 or sum(p[1]**2*m for p,m in f)%7!=1 or sum(p[0]*p[1]*m for p,m in f)%7:continue
  for t in lines:
   H=[0]*4
   for p,m in f:
    v=forms(t,p);H[min(v,(-v)%7)]+=m
   w=u-H[0]
   if w<16 or w in [16,17]and tuple(H)not in opts0[t,w]:break
  else:yield f
def sweep(maxcost):
 @cache
 def vec(i,u,c):
  if i==len(rs):return [()]if u==0 and c==0 else []
  return [(k,)+q for k in range(min(u,c//cost[i])+1)for q in vec(i+1,u-k,c-k*cost[i])]
 for C in range(128,maxcost+1,14):
  out=[]
  for u in range(20,C//6+1):
   for n in vec(0,u,C):
    if sum(k*r for k,r in zip(n,rs))%7!=2:continue
    if two(u,1,n) and two(u,6,n):out.append((u,n))
  print('radial',C,len(out),flush=True)
  hosts=[]
  for u,n in out:
   aa=list(uns(u,n))
   if aa:hosts.append((u,n,len(aa)));print('host',u,n,len(aa),flush=True)
  assert (C,len(out),sum(cnt for u,n,cnt in hosts))in [(128,0,0),(142,7,0)]
  print('PASS minimum-cost level',C,':',len(out),'radial profiles, zero unsigned F7-plane lifts')

sweep(142)
