from itertools import combinations, product
def cycle(v,s):
 t=1
 for x,y in zip(v,v[1:]+v[:1]): t*=s[tuple(sorted((x,y)))]
 return t
E=list(combinations(range(4),2))
for e in product((-1,1),repeat=6):
 s=dict(zip(E,e));cs=[cycle(v,s)for v in ([0,1,2,3],[0,1,3,2],[0,2,1,3])]
 assert cs[0]*cs[1]*cs[2]==1 and 1 in cs
for s in product((-1,1),repeat=3): assert s.count(1)>=2 or s.count(-1)>=2
from fractions import Fraction as F
for t in range(16,38,2):
 d=10-F(t,4); a=18-F(t,4)
 assert F(t,4)+3*a-6*d==t-6 and a-2*d==F(t,4)-2
assert 18-F(24,4)==12 and F(24,4)-2==10-F(24,4)==4
shelves=[16,*range(20,42,2)]
def partners(q):return [(a,b)for a,b in combinations(shelves,2)if q+a+b==72]+[(a,a)for a in shelves if q+2*a==72]
for q,absent,partner in [(26,[20,22],(16,30)),(28,[20,22],(16,28)),(28,[22,24],(16,28)),(34,[],(16,22)),(36,[],(16,20))]:
 assert [x for x in partners(q)if not set(absent)&set(x)]==[partner]
print('PASS all 64 signed K4s, two-path obstruction, all integral norm identities, five physical shell tests')

