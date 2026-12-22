"""Integer coefficient tests for the conditional row bound. Python 3.10+."""
from fractions import Fraction as Q
from pathlib import Path
from runpy import run_path

base = run_path(str(Path(__file__).with_name("five-row-check.py")))
check, positive, complete, x, X, H = (base[k] for k in
                                       ("check", "positive", "complete", "x", "X", "H"))


def conditional(delta):
    m0, le, f = Q(".34"), Q("4.71"), Q(".2")
    j = H-f*X
    scale = H*X*j
    cost = 15/(7*(1-m0))

    def q(t, m, l):
        b = t-m
        g = t+X*m-(H-x)*l
        r = x*l
        return (scale*(Q(1,2)*l*l-j*r*(m-l)-(j*H-1)*(m-l)**2)
                +(j*j*X+H*j*Q(1,2))*g*g
                +j*j*X*(-g*r*Q(1,4)+r*r*Q(1,32)+b*r*Q(1,3))
                +f*X*X*j*le*b*b
                +4*X*j*(H-delta*X)*l*g+2*X*X*j*delta*cost*b*l
                +6*X*X*x*(delta*cost*m0)**2*b*l)

    return complete(q, scale)


def test():
    check(Q(".34")/Q(".66") < Q(".52") and Q("2.17")**2 < Q("4.71"))
    check(Q(".34")*(1+Q("1.39")**2) < 1 < Q(".04")*(1+Q("4.9")**2))
    check(Q("1.39")**2*Q(".8")*Q(13,16) > 1)
    check(Q(".04")*(Q(".5905")+Q(".1225")*(Q("2.07")**2-4)) < Q(".0305"))
    boxes = 0
    for delta, ranges in [
            (Q(".3"), [((139,172,100), Q(".2")*H*H),
                       ((1700,2015,1000), (Q(".06")*H+Q(".82"))*X)]),
            (Q(".5"), [((2015,3400,1000), (Q(".06")*H+Q(".82"))*X),
                       ((339,490,100), Q("1.44")*H)])]:
        minus_c, den, a, d, b = conditional(delta)
        for interval, beta in ranges:
            for eq in (minus_c, b, X*d-2*b):
                boxes += positive(eq, interval)
            for v in (Q("1.94"),Q("2.07")):
                r = Q(".5905")+Q(".1225")*(v*v-4)
                p = -Q(".0305")*H*H+r*H-Q(".66")
                boxes += positive((v*v*den-a)*beta*beta-d*beta*p-b*p*p,interval)
    print(f"OK: conditional row, {boxes} boxes")


if __name__ == "__main__":
    test()
