from itertools import combinations,product
from collections import Counter
from pathlib import Path
from hashlib import sha256
import sys
assert __debug__
V=list(product(range(3),repeat=5))
I={v:i for i,v in enumerate(V)}
def n(x):
 t=next(k for k in x if k)
 return tuple(k*t%3 for k in x)
def add(x,y,s=1):return tuple((i+s*j)%3 for i,j in zip(x,y))
def mat(v,k):return tuple(x*k%3 for x in v)
def dot(x,y):return sum(a*b for a,b in zip(x,y))%3
P=[x for x in product(range(3),repeat=6)if any(x)and x==n(x)]
S=set('123 124 245 345 135 146 156 236 256 346'.split())
H=[p for p in P if (''.join(str(i+1)for i,x in enumerate(p)if x)in S or all(p) and p.count(1)%2==0)]
assert len(H)==56
def frame(H,p):
 j=p.index(1)
 drop=lambda x:x[:j]+x[j+1:]
 return (sorted(I[n(drop(x))]for x in H if not dot(p,x)),sorted(I[drop(mat(x,dot(x,p)))]for x in H if dot(p,x)))
models=[frame(H,P[j])for j in [0,8]]
assert [P[0],P[8]]==[(0,0,0,0,0,1),(0,0,0,1,1,1)]
head=('\n'.join(' '.join(map(str,D+A))for D,A in models)+'\n').encode()

K,A=models[0]
W=[V[i]for i in A]
X={V[i]for i in [40,52,94,106,109,54,162]}
def verify(X):
 E={(i,j) for i,a in enumerate(W)for j,b in enumerate(W)if add(a,b,-1)in X}
 assert len(E)==42
 out=[]
 def rec(F,l,r):
  if len(l)+len(r)>16:return
  if not F:
   out.append((sorted(l),sorted(r)));return
  i,j=min(F)
  rec({(u,v)for u,v in F if i!=u},l|{i},r)
  rec({(u,v)for u,v in F if j!=v},l,r|{j})
 rec(E,set(),set())
 nested=sorted(set((tuple(L),tuple(R))for L,R in out))
 print('edges',len(E),'covers',nested)
 return set(nested)
S=verify(X)
assert {(R,L)for L,R in S}==verify({mat(x,2)for x in X})
assert sorted((len(L),len(R))for L,R in S)==[(0,16),(2,14)]

for S in [X,{mat(x,2)for x in X}]:
 Y=[V[d]for d in K]
 def valid(L):
  return not any(n(add(a,b,-1))in Y for a,b in combinations(L,2))and not any(add(add(a,b),c)==(0,)*5 for a,b,c in combinations(L,3))
 assert valid(S)
 slots=[[v for v in (a,mat(a,2))if valid(list(S)+[v])]for a in Y]
 comp=[(i,j)for i,j in combinations(range(20),2)if slots[i]and slots[j]and all(not valid(list(S)+[x,y])for x in slots[i]for y in slots[j])]
 print('slots',[[I[t]for t in s]for s in slots]);print('edges',comp)

 live=[t for s in slots for t in s]
 assert len(live)==12 and all(len(s)<=1 for s in slots) and valid(list(S)+live)
