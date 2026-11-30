"""Finite synthetic checks for ramified-digit-rank Gaussian stock (Python + mpmath).

The checker verifies algebraic and numerical identities on small declared
models. It is not a full sampler and does not process noisy input.
"""
from fractions import Fraction as F
from itertools import product
from math import comb, prod
from random import Random
import mpmath as mp

mp.mp.dps = 55


def choose(n, k):
    return comb(n, k) if 0 <= k <= n else 0


def mass_dp(p, weights, d):
    dim = d+1
    tab = {(0,)*dim: 1}
    for j, w in enumerate(weights):
        nex = {}
        col = tuple(choose(j, i) for i in range(dim))
        for s, mass in tab.items():
            for c, val in enumerate(w):
                t = tuple((a+b*c) % p for a,b in zip(s,col))
                nex[t] = nex.get(t,0)+mass*val
        tab = nex
    return [tab.get((0,)*d+(c,), 0) for c in range(p)]


def mass_free(p, weights, d):
    vals = [0]*p
    for c, tail in product(range(p), product(range(p),repeat=p-d-1)):
        v = [0]*(d+1)+list(tail)
        for i in reversed(range(d+1)):
            v[i] = (int(i == d)*c-sum(choose(j,i)*v[j]
                               for j in range(i+1,p))) % p
        vals[c] += prod(w[a] for w,a in zip(weights,v))
    return vals


def radix_mass(p, weights, depth):
    n = len(weights)
    if n == 1:
        assert depth == 0
        return sum(weights[0]), 0
    m = n//p
    d, r = divmod(depth, m)
    table = []
    for i in range(m):
        block = [weights[i+j*m] for j in range(p)]
        a,b = mass_dp(p,block,d),mass_free(p,block,d)
        assert a == b
        table.append(a)
    x,count = radix_mass(p, table, r)
    return x,count+m


def check_radix():
    checks, blocks = 0,0
    for p,n in [(2,8),(3,9),(5,5)]:
        for marker in range(3):
            weights = [[(4*j+3*v+v*j+marker) % 9
                        for v in range(p)] for j in range(n)]
            hist = [0]*(n+1)
            for word in product(range(p), repeat=n):
                wt = prod(weights[j][v] for j,v in enumerate(word))
                if not wt:
                    continue
                k = next((i for i in range(n) if sum(
                    choose(j,i)*v for j,v in enumerate(word))%p), n)
                hist[k] += wt
            for k in range(n):
                out, count = radix_mass(p,weights,k)
                assert out == sum(hist[k:])
                checks += 1
                blocks += count
    return checks,blocks


def rank(p, rows):
    a = [list(r) for r in rows]
    r = 0
    for j in range(len(a[0])):
        u = next((i for i in range(r,len(a)) if a[i][j] % p), None)
        if u is None:
            continue
        a[u],a[r] = a[r],a[u]
        v = pow(a[r][j]%p,-1,p)
        a[r] = [(c*v)%p for c in a[r]]
        for i in range(r+1,len(a)):
            v = a[i][j]
            a[i] = [(b-v*c)%p for b,c in zip(a[i],a[r])]
        r += 1
        if r == len(a):
            break
    return r


def check_trace_blocks():
    rr = Random(1408)
    checks = ranks = 0
    for p in (3,5,7,11):
        for i in range(p):
            rows = [[choose(j,k) % p for j in range(p)] for k in range(i+1)]
            assert rank(p,rows) == i+1
            if i < p-1:
                assert sum(rows[-1]) % p == 0
            ranks += 1
        for m in (1,p,p*p) if p < 8 else (1,p):
            n = (p-1)*m
            for _ in range(12):
                x = [[rr.randrange(-20,20) for _ in range(p)] for i in range(m)]
                y = [[(sum(choose(j,d)*a[j] for j in range(p)))%p
                      for a in x] for d in range(p-1)]
                for index in sorted(set([0,n-1,m-1,m*(p-2)]
                                   +[rr.randrange(n) for _ in range(14)])):
                    d,k = divmod(index,m)
                    lhs = sum(x[i][j]*choose(i+j*m,index)
                              for i in range(m) for j in range(p))
                    rhs = sum(y[d][j]*choose(j,k) for j in range(m))
                    assert (lhs-rhs)%p == 0
                    checks += 1
    return ranks,checks


def check_relative_transfer():
    rr = Random(117)
    count = 0
    for u,p,sgn in product(range(2,14),(2,3,7,19),(-1,1)):
        for _ in range(30):
            big = rr.randrange(8*u*p,24*u*p+1)
            target = rr.randrange(u)
            z = [sgn*big]+[rr.randrange(-big,big+1) for i in range(u-2)]
            z.append(target-sum(z))
            j = next(j for j in range(1,u)
                     if (z[j] <= F(-big,2*u) if sgn>0 else z[j]>=F(big,u)))
            step = p*(big//(4*u*p))
            after = z.copy()
            after[0] -= sgn*step
            after[j] += sgn*step
            center = F(target,u)
            assert sum(after) == target and all((a-b)%p==0 for a,b in zip(z,after))
            assert (z[0]-center)**2-(after[0]-center)**2 >= F(big*big,8*u)
            assert (after[j]-center)**2 <= (z[j]-center)**2
            count += 1
    return count


def check_wide():
    checks = 0
    for p,u,heat,offset in product((3,5),(2,3),(3,7),(1,9)):
        widths = [mp.mpf(p*p*(heat+2*i)) for i in range(u)]
        cs = [mp.mpf((2*i+offset) % 7)/7 for i in range(u)]
        total = offset-4
        ws = sum(widths)
        expected = mp.sqrt(prod(widths)/ws)/p**(u-1)
        expected *= mp.exp(-mp.pi*(total-sum(cs))**2/ws)
        for a in (0,1,p-1):
            x0 = [(a+i) % p for i in range(u-1)]
            x0.append(total-sum(x0))
            mass = mp.mpf(0)
            for ys in product(range(-24,25), repeat=u-1):
                vals = [z+p*k for z,k in zip(x0[:-1],ys)]
                vals.append(total-sum(vals))
                mass += mp.exp(-mp.pi*sum((x-c)**2/w for x,c,w in zip(vals,cs,widths)))
            assert abs(mass/expected-1) <= 4*u*mp.exp(-mp.pi*heat/2)
            checks += 1
    return checks


if __name__ == "__main__":
    print("PASS weighted radix answers / local double route:",check_radix())
    print("PASS Hasse moment ranks / direct expansions:",check_trace_blocks())
    print("PASS congruence-preserving tail transfers:",check_relative_transfer())
    print("PASS wide coset relative normalizers:",check_wide())
