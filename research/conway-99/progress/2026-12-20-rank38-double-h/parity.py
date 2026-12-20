from pathlib import Path
from itertools import combinations,product
from collections import defaultdict
import sys
it=iter(Path('instance.txt').read_text().split());W=[[int(next(it)) for i in range(18)]for k in range(3)];D=[[int(next(it))for j in range(18)]for i in range(18)]
X=[tuple(int(next(it))for _ in range(3))for t in range(int(next(it)))];assert len(X)==612
def matkey(x):
 return x[0]+7*x[1]+49*x[2]
def xf(w,c):
 return matkey(tuple(sum(w[i]*(c[i]//(7**k)%7) for i in range(3))%7 for k in range(3)))
sig=[tuple(sum(w[i]for i in r)%7 for w in W)for r in X]
sh=[sum(3**(i//6) for i in r)for r in X]
right=defaultdict(list)
for i,r in enumerate(X):right[sh[i],matkey(sig[i])].append(i)
def solve(c):
 R=[(i,j)for i,r in enumerate(X)for j in right[26-sh[i],xf(sig[i],c)]];n=len(R)
 eq=[];rhs=[]
 for a,b in combinations(range(18),2):
  if not D[a][b]:continue
  for side in (0,1):
   eq.append(sum(1<<k for k,row in enumerate(R)if a in X[row[side]] and b in X[row[side]]));rhs.append(D[a][b]&1)
 for a,b in product(range(18),repeat=2):
  eq.append(sum(1<<k for k,(i,j)in enumerate(R)if a in X[i] and b in X[j]));rhs.append(int(a//6==b//6))
 assert len(eq)==612
 piv={};src={}
 for i,e in enumerate(eq):
  s=e+(rhs[i]<<n);w=1<<i
  while s:
   j=(s&-s).bit_length()-1
   if j==n:
    a=b=0
    for k in range(len(eq)):
     if w>>k&1:a^=eq[k];b^=rhs[k]
    assert a==0 and b==1
    return hex(w)
   if j not in piv:piv[j]=s;src[j]=w;break
   s^=piv[j];w^=src[j]
 raise AssertionError('no contradiction')
L=Path('map-rows.txt').read_text().splitlines();assert len(L)==25
head,*S=L[-1].split('filter_counts ');assert head.strip()=='A 1 343 maps 33784128'
assert list(map(int,S[0].split()))[-1]==352942
for l in L[:-1]:
 tag,*c=l.split();assert tag=='pass';c=tuple(map(int,c));print(*c,solve(c))
