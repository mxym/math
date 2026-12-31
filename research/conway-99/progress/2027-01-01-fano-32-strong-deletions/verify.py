"""Integer checks for surviving strong contacts under vertex deletions."""
from math import comb
from itertools import product

if not __debug__:
    raise RuntimeError("enable assertions")


def beta(total, n):
    q, r = divmod(total, n)
    return (n-r)*comb(q, 2) + r*comb(q+1, 2)


def check(n, b, fee):
    pairs = comb(n, 2)
    bound = beta(b, n)
    margins = []
    for g in range(n-25+1):
        for r in range(g):
            for c in range(10+r):
                assert comb(c+1, 2)-r <= fee
        margins.append(bound-fee*g-9*(pairs-g))
    print(n, "blue lower", b, "common pairs", bound, "margins", margins)
    assert min(margins)>0


def deletion(t):
    low = 10000
    for h in range(8, 49):
        for D in range(87, 236, 2): # delta^2 <= 5 delta
            energy = 14*(D-h)-1090
            if energy<0:
                continue
            for deg in product(range(4), repeat=t):
                if t==2 and max(deg)>h-7:
                    continue # one-deletion consequence
                # An internal edge of X is counted twice in sum(deg).
                for internal in range(1+(t==2 and min(deg)>0)):
                    g = h-sum(deg)+internal
                    if not 0<=g<=7-t:
                        continue
                    min_s = 0
                    for d in deg:
                        # Negative mass in any subset is at most energy/2.
                        vals = [s for s in range(8-2*d) if 2*(-16+2*d+4*s)>=-energy]
                        if not vals:
                            break
                        min_s += min(vals)
                    else:
                        low = min(low, 565+D-50*t-6*g+2*min_s)
    return low


assert beta(562, 31)==4815 and beta(524, 30)==4318
assert deletion(1)>=566
check(31, 562, 100)
assert deletion(2)>=524
check(30, 524, 87)
print("PASS: at least 7 and 6 strong contacts after one and two deletions.")

