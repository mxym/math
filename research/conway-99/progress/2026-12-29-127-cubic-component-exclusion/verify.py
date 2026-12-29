#!/usr/bin/env python3
"""Replay in an empty temporary work directory (or a provided empty directory). Python 3.10+ and C++17."""
import argparse,collections,hashlib,os,subprocess,sys,tempfile
from pathlib import Path
from ports import price
ROOT=Path(__file__).resolve().parent
def run(cmd,**kw):return subprocess.run(cmd,check=True,**kw)
def peel(rows):
 v={i for i,e,j,h in rows};ps=[len(v)]
 while True:
  port=collections.defaultdict(set)
  for i,e,j,h in rows:
   if i in v and j in v:port[i].add(e)
  n={i for i,r in port.items()if len(r)==3};ps.append(len(n))
  if n==v:break
  v=n
 return v,ps
def edgefile(name):return [tuple(map(int,r.split()))for r in Path(name).read_text().splitlines()]
def main():
 p=argparse.ArgumentParser();p.add_argument('--work',type=Path);p.add_argument('--compile-only',action='store_true');args=p.parse_args()
 tmp=tempfile.TemporaryDirectory()if not args.work else None
 wd=Path(tmp.name)if tmp else args.work.resolve();wd.mkdir(exist_ok=True);assert not list(wd.iterdir()),'use an empty working directory';os.chdir(wd)
 for s in ['gen127','cross127','prop127','monochrome','quickhat']:
  run([os.environ.get('CXX','g++'),'-std=c++17','-O3','-march=native',str(ROOT/(s+'.cpp')),'-o',s])
 if args.compile_only:return
 with open('boards127raw.txt','w')as o:
  for w,m in [(0,0),(0,1),(0,2),(1,0),(1,1)]: run(['./gen127',str(w),str(m),'1000000'],stdout=o)
 assert sum(1 for _ in open('boards127raw.txt'))==5280
 run([sys.executable,'-B',str(ROOT/'interface.py')])
 for exe,name,keep,ns in [('cross127','edge39.txt','live59.dat',[135,59,59]),('prop127','prop39.txt','live9.dat',[44,13,9,9])]:
  with open(name,'w')as o:run(['./'+exe],stdout=o)
  E=edgefile(name);v,ps=peel(E);assert ps==ns,(exe,ps,ns)
  Path(keep).write_text(' '.join(map(str,sorted(v)))+'\n');print(exe,'peel',ps,flush=True)
 assert v=={189,192,193,309,311,314,322,324,330}
 # Compute wedge class and each port's partner class from the actual graph data, not just from indices.
 G=[list(map(int,r.split())) for r in Path('g27.dat').read_text().splitlines()]
 deg2=lambda i:sum(((row>>8).bit_count()==2)for row in G[i][8:])
 assert {i for i in v if not deg2(i)}=={189,192,193} and max(map(deg2,v))==1
 for i in v:
  for e in range(3):
   assert {deg2(j)for a,p,j,q in E if a==i and p==e and j in v}=={deg2(i)^(e!=0)}
 run(['./monochrome'])
 gm=Path('monochrome-graphs.txt');idx=Path('monochrome-index.txt').read_text().splitlines();assert len(idx)==673 and len(gm.read_text().splitlines())==597
 with open(gm)as f:out=run(['./quickhat'],stdin=f,stdout=subprocess.PIPE,text=True)
 rows=[list(map(int,l.split()))for l in out.stdout.splitlines()];assert len(rows)==597 and all(i==j and not ok for i,(j,ok,*_)in enumerate(rows))
 print('W0/W0 third physical neighbourhood: all',len(rows),'unlabelled parent boards excluded at rank <=38',flush=True)
 price(ROOT)
 print('PASS. No cubic genuine-127 reflection component; 75 E127 <= 224 A127.',flush=True)
if __name__=='__main__':main()
