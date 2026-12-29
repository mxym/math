from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations,product
import json, pathlib
P=pathlib.Path(__file__).resolve().parent
types={m:[] for m in (1,2,3)}
for U in combinations(range(14),8):
 U=set(U)
 a=tuple(int(2*i in U)+int(2*i+1 in U) for i in range(7))
 b=tuple(int(2*i in U)-int(2*i+1 in U) for i in range(7))
 if 1<=a.count(2)<=3:types[a.count(2)].append((a,b))
assert [len(v)for v in types.values()]==[448,1680,840]
dot=lambda x,y:sum(a*b for a,b in zip(x,y))
def sig(u,v):
 a,b=u;c,d=v
 return (dot(a,c),dot(b,d),sum(x==y==2 for x,y in zip(a,c)),sum(x==y==0 for x,y in zip(a,c)),sum((x,y) in ((0,2),(2,0))for x,y in zip(a,c)))
rels={(i,j,sig(v[0],w))for i,v in types.items()for j,z in types.items()if i<=j for w in z}
assert len(rels)==131
diag=[(i,i,sig(v[0],v[0]),0) for i,v in types.items()]
@lru_cache(None)
def phi(dim,x,r,t):
 v=[F(1),x]
 for h in range(2,4):v.append(((2*h+dim-4)*x*v[-1]-(h-1)*r*t*v[-2])/(h+dim-3))
 return v
hooks=[(1,1,1),(1,0,0),(0,1,0),(0,0,1),(1,-1,0),(1,0,-1),(0,1,-1),(-1,1,1),(1,-1,1),(1,1,-1)]
mons=[(aa,bb,cc,dd,ee) for aa in range(4)for bb in range(4-aa)for cc in range(4-aa-bb)for dd,ee in [(0,0),(1,0),(0,1)]]
assert len(mons)==60
S=lambda i:i-F(4,7)
E=lambda i:4-i
U=lambda i:F(51-7*i,4)
C=lambda i:i-F(i*i,7)
D=lambda i:i-1-F((i-1)**2,7)
def row(i,j,q,s,prices):
 a,b,c,d,e=q
 x=F(a,2)-F(32,7);y=F(b,2)
 z=F(71,4)-s-F(7,2)*x-F(7,4)*y
 if z*z>U(i)*U(j) or 25-s-F(a+b,2)<-2:return None
 base=(phi(6,x/3,S(i)/3,S(j)/3),phi(7,y/3,F(E(i),3),F(E(j),3)),phi(30,z/11,U(i)/11,U(j)/11),phi(6,(c-F(i*j,7))/3,C(i)/3,C(j)/3),phi(6,(d-F((i-1)*(j-1),7))/2,D(i)/2,D(j)/2))
 out=F(0)
 for k,w in prices:
  h,mon=divmod(k,60);l=mons[mon];term=w*hooks[h][i-1]*hooks[h][j-1]
  for a,r in zip(l,base):term*=r[a]
  out+=term
 return out
for l,K in ((16,119),(17,42),(18,15)):
 ps=json.loads((P/f'p{l}.json').read_bytes());assert all(0<=k<600 and w>0 for k,w in ps)
 a=[row(i,j,q,s,ps)for i,j,q in rels for s in range(l+1,26)];a=[x for x in a if x is not None];b=[row(i,j,q,s,ps)for i,j,q,s in diag]
 assert max(a)<0 and min(b)>=0
 cap=1-max(b)/max(a);assert K<=cap<K+1
 print('cut',l,'pair rows',len(a),'nonnegative integer multipliers',len(ps),'cap',cap,'integer',K)
print('PASS 2968 near patterns, 131 invariant signatures, exact real tensor prices for all positive-root roles.')
