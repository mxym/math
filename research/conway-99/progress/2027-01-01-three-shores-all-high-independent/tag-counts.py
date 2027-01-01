from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import argparse,hashlib,tempfile,subprocess,os,sys,itertools,collections,json
H=Path(__file__).resolve().parent
def run(a,source=None,output=None):
 with open(source or os.devnull,'rb') as fi,open(output or os.devnull,'wb') as fo:
  return subprocess.run(a,stdin=fi,stdout=fo,stderr=subprocess.PIPE,check=True).stderr.decode()
def piece(item):
 j,n,l,record=item; prefix=f'{j}-{n:03d}';fn=Path(prefix+'.in');k=Path(prefix+'.cores');o=Path(prefix+'.possible');raw=b''.join(l);fn.write_bytes(raw)
 rows=[list(map(int,q.split())) for q in run(['./bbanchor','show'],fn,k).splitlines()]
 assert [tuple(x[:2]) for x in rows]==[tuple(map(int,s.split(None,2)[:2])) for s in l]
 log=run(['./hybridpath','12000'],k,o).split();assert log.pop(0)=='END';z=list(map(int,log));assert sum(x[-1] for x in rows)==z[0]
 if not o.stat().st_size and z[1]==z[-1]==z[-2]==0:ok=1
 else:ok=0
 v=[len(rows),sum(a[2] for a in rows),z[0],z[1],z[2],z[-2],z[-1]];print('SHARD',j,n,hashlib.sha256(raw).hexdigest(),v,'PASS' if ok else 'OPEN',flush=True)
 assert ok,'Open/undecided is not an exclusion'
 if record:
  rec=record/(prefix+'.json');tmp=rec.with_suffix('.tmp');tmp.write_text(json.dumps([j,n,len(l),hashlib.sha256(raw).hexdigest(),v])+'\n');tmp.replace(rec)
 k.unlink();fn.unlink();o.unlink()
 return j,n,v
def runjob(U,args):
 sys.path.insert(0,str(U));from gframes import canon,graph
 from bbtype import getsig
 from canonbl import read
 from prep39 import prepare
 run([sys.executable,'-IB',str(U/'orbits.py')])
 for name,path in [('general',U),('bbanchor',H),('hybridpath',H)]:run(['g++','-std=c++17','-O3',str(path/(name+'.cpp')),'-o',name])
 assert run(['./general','0','330','2'],output='g2.rows').strip()=='e=2 RANGE 0 330: 415800 19742 788193 15700 15606'
 groups=collections.defaultdict(list);frames=canon(2);assert len(frames)==2600;stat=collections.Counter()
 for i,f in enumerate(frames):
  if max(graph(f)[21:,21:].sum(axis=1))>1:continue
  h,_=getsig(f)
  if max(h[:4])>2 or h[:4].count(2)>=2:continue
  for z,t in enumerate(read(i,' '.join(map(str,f)))):
   B=t[1:12];ll=t[13:]
   if not ll or len(ll)!=len(set(ll)) or any(m.bit_count()!=2 or (m&15).bit_count()>1 for m in ll) or any((b&15).bit_count()>2 for b in B):continue
   for r in prepare(f,[t]):
    assert r[:2]==(0,i);s=len(ll);q=sum(bool(m&15) for m in ll);stat[s,q]+=1
    if s!=1 and q:continue
    if args.level and args.level!=s or args.mixed=='yes' and not q or args.mixed=='no' and q:continue
    groups[s].append((' '.join(map(str,(z,*r[1:])))+'\n').encode())
 assert stat=={(1,0):1046,(1,1):2426,(2,0):903,(2,1):5652,(2,2):6311,(3,0):111,(3,1):2527,(3,2):7532,(3,3):4493}
 print('SOURCE',dict(sorted(stat.items())),flush=True)
 tasks=[(s,j,l[j::args.shards],args.record) for s,l in sorted(groups.items()) for j in range(args.lo,args.hi)]
 with ThreadPoolExecutor(args.jobs) as ex:r=list(ex.map(piece,tasks))
 for s,l in groups.items():
  v=[c for t,j,c in r if s==t];n=[sum(col) for col in zip(*v)];print('TOTAL',s,n,flush=True)
  if args.lo==0 and args.hi==args.shards:assert n[0]==len(l) and n[3]==n[-1]==n[-2]==0
 print('PASS requested intersection only',args.level,args.mixed,args.lo,args.hi,args.shards)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--upstream',type=Path,default=H.parent/'2027-01-01-three-shores-two-blind-caps');p.add_argument('--record',type=Path);p.add_argument('--jobs',type=int,default=1);p.add_argument('--shards',type=int,default=64);p.add_argument('--lo',type=int,default=0);p.add_argument('--hi',type=int);p.add_argument('--level',type=int,choices=range(4),default=0);p.add_argument('--mixed',choices=['both','yes','no'],default='both');a=p.parse_args();a.hi=a.hi if a.hi is not None else a.shards;assert a.jobs>=1 and 0<=a.lo<a.hi<=a.shards;U=a.upstream.resolve()
 if a.record:a.record=a.record.resolve();a.record.mkdir(parents=True,exist_ok=True)
 with tempfile.TemporaryDirectory() as tmp:os.chdir(tmp);runjob(U,a)

