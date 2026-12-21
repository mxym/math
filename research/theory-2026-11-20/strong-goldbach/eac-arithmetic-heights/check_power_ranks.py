"""Upper bounds for the high ranks of one-sided polynomial weights.
Run with python-flint==0.9.0. All arithmetic, including tails, is enclosed.
"""
from math import factorial
from flint import arb, ctx

ctx.prec = 144
D = 4096
R = (2,3,4,5,6,7,8)
pi = arb.pi()


def receipt():
    # For each r store the absolute majorant from r+5 on, and signed
    # magnitudes at r+3, r+5. The latter two are single ranks.
    A = {r:arb(0) for r in R}
    B = {r:arb(0) for r in R}
    C = {r:arb(0) for r in R}
    upper = arb(5).exp()
    H = 1/upper
    for r in R:
        k = r+5
        A[r] = upper**(-5)/(5*factorial(k))/(1-upper**(-2))
        B[r] = upper**(-3)/(3*factorial(k-2))
        C[r] = upper**(-5)/(5*factorial(k))
    # H(s) is decreasing and -H' is decreasing. Use upper rectangles
    # starting at infinity and proceeding to smaller s.
    step = (arb(1)/D).exp()
    factor = {r: (step**r-1)/r for r in R}
    for j in range(5*D-1,-20*D-1,-1):
        s = (arb(j)/D).exp()
        H += s*(step-1)/((pi*s).tanh()*(s*s+arb(1)/4))
        U = 2*(1/(2*s)).atan()
        even,odd = H.cosh(),H.sinh()
        term = arb(1)
        for k in range(max(R)+5):
            if k%2:
                odd -= term
            else:
                even -= term
            term *= H/(k+1)
            r = k-4
            if r in R:
                weight = (s**r)*factor[r]
                A[r] += weight*(odd if (r+5)%2 else even)
                B[r] += weight*U**(r+3)/factorial(r+3)
                C[r] += weight*U**(r+5)/factorial(r+5)
    limits = {
        2: (238781,142848,16447),
        3: (14393,39230,2688),
        4: (1435,9707,429),
        5: (166,2166,66),
        6: (20,439,10),
        7: (3,81,2),
        8: (1,14,1),
    }
    for r in R:
        assert r > 4/pi
        A[r] += s**r*H.exp()/(2*(r-4/pi))
        B[r] += s**r*pi**(r+3)/(r*factorial(r+3))
        C[r] += s**r*pi**(r+5)/(r*factorial(r+5))
        scale = r*2**r/pi
        a,b,c = (scale*u[r] for u in (A,B,C))
        for v,n in zip((a,b,c),limits[r]):
            assert v*10**6 < n
        print(r,*[int((v*10**9).upper().ceil().unique_fmpz())
                  for v in (a,b,c,2*(a+c),b+2*a+c,3*b+2*a)],flush=True)
        if r == 8:
            assert b+2*a+c < arb(15)/10**6 and 3*b+2*a < arb(42)/10**6
        if r == 3:
            assert b+2*a+c < arb(7071)/10**5 and 2*(a+c) < arb(3416)/10**5


if __name__ == "__main__":
    receipt()
