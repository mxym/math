"""Exact complete source rebuild and batched cold replay of the final two-edge domain."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from collections import Counter
import argparse,sys,os,hashlib,subprocess,tempfile,json
H=Path(__file__).resolve().parent
sha=lambda b:hashlib.sha256(b).hexdigest()
p=argparse.ArgumentParser();p.add_argument('--upstream',type=Path,default=H.parent/'2027-01-01-three-shores-two-blind-caps');p.add_argument('--jobs',type=int,default=1);p.add_argument('--level',type=int,choices=(0,2,3),default=0);p.add_argument('--lo',type=int,default=0);p.add_argument('--hi',type=int,default=128);p.add_argument('--record',type=Path)
a=p.parse_args();U=a.upstream.resolve();assert 0<=a.lo<a.hi<=128 and a.jobs>0
if a.record:a.record=a.record.resolve();a.record.mkdir(parents=True,exist_ok=True)
sys.path.insert(0,str(U));from gframes import canon,graph
from bbtype import getsig
from canonbl import read
from prep39 import prepare
def direct(cmd,inp=None,out=None):
 with open(inp or os.devnull,'rb') as fi,open(out or os.devnull,'wb') as fo:return subprocess.run(list(map(str,cmd)),stdin=fi,stdout=fo,stderr=subprocess.PIPE,check=True).stderr
def work(args):
 m,j,k,rows,entry=args;pref=f'{m}-{j:03d}-{k}';s=Path(pref+'.in');d=Path(pref+'.cores');e=Path(pref+'.unknown');source=b''.join(rows);s.write_bytes(source)
 assert len(rows)==entry[2] and sha(source)==entry[3]
 engine=['bbfast',None,'dueflow','bbanchor'][k];ext='hybridpath' if k==3 else 'hybridA'
 rst=direct(['./'+engine,'show'],s,d);rr=[list(map(int,r.split())) for r in rst.splitlines()]
 assert sha(rst)==entry[4] and [r[:2] for r in rr]==[list(map(int,b.split(None,2)[:2])) for b in rows]
 assert [sum(r[x] for r in rr) for x in (2,3)]==entry[5:]
 out=direct(['./'+ext,'6000' if k else '3000'],d,e).split();assert out.pop(0)==b'END';q=list(map(int,out));assert q[0]==entry[6] and q[1]==q[-2]==q[-1]==0 and e.stat().st_size==0,'Unresolved, not an exclusion'
 summary=[m,j,k,len(rows),entry[5],entry[6],q[1],q[2],q[-2],q[-1]];print('SHARD',*summary,flush=True)
 if a.record:
  fn=a.record/(pref+'.json');tmp=fn.with_suffix('.tmp');tmp.write_text(json.dumps([entry,summary])+'\n');tmp.replace(fn)
 s.unlink();d.unlink();e.unlink();return summary
with tempfile.TemporaryDirectory() as td:
 os.chdir(td);direct([sys.executable,'-IB',U/'orbits.py'])
 for n,p in [('general',U)]+[(s,H) for s in ('bbfast','dueflow','bbanchor','hybridA','hybridpath')]:
  direct(['g++','-O3','-std=c++17',p/(n+'.cpp'),'-o',n])
 assert direct(['./general','0','330','2'],out='g2.rows').decode().strip()=='e=2 RANGE 0 330: 415800 19742 788193 15700 15606'
 fs=canon(2);assert len(fs)==2600;rows={2:{},3:{}};c=Counter()
 for i,f in enumerate(fs):
  if max(graph(f)[21:,21:].sum(axis=1))>1:continue
  h,_=getsig(f)
  if max(h[:4])>2 or h[:4].count(2)>=2:continue
  for r in prepare(f,read(i,' '.join(map(str,f)))):
   ll=r[60:];m=len(ll);q=sum(bool(s&15) for s in ll)
   if not m or len(set(ll))!=m or any(s.bit_count()!=2 or (s&15).bit_count()>1 for s in ll) or any(((int(x)>>21)&15).bit_count()>2 for x in r[37:48]):continue
   c[m,q]+=1
   if m>1 and q:
    k=r[:2];assert k not in rows[m];rows[m][k]=(' '.join(map(str,r))+'\n').encode()
 assert c=={(1,0):1046,(1,1):2426,(2,0):903,(2,1):5652,(2,2):6311,(3,0):111,(3,1):2527,(3,2):7532,(3,3):4493}
 todo=[]
 for m in (2,3):
  if a.level and a.level!=m:continue
  bank=sorted(rows[m].values(),key=lambda b:tuple(map(int,b.split(None,2)[:2]))[::-1]);fst=list(map(int,(H/f'fast{m}.txt').read_text().split()));reg=[json.loads(l) for l in (H/f'register{m}.jsonl').read_text().splitlines()]
  assert len(bank)==(11963 if m==2 else 14552) and fst==sorted(set(fst)) and all(0<=i<len(bank) for i in fst)
  assert [(x[0],x[1]) for x in reg]==[(j,k) for j in range(128) for k in (0,m)];fast=set(fst)
  for j,k,rec in ((l[0],l[1],l) for l in reg):
   b=[bank[i] for i in range(j,len(bank),128) if (i in fast)==(k==0)]
   assert len(b)==rec[2] and sha(b''.join(b))==rec[3]
   if a.lo<=j<a.hi:todo.append((m,j,k,b,rec))
 with ThreadPoolExecutor(a.jobs) as ex:logs=list(ex.map(work,todo))
 for m in sorted({r[0] for r in logs}):
  z=[r[3:] for r in logs if r[0]==m];t=[sum(xs) for xs in zip(*z)];print('TOTAL',m,a.lo,a.hi,t,flush=True)
  if a.lo==0 and a.hi==128:assert t[0]==len(rows[m]) and t[3]==t[-1]==t[-2]==0
print('EXIT all requested shards precisely covered; a partial shard range never certifies an entire layer.')

