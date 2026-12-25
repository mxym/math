"""Exact moment, station, and common-center shadow identities."""
from fractions import Fraction as F
from itertools import product
from math import comb
# Polynomials in the three-dimensional adjacency algebra I,A,11^T.
def mul(U,V):
    i,a,j=U; k,b,h=V
    return (i*k+12*a*b,i*b+k*a-a*b,i*h+k*j+2*a*b+14*(a*h+b*j)+99*j*h)
def affine(u,v,K=1):
    return tuple(x+K*y for x,y in zip(u,v))
B=(-1,F(1,2),0)  # (A-2I)/2
assert mul(B,B)==(4,F(-5,4),F(1,2))
assert mul(B,(3,1,0))==(3,0,1)
assert 22-17==5
assert sum([8,8,18,14,1,6,44])==99
degrees=list(zip([8,8,18,14,1,6,44],[5,3,2,8,8,6,5]))
assert sum(n*d for n,d in degrees)==34*14
assert sum(n*d for n,d in degrees[:3])==100
assert 14+8==22 and 2*(6+2*8)==44
# Expand all cross moment identities, for formal s,E, and all binary incidences.
for s,E in product(range(23),range(0,311,2)):
    L=4*s-F(5,4)*E+F(22**2,2)-2*6*22+99
    zL=F(E,2)-s-22
    assert L==77+4*s-F(5,4)*E
    for v1,v2,xy,adj in product(range(2),repeat=4):
        # v1=[x in Z_w], v2=[y in Z_q]. Test arbitrary j; Jq(y) cancels.
        j=11
        for Jy in [0,1]:
            lhs=5*34+3*(zL+v1)+3*Jy+(5+3*v2+3*xy+adj-3*Jy)-3*j
            rhs=109+F(3,2)*E-3*s-3*j+3*(v1+v2+xy)+adj
            assert lhs==rhs
out=[]
for p in range(21):
    cross=2*11*11+21*4-7*p
    single=2*11*11+21*11-14*2
    assert single==445 and cross==326-7*p
    diff=2*(single-cross)-8*2*7*(11-4)+16*26
    assert diff==14*p-130
    hw=cross-6*7*4+9*9-2*121+99
    assert hw==96-7*p
    h=2*38+2*hw
    assert h==268-14*p
    ok=(diff>=22 and diff!=24 and h>=46 and h-2*(7*2+2*4)+23!=37)
    if not ok:continue
    E=p+2*(p+16)+p-4
    assert E==4*(p+7)
    j=77+4*9-5*E//4-1
    zj=E//2-9-22
    jj=109+3*E//2-3*9-3*j+3
    assert (j,zj,jj)==(77-5*p,2*p-17,21*p-104)
    out.append((p,j,zj,jj))
assert out==[(12,17,7,148),(13,12,9,169),(14,7,11,190)]
def mom(m,P):
    return 34*m+77*m*(m-1)-10*P,22*m+9*m*(m-1),8*m-17*m*(m-1)+4*P
def integral(m,P,u,v):
    J,Z,C=mom(m,P)
    return (4*J+Z-4*C
            +(2*u-1)*16*m+14*u*(u-1)
            +(2*v-1)*30*m+84*v*(v-1))
for P in range(72,85):
    assert integral(4,P,-4,-1)==4636-56*P
assert integral(4,83,-4,-1)==-12 and integral(4,84,-4,-1)==-68
def valid(m,P):
    J,Z,C=mom(m,P)
    X=21*J-265*m*m; Y=21*Z-121*m*m; W=21*C-143*m*m
    if min(X,Y)<0 or X*Y<W*W:return False
    # Optimal independent integer shifts are among these four neighbors.
    near=-16*m//14; far=-30*m//84
    return all(integral(m,P,u,v)>=0 for u in range(near-1,near+3)
               for v in range(far-1,far+3))
bounds=[max(P for P in range(12*comb(m,2),14*comb(m,2)+1) if valid(m,P))
        for m in range(4,16)]
assert bounds==[82,135,200,278,369,473,589,718,859,1013,1181,1360]
print('PASS: true J=34 / 50 edges;',out,'; m=4..15',bounds)
