#!/usr/bin/env python3
"""Small exact regression for recovered paired finite-field Fourier blocks."""
from itertools import combinations, product
from random import Random

if not __debug__:
    raise RuntimeError("run without -O")


def indices(x):
    while x:
        b = x & -x
        yield b.bit_length() - 1
        x ^= b


def lin(cols, x):
    y = 0
    for i in indices(x):
        y ^= cols[i]
    return y


def compose(a, b):
    return [lin(a, u) for u in b]


def eye(n):
    return [1 << i for i in range(n)]


def transpose(a, m):
    return [sum(1 << i for i, u in enumerate(a) if u >> j & 1) for j in range(m)]


def span(gens):
    tab = {}
    for i, x in enumerate(gens):
        c = 1 << i
        while x:
            d = x.bit_length() - 1
            if d not in tab:
                tab[d] = (x, c)
                break
            y, v = tab[d]
            x ^= y
            c ^= v
    return tab


def coord(tab, x):
    c = 0
    while x:
        d = x.bit_length() - 1
        if d not in tab:
            return None
        y, v = tab[d]
        x ^= y
        c ^= v
    return c


def inverse(a):
    d = span(a)
    assert len(d) == len(a)
    return [coord(d, u) for u in eye(len(a))]


def null(rows, n):
    r = span(rows)
    ans = []
    for j in range(n):
        if j not in r:
            x = 1 << j
            for k in sorted(r):
                if (r[k][0] & x).bit_count() & 1:
                    x |= 1 << k
            ans.append(x)
    return ans


def pack(a):
    n = len(a)
    return sum(x << (n * i) for i, x in enumerate(a))


def unpack(v, n):
    return [(v >> (n * i)) & ((1 << n) - 1) for i in range(n)]


def times(a, b, n):
    return pack(compose(unpack(a, n), unpack(b, n)))


def mobius(values, n):
    v = list(values)
    for j in range(n):
        bit = 1 << j
        for k in range(1 << n):
            if k & bit:
                v[k] ^= v[k ^ bit]
    return v


def anf(v, n):
    return [k for k, b in enumerate(mobius(v, n)) if b]


def val(f, x):
    return sum(x & m == m for m in f) & 1


def tensor(f, n):
    cubic = {m for m in f if m.bit_count() == 3}
    return [[sum((1 << k) for k in range(n) if i != j and k != i and k != j
                 and ((1 << i) | (1 << j) | (1 << k)) in cubic)
             for j in range(n)] for i in range(n)]


def centroid(t, n):
    assert not null((t[i][j] for i in range(n) for j in range(n)), n)
    rows = []
    for i, j, k in product(range(n), repeat=3):
        a = t[j][k] << (n * i)
        rows.append(a ^ (t[i][k] << (n * j)))
        rows.append(a ^ (t[i][j] << (n * k)))
    return null(rows, n * n)


def primitive_ids(C, n):
    sq = [times(x, x, n) for x in C]
    if len(span(sq)) != len(C):
        return None
    fields = []
    pending = [(pack(eye(n)), C)]
    while pending:
        one, c = pending.pop()
        fixed = null(transpose([times(x, x, n) ^ x for x in c], n*n), len(c))
        if len(fixed) == 1:
            fields.append((one, c))
        else:
            e = next(lin(c, v) for v in fixed if lin(c, v) != one)
            for u in (e, one ^ e):
                d = [times(u, c0, n) for c0 in c]
                fields_pending = span(d)
                pending.append((u, [fields_pending[i][0] for i in fields_pending]))
    return fields


def power_field(one, c, n):
    a = len(c)
    # Independently find the small field generator by enumeration, rather than
    # the inclusion-exclusion algorithm in the proof.
    for k in range(1 << a):
        x = lin(c, k)
        powers = [one]
        for _ in range(a):
            powers.append(times(powers[-1], x, n))
        lookup = span(powers[:-1])
        if len(lookup) == a:
            rel = coord(lookup, powers[-1])
            assert rel is not None
            return powers[:-1], (1 << a) | rel
    raise AssertionError("no generator")


def basis_over_field(one, powers, n):
    want = unpack(one, n)
    b = []
    for v in want:
        if coord(span(b), v) is None:
            b += [lin(unpack(p, n), v) for p in powers]
    assert len(b) == len(span(want)) == len(span(b))
    return b


def mul(x, y, mod):
    z = 0
    a = mod.bit_length() - 1
    while y:
        if y & 1:
            z ^= x
        x <<= 1
        y >>= 1
        if x >> a:
            x ^= mod
    return z


def trace(x, mod):
    a = mod.bit_length() - 1
    y = 0
    for _ in range(a):
        y ^= x
        x = mul(x, x, mod)
    assert y in (0, 1)
    return y


def tuple_mul(exps, tup, mod):
    v = 1
    for e, t in zip(exps, tup):
        for _ in range(e):
            v = mul(v, t, mod)
    return v


def lift_trace(s, a, mod, D):
    r = s.bit_length() - 1
    assert 1 << r == s and r % a == 0
    r //= a
    q = 1 << a
    tups = [[(x >> (a*j)) & (q-1) for j in range(r)] for x in range(s)]
    mon = [u for u in product(range(D+1), repeat=r) if sum(u) <= D]
    coeff = []
    columns = []
    for e in mon:
        vals = [tuple_mul(e, xx, mod) for xx in tups]
        for bit in range(a):
            c = 1 << bit
            col = sum(trace(mul(c,v,mod),mod) << x for x,v in enumerate(vals))
            columns.append(col)
            coeff.append((e, c))
    def get(table):
        w = coord(span(columns), sum(b << i for i,b in enumerate(table)))
        if w is None:
            return None
        return [coeff[i] for i in indices(w)]
    def tab(p):
        return [sum(trace(mul(c,tuple_mul(e,t,mod),mod),mod) for e,c in p) & 1
                for t in tups]
    return get, tab


def dot(x, y):
    return (x & y).bit_count() & 1


def walsh(v):
    a = list(v)
    step = 1
    while step < len(a):
        for start in range(0, len(a), 2*step):
            for i in range(start, start + step):
                x, y = a[i], a[i+step]
                a[i], a[i+step] = x+y, x-y
        step *= 2
    return a


def overlap(f, g, M):
    t = walsh([1 - 2*b for b in f])
    return sum((1-2*b)*t[lin(M,y)] for y,b in enumerate(g))


def run_recovery(f, g, M, expected):
    n = len(M)
    cf = centroid(tensor(anf(f,n), n), n)
    cg = centroid(tensor(anf(g,n), n), n)
    Minv = inverse(M)
    def adj(A):
        return pack(compose(Minv, compose(transpose(unpack(A,n),n), M)))
    aligned = len(cf) == len(cg) and all(coord(span(cg),adj(A)) is not None for A in cf)
    if not aligned:
        return "mismatch"
    data = primitive_ids(cf,n)
    if data is None:
        return "nonreduced"
    assert sorted(len(C) for _,C in data) == sorted(expected)
    X, Y, meta = [], [], []
    for one, K in data:
        powers, mod = power_field(one, K, n)
        x = basis_over_field(one,powers,n)
        y = basis_over_field(adj(one),list(map(adj,powers)),n)
        assert len(x) == len(y) == 3*len(K)
        start = len(X)
        X += x
        Y += y
        meta.append((start, len(x), len(K), mod))
    assert len(span(X)) == len(span(Y)) == n
    B = compose(transpose(X,n),compose(M,Y))
    prod = 1 - 2*(f[0] ^ g[0])
    separated_x = bytearray(1 << n)
    separated_y = bytearray(1 << n)
    direct_x = [f[lin(X,u)] ^ f[0] for u in range(1 << n)]
    direct_y = [g[lin(Y,u)] ^ g[0] for u in range(1 << n)]
    for s, width, a, mod in meta:
        mask = ((1 << width) - 1) << s
        assert not any(B[i] & ~mask for i in range(s, s+width))
        bx = [(B[i] & mask) >> s for i in range(s,s+width)]
        xx, yy = [direct_x[i << s] for i in range(1 << width)], [direct_y[i << s] for i in range(1 << width)]
        for v in range(1 << n):
            ii = (v & mask) >> s
            separated_x[v] ^= xx[ii]
            separated_y[v] ^= yy[ii]
        get, tab = lift_trace(1<<width,a,mod,3)
        for zz in (xx, yy):
            p = get(zz)
            assert p is not None and tab(p) == zz
        # Reconstruct the field bilinear entries by exhausting the small field.
        trM = [[next(t for t in range(1<<a)
                     if all(trace(mul(1<<k,t,mod),mod) == dot(1<<(a*i+k),bx[a*j])
                            for k in range(a))) for j in range(3)] for i in range(3)]
        for i, j in product(range(width), repeat=2):
            v = mul(mul(1<<(i%a),1<<(j%a),mod),trM[i//a][j//a],mod)
            assert trace(v,mod) == dot(1<<i,bx[j])
        prod *= overlap(xx, yy, bx)
    if direct_x != list(separated_x) or direct_y != list(separated_y):
        return "cross"
    assert prod == overlap(f,g,M)
    return "pass"


def data_for(ds, rng):
    moduli = {1:3, 2:7, 3:11, 4:19}
    n = 3*sum(ds)
    U,V = eye(n),eye(n)
    for A in (U,V):
        for _ in range(7*n):
            i,j = rng.sample(range(n),2)
            A[i] ^= A[j]
    B = []
    offset = 0
    for a in ds:
        q = moduli[a]
        for i in range(3):
            for j in range(a):
                B.append(sum(trace(mul(1<<j,1<<k,q),q)<<(offset+a*i+k) for k in range(a)))
        offset += 3*a
    M = compose(transpose(inverse(U),n),compose(B,inverse(V)))
    def ph(x, variant):
        z = variant in (1,3)
        for a in ds:
            mod = moduli[a]
            q = (1<<a)-1
            v, w, t = (x >> (i*a) & q for i in range(3))
            x >>= 3*a
            r = mul(mul(v,w,mod),t,mod)
            r ^= mul(mul(w,w,mod),t,mod) if variant == 1 else (v^t)
            z ^= trace(r,mod)
        return int(z)
    f,g = ([ph(lin(A,x),i) for x in range(1<<n)] for i,A in enumerate((inverse(U),inverse(V))))
    return f,g,M,U,V


def main():
    rng = Random(892758)
    cases = 0
    for ds in ([1],[2],[3],[1,1],[1,2],[2,3],[4]):
        f,g,M,U,V = data_for(ds,rng)
        assert run_recovery(f,g,M,ds) == "pass"
        cases += 1
    f,g,M,U,V = data_for([2,1],rng)
    W = inverse(U)
    ff = [b ^ int(lin(W,i)&65 == 65) for i,b in enumerate(f)]
    assert run_recovery(ff,g,M,[2,1]) == "cross"
    alternative = transpose(inverse(U),len(M))
    assert run_recovery(f,g,alternative,[2,1]) == "mismatch"
    # Dual-number determinant: the trace functional picks the epsilon
    # coefficient. Multiplication by epsilon is a nonzero square-zero center.
    def dual(x,y):
        return ((x&1)*(y&1)) | ((((x&1)*(y>>1)) ^ ((x>>1)*(y&1)))<<1)
    f = [dual(dual(i&3,i>>2&3),i>>4)>>1 for i in range(64)]
    C = centroid(tensor(anf(f,6),6),6)
    nil = pack([2,0,8,0,32,0])
    assert coord(span(C),nil) is not None and times(nil,nil,6) == 0
    assert primitive_ids(C,6) is None
    # Distinguish rejection by bounded field degree from successful cubics.
    # F16 residual quadratic Tr(x^5) is not the trace of a degree-3 univariate.
    get, _ = lift_trace(16,4,19,3)
    residual_get, _ = lift_trace(16,4,19,3)
    assert get([trace(tuple_mul([3],[x],19),19) for x in range(16)]) is not None
    # Absolute trace of x^5 itself is zero in degree four, since x^5 is in F4.
    assert residual_get([trace(mul(2,tuple_mul([5],[x],19),19),19) for x in range(16)]) is None
    print("PASS recovered paired-field overlaps=%d negative cases=4" % cases)


if __name__ == "__main__":
    main()
