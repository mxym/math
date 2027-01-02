from pathlib import Path
import argparse, hashlib, itertools, subprocess, sys
if not __debug__:raise RuntimeError('assertions required')
d=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--full',action='store_true');p.add_argument('--pysat-path',type=Path);a=p.parse_args()
def run(*args):subprocess.run([sys.executable,'-IBu',*map(str,args)],check=True)
src=d.parent
def get(s):return src/('2027-01-01-ordinary-'+s)
m=(d/'sources.txt').read_text().splitlines()
assert len(m)==len(set(m))==20
for line in m:
 h,f=line.split();b=(src/f).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==h,f
ok=[]
for i,j,k in itertools.product(range(3),repeat=3):
 v=18-2*(i+j+k);dots=(6-i-j,6-i-k,6-j-k)
 if v<14 or (v in (14,16) and max(dots)>4):continue
 ok.append((i,j,k,v,dots))
assert ok==[(0,0,0,18,(6,6,6))]
run(get('opposite-triplets-edgeless-018')/'verify.py')
q=get('no-opposite-triple')
rows=[s.split()for s in (q/'ledger.tsv').read_text().splitlines()]
assert len(rows)==116 and [int(r[0])for r in rows]==list(range(116))
assert sum(int(r[3])for r in rows)==561 and sum(int(r[4])for r in rows)==16476792
print('PASS unrestricted angle triples 27 -> 1; 20 pinned source files; 116 orbits / 561 partitions / 16476792 clauses',flush=True)
if a.full:
 run(get('height-three-single-pencil')/'verify.py')
 args=['--pysat-path',a.pysat_path.resolve()] if a.pysat_path else []
 run(q/'verify.py',*args)
 print('PASS both upstream full replays, no unresolved chart')
