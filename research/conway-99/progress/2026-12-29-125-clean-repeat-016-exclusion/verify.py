"""One command: enumerate all board orbits, compile a fresh C++17 checker and verify every price."""
from pathlib import Path
import subprocess, tempfile, sys, json, base64, hashlib, zlib
sys.path.insert(0,str(Path(__file__).resolve().parent))
from supports import M16, rootgen
def run():
 root=Path(__file__).resolve().parent
 unpack=zlib.decompress(base64.b64decode((root/'prices.b64').read_bytes().strip(),validate=True))
 prices={int(j):z for j,z in json.loads(unpack).items()}
 assert len(prices)==1316
 lines=['11890'];ix=0
 for d,cm in enumerate(M16):
  for w,mu in rootgen(cm):
   marks=[sum((1<<a)|(1<<(8+b))for a,b in z)for pair in w for z in pair]
   q=prices.pop(ix,[]);assert len(q)%2==0
   lines.append(' '.join(map(str,[d,mu,*marks,len(q)//2,*q])));ix+=1
 assert ix==11890 and not prices
 with tempfile.TemporaryDirectory() as wd:
  exe=Path(wd)/'check'
  subprocess.run(['c++','-O3','-std=c++17',str(root/'check.cpp'),'-o',str(exe)],check=True)
  subprocess.run([str(exe)],input=('\n'.join(lines)+'\n').encode(),check=True)
if __name__=='__main__':run()
