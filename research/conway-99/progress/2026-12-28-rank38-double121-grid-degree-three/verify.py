"""Census of a doubled centered edge when four specified wing rectangles close."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import argparse,os,runpy,shutil,subprocess,tempfile,json
H=Path(__file__).resolve().parent
def main():
 p=argparse.ArgumentParser()
 for nm,df in [('base','2026-12-28-double121-real-rank-at-least-36'),('grid','2026-12-28-rank38-double121-six-grids')]:p.add_argument('--'+nm,type=Path,default=H.parent/df)
 p.add_argument('--jobs',type=int,default=1);p.add_argument('--expect',type=Path)
 a=p.parse_args();J=a.jobs;base=a.base.resolve();grid=a.grid.resolve();assert 1<=J<=32
 X=runpy.run_path(str(base/'verify.py'));run,sha=X['run'],X['sha'];tail=runpy.run_path(str(H/'range.py'))['tail'];ine=runpy.run_path(str(base/'rnk.py'))['inertia']
 with tempfile.TemporaryDirectory()as td:
  t=Path(td);cxx=os.environ.get('CXX','g++')
  for nm in ('atlas','wires','canon'):subprocess.run([cxx,'-O3','-std=c++17',str(base/(nm+'.cpp')),'-o',str(t/nm)],check=True)
  header,mark,_=(base/'rights.cpp').read_text().partition('int main(int ac,');assert mark;(t/'panel_6.inc').write_text(header)
  header,mark,_=(grid/'gridext.cpp').read_text().partition('int main(');assert mark;(t/'gridextlib.hpp').write_text(header)
  for nm in ('proj.hpp','xcols.hpp','active.cpp','prism.cpp','gridext.cpp'):shutil.copyfile(grid/nm,t/nm)
  for nm in ('choose4.cpp','s51.cpp'):shutil.copyfile(H/nm,t/nm)
  for nm in ('active','prism','gridext','choose4','s51'):subprocess.run([cxx,'-O3','-std=c++17','-I',str(base),str(t/(nm+'.cpp')),'-o',str(t/nm)],check=True)
  run([t/'atlas'],t/'a');run([t/'wires','save'],t/'w',t/'a');run([t/'canon','save'],t/'c',t/'w')
  assert sha(t/'a')=='fd37e8ba42f6de552b3646a21cb4adc425056d882730c4248361c3c3e1553567' and sha(t/'w')=='6c00ef49fec46633ad26455eeb5aa81fbdc4b355b017a8c0d1d982f86bc20ca7'
  run([t/'active'],t/'r',t/'c');run([t/'prism'],t/'h',t/'r')
  for z in ('a','w','c','r'): (t/z).unlink()
  outs=[(t/f'in{i}').open('w')for i in range(J)];ori=Counter()
  with (t/'h').open()as f:
   for l in f:
    b=int(l.split()[6])
    if b==6:outs[(ori[4]+ori[6])%J].write(l);ori[b]+=1
  for f in outs:f.close()
  assert ori=={6:52583}
  def job(i):
   zz=t/f'rows{i}'; row=t/f'test{i}';qz=t/f'op{i}';block=t/f'old{i}'
   run([t/'choose4'],zz,t/f'in{i}');run([t/'gridext'],row,zz);stat=Counter();ct=0
   with zz.open()as fi,row.open()as re,qz.open('w')as out:
    while True:
     z=fi.readline();q=re.readline();assert bool(z)==bool(q)
     if not z:break
     q=list(map(int,q.split()));assert len(q)==11;stat[q[7],q[8]]+=1
     if q[8]==2:assert q[:7]==list(map(int,z.split()[:7]));out.write(z);ct+=1
   zz.unlink();row.unlink();run([t/'s51'],block,qz);s=[0]*7
   hard=t/f'hard{i}';total=0;stats=Counter();ncols=0
   with block.open()as f,qz.open()as inp,hard.open('w')as save:
    for l in inp:
     r=list(map(int,f.readline().split()));assert len(r)==8 and r[0]==int(l.split()[0])
     if r[6]:save.write(l);total+=r[6]
     for j,v in enumerate(r[1:]):s[j]+=v
    assert not f.readline()
   fin=t/f'last{i}';run([t/'s51','emit'],fin,hard);got=0
   with fin.open()as f:
    for line in f:
     old,cols=line.split('|');aa=list(map(int,old.split()));qq=list(map(int,cols.split()));k,w=tail(aa,qq,ine);stats[k]+=1;ncols+=w;got+=1
   assert total==got
   print('shard',i,'47 panels',sum(stat.values()),'after old quotas',ct,'51 panels',s[3],'final real cases',total,'surviving exterior masks',ncols,flush=True);return stat,s,stats,ncols
  C=Counter();ss=[0]*7;E=Counter();tot=0
  with ThreadPoolExecutor(max_workers=J)as ex:
   for c,s,e,nn in ex.map(job,range(J)):C.update(c);ss=[q+w for q,w in zip(ss,s)];E.update(e);tot+=nn
  found={'census':sorted([r,h,k]for(r,h),k in C.items()),'terminal':ss,'last':dict(E),'columns':tot}
  print('ALL',json.dumps(found,separators=(',',':')),flush=True);assert sum(E.values())==ss[5]
  assert json.loads((a.expect or H/'manifest.json').read_text())==found
  print('PASS: no four genuine grids on a triangle with a doubly centered 121 edge and mod-7 rank at most 38.',flush=True)
if __name__=='__main__':main()
