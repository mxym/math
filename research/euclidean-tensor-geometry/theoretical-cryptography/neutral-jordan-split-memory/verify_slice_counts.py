"""Exact period-one two-dimensional slice formula and split residual check."""
from itertools import product
from fractions import Fraction as F
from math import isqrt

def slice_interval(n,R,y,reverse=False):
    if abs(y)>n*R:return None
    q,r=divmod(y+n*R,2*R)
    lo=-R*n*(n-1)//2+R*q*(q-1)+r*q
    hi=(n-1)*y-lo
    if reverse:lo,hi=-y-hi,-y-lo
    return lo-n*R,hi+n*R

def slice_set(n,R,reverse=False):
    out=set()
    for y in range(-n*R,n*R+1):
        a,b=slice_interval(n,R,y,reverse)
        out.update((x,y) for x in range(a,b+1))
    return out

def brute(n,R,reverse=False):
    D=list(product(range(-R,R+1),repeat=2))
    states={(0,0)}
    for _ in range(n):
        if not reverse:
            states={(x+y+a,y+b) for x,y in states for a,b in D}
        else:
            states={(x-y-a+b,y-b) for x,y in states for a,b in D}
    return states

def count(n,m,R):
    c=0
    for y in range(-min(n,m)*R,min(n,m)*R+1):
        a,b=slice_interval(n,R,y);p,q=slice_interval(m,R,y,True)
        c+=max(0,min(b,q)-max(a,p)+1)
    return c

panels=states=pairs=0
for R in (1,2,4):
    P=[];Q=[]
    for n in range(1,8):
        p=brute(n,R);q=brute(n,R,True)
        assert p==slice_set(n,R) and q==slice_set(n,R,True)
        P.append(p);Q.append(q);panels+=2;states+=len(p)+len(q)
    for n,p in enumerate(P,1):
        for m,q in enumerate(Q,1):
            assert count(n,m,R)==len(p&q)
            pairs+=1
print("direct lattice-state/slice panels, states, split pairs:",panels,states,pairs)

# No floating point in comparison with (4 sqrt(2)-5)/3.
den=10**30;a=isqrt(2*den**2)
lo=F(4*a-5*den,3*den);hi=F(4*a+4-5*den,3*den)
limits=0;errors=[]
for R in (1,3,5):
    grew=[]
    for n in (128,256,512,1024,2048,4096,8192):
        v=F(count(n,n,R),R**2*n**3)
        # In this example the finite row formula has O(1/n) normalized error.
        assert lo-10*F(1,n) < v < hi+10*F(1,n)
        grew.append(v);limits+=1
    err=max(abs(grew[-1]-lo),abs(grew[-1]-hi))
    assert err < F(1,1000)
    errors.append((R,(err*10**6).__ceil__()))
print("exact-radical comparison panels and last error ceilings (ppm):",limits,errors)
