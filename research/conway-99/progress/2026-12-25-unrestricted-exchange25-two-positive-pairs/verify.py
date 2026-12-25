"""Recreate all marked 26-site cores and replay the exact integer certificates."""
import base64, hashlib, json, lzma, subprocess, tempfile
from pathlib import Path
import argparse

from frames import paired
HERE=Path(__file__).resolve().parent
def print_price(p, out):
 if p=='empty':
  print(0,file=out); return
 assert isinstance(p,list) and p and len(p)<=437
 for i,x in p: assert type(i)==int and type(x)==int and x
 print(len(p),*(x for row in p for x in row),file=out)
def main():
 ap=argparse.ArgumentParser()
 ap.add_argument('--prices-dir',type=Path,default=HERE.parent/'2026-12-25-exchange25-three-positive-pairs-excluded')
 stock=ap.parse_args().prices_dir
 blocks=sorted(stock.glob('prices-*.b64'))
 assert blocks
 packed=base64.b64decode(''.join(''.join(p.read_text().split()) for p in blocks),validate=True)
 assert hashlib.sha256(packed).hexdigest()=='eab11d919834477969727dc11212eda58f917d223467da6c2f1129cb8411051b'
 prices=json.loads(lzma.decompress(packed))
 boards=paired()
 assert len(boards)==len(prices)==589
 assert sum(t[0]==0 for t in prices)==395 and sum(t[0]==1 for t in prices)==194
 with tempfile.TemporaryDirectory() as z:
  prog=Path(z,'check')
  subprocess.run(['c++','-O2','-std=c++17',str(HERE/'check.cpp'),'-o',str(prog)],check=True)
  with tempfile.TemporaryFile('w+') as o:
   print(len(boards),file=o)
   for (b,r),t in zip(boards,prices):
    assert len(b)==26 and len(r)==6
    print(*b,sum(1<<i for i in r),file=o)
    if t[0]==0:
     assert len(t)==2
     print('I',file=o); print_price(t[1],o); continue
    assert len(t)==3
    rounds,p=t[1:];print('P',len(rounds),file=o)
    for pins in rounds:
     assert len(pins)==len(set((m,c) for m,c,_ in pins))
     print(len(pins),file=o)
     for m,c,y in pins:
      assert 0<=m<1<<26 and c in (0,1,2)
      print(m,c,file=o);print_price(y,o)
    print_price(p,o)
   o.seek(0);subprocess.run([str(prog)],stdin=o,check=True)
if __name__=='__main__':main()
