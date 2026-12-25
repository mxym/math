import sys
from itertools import combinations,permutations,product
from collections import Counter,defaultdict
from pathlib import Path
D=Path.cwd();P4=list(combinations(range(4),2));m=[(0,1),(2,3)];d8=[p for p in permutations(range(4))if {tuple(sorted((p[i],p[j])))for i,j in m}==set(m)];H=[];typ=[]
for ep in [None,*[p for p in P4 if p not in m]]:
 for tri in [0,7,11,13,14]:
  V=[0]*16
  if tri:V[tri]=1
  for i,j in P4:
   z=1<<i|1<<j;V[z]=2-int((i,j)in m)-int((i,j)==ep)-int(tri&z==z)
  for i in range(4):V[1<<i]=5-sum(k for b,k in enumerate(V)if b>>i&1)
  V[0]=11-sum(V)
  if min(V)>=0:H.append(tuple(V));typ.append(1 if ep else 3 if tri else 2)
tr=[[sum((v>>p[i]&1)<<i for i in range(4))for v in range(16)]for p in d8]
def flip(c):return tuple(sum((z>>i&1)<<j for j,z in enumerate(c))for i in range(4))
def ords(c):return {tuple(tr[A][c[B[i]]]for i in range(4))for A,B in product(range(8),d8)}
def fill(c):
 f=[c.count(i)for i in range(16)];return [(j,tuple(i for i in range(16)for k in range(h[i]-f[i])))for j,h in enumerate(H)if all(x>=y for x,y in zip(h,f))]
def ok(c):
 A=[1<<(i^1)|sum((v>>i&1)<<(j+4)for j,v in enumerate(c))for i in range(4)]+[(1<<((j^1)+4))|v for j,v in enumerate(c)];return all((A[i]&A[j]).bit_count()<=2-(A[i]>>j&1)for i,j in combinations(range(8),2))
if __name__=='__main__':
 sz=Counter();vects=Counter();examples=[];checked=set();i0=0
 for c in product(range(16),repeat=4):
  if c in checked:continue
  cs=ords(c)|ords(flip(c));checked.update(cs);c=min(cs);cc=flip(c)
  if not ok(c):continue
  a,b=fill(c),fill(cc)
  if not a or not b:continue
  sz[sum(x.bit_count()for x in c)]+=1
  # Full orbit of endpoint permutations and shore exchange fixes an oriented/unoriented histogram pair.
  states={};
  for ia,L in a:
   for ib,R in b:
    def board(C,X,Y):
     key=[]
     for A,B in product(range(8),range(8)):
      v=tuple(tr[A][C[d8[B][i]]]for i in range(4));
      if v!=c:continue
      key.append((tuple(sorted(tr[A][t]for t in X)),tuple(sorted(tr[B][t]for t in Y))))
     return key
    key=min(board(c,L,R)+board(cc,R,L));states[key]=1
  for (y,z) in states:examples.append((c,y,z));vects[sum(x.bit_count()for x in c)]+=1
 print('unlabeled core',sum(sz.values()),sorted(sz.items()),'with seven masks on both sides',len(examples),sorted(vects.items()),flush=True)
 assert sz=={5:3,6:16,7:7,8:4} and sorted(vects.items())==[(5,3),(6,47),(7,66),(8,31)]
 f=(D/'block22.in').open('w');print(len(examples),file=f)
 for i,(c,y,z) in enumerate(examples):print(i,*c,*y,*z,file=f)
