"""Full rank-38 four-rectangle / four-complete-grid obstruction. Python+standard C++."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import argparse,base64,hashlib,json,lzma,os,runpy,shutil,subprocess,tempfile
H=Path(__file__).resolve().parent
def main():
 p=argparse.ArgumentParser()
 for nm,df in [('base','2026-12-28-double121-real-rank-at-least-36'),('projector','2026-12-28-double121-real-rank-exactly-37'),('grid','2026-12-28-rank38-double121-six-grids')]:p.add_argument('--'+nm,type=Path,default=H.parent/df)
 p.add_argument('--jobs',type=int,default=1);arg=p.parse_args();J=arg.jobs;assert 1<=J<=32
 base=arg.base.resolve();proj=arg.projector.resolve();grid=arg.grid.resolve();X=runpy.run_path(str(base/'verify.py'));run,sha=X['run'],X['sha'];make=runpy.run_path(str(base/'material.py'))['make'];inertia=runpy.run_path(str(base/'rnk.py'))['inertia'];P=runpy.run_path(str(proj/'exact.py'))['projector'];G=runpy.run_path(str(grid/'verify.py'));literal,dual=G['literal'],G['dual']
 manifest=json.loads((H/'manifest.json').read_text());data=lzma.decompress(base64.b64decode(b''.join(p.read_bytes().strip()for p in sorted(H.glob('prices*.b64'))),validate=True));assert hashlib.sha256(data).hexdigest()==manifest['sha256'];raw=json.loads(data);D={tuple(t):y for t,y in raw};assert len(raw)==len(D)
 with tempfile.TemporaryDirectory()as td:
  t=Path(td);cxx=os.environ.get('CXX','g++')
  for nm in ('atlas','wires','canon'):subprocess.run([cxx,'-O3','-std=c++17',str(base/(nm+'.cpp')),'-o',str(t/nm)],check=True)
  header,mark,_=(base/'rights.cpp').read_text().partition('int main(int ac,');assert mark;(t/'panel_6.inc').write_text(header)
  for nm in ('proj.hpp','xcols.hpp','active.cpp','prism.cpp','gridclose.cpp','gridext.cpp'):shutil.copyfile(grid/nm,t/nm)
  for nm in ('active','prism','gridclose','gridext'):subprocess.run([cxx,'-O3','-std=c++17','-I',str(base),str(t/(nm+'.cpp')),'-o',str(t/nm)],check=True)
  run([t/'atlas'],t/'a');run([t/'wires','save'],t/'w',t/'a');run([t/'canon','save'],t/'c',t/'w')
  assert sha(t/'a')=='fd37e8ba42f6de552b3646a21cb4adc425056d882730c4248361c3c3e1553567' and sha(t/'w')=='6c00ef49fec46633ad26455eeb5aa81fbdc4b355b017a8c0d1d982f86bc20ca7'
  run([t/'active'],t/'active.dat',t/'c');run([t/'prism'],t/'high',t/'active.dat');outs=[(t/f'in{i}').open('w')for i in range(J)];n0=0
  with (t/'high').open()as fi:
   for l in fi:
    if l.split()[6]=='4':outs[n0%J].write(l);n0+=1
  for q in outs:q.close()
  assert n0==121273
  def job(i):
   z=t/f'extended{i}';q=t/f'tested{i}';run([t/'gridclose','all'],z,t/f'in{i}');run([t/'gridext'],q,z);st=Counter();R=set()
   with z.open()as f,q.open()as g:
    while True:
     a=f.readline();b=g.readline();assert bool(a)==bool(b)
     if not a:break
     b=list(map(int,b.split()));assert len(b)==11;st[b[7],b[8]]+=1
     if b[8]==2:
      aa=tuple(map(int,a.split()));assert list(aa[:7])==b[:7] and aa not in R;R.add(aa)
   print('shard',i,'four-grid extensions',sum(st.values()),'surviving exterior-count stage',len(R),flush=True);return st,R
  count=Counter();remain=set()
  with ThreadPoolExecutor(max_workers=J)as pool:
   for st,R in pool.map(job,range(J)):count.update(st);assert not(remain&R);remain.update(R)
  assert sorted([r,q,k]for(r,q),k in count.items())==manifest['census'];assert D.keys()==remain
  pos=[];neg=0;cc=0;minprice=None
  for s in sorted(remain):
   a=literal(make,s);n=len(a);ranks=[inertia([[w*(i==j)+g*(row>>j&1)+h for j in range(n)]for i,row in enumerate(a)])for w,g,h in [(27,-9,1),(44,11,-2)]]
   if ranks[0]<0 or ranks[0]>44 or ranks[1]<0 or ranks[1]>54:assert D.pop(s)==['whole',*ranks];neg+=1
   else:pos.append(s)
  (t/'pos').write_text(''.join(' '.join(map(str,s))+'\n' for s in pos));run([t/'gridext','columns'],t/'masks',t/'pos')
  with (t/'masks').open()as f:
   for s in pos:
    n,*m=map(int,f.readline().split());assert n==len(m)==len(set(m));a=literal(make,s);k,_=P(a,False);g,_=P(a,True);rows=[x for x in m if k(x)[0]>=0 and g(x)[0]>=0];y=D.pop(s)
    if not rows:assert y==['no_columns'];continue
    gap=dual(a,rows,y);cc+=len(rows);minprice=gap if minprice is None else min(gap,minprice)
   assert not f.readline()
  assert not D;print('PASS: all exactly-four-prism double 121 edges with four complete indicated grids excluded. Exterior survivors',len(remain),'whole-inertia failures',neg,'exact final mask columns',cc,'min strict gap',minprice,flush=True)
if __name__=='__main__':main()
