from pathlib import Path
from itertools import product
from collections import defaultdict
from tempfile import TemporaryDirectory
from math import isqrt
import subprocess,shutil,json,sys
P=Path(__file__).resolve().parent
B=Path(sys.argv[1] if len(sys.argv)>1 else '../2026-12-29-018-angle10-four-hit-stars').resolve()
C=Path(sys.argv[2] if len(sys.argv)>2 else '../2026-12-29-018-angle10-conflict-stars').resolve()
deck=(B/'deckinput_full.txt').read_text()
dd=[list(map(int,s.split()))for s in deck.splitlines()[3:]]
assert len(dd)==243 and all(len(d)==72 for d in dd)
rep=defaultdict(list);cols=defaultdict(set)
for s in (B/'possible.txt').read_text().splitlines():
 i,h=map(int,s.split()[:2]);cols[i].add(h);rep[i].append('2 '+s)
assert sum(map(len,rep.values()))==59346
bad=set()
for i,d in enumerate(dd):
 m=d[:8];s=set(range(8))
 while s:
  z={a for a in s if sum((m[a]&m[b]).bit_count()==2 for b in s if a!=b)<=1}
  if not z:break
  s-=z
 if s:bad.add(i)
assert bad=={9,194,241,242}
audit=[d for d in range(243)if d not in bad and len(cols[d])>=2];assert audit==[6,159,235,236,237,238,239]
ids=(0,1,3,4,5,6,7,8)
def req(v):return sum(((x>0)+(int(x==2)<<9))<<h for h,x in zip(ids,v))
with TemporaryDirectory() as z:
 w=Path(z);(w/'deckinput_full.txt').write_text(deck)
 for b in ['blockS','traceplus','focus6','h2keys','dex34']:
  src=(C if b=='blockS'else P)/(b+'.cpp')
  subprocess.run(['g++','-std=gnu++17','-O3','-I'+str(C),str(src),'-o',str(w/b)],check=True)
 def run(b,data='',*args):
  return subprocess.run([str(w/b),*map(str,args)],input=data,cwd=w,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True)
 for d in audit:
  s=run('blockS',deck,d,d+1);r=['1 '+v for v in s.stdout.splitlines()]+rep[d]
  t=run('traceplus','\n'.join(r)+'\n');flags=defaultdict(dict)
  for line in t.stdout.splitlines():
   i,j,key,fl=map(int,line.split());assert d==i;flags[j][key]=fl
  ys=[]
  for v in product(range(3),repeat=8):
   a=req(v)
   if all(any(f&a==a for f in flags[j].values())for j in range(8)):ys.append(v)
  hi=max(map(sum,ys));print('deck',d,'max',hi,flush=True)
  if d!=6:
   assert hi<=9;continue
  jobs=[(0,2,1,2,1,1,1,2),(1,2,1,2,0,1,1,2)]
  assert hi==10 and [v for v in ys if sum(v)==10]==jobs
  (w/'hbids-6.dat').write_text(t.stdout)
  raw=[list(map(int,s.split()))for s in run('h2keys').stdout.splitlines()]
  assert not dd[d][3]&dd[d][7]
  for n,v in enumerate(jobs):
   mask=req(v);expect=[(10,13),(1,9)][n];stars=[]
   for j,k in zip((3,7),expect):
    assert [key for key,f in flags[j].items()if f&mask==mask]==[k]
    stars.append([u for j0,k0,u in (a for a in raw if len(a)==3)if j0==10+j and k0==k])
   assert all(stars) and all(not (a&b) for a in stars[0] for b in stars[1])
   # Only the designated singleton is used in subsequent steps; equal-footprint copies can be renamed for it.
   h=(5,0)[n];ss='\n'.join(s for s in t.stderr.splitlines()if int(s.split()[2])==h)+'\n'
   x=run('focus6',ss,n);ans=x.stdout.splitlines();assert len(ans)==1 and len(ans[0].split())==14
   print('forced anchor',n,ans[0],flush=True)
   y=run('dex34',x.stdout,n);print(y.stdout,end='',flush=True)
   assert 'native matrices 80 joint 34-boards 62 open 26 ncols 563614' in y.stdout
 cert=json.loads((P/'pairs.json').read_text())
 files=list(w.glob('board34-*.txt'));assert len(files)==52 and {f.name for f in files}==set(cert)
 for f in files:
  rows=f.read_text().splitlines();assert len(rows)==66
  G=list(map(int,rows[0].split()));assert len(G)==34 and all(G[i]>>i&1==0 and all(G[i]>>j&1==G[j]>>i&1 for j in range(34))for i in range(34))
  def pair(x):
   i=(isqrt(8*x+1)-1)//2;j=x-i*(i+1)//2;assert 0<=j<i<34
   return (1<<i)|(1<<j),2-(G[i]>>j&1)-(G[i]&G[j]).bit_count()
  ((a,ra),(b,rb))=map(pair,cert[f.name]);assert (ra,rb)==(2,1)
  for line in rows[1:]:
   _,*mm=map(int,line.split());assert mm and all(m&a!=a or m&b==b for m in mm)
 print('PASS all 52 strict 2-versus-1 joint counts. All ranks e11<=9; no026 a10<=10D.')
