"""Independent checks for the affine-conditioned Gauss-sum screen.
Run with ordinary Python 3. No nonstandard dependencies."""
from fractions import Fraction
from itertools import combinations
from random import Random

if not __debug__:
    raise RuntimeError("Checks require ordinary Python, without -O")


def frozen_matchings(n):
    r = Random(2026113000+n)
    for _ in range(200000):
        used, M = set(), []
        for _ in range(3):
            w = list(range(n))
            r.shuffle(w)
            bank = [tuple(w[i:i+3]) for i in range(0, n, 3)]
            E = {tuple(sorted(p)) for T in bank for p in combinations(T, 2)}
            if E & used:
                break
            used |= E
            M.append(bank)
        if len(M) == 3:
            return M
    raise ValueError("frozen generator exhausted")


def path_phase(n, banks, t):
    """F2 polynomial as the set of its nonzero monomial bit masks."""
    d = len(banks)
    assert n % 3 == 0 and d >= 1 and 0 <= t < n
    for bank in banks:
        assert sorted(i for T in bank for i in T) == list(range(n))
        assert all(len(T) == 3 for T in bank)
    pol = set()
    def xor(mask):
        if mask in pol:
            pol.remove(mask)
        else:
            pol.add(mask)
    def base(j, b):
        return n*(2*(d-1) if j == d-1 else 2*j+b)
    for j, bank in enumerate(banks):
        for b in (0, 1):
            start = base(j, b)
            for T in bank:
                xor(sum(1 << (start+i) for i in T))
                if j == d-1 and b == 1 and t in T:
                    xor(sum(1 << (start+i) for i in T if i != t))
            if j:
                prev = base(j-1, b)
                for i in range(n):
                    xor((1 << (start+i)) | (1 << (prev+i)))
                if j == d-1 and b == 1:
                    xor(1 << (prev+t))
    return n*(2*d-1), pol



def open_prefix_phase(n, banks, endpoint):
    """One copy, fixed computational endpoint; ANF on earlier labels."""
    D = n*(len(banks)-1)
    pol = set()
    for j, bank in enumerate(banks[:-1]):
        for T in bank:
            pol.add(sum(1<<(n*j+i) for i in T))
        if j:
            for i in range(n):
                pol.add((1<<(n*(j-1)+i)) | (1<<(n*j+i)))
    if D:
        for i in range(n):
            if (endpoint >> i) & 1:
                pol.add(1<<(D-n+i))
    if sum(all((endpoint >> i) & 1 for i in T) for T in banks[-1]) & 1:
        pol.add(0)
    return D, pol


def evaluate(pol, x):
    return sum((x & p) == p for p in pol) & 1


def walsh(v):
    v = v[:]
    h = 1
    while h < len(v):
        for a in range(0, len(v), 2*h):
            for i in range(a, a+h):
                x, y = v[i], v[i+h]
                v[i], v[i+h] = x+y, x-y
        h *= 2
    return v


def independent_physical(n, banks, t):
    assert n <= 9 # Never evaluate a full frozen state in this verifier.
    v = [1]*(1 << n)
    for j, bank in enumerate(banks):
        if j:
            v = walsh(v)
        # Deliberately separate representation from the path compiler.
        for z in range(1 << n):
            for a, b, c in bank:
                if ((z >> a) & (z >> b) & (z >> c) & 1):
                    v[z] = -v[z]
    return Fraction(sum(v[z]*v[z ^ (1 << t)] for z in range(1 << n)),
                    1 << (n*len(banks)))


def rand_banks(r, n, d):
    B = []
    for _ in range(d):
        w = list(range(n))
        r.shuffle(w)
        B.append([tuple(w[i:i+3]) for i in range(0, n, 3)])
    return B


def subspaces(D):
    """All binary linear subspaces, by unique reduced row echelon bases."""
    for k in range(D+1):
        for piv in combinations(range(D), k):
            free = [(j, c) for j, p in enumerate(piv) for c in range(p+1, D)
                    if c not in piv]
            for x in range(1 << len(free)):
                rows = [1 << b for b in piv]
                for i, (j,c) in enumerate(free):
                    if x >> i & 1:
                        rows[j] |= 1 << c
                yield rows


def span(rows):
    out = [0]
    for a in rows:
        out += [x ^ a for x in out]
    return out


def restricted_degree(v):
    v = v[:]
    for i in range((len(v)-1).bit_length()):
        for x in range(len(v)):
            if x >> i & 1:
                v[x] ^= v[x ^ (1 << i)]
    return max((i.bit_count() for i, x in enumerate(v) if x), default=-1)


def verify():
    r = Random(2026120101)
    n_paths = 0
    for n, d in [(3,1)]*4+[(3,2)]*5+[(3,3)]*3+[(6,1)]*3+[(6,2)]+[(9,1)]:
        M, t = rand_banks(r, n, d), r.randrange(n)
        D, pol = path_phase(n, M, t)
        actual = Fraction(sum(1-2*evaluate(pol,x) for x in range(1 << D)), 1 << (n*d))
        assert actual == independent_physical(n, M, t)
        if n <= 6:
            paths = []
            for y in range(1 << n):
                k, P = open_prefix_phase(n, M, y)
                paths.append(sum(1-2*evaluate(P,x) for x in range(1 << k)))
            prod = sum(paths[y]*paths[y ^ (1<<t)] for y in range(1 << n))
            assert Fraction(prod, 1 << (n*d)) == actual
        n_paths += 1
    n_sub = 0
    for g in (1,2):
        D = 3*g
        C = {(7 << (3*i)) for i in range(g)}
        Q = {x for x in range(1 << D) if x.bit_count() <= 2 and r.randrange(2)}
        maxdim = 0
        for W in subspaces(D):
            s = span(W)
            z = r.randrange(1 << D)
            k = restricted_degree([evaluate(C|Q,z^x) for x in s])
            if k <= 2:
                assert len(W) <= 2*g
                maxdim = max(maxdim, len(W))
            n_sub += 1
        assert maxdim == 2*g
    n_corr = n_piece = 0
    for g in (1,2,3):
        for _ in range(24):
            D = 3*g+r.randrange(3)
            C = {(7 << (3*i)) for i in range(g)}
            eligible = [x for x in range(1 << D) if x.bit_count() <= 2]
            Q = {x for x in eligible if r.randrange(2)}
            f = [1-2*evaluate(C|Q,x) for x in range(1 << D)]
            assert abs(sum(f))*4**g <= 3**g*len(f)
            assert sum(1-2*evaluate(C,x) for x in range(len(f)))*4**g == 3**g*len(f)
            n_corr += 1
            # Arbitrary binary invertible coordinate transform, then disjoint affine pieces.
            rows = [1<<i for i in range(D)]
            for _ in range(5*D):
                a, b = r.sample(range(D),2)
                rows[a] ^= rows[b]
            s = span(rows)
            k = r.randrange(min(D,4)+1)
            L = 1<<k
            scores = [0]*L
            polys = [{x for x in eligible if r.randrange(2)} for _ in range(L)]
            for z, x in enumerate(s):
                c = z & (L-1)
                scores[c] += f[x]*(1-2*evaluate(polys[c],x))
            assert max(map(abs,scores))*4**g <= len(f)*3**g
            assert abs(sum(scores))*4**g <= L*len(f)*3**g
            n_piece += 1
    print("independent physical path checks:",n_paths,
          "all small subspaces:",n_sub,"correlation / partition checks:",n_corr,n_piece)
    for n,d in [(15,16),(18,10)]:
        M = frozen_matchings(n)
        D, pol = path_phase(n,[M[j % len(M)] for j in range(d)],n//2)
        cubic = [x for x in pol if x.bit_count() == 3]
        assert len(cubic) == 2*(d-1)*(n//3)
        assert all(a & b == 0 for a,b in combinations(cubic,2))
        g = len(cubic)
        assert D == 3*g+n
        # If peeling the last three banks plus the endpoint of prefix, leaves an open
        # prefix interior with d-4 genuine complete summed banks in each copy.
        prefix = [M[j % len(M)] for j in range(d-3)]
        _, PL = open_prefix_phase(n, prefix, 1 << (n//2))
        _, PR = open_prefix_phase(n, prefix, (1<<n)-1)
        CL = {x for x in PL if x.bit_count() == 3}
        CR = {x for x in PR if x.bit_count() == 3}
        assert CL == CR and all(a & b == 0 for a,b in combinations(CL,2))
        gprefix = 2*len(CL)
        assert (D,g,gprefix) == {(15,16):(465,150,120),(18,10):(342,108,72)}[n,d]
        def approx_pieces(num):
            a, b = 4**(num+1), 5*3**num # >=80 percent correlation: 90 percent agreement
            return (a+b-1)//b
        print("frozen",n,d,"D/g",D,g,"exact leaves: 2^"+str(g),
              "90-percent agreement leaves:",approx_pieces(g),
              "open prefix paired g:",gprefix,"leaves for 90 percent:",approx_pieces(gprefix))
    print("No frozen answer, state or complete contraction evaluated.")


if __name__ == "__main__":
    verify()
