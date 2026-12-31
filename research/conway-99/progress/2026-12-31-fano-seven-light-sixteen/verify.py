from pathlib import Path
from collections import Counter
import tempfile,subprocess as sp,sys,hashlib
P=Path(__file__).resolve().parent
if not __debug__:raise RuntimeError('keep assertions')
def ex(c,src=None):
 r=sp.run(c,input=src,stdout=sp.PIPE,stderr=sp.PIPE,check=True)
 return r.stdout,r.stderr.decode()
with tempfile.TemporaryDirectory()as td:
 d=Path(td)
 for p in ('bags','key','signs','quick','blind','joint'):ex(['c++','-O3','-std=c++17',str(P/(p+'.cpp')),'-o',str(d/p)])
 for n,lo in [(6,14),(7,17)]:
  rows=d/'rows';a,_=ex([sys.executable,'-IB',str(P/'sparse.py'),str(n),str(lo),str(rows)]);print(a.decode().strip(),flush=True)
  mats=rows.read_bytes();bags,stats=ex([str(d/'bags'),'200000000'],mats);print(n,'Grams/bags:',len(mats.splitlines()),len(bags.splitlines()),stats.strip(),flush=True)
  if n==6:assert not bags;continue
  p=d/'b';p.write_bytes(bags);mates,info=ex([sys.executable,'-IB',str(P/'matchlight.py'),str(p)]);print(info.strip(),flush=True);assert len(mates.splitlines())==6812
  undo=[]
  for r in mates.splitlines():
   v=[z for b in map(int,r.split())for z in divmod(b,256)]
   fs=[sum((b>>i&1)<<t for t,b in enumerate(v))for i in range(7)]
   undo.append(' '.join(map(str,[0,0,0]+[j^1 for j in range(14)]+fs)))
  can,info=ex([str(d/'key')],('\n'.join(undo)+'\n').encode());print(info.strip());assert len(can.splitlines())==431
  charts,info=ex([str(d/'signs')],can);print(info.strip(),flush=True);assert len(charts.splitlines())==5334
  charts,info=ex([str(d/'blind'),'200000','5000'],charts);print(info.strip(),flush=True)
  charts,info=ex([str(d/'quick'),'170'],charts);print(info.strip(),flush=True)
  charts,info=ex([sys.executable,'-IB',str(P/'colored.py')],charts);print(info.strip(),flush=True)
  charts,info=ex([str(d/'joint'),'60000','500','5000'],charts);print(info.strip(),flush=True);assert not charts
 print('PASS both upper bounds for six and seven selected axes (13,16).')
