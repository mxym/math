from itertools import combinations_with_replacement as cc,combinations
from math import comb
from collections import defaultdict
from functools import lru_cache
def c2(x):return x*(x-1)//2
def conv(n,e):
 if n==0:return 0 if e==0 else 10**5
 if e<0:return 10**5
 q,r=divmod(e,n)
 return (n-r)*c2(q)+r*c2(q+1)
@lru_cache(None)
def poss(n,p):
 ans=set()
 for row in cc(range(5),10):
  if sum(row)!=4*n or any(x>n or 4-x>10-n for x in row):continue
  if any(not n-4<=x+y<=n+2 for x,y in combinations(row,2)):continue
  if sum(c2(x)for x in row)>2*c2(n)or sum(c2(4-x)for x in row)>2*c2(10-n):continue
  if sum(x*(4-x)for x in row)>2*n*(10-n):continue
  for rr in set(combinations(row,p)):
   rest=list(row)
   for x in rr:rest.remove(x)
   a=sum(c2(x)for x in rr)
   # both fields' ten positives comprise P common rows plus two disjoint private sets.
   if a+2*conv(10-p,4*n-sum(rr))>2*c2(n):continue
   # track maximum budget of unused zero positive rows
   ans.add((rr,rest.count(0)))
 return ans
@lru_cache(None)
def threeprice(m,E,b):
 if m==0 or not b:return 0 if E<=4*m else -9999
 seq=[r for r in cc(range(min(4,m)+1),m) if sum(r)==E and sum(c2(x)for x in r)<=2*c2(m) and all(x+y<=m+2 for x,y in combinations(r,2))]
 ans=-9999
 for r in seq:
  for u in seq:
   if any(sum(r[-i:])>sum(min(i,v)for v in u)for i in range(1,m+1)):continue
   val=0
   for l in range(1,min(3,m-1)+1):
    H=[x for x in r if x>=l]; K=[x for x in u if x>=l]
    # at least max(0,h+k-E) D-F edges inside H*K; each costs one capacity
    ee=max(0,sum(H)+sum(K)-E)
    # moreover an edge ending in a vertex of degree exactly l wipes two, not one, when w_p >=l.
    HH=[x for x in H if x>l];KK=[x for x in K if x>l]
    highhigh=min(len(HH)*len(KK),sum(HH),sum(KK))
    val+=max(0,min(b,sum(H),sum(K),2*len(H)*len(K)-ee-max(0,ee-highhigh)))
   ans=max(ans,val)
 return ans
best=defaultdict(int);wits={}
for n in range(2,11):
 for p in range(1,11):
  m=max(n,p);o=(0 if m>=7 else 1 if m>=5 else 3 if m==4 else 10-m)
  for r,zr in poss(n,p):
   for c,zc in poss(p,n):
    if sum(c)!=sum(r):continue
    # Gale-Ryser
    if any(sum(r[-i:])>sum(min(i,a) for a in c)for i in range(1,p+1)):continue
    a=r.count(4);b=r.count(3);d=r.count(2)
    v=a*(n-4)+b*max(0,min(3,9-n))+d*(n<=7)
    for ang in range(max(-6,p+n-min(zr,o)-min(zc,o)),min(p+n,13)+1):
     if ang in (8,11):continue # raw 024,018 are necessarily unit and absent
     if ang>=9 and ang!=p+n:continue # cost<=22 forbids doubles (unit)
     for free in (False,True):
      if free and (sum(c2(x)for x in r)>c2(n) or sum(c2(x)for x in c)>c2(p) or any(x+y>n+1 for x,y in combinations(r,2)) or any(x+y>p+1 for x,y in combinations(c,2))):continue
      if ang==12 and min(min(r,default=4),min(c,default=4))<2:continue
      if ang==13 and (min(r,default=4)<3 or min(c,default=4)<3):continue
      vv=v
      if ang in (9,10,12,13):
       if sum((4-v)*(3-v) for v in r)>(26-2*ang)*(10-n) or sum((4-v)*(3-v) for v in c)>(26-2*ang)*(10-p):continue
       v3=threeprice(10-n,4*p-sum(r),b)
       if v3<0:continue
       vv=a*(n-4)+d*(n<=7)+v3
      key=(free,ang)
      if vv>best[key]:best[key]=vv;wits[key]=(n,p,r,c,zr,zc)
for free,expected in [(False,[3,3,3,4,4,6,9,10,10,12,12,12,12,0,10,12,0,15,14]),(True,[3,3,3,3,3,4,5,6,6,6,6,7,9,0,8,10,0,12,0])]:
 found=[best[free,i]for i in range(-5,14)]
 assert found==expected,(free,found)
 print("no_aligned_square",free,"product -5..13",found)
assert (150696+14)//15==10047
print("distinct precursor pairs >= 10047; 12*T + 3*H12_square + 2*H13_square >= 150696")

