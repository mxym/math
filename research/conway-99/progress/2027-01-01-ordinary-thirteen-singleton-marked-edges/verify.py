from pathlib import Path
from math import comb
from collections import Counter
import runpy,json
D=Path(__file__).resolve().parent;X=runpy.run_path(str(D/'rows.py'))
for s,nb,goal in [(36,40,298),(37,29,129)]:
 expected=list(X['loc'](s,0));assert len(expected)==nb
 loaded=[json.loads(row)for p in sorted(D.glob('price-%d-*.jsonl'%s))for row in p.read_text().splitlines()];assert list(map(tuple,(r[0]for r in loaded)))==expected
 best=10**18;cols=terms=0
 for Q,(_,price) in zip(expected,loaded):
  Z,cs,equal,le,nv=X['model'](s,Q)
  assert 0<nv<len(Z) and len(cs)==len(Z)
  keys=list(dict.fromkeys([a for z in Z for a in z]+list(equal)+list(le)));K={t:i for i,t in enumerate(keys)}
  den,pairs,numerator=price;assert isinstance(den,int)and den>0
  y=[0]*len(keys);seen=set()
  for k,v in pairs:
   assert type(k)is int and type(v)is int and v and 0<=k<len(keys) and k not in seen
   seen.add(k);y[k]=v
  assert all(y[K[k]]<=0 for k in le)
  A,B,C,G=Q
  residuals=[den*p-sum(y[K[k]]*v for k,v in z.items())for p,z in zip(cs,Z)]
  rhs=sum(y[K[k]]*v for k,v in equal.items())+sum(y[K[k]]*v for k,v in le.items())
  num=rhs+12*min(residuals[:nv])+(s-C+23-B)*min(residuals[nv:])
  assert num==numerator
  val=-((-num)//den);best=min(best,val)
  cols+=len(Z);terms+=len(pairs)
  print('root',s,Q,'columns',len(Z),'terms',len(pairs),'P>=',val)
 assert best==goal;print('checked',s,'roots',nb,'columns',cols,'terms',terms,'minimum',best)
assert 298>comb(23,2)
print('PASS')
