from pathlib import Path
import os,base64,gzip,hashlib,subprocess,tempfile,collections
R=(53,77,83,106,154,166,169,212)
def check(b):
 assert len(b)==42 and all(0<=v<1<<42 for v in b)
 for i in range(42):
  assert not ((b[i]>>i)&1) and b[i].bit_count()<=14
  for j in range(i):
   a=b[i]>>j&1
   assert a==(b[j]>>i&1) and (b[i]&b[j]).bit_count()<=2-a
 flip=(b[0]>>22)&255;assert flip in (53,106)
 f=int(flip==106);others=iter(range(16,30));g=[3*f if i==0 else 3*(1-f)if i==3 else next(others) for i in range(16)]
 for core in (range(16),g):
  for i in range(16):
   for j in range(i):
    assert (b[core[i]]>>core[j]&1)==((R[j]>>(i-8)&1)if i>=8 and j<8 else 0)
 assert b[0].bit_count()==b[3].bit_count()==14
 assert b[0]>>30==63 and b[3]>>30==63<<6
 assert (b[0]&b[3]).bit_count()==2
def main():
 d=Path(__file__).resolve().parent;raw=gzip.decompress(base64.b64decode((d/'boards.b64').read_bytes()))
 assert hashlib.sha256(raw).hexdigest()==(d/'sha256.txt').read_text().strip()
 boards=[tuple(map(int,l.split()))for l in raw.splitlines()];assert len(boards)==len(set(boards))==326
 for b in boards:check(b)
 with tempfile.TemporaryDirectory()as t:
  exe=Path(t)/'verify';subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3',str(d/'dualgrid.cpp'),'-o',str(exe)],check=True)
  p=subprocess.run([str(exe)],input=b''.join(b'B '+l+b'\n'for l in raw.splitlines()),capture_output=True,check=True)
  rows=[tuple(map(int,l.split()))for l in p.stdout.splitlines()];assert len(rows)==326 and all(len(x)==3 and x[2]==0 for x in rows)
  ct=collections.Counter(x[0]for x in rows);assert dict(ct)=={2:1,3:93,4:163,5:69};print('PASS: 326 recorded literal panels; too few masks=1, Hall deficit=93, two-grid moments=163, old missing pair=69, open=0.')
if __name__=='__main__':main()

