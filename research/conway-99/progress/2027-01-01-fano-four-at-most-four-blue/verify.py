"""Compile, regenerate the signed domain, require an exact CLOSED result on each selected ID."""
from pathlib import Path
from subprocess import run
from collections import Counter
from tempfile import TemporaryDirectory
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import argparse,sys
P=Path(__file__).resolve().parent
parser=argparse.ArgumentParser()
parser.add_argument('--jobs',type=int,default=1)
parser.add_argument('--start',type=int,default=0)
parser.add_argument('--stop',type=int,default=5223)
args=parser.parse_args()
assert 1<=args.jobs<=64 and 0<=args.start<args.stop<=5223
symbols={'m':'master','h':'hybrid','t':'hybrid3','f':'flag','a':'arc','r':'rows','b':'bits','w':'wrows'}
def main():
 with TemporaryDirectory() as T:
  tmp=Path(T)
  out=run([sys.executable,'-IB',str(P/'front.py')],cwd=tmp,check=True,capture_output=True,text=True)
  assert out.stdout.strip()=='red (2, 3) tip-matchings 5682 keys 91 redkeys 61 lab-signed 7711 canonical 5223'
  content=(tmp/'all.inp').read_bytes()
  assert sha256(content).hexdigest()=='01268b3dc2a43c95b1ee85129900d80294b1f21d31e82920c186ed314b105bde'
  raw=content.decode().splitlines()
  assert len(raw)==5223 and all(int(s.split()[0])==i for i,s in enumerate(raw))
  plan=(P/'plan.txt').read_text().strip()
  assert len(plan)==5223
  work=list(range(args.start,args.stop));assert all(plan[i] in symbols for i in work)
  print(out.stdout.strip(),Counter(plan[i] for i in work),flush=True)
  def build(c):
   run(['g++','-O3','-std=c++17',str(P/(symbols[c]+'.cpp')),'-o',str(tmp/c)],check=True)
  with ThreadPoolExecutor(max_workers=min(4,args.jobs))as ex:list(ex.map(build,set(plan[i] for i in work)))
  def test(job):
   c,ids=job; argv=[str(tmp/c)]+(['0','10000000'] if c in 'ht' else ['0'] if c=='m' else [])
   p=run(argv,input=''.join(raw[i]+'\n'for i in ids),capture_output=True,text=True,check=True)
   if c in 'mht':
    vals=[list(map(int,l.split()))for l in p.stdout.splitlines()];seen=[v[0] for v in vals]
    assert seen==ids and all(len(v)==6 and v[1]==v[2]+v[3] and v[4]==0 for v in vals),(c,ids,p.stdout)
   else:
    vals=[l.split()for l in p.stderr.splitlines()if l and l[0].isdigit()];seen=[int(v[0])for v in vals]
    assert seen==ids and all(len(v)==3 and v[2]=='CLOSED' for v in vals),(c,ids,p.stderr)
    assert p.stdout.split()[:2]==['PASS',str(len(ids))]
   return len(ids)
  jobs=[]
  for c in sorted(symbols):
   ids=[i for i in work if plan[i]==c]
   jobs.extend((c,ids[j:j+16])for j in range(0,len(ids),16))
  done=0
  with ThreadPoolExecutor(max_workers=args.jobs)as ex:
   for n in ex.map(test,jobs):
    done+=n
    if done//250!=(done-n)//250:print('verified',done,'of',len(work),flush=True)
  assert done==len(work)
  print('PASS' if done==5223 else 'SHARD-ONLY',args.start,args.stop,done,flush=True)
if __name__=='__main__':main()
