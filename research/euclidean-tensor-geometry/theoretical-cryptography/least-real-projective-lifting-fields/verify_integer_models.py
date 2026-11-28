"""Build integer projective generators and verify the sharpness fixtures."""
from fractions import Fraction
from itertools import product
from math import gcd

def eye(n):
    return tuple(tuple(int(i==j) for j in range(n)) for i in range(n))

def from_columns(cols):
    return tuple(zip(*cols))

def mm(A,B):
    cols=tuple(zip(*B))
    return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in cols) for row in A)

def add(A,B):
    return tuple(tuple(x+y for x,y in zip(a,b)) for a,b in zip(A,B))

def sc(c,A):
    return tuple(tuple(c*x for x in row) for row in A)

def pw(A,k):
    R=eye(len(A))
    while k:
        if k&1: R=mm(R,A)
        k//=2
        if k: A=mm(A,A)
    return R

def proj(A):
    flat=sum(A,())
    g=gcd(*flat)
    if next(x for x in flat if x)<0: g=-g
    return tuple(x//g for x in flat)

def det(A):
    a=[list(map(Fraction,row)) for row in A]
    ans=Fraction(1)
    for i in range(len(a)):
        j=next((j for j in range(i,len(a)) if a[j][i]),None)
        if j is None: return 0
        if j!=i:
            a[i],a[j]=a[j],a[i]; ans=-ans
        x=a[i][i]
        ans*=x
        for j in range(i+1,len(a)):
            c=a[j][i]/x
            for k in range(i+1,len(a)):
                a[j][k]-=c*a[i][k]
    assert ans.denominator==1
    return int(ans)

def col(n,idx,val=1):
    return tuple(val if k==idx else 0 for k in range(n))

odd=(1,3,5,7,9,15)
for d in odd:
    A=from_columns([col(d,(j+1)%d,2 if j==d-1 else 1) for j in range(d)])
    assert pw(A,d)==sc(2,eye(d)) and abs(det(A))==2
    assert len({proj(pw(A,k)) for k in range(d)})==d
print("Eisenstein companion fixtures: 6 odd dimensions, exact orders 1/3/5/7/9/15")

def shift(d,t,which):
    assert d==3
    n=9
    cols=[]
    for i,j in product(range(3),repeat=2):
        if which==0:
            k=3*((i+1)%3)+j; s=t if i==2 else 1
        else:
            k=3*i+(j+1)%3; s=t if j==2 else 1
        cols.append(col(n,k,s))
    return from_columns(cols)

def left_q_in_E():
    return from_columns([col(6,2*((i+1)%3)+j,2 if i==2 else 1)
                         for i,j in product(range(3),range(2))])

def z_power_in_block(i,k):
    k%=3
    if k<2: return col(6,2*i+k)
    return tuple(-x for x in add((col(6,2*i),),(col(6,2*i+1),))[0])

A0=shift(3,2,0)
B0=shift(3,3,1)
C0=eye(9)
A1=left_q_in_E()
C1=from_columns([z_power_in_block(i,j+1) for i,j in product(range(3),range(2))])
sigma=from_columns([z_power_in_block(i,i+j) for i,j in product(range(3),range(2))])
B1=mm(add(eye(6),A1),sigma)

def direct(A,B):
    return tuple(tuple(row)+(0,)*len(B) for row in A) + tuple(
        (0,)*len(A)+tuple(row) for row in B)

for A,B,C in [(A1,B1,C1),(direct(A0,A1),direct(B0,B1),direct(C0,C1))]:
    d=len(A)
    I=eye(d)
    assert pw(A,3)==sc(2,I) and pw(B,3)==sc(3,I) and pw(C,3)==I
    assert mm(B,A)==mm(C,mm(A,B)) and mm(A,C)==mm(C,A) and mm(B,C)==mm(C,B)
    assert proj(C)!=proj(I)
    assert (det(A),det(B),det(C))==(2**(d//3),3**(d//3),1)
    words={proj(mm(mm(pw(A,i),pw(B,j)),pw(C,k))) for i,j,k in product(range(3),repeat=3)}
    assert len(words)==27
    for i,j,k in product(range(3),repeat=3):
        # The integer trace and the normalized trace have the same
        # vanishing. For the central matrices the scale is one.
        v=mm(mm(pw(A,i),pw(B,j)),pw(C,k))
        t=sum(v[h][h] for h in range(d))
        assert t==(0 if i or j else d if k==0 else d-9)
print("cubic norm fixtures: dimensions 6 and 15, 27 projective classes each, lifting degree 9")

def kron(A,B):
    return tuple(tuple(A[i][j]*B[k][l] for j in range(len(A)) for l in range(len(B)))
                 for i in range(len(A)) for k in range(len(B)))

parameters=((3,4),(5,6),(7,8))
assert tuple(x*x-a for a,x in parameters)==(13,31,57)
for k in range(1,4):
    d=2**k
    generators=[]
    for i,(a,x) in enumerate(parameters[:k]):
        for T,v in [(((0,a),(1,0)),a),(((x,-a),(1,-x)),x*x-a)]:
            M=kron(kron(eye(2**i),T),eye(2**(k-i-1)))
            assert pw(M,2)==sc(v,eye(d))
            assert abs(det(M))==v**(d//2)
            generators.append(M)
    words={eye(d)}
    for M in generators:
        words |= {mm(M,W) for W in words}
    assert len({proj(W) for W in words})==d*d
print("quadratic tensor fixtures: dimensions 2/4/8, 4/16/64 projective classes")
