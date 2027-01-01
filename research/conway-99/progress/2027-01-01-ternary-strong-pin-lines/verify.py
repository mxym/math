from itertools import product,combinations
V=tuple(product(range(3),repeat=3))
def d(x,y):return sum(a*b for a,b in zip(x,y))%3
def neg(x):return tuple(-a%3 for a in x)
def line(x):return min(x,neg(x))
A={line(x)for x in V if d(x,x)==1}
B={line(x)for x in V if d(x,x)==2}
assert len(A)==3 and len(B)==6
for x in B:
 o=[y for y in B if not d(x,y)]
 assert len(o)==1 and x!=o[0] and x.index(0)==o[0].index(0)
for x,y in combinations(A,2):assert d(x,y)==0
# Order labels f,g,h at a single common pin; put the f endpoint at the origin.
for x,y in product(V,V):
 if x==(0,0,0) or y==(0,0,0) or x==y:continue
 z=tuple((a-b)%3 for a,b in zip(x,y))
 N=[d(t,t) for t in (x,y,z)]
 if 0 in N or N==[2]*3:continue
 if N==[1]*3:assert line(x)==line(y)
 else:assert any(u==v==0 for u,v in zip(x,y))
assert 22+5-9-9==9 and 15+5-7-7==6
print('PASS 3 coordinate directions, 6 diagonal directions, 3 orthogonal pairs; all ternary triangle types')
