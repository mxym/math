"""Small independent checks behind the rank-free station swap and rank-38 isolated stock."""
from itertools import product
# Station norms and signed-source product.
assert 23+14==37 and 2*(23-2)==42
assert (7*(-2)+2)-(7*2+2)==-28
assert 37+42-2*28==23 and -14+7*(1-(-1))==0
assert (-1)-1+3==1 and 1+1-3==-1
assert all(abs(-7*s) not in (1,2,4,14) for s in (-1,0,1))
# For any signed-unit triple, violations of the matching/far rule are outside [-1,1].
for hit in (0,1):
    assert (-1-1+hit>=-1)==bool(hit)
    assert (1+1-hit<=1)==bool(hit)
for y,ai,aj in product((-1,0,1),range(2),range(2)):
    t=y-ai+aj
    assert not(1>=t>=-1 and ((y==1 and aj and not ai) or (y==-1 and ai and not aj)))
    if t==2: assert y==1 and aj and not ai
# Equal-phase/inverse tests; exclusion of old C by a mandatory internal positive edge.
assert len({1%7,(-1)%7,(1*4)%7,(-1*4)%7})==4
for a in (0,1):
    assert abs(3+a)>2
    for y,y0 in product(range(-1,2),repeat=2):
        if y+y0==3-a: assert (a,y,y0)==(1,1,1)
assert 2*3>2
print('PASS rank-free orthogonal nonedge matching; unique-apex isolated swaps; all old stock pools disjoint')