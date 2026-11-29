#!/usr/bin/env python3
"""Finite algebra checks for a prescribed Gaussian width curve."""
from fractions import Fraction as F
from itertools import product


def gaussian_score():
    count=0
    for k,j in product(range(1,55),range(1,12)):
        x=F(j,3)
        # (x p(x))' / p(x) with p(x)=c*x**(k/2-1)*exp(-x/2).
        logarithmic_derivative=(F(k,2)-1)/x-F(1,2)
        assert -2*(1+x*logarithmic_derivative)==x-k
        count+=1
    return count


def fejer(m,j):
    return max(F(0),1-F(abs(j),m))


def filter_checks():
    cnt=0
    for n in range(1,28):
        m=3*n+1
        coeff={j:2*fejer(2*n,j)-fejer(n,j) for j in range(-2*n,2*n+1)}
        assert all(0<=w<=1 for w in coeff.values())
        for p in range(-n,n+1):
            # Averaging exp(i(p-j)*theta_l) leaves 1 iff p=j mod m.
            survivors=[(j,w) for j,w in coeff.items() if w and (p-j)%m==0]
            assert survivors==[(p,F(1))]
            cnt+=1
        # The Fejer discrete periodization is exactly 1.
        for m0 in (n,2*n):
            assert [fejer(m0,j) for j in range(-m0+1,m0) if j%m==0]==[F(1)]
            cnt+=1
    return cnt


def mesh():
    c=0
    def cheb(n,x):
        a,b=F(1),x
        if not n:
            return a
        for k in range(1,n):
            a,b=b,2*x*b-a
        return b
    for step,lo,width,n in product((F(1,7),F(2,5),F(13,19)),
                                    (-8,0,17),range(2,15),range(1,13)):
        t0=step*lo
        t1=step*(lo+width)
        xs=[]
        for j in range(lo,lo+width+1):
            t=step*j
            x=(2*t-t0-t1)/(t1-t0)
            assert x==F(2*j-2*lo-width,width)
            assert cheb(n,-x)==(-1)**n*cheb(n,x)
            xs.append(x)
            c+=1
        assert xs[0]==-1 and xs[-1]==1
    return c


def alternation():
    n=0
    for k,d in product(range(1,101),range(11)):
        # k equally ordered test signs, at most d+1 in one degree-d
        # interval if all intervening test points belong to that interval.
        vals=[(-1)**i for i in range(k)]
        for lo in range(0,k,d+1):
            chunk=vals[lo:lo+d+1]
            assert sum(x*y==-1 for x,y in zip(chunk,chunk[1:]))==len(chunk)-1
            assert len(chunk)-1<=d
            n+=1
    return n


if __name__=="__main__":
    print("PASS Gaussian derivative / no-alias filter / mesh / alternation:",
          gaussian_score(), filter_checks(), mesh(), alternation())
