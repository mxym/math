"""Full exact check; Python standard library and a C++17 compiler only."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess,sys,hashlib,runpy,os,shutil
from collections import Counter
from itertools import combinations
p=Path(__file__).resolve().parent
def sha(q):return hashlib.sha256(q.read_bytes()).hexdigest()
def run(args,**kw):return subprocess.run([str(x)for x in args],check=True,**kw)
with TemporaryDirectory()as td:
 t=Path(td);os.chdir(t)
 for c in ['cubic14','rooted','price']:
  run([os.environ.get('CXX','c++'),'-O3','-std=c++17',p/(c+'.cpp'),'-o',t/c])
 with open('cubic14.tsv','wb')as o:run([t/'cubic14'],stdout=o)
 assert sha(t/'cubic14.tsv')=='268cfc46c1d0251a05c4d3da3bd76b2c1217db280e4fa7115dc0695c53d1c476'
 with open('cubic14.tsv','rb')as i,open('pin14r10.tsv','wb')as o:r=run([t/'rooted'],stdin=i,stdout=o,stderr=subprocess.PIPE)
 h=[tuple(map(int,s[1:].split()))for s in r.stderr.decode().splitlines()if s.startswith('r')]
 assert h==[(8,12),(9,6),(10,1251),(11,41563),(12,1922196),(13,10711766)] and sha(t/'pin14r10.tsv')=='9239bab59b438dcb67459efa85ab930d825637c231877bb9d9d9a5ae057f0ae5'
 R=runpy.run_path(str(p/'orbits.py'));G=R['G'];B=R['B'];ker=R['kernel']
 def matrix(board):
  h,*M=B[board];H=G[h];return [[6 if i==j else -3 if M[i]==j else -((H[i]>>(13-j))&1)for j in range(14)]for i in range(14)]
 pp=[tuple(map(int,x.split()))for x in (p/'small-iso.txt').read_text().splitlines()]
 low={r[0]for r in pp};assert len(pp)==len(low)==18
 mats={i:matrix(i)for i in low};perm={u:o for u,_,*o in pp}
 for u,v,*order in pp:
  assert sorted(order)==list(range(14)) and [[mats[u][i][j]for j in order]for i in order]==[[mats[v][i][j]for j in perm[v]]for i in perm[v]]
 assert sorted({v for u,v,*_ in pp})==[219,839,951,1085]
 for i in [219,839,951,1085]:
  m=mats[i];seen={0}
  for _ in range(14):seen|={j for k in seen for j,y in enumerate(m[k])if y<0}
  assert (len(seen)==14)==(i in (951,1085))
 assert {i:14-len(ker(mats[i]))for i in [219,839,951,1085]}=={219:8,839:9,951:9,1085:8}
 run([sys.executable,'-IBu',p/'orbits.py'])
 def ck(mode,expected,file=None):
  a=run([t/'price',mode,500],input=(file.read_bytes()if file else b''),stdout=subprocess.PIPE).stdout
  rec=[tuple(map(int,l.split()))for l in a.splitlines()];assert len(rec)==expected and all(0<=i<500 and z>0 for _,_,_,i,z in rec)
  if file:assert [(x,y)for j,x,y,i,z in rec]==[tuple(map(int,l.split()))for l in file.read_text().splitlines()] and {j for j,*_ in rec}=={int(mode)}
  else:assert {j for j,*_ in rec}==set(range(1269))-low
  finite=[z for *_,z in rec if z!=1<<50];print('PASS',mode,'cases',len(rec),'empty-label',len(rec)-len(finite),'strict',len(finite),'minimum gap',min(finite),'maximum iterations',max(q[3]for q in rec),flush=True)
 ck('r10',1251)
 for i,n,h in [(951,76,'53e55237431fd1ea8c211cb9b6c561daa0aa02ec2269ad501d149b643ad00d7f'),(1085,3451,'1e13531c9446720b739f657e28d36671675324736b31ae3f39ece164d0bf83f1')]:
  q=t/('pinall%d.tsv'%i);assert sha(q)==h;ck(str(i),n,q)
 print('PASS: full Hoffman-root W-row rank is at least 11 over F7; at rank 38 every sum of three distinct native indicators has at most two unordered decompositions.')
