#!/usr/bin/env python3
"""Exact or high-precision synthetic checks for the moving-order formulas."""
from fractions import Fraction as F
from itertools import product
from collections import defaultdict
from math import prod
from random import Random
import mpmath as mp

rng=Random(37291)


def partitions():
    # A synthetic nonzero proper ideal in F5[X]/(X^2+1), given by X=2.
    q=5
    rows=list(product(range(q), repeat=2))
    def dist(w):
        return [F(i,sum(w)) for i in w]
    tables=[[dist([10+u,3,7,1,3+j]) for u in (0,2)] for j in range(2)]
    checked=0
    phase_cases=[]
    for v,w in product(range(2),repeat=2):
        L=tables[0][v];R=tables[1][w]
        Y=[sum(L[a]*R[b] for a,b in rows if (a+2*b)%q==t) for t in range(q)]
        assert all(x>0 for x in Y) and sum(Y)==1
        assert sum(x*x for x in Y)<sum(x*x for x in L)
        phase_cases.append((L,Y))
        checked+=1
    def conv(x):
        return mp.mpf(x.numerator)/int(x.denominator)
    for alpha in (mp.mpf("0.0001"),mp.mpf(".125"),mp.mpf(".5"),mp.mpf(1)):
        A=sum(sum(conv(x)**(1+alpha) for x in L) for L,Y in phase_cases)/len(phase_cases)
        B=sum(sum(conv(x)**(1+alpha) for x in Y) for L,Y in phase_cases)/len(phase_cases)
        assert -mp.log(B/A)>0
        checked+=1
    return checked


def conditional_rest():
    q=5
    R=list(product(range(q),repeat=2))
    qs=len(R)
    zero=(0,0)
    pts=list(product(R,repeat=2))
    A=pts
    def mul(a,b):return ((a[0]*b[0]-a[1]*b[1])%q,(a[0]*b[1]+a[1]*b[0])%q)
    def add(a,b):return ((a[0]+b[0])%q,(a[1]+b[1])%q)
    def minus(a):return (-a[0]%q,-a[1]%q)
    vals=[1+sum(v)*sum(w)+sum(v) for v,w in pts]
    K={x:F(i,sum(vals)) for x,i in zip(pts,vals)}
    I={v:{mul(v,u) for u in R} for v in R}
    checked=0
    for J in rng.sample(pts,16):
        actual=F(0)
        for a,b in A:
            actual+=sum(K[add(J[0],minus(mul(a,u))),add(J[1],minus(mul(b,u)))] for u in R if u!=zero)
        actual*=F(len(pts),len(A)*qs)
        eq=F(0); upper=F(1)
        d=defaultdict(int)
        for u in R:
            if u!=zero:d[tuple(sorted(I[u]))]+=1
        for I0,m in d.items():
            P=sum(K[add(J[0],x),add(J[1],y)] for x,y in product(I0,repeat=2))
            eq+=F(len(pts)*m,qs*len(I0)**2)*P
            if len(I0)<qs:upper+=F(len(pts),qs*len(I0))*P
        assert actual==eq and actual<=upper
        checked+=1
    return checked


def finite_moments():
    def conv(x):return mp.mpf(x.numerator)/int(x.denominator)
    q=3
    q2=q*q
    H=list(product(range(q),repeat=2))
    weights=(1,1,1,1,1,2,3,6,18)
    K=dict(zip(H,[F(z,sum(weights)) for z in weights]))
    Amean=defaultdict(mp.mpf)
    ub={}
    items=0
    for a,b in H:
        law={y:sum(K[(y[0]-a*s)%q,(y[1]-b*s)%q] for s in range(q))/q for y in H}
        assert sum(law.values())==1
        L={y:q2*w for y,w in law.items()}
        tv=sum(abs(w-1) for w in L.values())/(2*q2)
        for alpha in (mp.mpf(".03"),mp.mpf(".5"),mp.mpf(1)):
            U=sum(conv(q*K[v])**alpha*conv(K[v]) for v in H)
            M=sum(conv(x)**(1+alpha) for x in L.values())/q2
            Fp=sum(abs(conv(x)-1)**(1+alpha) for x in L.values())/q2
            Amean[alpha]+=M/len(H)
            ub[alpha]=1+U
            assert Fp<=M-1+3*conv(tv)
            xbar=mp.mpf("1.2")
            Y=[v for v,w in K.items() if conv(q*w)>xbar]
            mass=sum(conv(q*K[v])**alpha*conv(K[v]) for v in Y)
            assert Fp+mp.mpf("1e-40")>=(1-1/xbar)**(1+alpha)*mass
            assert M-1+mp.mpf("1e-40")>=(1-(1+alpha)*xbar**(-alpha))*mass
            items+=1
    assert all(Amean[alpha]<=up+mp.mpf("1e-40") for alpha,up in ub.items())
    return items


def gauss():
    got=0
    for z,tau in product(map(mp.mpf,("-2","-.4","0","1","2")),map(mp.mpf,("0",".4","1","3"))):
        def N(x):return (1+mp.erf(x/mp.sqrt(2)))/2
        pred=mp.exp(tau*z+tau*tau/2)*N(z+tau)
        quad=mp.quad(lambda u:mp.exp(tau*u-(u-z)**2/2)/mp.sqrt(2*mp.pi),[0,1,5,mp.inf])
        assert abs(pred-quad)<mp.mpf("1e-43")*max(1,pred)
        X=N(-z)+pred
        if tau:
            assert X>1
        else:
            delta=mp.mpf("1e-20")
            lhs=mp.log(N(-z)+mp.exp(delta*z+delta*delta/2)*N(z+delta))/delta
            rhs=mp.exp(-z*z/2)/mp.sqrt(2*mp.pi)+z*N(z)
            assert abs(lhs-rhs)<mp.mpf("1e-19")
        got+=1
    return got


if __name__=="__main__":
    mp.mp.dps=55
    print("PASS quotient power / conditional rest / finite inequalities / Gaussian =",
          partitions(),conditional_rest(),finite_moments(),gauss())
