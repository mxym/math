"""Disjoint exhaustive tests of the last adjacency types in the two-edge case."""
from pathlib import Path
from collections import Counter
import os,tempfile,subprocess,sys
H=Path(__file__).resolve().parent
U=(Path(sys.argv[1]) if len(sys.argv)>1 else H.parent/'2027-01-01-three-shores-two-blind-caps').resolve()
sys.path.insert(0,str(U))
from gframes import canon,graph
from bbtype import getsig
from canonbl import read
from prep39 import prepare

def call(args,i=None,o=None):
 with open(i or os.devnull,'rb') as a,open(o or os.devnull,'wb') as b:
  return subprocess.run([str(x) for x in args],check=True,stdin=a,stdout=b,stderr=subprocess.PIPE).stderr.decode().strip()
def end(args,i,o):
 s=call(args,i,o).split();assert s.pop(0)=='END';print(*args,*s,flush=True);return list(map(int,s))
with tempfile.TemporaryDirectory() as td:
 os.chdir(td);call([sys.executable,'-IB',U/'orbits.py'])
 for name,path in [('general',U),('anyadj2',H),('anyadj3',H),('adjmark',H),('adjdeep2',H),('adjdeep',H)]:
  call(['g++','-std=c++17','-O3','-DRCNT=2',path/(name+'.cpp'),'-o',name])
 assert call(['./general','0','330','2'],o='g2.rows')=='e=2 RANGE 0 330: 415800 19742 788193 15700 15606'
 frames=canon(2);assert len(frames)==2600
 banks=[[],[]];c=Counter()
 for j,f in enumerate(frames):
  if max(graph(f)[21:,21:].sum(axis=1))>1:continue
  h,_=getsig(f);a=h[:4].count(2)
  if max(h[:4])>2 or a>1:continue
  rows=read(j,' '.join(map(str,f)))
  for r in prepare(f,rows):
   ds=r[60:];assert r[1]==j and len(ds)==r[59]
   if len(ds)!=len(set(ds)) or not ds or any(x.bit_count()!=2 or (x&15).bit_count()>1 for x in ds) or any(((int(x)>>21)&15).bit_count()>2 for x in r[37:48]):continue
   c[len(ds),sum(bool(x&15) for x in ds)]+=1
   banks[a].append((' '.join(map(str,r))+'\n').encode())
 assert c=={(1,0):1046,(1,1):2426,(2,0):903,(2,1):5652,(2,2):6311,(3,0):111,(3,1):2527,(3,2):7532,(3,3):4493},c
 Path('src').write_bytes(b''.join(banks[0]+banks[1]))
 for m,n,check1,check2,check3 in [(2,'adjdeep2',[5652,2472,807,4218],[4218,3767,2600,13008,7509,503,0],[7509,0,7698]),(3,'adjdeep',[10214,5246,825,1777],[1777,1531,1436,6511,3180,210,0],[3180,820,0,820])]:
  assert end(['./anyadj'+str(m)],'src','marks')==check1+[0]*8
  assert end(['./adjmark'],'marks','cores')==check2
  assert sum(1 for _ in open('cores'))==check2[4]
  v=end(['./'+n,'15000'],'cores','unknown');assert v[:len(check3)]==check3 and v[-2:]==[0,0]
  assert Path('unknown').stat().st_size==0
print('Every remaining adjacency type excluded: all high-D-tag singletons are independent.',flush=True)
