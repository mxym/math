"""Exact normalized volumes and conductor checks in lattice coordinates."""
from fractions import Fraction as F
from itertools import product


def clip(poly, a, b, c):
    out = []
    for p, q in zip(poly, poly[1:]+poly[:1]):
        pval, qval = c-a*p[0]-b*p[1], c-a*q[0]-b*q[1]
        if pval >= 0:
            out.append(p)
        if pval*qval < 0:
            t = pval/(pval-qval)
            out.append(tuple(x+t*(y-x) for x,y in zip(p,q)))
    return out


def area(poly):
    return abs(sum(p[0]*q[1]-q[0]*p[1]
                   for p,q in zip(poly, poly[1:]+poly[:1])))/2


def triangle(a,b):
    return [(F(0),F(0)), (F(a),F(0)), (F(0),F(b))]


p=triangle(1,2)
q=triangle(2,1)
i=clip(p,1,2,2)
assert area(p)==area(q)==1
assert area(i)==F(2,3)
assert (area(p)/2+area(q)/2-area(i)/4)/2==F(5,12)
assert (area(p)/2+area(q)/2)/2==F(1,2) # Opposite sign labels never overlap.

# In global exponent coordinates these parity sectors each have covolume 4.
# Work instead in that common full-rank lattice basis.
p=triangle(1,F(1,2))
q=triangle(F(1,3),1)
i=clip(p,3,1,1)
assert area(p)==F(1,4) and area(q)==F(1,6) and area(i)==F(7,60)
assert area(p)+area(q)-area(i)==F(3,10)

# The intersection coefficient is zero for incompatible cosets.
for n in range(40):
    even_coset={(2*x,2*y) for x,y in product(range(n+1),repeat=2) if x+2*y<=n}
    odd_coset={(2*x+1,2*y) for x,y in product(range(n+1),repeat=2) if 2*x+y<=n}
    assert not even_coset & odd_coset

# Test the actual generator semigroup against a proved conductor.
# Augment each generator (including unused cost) by a cost coordinate.
g=((4,0,1),(0,4,1),(1,1,1),(0,0,1))
attain={(0,0,0)}
hole_cases=0
for n in range(45):
    image={(a,b) for a,b,t in attain}
    outer={(a,b) for a in range(4*n+1) for b in range(4*n-a+1)
           if a%4==b%4}
    # c=(3,3,3)=3*g[2], followed by the translate of the saturated cone.
    inset={(a+3,b+3) for a in range(4*(n-3)+1)
           for b in range(4*(n-3)-a+1) if a%4==b%4}
    assert inset <= image <= outer
    if outer-image:
        hole_cases += 1
    if n>=4:
        assert len(image)==2*n*n+2
    true={(a,b,n) for a,b in image}
    attain={(a+i,b+j,t+k) for a,b,t in true for i,j,k in g}
assert hole_cases>0
assert area(triangle(4,4))/4==2
print("exact overlap volumes 5/12, 1/2, 3/10; 40 disjoint cosets; 45 conductor slices, %d nonnormal boundary slices PASS"%hole_cases)
