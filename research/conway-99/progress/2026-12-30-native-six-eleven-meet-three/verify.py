from pathlib import Path
from itertools import combinations
import sys,os,subprocess,runpy,tempfile,json
P=Path(__file__).resolve().parent
dirs=list(map(Path,sys.argv[1:])) if len(sys.argv)>1 else [P.parent/s for s in ('2026-12-30-hoffman-binary-eleven','2026-12-30-j15-physical-core-prices','2026-12-30-j16-direct-schur')]
old,phys,direct=dirs;check=runpy.run_path(str(phys/'verify.py'))['check'];pr=runpy.run_path(str(direct/'projection.py'))['props'];orb=runpy.run_path(str(direct/'orbit.py'))
wt=json.loads((P/'prices.json').read_text());W=([0,1,2,*range(6,14)],[3,4,5,*range(6,14)])
def sub(g,s):return sum(((g>>(s[i]+s[j]*(s[j]-1)//2))&1)<<(i+j*(j-1)//2)for j in range(len(s))for i in range(j))
def restr(b,s):return sum(((b>>i)&1)<<j for j,i in enumerate(s))
def parse(data):return [(int(h)<<64)|int(l)for h,l in (r.split()for r in data.splitlines())]
with tempfile.TemporaryDirectory()as dd:
 d=Path(dd)
 for src,nm in [(P/'join.cpp','join'),(P/'station.cpp','station'),(old/'marks.cpp','marks')]:subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3',src,'-o',d/nm],check=True)
 c=subprocess.run([d/'join'],capture_output=True,check=True);assert c.stderr.decode().strip()=='TOTAL cycles 1114344 marked 141512 first 82 joins 728 good 368 unique 9';graphs=parse(c.stdout.decode());assert len(graphs)==len(set(graphs))==9
 f=sorted(set(sub(g,w)for g in graphs for w in W));sr=subprocess.run([d/'marks'],input=''.join(str(a)+'\n'for a in f).encode(),capture_output=True,check=True);mm={int(a):{int(v.split(':')[0])for v in M}for l in sr.stdout.decode().splitlines()for a,*M in [l.split()]};assert set(mm)==set(f)
 terms=0;minprice=10**90;cols=0;tested=0
 for i,g in enumerate(graphs):
  if pr(g,[],14) is None:assert i in (3,4);print(i,'not PSD');continue
  assert i not in (3,4)
  row=f'{g>>64} {g%(1<<64)}';s=subprocess.run([d/'station','14'],input=(row+'\n').encode(),capture_output=True,check=True);assert s.stderr.decode().splitlines()==['PASS '+row,'low-rank 0 interval 0 preserved 1']
  ms=[]
  for v in s.stdout.decode().split():
   b=int(v.split(':')[0])
   if all(restr(b,w)in mm[sub(g,w)]for w in W):ms.append(v)
  marks=' '.join(ms);assert ms
  if i:
   c0,gap=check(row,marks,wt['plain'][str(i)],14);terms+=c0;minprice=min(minprice,gap);cols+=len(ms);tested+=1;print(i,'integer price',c0,gap);continue
  G=orb['loadgraph'](g,marks,14,pr);H,B,L,U,*z=G;pp,pair,paid=wt['rooted'];full=orb['group'](H,B,L,U,pp,None);hit=set()
  named=[i for i in range(14)if pair>>i&1];assert len(named)==2 and H[named[0]][named[1]]==-5
  def lift(b,p):return sum(1<<p[j]for j in range(14)if b>>j&1)
  for k,pay in paid:
   assert full[k]not in hit;hit.add(full[k]);pm=[p for p in pp if lift(B[k],p)==B[k]];mc=orb['group'](H,B,L,U,pm,k)
   count,gap,nc,agg=orb['check'](G,k,pay,mc);terms+=count;cols+=nc;minprice=min(minprice,gap);tested+=1
  assert set(full[k]for k,b in enumerate(B)if b&pair==pair)<=hit and len(hit)==22;print(i,'singleton-root orbit prices',len(hit))
 assert tested==28
 print('PASS 9 -> 2 nonPSD, 6 ordinary prices, 22 rooted prices;',terms,'terms,',cols,'columns, min gap',minprice)

