"""Rebuild all physical boards, run the conservative integral witness scan and repair every undecided board exactly."""
from pathlib import Path
import subprocess,sys,tempfile,itertools
# Local modules are loaded by explicit path so python -I works
from importlib.util import spec_from_file_location,module_from_spec
def load(n):
 p=Path(__file__).resolve().parent/(n+'.py');s=spec_from_file_location(n,p);m=module_from_spec(s);s.loader.exec_module(m);return m
frame=load('frame');hard=load('hard')
from itertools import permutations
from tempfile import TemporaryDirectory
D=Path(__file__).resolve().parent
spec={'001122':(48,4170211,565097,12453),'001212':(8,2285340,339918,42953),'010212':(6,1773264,272326,46114)}
assert {''.join(map(str,frame.rep(w)))for w in set(permutations((0,0,1,1,2,2)))}==set(spec)
def run_one(key,binpath):
 ph=tuple(map(int,key));L=frame.gram(ph);a,b,c,n=spec[key]
 with TemporaryDirectory()as dd:
  src=Path(dd)/'frame';src.write_text(' '.join(map(str,[524,763,53,*ph,*sum(L,[])]))+'\n')
  with src.open('rb')as fi:
   gm=subprocess.Popen([str(binpath/'charts'),'emit'],stdin=fi,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
   chk=subprocess.run([str(binpath/'scan'),str(src)],stdin=gm.stdout,capture_output=True,check=True);gm.stdout.close();err=gm.stderr.read().decode().strip();assert gm.wait()==0
  assert err==f'action {a} pairwise raw {b} full raw {c} actual-core candidates {n}',err
  got=[];summary=None
  for line in chk.stdout.decode().splitlines():
   z=line.split()
   if z[0]=='HARD':
    assert len(z)==38;ids=tuple(map(int,z[1:5]));A=list(map(int,z[5:]));x=hard.cert(L,A)
    assert x[0] in ('negative','offdiag','cap10'),(key,ids,x)
    got.append((ids,x));print('exact',key,ids,x,flush=True)
   else:
    assert z[0]=='FINAL'and len(z)==4 and summary is None;summary=list(map(int,z[1:]))
  assert summary is not None and summary[0]==n and summary[2]==len(got) and len({u for u,x in got})==len(got),summary
  print('PASS:',key,err,'first-stage negative',summary[1],'exact secondary rows',len(got),flush=True)
if __name__=='__main__':
 if len(sys.argv)==3:assert sys.argv[2] in spec;run_one(sys.argv[2],Path(sys.argv[1]).resolve())
 else:
  assert len(sys.argv)==2
  for k in spec:run_one(k,Path(sys.argv[1]).resolve())
