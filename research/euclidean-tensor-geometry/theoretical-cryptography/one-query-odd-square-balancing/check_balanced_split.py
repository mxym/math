from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, prod
from random import Random


def maximum_true(hi, test):
    lo = 0
    assert test(lo) and not test(hi)
    while hi-lo > 1:
        mid = (lo+hi)//2
        if test(mid):
            lo = mid
        else:
            hi = mid
    return lo


def nearest_odd_from_square(w):
    # For positive sqrt(w), compare to the even midpoint of the two
    # adjacent odd values by squaring; no floating point is used.
    a = isqrt(w.numerator//w.denominator)
    low = a if a % 2 else a-1
    return low+2 if w >= (low+1)**2 else low


def centred(v, b):
    r = (v+b//2) % b-b//2
    return r, (v-r)//b


def couple(B, k, p, q, H):
    n0 = p*q
    R = B**(k*(k+1)//2)
    assert 64*R < p <= q
    s = maximum_true(n0.bit_length(), lambda j: 16*H**2*9**j <= n0)
    M = H**2*9**s
    assert n0 < 144*M and 16*M <= n0 and gcd(M, n0) == 1
    assert M % 2 and n0 % 2 and H <= 3**s
    e = maximum_true(p.bit_length(), lambda j: (R*3**j)**2*n0 <= p*p*M)
    assert 0 <= e <= 2*s
    x2 = F(p*p*M, n0*(R*3**e)**2)
    assert 1 <= x2 < 9
    h, base = 1, 1
    for j in range(1, k+1):
        d = nearest_odd_from_square(x2*F(base*B**j, h)**2)
        if j == 1:
            assert B <= d <= 3*B
        else:
            assert abs(d-B**j) <= 8*B
        h, base = h*d, base*B**j
        err = F(4, B**j)
        lo, hi = F(h, base)-err, F(h, base)+err
        assert lo > 0 and lo**2 <= x2 <= hi**2
    b = 3**e*h
    assert M % b == 0 and base == R
    T = n0*M
    u, v = p*(M//b), q*b
    assert u*v == T and gcd(u,n0) == p and gcd(v,n0) == q
    delta = F(16, B**k)
    assert max(u,v) <= (1+delta)*min(u,v)

    br = isqrt(T)
    br += int(br*br < T)
    a, c = u-br, v-br
    r0, c0 = centred(a*c, br)
    r1, c1 = centred(a+c+c0, br)
    r2, c2 = centred(1+c1, br)
    assert c1 == c2 == 0 and r2 == 1
    assert r0+br*r1+br*br*r2 == T
    assert abs(c0) <= delta**2*br+2*delta+F(1,br)+F(1,2)
    margin = F(1,2)+F(1,br)
    lo, hi = c0+u+v-margin, c0+u+v+margin
    assert lo > 0 and lo**2 <= 4*T <= hi**2
    return c0


tested = nonzero = 0
for B, k in ((33, 2), (35, 3), (41, 4), (33, 7)):
    grids = [range(B,3*B+1,2)] + [
        range(B**j-8*B,B**j+8*B+1,2) for j in range(2,k+1)]
    H = prod(d for D in grids for d in D)
    h = H.bit_length()
    # Synthetic arbitrary integer factors. Congruence 1 mod 3H
    # ensures the hypothesis used by the padding lemma.
    for e, j in (product((0, 53, 2*h), (1, 3)) if k <= 4 else ((123, 3),)):
        p = 1+3*H*(j*(1 << (10*h))+2)
        q = 1+3*H*((j+2)*(1 << (10*h+e))+8)
        c0 = couple(B,k,p,q,H)
        tested += 1
        nonzero += bool(c0)

checked_pairs = false_pairs = admissible = 0
for p, q, M in product((31, 37, 43, 47, 53), (59, 61, 67, 89),
                       (9, 25, 49, 121)):
    N = p*q
    if 16*M > N or gcd(M, N) != 1:
        continue
    T = N*M
    for u in range(1, isqrt(T)+1):
        if T % u:
            continue
        v = T//u
        checked_pairs += 1
        if gcd(u,N) in (1,N):
            assert v >= 16*u
            false_pairs += 1
        if 2*v <= 3*u:
            assert 1 < gcd(u,N) < N
            admissible += 1

covering_tests = menu_hits = 0
for X, delta in product((23, 41, 65, 121), (F(1,8), F(1,29), F(1,128))):
    menu = (9, 25, 49, 81, 121, 225, 441)
    seen = set()
    centres = []
    for M in menu:
        for b in range(1, M+1):
            if M % b:
                continue
            theta = F(M,b*b)
            lo, hi = theta/(1+delta), theta*(1+delta)
            if hi < F(1,2) or lo > 2:
                continue
            centres.append(theta)
            ln, ld, hn, hd = lo.numerator, lo.denominator, hi.numerator, hi.denominator
            f0, f1 = delta.denominator, delta.denominator+delta.numerator
            for p, q in product(range(X,2*X+1), repeat=2):
                near = ln*p <= ld*q and hd*q <= hn*p
                u, v = p*(M//b), q*b
                assert near == (f0*max(u,v) <= f1*min(u,v))
                covering_tests += 1
                if near:
                    seen.add((p,q))
    assert len(seen) <= len(centres)*(X+1)*(1+int(16*X*delta))
    menu_hits += len(seen)
def multiply(f, g):
    out = [0]*(len(f)+len(g)-1)
    for i, a in enumerate(f):
        for j, b in enumerate(g):
            out[i+j] += a*b
    return out


def normalize(raw, b):
    C, R = [], []
    c = j = 0
    while j < len(raw) or c:
        r, c = centred(c + (raw[j] if j < len(raw) else 0), b)
        C.append(c)
        R.append(r)
        j += 1
    while R and not R[-1]:
        R.pop()
    return R, C


rng = Random(142)
filter_checks = 0
for b, D, tau in product((3,4,5,8,97), (1,3,5), (-90,-12,-1,1,12,90)):
    for i in range(10):
        phi = [rng.randrange(-(b//2),(b+1)//2) for j in range(D)]
        phi.append(1)
        G = [rng.randrange(-9,10) for j in range(7)]
        G.append(1)
        P = phi[:]
        P[0] += b*tau
        P[1] -= tau
        Ra, Ca = normalize(multiply(G, P), b)
        Rb, Cb = normalize(multiply(G, phi), b)
        assert Ra == Rb
        for j in range(max(len(Ca),len(Cb),len(G))):
            a = Ca[j] if j < len(Ca) else 0
            c = Cb[j] if j < len(Cb) else 0
            g0 = G[j] if j < len(G) else 0
            assert a-c == tau*g0
        height = max(map(abs,G))
        K_bound = F(b*(D+2)*height,2*(b-1))
        assert max(map(abs,Cb)) <= K_bound
        assert max(map(abs,Ca)) >= abs(tau)*height-K_bound
        filter_checks += 1

print(f"Synthetic padded splits={tested}; nonzero isolated carries={nonzero}; "
      f"all checked small answers={checked_pairs}; excluded spurious={false_pairs}; "
      f"admissible={admissible}; exact menu comparisons={covering_tests}; menu pair hits={menu_hits}; filter bounds={filter_checks}")
