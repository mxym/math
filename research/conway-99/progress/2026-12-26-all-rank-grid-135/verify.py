"""Exhaustive four full grids: integer-only affine geometry and all-column pricing."""
from pathlib import Path
import sys,subprocess,tempfile,os,json,lzma,base64
D=Path(__file__).resolve().parent;sys.path.insert(0,str(D))
from affine import normal
from ledger import matrix
assert not sys.flags.optimize
pr=json.loads(lzma.decompress(base64.b64decode((D/'prices.txt').read_text())))
with tempfile.TemporaryDirectory()as tmp:
 e=Path(tmp)/'geometry'
 subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',str(D/'geometry.cpp'),'-o',str(e)],check=True)
 a=subprocess.run([str(e)],capture_output=True,text=True,check=True)
 print(a.stderr.strip(),flush=True);assert a.stderr.strip()=='COVER 3235492 6963 966 966'
 live=[tuple(map(int,s.split()[1:]))for s in a.stdout.splitlines()]
 assert len(live)==966 and len(set(live))==966
 reps={}
 for p in live:reps.setdefault(normal(p),p)
 assert len(reps)==68
 stage=[0,0];nc=0;neg=[]
 for v in reps.values():
  level,y=pr.pop(','.join(map(str,v)));assert level in (0,1)
  b,cols,tu=matrix(v,level);p=[0]*len(b)
  for i,t in y:assert 0<=i<len(b)and isinstance(t,int);p[i]=t
  assert min(sum(p[i]*c for i,c in col.items())for col in cols)>=0
  w=sum(k*z for k,z in zip(b,p));assert w<0
  stage[level]+=1;nc+=len(cols);neg.append(w)
 assert stage==[66,2]and not pr
 print('PASS: 966 labelled geometries -> 68 full affine orbits; exact prices',stage,'total columns',nc,'strict RHS range',min(neg),max(neg),'; no four disjoint triple-full grids, G<=135.')
