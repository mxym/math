from pathlib import Path
import os,sys,subprocess as sp,tempfile
H=Path(__file__).resolve().parent
sys.path.insert(0,str(H))
def run(cmd,stdin=None,stdout=None):
 kw=dict(text=True,check=True,stderr=sp.PIPE)
 with (open(stdin) if stdin else open(os.devnull)) as src,(open(stdout,'w') if stdout else open(os.devnull,'w')) as dst:
  rr=sp.run(cmd,stdin=src,stdout=dst,**kw)
 return rr.stderr.strip()
with tempfile.TemporaryDirectory() as w:
 os.chdir(w)
 from gframes import canon
 run([sys.executable,'-IB',str(H/'orbits.py')])
 for name in ('general','bb39','s39extend','newstar','psdcore'):
  run(['g++','-O3','-std=c++17',str(H/(name+'.cpp')),'-o',name])
 s=run(['./general','0','330','2'],stdout='g2.rows')
 assert s.split()==['e=2','RANGE','0','330:','415800','19742','788193','15700','15606']
 fs=canon(2);assert len(fs)==2600
 Path('canon2.txt').write_text(''.join(' '.join(map(str,f))+'\n' for f in fs))
 import prep39
 from bbtype import getsig,graph
 from canonbl import read
 n=rr=nr=0
 with open('roots','w') as out:
  for i,line in enumerate(open('canon2.txt')):
   f=tuple(map(int,line.split()));d=graph(f)[21:,21:]; 
   if max(d.sum(axis=1))!=1:continue
   h,r=getsig(f)
   if max(h[:4])>2 or h[:4].count(2)!=3:continue
   n+=1;tab=read(i,line);rr+=len(tab)
   for row in prep39.prepare(f,tab):print(*row,file=out);nr+=1
 assert (n,rr,nr)==(20,1426,630);print('PARENTS',n,rr,nr,flush=True)
 l=run(['./bb39','show'],'roots','stars39').splitlines();assert len(l)==630 and sum(int(s.split()[-1]) for s in l)==100001
 for cmd,src,dst,end in [(['./psdcore','0'],'stars39','psd39','END 100001 99763 0 238'),(['./s39extend','show'],'psd39','stars43','END 0 0 0 0 0 132 0 6193 741208'),(['./psdcore','1'],'stars43','psd43','END 6193 6141 0 52'),(['./newstar','1','show'],'psd43','stars47','END 52 40 202 0 8 4 0 0 58484'),(['./psdcore','2'],'stars47','final','END 202 202 0 0')]:
  s=run(cmd,src,dst).splitlines()[-1];assert s==end,(s,end);print(s,flush=True)
 assert Path('final').stat().st_size==0
 print('PASS: three saturated matching ends are impossible at every rank.',flush=True)
