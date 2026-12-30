"""Cold generation and replay; input witnesses are checked over integers, not trusted exclusions."""
from pathlib import Path as P
import tempfile,subprocess,os,sys,base64,hashlib,json,gzip
D=P(__file__).resolve().parent
with tempfile.TemporaryDirectory()as td:
 T=P(td)
 for k,h in json.loads((D/'digests.json').read_text()).items():
  b=gzip.decompress(base64.b64decode(''.join(x.read_text().strip()for x in sorted(D.glob(k+'-*.b64'))),validate=True));assert hashlib.sha256(b).hexdigest()==h;(T/k).write_bytes(b)
 rows=subprocess.check_output([sys.executable,'-IB',str(D/'parents.py')]).splitlines(keepends=True);assert len(rows)==1356
 for name in ('ordinary','tail'):
  subprocess.run([os.environ.get('CXX','c++'),'-O2','-std=c++17',str(D/(name+'.cpp')),'-o',str(T/name)],check=True)
 subprocess.run([str(T/'ordinary'),str(T/'ledger')],input=b''.join(rows),check=True)
 for j in (1048,1052,1061):
  print('PROFILE',j,flush=True);subprocess.run([str(T/'tail'),str(T/('tail%d'%j))],input=rows[j],check=True)
