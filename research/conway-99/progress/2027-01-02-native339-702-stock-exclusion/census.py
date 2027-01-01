import sys,hashlib
from pathlib import Path
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
from planes import price
p=Path(sys.argv[1]).resolve();qref=Path(sys.argv[2]).resolve();gref=Path(sys.argv[3]).resolve()
assert hashlib.sha256(p.read_bytes()).hexdigest()=='dccc4375568bc05fd9452f8dff36a4df91a324c1fa93b052212086cc4814a23e'
sys.argv=[str(p),str(qref),str(gref)]
exec(p.read_text().split('z=list(nrows')[0],globals())
def rr(n,f):
 if n< [705,702,700,698,696,693,690,688,686][f]:return
 for row,Q,lo,hi,b in nrows(n,f):
  N,ff,U,D,*_=row
  L=max(lo,price(0,f,U,n,D)-Q,price(1,f,U,n,D));H=min(hi,-price(2,f,U,n,D))
  if L<=H and Q<=-price(3,f,U,n,D,L):yield row,Q,L,H,b
def first(n,f):
 return next(rr(n,f),None)
print('702 exact contradiction: 32 ->',len(list(rr(702,1))),'remaining bins')
assert not list(rr(702,1))
z=[]
for f,n in enumerate([705,702,700,698,696,693,690,688,686]):
 u=next(j for j in range(n,n+22)if first(j,f));z.append(u);print(f,u,flush=True)
print('endpoints',z,flush=True)
assert z==[705,703,700,698,696,693,691,688,686]
