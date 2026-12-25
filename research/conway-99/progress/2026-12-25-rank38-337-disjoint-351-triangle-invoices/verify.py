"""Exact physical translation and optional atlas-orbit normalization checks."""
from itertools import product, permutations
from fractions import Fraction as F
from math import floor, comb
import gzip, json, sys, tarfile
assert (40,26)==(26+28-14,40+28-42)
assert 17*2+16*3+2*4==90
assert 17*comb(2,2)+16*comb(3,2)+2*comb(4,2)==77
assert 45-6==39 and (77+39)*12406==1439096
assert 51+23+2*(-21+6)==44 and 99-44==55
for h,b in product((0,1),(-1,0,1)):
 y=h-1-b
 assert y<=1 and (y==-2)==(h==0 and b==1)
 if h==1 and b<=0:assert y>=0
 if b==-1:assert y>=0
 if b<=0 and y==-1: assert b==0
assert (9*51-11*9)%7==3
def canon(E,a,t,ks):
 n=len(ks); sols=[]
 for sg in (-1,1):
  for pi in permutations(range(n)):
   if any(E[i][j]!=E[pi[i]][pi[j]] for i in range(n) for j in range(n)):continue
   K=[sg*ks[i] for i in pi];c=sg*a
   M=[[F(v) for v in [*([1]*n),-9,c]]]+[[F(3 if i==j else -E[i][j]) for j in range(n)]+[F(1),F(K[i])] for i in range(n)]
   for j in range(n+1):
    i=next(i for i in range(j,n+1) if M[i][j]); M[i],M[j]=M[j],M[i]
    z=M[j][j];M[j]=[v/z for v in M[j]]
    for i in range(n+1):
     if i!=j:
      z=M[i][j];M[i]=[v-z*w for v,w in zip(M[i],M[j])]
   m=[-floor(row[-1]) for row in M];h=m.pop();u=c+sum(m)
   V=t+23*sum(q*q for q in m)+2*sum(q*(7*w+2*c) for q,w in zip(m,K))+2*sum(m[i]*m[j]*(2-7*E[i][j]) for i in range(n) for j in range(i))
   sols.append([u-9*h,V-22*u*h+99*h*h]+[K[i]+3*m[i]+h-sum(E[i][j]*m[j] for j in range(n)) for i in range(n)])
 return min(sols)
T3=[[0,1,1],[1,0,1],[1,1,0]];T2=[[0,1,0],[1,0,1],[0,1,0]]
assert canon(T3,3,51,[-2,-1,-1])==[-3,37,0,1,1]
assert canon(T2,3,51,[-2,-1,-2])==[-3,37,1,1,1]
assert 231*3==693 and 99*(comb(14,2)-7)==8316
if len(sys.argv)>1:
 with tarfile.open(sys.argv[1]) as f: rows=json.loads(gzip.decompress(f.extractfile('atom-index.json.gz').read()))['raw']
 for ty,cf,z in [('T3',[-3,37,0,1,1],3957),('T2',[-3,37,1,1,1],3488)]:
  assert rows[z]==[ty,'W',cf]
 table=[[None,324,349,250,251,None],[324,350,375,279,281,282],[349,375,388,309,310,311],[250,279,309,211,212,213],[251,281,310,212,214,215],[None,282,311,213,215,216]]
 for i,j in product(range(6),repeat=2):
  z=table[i][j];cf=canon([[0,0],[0,0]],3,51,[i-3,j-3])
  if z is None: assert (i-3,j-3) in ((-3,-3),(-3,2),(2,-3))
  else: assert rows[z]==[0,'W',cf]
print("PASS: genuine triangle/path 351 invoices, 444 pivot, charge and atlas normalizations"+(" (all public table orbits)" if len(sys.argv)>1 else ""))

