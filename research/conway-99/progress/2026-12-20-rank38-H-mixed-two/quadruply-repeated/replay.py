"""All native Python stdlib. Run in this directory with python3 replay.py."""
from pathlib import Path
from subprocess import run
import sys
for script in ('covers.py','transversals.py','neighbors.py'):
 run([sys.executable,script],check=True)
from covers import data
A=data((7,7,16))[0]
receipts={}
for line in Path('certificates.tsv').read_text().splitlines():
 i,j,val,*v=map(int,line.split()); assert len(v)==36 and max(map(abs,v))<=3 and val<0 and (i,j)not in receipts;receipts[i,j]=val,v
seen=[];values=[]
for i,row in enumerate(Path('fourfree_20.txt').read_text().splitlines()):
 w=list(map(int,row.split()));assert len(w)==20
 for j,line in enumerate(Path(f'fourfree_T-{i}.txt').read_text().splitlines()):
  h=list(map(int,line.split()));assert len(h)==20
  B=[A[x]+sum(((s>>x)&1)<<(16+y)for y,s in enumerate(w))for x in range(16)]+[s+(b<<16)for s,b in zip(w,h)]
  assert all((B[x]>>y&1)==(B[y]>>x&1)for x in range(36)for y in range(36))
  val,v=receipts[i,j]
  exact=27*sum(a*a for a in v)+sum(v)**2-9*sum(v[x]*v[y]for x in range(36)for y in range(36)if B[x]>>y&1)
  assert exact==val<0
  seen.append((i,j));values.append(val)
assert len(seen)==16 and set(seen)==set(receipts)
print('Final independent integral checks:',len(seen),sorted(values))
