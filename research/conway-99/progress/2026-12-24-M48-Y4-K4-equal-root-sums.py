"""Integer certificate for the six-pair collision obstruction (no external dependencies)."""
from itertools import product,combinations
V=list(product(range(3),repeat=2));D=sorted({min(v,tuple(-x%3 for x in v))for v in V if any(v)})
I=(2,4,5,6,7,8);t=[V[i]for i in I];VH=list(product(V,range(3)))
dot=lambda x,y:sum(a*b for a,b in zip(x,y))%3
deps=set()
for x,y in combinations(t,2):
 if tuple((-i-j)%3 for i,j in zip(x,y))in t:
  z=tuple((i-j)%3 for i,j in zip(x,y));deps.add(min(z,tuple(-a%3 for a in z)))
assert set(D)-deps=={(1,1)}
WEIGHTS=[
[0,6,0,0,0,0,-6,0,6,-4,0,0,-4,-12,0,10,0,0,4,0,0,2,0,0,2,0,0,0,2,0,0,2,2,7,0,3],
[0,10,-2,0,-10,0,-12,0,2,-12,-10,-2,0,-12,0,24,0,0,2,0,10,10,0,0,0,0,4,0,4,0,0,4,2,9,0,3],
[0,0,-6,0,0,0,-6,0,6,0,0,-6,-6,-6,0,6,0,0,12,0,0,0,2,0,0,0,2,0,2,0,0,2,4,5,0,1]]
for sign,price in enumerate(WEIGHTS):
 sg=[sign if y==(1,1)else 0 for y in D];m=[]
 for v in V:
  if any(v):
   m.append(1+sum(dot(y,v)==s for y,s in zip(D,sg)))
  else:m.append(2+sg.count(0))
 assert sum(m)==22
 # Also verify these multiplicities have precisely the prescribed word histograms.
 for y,s in zip(D,sg):
  cnt=[sum(n for v,n in zip(V,m)if dot(v,y)==j)for j in range(3)]
  ex=([10,6,6]if not s else [7,9,6]if s==1 else [7,6,9]);assert cnt==ex
 a=[[(h+dot(z,v))%3 for v,h in VH]for z in t]
 E=[[int(v==x)for v,h in VH]for x in V]+a
 L=[[int(u==2)for u in row]for row in a]+[[s*r for s,r in zip(a[i],a[j])]for i,j in combinations(range(6),2)]
 b=m+[16]*6+[4]*6+[12]*15
 assert len(b)==len(price)==36 and min(price[len(E):])>=0
 assert min(sum(q*p for q,p in zip(col,price))for col in zip(*(E+L)))>=0
 gap=-sum(q*p for q,p in zip(b,price));assert gap==(12,12,24)[sign]
 print('missing-triangle fourth direction',sign,'column census',m,'strict integer margin',gap)
print('No six pairs with a common rooted vector sum in the no-Fano design.')
