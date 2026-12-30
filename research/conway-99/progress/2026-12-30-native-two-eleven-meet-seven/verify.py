from pathlib import Path
from itertools import combinations
from collections import Counter
import sys,os,subprocess,runpy,tempfile,json
P=Path(__file__).resolve().parent
dirs=list(map(Path,sys.argv[1:])) if len(sys.argv)>1 else [P.parent/s for s in ('2026-12-30-hoffman-binary-eleven','2026-12-30-j15-physical-core-prices','2026-12-30-j16-direct-schur')]
old,phys,direct=dirs;check=runpy.run_path(str(phys/'verify.py'))['check'];pr=runpy.run_path(str(direct/'projection.py'))['props'];orb=runpy.run_path(str(direct/'orbit.py'))
W=([0,1,2,3,*range(8,15)],[4,5,6,7,*range(8,15)])
def sub(g,s):return sum(((g>>(s[i]+s[j]*(s[j]-1)//2))&1)<<(i+j*(j-1)//2)for j in range(len(s))for i in range(j))
def lift(b,p):return sum(1<<p[j]for j in range(15)if b>>j&1)
def rank(H):
 from fractions import Fraction as F
 A=[list(map(F,row))for row in H];r=0
 for j in range(len(A)):
  t=next((i for i in range(r,len(A))if A[i][j]),None)
  if t is None:continue
  A[r],A[t]=A[t],A[r];p=A[r][j]
  for i in range(r+1,len(A)):
   v=A[i][j]/p
   if v:A[i]=[a-v*b for a,b in zip(A[i],A[r])]
  r+=1
 return r
with tempfile.TemporaryDirectory()as dd:
 d=Path(dd)
 for src,nm in [(P/'join.cpp','join'),(P/'station.cpp','station'),(old/'marks.cpp','marks')]:subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3',src,'-o',d/nm],check=True)
 c=subprocess.run([d/'join'],capture_output=True,check=True);assert c.stderr.decode().strip()=='TOTAL cycles 1114344 first 3509 8word 15 joins 1005914 good 683576 unique 211';graphs=[sum(int(x)<<(64*j)for j,x in enumerate(reversed(row.split())))for row in c.stdout.decode().splitlines()];assert len(graphs)==len(set(graphs))==211
 f=sorted(set(sub(g,w)for g in graphs for w in W));sr=subprocess.run([d/'marks'],input=''.join(str(a)+'\n'for a in f).encode(),capture_output=True,check=True);mm={int(a):[int(v.split(':')[0])for v in M]for l in sr.stdout.decode().splitlines()for a,*M in [l.split()]};assert set(mm)==set(f)
 plain=json.loads((P/'plain.json').read_text());rankcount=Counter();kind=Counter();terms=cols=0;minprice=10**100;roots=0
 for i,g in enumerate(graphs):
  v=pr(g,[],15)
  if v is None:rankcount[-1]+=1;continue
  r=rank(v[0]);rankcount[r]+=1
  if r>14:continue
  row=f'{g>>64} {g%(1<<64)}';inp='0 '+row+'\n'+''.join(' '.join(map(str,mm[sub(g,w)]))+' -1\n'for w in W)
  s=subprocess.run([d/'station','15'],input=inp.encode(),capture_output=True,check=True);log=s.stderr.decode().splitlines();ms=s.stdout.decode().strip()
  if not ms:assert plain[str(i)]=='empty'and log==['low-rank 0 interval 1 preserved 0'];kind['empty']+=1;continue
  assert log==['PASS 0 '+row,'low-rank 0 interval 0 preserved 1']
  if str(i)in plain:
   q,h=check(row,ms,plain[str(i)],15);terms+=q;minprice=min(h,minprice);cols+=len(ms.split());kind['plain']+=1;continue
  bank=json.loads((P/f'cov-{i}.json').read_text());p=bank['P'];G=orb['loadgraph'](g,ms,15,pr);H,B,L,U,*z=G;full=orb['group'](H,B,L,U,p,None)
  if 'whole'in bank:
   q,h,nc,_=orb['check'](G,None,bank['whole'],full);terms+=q;minprice=min(h,minprice);cols+=nc;kind['whole']+=1;continue
  mask=bank['mask'];I=[j for j in range(15)if mask>>j&1];assert len(I)==2 and H[I[0]][I[1]]==-5;hit=set()
  for k,cert in bank['roots']:
   assert full[k]not in hit;hit.add(full[k]);rr=[u for u in p if lift(B[k],u)==B[k]]
   mc=orb['group'](H,B,L,U,rr,k);q,h,nc,_=orb['check'](G,k,cert,mc);terms+=q;minprice=min(h,minprice);cols+=nc;roots+=1
  assert {full[j]for j,b in enumerate(B)if b&mask==mask}<=hit;kind['rooted']+=1
  print('rooted',i,len(hit),flush=True)
 assert rankcount=={-1:94,13:7,14:66,15:44}and sum(kind.values())==73
 print('PASS rank>=15 for two eleven-words meeting seven;',dict(kind),'roots',roots,'terms',terms,'columns',cols,'minimum',minprice,flush=True)
