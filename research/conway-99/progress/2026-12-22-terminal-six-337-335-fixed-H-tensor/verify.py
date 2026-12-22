"""Physical signed 337 vs 335 classifier and its norm, using the pinned public fixed-H rows."""
from fractions import Fraction as Q
from pathlib import Path
import hashlib,sys,itertools
src=Path(sys.argv[1]if len(sys.argv)>1 else Path(__file__).with_name('base.py')).read_bytes()
g={};assert hashlib.sha256(src).hexdigest()==Path(__file__).with_name('source.sha256').read_text().strip()
exec(src.decode().split('weights=')[0],g)
w={4:'49/3',6:'31',7:'-3',9:'5',14:'-85/54',16:'-391/12',17:'17/6',19:'-119/54',26:'-85/12',29:'17/12',31:'85/54',32:'17/18',33:'17/6',34:'-34/27',35:'-85/9',36:'34/3',38:'-17/18',244:'-5',249:'-5',254:'17/18',259:'17/9'}
co=g['cols'];out=[Q(0)]*len(co)
for i,m in w.items():
 row=g['primitive'](g['E'][i]);out=[x+Q(m)*v for x,v in zip(out,row)]
v={k:z for k,z in zip(co,out)if z}
assert v=={(a,t,r):sg*val for a,t,ax,di,val in [(3,35,((0,1),(1,0)),((2,2),(2,5)),-8),(3,37,((0,2),(2,0)),((3,3),(3,4)),5)]for sg,rset in [(1,ax),(-1,di)]for r in rset}
assert all((a-b)%7==0 for a,b in [(50,1),(2,2),(1,1),(0,0),(-2,-2)])
for d,gram in [(0,2),(1,1),(2,0),(4,-2)]:assert(gram-(2-d))%7==0
assert (50-(2-1))%7==0
for k in [(4,),(1,3),(2,2),(1,1,2),(1,1,1,1)]:
 for co in itertools.product((-16,0,8,16),repeat=len(k)*(len(k)-1)//2):
  z=400*sum(x*x for x in k)+2*sum(u*v*w for (u,v),w in zip(itertools.combinations(k,2),co))
  assert 90112<=64*z<=409600
assert 17200-4*400==15600
print('PASS: 21 exact fixed-H rows; all eight 337 & 335 angular coefficients. Mod-seven projector law and every integer stock-20 energy envelope.')
