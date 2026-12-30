#!/usr/bin/env python3
from collections import Counter
from itertools import combinations
# Every 016 has this signed C8-deck core, up to relabeling. Rows are one shore.
R=(53,77,83,106,154,166,169,212); n=16; ALL=(1<<16)-1
A=tuple(v<<8 for v in R)+tuple(sum(((v>>j)&1)<<i for i,v in enumerate(R)) for j in range(8))
old=(43,86,89,101,149,172,178,202);piso=(0,3,7,6,2,5,1,4);qiso=(5,6,0,2,4,7,1,3)
assert all((old[q]>>p&1)==(R[piso[p]]>>qiso[q]&1)for p in range(8)for q in range(8))
def ids(m):
    while m:b=m&-m;yield b.bit_length()-1;m^=b
assert all(a.bit_count()==4 for a in A)
assert all(A[i]>>j&1==A[j]>>i&1 for i in range(16) for j in range(16))
nb=[0]*(ALL+1); ind=bytearray(ALL+1);ind[0]=1
for m in range(1,ALL+1):
    b=m&-m;i=b.bit_length()-1;r=m^b;nb[m]=nb[r]|A[i];ind[m]=int(ind[r] and not (A[i]&r))
def mass(m):return (m&255).bit_count()-(m>>8).bit_count()
from itertools import permutations
from functools import cache
import json,sys



def order(source,mask):
    v=next(iter(ids(mask)));h=[v]
    while len(h)<8:
        nxt=[j for j in ids(mask) if j not in h and (A[j]&A[h[-1]]).bit_count()==1]
        if not nxt:break
        h.append(min(nxt))
    assert len(h)==8
    return h
def autos():
    src=order(None,255);srcm=255
    for dstm in (255,65280):
        dst=order(None,dstm)
        for i in range(8):
            for u in (1,-1):
                p={v:dst[(i+u*k)%8] for k,v in enumerate(src)}
                b={sum(1<<p[v]for v in ids(A[k])):k for k in ids(ALL^srcm)}
                if set(b)!=set(A[k] for k in ids(ALL^dstm)):continue
                p.update({b[A[k]]:k for k in ids(ALL^dstm)})
                assert all({p[j]for j in ids(A[k])}==set(ids(A[p[k]])) for k in range(16))
                yield tuple(p[k]for k in range(16))
pe=list(autos());print('autos',len(pe),flush=True)
@cache
def masks(z):
    return tuple(sum(1<<p[i]for i in ids(z))for p in pe)
def can(x,y,w):
    return min((min(x1,y1),max(x1,y1),w1)for x1,y1,w1 in zip(masks(x),masks(y),masks(w)))

from itertools import product
from collections import Counter
edges=[(p,q)for p in range(8)for q in ids(A[p])]
orbs={}
for p,q in edges:
 key=min(tuple(sorted((pm[p],pm[q])))for pm in pe)
 orbs[key]=orbs.get(key,0)+1
print('edges',orbs,flush=True)
import itertools
sub=list(itertools.combinations(range(16),2))
nn=[2-((A[i]>>j)&1)-(A[i]&A[j]).bit_count()for i,j in sub]
subm=[(1<<i)|(1<<j)for i,j in sub]
res=[m for m in range(65536)if mass(m)==0 and all((m&A[i]).bit_count()<=1 for i in ids(m)) and all(nn[t]>0 for t,sm in enumerate(subm)if m&sm==sm)]
assert len(res)==113
def build():
 U=[sum(1<<i for i in z)for z in combinations(range(8),2)if(A[z[0]]&A[z[1]]).bit_count()==1]
 V=[sum(1<<i for i in z)for z in combinations(range(8,16),2)if(A[z[0]]&A[z[1]]).bit_count()==1]
 keys=[];dd=[];rid={m:i for i,m in enumerate(res)}
 for z in permutations(V):
  T=[a|b for a,b in zip(U,z)]
  if not all(m in rid for m in T):continue
  kk=Counter(T)
  for x in range(8):
   for y in range(8,16):
    h=1<<x|1<<y;kk[h]=2-((A[x]>>y)&1)-sum((m&h)==h for m in T)
  if min(kk.values())<0:continue
  kk[0]=11;assert sum(kk.values())==83
  keys.append(T);dd.append([kk[m]for m in res])
 assert len(keys)==1820,(len(keys),len(dd))
 return keys,dd

def field(x,sign):return sum(1<<i for i,t in enumerate(x)if t==sign)
def makeS():
 S=[];pp=[]
 for p,t in combinations(range(8),2):
  N=A[p]&A[t]
  if N.bit_count()!=2:continue
  sm=(1<<p)|(1<<t)|N
  bl=ALL^((sm|nb[sm])&ALL)
  for a in ids(bl&255):
   for b in ids(bl>>8):
    if not A[a]>>(b+8)&1:continue
    F=[((1 if j<8 else -1)*((sm>>j&1)-int(j in (a,b+8))))for j in range(16)]
    pp.append((p,t,*ids(N),a,b+8,tuple(F)))
  S.append(sm)
 assert len(pp)==48
 return pp
P=makeS()

K,D=build()
autos0=[p for p in pe if p[0]<8] # full shore preserving; f ± gives shore swapping allowed too, but 8 enough.
def conj(m,p):return sum(1<<p[i]for i in ids(m))
reps=[i for i,k in enumerate(K) if tuple(sorted(k))==min(tuple(sorted(conj(m,p)for m in k))for p in autos0)]
def ok(x,y):
 g=x[-1];h=y[-1]
 if x[:4]==y[:4]:return False
 for s in (1,-1):
  z=[i for i in range(16)if g[i]and g[i]==s*h[i]];w=[i for i in range(16)if g[i]and g[i]==-s*h[i]]
  cz=Counter(g[i]for i in z);cw=Counter(g[i]for i in w)
  if max(cw.values(),default=0)>1:continue
  if max(cz.values(),default=0)<=1 and len(z)<=2 and len(w)<=2:return True
  if len(z)<=2 and not w:return True
  if len(z)>4 or max(cz.values(),default=0)>2:continue
  if any(bool(A[i]>>j&1)!=(g[i]!=g[j])for i,j in combinations(z,2))or any(A[i]>>j&1 for i,j in product(z,w)):continue
  return True
 return False
ne=[sum(1<<j for j,y in enumerate(P)if i!=j and ok(x,y))for i,x in enumerate(P)]
with open(sys.argv[1],'w')as out:
 def put(*x):print(*x,file=out)
 put(*A);put(len(P))
 for i,o in enumerate(P):put(*o[-1],ne[i])
 put(len(reps))
 for k in reps:put(k,*[int(mask)for j,mask in enumerate(res)for t in range(int(D[k][j]))])
assert len(reps)==243;print("PASS 1820 labelled / 243 shore-preserving host orbits; 48 adjacent reversals",flush=True)

