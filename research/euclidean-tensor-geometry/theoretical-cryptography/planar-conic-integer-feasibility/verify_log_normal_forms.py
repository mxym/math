"""Exact commuting nilpotent normal forms and signed base-parameter carries."""
from itertools import product
from fractions import Fraction as F
from random import Random


def m(a,b):
    return [[sum(a[i][k]*b[k][j] for k in range(4))
             for j in range(4)] for i in range(4)]


def eye():
    return [[int(i==j) for j in range(4)] for i in range(4)]


def scale(s,A):
    return [[s*x for x in row] for row in A]


def add(*mat):
    return [[sum(A[i][j] for A in mat) for j in range(4)] for i in range(4)]


def exp(A):
    A2=m(A,A)
    return add(eye(),A,scale(F(1,2),A2),scale(F(1,6),m(A2,A)))


J=[[int(j==i+1) for j in range(4)] for i in range(4)]
J2=m(J,J)
J3=m(J2,J)
W=[[0]*4 for _ in range(4)]
W[3][0]=1
X=[[0]*4 for _ in range(4)]
X[1][0]=1
X[3][1]=-4
X[3][2]=1
Y=[[0]*4 for _ in range(4)]
Y[2][0]=1
Y[3][1]=1
Y[3][2]=2
assert m(X,Y)==m(Y,X)
work=0
for t,u,w in product(range(-4,5),range(-3,4),range(-2,3)):
    A=m(m(exp(scale(t,J)),exp(scale(u,J2))),exp(scale(w,J3)))
    assert [A[i][3] for i in range(4)]==[w+t*u+F(t**3,6),u+F(t*t,2),t,1]
    B=m(m(exp(scale(t,X)),exp(scale(u,Y))),exp(scale(w,W)))
    assert [B[i][0] for i in range(4)]==[1,t,u,w-2*t*t+t*u+u*u]
    work+=1


def digits(x,t,L):
    v=[]
    for _ in range(L):
        x,r=divmod(x,t)
        v.append(r)
    assert not x
    return v


def ev(p,t):
    return sum(a*t**j for j,a in enumerate(p))


rng=Random(9348472)
cases=0
for t in range(2,24):
    for _ in range(100):
        k,L,d=3,4,5
        f=[[rng.randrange(-8,9) for j in range(d)] for i in range(k)]
        z=[rng.randrange(t**L) for i in range(k)]
        v=sum(ev(p,t)*x for p,x in zip(f,z))
        target=v+rng.choice((0,0,0,1,-1,t,-t))
        d_tar=digits(abs(target),t,d+L+8)
        cols=[0]*len(d_tar)
        for p,x in zip(f,z):
            for i,a in enumerate(p):
                for j,b in enumerate(digits(x,t,L)):
                    cols[i+j]+=a*b
        s=1 if target>=0 else -1
        cols=[a-s*b for a,b in zip(cols,d_tar)]
        C=1+sum(abs(a) for p in f for a in p)
        assert all(abs(j)<=C*t for j in cols)
        carry=0
        accept=True
        for a in cols:
            carry,r=divmod(a+carry,t)
            assert abs(carry)<=2*C+1
            if r:
                accept=False
                break
        assert (accept and carry==0)==(target==v)
        cases+=1
print("%d cyclic length-four and %d Hilbert-layer (1,2,1) product checks; %d signed carry identities PASS"%(work,work,cases))
