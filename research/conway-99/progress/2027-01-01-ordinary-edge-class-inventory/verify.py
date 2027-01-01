"""Independent finite tests of the physical through-edge formulas."""
from itertools import combinations,product
from pathlib import Path
import runpy
X=runpy.run_path(str(Path(__file__).with_name('edge.py')))
check=X['check'];basis=X['basis'];spec=X['spectrum']
cases=nt=0
# Dimension at most 3 here. Strict row dominance bounds Q below by 3 ||c||²
# since all off-diagonal entries of the doubled form have absolute value <=11.
for r in range(1,4):
 pairs=list(combinations(range(r),2))
 for t in product((-2,0,1,2,4),repeat=len(pairs)):
  g=[[16*int(i==j)for j in range(r)]for i in range(r)]
  for (i,j),v in zip(pairs,t):g[i][j]=g[j][i]=v
  if any(x.count(-2)>1 for x in g):continue
  H,B,std,T=spec(g,32)
  assert not B
  brute={}
  for v in product(range(-3,4),repeat=r):
   q=25*sum(a*a for a in v)+sum(2*(2*y-7)*v[i]*v[j]for (i,j),y in zip(pairs,t))
   if q<=32:brute.setdefault((sum(v)%4,q),set()).add(v)
  assert T==brute;cases+=1;nt+=sum(map(len,T.values()))
print('Exact small inventories independently recovered:',cases,'Gram tables,',nt,'classes.')
D=check([[16,-2],[-2,16]]);assert(D['positive123'],D['certified_unspent123'])==(2,0)
base=[[16 if i==j else 2 if (i-j)%6 in (1,5) else 1 for j in range(6)]for i in range(6)]
assert check(base)['positive121']==2
base[0][2]=base[2][0]=2
assert check(base,no018=True)['certified_unspent123']==2
assert check(base,complete=False)['certified_unspent123'] is None
base[0][2]=base[2][0]=0
try:check(base)
except X['Invalid']:pass
else:raise AssertionError('missing shorter marked obstruction')
g=[[16 if i==j else {1:4,2:2,3:0,4:0}[min((i-j)%8,(j-i)%8)]for j in range(8)]for i in range(8)]
H,B,std,canon=basis(g)
assert B==[list(range(8))] and len(H)==7 and len(std)==8 and not any(canon([1]*8))
assert check(g)['ordinary']==8
for k in range(1,5):
 r=4*k+1;assert 14*k+14>4*r
 for w in range(600):
  assert 16*r+2*w-28*k*r+56*k*k ==16+36*k-56*k*k+2*w
print('Marked 121/123 rows, partial-vs-complete invoices, singular eight-block and all four odd subset sizes: PASS.')
