"""Angular L1 majorants from homogeneous L2 projections."""
from math import factorial as fact, comb
from flint import arb, ctx, fmpq

ctx.prec=148
pi=arb.pi()

def support(r,k,a):
    # Upper bound for the probability of max <= 1/2 under Dirichlet(a,...,a).
    b=2*r-a
    # (1-x)^(a-1) >= first 35 terms, integrated against x^(b-1)
    u=arb(1)
    total=arb(0)
    for j in range(35):
        total+=u/(b+j)
        u*= (1-a+j)/(2*j+2)
    return 1-k*total*2**(-b)*fact(2*r-1)/(a.gamma()*b.gamma())

def second(r,k,J=300):
    a=arb(2*r)/k
    assert 0<a<1
    c=pi/(a*(a*pi/2).sin())
    v=arb(0)
    for j in range(J):
       x=2*j+1
       term=arb(comb(r+j,r))/x
       for i in range(1,k+1):
           term*=i*a/(x+i*a)
       v+=term
    assert J>=r
    # j>=J terms at most (2j)^r/r! * k! a^k/(2j)^(k+1).
    v+=arb(fact(k))*a**k/(fact(r)*2**(k+1-r)*(k-r)*(J-1)**(k-r))
    p=support(r,k,a)
    return (2**(r+1)*fact(r)/(pi*fact(k))*(v*p*c**k/fact(2*r-1)).sqrt(),p)

def tail(r,K):
    # First-moment majorant for k >= K, includes both parities.
    return r*2**r/pi*(arb(2)/(fact(K)*(K-r))+(pi*r/4).exp()*(4/pi/r)**K/(r-4/pi))

def main():
    for r, cap in [(2, 113796), (3, 8709), (4, 949)]:
        total = arb(0)
        for k in range(r+5, 36, 2):
            value, probability = second(r, k)
            assert 0 < probability <= 1
            total += value
        total += tail(r, k+2)
        print("Power", r, "L1 upper", total)
        assert total < fmpq(cap, 10**6)

    # Combine the quadratic estimate with the signed bound of check_power_ranks.py.
    m = 4*arb(2).log()-pi*pi/6
    h = arb(113796)/10**6
    p = (h+arb(16446116)/10**9)/2
    for a, b, low in [(2, 1, 304967), (5, 2, 355330), (8, 3, 365258), (3, 1, 373951)]:
        mlt = arb(a)/b
        cut = 4/(3*mlt)
        neg = (3*mlt/2)*(1-cut)**2+4*(1-cut)+4*cut.log()
        pos = m-mlt/2+neg if a < 3*b else 0
        out = 4-4*(p+pos)
        print("Triple multiplier", a, "/", b, "lower", out)
        assert out > fmpq(low, 100000)
    assert 6-2*(arb(8709)/10**6+arb(2687571)/10**9)>fmpq(597720,100000)

    triple_neg = arb(5)/3+4*(arb(2)/3).log()
    H = triple_neg+(h+arb(142847380)/10**9+m-1)/2
    assert H < fmpq(23695526,10**8)
    for c, w in [(4000,47392), (3446,40828)]:
        width = c*H/2000
        print("Equal coefficients at angular constant", c, "/ 1000", 2-width, 2+width)
        assert width < fmpq(w,10**5)

    tau = arb(1)/10**5
    common = 2-2*H-arb(3)/2-3*(5*tau-9*tau*tau/2)
    l = arb(8)/3
    z0 = 4/(3*l)
    excess = m-l/2+(3*l/2)*(1-z0)**2+4*(1-z0)+4*z0.log()
    d = arb(142847380)/10**9+1-m
    scaled = 4-4*(excess+(h+d)/2)-arb(10)/3-3*(12*tau-12*tau*tau)
    print("Composite interactions, lower limits", common, scaled)
    assert common > fmpq(2593,10**5)
    assert scaled > fmpq(32139,10**5)


if __name__ == "__main__":
    main()
