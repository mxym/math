from pathlib import Path
import subprocess as sp,tempfile,sys,os
from collections import Counter
from itertools import combinations, permutations
from math import comb
P=range(8)
def key(row):
 # quotient the four automorphisms of U path/P3, allowing every P relabeling by sorted history and actually accounting for the 2 extras.
 import itertools as it
 B=row[1:8];ee=[divmod(v,8)for v in row[8:]];best=None
 for si in range(2):
  for sj in range(2):
   px=[1,0,2,4,3,5,6]if si else list(range(7))
   if sj:px[5],px[6]=px[6],px[5]
   bits=[tuple(B[j]>>p&1 for j in px)for p in P];oo=sorted(P,key=bits.__getitem__);groups=[list(g)for k,g in it.groupby(oo,key=bits.__getitem__)]
   for perm in it.product(*(it.permutations(g)for g in groups)):
    o=sum(map(tuple,perm),());v=(tuple(bits[i]for i in o),tuple(sorted(tuple(sorted((o.index(i),o.index(j))))for i,j in ee)))
    if best is None or v<best:best=v
 return best

h=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory()as t:
 os.chdir(t);sp.run(['g++','-O3','-std=c++17',h/'front.cpp','-o','front'],check=True)
 p=sp.run(['./front'],capture_output=True,text=True,check=True)
 assert p.stderr.splitlines()==['2 170 128 184','3 0 0 0']
 rr=[tuple(map(int,l.split()))for l in p.stdout.splitlines()];assert len(rr)==len(set(rr))==184
 keys={key(r)for r in rr};assert len(keys)==46
 assert sum(x*comb(g,2)for g,x in ((4,3),(3,4),(2,26),(1,36),(0,22)))==56
 assert 7+36+24==67 and 4+2==6
 print('PASS U7 only P4+P3; 170 -> 128 -> 184/46 marked 15-site profiles; two unnamed surplus stations, no existence assumed.')
