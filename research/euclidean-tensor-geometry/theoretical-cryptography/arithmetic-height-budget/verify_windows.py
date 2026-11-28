"""Exact common finite-place progression and Archimedean product windows."""
from fractions import Fraction as Q
from itertools import product
from math import gcd

finite_panels=0
for m in range(1,1010,30):
    f=(m+1)**2*7**m+(m+1)*Q(2,3)**m+(m+2)*Q(1,3)**m+(m+3)*Q(1,5)**m
    top=(m+1)**2*105**m
    assert f.denominator==15**m
    assert gcd(f.numerator,15)==1 and top<=f.numerator<=2*top
    assert f.numerator>f.denominator
    finite_panels+=1

def add(x,y): return (x[0]+y[0],x[1]+y[1])
def sub(x,y): return (x[0]-y[0],x[1]-y[1])
def mul(x,y): return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def norm2(x): return x[0]**2+x[1]**2
def conj(x): return (x[0],-x[1])
def div(x,y):
    k=norm2(y)
    z=mul(x,conj(y))
    return (z[0]/k,z[1]/k)
def summ(seq):
    z=(Q(0),Q(0))
    for x in seq: z=add(z,x)
    return z
def powg(a,k):
    r=(Q(1),Q(0))
    while k:
        if k&1:r=mul(r,a)
        a=mul(a,a); k//=2
    return r
def inverse(A):
    m=len(A)
    A=[list(r)+[(Q(i==j),Q(0)) for j in range(m)] for i,r in enumerate(A)]
    for j in range(m):
        k=next(k for k in range(j,m) if norm2(A[k][j]))
        A[j],A[k]=A[k],A[j]
        p=A[j][j]
        A[j]=[div(x,p) for x in A[j]]
        for i in range(m):
            if i==j: continue
            a=A[i][j]
            A[i]=[sub(x,mul(a,y)) for x,y in zip(A[i],A[j])]
    return [r[m:] for r in A]

# Two oscillatory leading place factors on a single progression; no
# independently chosen well-conditioned indices at different places.
T=5; r=1
a=(Q(3,5),Q(4,5)); b=(Q(5,13),Q(12,13))
phases=[mul(x,y) for x,y in product((a,conj(a)),(b,conj(b)))]
bases=[powg(x,T) for x in phases]
coeffs=[powg(x,r) for x in phases]
assert len(set(bases))==4 and all(norm2(x)==1 for x in bases+coeffs)
V=[[powg(x,i) for x in bases] for i in range(4)]
Vinv=inverse(V)
c=1/max(sum(abs(x)+abs(y) for x,y in row) for row in Vinv)
arch_panels=0; comparisons=0
for u in range(90):
    z=[summ(mul(t,powg(x,u+k)) for x,t in zip(bases,coeffs)) for k in range(4)]
    assert max(map(norm2,z))>=c*c
    for k in range(4):
        n=r+T*(u+k)
        A=add(powg(a,n),powg(conj(a),n)); B=add(powg(b,n),powg(conj(b),n))
        assert A[1]==B[1]==0
        assert abs(A[0])<=2 and abs(B[0])<=2 and z[k]==mul(A,B)
        if norm2(z[k])>=c*c:
            assert abs(A[0])>=c/2 and abs(B[0])>=c/2
            comparisons+=1
    arch_panels+=1

# For a fixed integral quadratic-unit recurrence the single growing
# real place contributes exponent 1/2, not one.
def mul2(x,y):
    a,b=x; c,d=y
    return a*c+2*b*d,a*d+b*c
z=(1,0); quadratic=0
for n in range(1,61):
    z=mul2(z,(1,1))
    a,b=z
    assert a*a-2*b*b==(-1)**n
    A,B=n*a,n*b
    # Product of the two real absolute values is n^2. Check directly
    # that A+B sqrt(2)>1 and |A-B sqrt(2)|<=1 by squaring bounds.
    assert A>=1 and B>=1
    assert (A-1)**2 <= 2*B*B <= (A+1)**2
    assert abs(A*A-2*B*B)==n*n
    quadratic+=1
print("simultaneous exact denominator windows:",finite_panels,"; Archimedean windows:",arch_panels,"; common good hits:",comparisons)
print("quadratic integral embedding fixtures:",quadratic)
