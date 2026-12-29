from fractions import Fraction as Q
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
here=Path(__file__).resolve().parent
want={2:({-1:1,0:1},{0:1}),4:({-2:1,-1:93,0:34,4:24,6:24,8:30,12:4,16:6},{0:110,2:6,4:6}),
6:({-2:367,-1:58681,0:400,2:432,4:1224,6:3408,8:7128,10:6480,12:13944,14:11664,16:15552,18:7728,20:15192,22:5616,24:7800,26:1584,28:3888,30:48,32:576,36:288},{0:96616,2:5760,4:288,6:288})}
def read(line):return dict(tuple(map(int,w.split(':')))for w in line.split())
with TemporaryDirectory()as tmp:
 out=Path(tmp)/'components';subprocess.run(['c++','-O3','-std=c++17',here/'components.cpp','-o',out],check=True)
 for k,(H,F)in want.items():
  lines=subprocess.check_output([out,str(k)],text=True).splitlines();assert read(lines[1])==H and read(lines[3])==F and sum(F.values())==sum(v for i,v in H.items()if i>=0);print(lines[0],'; slots',max(H),'full',F)
assert sum(want[6][1].values())==102952
assert 26-Q(22**2,99)==Q(190,9)
assert Q(7,9)*(Q(174,36)+Q(36,54))==Q(77,18)
assert Q(190,9)-Q(77,18)==Q(101,6)
assert 14-Q(16+49+1,12)==Q(17,2)
for m in(0,1):
 Lq=3*Q(17,2)-(2*m-14)
 assert Q(17,2)**2/Lq*7==Q(2023,158-8*m)
print('PASS: common triangle projection dimensions and six-direction rooted component capacities.')
