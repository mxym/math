"""Rational slice transport and independent exact lattice-clock arithmetic."""
from fractions import Fraction as F
from math import gcd, lcm
from random import Random

def mul(a,b):
    x,y,z=a
    i,j,k=b
    return x+i,y+j,z+k+x*j
def inv(a):
    x,y,z=a
    return -x,-y,x*y-z
def dil(t,a):
    x,y,z=a
    return t*x,t*y,t*t*z
def vol(t):
    return t*(1-t)

rng=Random(4121401)
transport_checks=0
det_checks=0
erosion_checks=0
for _ in range(1600):
    p=F(rng.randrange(50,151),200)
    q=p+F(rng.randrange(-12,13),240)
    d=abs(p-q)
    eps=5*d
    u=F(1,2) if not eps else (q-(1-eps)*p)/eps
    assert eps<1 and 0<=u<=1
    inc=(eps*u,eps*(1-u),eps*eps*u*(1-u)/2)
    points=[(p,1-p,z) for z in (0,vol(p),F(rng.randrange(257),256)*vol(p))]
    moved=[]
    for point in points:
        m=mul(dil(1-eps,point),inc)
        assert m[:2]==(q,1-q) and 0<=m[2]<=vol(q)
        assert dil(1/(1-eps),mul(m,inv(inc)))==point
        moved.append(m)
        transport_checks+=1
    assert moved[1][2]-moved[0][2]==(1-eps)**2*vol(p)
    assert abs(vol(p)-vol(q))<=d
    det_checks+=1
    if eps:
        # Pull back a point in a smaller vertical neighbourhood. Both
        # coordinates stay in exact fibres; no numerical membership test.
        center=points[2]
        h=min(center[2],vol(p)-center[2])*(1-eps)**2
        for sign in (-1,1):
            m=moved[2]
            dpoint=(m[0],m[1],m[2]+sign*h)
            x=dil(1/(1-eps),mul(dpoint,inv(inc)))
            assert 0<=x[2]<=vol(p) and 0<=dpoint[2]<=vol(q)
            erosion_checks+=1

progression_cases=0
clock_checks=0
for _ in range(175):
    a,b,c=rng.randrange(1,12),rng.randrange(-15,16),rng.randrange(1,12)
    q=F(rng.randrange(-13,14),rng.randrange(1,10))
    k=lcm(a,q.denominator)
    bmod=int(k*q)-(k//a)*b
    period=k*(c//gcd(c,bmod))
    for n in range(401):
        m=n*q
        member=(n%a==0 and m.denominator==1 and (m-n//a*b)%c==0)
        assert member==(n%period==0)
        clock_checks+=1
    progression_cases+=1
print("exact transports / volume determinants / inverse vertical checks:",
      transport_checks,det_checks,erosion_checks)
print("slope-period fixtures / individual lattice-clock tests:",
      progression_cases,clock_checks)
