from pathlib import Path
import argparse,concurrent.futures as cf,os,sys,tempfile,subprocess as sp,hashlib
H=Path(__file__).resolve().parent
def run(cmd,src=None,dst=None):
 with open(src or os.devnull,'rb') as r,open(dst or os.devnull,'wb') as w:return sp.run(cmd,stdin=r,stdout=w,stderr=sp.PIPE,check=True).stderr.decode().strip()
def nums(s):
 assert s.split()[0]=='END',s
 return list(map(int,s.split()[1:]))
def piece(j):
 a,b,c=[k+str(j) for k in 'pco'];x=nums(run(['./triple39','show'],a,b));y=nums(run(['./hybrid39','3000'],b,c))
 assert x[-1]==y[0] and not y[1] and y[-2:]==[0,0] and not Path(c).stat().st_size
 Path(b).unlink();print('piece',j,x,y[:3],flush=True);return x,y
def verify(U,jobs):
 sys.path[:0]=[str(H),str(U)];from gframes import canon,graph
 from bbtype import getsig
 from canonbl import read
 from prep39 import prepare
 assert hashlib.sha256((U/'hybrid40.cpp').read_bytes()).hexdigest()=='2d3602b235341d8c69eba50452094c93b045eacf31575431bbdebdc7d9a8b5e5'
 from pintriple import records
 src=(U/'hybrid40.cpp').read_text();assert src.count('assert(n==40)')==1
 Path('hybrid39.cpp').write_text(src.replace('assert(n==40)','assert(n==39)'))
 for f,F in [('general',U),('hybrid39',Path.cwd()),('triple39',H)]:run(['g++','-O3','-std=c++17',str(F/(f+'.cpp')),'-o',f])
 assert run(['./general','0','330','2'],dst='g2.rows')=='e=2 RANGE 0 330: 415800 19742 788193 15700 15606'
 fs=canon(2);assert len(fs)==2600
 count=[0]*5;matched=0
 with open('boards','w') as out:
  for i,f in enumerate(fs):
   if max(graph(f)[21:,21:].sum(axis=1))>1:continue
   matched+=1;h,_=getsig(f)
   if max(h[:4])>2:continue
   for z,t in enumerate(read(i,' '.join(map(str,f)))):
    assert t[0]==i and t[12]==len(t[13:])
    if any((a&15).bit_count()>1 for a in t[13:]) or not any((a&15).bit_count()==3 for a in t[1:12]):continue
    for r in prepare(f,[t]):
     assert tuple(r[:2])==(0,i);count[sum(k==2 for k in h[:4])]+=1;print(z,*r[1:],file=out)
 print(matched,count,flush=True);assert matched==2591 and sum(count)==1842
 retained=total=0
 with open('boards') as fi,open('rows','w') as fo:
  for l in fi:
   rr=list(records(l));retained+=bool(rr);total+=len(rr)
   for r in rr:print(*r,file=fo)
 assert (retained,total)==(1839,8388)
 outs=[open('p'+str(j),'wb') for j in range(64)]
 with open('rows','rb') as fi:
  for i,l in enumerate(fi):outs[i%64].write(l)
 for o in outs:o.close()
 with cf.ThreadPoolExecutor(jobs) as pool:rr=list(pool.map(piece,range(64)))
 x,y=[[sum(v[k][j] for v in rr) for j in range(len(rr[0][k]))] for k in (0,1)];print(x,y,flush=True)
 assert x==[8388,856418,35584,35584,35581] and y[:3]==[35581,0,107530] and y[-2:]==[0,0]
 print('PASS: no blind hits three matched ends.')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--upstream',type=Path,default=H.parent/'2027-01-01-three-shores-two-blind-caps');p.add_argument('--jobs',type=int,default=1);a=p.parse_args()
 U=a.upstream.resolve()
 with tempfile.TemporaryDirectory() as tmp:
  os.chdir(tmp);run([sys.executable,'-IB',str(U/'orbits.py')]);verify(U,a.jobs)
