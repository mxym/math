"""All-palette rank-38 physical means and the radius-13-inclusive six-switch oracle."""
from pathlib import Path
from hashlib import sha256
from math import comb, isqrt
from itertools import product
from tempfile import TemporaryDirectory
from subprocess import run
from importlib.util import module_from_spec,spec_from_file_location
import sys
assert __debug__
def read(p,sha):
 b=p.read_bytes();assert sha256(b).hexdigest()==sha;return b.decode()
def load(p,n):
 s=spec_from_file_location(n,p);m=module_from_spec(s);s.loader.exec_module(m);return m
p=Path(sys.argv[1]);read(p,'4bb4d3462450c1a7e4e47e6b47294768e2ba70e7a509fcbdc0dccc93e7615b07');pr=load(p,'circle');T=pr.Tu
fiber=Path(sys.argv[2]);broad=Path(sys.argv[3]);read(fiber,'a96d6084f96c19b316099faa9bc84c0d745a3bbff5e3190b347e8110272db628')
def l(m,bad):
 return 14*comb(m,2)+(m-1)*bad-T(bad,2)-min(T(t,4)+T(16*m+2*bad-t,20)+T(8*m+4*bad-t,20)+T(9*m-5*bad+t,51) for t in range(4*m+1))
def q(k,s):
 a,r=divmod(s,k);return k*a*a+r*(2*a+1)
def main():
 # All possible hat patterns, pair overlap, and both orientations of the missing cap.
 for i,j in product(range(3),repeat=2): # 0 = both hats negative; 1/2 omit that hat
  C=len(({1,2}-{i})&({1,2}-{j}));x=8+int(bool(i));y=8+int(bool(j));assert 35-C-2*max(0,x+y-12)<=25
 maxima=[]
 for m in range(4,33):
  vals=[l(m,z) for z in range(m+1)]
  assert max(vals)==vals[0]==pr.L(m)
  if m>19:continue
  low=min(T(m,3),*(pr.anchor(m,k) for k in (4,5,6))) if m>=6 else 0
  low=max(low,{14:20,15:24,16:28,17:32,18:36,19:37}.get(m,0))
  maxima.append(max([z for z,L in enumerate(vals) if L>=low],default=-1))
 assert maxima==[4,5,6,6,6,6,6,6,5,5,4,4,2,2,2,-1]
 assert all(t+2*z<=23 for t,z in zip(range(4,19),maxima))
 for t,a,c,ell,fmax,target in [(14,6,-3,20,97,98),(15,6,-4,24,87,88),(16,6,-4,28,80,120),(17,7,-4,32,51,54)]:
  charge=2*(2*a-9*c-3*t);wP=4*(3*a+c-t);hat0=2*(-2*a+c+t)
  # y^2<=4 E(f_T^2)<=4 fmax; cap-block sum z therefore has |z|<=sqrt(16 fmax).
  zr=isqrt(16*fmax);values=[]
  for bad in range(2*t+1):
   H=2*hat0-bad;xp=-4*wP-4*charge-2*H;xh=-4*H-4*charge-2*wP;D=-11*charge-wP-H
   values.append(min(q(2,wP)+q(2,H)+q(4,z)+q(20,xp-z)+q(20,xh-z)+q(51,D-xp-xh+z) for z in range(-zr,zr+1)))
  assert min(values)==values[0]==target and min(values[1:])>target
 print('PASS: 4..32 global histogram maxima at zero hat defect; actual long families of sizes 4..19 allow at most',maxima,'bad sources.',flush=True)
 print('PASS: mixed hat occupancies leave physical integral center floors 98,88,120,54 unchanged.',flush=True)
 # The radius-13 filter is removed, not inherited. Everything else in the pinned DFS is identical.
 py=broad/'frames.py';read(py,'8f0023f93c41be5f71bef68ec13f4db0b6925922091ed364a35aa153adf226de')
 cpp=read(broad/'batches.cpp','8a3bd814e44f1ea8b3d6eacd16dc15a911b1b6f3ff0ddda8dfc0b4ffaeb1f754')
 assert cpp.count('||r==13 ||')==1;cpp=cpp.replace('||r==13 ||','||')
 with TemporaryDirectory() as td:
  path=Path(td);(path/'b.cpp').write_text(cpp);exe=path/'b';run(['c++','-std=c++17','-O3',str(path/'b.cpp'),'-o',str(exe)],check=True)
  sys.argv=[sys.argv[0],str(p),str(fiber),str(exe)];f=load(py,'frame');f.go(8)
 print('PASS entire rank 38: no missing-shell assumption; 3N+I7>=4m-73. Bad-only long cap 6.')
if __name__=='__main__':main()
