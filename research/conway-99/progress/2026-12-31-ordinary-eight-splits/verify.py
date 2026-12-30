"""Rebuild all ordinary four-hit decks, nine single pools, two-stage joint split test."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess as sp, sys, argparse, hashlib, json
P=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--shard',nargs=2,type=int,metavar=('FIRST','END'));ap.add_argument('--work',type=Path);ap.add_argument('--terminal',action='store_true',help='from source, run only the seven strictly covered slower boards');args=ap.parse_args()
assert not(args.shard and args.terminal)
first,end=args.shard or(0,243);assert 0<=first<end<=243
hard={9,11,15,24,26,71,194}
tmp=TemporaryDirectory();Q=(args.work.resolve() if args.work else Path(tmp.name));Q.mkdir(exist_ok=True,parents=True)
def getsha(f):
 h=hashlib.sha256()
 with f.open('rb') as fp:
  for s in iter(lambda:fp.read(1<<20),b''):h.update(s)
 return h.hexdigest()
def run(arg,**kw):sp.run(arg,cwd=Q,check=True,**kw)
def tab(f):
 rows=[list(map(int,s.split())) for s in f.read_text().splitlines() if s.strip()]
 assert len(rows)==len(set(z[0]for z in rows)) and all(len(z)>=7 and z[2] in(0,1) for z in rows);return {z[0]:z for z in rows}
from fractions import Fraction as F
from itertools import combinations
from collections import Counter

def inv(M):
 n=len(M);r=[[F(x)for x in row]+[F(i==j)for j in range(n)]for i,row in enumerate(M)]
 for i in range(n):
  assert r[i][i]>0
  a=r[i][i];r[i]=[x/a for x in r[i]]
  for k in range(n):
   if k==i:continue
   a=r[k][i];r[k]=[x-a*y for x,y in zip(r[k],r[i])]
 return [z[n:]for z in r]
r=[43,86,89,101,149,172,178,202];G=[sum(1<<(j+8)for j,a in enumerate(r)if a>>i&1)for i in range(8)]+r
K=[[27*(i==j)+1-9*(G[i]>>j&1)for j in range(16)]for i in range(16)];I=inv(K)
S=[];ee=[]
for a in range(256):
 for b in range(256):
  if a.bit_count()!=4 or b.bit_count()!=4:continue
  s=a|(b<<8)
  if s>(s^65535):continue
  d=[(g&(s if s>>i&1 else s^65535)).bit_count() for i,g in enumerate(G)]
  e=sum(d[i]for i in range(8)if a>>i&1)
  if 4 in d or e<11:continue
  S.append((255^a)|(b<<8));ee.append(e)
assert Counter(ee)=={11:8,12:1}
V=[[1-2*(s>>i&1)for i in range(16)]for s in S]
L=[[63*sum(V[a][i]*I[i][j]*V[b][j]for i in range(16)for j in range(16))/4 for b in range(9)]for a in range(9)]


import re
for code in ('joint9h.cpp','joint9j.cpp'):
 t=(P/code).read_text()
 for lab,calc in [('int origL[9][9]',[[int(235*x)for x in r]for r in L]),('const int origS[9]',S)]:
  vv=t.split(lab+'=',1)[1].split(';',1)[0];assert json.loads(vv.replace('{','[').replace('}',']'))==calc
 assert all((235*x).denominator==1 for row in L for x in row)
print('native projection: 9 masks, 81 exact Gram coefficients',flush=True)

for exe in ('blockS','joint9h','joint9j'):run(['g++','-std=gnu++17','-O3',str(P/(exe+'.cpp')),'-o',str(Q/exe)])
run([sys.executable,'-IB',str(P/'deck.py')]);assert getsha(Q/'deckinput_full.txt')=='858117ef17ca8625b8e7d5a6ed41e8049963b39224115c024bbe3c3121f9eba6'
a,b=first,end
z=Q/'single.data'
with (Q/'deckinput_full.txt').open() as fi,z.open('w')as fo,(Q/'singlestats').open('w')as fe:run([str(Q/'blockS'),str(a),str(b)],stdin=fi,stdout=fo,stderr=fe)
srows=[list(map(int,q.split()))for q in (Q/'singlestats').read_text().splitlines()]
assert [(x,y)for x,y,k in srows]==[(i,j)for i in range(a,b)for j in range(9)]
assert srows and len(srows)==9*(end-first)
if a==0 and b==243:
 assert sum(r[2]for r in srows)==258291 and getsha(z)=='bf47925bf3f463d40c0c3c9a38949c9c609c8632a2a61a0c4fc9ffbbe50cf7b0'
print('front',a,b,'single private records',sum(r[2]for r in srows),flush=True)
if not args.terminal:
 with z.open() as fi,(Q/'first.log').open('w')as fo:run([str(Q/'joint9h')],stdin=fi,stdout=fo)
 r=tab(Q/'first.log');assert set(r)==set(range(a,b));keep={k for k,v in r.items()if v[2]}
 print('first stage: terminal zero',len(r)-len(keep),'retained',sorted(keep),flush=True)
else:keep=hard.copy()
if keep:
 sub=Q/'remainder.data'
 with z.open('rb')as f, sub.open('wb')as o:
  for line in f:
   if int(line.split(b' ',1)[0])in keep:o.write(line)
 with sub.open()as fi,(Q/'last.log').open('w')as fo:run([str(Q/'joint9j')],stdin=fi,stdout=fo)
 r=tab(Q/'last.log');assert set(r)==keep
 for k,v in r.items():
  print('hard',k,'zero'if not v[2]else'NOT CLOSED','nodes',v[3],flush=True)
  assert v[2]==0 and v[4]==0
print('PASS',('7 replayed terminal boards'if args.terminal else f'no nine splits on boards [{a},{b})'))

