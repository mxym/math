"""A lower integral for the cancellation between frequency scales.
Run with python-flint==0.9.0. All tabulated lower bounds use Arb.
"""
from math import factorial,comb
from flint import arb,ctx,fmpq

ctx.prec = 140
pi = arb.pi()
D = 512
P = 96


def coeff():
    h = []
    for j in range(P+1):
        t = (pi*j/(2*P)).cos()
        # For j=P the exact value is zero.
        if j==P:
            h.append(arb(0))
        elif t > fmpq(3,5):
            h.append(16*(t*3/5-arb(9)/50))
        else:
            assert t < fmpq(3,5)
            h.append(8*t*t)
    return [h[j]-h[j+1] for j in range(P)]


def receipt():
    w = coeff()
    u,v = arb(0),arb(0)
    g = arb(0)
    assert 2**5*3**7 < 5**7
    # u and v represent lower bounds for the two signs of the cosine.
    # Integrate from s=e down to s=exp(-9), dropping both outer tails.
    for j in range(D,-9*D,-1):
        t = (arb(j)/D).exp()
        b = (arb(j-1)/D).exp()
        g += (t*t-b*b)/2*sum(comb(7,i)*u**(7-i)*v**i for i in (1,3,5,7))
        q = (-2*pi*t/P).exp()
        z = q
        f,h = arb(0),arb(0)
        for x,y in zip(w,w[::-1]):
            f += x*z
            h += y*z
            z *= q
        y = (-2*pi*t).exp()
        scale = (t-b)/(1-y**4)
        u += scale*(f+h*y**3)
        v += scale*(h*y+f*y**2)
    return 8*g/(pi*factorial(7))


if __name__ == "__main__":
    value = receipt()
    print(value)
    assert value > fmpq(6511,10**6)
