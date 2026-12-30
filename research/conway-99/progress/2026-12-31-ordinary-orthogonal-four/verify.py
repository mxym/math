"""Regenerate both genuine five-frame domains. Incomplete or resource-limited branches are never rejected."""
from pathlib import Path
import tempfile,sys,hashlib,subprocess as sp,shutil,os,json,re
P=Path(__file__).resolve().parent
import argparse
ap=argparse.ArgumentParser();ap.add_argument('--work',type=Path);ap.add_argument('--terminal',action='store_true')
args=ap.parse_args();tmp=tempfile.TemporaryDirectory();Q=args.work.resolve() if args.work else Path(tmp.name);Q.mkdir(exist_ok=True,parents=True)
def run(arg,**kw):sp.run(arg,cwd=Q,check=True,**kw)
def sha(f):
 h=hashlib.sha256()
 with f.open('rb')as fi:
  for x in iter(lambda:fi.read(1<<20),b''):h.update(x)
 return h.hexdigest()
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
for code in ('orth5join.cpp','orth5combined.cpp','orth5tar.cpp'):
 t=(P/code).read_text()
 for lab,calc in [('int origL[9][9]',[[int(235*x)for x in r]for r in L]),('const int origS[9]',S)]:
  vv=t.split(lab+'=',1)[1].split(';',1)[0];assert json.loads(vv.replace('{','[').replace('}',']'))==calc
 assert all((235*x).denominator==1 for row in L for x in row)
print('native projection: 9 masks, 81 exact Gram coefficients',flush=True)

for code in ('orth5join.cpp','orth5combined.cpp','orth5tar.cpp'):
 t=(P/code).read_text();hs=json.loads(t.split('int hh5[2][5]=')[1].split(';',1)[0].replace('{','[').replace('}',']'));assert [tuple(sorted(sorted(S).index(S[i]) for i in group))for group in hs]==[(0,1,4,5,8),(0,2,3,6,7)]

for f in ('fields.py','ledger.py','pairs.py','eight-rays.json','h2-rays.json','h2prices.py'):shutil.copyfile(P/f,Q/f)
run([sys.executable,'-IB',str(P/'deck.py')]);assert sha(Q/'deckinput_full.txt')=='858117ef17ca8625b8e7d5a6ed41e8049963b39224115c024bbe3c3121f9eba6'
for f in ('blockS','orth5join','orth5combined','orth5tar','local83'):
 if args.terminal and f=='orth5join':continue
 run(['g++','-std=gnu++17','-O3',str(P/(f+'.cpp')),'-o',str(Q/f)])
with (Q/'deckinput_full.txt').open()as fi,(Q/'single.data').open('w')as fo,(Q/'singlestats').open('w')as fe:run([str(Q/'blockS'),'0','243'],stdin=fi,stdout=fo,stderr=fe)
ss=[[int(w)for w in l.split()]for l in (Q/'singlestats').read_text().splitlines()];assert [(i,h)for i,h,n in ss]==[(i,h)for i in range(243)for h in range(9)]
assert sum(s[2]for s in ss)==258291 and sha(Q/'single.data')=='bf47925bf3f463d40c0c3c9a38949c9c609c8632a2a61a0c4fc9ffbbe50cf7b0'
print('front 243 four-hit decks; 258291 exact distinct single splittings',flush=True)
hard=[{194,241},{1,9,10,11,12,63,69,70,72,76,86,219}]
final=[{194,241},{9,63,86,219}]
for sid in range(2):
 if not args.terminal:
  with (Q/'single.data').open() as fi,(Q/f'front-{sid}.log').open('w')as fo:run([str(Q/'orth5join'),str(sid),'500'],stdin=fi,stdout=fo)
  rr=[list(map(int,r.split()))for r in (Q/f'front-{sid}.log').read_text().splitlines()]
  assert [r[0]for r in rr]==list(range(243)) and all(r[1]==-1 and r[3]in (0,1)and (r[3]or r[5]==0)for r in rr)
  assert {r[0]for r in rr if r[3]}==hard[sid]
  print('orthogonal five family',sid,'pre-terminal',243-len(hard[sid]),'necessary hosts', sorted(hard[sid]),flush=True)
 # Certify that each of the eight H2 actually lies in the zero cell of each of the five midpoints.
 code="import sys;from fields import *;assert all(X[m]==[(0,)*5]for i in map(int,sys.argv[2:]) for m in D[i][:8]);print('all required H2 symbols zero:',sys.argv[2:],flush=True)"
 run([sys.executable,'-IB','-c',"import sys;sys.path.insert(0,'.');"+code,str(sid),*map(str,sorted(hard[sid]))])
run([sys.executable,'-B',str(Q/'ledger.py'),'1'])
run([sys.executable,'-B',str(Q/'pairs.py'),'1'])
for sid,ids in enumerate(final):
 run([sys.executable,'-IB',str(Q/'fields.py'),str(sid),*map(str,sorted(ids))])
 conf=Q/f'fix-{sid}.tsv';conf.write_text(''.join(str(i)+' 0 '+' '.join(['0']*40)+'\n'for i in sorted(ids)))
 for ix in sorted(ids):
  fname=Q/f'single-{ix}.data'
  with (Q/'single.data').open('rb')as fi,fname.open('wb')as fo:
   for l in fi:
    if int(l.split(b' ',1)[0])==ix:fo.write(l)
  if ix in (86,219):run([sys.executable,'-IB',str(Q/'h2prices.py'),str(sid),str(ix)])
  tool='orth5tar' if ix in (86,219) else 'orth5combined'
  env=dict(os.environ);env.pop('DUMP5',None)
  if ix==219:env['DUMP5']='500000'
  with fname.open()as fi,(Q/f'end-{ix}.log').open('w')as fo:run([str(Q/tool),str(sid),'200000' if ix==219 else '10000',str(conf)],stdin=fi,stdout=fo,env=env)
  vals=[list(map(int,r.split())) for r in (Q/f'end-{ix}.log').read_text().splitlines()];assert len(vals)==1 and vals[0][0:2]==[ix,0]
  v=vals[0];print('checked',sid,ix,'result',v[3],v[4],v[5],flush=True)
  assert v[3]==v[5]==0,(sid,ix,'NOT CLOSED',v)
# The flagged enumeration deliberately rejected (after recording) every complete word histogram on host 219.
# Do not confuse a zero terminal flag with the final mathematical elimination of these recorded leaves.
yz=[tuple(map(int,l.split()))for l in (Q/'hits5-1-219.txt').read_text().splitlines()];assert all(len(v)==75 for v in yz)
ss=sorted(set(yz));assert len(ss)==655
lit=Q/'ordered219.tsv';lit.write_text(''.join(' '.join(map(str,r))+'\n'for r in ss));assert sha(lit)=='3fedf78c322e7fc741825796dae277e5e75f43677438cc594da427207efea812'
with lit.open() as fi,(Q/'last219.log').open('w')as fo:run([str(Q/'local83'),'219','256','0',str(len(ss))],stdin=fi,stdout=fo)
rows=[list(map(int,r.split()))for r in (Q/'last219.log').read_text().splitlines()];assert [r[0]for r in rows]==list(range(len(ss)))
assert len(rows)==655 and all(len(r)==4 and r[1]==0 for r in rows),[r[0]for r in rows if r[1]]
print('PASS 655/655 symmetric 83-site profiles impossible; total local visits',sum(r[3]for r in rows),flush=True)
print('PASS: no five real mutually orthogonal midpoints on an ordinary 016 (all ranks/palettes).')
