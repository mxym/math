#!/usr/bin/env python3
"""Exact period and quotient-norm checks for polynomial integer kernels."""
from fractions import Fraction as Q
from math import gcd
from random import Random


def nearest(x):
    x=Q(x)+Q(1,2)
    return x.numerator//x.denominator


def sign(x):
    return int(x>0)-int(x<0)


def vnorm(a,b,c,m,k):
    return max(abs(a+c*b),abs(m*a+k*c*b),abs(b))


def opt_first(b,c,m,k):
    D=(k-m)*c*b
    return -sign(m)*D/(1+abs(m))-c*b


def run():
    rng=Random(1201)
    periods=coordinates=targets=lower=0
    for d in (2,3,4,6,9):
        for h in (1,2,4):
            for m,k in ((0,3),(1,0),(2,-1),(-2,2)):
                for t in (2,3,4,5,7,12,18,27,1007):
                    c=Q(t**h,d)
                    for u in (t+d*d,t+5*d*d):
                        cp=Q(u**h,d)
                        for _ in range(5):
                            a,b=[Q(rng.randint(-3*d,3*d),d) for _ in range(2)]
                            t_int=all(v.denominator==1 for v in (a+c*b,m*a+k*c*b,b))
                            p_int=all(v.denominator==1 for v in (a+cp*b,m*a+k*cp*b,b))
                            A,B=d*a,d*b
                            direct=(A.denominator==1 and B.denominator==1
                                    and (d*A+t**h*B)%(d*d)==0
                                    and (d*m*A+k*t**h*B)%(d*d)==0
                                    and (d*B)%(d*d)==0)
                            n=d//gcd(d,(k-m)*t**h)
                            assert t_int==p_int==direct
                            assert t_int==((b/n).denominator==1 and (a+c*b).denominator==1)
                            coordinates+=1
                        periods+=1

                    step=d//gcd(d,(k-m)*t**h)
                    ratio=Q(abs(k-m), d*(1+abs(m)))
                    for j in range(13):
                        at=Q(rng.randint(-200,200),13)
                        bt=Q(rng.randint(-200,200),17) if j else Q(step,2)
                        bl=step*nearest(bt/step)
                        b=bt-bl
                        anchor=at+c*bl
                        a=anchor+nearest(opt_first(b,c,m,k)-anchor)
                        x=at-a
                        assert (x+c*bl).denominator==1 and (m*x+k*c*bl).denominator==1
                        assert abs(b)<=Q(step,2)
                        quotient=ratio*t**h*abs(b)
                        assert vnorm(a,b,c,m,k)<=max(Q(step,2),quotient+Q(max(1,abs(m)),2))
                        assert quotient<=vnorm(a,b,c,m,k)
                        targets+=1

                        # Any lift with the top coordinate in the worst
                        # half-step coset obeys the projected covering bound.
                        b=(2*rng.randint(-3,3)+1)*Q(step,2)
                        a=Q(rng.randint(-100,100),19)
                        assert vnorm(a,b,c,m,k)>=ratio*t**h*Q(step,2)
                        lower+=1

    parity=quotient_fixture=0
    for t in range(2,200):
        prim=(-t//gcd(t,2),2//gcd(t,2))
        assert 2*prim[0]+t*prim[1]==0 and gcd(*prim)==1
        rate=Q(1,4) if not t%2 else Q(1,2)
        assert Q(max(map(abs,prim)),2*t)==rate
        parity+=1
        want=(t+1)//2
        for b in range(-5,6):
            if b:
                a=nearest(Q(-t*b,2))
                assert max(abs(a+t*b),abs(a),abs(b))>=want
                if b==1:
                    assert max(abs(a+t*b),abs(a),abs(b))==want
                quotient_fixture+=1
    print("period tests, coordinate congruences, quotient lifts, lower panels:",
          periods,coordinates,targets,lower)
    print("exact parity-radius and coupled-minimum fixtures:",parity,quotient_fixture)


if __name__=="__main__":
    run()
