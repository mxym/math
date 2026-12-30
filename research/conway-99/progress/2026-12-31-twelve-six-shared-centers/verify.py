"""Check the complete incoming eighty and both unmarked physical-corner capacities."""
from pathlib import Path
import collections,importlib.util,sys,tempfile,subprocess,hashlib,json
here=Path(__file__).resolve().parent
def digest(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def module(n,p):
 sp=importlib.util.spec_from_file_location(n,p);v=importlib.util.module_from_spec(sp);sp.loader.exec_module(v);return v
def verify():
 d=Path(sys.argv[1]).resolve();hs={'verify.py':'910512fa14b9f32776a981107f44d6f85bcc3c57a390629de31e84441cee154b','third.cc':'f6afcc4edb2b989ae9812d7b345cf1652c1fde2cef23f93aeaeeed839525f5a7','directions.json':'d09ac11c41732754abecc8f0cf3fc077d3ad672de21b3c6d239bd8bbf458c47c'}
 for k,h in hs.items():assert digest(d/k)==h,k
 gp=module('inbound_verify',d/'verify.py')
 with tempfile.TemporaryDirectory()as td:
  if len(sys.argv)>2:rows=Path(sys.argv[2])
  else:
   rows=Path(td)/'rows';subprocess.run([sys.executable,'-IB',str(d/'verify.py'),str(rows)],check=True)
  assert digest(rows)=='4589ceb09d75a34dcd1a1bddad58ff93fb43be301d3d4187cb03603f745cca79';ok={i for i,st in map(json.loads,rows.read_text().splitlines())if st.startswith('LIVE ')}
 assert len(ok)==80;cnt=collections.Counter()
 for i,pr in enumerate(gp.gen(6)):
  if i not in ok:continue
  pop=gp.board(*pr);T={s:sum(s[j]for j in(0,2,4,6))-sum(s[j]for j in(1,3,5,7))for s in pop};X={s:s[0]+s[2]-T[s]for s in pop};Y={s:s[1]+s[3]+T[s]for s in pop}
  assert all(Y[s]+X[s]==sum(s[:4]) for s in pop)
  assert sum(v*T[s]**2 for s,v in pop.items())==52 and sum(v for s,v in pop.items()if abs(T[s])==2)==10
  specs=[]
  for V,P in ((X,(0,2)),(Y,(1,3))):
   assert all(-2<=u<=2 for u in V.values())and sum(v*u*u for s,v in pop.items()if (u:=V[s]))==46
   sgn=1 if V is X else -1
   for s in list(pop)[4:]:
    assert (T[s]==2*sgn)==(V[s]==-2 and all(s[j]==0 for j in P))
   t=tuple(sum(n for s,n in pop.items()if V[s]==j)for j in(-2,2,1));a=sum(v for s,v in pop.items()if V[s]==-2 and all(s[j]==0 for j in P));assert a==3;specs.append(t)
  cnt[tuple(sorted(specs))]+=1
 expected={((3,0,9),(3,1,6)):6,((3,1,6),(3,1,6)):32,((3,1,6),(4,0,8)):3,((3,1,6),(4,1,5)):34,((3,1,6),(5,1,4)):1,((4,1,5),(4,1,5)):4}
 assert cnt==expected;print('80 populations',sorted(cnt.items()),flush=True)
 module('hi',here/'high.py').full()
if __name__=='__main__':verify()
