"""Integer/rational checker for the actual nonneighbor 20-site residual."""
from fractions import Fraction as Q
if not __debug__:raise RuntimeError('assertions required')
x,y=1,2
A=lambda i,j:(i&j).bit_count()%2
assert not A(x,y)
U=[p for p in range(1,8)if p!=x and not A(p,y)]
V=[q for q in range(1,8)if q!=y and not A(x,q)]
assert len(U)==len(V)==2 and all(A(p,q) for p in U for q in V)
h=[sum(1 for arr,z in [(U,p),(V,q)]if z in arr)for p in range(1,8)for q in range(1,8)if p!=x and q!=y for _ in range(2-A(p,q))]
assert [h.count(i)for i in range(3)]==[24,24,4]
M=[[52,32,14],[32,40,12],[14,12,14]];d=[20,16,4];s=[Q(98,319),Q(69,319),Q(-66,319)]
assert [sum(x*y for x,y in zip(row,s))for row in M]==d
n=sum(x*y for x,y in zip(d,s));assert n==Q(2800,319)
assert 6*6**2+14*6<6**2*n
v=5;gap=6*v*v+14*v-v*v*n
ds=[min(r%319,(-r)%319)for h in range(3)for a in range(2)for r in (v*(98+69*h-66*a),)]
assert min(ds)==96 and gap==Q(180,319) and 52*Q(96,319)**2>gap
print('PASS: cell ledger 24/24/4, projection 2800/319; residual at five 180/319 vs 52(96/319)^2; at most four.')
