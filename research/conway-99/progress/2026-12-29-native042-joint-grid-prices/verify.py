"""Exact dual arithmetic for a global lower bound on distinct literal native 042s."""
from pathlib import Path
from fractions import Fraction as Q
import sys,runpy,json,hashlib,base64,gzip
p=Path(__file__).resolve().parent
if not __debug__:raise RuntimeError('assertions required')
columns=runpy.run_path(str(p/'columns.py'))['universe']
z=gzip.decompress(base64.b64decode(b''.join(f.read_bytes().strip()for f in sorted(p.glob('duals.b64.*'))),validate=True))
assert hashlib.sha256(z).hexdigest()=='7e7aa5e8662f53c142bb758dfc366bbac2bf8c95b8f4e966d9bd7b538e940283'
cert=json.loads(z)
targets=[(0,0),(3,0),(6,0),(0,2),(0,4),(0,6),(0,8),(0,10),(0,12),(0,14),(3,14),(6,14),(9,14),(12,14)]
assert set(cert)=={f'{g}/{t}/{l}' for g in (62,63) for t,l in targets}
ans={}
for g,b,sg,cols in columns(sys.argv[1] if len(sys.argv)==2 else None):
 assert len(cols)==24594
 for t,l in targets:
  sc,y,expmin,exprhs=cert[f'{g}/{t}/{l}']
  assert sc==10**8 and len(y)==len(b) and all(type(i)is int for i in y)
  assert all(i<=0 for i,s in zip(y,sg)if s)
  low=min(sc*(t*h-l*n6-3*(s-12*gr))-sum(y[j]*v for j,v in row.items())for row,s,gr,h,n6 in cols)
  assert low==expmin
  # points + grids + two sets of at most 231 line objects + slots
  bound=sum(c*v for c,v in zip(b,y))+min(0,low)*(99+g+462+6*g)
  assert bound==exprhs
  cap=(-bound)//(3*sc)
  if t%2==0 and l%2==0:cap-=cap%2
  ans[t,l]=max(ans.get((t,l),cap),cap)
  print('PASS',g,t,l,'strict rational upper or equality',Q(-bound,3*sc),'integer cap',cap,flush=True)
assert [ans[k]for k in targets]==[98,60,56,110,128,146,166,186,206,226,196,166,137,108]
for p0 in range(840):
 for g in range(min(63,p0//6)+1):
  B=p0-6*g
  # parity: for b1+2b2=B, if b1>=2V, b1>=2V+(B mod 2)
  assert 2*B-(B%2)<=1677-12*g
for t,l in targets:print('all ranks: literal >=',2019-ans[t,l],f'+ {l} n6 - {t} H + 2V + H3')
print('PASS 28 physical grid prices, each on 24594 columns; native 042 literal bound 1921, at least 1963 at H=0')
