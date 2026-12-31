from pathlib import Path
from collections import Counter
import sys,tempfile,subprocess as sp,os
H=Path(__file__).resolve().parent
sys.path.insert(0,str(H))
def run(cmd,ti=None,to=None):
 with open(ti or os.devnull,'rb') as r,open(to or os.devnull,'wb') as w:
  return [s.strip() for s in sp.run(cmd,stdin=r,stdout=w,stderr=sp.PIPE,check=True).stderr.decode().splitlines()]
def verify():
 from gframes import canon,graph
 from bbtype import getsig
 from canonbl import read
 from prep39 import prepare
 for f in ('general','twocap'):run(['g++','-O3','-std=c++17',str(H/(f+'.cpp')),'-o',f])
 a=run(['./general','0','330','2'],to='g2.rows')
 assert a==['e=2 RANGE 0 330: 415800 19742 788193 15700 15606'],a
 fs=canon(2);assert len(fs)==2600
 a=b=c=0;ids=[]
 with open('boards','w') as q:
  for i,f in enumerate(fs):
   D=graph(f)[21:,21:];ds=D.sum(axis=1)
   if max(ds)>1:continue
   a+=1;h,_=getsig(f)
   if max(h[:4])>2:continue
   s=' '.join(map(str,f))
   for z,t in enumerate(read(i,s)):
    assert t[0]==i;bmask=t[1:12];mm=t[13:];assert t[12]==len(mm)
    if any(y&15==15 for y in bmask):c+=1
    if not all(any((m&v)==v for m in mm) for v in (3,12)):continue
    b+=1
    for row in prepare(f,[t]):
     assert row[0]==0 and row[1]==i
     print(z,*row[1:],file=q);ids.append((z,i))
 assert (a,b,c,len(ids))==(2591,811,0,11),(a,b,c,len(ids))
 print('2591 two-matching parents, 811 double-singleton D-tag tables, 11 after local forced blind edges',flush=True)
 lines=run(['./twocap'],ti='boards');nums=[list(map(int,l.split())) for l in lines[:-1]]
 assert [r[:2] for r in nums]==[list(t) for t in ids];assert sum(r[3] for r in nums)==45137
 print('Enumerated',sum(r[2] for r in nums),'partial blind graphs;',sum(r[3] for r in nums),'full 39-site candidates',flush=True)
 assert lines[-1]=='END 45137 2789 0',lines[-1];print(lines[-1]);print('PASS: at least one cap is blind and the two caps are distinct')
if __name__=='__main__':
 with tempfile.TemporaryDirectory() as d:
  os.chdir(d);run([sys.executable,'-IB',str(H/'orbits.py')]);verify()

