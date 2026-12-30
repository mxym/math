from pathlib import Path
import subprocess,tempfile
from itertools import combinations
R=(53,77,83,106,154,166,169,212)
E=[(i,j)for i,mask in enumerate(R)for j in range(8)if mask>>j&1]
S=[(i,j,k,l)for i,j in combinations(range(8),2)for k,l in combinations(range(8),2)if (R[i]&R[j])>>k&1 and (R[i]&R[j])>>l&1]
T=[sum(1<<z for z,(i,j,k,l)in enumerate(S)if x in (i,j)and y in(k,l))for x,y in E]
assert len(E)==32 and len(S)==20 and sorted(t.bit_count()for t in T)==[2]*16+[3]*16
for allowed in [-1]+list(range(20)):
 masks=[m if allowed<0 else m&~(1<<allowed)for m in T]
 def best(i,used,k):
  if i==32:return k
  x=best(i+1,used,k)
  if not used&masks[i]:x=max(x,best(i+1,used|masks[i],k+1))
  return x
 assert best(0,0,0)==9
print('max nine marks even allowing any ONE of the 20 squares to hold more than one')
with tempfile.TemporaryDirectory()as d:
 f=Path(d)/'v';subprocess.run(['c++','-std=c++17','-O2',str(Path(__file__).with_name('verify.cpp')),'-o',str(f)],check=True);subprocess.run([str(f)],check=True)
from math import ceil
assert ceil(20*88/23)==77 and ceil(77/2)==39 and ceil(88/(2*8))==6 and ceil(4*88/3)==118 and 118//2==59
print('PASS: 77 labelled, 39 distinct physical twice-marked squares; 59 different pairs; six edge-disjoint pairs.')
