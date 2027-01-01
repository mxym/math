"""Exact joint covering count followed by the public two-root search."""
from hashlib import sha256
from itertools import combinations, product
from math import comb
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
import sys
families=[]
for b in range(17):
 for z in range(9):
  if b+2*z!=16:continue
  for m in range(z//2+1):
   e=4*m-6
   if not 0<=e<=comb(b,2):continue
   if b==4 and e==6:continue # K4 violates lambda=1
   families.append((b,z,m,e))
assert families==[(4,6,2,2),(6,5,2,2),(8,4,2,2)]
degrees=[[14]*6+[15]*(2*b)+[17]*(20-2*b) for b,_,_,_ in families]
D=min(sum(s) for s in degrees);T=min(sum(comb(i,2) for i in s) for s in degrees)
assert (D,T)==(392,2770)
charges=[max(x+comb(x,2)-r for x in range(2*r,10+r)) for r in range(3)]
assert charges==[45,54,64] and T-3*max(charges)>8*(comb(26,2)-3)
def dot(a,b):return (sum(x*y for x,y in zip(a,b))+2*a[-1]*b[-1])%7
types=[]
for t in range(7):
 if (4*t)%7 not in (2,5):continue
 V=[x for x in product(range(7),repeat=4) if (dot(x,x)+4*t)%7==0]
 assert len(V)==350
 a=V[0];d={}
 for b in V:
  s=dot(a,b)
  if (4*t+s)%7 not in (1,2,5,6):continue
  ms=[k for k in range(1,7) if all((k*x-y)%7==0 for x,y in zip(a,b))]
  assert not ms
  d[s]=d.get(s,0)+1
 types.append((t,d))
assert types==[(3,{0:56,1:42,3:56,4:56}),(4,{0:56,3:56,4:56,6:42})],types
print("PASS three station populations/three charges/two strong-block layers",families,charges,types,flush=True)
src=(Path(sys.argv[1]).resolve()/'verify.cpp').read_bytes()
assert sha256(src).hexdigest()=="f2043931cc134ba17168fc530946d473e00e35e6d9884c6c8ff74557d9ea91e4"
old=b'if(cases!=10||found)return 1;'
assert src.count(old)==1
src=src.replace(old,b'if(cases!=(A==4?8:10)||found)return 1;')
with TemporaryDirectory() as td:
 p=Path(td);s=p/'search.cpp';s.write_bytes(src)
 run(['c++','-O3','-std=c++17',str(s),'-o',str(p/'search')],check=True)
 for argv,expected in (
  ((4,10,24,12,336),(4,8,500324,31208094,14818910,167544,0)),
  ((1,9,23,12,308),(1,10,393306,65145734,48512774,1165328,0)),
  ((2,9,23,12,308),(2,10,166708,36455778,28068958,884890,0))):
  r=run([str(p/'search'),*map(str,argv)],capture_output=True,text=True,check=True)
  vals=tuple(map(int,r.stdout.split()))
  assert vals==expected
  print('PASS',*vals,flush=True)
