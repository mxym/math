#!/usr/bin/env python3
"""Exact moment fixtures for Gaussian-ended matrix covariance signatures."""
from fractions import Fraction as R
from itertools import combinations, product
from random import Random


def matmul(a,b):
    cols=list(zip(*b))
    return [[sum(x*y for x,y in zip(row,col)) for col in cols] for row in a]


def madd(a,b):
    return [[v+w for v,w in zip(x,y)] for x,y in zip(a,b)]


def mscale(a,b):
    return [[b*v for v in row] for row in a]


def eye(n):
    return [[R(i==j) for j in range(n)] for i in range(n)]


def trace(a):
    return sum(row[i] for i,row in enumerate(a))


def det(a):
    a=[list(map(R,row)) for row in a]
    out=R(1)
    for i in range(len(a)):
        if not a[i][i]:
            j=next((j for j in range(i+1,len(a)) if a[j][i]),None)
            if j is None: return R(0)
            a[i],a[j]=a[j],a[i]
            out=-out
        out*=a[i][i]
        for j in range(i+1,len(a)):
            if not a[j][i]: continue
            c=a[j][i]/a[i][i]
            a[j]=[v-c*w for v,w in zip(a[j],a[i])]
    return out


def inv(a):
    n=len(a)
    aug=[list(row)+e for row,e in zip(a,eye(n))]
    for i in range(n):
        j=next(j for j in range(i,n) if aug[j][i])
        aug[i],aug[j]=aug[j],aug[i]
        c=aug[i][i]
        aug[i]=[v/c for v in aug[i]]
        for j in range(n):
            if i==j or not aug[j][i]: continue
            c=aug[j][i]
            aug[j]=[v-c*w for v,w in zip(aug[j],aug[i])]
    return [row[n:] for row in aug]


def sbasis(p):
    return [(i,i) for i in range(p)]+list(combinations(range(p),2))


def wrtsym(x):
    return [[R(u*v-(i==j)) for j,v in enumerate(x)] for i,u in enumerate(x)]


def coord(a):
    return [a[i][j] for i,j in sbasis(len(a))]


def co(a,b):
    return sum(x*y for x,y in zip(a,b))


def cov(law):
    # Upper-triangle coordinates have metric 1 on diagonals and 2 on
    # off-diagonals; C=M G in these coordinate bases.
    p=len(law[0][0])
    w=[1]*(p)+[2]*(p*(p-1)//2)
    tab=[(coord(wrtsym(v)),u) for v,u in law]
    assert all(sum(r*x[j] for x,r in tab)==0 for j in range(len(w)))
    return [[sum(r*x[i]*x[j] for x,r in tab)*w[j]
              for j in range(len(w))] for i in range(len(w))]


def product_law(p,a):
    return [(tuple(z for z,w in d),prod(w for z,w in d))
            for d in product(a,repeat=p)]


def prod(it):
    o=1
    for x in it: o*=x
    return o


g=[(-2,R(1,12)),(-1,R(1,6)),(0,R(1,2)),(1,R(1,6)),(2,R(1,12))]
r=[(-1,R(1,2)),(1,R(1,2))]
G=lambda p:product_law(p,g)
B=lambda p:product_law(p,r)
S4=[(tuple(s*2*(i==j) for i in range(4)),R(1,8)) for s in (-1,1) for j in range(4)]
rng=Random(20261128)
conditionals=0
moment_tests=0
for p in (1,2,3,4):
    b=len(sbasis(p))
    CG=cov(G(p))
    CR=cov(B(p))
    assert CG==mscale(eye(b),2)
    assert trace(matmul(madd(CG,mscale(CR,-1)),madd(CG,mscale(CR,-1))))==4*p
    cases=[B(p),G(p)] + ([S4] if p==4 else [])
    for law in cases:
        C=cov(law)
        for _ in range(14):
            X=[[R(0)]*p for _ in range(p)]
            for i,j in sbasis(p):
                X[i][j]=X[j][i]=R(rng.randrange(-10,11),rng.randrange(1,8))
            coordX=coord(X)
            w=[1]*p+[2]*(b-p)
            vecC=[co(row,coordX) for row in C]
            cvar=co([a*b for a,b in zip(w,coordX)],vecC)
            qs=[]
            for v,pr in law:
                Z=wrtsym(v)
                XX=matmul(X,Z)
                qs.append((trace(matmul(XX,XX)),pr))
            assert sum(x*pr for x,pr in qs)==(
                    cvar+trace(X)**2-trace(matmul(X,X)))
            conditionals+=1

    for _ in range(14):
        X=[[R(0)]*p for _ in range(p)]
        Y=[[R(0)]*p for _ in range(p)]
        for i,j in sbasis(p):
            X[i][j]=X[j][i]=R(rng.randrange(-10,11),100*p)
            Y[i][j]=Y[j][i]=R(rng.randrange(-10,11),100*p)
        Sigma,T=madd(eye(p),X),madd(eye(p),Y)
        K=madd(madd(inv(Sigma),inv(T)),mscale(eye(p),-1))
        assert det(Sigma)*det(T)*det(K)==det(madd(eye(p),mscale(matmul(X,Y),-1)))
        moment_tests+=1


# The pair-score variance trace formula: a non-normal degree-four quadrature
# for every column matches the standard Gaussian covariance of a centered
# outer product. Enumerate q=3 joint columns on p=2.
p=2
law=G(p)
ds=[(1,2,3),(3,-2,1),(2,0,5),(1,0,-1)]
score_checks=0
for diagD in ds:
    D=[[v*(i==j) for j in range(3)] for i,v in enumerate(diagD)]
    fact=[(coord(wrtsym(v)),pr) for v,pr in law]
    weighted=[v*w for v,w in zip(diagD,(1,1,2))]
    mean=var=R(0)
    for (a,u),(b,v),(c,w) in product(fact,repeat=3):
        stat=sum(z*(x*y+x*t+y*t) for z,x,y,t in zip(weighted,a,b,c))
        pr=u*v*w
        mean+=pr*stat
        var+=pr*stat**2
    assert mean==0 and var==12*trace(matmul(D,D))
    score_checks+=1

# Exact independent-column variance decomposition with different column laws.
d1=B(2)
d2=[((2*s*(j==0),2*s*(j==1)),R(1,8)) for j in range(2) for s in (-1,1)]
d2+=[((0,0),R(1,2))]
x1=[(coord(wrtsym(v)),w) for v,w in d1]
x2=[(coord(wrtsym(v)),w) for v,w in d2]
diagD=[R(2),R(3),R(-2)]
D=[[a*(i==j) for j in range(3)] for i,a in enumerate(diagD)]
dotD=lambda x,y:sum(w*a*b for w,a,b in zip((2,3,-4),x,y))
var=lambda xs:sum(w*x*x for x,w in xs)-sum(w*x for x,w in xs)**2
first=var([(dotD(x,x),u) for x,u in x1])
second=var([(dotD(y,y),v) for y,v in x2])
cmix=trace(matmul(matmul(matmul(D,cov(d1)),D),cov(d2)))
case=[]
for (x,u),(y,v) in product(x1,x2):
    z=[(a+b)/2 for a,b in zip(x,y)]
    case.append((dotD(z,z),u*v))
assert var(case)==(first+second+4*cmix)/16

print("PASS conditional fourth contractions and Gaussian precisions",conditionals,moment_tests)
print("PASS exact score covariance and nonidentical-column variance",score_checks,1)
