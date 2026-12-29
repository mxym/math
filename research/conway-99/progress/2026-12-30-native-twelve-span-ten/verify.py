"""Cold rebuild with a C++17 compiler and Python standard library; pass six original-221 source locators to also replay the kw prices."""
from pathlib import Path
import tempfile,subprocess,sys,hashlib,runpy,os
pp=Path(__file__).resolve().parent
globals().update({k:v for k,v in runpy.run_path(str(pp/'model.py')).items() if k not in ('__name__','__file__')})
args=sys.argv[1:];assert len(args)in (0,6)
cc=runpy.run_path(str(pp/'canon.py'))
with tempfile.TemporaryDirectory() as tmp:
 subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3',str(pp/'basis.cpp'),'-o',str(Path(tmp)/'basis')],check=True)
 subprocess.run([str(Path(tmp)/'basis'),'9'],cwd=tmp,check=True)
 raw=(Path(tmp)/'native12profs.tsv').read_bytes();assert hashlib.sha256(raw).hexdigest()=='6c8ccb2b3302469ea13008c44e8ed0e9eb1e39f5d9ef892a5ca9683560782c0a';ls=raw.decode().splitlines();assert len(ls)==6170
 reps={}
 for l in ls:reps.setdefault(cc['canon'](row(l)),l)
 assert list(reps.values())==rep and len(rep)==59
print('PASS 274668 -> 208715 bases, 6170 labeled triples, 59 pair graphs; no four extensions',flush=True)
V=[0,0,10**60]
def check(D,w,orb=None):
 idx=next(iter(D.values()))[1];a=[0]*len(idx);s=0
 for k,c in w.items():
  rhs,r,ineq=D[k];assert isinstance(c,int) and c and (not ineq or c>0)
  s+=rhs*c
  for j,v in enumerate(r):a[j]+=c*v
 if orb is not None:
  y=defaultdict(int)
  for i,b in zip(orb,a):y[i]+=b
  a=list(y.values())
 assert s<0 and all(v>=0 for v in a)
 V[0]+=1;V[1]+=len(w);V[2]=min(V[2],-s)
gp=json.loads((pp/'gram-prices.json').read_text());assert set(map(int,gp))==set(range(59))-{40,50};bad=0
for j in range(59):
 if j in (40,50):continue
 H,B,q=jac(j);w=gp[str(j)]
 if B is None:assert w=='badgram';bad+=1;continue
 D,K=model(H,B,q);check(D,w)
print('PASS 57 primary rejections, including exact real Gram mismatches:',bad,flush=True)
H50,_,_=jac(50);tr=grp(H50);assert len(tr)==1 and len(tr[0])==4 and sorted(x for c in tr[0]for x in c)==list(range(12));cl=tr[0]
assert all(H50[i][j]==-5 for c in cl for i,j in combinations(c,2))
assert all(H50[i][j]==4 for c,d in combinations(cl,2)for i in c for j in d)
assert 6*(3*(8-2)) < 3*4*6+(60-3*4)
print('PASS four parallel triples: 108 equality places < 120',flush=True)
H,B,q=jac(40);S,G=domains(H,B);assert len(S)==57
W=json.loads((pp/'cube-prices.json').read_text());late=json.loads((pp/'two-walk-prices.json').read_text());assert set(map(int,late))=={35,47,56} and set(map(int,W))==set(range(57))-set(map(int,late))
for j,s in enumerate(S):
 b1=[b for b,z in zip(B,s)if z];q1=[v for v,z in zip(q,s)if z]
 if str(j)in W:
  D,K=model(H,b1,q1);check(D,W[str(j)])
 else:
  z=late[str(j)];D,K=model(H,b1,q1,True,z['cuts']);check(D,z['weights'],orbits(G,b1,K))
  print('PASS final',j,'site types',len(b1),'unmarked triangle columns',len(K),'two-walk cuts',len(z['cuts']),flush=True)
print('PASS 1296 opposite-star matchings -> 57 domains -> 0; integer prices/terms/min gap',V,flush=True)
if args:
 sys.argv=[str(pp/'physical.py'),*args];runpy.run_path(str(pp/'physical.py'))
