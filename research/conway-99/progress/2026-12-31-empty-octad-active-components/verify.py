from itertools import combinations,product
from pathlib import Path
from fractions import Fraction as F
import subprocess,tempfile
if not __debug__:raise RuntimeError("assertions required")
pc=int.bit_count
M=[x for x in range(1,128)if pc(x)==4]
assert len(M)==35
line=lambda x:min(x,x^255)
orth=lambda x,y:pc(x&y)%2==0
realort=lambda x,y:pc(x&y)==2
# All three-dimensional subspaces of the 6-dimensional ambient model:
# representative is the point not containing label 8, with even parity.
V=[x for x in range(128)if not pc(x)%2]
planes=set()
for x,y,z in combinations(V[1:],3):
 a=tuple(sorted({0,x,y,z,x^y,x^z,y^z,x^y^z}))
 if len(a)==8:planes.add(a)
assert len(planes)==1395
for A in planes:
 O={y for y in V if all(orth(x,y)for x in A)}
 assert len(O)==8
 if len(set(A)&set(M))>=6:assert O==set(A) and len(set(A)&set(M))==7
for x,y in combinations(M,2):
 assert sum(realort(x,t)and realort(y,t)for t in M)==9
 if line(x^y)in M:
  assert orth(x,y)
  assert sum(orth(x,t)and orth(y,t) for t in M)==11
print('PASS 1395 three-spaces, 595 pairs, nine common real-normal directions; singular lines have eleven polar points')
# If p>=13 and there are at least four inactive points, a<=3; then two active
# points would have p-a>=10 common real normals, hence a<=1.
def old(b,k):
 u=b-2*k
 return 8+k+max((2*u+2)//3,(16*u+u+14)//(u+15))
critical=[]
for b in (22,25,28,31,34):
 for k in range(b//2+1):
  u=b-2*k;p=b-k
  if b==22 and k in (10,11) or u in (1,2) or (b,k)==(28,14):continue
  if old(b,k)>=24:continue
  assert b in (22,25,28) and p>=13
  assert u>=4 or (b,k,u)==(25,11,3)
  for a in range(min(1,k)+1):
   trace=F(2*b-k-3*a,6)
   if trace>7-a:continue
   # Every eigenvalue of the whitened mark operator is <=1.
   bound=8+b-a-min(7-a,int(trace))
   if bound<24:
    assert bound==23 and trace==7-a and b==22
    critical.append((b,k,a))
assert sorted(critical)==[(22,2,0),(22,5,1)]
# Verify the 3x3 grid and no integer pair of occupied matched cells fulfils both margins.
x=M[0];h=[i for i in range(8)if x>>i&1];g=[i for i in range(8)if not(x>>i&1)]
sig=lambda t,ids:tuple(1 if t>>i&1 else -1 for i in ids)
def reduced(t,ids):
 s=sig(t,ids);return tuple(v*s[0] for v in s),s[0]
from collections import defaultdict
G=defaultdict(set)
for y in M:
 if not realort(x,y):continue
 i,t=reduced(y,h);j,s=reduced(y,g);G[i,j].add(s*t)
assert len(G)==9 and all(z=={-1,1}for z in G.values())
for selected in combinations(G,2):
 dm=lambda j:[sum(e[j]==v for e in selected)for v in {e[j]for e in G}]
 assert any(t==1 for j in range(2)for t in dm(j))
print('PASS five population classes, critical (22,2,0)/(22,5,1), and all 36 two-cell grids')
with tempfile.TemporaryDirectory() as dd:
 exe=Path(dd)/'replay'
 subprocess.run(['g++','-std=c++17','-O3',str(Path(__file__).with_name('fourteen.cpp')),'-o',str(exe)],check=True)
 subprocess.run([str(exe)],check=True)
print('PASS full empty-octad effective codimension >=24 without 127/226')
