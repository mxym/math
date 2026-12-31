from pathlib import Path
import argparse,concurrent.futures as cf,subprocess as sp,tempfile,collections,hashlib,os,sys,json
H=Path(__file__).resolve().parent
def run(cmd,src=None,dst=None):
 with open(src or os.devnull,'rb') as r,open(dst or os.devnull,'wb') as w:
  return sp.run(cmd,stdin=r,stdout=w,stderr=sp.PIPE,check=True).stderr.decode().strip()
def nums(x):
 t=x.split();assert t[0]=='END';return list(map(int,t[1:]))
def add(rows):
 assert rows
 return [sum(a[i] for a in rows) for i in range(len(rows[0]))]
def piece(task):
 sec,j,raw=task;key=f'{sec}-{j:02d}';p=key+'.input';k=key+'.boards';o=key+'.open';Path(p).write_bytes(raw)
 if sec=='mixed':v=nums(run(['./complete41','show'],p,k));n0=v[-1];drv='hybrid41'
 else:
  z=[list(map(int,s.split())) for s in run(['./bbfast','show'],p,k).splitlines()];assert len(z)==len(raw.splitlines())
  for t,l in zip(z,raw.splitlines()):assert t[:2]==list(map(int,l.split(None,2)[:2]))
  v=[len(z),sum(x[2] for x in z),sum(x[3] for x in z)];n0=v[-1];drv='hybridA'
 y=nums(run(['./'+drv,'5000' if sec!='mixed' else '3000'],k,o))
 assert n0==y[0] and y[1]==y[-2]==y[-1]==0 and not Path(o).stat().st_size
 Path(k).unlink();Path(o).unlink();Path(p).unlink()
 digest=hashlib.sha256(raw).hexdigest()
 expected={a[0]:a[1:] for a in map(json.loads,(H/'shards.jsonl').read_text().splitlines())}
 assert len(expected)==192 and [digest,v,y[:3]]==expected[key],key
 print('SHARD',key,digest,v,y[:3],flush=True)
 return sec,j,v,y
def verify(U,sectors,lo,hi,jobs):
 sys.path.insert(0,str(U));from gframes import canon,graph
 from bbtype import getsig
 from canonbl import read
 from prep39 import prepare
 assert hashlib.sha256((U/'hybrid40.cpp').read_bytes()).hexdigest()=='2d3602b235341d8c69eba50452094c93b045eacf31575431bbdebdc7d9a8b5e5'
 src=(U/'hybrid40.cpp').read_text();assert src.count('assert(n==40)')==1
 Path('hybrid41.cpp').write_text(src.replace('assert(n==40)','assert(n==41)'))
 fs=[('general',U)]+([('pairs',H),('complete41',H),('hybrid41',Path.cwd())] if 'mixed' in sectors else [])+([('bbfast',H),('hybridA',H)] if sectors-{'mixed'} else [])
 for f,F in fs:run(['g++','-O3','-std=c++17',str(F/(f+'.cpp')),'-o',f])
 assert run(['./general','0','330','2'],dst='g2.rows')=='e=2 RANGE 0 330: 415800 19742 788193 15700 15606'
 frames=canon(2);assert len(frames)==2600;bank={s:[] for s in sectors};ct=0
 for i,f in enumerate(frames):
  if max(graph(f)[21:,21:].sum(axis=1))>1:continue
  ct+=1;h,_=getsig(f)
  if max(h[:4])>2:continue
  for z,t in enumerate(read(i,' '.join(map(str,f)))):
   assert t[0]==i and t[12]==len(t[13:]);ll=t[13:];assert sum(m.bit_count()*(m.bit_count()-1)//2 for m in ll)<=3
   assert max(collections.Counter(ll).values(),default=0)<=2
   reps=[m for m,n in collections.Counter(ll).items() if n==2];assert len(reps)<=1
   sec='pure' if not ll else 'mixed' if reps and (reps[0]&15).bit_count()==1 else 'iso' if reps and not reps[0]&15 else None
   if sec not in sectors:continue
   for r in prepare(f,[t]):
    assert r[:2]==(0,i)
    line=(' '.join(map(str,(z,*r[1:])))+'\n').encode()
    bank[sec].append((sum(m.bit_count()==1 for m in t[1:12]),i,z,line))
 assert ct==2591;expected={'pure':438,'iso':2250,'mixed':2092};tasks=[]
 for sec,arr in sorted(bank.items()):
  print('SOURCE',sec,len(arr),flush=True);assert len(arr)==expected[sec];arr.sort()
  lines=[u[-1] for u in arr]
  if sec=='mixed':
   Path('mixed.source').write_bytes(b''.join(lines));p=nums(run(['./pairs','show'],'mixed.source','mixed.rows'));assert p==[2092,0,0,23722,0,1429,1429];lines=Path('mixed.rows').read_bytes().splitlines(True)
  for j in range(lo,hi):tasks.append((sec,j,b''.join(lines[j::64])))
 with cf.ThreadPoolExecutor(jobs) as pool:out=list(pool.map(piece,tasks))
 records=json.loads((H/'totals.json').read_text())
 if lo!=0 or hi!=64:print('PASS: specified shard range only',sorted(sectors),lo,hi);return
 for sec in sorted(sectors):
  rr=[(v,y) for k,j,v,y in out if k==sec];v,y=map(add,zip(*rr));print('TOTAL',sec,v,y,flush=True)
  assert [v,y[:3]]==records[sec] and y[-2:]==[0,0]
 print('PASS full requested sectors',sorted(sectors))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--upstream',type=Path,default=H.parent/'2027-01-01-three-shores-two-blind-caps');p.add_argument('--jobs',type=int,default=1);p.add_argument('--sector',choices=['all','mixed','iso','pure'],default='all');p.add_argument('--lo',type=int,default=0);p.add_argument('--hi',type=int,default=64);a=p.parse_args();assert 0<=a.lo<a.hi<=64 and a.jobs>=1
 U=a.upstream.resolve();sec={'mixed','iso','pure'} if a.sector=='all' else {a.sector}
 with tempfile.TemporaryDirectory() as tmp:
  os.chdir(tmp);run([sys.executable,'-IB',str(U/'orbits.py')]);verify(U,sec,a.lo,a.hi,a.jobs)

