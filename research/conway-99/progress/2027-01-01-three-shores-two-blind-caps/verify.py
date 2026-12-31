from pathlib import Path
import os,sys,tempfile,subprocess as sp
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
 for f in ('general','oneinput','b40single','hybrid40'):run(['g++','-O3','-std=c++17',str(H/(f+'.cpp')),'-o',f])
 a=run(['./general','0','330','2'],to='g2.rows')
 assert a==['e=2 RANGE 0 330: 415800 19742 788193 15700 15606'],a
 fs=canon(2);assert len(fs)==2600
 match=ntags=0;cnt=[0]*5
 with open('boards','w') as q:
  for i,f in enumerate(fs):
   if max(graph(f)[21:,21:].sum(axis=1))>1:continue
   match+=1
   h,_=getsig(f)
   if max(h[:4])>2:continue
   s=' '.join(map(str,f))
   for z,t in enumerate(read(i,s)):
    assert t[0]==i;mm=t[13:];assert t[12]==len(mm)
    if sum(any((m&v)==v for m in mm) for v in (3,12))!=1:continue
    ntags+=1
    for row in prepare(f,[t]):
     assert row[0]==0 and row[1]==i
     print(z,*row[1:],file=q);cnt[sum(j==2 for j in h[:4])]+=1
 print('matching parents, pre/post tag tables, saturation partition:',match,ntags,sum(cnt),cnt,flush=True)
 assert match==2591 and sum(cnt)==7475 and sum(cnt[:2])==6532 and sum(cnt[2:])==943
 a=run(['./oneinput','show'],'boards','proj');print(a[-1],flush=True);assert a[-1]=='END 7475 0 925 1125'
 a=run(['./b40single','show'],'proj','c40');print(a[-1],flush=True);assert a[-1]=='END 1125 5462677 37020 37020 35171',a
 a=run(['./hybrid40','100000'],'c40','left');print(a[-1],flush=True)
 g=list(map(int,a[-1].split()[1:]));assert g[:3]==[35171,0,35455] and g[-2:]==[0,0] and Path('left').stat().st_size==0
 print('PASS: both distinct matching caps are blind; no open, timeout or unresolved branch')
if __name__=='__main__':
 with tempfile.TemporaryDirectory() as d:
  os.chdir(d);run([sys.executable,'-IB',str(H/'orbits.py')]);verify()
