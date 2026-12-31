"""Entire direct checker. C++17 compiler + Python 3; no third-party modules."""
from pathlib import Path
from collections import Counter
import tempfile,subprocess as sp,sys
P=Path(__file__).resolve().parent
def ex(c,src=None):
 r=sp.run(c,input=src,stdout=sp.PIPE,stderr=sp.PIPE,check=True)
 return r.stdout,r.stderr.decode()
with tempfile.TemporaryDirectory()as td:
 d=Path(td)
 for p in ('bags','unit','signs','blind'):ex(['c++','-O3','-std=c++17',str(P/(p+'.cpp')),'-o',str(d/p)])
 rows=d/'rows';a,_=ex([sys.executable,'-IB',str(P/'sparse.py'),'8','22',str(rows)]);print(a.decode().strip());assert a.startswith(b'4579 ')
 input=rows.read_bytes();assert len(input.splitlines())==102
 bags,stats=ex([str(d/'bags'),'200000000'],input);print(stats.strip())
 assert len(set(bags.splitlines()))==len(bags.splitlines())==3
 for s in bags.splitlines():
  m=list(map(int,s.split()));vv=[sum((u>>i&u>>j&1)for u in m)for i in range(8)for j in range(i)]
  assert Counter(vv)=={1:24,2:4}
 p=d/'b';p.write_bytes(bags);mates,info=ex([sys.executable,'-IB',str(P/'matchlight.py'),str(p)]);print(info.strip());assert len(mates.splitlines())==663
 undo=[]
 for r in mates.splitlines():
  v=[z for b in map(int,r.split())for z in divmod(b,256)]
  fs=[sum((b>>i&1)<<t for t,b in enumerate(v))for i in range(8)]
  undo.append(' '.join(map(str,[0,0,0]+[j^1 for j in range(14)]+fs)))
 can,info=ex([str(d/'unit')],('\n'.join(undo)+'\n').encode());print(info.strip());assert len(can.splitlines())==12
 charts,info=ex([str(d/'signs')],can);print(info.strip());assert len(charts.splitlines())==204
 hold,info=ex([str(d/'blind'),'500000','5000'],charts);print(info.strip());assert not hold and 'incom 0 noW/tuple 0 204' in info
 print('PASS: at a station of eight Fanos, at most 21 of their 28 pairs have absolute product two.')
