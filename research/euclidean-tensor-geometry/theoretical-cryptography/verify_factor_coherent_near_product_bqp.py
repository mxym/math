"""Exact rational checks for the weak-vacuum coherent commutator."""
from fractions import Fraction as F
from math import lcm

if not __debug__:
    raise RuntimeError("run without -O")

Z=(0,0)
O=(1,0)
def add(a,b):return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[0],-a[1]
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def conj(a):return a[0],-a[1]
def n2(a):return a[0]**2+a[1]**2
def gsum(xs):
    z=Z
    for x in xs:z=add(z,x)
    return z
def eye(n):return [[O if i==j else Z for j in range(n)] for i in range(n)]
def dg(A):return [[conj(x) for x in r] for r in zip(*A)]
def mm(A,B):
    return [[gsum(mul(x,y) for x,y in zip(r,c)) for c in zip(*B)] for r in A]
def mlin(*xs):
    A=xs[0][0]
    return [[gsum(mul(k,B[i][j]) for B,k in xs) for j in range(len(A[0]))]
            for i in range(len(A))]
def rot(A,c,s):
    return mlin((eye(len(A)),O),(mm(A,A),(c-1,0)),(A,(0,s)))
def scaled(A):
    den=lcm(*(x.denominator for r in A for z in r for x in z))
    return [[tuple(int(x*den) for x in z) for z in r] for r in A],den

def verifying(m,c,s):
    cc=F(m*m-1,m*m+1); ss=F(2*m,m*m+1)
    p=s*s; z=2*p-1; w=2*c*s
    V=[[O,Z,Z],[Z,(0,z),(0,w)],[Z,(0,w),(0,-z)]]
    A=[[Z,O,Z],[O,Z,Z],[Z,Z,Z]]
    B=mm(V,mm(A,dg(V)))
    assert mm(V,dg(V))==eye(3)
    assert B==[[Z,(0,-z),(0,-w)],[(0,z),Z,Z],[(0,w),Z,Z]]
    bracket=mlin((mm(A,B),O),(mm(B,A),(-1,0)))
    assert [v[0] for v in bracket]==[(0,2*z),Z,Z]
    R,T=rot(A,cc,ss),rot(A,cc,-ss)
    assert mm(R,T)==eye(3)
    G=[dg(V),T,V,T,dg(V),R,V,R]
    seq=[scaled(g) for g in G]
    L=(3*m*m)//16
    v=[O,Z,Z];d=1; count=0
    for _ in range(L):
        for C,M in seq:
            v=[gsum(mul(x,y) for x,y in zip(r,v)) for r in C]
            d*=M
            assert sum(map(n2,v))==d*d
            assert m*m*(n2(v[1])+n2(v[2]))<=64*d*d
            count+=1
    y=F(v[0][1],d)
    a=(1-y)/2
    if p>=F(2,3):
        assert a>=F(2,3)
    if p<=F(1,3):
        assert a<=F(1,3)
    return count,int(p>=F(2,3) or p<=F(1,3))

def conditional_words():
    X=[[Z,O],[O,Z]]
    count=0
    for m in (2,3,5,8,13,19,29):
        c=F(m*m-1,m*m+1);s=F(2*m,m*m+1)
        R=rot(X,c,s)
        full=mm(mm(R,R),mm(R,R))
        for a in (0,1):
            for b in (0,1):
                Q=eye(2)
                for u in (0,1):
                    for v in (0,1):
                        d=(-1)**(u+v+u*a+v*b)
                        Q=mm(Q,rot(X,c,d*s))
                assert Q==(full if a and b else eye(2))
                count+=1
    return count

def main():
    points=((F(1),F(0)),(F(24,25),F(7,25)),(F(4,5),F(3,5)),
            (F(3,5),F(4,5)),(F(7,25),F(24,25)),(F(0),F(1)))
    total=prom=0
    for m in (16,27,40):
        for c,s in points:
            a,b=verifying(m,c,s)
            total+=a;prom+=b
    assert prom==12
    assert F(49,100)-(F(49,100)**3)/6>F(47,100)
    print("PASS",total,"exact weak-rotation and controlled-block prefixes;",
          prom,"constant output promises;",conditional_words(),"phase splits")
if __name__=="__main__":
    main()
