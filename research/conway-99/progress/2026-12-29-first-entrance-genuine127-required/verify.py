"""Clean independent two-ended square search. Does not interpret missing/interrupted output as exclusion."""
from pathlib import Path
from itertools import islice
import os,hashlib,subprocess,tempfile,argparse,runpy
D0=runpy.run_path(str(Path(__file__).resolve().with_name('_domain.py')));digest,call,H39,H0=[D0[k] for k in ('digest','call','H39','H0')]
H=Path(__file__).resolve().parent
def process(B,grp,w,without_probe=False):
 def run(n,args,rows):
  a=subprocess.run([str(B/n),*map(str,args)],input=rows,stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True)
  return a.stdout
 def keys(n,raw,mark,start):
  m=len(raw.splitlines());assert m
  z=run(n,[m],raw).splitlines()
  assert any(x.startswith(b'sample rows ') and x.endswith(f' across {m}'.encode())for x in z)
  result=set(b' '.join(s.split()[start:start+5])for s in z if s.startswith(mark))
  assert result<=set(raw.splitlines())
  return [s for s in raw.splitlines()if s in result]
 def payload(a):return b''.join(s+b'\n'for s in a)
 k=keys('mainpass',payload(grp),b'candidate ',1);mid=[];joined=remain=0
 for offset in range(0,len(k),4):
  sub=k[offset:offset+4];possible=sub if without_probe else keys('probe',payload(sub),b'board ',2)
  if not possible:continue
  res=keys('spill9',payload(possible),b'board ',2);mid.extend(res)
  for field in res:
   for side in (0,1):
    a=run('bothS',[1,0,side],field+b'\n');assert any(x.startswith(b'sample rows ')and x.endswith(b' across 1')for x in a.splitlines())
    (w/str(side)).write_bytes(a)
   z=run('sameS',[w/'0',w/'1'],None).splitlines();t=z[-1].split()
   assert t[0]==b'split' and len(t)==10 and len(z)-1==int(t[8])+int(t[9])
   joined+=sum(map(int,t[3:]));remain+=len(z)-1
   if len(z)>1:print('unresolved key',field.decode(),len(z)-1,flush=True)
 return len(grp),len(k),len(mid),joined,remain
def main():
 ap=argparse.ArgumentParser()
 ap.add_argument('--domain',type=Path);ap.add_argument('--gram',type=Path);ap.add_argument('--upstream',type=Path,default=H.parent/'2026-12-29-no127-five-clean-square-cap4')
 ap.add_argument('--interval',nargs=2,type=int,default=[0,454414]);ap.add_argument('--binsize',type=int,default=1000)
 ap.add_argument('--without-probe',action='store_true',help='disable independent row-domain screen to stress the physical two-ended join');ap.add_argument('--literal',action='store_true',help='check every labeled chart in interval rather than one verified representative per orbit')
 a=ap.parse_args();lo,hi=a.interval;assert 0<=lo<hi<=454414 and a.binsize>=1
 with tempfile.TemporaryDirectory()as td:
  w=Path(td)
  def build(root,name):
   e=w/name;subprocess.run([os.getenv('CXX','g++'),'-O3','-std=c++17',str(root/(name+'.cpp')),'-o',str(e)],check=True);return e
  if a.domain:dom=a.domain
  else:
   gram=a.gram
   if not gram:
    src=Path(os.devnull)
    for name,args,sha in [('atlas',[],'fd37e8ba42f6de552b3646a21cb4adc425056d882730c4248361c3c3e1553567'),('wires',['save'],'6c00ef49fec46633ad26455eeb5aa81fbdc4b355b017a8c0d1d982f86bc20ca7'),('gram',['0','100000','save'],H39)]:
     p=w/(name+'.txt');ex=build(a.upstream,name)
     with src.open('rb')as f,p.open('wb')as g:subprocess.run([str(ex),*args],stdin=f,stdout=g,check=True)
     assert digest(p)==sha;src=p
    runpy.run_path(str(a.upstream/'audit.py'))['check'](w/'wires.txt');gram=src
   assert digest(gram)==H39;dom=w/'domain';ex=build(a.upstream,'necessaryPair')
   with gram.open('rb')as f,dom.open('wb')as g:
    for x in range(0,1389170,10000):
     n=min(10000,1389170-x);r=b''.join(islice(f,n));assert len(r.splitlines())==n;g.write(call(ex,r,'pair'))
    assert not f.read()
  assert digest(dom)==H0
  for n in ('mainpass','probe','spill9','bothS','sameS'):build(H,n)
  picks=None
  if not a.literal:
   import base64,zlib
   orb=w/'orbits.txt'; ex=build(H,'iso')
   with dom.open('rb')as src,orb.open('wb')as f:subprocess.run([str(ex)],stdin=src,stdout=f,check=True)
   assert digest(orb)=='5f9be35b983d2e7129b732cf26d8899fcfde8f705e47ff30f3ece929eb8ba545'
   subprocess.run([str(build(H,'checkslots')),str(dom),str(orb)],check=True)
   R=[int(l.split()[0])for l in orb.read_text().splitlines()]
   mask=zlib.decompress(base64.b64decode((H/'representatives.zb64').read_bytes()))
   assert len(mask)==(len(R)+7)//8 and (not len(R)%8 or mask[-1]>>(len(R)%8)==0)
   picks={i for i in range(len(R))if mask[i//8]>>(i%8)&1}
   assert len(R)==454414 and len(picks)==334233==len(set(R)) and picks==set(R) and {R[i]for i in picks}==set(R)
  cum=[0]*5
  with dom.open('rb')as f:
   for _ in range(lo):next(f)
   for i in range(lo,hi,a.binsize):
    n=min(a.binsize,hi-i);rows=[x.rstrip(b'\n')for x in islice(f,n)];assert len(rows)==len(set(rows))==n
    if picks is not None:rows=[r for j,r in enumerate(rows,i)if j in picks]
    v=process(w,rows,w,a.without_probe)if rows else [0]*5;cum=[a+b for a,b in zip(cum,v)];print('block',i,i+n,v,'total',cum,flush=True)
  assert cum[0]==(hi-lo if picks is None else sum(lo<=v<hi for v in picks)) and not cum[-1]
  print('PASS certificate interval',lo,hi,cum)
if __name__=='__main__':main()
