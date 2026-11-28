"""Exact elementary identities for deterministic Clifford transcript estimation."""
from collections import defaultdict
from fractions import Fraction as F
from random import Random

if not __debug__:
    raise RuntimeError("run without python -O")

Z = (0, 0)
O = (1, 0)
PHASE = (O, (0, 1), (-1, 0), (0, -1))
ID = (0, 0, 0)

def plus(a, b):
    return a[0] + b[0], a[1] + b[1]

def times(a, b):
    return a[0]*b[0] - a[1]*b[1], a[0]*b[1] + a[1]*b[0]

def gsum(xs):
    v = Z
    for x in xs:
        v = plus(v, x)
    return v

def prod(a, b):
    x, z, i = a
    y, w, j = b
    return x ^ y, z ^ w, (i+j+2*((z&y).bit_count())) % 4

def sym(a, b):
    return (((a[0]&b[1]) ^ (a[1]&b[0])).bit_count()) & 1

def dagger_conj(P, gate):
    x, z, a = P
    name, k, j = gate
    xb, zb = (x>>k)&1, (z>>k)&1
    if name == 'H':
        x ^= (xb^zb)<<k
        z ^= (xb^zb)<<k
        a += 2*xb*zb
    elif name == 'S':
        z ^= xb<<k
        a -= xb
    elif name == 'X':
        a += 2*zb
    else:
        assert name == 'CX'
        x ^= xb<<j
        z ^= ((z>>j)&1)<<k
    return x, z, a % 4

def hsign(p):
    x, z, a = p
    s = (a - (x&z).bit_count()) % 4
    assert s % 2 == 0
    return s//2

def dense_pauli(p, n):
    x, z, a = p
    d = 1<<n
    return tuple(tuple(PHASE[(a+2*(z&j).bit_count()) % 4] if i == j^x else Z
                       for j in range(d)) for i in range(d))

def dense_gate(g, n):
    name, k, j = g
    d = 1<<n
    out = [[Z for _ in range(d)] for _ in range(d)]
    for t in range(d):
        b = (t>>k)&1
        if name == 'H':
            for s in (0, 1):
                out[(t & ~(1<<k)) | (s<<k)][t] = ((-1)**(s*b), 0)
        elif name == 'S':
            out[t][t] = PHASE[b]
        elif name == 'X':
            out[t^(1<<k)][t] = O
        else:
            assert name == 'CX'
            out[t^(b<<j)][t] = O
    return tuple(tuple(row) for row in out)

def adj(M):
    return tuple(tuple((M[j][i][0],-M[j][i][1]) for j in range(len(M))) for i in range(len(M)))

def mm(A, B):
    d = len(A)
    return tuple(tuple(gsum(times(A[i][k], B[k][j]) for k in range(d)) for j in range(d))
                 for i in range(d))

def lincomb(weight_mats):
    d = len(weight_mats[0][1])
    return tuple(tuple(gsum((a*M[i][j][0], a*M[i][j][1]) for a,M in weight_mats)
                       for j in range(d)) for i in range(d))

def dense_effect(ops, n):
    ident = dense_pauli(ID,n)
    E, denom = ident, 1
    for what, op in reversed(ops):
        if what == 'U':
            U = dense_gate(op,n)
            E = mm(mm(adj(U), E), U)
            if op[0] == 'H':
                denom *= 2
        elif what == 'M':
            Q2 = lincomb([(1,ident),(1,dense_pauli(op,n))])
            E = mm(mm(Q2,E), Q2)
            denom *= 4
        else:
            assert what == 'N' and sum(w for w,_ in op) == 4
            wmat = []
            for w, p in op:
                P = dense_pauli(p,n)
                wmat.append((w,mm(mm(adj(P),E),P)))
            E = lincomb(wmat)
            denom *= 4
    return E, denom

def expansions(ops, n):
    n_measure = sum(what == 'M' for what,_ in ops)
    n_noise = sum(what == 'N' for what,_ in ops)
    # Independent list of chronologically ordered transported measurement factors.
    G = []
    for t, (what, op) in enumerate(ops):
        if what == 'M':
            p = op
            for kind, C in reversed(ops[:t]):
                if kind == 'U':
                    p = dagger_conj(p, C)
            G.append(p)
    actual = {}
    for u in range(1<<n_measure):
        p, w, t = ID, 1, n_measure
        for what, v in reversed(ops):
            if what == 'U':
                p = dagger_conj(p,v)
            elif what == 'N':
                w *= sum(a*((-1)**sym(p,b)) for a,b in v)
            else:
                t -= 1
                if sym(p,v):
                    break
                if (u>>t)&1:
                    p = prod(v,p)
        else:
            ss = [G[i] for i in range(n_measure) if (u>>i)&1]
            x,z = 0,0
            for g in ss:
                x ^= g[0]
                z ^= g[1]
            phase = (sum(g[2] for g in ss)
                     +2*sum((ss[i][1]&ss[j][0]).bit_count()
                           for i in range(len(ss)) for j in range(i+1,len(ss)))) % 4
            assert (x,z,phase) == p
            hsign(p)
            actual[u] = (p,w)
    B, span = [], [0]
    for u in sorted(actual):
        if u not in span:
            B.append(u)
            span += [u ^ v for v in span]
    assert set(span) == set(actual)  # surviving selectors are a linear subspace
    degree = algebraic_degree([hsign(actual[u][0]) for u in span])
    assert degree <= 3
    mats = [(w,dense_pauli(p,n)) for p,w in actual.values()]
    return lincomb(mats), (1<<n_measure)*4**n_noise, degree, len(span)

def algebraic_degree(vals):
    m = (len(vals)-1).bit_length()
    assert len(vals) == 1<<m
    y = vals[:]
    for i in range(m):
        for v in range(1<<m):
            if (v>>i)&1:
                y[v] ^= y[v^(1<<i)]
    return max((v.bit_count() for v,a in enumerate(y) if a), default=0)

def test_branches():
    rng = Random(29875543)

    cubic = [('M',(0b011,0,0)),('M',(0b101,0,0)),('M',(0,0b111,0))]
    assert expansions(cubic,3)[2:] == (3,8)

    def rp(n):
        x,z=rng.randrange(1<<n),rng.randrange(1<<n)
        return x,z,((x&z).bit_count()+2*rng.randrange(2)) % 4
    assert dense_pauli((1,1,1),1) == ((Z,(0,-1)),((0,1),Z))

    strict, with_noise = 0, 0
    for trial in range(180):
        n = 1 + trial % 3
        if trial % 9 == 0:
            # A specific noiseless/noncommuting/time-ordered sanity case.
            ops=[('M',(1,0,0)),('M',(0,1,0)),('M',(1,1,1))]
        else:
            ops=[]
            for _ in range(9+trial%5):
                k=rng.randrange(n)
                t=rng.randrange(5)
                if t<2:
                    name=rng.choice(('H','S','X','CX') if n>1 else ('H','S','X'))
                    j=(k+rng.randrange(1,n)) % n if n>1 else k
                    ops.append(('U',(name,k,j)))
                elif t<4:
                    ops.append(('M',rp(n)))
                else:
                    ops.append(('N',[(1,ID),(2,rp(n)),(1,rp(n))]))
        A,a,d,k = expansions(ops,n)
        B,b = dense_effect(ops,n)
        assert lincomb([(b,A)]) == lincomb([(a,B)])
        if k < 1<<sum(what == 'M' for what,_ in ops):
            strict += 1
        if any(what == 'N' for what,_ in ops):
            with_noise += 1
    assert strict >= 100 and with_noise >= 100
    print("exact branch effects: 180; strict selector subspaces:", strict, "; noisy:", with_noise)

def test_prefixes():
    rng=Random(330936)
    for trial in range(128):
        dep = 8
        n = 1<<dep
        k = 2+trial%13
        delta = F(1,32)
        heavy = rng.sample(range(n),k)
        mass = {x: delta/(2*n) for x in range(n)}
        w = [rng.randrange(1,100) for _ in range(k)]
        for x,y in zip(heavy,w):
            mass[x] += (1-delta/2)*F(y,sum(w))
        truth = defaultdict(F)
        for x,p in mass.items():
            for t in range(dep+1):
                truth[t,x>>(dep-t)] += p
        tau = delta/F(2*k)
        eta = delta*tau/8
        states={0:F(1)}
        for t in range(1,dep+1):
            next_states={}
            for prefix in states:
                for x in (2*prefix,2*prefix+1):
                    e = rng.choice((-1,1))*eta
                    z = truth[t,x]+e
                    if z >= tau:
                        next_states[x]=z
            states=next_states
            assert len(states)*tau <= 2
        assert all(x in states for x,w in mass.items() if w >= 2*tau)
        assert sum(mass[x] for x in states) >= 1-2*delta
        predicate = set(rng.sample(range(n),n//2))
        p = sum(w for x,w in mass.items() if x in predicate)
        out = sum(w for x,w in states.items() if x in predicate)
        assert abs(out-p) <= 9*delta/4
    print("exact arithmetic tests of inexact prefix enumeration: 128")

test_branches()
test_prefixes()
print("PASS; genuine cubic sign witness; exact Gaussian integers; no PRG empirical claim")
