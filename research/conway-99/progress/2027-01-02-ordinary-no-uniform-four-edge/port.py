# Local 12-tip reciprocal incidence / physical co-edge deficit relaxation.
from itertools import product
from functools import lru_cache
from math import comb
from collections import Counter
def port():
 rows={}
 for t in range(1,21):
  for y in range(t+1):
   if y>12:continue
   def gen(j,cap,slots,p):
    if j==0:
     if cap==0:yield (0,*p)
     return
    for z in range(min(slots,cap//j,1 if j==5 else 12)+1):
     yield from gen(j-1,cap-j*z,slots-z,(z,)+p)
   for c in gen(5,3*t-y,12-y,()):
    s=sum(c);de=sum(j*(4-j)*c[j] for j in range(1,6));w=sum(comb(j,2)*c[j] for j in range(1,6))
    if s<2 or 3*t-2*y>comb(s,2) or w>comb(t,2):continue
    if s+y>12 or 3*t>comb(s+y,2)-max(0,s+y-6):continue
    if 3*t-2*y>comb(s,2)-max(0,s-6):continue
    if c[5]:
     # At the far mate of the second S tip, all h=2 flags meet.
     # If that mate is reused it must be a full square; a single use can be full or private.
     good=False
     for r in range(6):
      o=t-5
      if o<0 or o>(7,7,6,4,3,2)[r]:continue
      for x in range(min(4,o)+1):
       for J in ([0,1] if x==1 else [int(x>=2)]):
        if y!=r+(1-J)*x or s!=11-r+J or (J and not c[x]):continue
        H=3*o-x
        if not 0<=H<=(19,19,15,11,8,5)[r]:continue
        # H restricted wing-clique count, excluding S and the far mate.
        if H!=sum((j-1)*c[j] for j in range(1,5))-(x-1)*J:continue
        good=True
     if not good or any(c[j] for j in range(1,5) if j>t-4):continue
    # For a degree-j square, its j occupants cannot share any of its other squares:
    # hence minimal additional incidences j+(j-y)_+, all on distinct squares.
    J=max(j for j in range(1,6) if c[j])
    if J+max(0,J-y)>s-1:continue
    L=sorted((j for j in range(1,6)for _ in range(c[j])),reverse=True)
    up=[min(j,t-y,max(0,s-1-j))for j in L]
    if any(sum(L[:i])+max(0,3*(t-y)-sum(up[i:]))>i*(i-1)-2*max(0,i-6)+sum(min(i,j+d) for j,d in zip(L[i:],up[i:])) for i in range(1,s+1)):continue
    if sum(c[j]*min(j,t-y,max(0,s-1-j))for j in range(1,6))<3*(t-y):continue
    # Cone among private roles: same two full-square labels must not be reused.
    # For a tip of group j its own j partners have total number j+central distinct other full labels.
    # private occurrences at a group are thus at least 2j-(s-1).
    if sum(c[j]*max(0,2*j-(s-1))for j in range(1,6))>2*y:continue
    # assign each ray's actual occupants at central/peripheral degree; loads from distinct squares listed at that one occupant cannot exceed t-1
    f=[]
    for mu in (2,3):
     f.append([tuple(h.count(j)for j in range(1,6)) for h in __import__('itertools').combinations_with_replacement(range(1,6),mu) if all(h.count(j)<=c[j] for j in h) and sum(h)-mu<=t-1])
    if y and not f[0] or t-y and not f[1]:continue
    # Finite one-vertex relaxation of the polygonal incidence. For each j, cap its incidence over t rows
    if any(j*c[j]>y*max((h[j-1]for h in f[0]),default=0)+(t-y)*max((h[j-1]for h in f[1]),default=0) for j in range(1,6)):continue
    if not de:
     assert c[4]==s and (t,y,s) in ((13,3,9),(14,2,10),(15,1,11),(16,0,12));continue
    key=(t,y)
    if de<rows.get(key,(1000,))[0]:rows[key]=(de,c)
 return rows
def bank():
 rows=port()
 print('min delta per t',[(t,min((z[0]for(t0,y),z in rows.items()if t0==t),default=111))for t in range(1,21)])
 INF=99999;kmax=(0,0,0,0,1,0,3,6,8,11,15,19,23,23,23)
 dp={(0,0):0};d={}
 for k in range(1,15):
  current={}
  for (T,Y),w in dp.items():
   for (t,y),(de,c) in rows.items():
    a,b=T+t,Y+y
    if a<=92 and b<=46 and w+de<current.get((a,b),INF):current[(a,b)]=w+de
  dp=current
  for m in range(1,kmax[k]+1):
   if (4*m,2*m)in dp:d[k,m]=(dp[4*m,2*m]+1)//2
 for m in range(1,24):
  z=[(k,d[k,m])for k in range(4,15) if (k,m) in d];print(m,z,flush=True)
 return d


