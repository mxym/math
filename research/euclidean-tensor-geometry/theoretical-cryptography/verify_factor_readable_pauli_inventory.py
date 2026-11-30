#!/usr/bin/env python3
"""Exact witness-oracle, affine-span, and complete-volume inventory replays."""
from itertools import combinations
from random import Random

if not __debug__:
    raise RuntimeError("run without -O")


def coords(x):
    while x:
        yield (x & -x).bit_length() - 1
        x &= x - 1


def dot(x, y):
    return (x & y).bit_count() & 1


def span(rows):
    s = [0]
    for r in rows:
        s += [x ^ r for x in s]
    return s


def basis(rows):
    piv = {}
    for x in rows:
        while x:
            i = x.bit_length()
            if i not in piv:
                piv[i] = x
                break
            x ^= piv[i]
    return list(piv.values())


def mv(rows, x):
    return sum(dot(r, x) << i for i, r in enumerate(rows))


def null(rows, n):
    data = list(rows)
    pv = []
    h = 0
    for i in range(n):
        j = next((j for j in range(h, len(data)) if data[j] >> i & 1), None)
        if j is None:
            continue
        data[h], data[j] = data[j], data[h]
        for j in range(len(data)):
            if j != h and data[j] >> i & 1:
                data[j] ^= data[h]
        pv.append(i)
        h += 1
    return [1 << i | sum((data[j] >> i & 1) << q for j, q in enumerate(pv))
            for i in range(n) if i not in pv]


def solve(rows, bits, n):
    coeff = [r | (b << n) for r, b in zip(rows, bits)]
    h = 0
    pv = []
    for i in range(n):
        j = next((j for j in range(h, len(coeff)) if coeff[j] >> i & 1), None)
        if j is None:
            continue
        coeff[h], coeff[j] = coeff[j], coeff[h]
        for j in range(len(coeff)):
            if j != h and coeff[j] >> i & 1:
                coeff[j] ^= coeff[h]
        pv.append(i)
        h += 1
    assert not any(x == 1 << n for x in coeff)
    return sum((coeff[j] >> n & 1) << q for j, q in enumerate(pv))


def split(w, n):
    return w & ((1 << n) - 1), w >> n


def symplectic(w, t, n):
    a, b = split(w, n)
    c, d = split(t, n)
    return dot(a, d) ^ dot(b, c)


def readable(w, n, fixed_z=0):
    a, b = split(w, n)
    return not (a & b or a & fixed_z)


def chart_witness(G, n, fixed_z=0):
    if not G:
        return 0
    mask = (1 << n) - 1
    x = [w & mask for w in G]
    z = [w >> n for w in G]
    r = len(G)
    tr_x = [sum((a >> i & 1) << j for j, a in enumerate(x)) for i in range(n)]
    pure = null(tr_x, r)
    if pure:
        v = 0
        for j in coords(pure[0]):
            v ^= G[j]
        assert v and (v & mask) == 0
        return v
    E = null(x, n)
    pairs = [(i, j) for i in range(n) for j in range(i, n)]
    ix = {p: i for i, p in enumerate(pairs)}
    lhs, rhs = [], []
    for a, b in zip(x, z):
        for i in range(n):
            lhs.append(sum(1 << ix[(min(i, j), max(i, j))] for j in coords(a)))
            rhs.append(b >> i & 1)
    c = solve(lhs, rhs, len(pairs))
    H = [0] * n
    for q in coords(c):
        i, j = pairs[q]
        H[i] |= 1 << j
        H[j] |= 1 << i
    for a,b in zip(x,z):
        assert mv(H,a)==b
    k = n-r
    for h in range(1, min(n, 2**(k+1))+1):
        for s in combinations(coords(mask ^ fixed_z), h):
            a = sum(1 << i for i in s)
            if not mv(E, a) and not (a & mv(H, a)):
                return a | (mv(H,a) << n)
    return 0


def axis_centralizer(G, n, xi):
    mask = (1 << n) - 1
    tr = [(x & xi) ^ (z & (mask ^ xi)) for x, z in
          [split(w,n) for w in G]]
    vec = null(tr, n)
    return [(s & (mask ^ xi)) | ((s & xi) << n) for s in vec]


def volumes(w, n, fixed, values):
    x, z = split(w,n)
    supp = x | z
    if ((values ^ z) & supp & fixed):
        return 0
    return 1 << (n - (fixed | supp).bit_count())


def inventory(G, n, fixed_z, weight, constant, normalizer=(0,)):
    free = [i for i in range(n) if not (fixed_z >> i & 1)]
    known = {}
    k = n-len(G)

    def deficit(F, V):
        return (constant*sum(volumes(w,n,F,V) for w in normalizer)
                - sum(wt*volumes(w,n,F,V) for w,wt in known.items()))

    while deficit(fixed_z, fixed_z):
        F = V = fixed_z
        for i in free:
            d0 = deficit(F | (1<<i), V)
            d1 = deficit(F | (1<<i), V | (1<<i))
            assert d0>=0 and d1>=0 and d0+d1==deficit(F,V)
            F |= 1<<i
            if not d0:
                assert d1
                V |= 1<<i
        v = axis_centralizer(G, n, V)
        words = span(v)
        mult = sum(volumes(w,n,F,V) for w in normalizer)
        assert len(words)==(1<<k)*mult
        assert sum(weight(w) for w in words)==constant*mult
        new = next(w for w in words if w not in known and weight(w))
        known[new] = weight(new)
    return set(known)


def aff_span(G, O, n, fixed_z):
    possible = span(G)
    w = chart_witness([*G, O],n,fixed_z)
    if not w:
        return set(), 0
    assert w ^ O in possible
    lower = []
    upper = G[:]
    queries = 0
    while len(lower)<len(upper):
        f = next(x for x in null(lower,2*n) if any(dot(x,t) for t in upper))
        pivot = next(g for g in G if dot(g,f))
        H = [g ^ (pivot if dot(g,f) else 0) for g in G if g != pivot]
        representative = w ^ pivot
        v = chart_witness([*H, representative],n,fixed_z)
        if v:
            assert v ^ representative in span(H)
            assert dot(v^w,f)==1
            lower.append(v^w)
        else:
            h = next(u for u in upper if dot(u,f))
            upper=[u^(h if dot(u,f) else 0) for u in upper if u!=h]
        queries += 1
    assert queries<=len(G)
    return {w^g for g in span(lower)}, queries


def triangular_group(n,k,rng):
    # A random per-future-class sweep yields exact uniformity by the earliest
    # selected vertex. Its graph can have dense cross blocks.
    types = list(range(k)) + [rng.randrange(k) for _ in range(n-k)]
    rng.shuffle(types)
    E = [sum(1<<i for i,c in enumerate(types) if c==j) for j in range(k)]
    diag = [rng.randrange(2) for _ in range(k)]
    H = [diag[c]<<i for i,c in enumerate(types)]
    for i in range(n):
        material = rng.randrange(1<<k)
        for j in range(i+1,n):
            v = (1^diag[types[i]]) if types[i]==types[j] else material>>types[j]&1
            H[i] |= v<<j
            H[j] |= v<<i
    G = [a | mv(H,a)<<n for a in null(E,n)]
    for i in range(n):
        if rng.randrange(2):
            v = 1<<i | 1<<(i+n)
            G = [g ^ (v if dot(g,v) else 0) for g in G]
    return G


def cnot(w,n,c,t):
    a,b=split(w,n)
    if a>>c&1:
        a^=1<<t
    if b>>t&1:
        b^=1<<c
    return a | (b<<n)


def canonical_phase(w,n):
    x,z=split(w,n)
    return (x&z).bit_count()&3


def product_phase(u,v,n):
    _,z=split(u,n)
    x,_=split(v,n)
    return (canonical_phase(u,n)+canonical_phase(v,n)-canonical_phase(u^v,n)+2*dot(z,x))&3


def rotate(a,b,r):
    return ((a,b),(-b,a),(-a,-b),(b,-a))[r&3]


def direct_moment(G,O,n,fixed,rng):
    signed={0:0}
    for g in G:
        flag=2*rng.randrange(2)
        signed.update({t^g:(p+flag+product_phase(t,g,n))&3
                       for t,p in list(signed.items())})
    assert all(p in (0,2) for p in signed.values())
    def term(w):
        a,b=split(w,n)
        if not readable(w,n,fixed):
            return 0
        y=1
        for i in range(n):
            if not(fixed>>i&1):
                y*=24 if a>>i&1 else (-7 if b>>i&1 else 25)
        return y
    normal=sum((1 if p==0 else -1)*term(g) for g,p in signed.items())
    moment=sum((1 if (p+product_phase(O,g,n))%4==0 else -1)*term(O^g)
               for g,p in signed.items())
    vec=[[0,0] for _ in range(1<<n)]
    for x in range(1<<n):
        if x&fixed:continue
        raw=1
        for i in range(n):
            if not(fixed>>i&1): raw*=4 if x>>i&1 else 3
        for g,p in signed.items():
            a,b=split(g,n)
            y=x^a
            u,v=rotate(raw,0,p+canonical_phase(g,n)+2*dot(b,x))
            vec[y][0]+=u
            vec[y][1]+=v
    nx=sum(a*a+b*b for a,b in vec)
    assert nx==(1<<len(G))*normal
    real=imag=0
    a,b=split(O,n)
    for s,(x,y) in enumerate(vec):
        u,v=rotate(x,y,canonical_phase(O,n)+2*dot(s,b))
        c,d=vec[s^a]
        real+=u*c+v*d
        imag+=v*c-u*d
    assert not imag
    assert nx*moment==normal*real



def main():
    rng = Random(5395144)
    inv = weighted = cols = calls = 0
    zeros = sup = checks = nonunif = 0
    for _ in range(100):
        n = rng.randrange(2,8)
        k = rng.randrange(1,min(3,n)+1)
        G = triangular_group(n,k,rng)
        # Some sites have only the local Z axis available (a pure stabilizer input).
        fixed = rng.randrange(1<<n) & rng.randrange(1<<n)
        assert not chart_witness(G,n,fixed)
        rhs=[(g>>n) | ((g&((1<<n)-1))<<n) for g in G]
        perp=span(null(rhs,2*n))
        compatible={w for w in perp if readable(w,n,fixed)}
        found=inventory(G,n,fixed,lambda w:1,1<<k)
        assert found==compatible
        inv+=len(found)
        # Actual logical Pauli O, never choose it from G.
        harmless=set(span(G))
        options=[b for b in perp if b not in harmless]
        for i in range(3):
            O=rng.choice(options)
            expect={g^O for g in harmless if readable(g^O,n,fixed)}
            found, used=aff_span(G,O,n,fixed)
            cols+=1
            calls+=used
            zeros+=not expect
            actual = set()
            if expect:
                x=next(iter(expect))
                actual={x^g for g in span(basis(u^x for u in expect))}
            assert found==actual
            q=1<<(k-1)
            w=lambda b:q if b^O in harmless else symplectic(b,O,n)
            got=inventory(G,n,fixed,w,q)
            assert got=={b for b in compatible if w(b)}
            weighted+=len(got)
    for _ in range(32):
        n = rng.randrange(3,7)
        k = rng.randrange(1,3)
        G = triangular_group(n,k,rng)
        for j in range(1+rng.randrange(5)):
            i,t = rng.sample(range(n),2)
            G = [cnot(g,n,i,t) for g in G]
        fixed = rng.randrange(1<<n) & rng.randrange(1<<n)
        norm = [w for w in span(G) if readable(w,n,fixed)]
        nonunif += len(norm)>1
        rhs=[(g>>n) | ((g&((1<<n)-1))<<n) for g in G]
        perp=span(null(rhs,2*n))
        compatible={w for w in perp if readable(w,n,fixed)}
        found=inventory(G,n,fixed,lambda w:1,1<<k,norm)
        assert found==compatible
        sup+=len(found)
        opt=[o for o in perp if o not in span(G)]
        for _ in range(2):
            direct_moment(G,rng.choice(opt),n,fixed,rng)
            checks+=1
    assert cols==300 and inv>500 and weighted>500 and zeros>0 and nonunif>0
    print("complete axis inventories",inv,"weighted inventories",weighted)
    print("affine targets",cols,"span queries",calls,"empty cosets",zeros)
    print("supplied-normalizer word entries",sup,"nonuniform normalizers",nonunif,
          "signed physical moment checks",checks)
    print("PASS readable character inventories")


if __name__ == "__main__":
    main()
