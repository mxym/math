"""Independent regeneration; either supply the upstream path or use the adjacent release."""
from pathlib import Path
from collections import Counter
import sys,tempfile,subprocess,os,hashlib
H=Path(__file__).resolve().parent
U=(Path(sys.argv[1]) if len(sys.argv)>1 else H.parent/'2027-01-01-three-shores-two-blind-caps').resolve()
C=(Path(sys.argv[2]) if len(sys.argv)>2 else H).resolve()
sys.path.insert(0,str(U))
from gframes import canon,graph
from bbtype import getsig
from canonbl import read
from prep39 import prepare
def call(args,fi=None,fo=None):
 with open(fi or os.devnull,'rb') as src,open(fo or os.devnull,'wb') as dst:
  return subprocess.run(args,stdin=src,stdout=dst,stderr=subprocess.PIPE,check=True).stderr.decode()
with tempfile.TemporaryDirectory() as td:
 os.chdir(td)
 call([sys.executable,'-IB',str(U/'orbits.py')])
 for n,p in [('general',U),('touch2',H),('bbanchor',C),('hybridpath',C)]:
  call(['g++','-std=c++17','-O3',str(p/(n+'.cpp')),'-o',n])
 assert call(['./general','0','330','2'],fo='g2.rows').strip()=='e=2 RANGE 0 330: 415800 19742 788193 15700 15606'
 frames=canon(2);assert len(frames)==2600
 src={};tab={}
 for i,f in enumerate(frames):
  if max(graph(f)[21:,21:].sum(axis=1))>1:continue
  h,_=getsig(f)
  if max(h[:4])>2 or h[:4].count(2)>=2:continue
  t=read(i,' '.join(map(str,f)))
  for r in prepare(f,t):
   z,j=r[:2];assert j==i
   b=r[-2:]
   if r[59]!=2:continue
   m,n=b
   if m.bit_count()!=2 or n.bit_count()!=2 or (m&15).bit_count()!=1 or (n&15).bit_count()!=1 or (m&n) or (m|n)&3==3 or (m|n)&12==12:continue
   assert (z,j) not in src
   src[z,j]=(' '.join(map(str,r))+'\n').encode()
 assert len(src)==2570
 Path('source').write_bytes(b''.join(src.values()));assert call(['./touch2'],'source','labels').strip()=='END 2570 1663 17 17 0 0'
 keys=[tuple(map(int,x.split())) for x in Path('labels').read_text().splitlines()];assert len(keys)==len(set(keys))==17
 Path('table').write_bytes(b''.join(src[x] for x in keys))
 z=[list(map(int,x.split())) for x in call(['./bbanchor','show'],'table','cores').splitlines()]
 assert [tuple(x[:2]) for x in z]==keys and sum(v[3] for v in z)==2866
 v=call(['./hybridpath','16000'],'cores','open').split();assert v.pop(0)=='END';t=list(map(int,v))
 assert t[0:3]==[2866,0,7833] and t[-2:]==[0,0] and Path('open').stat().st_size==0
 print('adjacent mixed pair: 2570 -> 1663 -> 17; 2866 blind completions, 7833 exact extender nodes, zero survivors and budget.')
