from itertools import product
from math import comb
from pathlib import Path
import argparse,hashlib,json,os,runpy,subprocess,sys
P=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--source',type=Path,default=P.parent/'2026-12-29-127-cubic-component-exclusion');ap.add_argument('--sealed-work',type=Path);ap.add_argument('--full',action='store_true');args=ap.parse_args();s=args.source.resolve()
manifest=(P/'old-sha256.txt').read_text().splitlines();assert len(manifest)==19
for t in manifest:
 h,name=t.split();assert hashlib.sha256((s/name).read_bytes()).hexdigest()==h,name
iso=0
for W in range(3):
 Z=2-W
 for a,b,c,d in product(range(7),repeat=4):
  if max(c,d)>W:continue
  k,l=2+a-c,2+b-d
  if k+l>2*Z:continue
  assert (k,l)==(Z,Z) and (a,b,c,d)==(0,0,W,W)
  iso+=1
assert iso==3
for G0,G1,G2 in product(range(7), repeat=3):
 G=G0+G1+G2;C=G1+2*G2
 for k1,k2 in product(range(G1+1),range(G2+1)):
  M=G0+k1+k2
  Z=2*(k1+(G2-k2)+2*k2)
  assert Z==2*(C+M-G)
  assert G1==2*G-C-2*G0
  assert G1+Z//2>=max(C+M-G,G-M)
from fractions import Fraction as F
cases=0
for a0,a1,a2,n1 in product(range(6),repeat=4):
 if n1>a2:continue
 for z in range(0,a1+2*(a2-n1)+1,2):
  h=a1+2*(a2-n1)-z
  for a3 in sorted(set([0,37*h])):
   E=a1+2*a2+3*a3;A=a0+a1+a2+a3
   assert 112*a3<=37*(E-2*n1-z)
   assert 224*A-75*E>=224*a0+112*a1+74*n1+37*z
   cases+=1
pp=json.loads((s/'port-price.json').read_text());assert pp['den']==108 and pp['price'][0]==6 and sum(t!=0 for t in pp['price'])==817
if args.sealed_work:
 wd=args.sealed_work.resolve();os.chdir(wd)
 assert sum(1 for _ in open('boards127raw.txt'))==5280 and len((wd/'monochrome-graphs.txt').read_text().splitlines())==597
 runpy.run_path(str(s/'ports.py'))['price'](s)
if args.full:subprocess.run([sys.executable,'-B',str(s/'verify.py')],check=True)
print('PASS 19 pinned local sources, three sharp deficit cases, all five 226 subtypes,',cases,'boundary projections and 817 integer potential entries.')
