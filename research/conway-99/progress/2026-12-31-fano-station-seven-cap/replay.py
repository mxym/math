"""An exhaustive domain check; process exit, counts and retained cases are independent of timing."""
from pathlib import Path as P
import tempfile,sys,subprocess as sp,hashlib,json
from itertools import islice
if not __debug__: raise ValueError('do not disable assertions')
p=P(__file__).resolve().parent
def run(a,data=None):
 q=sp.run(a,input=data,capture_output=True,check=True)
 return q.stdout,q.stderr.decode()
def worker(d,n):
 a,_=run([sys.executable,'-IB',str(p/'stems.py'),str(n)])
 assert len(a.splitlines())=={3:27,4:187,5:492,6:353}[n] and len(set(a.splitlines()))==len(a.splitlines())
 # Stream physical extensions (no huge intermediate report). Any C++ failure aborts both replays.
 with tempfile.TemporaryFile()as f,tempfile.TemporaryFile()as e,tempfile.TemporaryFile()as e2:
  q=sp.Popen([d/'extend'],stdin=sp.PIPE,stdout=sp.PIPE,stderr=e)
  r=sp.Popen([d/'key'],stdin=q.stdout,stdout=f,stderr=e2);q.stdout.close();q.stdin.write(a);q.stdin.close()
  assert q.wait()==0 and r.wait()==0;e.seek(0);e2.seek(0)
  roots=e.read().decode().splitlines(); assert len(roots)==len(a.splitlines()) and all(x.startswith('ROW ')for x in roots)
  log=e2.read().decode().split();assert log[0::2]==['ROWS','CANON'];raw,can=map(int,log[1::2]);print(n,'pencils',len(roots),'raw',raw,'keys',can,flush=True)
  f.seek(0);tot=[0]*6; H=hashlib.sha256()
  for j in range(0,can,1500):
   B=b''.join(islice(f,1500));k=len(B.splitlines());assert k==min(1500,can-j)
   H.update(B);tot[0]+=k
   for i,(name,args)in enumerate([('signs',[]),('quick',[170]),('rows',[3000,5000]),('blind',[200000,5000]),('last',[400000,10000])],1):
    bb,v=run([str(d/name)]+list(map(str,args)),B);v=v.splitlines()[-1].split();assert v[0]=='FINAL' and int(v[1])==k
    k=len(bb.splitlines());assert k==int(v[3] if name=='signs' else v[2]);tot[i]+=k;B=bb
   if k: raise AssertionError(('retained physical charts',n,j,k,B[:4000]))
  assert not f.read() and tot[0]==can;print(n,'keys/signed/quick/rows/blind/final',tot,'keySHA',H.hexdigest(),flush=True)
  return(tot,raw,H.hexdigest())
if __name__=='__main__':
 argv=list(map(int,sys.argv[1:])) or [6,5,4,3]
 if len(argv)!=len(set(argv)) or set(argv)-{3,4,5,6}:raise ValueError
 with tempfile.TemporaryDirectory()as td:
  d=P(td)
  for name in ['extend','key','signs','quick','rows','blind','last']:run(['c++','-O3','-std=c++17',str(p/(name+'.cpp')),'-o',str(d/name)])
  for n in argv:worker(d,n)
 print('PASS necessary domains',argv)
