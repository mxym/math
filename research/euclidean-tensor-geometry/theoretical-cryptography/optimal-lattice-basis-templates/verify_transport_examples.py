"""An off-diagonal local transport and exact rational-template count."""
from fractions import Fraction as Q
from itertools import product
from math import gcd

def mm(A,B):
    return tuple(tuple(sum(a*b for a,b in zip(row,col)) for col in zip(*B)) for row in A)

def det(A):
    return A[0][0]*A[1][1]-A[0][1]*A[1][0]

identity=((1,0),(0,1))
def addword(a,z,odd):
    def E(i,l):
        return ((1,l),(0,1)) if i==1 else ((1,0),(l,1))
    result=E(1,-z) if odd else identity
    for i,c in ((1,a),(2,-Q(1,a)),(1,a),(1,-1),(2,1),(1,-1)):
        result=mm(result,E(i,c*z))
    return result

panels=0
for t in list(range(-90,91))+[10**10+17,-10**10-16]:
    even=(1-t)**8
    odd=t**8
    assert even%16==(1-t%2) and odd%16==t%2
    D=mm(mm(addword(2,even,False),addword(2,odd,True)),((Q(1,2),0),(0,1)))
    assert det(D)==Q(1,2)
    B=((1,t),(0,2))
    W=mm(B,D)
    assert det(W)==1 and all(Q(x).denominator==1 for row in W for x in row)
    panels+=1

checks=0
for B in (31,100,361,1000):
    direct=sum(Q(x,y).denominator==1 for y in range(1,B+1) for x in range(1,B+1))
    assert direct==sum(B//y for y in range(1,B+1))
    checks+=direct

# Kernel of (X,Y,Z): this particular polynomial pair is primitive exactly when |x|=1.
# Its wedge is x times the primitive direction (before specialising the gcd).
plane=0
for x,y,z in product(range(-9,10),repeat=3):
    if (x,y,z)==(0,0,0):
        continue
    a=(-y,x,0); b=(-z,0,x)
    w=(a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
    assert w==(x*x,x*y,x*z)
    assert (gcd(*w)==1)==(abs(x)==1)
    plane+=1
print("off-diagonal determinant-preserving transport panels, exact quotient count:",panels,checks)
print("nonfree example wedge checks:",plane)

# Sharp degree panel for the linear frame (X,Y; p,0; 0,p).
def basis_status(p,x,y,V):
    a,b=V[0]; c,d=V[1]
    assert det(V)==1
    W=((Q(x*a+y*c,p),x*b+y*d),(a,p*b),(c,p*d))
    assert tuple(W[i][0]*W[j][1]-W[j][0]*W[i][1] for i,j in ((0,1),(0,2),(1,2)))==(-y,x,p)
    integral=all(Q(v).denominator==1 for row in W for v in row)
    return integral,integral and gcd(x,y,p)==1

primes=(2,3,5,7,11,17,31)
degree_one=sharp=groups=0
for p in primes:
    h=max(2,p-1)
    for x,y in product(range(-p,p),repeat=2):
        A=x**(p-1)+y*x**(h-1)
        quo=x**(2*(p-1)-h)+2*y*x**(p-2)+y*y*x**(h-2)
        V=((1-A,-quo),(x**h,1+A))
        assert x*V[0][0]+y*V[1][0]==x-x**p
        assert basis_status(p,x,y,V)==(True,gcd(x,y,p)==1)
        sharp+=1

    C=tuple(((1,0),(a,1)) for a in range(p))+(((0,-1),(1,0)),)
    for U in C:
        assert sum(basis_status(p,x,y,U)[1] for x,y in product(range(p),repeat=2))==p-1
        degree_one+=1

    for d in sorted({2,min(3,p),p}):
        todo=list(range(1,p))
        while todo:
            A,todo=todo[:d-1],todo[d-1:]
            lifts=[pow(a,-1,p) for a in A]
            s1=-sum(lifts)
            s2=sum(u*v for i,u in enumerate(lifts) for v in lifts[i+1:])
            for x,y in product(range(p),range(-2,3)):
                R=1
                for k in lifts:
                    R*=1-k*x
                a=R-x*y
                b=s1-y
                c=x*x
                e=1-b*x
                numerator=a*e-1
                if x:
                    assert numerator%c==0
                    f=numerator//c
                else:
                    f=s2-b*b
                expect = (x==0 or x in A)
                if d==2:
                    assert x*f+y*e==y-s1*x*(s1-y)
                assert basis_status(p,x,y,((a,f),(c,e)))==(expect,expect and gcd(x,y,p)==1)
                groups+=1
print("prime-degree complete samples, degree-one line classes, intermediate group panels:",sharp,degree_one,groups)
