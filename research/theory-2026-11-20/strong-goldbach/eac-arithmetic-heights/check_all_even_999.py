"""Check Propositions 63–64 conditional on the cited lower-input records.

Python 3.11+. Input is Guo et al.'s square_refund.tsv or its enclosing zip.
No external code from that archive is imported or executed. Floating point
only proposes weights and levels. Acceptance uses rational arithmetic and
outward enclosures for log and exp.
"""
import csv
import hashlib
import io
import math
import sys
import zipfile
from array import array
from decimal import Decimal, localcontext
from fractions import Fraction as Q
from functools import cache
from pathlib import Path

BETA = Q(999, 1000)
COST = Q(".25461")
HASH = "af14f7c692129b0e2a7be9b98c4bc7bfa02d7308d383845e683ba0e5cdf31be0"
GRID = 10**32


def up(x):
    return Q(-(-x * GRID // 1), GRID)


@cache
def outward(x, logarithm=False, upper=True):
    x = Q(x)
    with localcontext() as ctx:
        ctx.prec = 48
        v = Decimal(x.numerator) / Decimal(x.denominator)
        v = v.next_plus() if upper else v.next_minus()
        h = v.ln() if logarithm else v.exp()
        return Q(h.next_plus() if upper else h.next_minus())


def ep(x):
    return outward(x)


def em(x):
    return outward(x, False, False)


def lp(x):
    return outward(x, True)


def lm(x):
    return outward(x, True, False)


def exp_floor(x):
    n = int(em(x))
    assert int(ep(x)) == n
    return n


def primes_to(n):
    return [p for p in range(3, n + 1, 2)
            if all(p % d for d in range(3, math.isqrt(p) + 1, 2))]


def constants():
    # Section 1 of Proposition 63, with 3.14159 < pi.
    r = Q(2061552812808, 10**12)
    assert r*r < Q(17, 4) < (r + Q(1, 10**12))**2
    slope = gamma = 0
    for alpha, weight in ((Q(3, 2), Q(1, 4)), (r, Q(1, 2)), (Q(5, 2), Q(1, 4))):
        hi = alpha + Q(1, 10**12)
        def psi(x):
            return lp(x) - 1/(2*x)
        t = Q(1, 2) + hi
        diff = (psi(t/2) + psi((t+1)/2))/2 - lm(Q("3.14159"))
        assert diff < 0
        gamma += weight * diff / (2*hi)
        slope += weight / (2*alpha)
    assert slope < COST and gamma < -Q(".287")
    q = 210
    extra = (2*lp(q)+2)/q**2 + lp(q)/((q-1)*(q*q-1)) + Q(3, 2*(q-1))
    assert 2*slope*extra < Q(".0042")
    assert 3*251*77*ep(Q("-31.5"))/Q(".4") < Q("1e-7")
    # The generic two- and one-dimensional denominators.
    mass, mean = Q(1), Q(0)
    for p in primes_to(23):
        g = Q(1, p*(p-2))
        mass *= 1+g
        mean += lp(p)*g/(1+g)
    assert mass > Q("1.5") and mean < Q(".498") and mean+lp(2)/2 < Q(".845")
    assert math.prod(1+Q(1, p-2) for p in primes_to(23)) < 5
    assert Q("2.25")*ep(-11) < Q(".0015")
    assert math.prod(1-Q(1, (p-1)**2) for p in primes_to(101))*Q(".99") > Q(".65")
    assert ep(Q("42.83")) < 4*10**18


@cache
def basis(z):
    P = primes_to(exp_floor(z))
    v = math.prod(Q(p-2, p-1) for p in P)
    assert len(P) < 250 and v > Q(".1")
    return P, v


@cache
def choices(z):
    """Suggest upper Bonferroni weights. Exact checks are in coefficients()."""
    P, v = basis(z)
    options = []
    for k in range(min(len(P)+1, 24)):
        head = math.prod(1-1/(p-1) for p in P[:k])/float(v)
        shift = sum(math.log(p)/2 for p in P[:k])
        scale = head * 2**k
        a = [1., 0., 0., 0., 0.]
        s, t = a.copy(), [0.]*5
        total = 0.
        options.append((head, scale, shift*scale, k, k, 0))
        for m in range(k+1, len(P)+1):
            p = P[m-1]
            g = 1/(p-1)
            total += g
            if total >= 1-1e-12:
                break
            for i in range(min(m-k, 4), 0, -1):
                a[i] -= g*a[i-1]
                t[i] += (1-g)*math.log(p)*s[i-1] + (1-2*g)*t[i-1]
                s[i] += (1-2*g)*s[i-1]
            for j in range(2, min(4, m-k)+1, 2):
                mu = sum(s[:j+1])
                moment = sum(t[:j+1])+shift*mu
                options.append((head*sum(a[:j+1]), scale*mu, scale*moment, k, m, j))
    shortlist = []
    least = math.inf
    for opt in sorted(options):
        if opt[1] < least*1.05:
            shortlist.append(opt)
            least = min(least, opt[1])
    return shortlist


@cache
def coefficients(z, k, m, j):
    P, v = basis(z)
    assert 0 <= k <= m <= len(P) and j in (0, 2, 4)
    head = math.prod(Q(p-2, p-1) for p in P[:k])/v
    shift = sum((lp(p) for p in P[:k]), Q(0))/2
    assert sum(Q(1, p-1) for p in P[k:m]) < 1
    a = [Q(1)] + [Q(0)]*j
    s, t = a.copy(), [Q(0)]*(j+1)
    for p in P[k:m]:
        g = Q(1, p-1)
        for i in range(j, 0, -1):
            a[i] -= g*a[i-1]
            t[i] += (1-g)*lp(p)*s[i-1] + (1-2*g)*t[i-1]
            s[i] += (1-2*g)*s[i-1]
    return head*sum(a), head*2**k*sum(s), head*2**k*(sum(t)+shift*sum(s))


@cache
def first_power(a, z, y):
    assert 58 <= a < 77 and Q("5.375") <= z <= Q("7.125") and z < y <= Q("26.5")
    P, _ = basis(z)
    step = Q(1, 4)
    u = z
    last = None
    amount = Q(0)
    while u < y:
        w = min(y, u+step)
        t = float((u+w)/2)
        scale = 6*math.exp(t-float(a)/2)
        def rank(o):
            return o[0]+scale*(o[1]*(float(COST)*t-.28)+float(COST)*o[2])
        opt = min(choices(z), key=rank)
        A, S, T = coefficients(z, *opt[3:])
        A = up(A)
        D = up(6*ep(-a/2)*COST*S)
        C = up(6*ep(-a/2)*max(Q(0), COST*T-Q(".28")*S))
        rho = Q(".12")*u*ep(-u/2)
        lo = A/(1-em(-u))+em(u)*(C+u*D)
        hi = A/(1-ep(-u))+ep(u)*(C+u*D)
        if last is None:
            err = lp(z)+Q(".26157")-Q(1, 2)-sum(Q(1, p) for p in P)
            amount += up((hi if err > 0 else lo)*err)
        else:
            amount += up(rho*max(hi-last[0], last[1]-lo))
        variation = A/(1-ep(-u))-A/(1-em(-w))+ep(w)*(C+w*D)-em(u)*(C+u*D)
        area = A*(lp(w/u)+(ep(-u)-em(-w))/(u*(1-ep(-u))))
        area += D*(ep(w)-em(u))+C*((u+1)*ep(w)-(w+1)*em(u))/(u*w)
        amount += up(area+rho*variation)
        last = (A/(1-em(-w))+em(w)*(C+w*D), A/(1-ep(-w))+ep(w)*(C+w*D))
        u = w
    return up((amount+Q(".12")*y*ep(-y/2)*last[1])/2+Q("1e-7"))

def large_sieve_levels():
    scale = 10**15
    n = 6200000
    # Floor at each multiplication. Prefix masses use only positive terms.
    sp = array("H", [0])*(n+1)
    for p in range(2, math.isqrt(n)+1):
        if not sp[p]:
            for i in range(p*p, n+1, p):
                sp[i] = p
    wt = array("Q", [0])*(n+1)
    wt[1] = scale
    for i in range(2, n+1):
        p = sp[i] or i
        h = i//p
        if h % p:
            wt[i] = wt[h] if p == 2 else (2*wt[h])//(p-2)
    del sp
    total, pos = 0, 0
    levels = []
    for j in range(56, 261):
        y = Q(j, 8)
        end = min(n, exp_floor(y))
        for i in range(pos+1, end+1):
            total += wt[i]
        pos = end
        t = y-Q(".845")
        G = max(Q(total, scale), 3*(t*t/8 + Q(".45")*t))
        levels.append((y, G))
    return levels


def cells(path):
    if zipfile.is_zipfile(path):
        with zipfile.ZipFile(path) as archive:
            matches = [s for s in archive.namelist() if s.endswith("/inputs/square_refund.tsv")]
            assert len(matches) == 1
            data = archive.read(matches[0])
    else:
        data = Path(path).read_bytes()
    assert hashlib.sha256(data).hexdigest() == HASH
    rows = list(csv.DictReader(io.StringIO(data.decode("ascii")), delimiter="\t"))
    assert len(rows) == 2019
    yield Q("42.83"), Q(43), Q("4.0625"), Q(".180299999"), Q(".007999996"), True
    end = Q(43)
    for r in rows:
        a, c, z, y, v, m, debit = (Q(r[k]) for k in
            ("a", "b", "logz", "logy", "volume", "margin", "half_upper"))
        assert a == end and a < c
        end = c
        if a >= 980:
            continue
        assert c <= 980 and Q(r["log_square_cutoff"]) <= y
        quad = r["weight"] == "quadratic"
        v -= Q("1e-9")
        m -= Q("4e-9")
        assert m > 0 and v > 0
        if 58 <= a < 77:
            assert quad and c <= 77
            new_debit = first_power(Q(a*8//1, 8), z, y)
            m += max(0, debit-Q("1e-9")-new_debit)
        if a == 310:
            assert c == 315 and not quad and z == Q("29.75") and y == Q("102.25")
            m = max(m, Q(".001581522"))
        yield a, c, z, v, m, quad
    assert end == 4600


def loss(c, z):
    r = c/(em(z)-2)/z
    assert 0 < r < 1
    return 1/(1-r)


def basic(a, c, z, v, m, quad, levels):
    k = ep((1-BETA)*c/(2*BETA))
    assert k < Q("1.07") and c <= 130
    small = a < 65
    eps = Q(".0026" if small else ".00004")
    t = a*BETA/(1+BETA)-Q("4.606")
    assert t > 8 and t*t*ep(-t/2)/25 < eps
    if quad:
        D = Q(".338" if small else ".3334")
        assert 4*(Q(1, 12)+eps*(Q(8, 27)+Q(1, 12))+Q("1e-8")) < D
        J0 = 4*(k/3-Q(1, 5))+Q(".008")
    else:
        D = Q(".256" if small else ".2501")
        assert 1+eps-(1-eps)*Q(3, 4)*(1-Q("1e-8")) < D
        J0 = k/3+Q(".011")
    J = 2*(J0+Q(".012551"))/(1-Q("9.211")/a)
    main = D*(1-BETA)/BETA
    if a == 50:
        assert quad and c == Q("50.25")
        y0, y = Q(59, 8), Q(75, 8)
        G0, G = dict(levels)[y0], dict(levels)[y]
        def reciprocal(t):
            return 1/(main+J*(1+Q(3, 2)*ep(t+y))*ep(-a/2)/a)
        assert reciprocal(y0) > reciprocal(y)
        den = G0*reciprocal(y0)+(G-G0)*reciprocal(y)
        upper = loss(c, z)/den+(ep(y)+ep((1+1/BETA)*y))*ep(-a)
        return upper*c/(m*v*Q(2, 3))
    # Q = exp(y) is the same throughout this cell.
    def proposed(pair):
        y, G = map(float, pair)
        return (float(main)+float(J/a)*math.exp(2*y-float(a)/2))/G
    y, G = min((pair for pair in levels if pair[0] <= a/4), key=proposed)
    upper = loss(c, z)*(main+J*(1+ep(2*y))*ep(-a/2)/a)/G
    upper += (ep(y)+ep((1+1/BETA)*y))*ep(-a)
    return upper*c/(m*v*(Q(2, 3) if quad else Q(1, 2)))


def columns(a, c, theta, power=1):
    h = Q(".0003")
    cut = Q(".47")
    assert a >= 130 and theta <= Q(".154")
    assert h*cut*a > 0 and BETA/(1+BETA)-h/((1+BETA)*2*cut*a) > Q(".49")
    assert Q(1, 2)+h/(4*cut*a) < Q(".51")
    assert (1/(1+BETA)+Q(1, 2))/Q(".49")**2 < 6
    # Principal term prior to loss at primes above z.
    factor = Q("1.001")**2*ep(3*h)*(1+h/(cut*a))**2/BETA
    main = factor*(1+1/((power+1)*2*cut*a))*((1-BETA)/BETA+6*h/(2*cut*a))
    main /= Q(".75")*(theta*a+Q(".4"))
    errors = 100000*ep(3*h/2)*(1+Q(".03")*c/h)*c*ep((2*theta-Q(1, 2))*a)
    errors += 15*ep(-(1+power)*(1-cut*(1+1/BETA))*a)/a + 2*c*ep((theta-1)*a)
    return main, errors


def check(path):
    assert __debug__
    constants()
    assert ep(-Q("4.606")) < Q(".01") and ep(-Q("9.211")/2) < Q(".01")
    assert Q(".0026")*(2*Q("1.07")**2+4*Q(".07")+Q(".001")) < Q(".008")
    assert Q(".0026")*3*Q("1.07") < Q(".011")
    assert Q("1.25506")**2*2/Q(".47")**2 < 15
    levels = large_sieve_levels()
    groups = {i: [] for i in (0, 58, 77, 130, 190)}
    for a, c, z, v, m, quad in cells(path):
        group = max(i for i in groups if i <= a)
        if a < 130:
            ratio = basic(a, c, z, v, m, quad, levels)
        else:
            assert not quad
            main, errors = columns(a, c, Q(".092" if a < 190 else ".154"))
            ratio = (main*loss(c, z)+errors)/(m*v)
        margin = (1-ratio)*m*a*v*(Q(2, 3) if quad else Q(1, 2))/loss(c, z)
        groups[group].append((ratio, a, c, margin))
    assert [len(g) for g in groups.values()] == [69, 534, 807, 264, 230]
    for group in groups.values():
        ratio, a, c, _ = max(group)
        margin = min(row[-1] for row in group)
        print(len(group), "cells, worst", a, c, "ratio <", -(-ratio*10**8//1)/1e8,
              "coefficient >", (margin*10**9//1)/1e9)
    assert max(r[0] for g in groups.values() for r in g) < Q(".98")
    assert min(r[-1] for g in groups.values() for r in g) > Q(".0002")


def tail():
    # Explicit-formula and smoothed-column bounds at L = 130.
    h = Q(".0003")
    eta = Q("1e-8")
    assert (Q(".308")*130+lp(2**27+2)+6)/2 < Q(".26")*130
    assert 10/(eta*2**27) < 8 and (12+26*12+8)*Q(".26") < 90
    assert 9*eta/h+300*130*ep(-Q(".235")*130)/h < Q(".001")
    assert 2*(100/Q(".47"))**2 < 100000
    assert 130*Q(".092") > 11
    assert (Q(".308")*130+100)*6*ep(-Q(".235")*130)/eta < 1
    assert 2*130**2*ep(-Q(".235")*130) < 1
    triangle = (Q("11.2273")-Q("9.03054")-Q("2.16659")
                -Q(".025")*980**2*ep(Q("3.01")-Q(".020")*980)
                -sum(map(Q, (".00325", ".00306", ".00066", ".000003", ".0000001"))))/2
    assert triangle > Q(".0108495622")
    theta = Q(".154")
    for a, power, lower in ((980, 1, triangle), (4600, 0, Q(".0420627"))):
        main, errors = columns(Q(a), Q(a), theta, power)
        # Replace a/(theta*a+.4) by its limiting upper bound.
        cost = (main*(theta*a+Q(".4"))/theta+a*errors)/((power+1)*Q(".65"))
        print("tail from", a, "coefficient >", ((lower-cost)*10**9//1)/1e9)
        assert lower-cost > Q(".0002")


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit("Run python3 check_all_even_999.py path/to/square_refund.tsv")
    check(sys.argv[1])
    tail()
