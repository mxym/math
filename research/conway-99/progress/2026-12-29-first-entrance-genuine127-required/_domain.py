"""Replay the charged-field three-square obstruction, optionally in disjoint full-domain intervals."""
from pathlib import Path
from itertools import islice
import os,argparse,tempfile,subprocess,hashlib,runpy
H=Path(__file__).resolve().parent
H39='7790282ab7eb0ea0baf7e7ef6a570ec7589038a1f698265c92f01922223aa0eb'
H0='5f578af4c722de352592de6b69557799b2e6c72feea42b409f8881921272ba29'
def digest(p):
 h=hashlib.sha256()
 with open(p,'rb')as f:
  for s in iter(lambda:f.read(1<<20),b''):h.update(s)
 return h.hexdigest()
def call(exe,data,typ):
 n=len(data.splitlines())
 if not n:return b''
 a=subprocess.run([str(exe),str(n)],input=data,stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True)
 v=a.stdout.splitlines();assert a.stderr.splitlines()[-1]==f'total {n} {typ} boards {len(v)}'.encode()
 assert len(set(v))==len(v) and set(v)<=set(data.splitlines());return a.stdout
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--upstream',type=Path,default=H.parent/'2026-12-29-no127-five-clean-square-cap4')
 g=ap.add_mutually_exclusive_group();g.add_argument('--gram',type=Path);g.add_argument('--domain',type=Path)
 ap.add_argument('--interval',type=int,nargs=2,metavar=('LO','HI'),default=(0,454414))
 a=ap.parse_args();lo,hi=a.interval;assert 0<=lo<hi<=454414
 with tempfile.TemporaryDirectory()as td:
  d=Path(td)
  def build(root,name):
   e=d/name;subprocess.run([os.getenv('CXX','g++'),'-std=c++17','-O3',str((root/(name+'.cpp')).resolve()),'-o',str(e)],check=True);return e
  if a.domain:dom=a.domain
  else:
   if a.gram:gram=a.gram
   else:
    src=Path(os.devnull)
    for nm,args,sha in [('atlas',[],'fd37e8ba42f6de552b3646a21cb4adc425056d882730c4248361c3c3e1553567'),('wires',['save'],'6c00ef49fec46633ad26455eeb5aa81fbdc4b355b017a8c0d1d982f86bc20ca7'),('gram',['0','100000','save'],H39)]:
     dst=d/(nm+'.txt');e=build(a.upstream,nm)
     with src.open('rb')as f,dst.open('wb')as out:subprocess.run([str(e),*args],stdin=f,stdout=out,check=True)
     assert digest(dst)==sha;src=dst
    runpy.run_path(str(a.upstream/'audit.py'))['check'](d/'wires.txt');gram=src
   assert digest(gram)==H39;dom=d/'domain0';e=build(a.upstream,'necessaryPair')
   with gram.open('rb')as f,dom.open('wb')as out:
    for i in range(0,1389170,10000):
     inp=b''.join(islice(f,min(10000,1389170-i)));assert len(inp.splitlines())==min(10000,1389170-i);out.write(call(e,inp,'pair'))
    assert not f.read()
  assert digest(dom)==H0
  progs=[build(H,n)for n in ('threeLite','threeTG','threeS')]
  result=[hashlib.sha256()for _ in progs];cts=[0,0,0]
  with dom.open('rb')as f:
   for _ in range(lo):next(f)
   for i in range(lo,hi,5000):
    inp=b''.join(islice(f,min(5000,hi-i)));assert len(inp.splitlines())==min(5000,hi-i)
    for k,e in enumerate(progs):
     inp=call(e,inp,'triple');result[k].update(inp);cts[k]+=len(inp.splitlines())
    assert not inp,'unresolved triple; not a certificate';print(i,min(i+5000,hi),*cts,flush=True)
  out=[(n,r.hexdigest())for n,r in zip(cts,result)]
  if (lo,hi)==(0,454414):
   expect=[(int(l.split()[0]),l.split()[1])for l in(H/'outputs.sha256').read_text().splitlines()];assert out==expect
  print('PASS',lo,hi,out)
if __name__=='__main__':main()
