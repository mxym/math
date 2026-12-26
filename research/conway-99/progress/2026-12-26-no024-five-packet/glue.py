from itertools import combinations,product
import sys
from collections import Counter
R=(53,77,83,106,154,166,169,212)
sdata=[]
for l in sys.stdin.read().splitlines():
 if '/' in l:
  x,y=l.split('/');sdata.append((tuple(map(int,x.split())),tuple(map(int,y.split()))))
assert len(sdata)==16
def inds(n):return [i for i in range(n.bit_length())if n>>i&1]
K=[];Sigs=[]
for i,j in combinations(range(5),2):
 big=(j-i)%5 in (1,4)
 for a,b in product([-1,1],repeat=2):
  for u in range((2 if big else 1)if a==b else int(big)):
   K.append((i,j,a,b,u));Sigs.append(tuple((a if k==i else b if k==j else 0)for k in range(5)))
assert len(K)==40
def owned(i):
 j=(i-1)%5;k=(i+1)%5;g=(i-2)%5;h=(i+2)%5
 B=[j,k,g,h,j,k];D=[]
 for f,t in enumerate(B):
  w=1 if f<4 else -1
  for z in (1,-1):
   D.append([p for p,v in enumerate(Sigs) if v[i]==z and v[t]==z*w])
 ans=set()
 for pp,mm in sdata:
  for digits in product(range(2),repeat=4):
   ix=[None]*16;t=0
   for f in range(6):
    for z,ms in enumerate((pp,mm)):
     V=D[2*f+z][:];
     if len(V)==2:
      if digits[t]:V.reverse()
      t+=1
     for a,b in zip(inds(ms[f]),V):ix[a+8*z]=b
   assert t==4 and None not in ix
   E=[0]*40
   for x in range(8):
    for y in inds(R[x]):
     a,b=ix[x],ix[8+y];E[a]|=1<<b;E[b]|=1<<a
   ans.add(tuple(E))
 return sorted(ans)
A=[owned(k) for k in range(5)];print('distinct charts',list(map(len,A)),flush=True)
# pairwise ownership agrees if common internal induced subgraphs match; optional
def good(E):
 for i,mask in enumerate(E):
  for j in range(i):
   if (mask&E[j]).bit_count()>2-(mask>>j&1):return False
 return True
c=Counter();g=Counter()
def step(i,E):
 c[i]+=1
 if i==5:return
 for G in A[i]:
  F=tuple(x|y for x,y in zip(G,E))
  if not good(F):continue
  g[i]+=1;step(i+1,F)
step(0,(0,)*40)
assert list(map(len,A))==[32]*5
assert c=={0:1,1:32,2:1024} and g=={0:32,1:1024}
print('PASS 32 single charts, 1024 pairs, zero of 32768 consecutive triples')
