"""Rational check of the signed-support frame projection and elimination."""
from fractions import Fraction as Q

if not __debug__:
    raise RuntimeError("Assertions required")
angles=(1,2,4,4)
invisible=(3,2,0,2)
balance=(1,0,0,0)
g=tuple(9*k+18*m-56 for k,m in zip(angles,invisible))
assert g==(7,-2,-20,16)
assert [27*i+14-9*k for i,k in [(1,4),(0,0),(0,2)]]==[5,14,-4]
assert (28**2-1,(-8)**2-1)==(783,63)
assert 783+63*3==972
# Projected diagonal entries on the +3 space.
dx=Q(1,14)
dy=Q(5**2-4**2,4410)+Q(14**2-4**2,4410)*Q(2-3,2)
assert dy==Q(-9,490) and 3*dx+4*dy==Q(69,490)

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def verify(f,a,h,d):
    p=f*(f-1)//2
    b,c=p-h-a,h-d
    counts=(a,b,c,d)
    x=f+Q(2*dot(counts,[k*k for k in angles]),14**2)-Q(f*f,44)
    y=f+Q(2*dot(counts,[k*k for k in g]),70**2)-Q(f*f,44)
    z=Q(2*dot(counts,balance)*63,14*70)-Q(f*f,44)
    r=70*f+2*dot(counts,g)
    u2=14*f+2*dot(counts,angles)-Q((14*f)**2,99)-Q(r,63)
    q=9*x+16*y+24*z-Q(3969,972)*(3*dx+4*dy)**2*u2
    assert 34300*q+Q(14151,2)*r==7*(-6535*f*f+190005*f+34311*(a+2*d)-20130*h)
    assert 292*(6535*f*f-190005*f+20130*h)+20130*(1049215+292*(p-h)-18600*f)==lower(f)

def lower(f):
    return 4847200*f*f-432838440*f+21120697950

# Each identity is a linear combination of 1,F,F^2,a,h,d.
for f in (0,1,2):
    verify(f,0,0,0)
for a,h,d in [(1,0,0),(0,1,0),(0,1,1)]:
    verify(2,a,h,d)

assert lower(44)>lower(45)<lower(46)
u=292*34311+20130*2399
v=20130*30223
assert (u,v,lower(45))==(58310682,608388990,11458548150)
assert v<11*u and 196*u<lower(45)<197*u
print("PASS: exact projected diagonal, polynomial identities, integer minimum F=45")
print("PASS: T + 11N >= 197 at rank 38")
