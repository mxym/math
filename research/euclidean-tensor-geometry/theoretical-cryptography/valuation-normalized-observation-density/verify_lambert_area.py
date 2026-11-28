"""Independent geometric excess-area and series-identity checks."""
from fractions import Fraction as F
from itertools import product


def area(p):
    return abs(sum(x*v-y*u for (x,y),(u,v) in zip(p,p[1:]+p[:1])))/2


def excess(p):
    out=[]
    for a,b in zip(p,p[1:]+p[:1]):
        u,v=sum(a)-1,sum(b)-1
        if u>=0:
            out.append(a)
        if u*v<0:
            s=u/(u-v)
            out.append(tuple(x+s*(y-x) for x,y in zip(a,b)))
    return area(out) if out else F(0)


A=[(F(0),F(0)),(F(1),F(0)),(F(0),F(1))]
B=[(F(0),F(0)),(F(1,2),F(1)),(F(1),F(1))]
assert area(A)==F(1,2)
assert excess(B)==F(1,6)
for b,k in product(range(2,13),range(1,17)):
    a=F(1,b**k)
    Bk=[(x,a*y) for x,y in B]
    assert excess(Bk)==a**3/(2*(1+a))
    # Compare two nonadjacent scaled vertical bands without using a plot.
    for x in (F(1,10),F(1,2),F(3,4),F(1)):
        for h in (1,2,3):
            assert a*min(2*x,1)/b**h<=a*x
    T=sum(F(1,b**j)**3/(1+F(1,b**j)) for j in range(1,k+1))
    S=sum(F(1,b**j+1) for j in range(1,k+1))
    G2=(1-F(1,b**(2*k)))/(b*b-1)
    G1=(1-F(1,b**k))/(b-1)
    assert T==G2-G1+S
    # Uniform geometric-series tail for the clipped excess.
    assert F(1,b**(3*k)*(b**3-1)) < F(1,b**k*(b-1))
print("176 exact clipped polygon areas, scale-separation and finite Lambert identities PASS")
