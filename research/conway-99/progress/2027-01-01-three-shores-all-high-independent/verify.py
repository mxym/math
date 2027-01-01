from pathlib import Path
import argparse,subprocess,sys,os,tempfile,json
H=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--upstream',type=Path,default=H.parent/'2027-01-01-three-shores-two-blind-caps');p.add_argument('--jobs',type=int,default=1)
a=p.parse_args();u=a.upstream.resolve();env={**os.environ,'OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1'}
want={(x[0],x[1]):x for x in (json.loads(t) for t in (H/'shards.jsonl').read_text().splitlines())}
assert sorted(want)==[(s,t) for s in (1,2,3) for t in range(64)]
with tempfile.TemporaryDirectory() as td:
 z=Path(td);subprocess.run([sys.executable,'-IB',str(H/'tag-counts.py'),'--upstream',str(u),'--jobs',str(a.jobs),'--record',str(z)],check=True,env=env)
 got={}
 for f in sorted(z.glob('*.json')):
  s,j,n,sha,v=json.loads(f.read_text());assert v[0]==n and not any(v[i] for i in (3,5,6));assert (s,j) not in got;got[s,j]=[s,j,sha,v]
 assert got==want
 subprocess.run([sys.executable,'-IB',str(H/'adjacency.py'),str(u),str(H)],check=True,env=env)
print('Complete 192-shard register + adjacent mixed audit PASS.')

subprocess.run([sys.executable,'-IB',str(H/'remaining.py'),str(u)],check=True,env=env)
