"""Finite five-dimensional data in the common-point case."""
from verify import *
from math import prod
from pathlib import Path
def rk(A):
 rows=[list(x)for x in A]
 k=0
 for j in range(len(rows[0])):
  idx=next((i for i in range(k,len(rows))if rows[i][j]),None)
  if idx==None:continue
  rows[k],rows[idx]=rows[idx],rows[k]
  for i in range(k+1,len(rows)):
   z=rows[i][j]*rows[k][j]%3
   if z:rows[i]=[(x-z*y)%3 for x,y in zip(rows[i],rows[k])]
  k+=1
 return k
def add(x,y,a=1):return tuple((v+a*w)%3 for v,w in zip(x,y))
def mono(x,v):return prod(a**b for a,b in zip(x,v))%3
Y=list(product(range(3),repeat=5))
F=[y for y in Y if any(y) and y==norm(y)]
assert len(F)==121 and len(Y)==243
M=[v for v in Y if sum(v) in (1,3)]
N=[v for v in Y if sum(v) in (2,4)]
odd={p:[mono(p,v)for v in M]for p in F}
even={p:[mono(p,v)for v in N]for p in F}
def profile(s):
 A=[x for i,x in enumerate(Hill)if not (s>>i&1)]
 B=[[sum(x[i]*x[j]for x in A)%3 for j in range(6)]for i in range(6)]
 b=norm(next(u for u in B if any(u)))
 assert b in A and B==[[i*j%3 for i in b]for j in b]
 k=b.index(1)
 h={}
 for p in F:
  n=p[:k]+((-dot(p,b[:k]+b[k+1:]))%3,)+p[k:]
  assert not dot(n,b)
  h[p]=sum(not dot(n,x)for x in A)
 assert Counter(h.values())=={18:44,15:66,9:11}
 return b,h
def lines():
 return sorted({tuple(sorted((p,q,norm(add(p,q)),norm(add(p,q,-1)))))for p,q in combinations(F,2)})
def control():
 assert __debug__
 assert sha256(Path('verify.log').read_bytes()).hexdigest()=='9c2e7028a26803e7de3524a1a410cd719ebec75af454dbbb527e0b755417a333'
 assert sha256(Path('verify.py').read_bytes()).hexdigest()=='f0161da4ef789d1b2bea61695044790461225a52f9ed06ba675f2ab9abfb8c32'
 assert len(M)==rk(list(odd.values()))==35
 assert len(N)==rk(list(even.values()))==60
 assert all((v**3-(0,1,-1)[v%3])%9==0 and (2*v**2-v**4-int(v%3!=0))%9==0 for v in range(-5,6))
 L=lines();assert len(L)==1210
 cnt=0
 for row in Path('verify.log').read_text().splitlines():
  if not row.startswith('ROW ') or row.split()[2]!='1':continue
  s=int(row.split()[1]);b,h=profile(s)
  assert ''.join(map(str,b))==row.split()[3]
  W=[p for p in F if h[p]==18]
  u=rk([odd[p]for p in W]);v=rk([even[p]for p in W])
  assert (u,v)==(35,44)
  edges=[tuple(p for p in line if h[p]==15)for line in L if sorted(h[p]for p in line)==[15,15,18,18]]
  assert len(edges)==len(set(edges))==308
  print('FLAG',s,row.split()[3],u,v,len(edges),sha256(repr(edges).encode()).hexdigest())
  cnt+=1
 assert cnt==80
 for h in (15,9):
  possible=set()
  for x,y in product(range(0,46-h+1,3),repeat=2):
   z=72-x-y
   if 0<=z<=46-h and (x-y)%9==(x-z)%9==0:possible.add(tuple(sorted((x,y,z))))
  expected={tuple(sorted((24-3*c,24-3*c,24+6*c)))for c in (range(-2,2)if h==15 else range(-4,3))}
  if h==9:expected|={(9,27,36),(15,24,33)}
  for a in sorted(possible):
   m=[(z-24)//3 for z in a]
   q=sum(z*z for z in m);assert q%6==0
   print('TRIPLE',h,a,(-m[0])%3,q//6)
  assert possible==expected
 print('PASS',cnt)
if __name__=='__main__':control()
