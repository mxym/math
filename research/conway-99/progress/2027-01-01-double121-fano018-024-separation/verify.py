"""From-zero exact check: no network access, solver, or nonstandard Python module."""
import os,sys,hashlib,tempfile,subprocess as sp
from pathlib import Path
P=Path(__file__).resolve().parent
def sha(x):return hashlib.sha256(Path(x).read_bytes()).hexdigest()
def run(cmd,**kw):return sp.run(list(map(str,cmd)),check=True,**kw)
def check(W):
 W=Path(W).resolve();W.mkdir(parents=True,exist_ok=True)
 for f in ('single','boards','row'):run(['c++','-O3','-std=c++17',P/(f+'.cpp'),'-o',W/f])
 manifest=['0a2818269c92b9b52c6c46621a180800a8f70d585ad08fa7bc6f3302daed520c','8f0998a0f0a4557f690a0f9220c05b664da2d0ff2f4461ee360217f3c9ce9a5f','293e65025ce17fdfab144fbbbe40120f865caa54d75404022e7579e0a3866061']
 with (W/'sets').open('wb')as fo:
  for i,v in enumerate(manifest):
   stream=run([W/'single',i,0,8],capture_output=True).stdout
   assert hashlib.sha256(stream).hexdigest()==v
   print(stream.splitlines()[-1].decode(),flush=True);fo.write(stream)
 with (W/'sets').open('rb')as fi,(W/'boards.txt').open('wb')as fo:
  q=run([W/'boards'],stdin=fi,stdout=fo,stderr=sp.PIPE)
 assert q.stderr.decode().splitlines()==['352075 453','586450 600','1193600 368']
 assert sha(W/'boards.txt')=='29c5304aaf904fd41fbeb6e4c552fede73439c07208fd9f8d88e1f53b813c04b'
 print('actual 28-site completions: 2132125 -> 1421',flush=True)
 with (W/'root.dat').open('wb')as fo:run([sys.executable,'-IBu',P/'wing.py',W/'boards.txt',0,1421],stdout=fo)
 assert sha(W/'root.dat')=='4039b5bda0e0d3b2ce60dfcb640efe749cdd1d71e63bdb0d4e0285ec24f746a2'
 with (W/'root.dat').open('rb')as fi,(W/'rows.txt').open('wb')as fo:run([W/'row'],stdin=fi,stdout=fo)
 rows=[list(map(int,l.split()))for l in (W/'rows.txt').read_text().splitlines()]
 assert len(rows)==4766 and all(len(t)==2 and t[0]>0 for t in rows)
 assert sha(W/'rows.txt')=='6e65342cfa44d3dbf207bf6fc17f3b42143eaee31e22527808846b1354d272fb'
 print('PASS all 4766 actual marked panels fail a literal integer supply bound; 0 unresolved.')
if __name__=='__main__':
 if len(sys.argv)==2:check(sys.argv[1])
 else:
  with tempfile.TemporaryDirectory()as d:check(d)

