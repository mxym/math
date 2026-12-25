from cores import components
from itertools import permutations,product
from collections import Counter
from functools import lru_cache
p=[s for s in permutations(range(4))if all(s[i]^1==s[i^1]for i in range(4))]
C=components()[0]
def core(A):
 return tuple(tuple((A[4*i+j]>>(4*(3-i)))&15 for j in range(4))for i in (0,1))
def key(A):
 return core(A),tuple(sorted(x&65535 for x in A[16:22])),tuple(sorted(x&65535 for x in A[22:28]))
def mapspec(core):
 a,b=core
 for f in range(4):
  keep=[]
  for i,rows in enumerate((a,b)):
   d,e=i^f,(3-i)^f
   opts=[]
   for pi,pj in product(p,repeat=2):
    rows2=[0]*4
    for u,v in product(range(4),repeat=2):
     if rows[u]>>v&1:
      if d<2:rows2[pi[u]]|=1<<pj[v]
      else:rows2[pj[v]]|=1<<pi[u]
    if tuple(rows2)in C:opts.append((d,pi,e,pj,tuple(rows2)))
   keep.append(opts)
  for r,s in product(*keep):
   mp=[0]*16;new=[None,None]
   for i,(x,pi,y,pj,rr) in enumerate((r,s)):
    for u in range(4):mp[4*i+u]=4*x+pi[u];mp[4*(3-i)+u]=4*y+pj[u]
    new[min(x,y)]=rr
   yield tuple(new),tuple(mp),bool(f&2)
@lru_cache(None)
def mapR(mp,x):
 return sum(1<<mp[i]for i in range(16)if x>>i&1)
def reps(data):
    data={key(a):a for a in data}
    output=[]
    while data:
        (c,x,y),A=data.popitem()
        seen=set()
        for cp,mp,sp in mapspec(c):
            pos=tuple(sorted(mapR(mp,i)for i in x)); neg=tuple(sorted(mapR(mp,i)for i in y))
            seen.add((cp,neg,pos)if sp else(cp,pos,neg))
        for k in seen: data.pop(k,None)
        output.append(A)
    return output
