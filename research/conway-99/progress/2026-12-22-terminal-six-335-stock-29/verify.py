"""Exact Conway fixed-H 335 stock-29 certificate, stdlib Python 3.10+."""
from itertools import product
from functools import lru_cache
from collections import Counter

def dot(x,y):return sum(a*b for a,b in zip(x,y))%7
def rank3(A):
 m=[list(v)for v in A];r=0
 for j in range(6):
  u=next((i for i in range(r,len(m))if m[i][j]),None)
  if u is None:continue
  m[r],m[u]=m[u],m[r];a=pow(m[r][j],-1,7);m[r]=[t*a%7 for t in m[r]]
  for i in range(r+1,len(m)):
   c=m[i][j];m[i]=[(a-c*b)%7 for a,b in zip(m[i],m[r])]
  r+=1
 return r

prof=[(u,t,v)for u,t,v in product(range(29),repeat=3)if 6*u+7*t+8*v<=24 and (2*u+4*t+v-28)%5==0]
assert set(prof)=={(0,0,3),(0,2,0),(1,0,1),(2,1,0),(4,0,0)}
remaining={p for p in prof if p!=(4,0,0)and 4*p[0]+3*p[1]+2*p[2]==6}
assert remaining=={(0,0,3),(0,2,0),(1,0,1)}

X=[v for v in product(range(7),repeat=6)if sum(t*t for t in v)%7==1 and next(t for t in v if t)<=3]
assert len(X)==8428
x=(1,0,0,0,0,0);pos=[w for w in X if w[0]==1];y=next(w for w in pos if w!=x);star={}
for z in pos:
 if z in (x,y):continue
 q=dot(y,z)
 if q not in (1,6,2,5):continue
 r=rank3([x,y,z]);tag=(q,r)
 if r==2:
  c=next(h for h in range(2,7)if all((w-a-h*(b-a))%7==0 for w,a,b in zip(z,x,y)));tag+=(c,)
 star.setdefault(tag,z)
assert set(star)=={(u,3)for u in(1,6,2,5)}|{(1,2,h)for h in range(2,7)}
for tag,z in sorted(star.items()):
 P=[v for v in X if all(dot(v,w)in(2,5)for w in (x,y,z))];n0=26 if tag[0]in(1,6)else 24
 adj=[sum(1<<j for j,w in enumerate(P)if dot(v,w)in(2,5))for v in P]
 counts=Counter()
 @lru_cache(None)
 def possible(live,h):
  counts[h]+=1;need=n0-4*h
  if live.bit_count()<need:return False
  if h==4:return True
  residual=live;found=0
  while residual and found+residual.bit_count()>=need:
   bit=residual&-residual; residual^=bit
   if possible(live&adj[bit.bit_length()-1],h+1):
    found+=1
    if found>=need:return True
  return False
 assert not possible((1<<len(P))-1,0)
 print('orbit',tag,'pool',len(P),'necessary occupancy',n0,'excluded',dict(sorted(counts.items())),flush=True)
print('All nine ordered B-stars excluded; no physical rank-38 terminal stock 29.')
