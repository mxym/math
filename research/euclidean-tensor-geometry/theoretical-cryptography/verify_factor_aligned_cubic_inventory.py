#!/usr/bin/env python3
"""Exact deterministic checks for linearly aligned cubic phase records."""
from collections import defaultdict
from itertools import combinations
from random import Random

if not __debug__:
    raise RuntimeError("Run without -O.")

def par(x):
    return x.bit_count() & 1

def bits(x):
    while x:
        b = x & -x
        yield b
        x -= b

def pairs(a):
    return ((x, y) for x, y in combinations(bits(a), 2))

def symp(a, b):
    return par((a[0] & b[1]) ^ (a[1] & b[0]))

def solve(n, equations):
    es = {}
    for x, c in equations:
        while x:
            p = x.bit_length() - 1
            if p not in es:
                es[p] = x, c
                break
            y, d = es[p]
            x, c = x ^ y, c ^ d
        else:
            if c:
                return None
    def fill(x, homogeneous):
        for p, (r, c) in sorted(es.items()):
            if par(r & x) ^ (0 if homogeneous else c):
                x ^= 1 << p
        return x
    return fill(0, False), [fill(1 << j, True) for j in range(n) if j not in es]

def span(vs):
    s = [0]
    for v in vs:
        s += [x ^ v for x in s]
    return s

def linear_stream(vs):
    p = 0
    yield p
    for j in range(1,1<<len(vs)):
        p ^= vs[(j & -j).bit_length()-1]
        yield p

def fval(terms, u):
    return sum(t & u == t for t in terms) & 1

def polar(n, triples, a):
    out = [0] * n
    for t in triples:
        for p in bits(t & a):
            q, r = bits(t ^ p)
            out[q.bit_length()-1] ^= r
            out[r.bit_length()-1] ^= q
    return out

def apply(rows, a):
    return sum(par(a & row) << i for i, row in enumerate(rows))

def walsh(seq):
    seq = list(seq)
    j = 1
    while j < len(seq):
        for x in range(0, len(seq), 2*j):
            for y in range(x, x+j):
                p, q = seq[y], seq[y+j]
                seq[y], seq[y+j] = p+q, p-q
        j *= 2
    return seq

def graph_phase(m, es):
    return [((1 << m+i) | (1 << u) | (1 << v)) for i, (u, v) in enumerate(es)]

def bip(m, es):
    return any(all(par((1 << u | 1 << v) & c) for u, v in es) for c in range(1 << m))

def alternating_row(a, v, entries):
    return sum((par(a & x) & par(v & y) ^ par(a & y) & par(v & x)) << l
               for l, (x, y) in enumerate(entries))

def alignment_exists(n, terms):
    f = [fval(terms, u) for u in range(1 << n)]
    ts = [t for t in terms if t.bit_count() == 3]
    entries = list(pairs((1 << n)-1))
    def eqs():
        for a in range(1 << n):
            _, rad = solve(n, ((r, 0) for r in polar(n, ts, a)))
            for v in rad:
                yield alternating_row(a, v, entries), f[a^v] ^ f[a] ^ f[v] ^ f[0]
    return solve(len(entries), eqs()) is not None

def qform(dim, f):
    c = f(0)
    l = sum((f(x)^c)*x for x in bits((1 << dim)-1))
    quad = [x | y for x, y in pairs((1 << dim)-1)
            if f(x|y) ^ c ^ par(l & (x|y))]
    return c, l, quad

def gauss(dim, f):
    variables = (1 << dim)-1
    c, lin, quad = qform(dim, f)
    power = 0
    while quad:
        x, y = bits(quad[0])
        variables ^= x | y
        xx, yy, rest = 0, 0, []
        for t in quad[1:]:
            if t & x:
                xx ^= t ^ x
            elif t & y:
                yy ^= t ^ y
            else:
                rest.append(t)
        a, b = bool(lin & x), bool(lin & y)
        q_set = set(rest)
        c ^= a & b
        lin = lin & variables ^ (yy if a else 0) ^ (xx if b else 0)
        for u in bits(xx):
            for v in bits(yy):
                if u == v:
                    lin ^= u
                else:
                    q_set.symmetric_difference_update([u | v])
        quad = sorted(q_set)
        power += 1
    return 0 if lin else (1-2*c) * (1 << (power+variables.bit_count()))

def mul(p, q):
    a, b, s = p
    c, d, t = q
    return a ^ c, b ^ d, (s+t+2*par(b & c)) % 4

def physical(n, f, g, obs):
    phases = tuple(1j**j for j in range(4))
    def on(vector, p):
        a, b, s = p
        return [phases[s+2*par(b & i) & 3]*vector[i] for i in (j^a for j in range(1 << n))]
    w = [1-2*t for t in f]
    for p in g:
        w = [x+y for x, y in zip(w, on(w, p))]
    norm = sum(x.conjugate()*x for x in w)
    m = sum(x.conjugate()*y for x, y in zip(w, on(w, obs)))
    return norm, m

def axis(n, g, base, hs, a, fixed):
    b = apply(base, a)
    return solve(n, tuple((h, c) for h, c in fixed) +
                 tuple((apply(hs[a], x), par((a&z)^(b&x))) for x,z,_ in g))

def volume(solution):
    return 0 if solution is None else 1 << len(solution[1])

def inventory(n, g, base, hs):
    found = set()
    profiles = 1 << n
    cover = 1 << (n-len(g))
    use = 0
    for run in range(profiles+1):
        root = profiles*cover - sum(volume(axis(n,g,base,hs,a,())) for a in found)
        assert root >= 0
        if not root:
            return found, use
        pref = ()
        xi = 0
        for i in range(n):
            mask = 1 << i
            left, right = pref+((mask,0),), pref+((mask,1),)
            if (1 << (n-i-1))*cover > sum(volume(axis(n,g,base,hs,a,left)) for a in found):
                pref = left
            else:
                pref = right
                xi |= mask
        slopes = [r ^ b for r,b in zip(hs[xi],base)]
        a0, space = solve(n, ((z ^ apply(slopes,x),0) for x,z,_ in g))
        assert a0 == 0 and len(space) == n-len(g)
        missing = next(a for a in linear_stream(space) if a not in found)
        found.add(missing)
        use += n
    raise AssertionError("too many keys")

def trial(n, terms, rng):
    f = [fval(terms,u) for u in range(1 << n)]
    hs = [polar(n, [t for t in terms if t.bit_count() == 3], a) for a in range(1 << n)]
    base = [0]*n
    for t in terms:
        if t.bit_count() == 2:
            u,v = bits(t)
            base[u.bit_length()-1] ^= v
            base[v.bit_length()-1] ^= u
    ws = []
    for a in range(1 << n):
        w = walsh(1-2*(f[u] ^ f[u^a]) for u in range(1 << n))
        assert {b for b,v in enumerate(w) if v} == {apply(base,a)^apply(hs[a],u) for u in range(1 << n)}
        ws.append(w)
    m = 1 << n
    g = []
    group = [(0,0,0)]
    if rng.randrange(3) == 0:
        gs = [(0,1<<j) for j in range(n)]
        rng.shuffle(gs)
    else:
        gs = [(a,b) for a in range(m) for b in range(m) if not ws[a][b]]
        rng.shuffle(gs)
    target = rng.randrange(n+1)
    for a,b in gs:
        if len(g) == target:
            break
        if any(symp((a,b),q) for q in g) or any(q[:2] == (a,b) for q in group):
            continue
        p = a,b,(a&b).bit_count()+2*rng.randrange(2) & 3
        new = [mul(q,p) for q in group]
        if any(ws[x][y] for x,y,_ in new):
            continue
        group += new
        g.append(p)
    expected = {a for a in range(m) for b in range(m) if ws[a][b] and not any(symp((a,b),q) for q in g)}
    got, queries = inventory(n,g,base,hs)
    assert got == expected and queries == n*len(got)
    normal = [(a,b) for a in range(m) for b in range(m) if not any(symp((a,b),q) for q in g)]
    blocks = 0
    phases = tuple(1j**j for j in range(4))
    for a,b in rng.choices(normal,k=4):
        o = a,b,(a&b).bit_count()+2*rng.randrange(2)&3
        by = defaultdict(list)
        for p in group:
            aa,bb,z = mul(o,p)
            by[aa].append((bb,z))
        total = 0
        for aa, terms in by.items():
            bb, zz = terms[0]
            h = len(terms).bit_length()-1
            assert len(terms)==1<<h
            s = solve(n, ((bb^v, (z-zz)%4//2) for v,z in terms))
            assert s is not None
            u0, ds = s
            vs = span(ds)
            def restricted(x):
                u = u0
                for i, d in enumerate(ds):
                    if x>>i & 1:
                        u ^= d
                return f[u] ^ f[u^aa] ^ par(u&bb)
            val = gauss(len(ds),restricted)
            assert val == sum(1-2*(f[u]^f[u^aa]^par(u&bb)) for t in vs for u in (u0^t,))
            value = phases[zz]*(1<<h)*val
            assert value == sum(phases[z]*ws[aa][v] for v,z in terms)
            if aa in got:
                total += value
            blocks += 1
        norm, direct = physical(n,f,g,o)
        assert norm==m*(1<<len(g))
        assert len(group)*total==direct
    return len(got), blocks, bool(any(a for a,b,z in g))

def main():
    all_graphs = 0
    graph_cases = []
    for m in range(1,5):
        edge_list = list(combinations(range(m),2))
        for code in range(1<<len(edge_list)):
            es = [e for i,e in enumerate(edge_list) if code>>i & 1]
            n = m+len(es)
            terms = graph_phase(m,es)
            b = bip(m,es)
            assert alignment_exists(n,terms) == b
            all_graphs += 1
            if b and n <= 8:
                graph_cases.append((n,terms))
    rng = Random(328)
    all_keys = all_blocks = non_diagonal = 0
    for n, terms in graph_cases:
        for attempt in range(4):
            extra = rng.sample(range(1<<n),min(2,1<<n))
            terms2 = terms + [t for t in extra if t.bit_count()<=2]
            k,d,c = trial(n,terms2,rng)
            all_keys += k
            all_blocks += d
            non_diagonal += c
    r = 10
    edges = [(u,r+v) for u in range(r) for v in range(r)]
    ts = graph_phase(2*r, edges)
    assert solve(2*r+r*r, ((a,0) for i in range(2*r+r*r)
                            for a in polar(2*r+r*r,ts,1<<i)))[1] == []
    for i in range(1,1<<r):
        mat = polar(2*r+r*r,ts,i<<(2*r))
        assert (2*r+r*r)-len(solve(2*r+r*r, ((a,0) for a in mat))[1])==2
    print("PASS",all_graphs,"graphs,",len(graph_cases)*4,"physical records,",non_diagonal,
          "non-diagonal,",all_keys,"occupied shifts,",all_blocks,"signed Gauss fibres;",
          2*r+r*r,"variables,", (1<<r)-1,"rank-two shifts")

if __name__ == "__main__":
    main()
