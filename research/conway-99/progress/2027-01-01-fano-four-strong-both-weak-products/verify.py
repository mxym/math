"""From-zero grouped charts, followed by complete integer replay including every exterior population column."""
from pathlib import Path
from tempfile import TemporaryDirectory
import sys,subprocess,hashlib
P=Path(__file__).resolve().parent;sys.path.insert(0,str(P))
from charts import load,charts,coverage
info={'paw':('890dcd72fc7cb5a9d07da67c1b7835bc24695d9547ef3a71234e00e301296975','PASS 23360 bound 1444 host-gram 13864 post-bound 4894 post-parity 116 priced 3042'),'matching':('45cf511be88e20a7904fd6cef529d27f89365b26c6af0cef7b536e02b5f63c5c','PASS 23360 bound 1666 host-gram 16378 post-bound 3996 post-parity 122 priced 1198')}
def run():
 book=load(Path(sys.argv[1]).resolve()/'boards.py');print('21 squares, 105 four-packs',coverage(book),flush=True)
 with TemporaryDirectory() as t:
  T=Path(t);exe=T/'v';subprocess.run(['c++','-std=c++17','-O3',P/'core.cpp','-o',exe],check=True)
  for code in (sys.argv[2:]or info):
   h,s=info[code];q=T/'raw';charts(book,code,q);assert hashlib.sha256(q.read_bytes()).hexdigest()==h
   price=T/'prices';price.write_bytes(b''.join(z.read_bytes()for z in sorted(P.glob(code+'-part*.txt'))))
   out=subprocess.run([exe,q,price],text=True,capture_output=True,check=True).stdout.strip();print(out,flush=True)
   assert out.split(' | ')[0]==s
if __name__=='__main__':run()
