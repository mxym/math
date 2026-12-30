
from pathlib import Path
import subprocess,sys,tempfile,hashlib,os,json,runpy
R=Path(__file__).resolve().parent
def sha(b):return hashlib.sha256(b).hexdigest()
def proc(c,w,**kw):return subprocess.run([str(q)for q in c],cwd=w,check=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE,**kw)
def run(w):
 for n in ('base9','nine','binary14','marks14'):
  proc([os.environ.get('CXX','c++'),'-std=c++17','-O3',R/(n+'.cpp'),'-o',w/n],w)
 proc([w/'base9'],w)
 assert sha((w/'n13bases.bin').read_bytes())=='2e60ede5b078ed378709e4606a10126ab211bc59c57e5c6050f0b8fe91405b78'
 q=proc([w/'nine'],w);assert q.stderr.split()==[b'274668',b'2038',b'24',b'22'];(w/'nine-reps.tsv').write_bytes(q.stdout)
 tab=json.loads((R/'case-digests.json').read_text());forms=runpy.run_path(str(R/'profiles.py'))['forms'];types=[''.join(map(str,t))for t,v in forms(14)]
 assert len(types)==16 and set(types)==set(tab);rows=set();nt=0
 for t in types:
  res=proc([w/'binary14',t],w);n=len(res.stdout.splitlines());assert [n,sha(res.stdout)]==tab[t] and res.stderr.splitlines()[-1].startswith(b'DONE ');rows.update(res.stdout.splitlines(keepends=True));nt+=n;print('PASS',t,n,flush=True)
 data=b''.join(sorted(rows));assert nt==5472 and len(rows)==5446 and sha(data)=='a82c730d70f0376fd6a1cb969b77037e3075c9756de6033d801637a0c169f300'
 (w/'full14.tsv').write_bytes(data);q=proc([w/'marks14'],w,input=data);assert q.stderr.strip()==b'low-rank 39 interval 600 preserved 4807' and sha(q.stdout)=='70a9183348b852407c924638c5167f9658fa913545c953bac20db22a608bf923';(w/'survivors.tsv').write_bytes(q.stdout)
 print('PASS 16 signatures, 5472 -> 5446 uncolored diagrams; 39 rank<11, 600 interval exclusions, 4807 retained',flush=True)
if __name__=='__main__':
 if len(sys.argv)==2:w=Path(sys.argv[1]).resolve();w.mkdir(parents=True,exist_ok=True);run(w)
 else:
  assert len(sys.argv)==1
  with tempfile.TemporaryDirectory()as p:run(Path(p))

