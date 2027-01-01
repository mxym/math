from pathlib import Path
import os,sys,json,hashlib,subprocess,tempfile,itertools,collections
from functools import lru_cache
u=Path(sys.argv[1]).resolve();p=Path(__file__).resolve().parent
def load():
 b=(u/'verify.py').read_bytes();assert hashlib.sha256(b).hexdigest()=='8640b330aab5b4304d934a8b8944e707702375f4906c7479763a042512539260'
 assert hashlib.sha256((u/'cat18.cjs').read_bytes()).hexdigest()=='213dd2d8136f1fd798a62d153c03578538158b484119e7e4fc8968ef68a78549'
 ns={};exec(compile(b.decode().split('\nwith tempfile.TemporaryDirectory() as td:')[0],str(u/'verify.py'),'exec'),ns)
 with tempfile.TemporaryDirectory() as t:
  subprocess.run(['node',str(u/'cat18.cjs')],cwd=t,check=True)
  boards=[ns['core'](c)for c in json.loads((Path(t)/'core18.json').read_text())]
 return ns,boards
ns,boards=load();sh=[ns['halves'](g)for g in boards];D=[]
for k,B in enumerate(boards):
 for L in itertools.combinations(range(len(sh[k])),3):
  if not all(ns['compat'](B,sh[k][i],sh[k][j])for i,j in itertools.combinations(L,2)):continue
  H=[sh[k][i][0]for i in L];m=H[0]&H[1]&H[2]
  if any(not (B[x]>>y&1)for x in ns['loc'](m&511)for y in ns['loc'](m&(511<<9))):continue
  if all((a&b).bit_count()==2 and (a&b&511).bit_count()==1 for a,b in itertools.combinations(H,2)):
   assert all(sum((B[x]&h).bit_count()for x in ns['loc'](h&511))==11 for h in H)
   D.append((k,L))
assert D==[(13,(2,3,6)),(23,(0,3,4)),(23,(1,2,5))]
@lru_cache(None)
def get(k,i):return ns['charts'](boards[k],sh[k][i][0])

def neg(A):
 n=len(A);M=[[27*(i==j)+1-9*(A[i]>>j&1)for j in range(n)]for i in range(n)];d=1
 while M:
  if min(M[i][i]for i in range(len(M)))<0:return n+1-len(M)
  k=next((i for i in range(len(M)) if M[i][i]),None)
  assert k is not None
  p=M[k][k];v=[i for i in range(len(M))if i!=k];T=[]
  for i in v:
   row=[]
   for j in v:
    a=p*M[i][j]-M[i][k]*M[k][j];assert a%d==0;row.append(a//d)
   T.append(row)
  d=p;M=T
 raise AssertionError('PSD terminal: not excluded')
with tempfile.TemporaryDirectory() as t:
 t=Path(t);f=t/'boards'
 with f.open('w') as o:
  print(len(D),file=o)
  for k,L in D:
   print(*boards[k],file=o)
   for i in L:
    u=get(k,i);print(sh[k][i][0],len(u),file=o)
    for a,b in u:print(*a,*b,file=o)
 subprocess.run(['g++','-std=c++17','-O3',str(p/'join.cpp'),'-o',str(t/'check')],check=True)
 with f.open() as o:subprocess.run([str(t/'check')],cwd=t,stdin=o,check=True)
 l=[list(map(int,r.split()))for r in (t/'terminal.txt').read_text().splitlines()]
 assert len(l)==16 and all(len(r)==51 for r in l)
 for r in l:
  A=r[12:];assert all(A[i]>>i&1==0 and A[i]>>39==0 for i in range(39))
  assert all((A[i]>>j&1)==(A[j]>>i&1)for i,j in itertools.combinations(range(39),2))
 h=collections.Counter(neg(r[12:])for r in l)
 print('PASS 3 marked center families; 16 complete induced charts; exact negative pivots',sorted(h.items()))
