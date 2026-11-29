#!/usr/bin/env python3
"""Check the exact quadratic expansion algebra and small wrapped-likelihood fixtures."""
from fractions import Fraction as F
from itertools import product
from math import exp, log
from random import Random


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def mv(M,a):
    return tuple(dot(row,a) for row in M)


def diagshift(M,x):
    return tuple(tuple(a+(x if i==j else 0) for j,a in enumerate(row)) for i,row in enumerate(M))


def diagprod(A,B,vi):
    return sum(A[i][j]*B[j][i]*vi[i]*vi[j] for i,j in product(range(len(A)),repeat=2))


def moments(data,probs):
    n=len(data)
    mu=[dot(x,p) for x,p in zip(data,probs)]
    c=lambda r:tuple(dot(tuple((y-z)**r for y in x),p) for x,z,p in zip(data,mu,probs))
    v,s,f=c(2),c(3),c(4)
    k4=tuple(a-3*b*b for a,b in zip(f,v))
    return mu,v,s,k4


def formula_cov(A,B,mu,v,m3,k4):
    am,bm=mv(A,mu),mv(B,mu)
    return (4*sum(x*y*t for x,y,t in zip(am,bm,v))+2*diagprod(A,B,v)
           +2*sum(m3[i]*(am[i]*B[i][i]+bm[i]*A[i][i]) for i in range(len(mu)))
           +sum(k4[i]*A[i][i]*B[i][i] for i in range(len(mu))))


def exact_tests():
    rng=Random(7134)
    c=0
    for n in range(1,6):
        for _ in range(60):
            vals=[[F(rng.randint(-9,9),rng.randint(1,5)) for _ in range(3)] for _ in range(n)]
            weights=[[rng.randint(1,7) for _ in range(3)] for _ in range(n)]
            probs=[[F(x,sum(row)) for x in row] for row in weights]
            C=[[F(rng.randint(-7,7),rng.randint(1,4)) for i in range(n)] for j in range(n)]
            H=tuple(tuple(C[max(i,j)][min(i,j)] for j in range(n)) for i in range(n))
            d=F(rng.randint(1,7),2)
            A=diagshift(H,d)
            I=tuple(tuple(F(i==j) for j in range(n)) for i in range(n))
            mu,v,m3,k4=moments(vals,probs)
            sums=[F(0) for _ in range(6)]
            for indices in product(range(3),repeat=n):
                x=[vals[i][k] for i,k in enumerate(indices)]
                p=F(1)
                for i,k in enumerate(indices):
                    p*=probs[i][k]
                h,a,w=dot(x,mv(H,x)),dot(x,mv(A,x)),dot(x,x)
                for i,z in enumerate((h,a,w,h*h,a*a,a*w)):
                    sums[i]+=p*z
            mh,ma,mw,mh2,ma2,maw=sums
            varh=mh2-mh*mh
            vara=ma2-ma*ma
            cov=maw-ma*mw
            assert formula_cov(H,H,mu,v,m3,k4)==varh
            assert formula_cov(A,A,mu,v,m3,k4)==vara
            assert formula_cov(A,I,mu,v,m3,k4)==cov
            assert formula_cov(I,I,mu,v,m3,k4)*d*d+vara-2*d*cov==varh
            assert (ma-d*mw)/2==mh/2
            # Sum the quadratic coefficient of the scalar absorption, the
            # shifted fresh mean, and the fresh quadratic variance.
            coeff=d*d*formula_cov(I,I,mu,v,m3,k4)/8-d*cov/4+vara/8
            assert coeff==varh/8
            c+=1
    return c


def invdet(M):
    n=len(M)
    C=[list(row)+[float(i==j) for j in range(n)] for i,row in enumerate(M)]
    det=1.0
    for i in range(n):
        t=C[i][i]
        assert t>0
        det*=t
        C[i]=[a/t for a in C[i]]
        for j in range(n):
            if i!=j:
                v=C[j][i]
                C[j]=[a-v*b for a,b in zip(C[j],C[i])]
    return [row[n:] for row in C],det


def approximate_wrapped_tests():
    rows=0
    sigmas=(0.18,0.31,0.57)
    angles=((0.12,-0.39),(0.46,0.06),(-0.15,-0.02),(0.49,0.49))
    for sig,y,d1,d2,v in product(sigmas,angles,(-0.3,0.2),(-0.7,0.5),(0.33,)):
        D=((d1,v),(v,d2))
        D2=tuple(tuple(dot(D[i],D[j]) for j in (0,1)) for i in (0,1))
        states=[tuple((y[i]+j)/sig for i,j in enumerate(k))
                for k in product(range(-8,9),repeat=2)]
        base=[exp(-dot(x,x)/2) for x in states]
        J=sum(base)
        mean=lambda z:sum(p*a for p,a in zip(base,z))/J
        scores=[dot(x,mv(D,x)) for x in states]
        mq=mean(scores)
        sq=mean([z*z for z in scores])-mq*mq
        score=(mq-d1-d2)/2
        T=(D2[0][0]+D2[1][1])/2-mean([dot(x,mv(D2,x)) for x in states])+sq/4
        for u in (0.03,0.015,0.0075):
            M=tuple(tuple(float(i==j)+u*D[i][j] for j in (0,1)) for i in (0,1))
            Inv,det=invdet(M)
            l=log(sum(exp(-dot(x,mv(Inv,x))/2) for x in states)/J)-log(det)/2
            assert abs(l-u*score-u*u*T/2)<100*u**3
            rows+=1
    return rows


if __name__=="__main__":
    print("PASS exact finite quadratic mean, covariance and absorption identities:",exact_tests())
    print("PASS synthetic wrapped likelihood second-order checks:",approximate_wrapped_tests())
