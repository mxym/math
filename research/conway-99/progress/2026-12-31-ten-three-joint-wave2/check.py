"""Supplemental all-domain targets for the transfer and 34-site checker."""
from pathlib import Path
import hashlib,json,sys,subprocess,tempfile
D=Path(__file__).resolve().parent;M=json.loads((D/'manifest.json').read_text())
if len(sys.argv)!=4:raise SystemExit("check.py JOINT_SOURCE BASE34_SOURCE TRANSFER_SOURCE")
joint,base,transfer=[Path(x).resolve()for x in sys.argv[1:]]
for f,h in M['joint'].items():assert hashlib.sha256((joint/f).read_bytes()).hexdigest()==h,f
with tempfile.TemporaryDirectory() as tmp:
 p=subprocess.Popen([sys.executable,'-B',str(joint/'check.py'),str(base),str(transfer),*M['targets']],stdout=subprocess.PIPE,text=True,cwd=tmp)
 seen={};end=None
 for row in p.stdout:
  print(row,end='',flush=True)
  if row.startswith('PARENT '):
   _,j,n,l,b=row.split();assert j not in seen and j in M['targets'] and (int(n),l,b)==(M['targets'][j],'0','0');seen[j]=int(n)
  if row.startswith('END '):end=row.rstrip()
 assert p.wait()==0 and seen==M['targets'] and end==f"END {list(map(int,seen))} {sum(seen.values())} 0 0"
