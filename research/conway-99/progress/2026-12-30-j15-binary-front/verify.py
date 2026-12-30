from pathlib import Path
import json,hashlib,tempfile,os,subprocess,sys,runpy,collections
P=Path(__file__).resolve().parent
def verify(out):
 a=list(runpy.run_path(str(P/'profiles.py'))['forms'](15));assert len(a)==43
 domains={''.join(map(str,p)) for p,v in a if 9 not in v};d=json.loads((P/'digests.json').read_text());assert len(domains)==34 and set(d)==domains
 subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3',P/'front.cpp','-o',out/'front'],check=True)
 S=collections.defaultdict(set);tot=collections.Counter()
 for pr in sorted(d):
  q=subprocess.run([out/'front',pr],cwd=out,capture_output=True,check=True)
  rr=q.stdout.splitlines(keepends=True);assert [len(rr),hashlib.sha256(q.stdout).hexdigest(),q.stderr.decode().splitlines()[-1]]==d[pr]
  assert len(set(rr))==len(rr);z=int(pr[0]);tot[z]+=len(rr);S[z].update(rr);(out/(pr+'.tsv')).write_bytes(q.stdout)
  print('PASS',pr,'unmarked',z,'necessary graph cores',len(rr),flush=True)
 assert [tot[z]for z in range(4)]==[1887,62,0,3]==[len(S[z])for z in range(4)]
 print('PASS all 43 -> 34 binary profiles; zero, one, two, three unknown labels: 1887,62,0,3. Total 1952 necessary cores; not a dimension exclusion.')
if __name__=='__main__':
 if len(sys.argv)==2:
  out=Path(sys.argv[1]).resolve();out.mkdir(parents=True,exist_ok=True);verify(out)
 else:
  assert len(sys.argv)==1
  with tempfile.TemporaryDirectory() as t:verify(Path(t))

