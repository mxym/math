"""Exact integer checks supporting the rank-38 native-070 exchange graph."""
from itertools import product

# All pairs of different signed (16-)canditates in one fixed inverse.
allowed=[t for t in range(-8,9) if (32-2*t)%14==0 and 32-2*t>=28]
assert allowed==[-5,2]
# Fano lifts cannot agree in residue.
assert not any(t%7==0 for t in [-4,-2,-1,1,2,4])
# Norm and price for H=sum_i h_i; coordinates of x,y have Gram [26,17;17,26].
def price(m,j,H,u,v):
    return H*H*(2*m*m+14*m-14*j)+26*(u*u+v*v)+34*u*v+16*m*H*(u+v)
def jrange(m):
    return [j for j in range(1+m*(m-1)//2) if 84*m*m<=1204*(m-j)]
assert jrange(14)==[0] and not jrange(15) and jrange(13)==[0,1]
assert price(14,0,1,-3,-3)==18 and price(14,0,1,-2,-3)==10
assert price(13,1,1,-2,-2)==18 and price(13,1,1,-3,-2)==8
assert price(13,0,1,-3,-2)==price(13,0,1,-2,-3)==22
assert (44-18)//2==13
assert 26+26+34==86
for norm,short,record_radius in [(14,20,10),(16,18,9)]:
    # cross-chord x,y in the >emitted projective pair; its true short/long halves.
    assert short==2*record_radius and norm+short==34
    assert 70+norm==104-short # 2*norm+70 = w^2+norm
    # w,w' are the two emitted r=r0 edges; a=(w-w')/2, h=(w+w')/2.
    wn=70+norm
    ww=norm-70
    assert (wn+ww)//2==norm and (wn-ww)//2==70
    assert (wn+short)//4==26
# C4: suppressing the common 018 direction and orienting equal w-residue.
assert 3*86+6*(-54)<0
for t in allowed:
    c=86-2*16-2*16+4*t
    assert c in (2,30)
    assert 3*86+2*(c-108) not in (0,86)
# C4/triangle Moore consumption; formula is integral/use degree equalization.
def max_edges(n):
    return max(e for e in range(1+n*(n-1)//2) if
               ((n-(2*e)%n)*((2*e)//n)**2+(2*e)%n*((2*e)//n+1)**2)<=n*(n-1))
assert [max_edges(n) for n in range(1,8)]==[0,1,2,3,5,6,8]
print("PASS: two chord colors; Fano inverse 1; 016 inverse 13 with terminal 022 pair; no triangle or 4-cycle")
