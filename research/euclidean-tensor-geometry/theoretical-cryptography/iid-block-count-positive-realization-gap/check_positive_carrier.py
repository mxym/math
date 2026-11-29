#!/usr/bin/env python3
"""Exact ordinary-coordinate positive carriers and balanced consecutive counts."""
from collections import defaultdict
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
from itertools import combinations
from math import comb, lcm, prod


def eye(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def row(v, A):
    return [sum(x*y for x,y in zip(v,a)) for a in zip(*A)]


def mm(A, B):
    return [row(v,B) for v in A]


def mv(A, v):
    return row(v, list(map(list,zip(*A))))


def inverse(A):
    n = len(A)
    V = [list(a)+e for a,e in zip(A,eye(n))]
    for j in range(n):
        i = next(i for i in range(j,n) if V[i][j])
        V[i],V[j] = V[j],V[i]
        V[j] = [x/V[j][j] for x in V[j]]
        for i in range(n):
            if i != j:
                V[i] = [x-V[i][j]*y for x,y in zip(V[i],V[j])]
    return [x[n:] for x in V]


def basis_add(A, a):
    a = list(a)
    for j, v in A:
        if a[j]:
            a = [x-a[j]*y for x,y in zip(a,v)]
    for j,x in enumerate(a):
        if x:
            A.append((j,[v/x for v in a]))
            return True
    return False


def cmul(a, b):
    return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]


def dif(a,b):
    return a[0]-b[0],a[1]-b[1]


def det(a,b):
    return a[0]*b[1]-a[1]*b[0]


def triangles(points, target):
    for i,j,k in combinations(range(len(points)),3):
        u,v = dif(points[j],points[i]),dif(points[k],points[i])
        s = det(u,v)
        if not s:
            continue
        w = dif(target,points[i])
        aa,bb = det(w,v)/s,det(u,w)/s
        if min(aa,bb,1-aa-bb) >= 0:
            return (i,j,k),(1-aa-bb,aa,bb)
    raise AssertionError("no rational simplex found")


def dyadic_vertices(m,theta):
    def atan(r):
        return sum((-1)**k*r**(2*k+1)/D(2*k+1) for k in range(42))
    def trig(x):
        a,b,aa,bb = D(1),x,D(1),x
        for j in range(1,36):
            a *= -x*x/D((2*j-1)*(2*j))
            b *= -x*x/D((2*j)*(2*j+1))
            aa,bb = aa+a,bb+b
        return aa,bb
    denom = 2**30
    with localcontext() as ctx:
        ctx.prec=55
        pi = 16*atan(D(1)/5)-4*atan(D(1)/239)
        A=[trig(2*pi*j/m) for j in range(m)]
        damp=D(1)-D(theta.numerator)/D(theta.denominator)
        R=lambda z: tuple(F(round(x*denom),denom) for x in z)
        return [R(z) for z in A],R([damp*x for x in A[1]])


def carrier(m):
    theta=F(1,100*m**3)
    V,w=dyadic_vertices(m,theta)
    ww=sum(x*x for x in w)
    assert w[1]>0 and ww<1
    assert (1-theta)**2*ww>(1-F(1,10*m**3))**2
    bary=[sum(xs)/m for xs in zip(*V)]
    a=theta/64
    S=[]
    for u in V:
        y=cmul(w,u)
        xy=[(s-a*t)/(1-a) for s,t in zip(y,bary)]
        ids, cs=triangles(V,xy)
        P=[a/m]*m
        for j,v in zip(ids,cs):
            P[j]+=(1-a)*v
        assert all(v>0 for v in P) and sum(P)==1 and tuple(row(P,V))==y
        S.append(P)
    G=[[F(i==j)-S[j][i] for j in range(m)] for i in range(m-1)]+[[F(1)]*m]
    sigma=[a[-1] for a in inverse(G)]
    assert row(sigma,S)==sigma and min(sigma)>0
    return theta,V,w,S,sigma


def model(m,b,p):
    theta,V,w,S,sigma=carrier(m)
    n=m+3*b
    t=(1-theta)*(1-p)
    I=eye(n)
    pi=[v/2 for v in sigma]+[F(1,6*b)]*(3*b)
    C=[([F(1)]*n)]
    for j in range(3*b):
        C.append([F(-1,3*b)]*m + [F(i==j) for i in range(3*b)])
    C.extend([list(v)+[F(0)]*(3*b) for v in zip(*V)])
    bas=[]
    assert all(basis_add(bas,v) for v in C)
    for j in range(m):
        x=[a-pi[j] for a in I[j]]
        if basis_add(bas,x):
            C.append(x)
    assert len(C)==n
    V0 = C[3*b+1]
    G=list(map(list,zip(*C))); Gi=inverse(G)
    assert Gi[0]==pi
    BL=[[*x,*([F(0)]*(3*b))] for x in S]+I[m:]
    data=[[[F(0)]*n for _ in range(n)] for _ in range(2)]
    e=1
    for j in range(b):
        a,h,e1=2+3*j,3+3*j,4+3*j
        data[0][a][e]=data[1][h][e]=data[1][e1][a]=F(1)
        data[0][e1][h]=F(-1)
        e=e1
    for j in range(2):
        data[j][0][e]=data[j][1][0]=F(2*j-1)
    X=[mm(mm(G,Y),Gi) for Y in data]
    eps=min((1-p)*theta,p)*min(pi)/(4*max(1,*(abs(x) for A in X for r in A for x in r)))
    B0=[[t*BL[i][j]+(1-p)*theta*pi[j]+eps*X[0][i][j] for j in range(n)] for i in range(n)]
    B1=[[p*pi[j]+eps*X[1][i][j] for j in range(n)] for i in range(n)]
    P=[[x+y for x,y in zip(r,s)] for r,s in zip(B0,B1)]
    assert all(sum(r)==1 for r in P) and row(pi,P)==pi
    assert all(min(r)>0 for A in (B0,B1) for r in A)
    assert all(x>=p*y/2 for r in P for x,y in zip(r,pi))
    assert sum(row(pi,B1))==p
    q=[x-p for x in mv(B1,[1]*n)]
    for _ in range(b):
        q=mv(B1,[x-t*y for x,y in zip(mv(B0,q),q)])
    assert q==[eps**(2*b+1)*x for x in V0]
    e2=(F(1),F(0))
    spectral=0
    for _ in range(2*n+1):
        old=sum(x*y for x,y in zip(pi,q))
        q=mv(B0,q)
        val=((1-p)*old-sum(x*y for x,y in zip(pi,q)))/eps**(2*b+2)
        assert val==e2[0]
        e2=cmul(e2,[t*x for x in w])
        spectral+=1
    Q=lcm(*(x.denominator for A in (B0,B1) for r in A for x in r))
    M=[[[int(Q*x) for x in r] for r in A] for A in (B0,B1)]
    den=lcm(*(x.denominator for x in pi))
    U=[int(den*x) for x in pi]
    return M,Q,U,den,spectral


def count(M,Q,U,den,parts,p):
    T={():U}
    for size in parts:
        T={k+(0,):v for k,v in T.items()}
        for _ in range(size):
            A={}
            for k,v in T.items():
                for c in range(2):
                    q=k[:-1]+(k[-1]+c,)
                    z=row(v,M[c])
                    if q in A:
                        A[q]=[x+y for x,y in zip(A[q],z)]
                    else:
                        A[q]=z
            T=A
    n=sum(parts)
    Z=den*Q**n
    iid=[(1-p)**(n-j)*p**j for j in range(n+1)]
    assert len(T)==prod(a+1 for a in parts)
    return len(T),sum(F(sum(v),Z)!=prod(comb(a,b) for a,b in zip(parts,k))*iid[sum(k)]
                       for k,v in T.items())


if __name__=="__main__":
    panels=probes=partitions=coeffs=extra=0
    for m in (3,4,5,7,9):
        for b in (1,2):
            p=(F(3,7) if (m+b)%2 else F(1,2))
            M,Q,U,den,tests=model(m,b,p)
            probes+=tests;panels+=1
            for n in range(1,2*b+7):
                for r in range(1,min(b,n)+1):
                    for cut in combinations(range(1,n),r-1):
                        v=(0,*cut,n)
                        c,f=count(M,Q,U,den,[y-x for x,y in zip(v,v[1:])],p)
                        assert f==0
                        coeffs+=c;partitions+=1
            v=(0,*(2+2*j for j in range(b)),2*b+2)
            c,f=count(M,Q,U,den,[y-x for x,y in zip(v,v[1:])],p)
            assert f>0
            extra+=1
    print("Positive carriers / exact exposed pole probes / partitions / count coefficients / detecting extra blocks:",
          panels,probes,partitions,coeffs,extra)
