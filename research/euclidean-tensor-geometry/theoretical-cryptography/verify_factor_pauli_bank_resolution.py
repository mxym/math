#!/usr/bin/env python3
"""Exact small checks for FactorPauliBankResolution.md; standard library only."""
from dataclasses import dataclass
from fractions import Fraction as F
from random import Random


@dataclass(frozen=True)
class Q:
    """Real a+b sqrt(2), exact order and Galois conjugation."""
    a: F = F(0)
    b: F = F(0)

    @staticmethod
    def of(x):
        return x if isinstance(x, Q) else Q(F(x))

    def __add__(self, x):
        x = Q.of(x)
        return Q(self.a+x.a, self.b+x.b)

    __radd__ = __add__

    def __neg__(self):
        return Q(-self.a, -self.b)

    def __sub__(self, x):
        return self + -Q.of(x)

    def __mul__(self, x):
        x = Q.of(x)
        return Q(self.a*x.a+2*self.b*x.b, self.a*x.b+self.b*x.a)

    __rmul__ = __mul__

    def __bool__(self):
        return bool(self.a or self.b)

    def sign(self):
        sa, sb = (self.a > 0)-(self.a < 0), (self.b > 0)-(self.b < 0)
        if not sa:
            return sb
        if not sb or sa == sb:
            return sa
        return sa if self.a*self.a > 2*self.b*self.b else sb

    def __abs__(self):
        return self if self.sign() >= 0 else -self

    def __le__(self, x):
        return (self-x).sign() <= 0

    def galois(self):
        return Q(self.a, -self.b)


O, U = Q(), Q(F(1))
RS, S = Q(F(0), F(1, 2)), Q(F(0), F(1))
PH = ((U,O), (O,U), (-U,O), (O,-U))
CZ, CO, CI = (O,O), PH[0], PH[1]
ZETA = (RS,RS)


def cp(a, b):
    return a[0]+b[0], a[1]+b[1]


def cm(a, b):
    return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]


def cj(a):
    return a[0], -a[1]


def cscale(a, r):
    return a[0]*r, a[1]*r


def cpower(a, n):
    val = CO
    for _ in range(n):
        val = cm(val, a)
    return val


def qpower(a, n):
    val = U
    for _ in range(n):
        val *= a
    return val


def parity(w):
    return w.bit_count() & 1


def span(basis):
    out = [0]
    for u in basis:
        assert u not in out
        out += [u ^ v for v in out]
    return out


def extend(basis, directions):
    full = list(basis)
    v = set(span(full))
    for w in directions:
        if w not in v:
            full.append(w)
            v |= {w ^ z for z in v}
    return full[len(basis):]


def prod(a, b, n):
    mask = (1 << n)-1
    x, z = a & mask, a >> n
    y, w = b & mask, b >> n
    phase = ((x&z).bit_count()+(y&w).bit_count()
             + 2*parity(z&y)-((x^y)&(z^w)).bit_count()) % 4
    return a ^ b, phase


def antic(a, b, n):
    return parity((a & (b >> n)) ^ (b & (a >> n)))


def native(v, gate, n):
    p, s = gate
    w = {}
    for q, a in v.items():
        if not antic(p, q, n):
            w[q] = w.get(q,O)+a
        else:
            r, ph = prod(q, p, n)
            assert ph % 2 == 1
            w[q] = w.get(q,O)+a*RS
            w[r] = w.get(r,O)+a*RS*s*(1 if ph == 3 else -1)
    return {k:a for k,a in w.items() if a}


def lift_generators(basis, n):
    out = [(0,0)]
    for u in basis:
        for v, k in tuple(out):
            w, ph = prod(v, u, n)
            assert ph % 2 == 0
            out.append((w,(k+ph)%4))
    return out


def clifford_expansion(terms, r):
    """Accurate affine-radical formula; brute radical for the small test."""
    def q(x):
        return -sum(s*parity(u&x) for u,s in terms) % 4

    rad = [x for x in range(1 << r)
           if all(sum(parity(u & x)*((u >> k)&1) for u,_ in terms)%2 == 0
                  for k in range(r))]
    rb = extend([], rad)
    assert set(rad) == set(span(rb))
    d = r-len(rb)
    comp = span(extend(rb, (1 << k for k in range(r))))
    assert len(comp)==1<<d
    common = cpower(ZETA, sum(s for _,s in terms)%8)
    out = {}
    for y in range(1 << r):
        included = all((q(z)+2*parity(y&z))%4 == 0 for z in rb)
        direct = CZ
        for x in range(1 << r):
            direct = cp(direct, PH[(q(x)+2*parity(x&y))%4])
        direct = cm(common, cscale(direct, F(1,1 << r)))
        small = CZ
        if included:
            for x in comp:
                small = cp(small, PH[(q(x)+2*parity(x&y))%4])
            small = cm(common, cscale(small, F(1,1 << d)))
            assert small[0]*small[0]+small[1]*small[1] == Q(F(1,1 << d))
            out[y] = small
        assert small == direct
    assert len(out)==1<<d
    return out, d


def compressed_bank(v, bank, basis, n, D):
    E = lift_generators(basis, n)
    idx = {p:k for k,(p,_) in enumerate(E)}
    cosets = {}
    for p,a in v.items():
        rep = min(p^z for z in idx)
        cosets.setdefault(rep,{})[p] = a
    maxd, hits, out, bounds = 0, 0, {}, []
    for rep, block in cosets.items():
        terms = [(idx[p], s if E[idx[p]][1]==0 else -s)
                 for p,s in bank if antic(rep,p,n)]
        cliff, d = clifford_expansion(terms,len(basis))
        maxd = max(maxd,d)
        upper = Q()
        local = {}
        for p,a in block.items():
            upper += abs(a)
            for i,c in cliff.items():
                lab,k = E[i]
                w, ph = prod(p,lab,n)
                t = cm(c, PH[(k+ph)%4])
                assert not t[1]
                assert abs(t[0]) == qpower(RS,d)
                hits += w in local
                local[w] = local.get(w,O)+a*t[0]
        this_L = sum(map(abs,local.values()), O)
        for a in local.values():
            assert abs(a) <= qpower(RS,d)*upper
        assert sum((a*a for a in local.values()), O) == sum((a*a for a in block.values()), O)
        assert qpower(S,d)*F(1,1 << D) <= this_L
        bounds.append(d)
        assert not (local.keys() & out.keys())
        out.update({k:a for k,a in local.items() if a})
    return out, D+maxd, hits, bounds


def check_banks():
    rng = Random(13809)
    collisions, wide = 0, 0
    n = 4
    for it in range(26):
        direct = {rng.randrange(1,1<<(2*n)):U}
        D = 0
        for j in range(4):
            B, sp = [], {0}
            for _ in range(rng.randint(1,n)):
                eligible = [x for x in range(1,1<<(2*n))
                            if x not in sp and not any(antic(x,y,n) for y in B)]
                e = rng.choice(eligible)
                B.append(e)
                sp |= {x ^ e for x in sp}
            word = [(rng.choice(sorted(sp-{0})),rng.choice([-1,1]))
                    for _ in range(rng.randint(2,12))]
            got, D, hits, ds = compressed_bank(direct, word, B, n, D)
            collisions += hits
            wide += sum(d>1 for d in ds)
            for gate in word:
                direct = native(direct,gate,n)
            assert direct == got
            assert sum((a*a for a in got.values()),O) == U
            assert sum((a.galois()*a.galois() for a in got.values()),O) == U
            for a in got.values():
                sa = a*qpower(S,D)
                assert sa.a.denominator==sa.b.denominator==1
                assert Q(F(1,1<<D)) <= abs(a)
    assert collisions > 0 and wide > 0
    print("104 exact commuting-bank checks, with affine support, interference and both embeddings")


def ma(a,b):
    return tuple(tuple(cp(cm(a[i][0],b[0][j]),cm(a[i][1],b[1][j]))
                       for j in range(2)) for i in range(2))


def md(a):
    return tuple(tuple(cj(a[j][i]) for j in range(2)) for i in range(2))


def mminus(a,b):
    return tuple(tuple(cp(a[i][j],cscale(b[i][j],-1))
                       for j in range(2)) for i in range(2))


I = ((CO,CZ),(CZ,CO))
X = ((CZ,CO),(CO,CZ))
Y = ((CZ,PH[3]),(CI,CZ))
Z = ((CO,CZ),(CZ,PH[2]))
H = ((cscale(CO,RS),cscale(CO,RS)),(cscale(CO,RS),cscale(CO,-RS)))
GM = {"h":H,"t":((CO,CZ),(CZ,ZETA)),"s":((CO,CZ),(CZ,CI)),"x":X}
GM.update({k.upper():md(v) for k,v in tuple(GM.items())})


def wd(w):
    return w[::-1].swapcase()


def wm(w):
    a = I
    for k in w:
        a = ma(a,GM[k])
    return a


def adj(g,p):
    return ma(ma(g,p),md(g))


def trace(a):
    return cp(a[0][0],a[1][1])


def bloch(a):
    out = [cscale(trace(ma(p,a)),F(1,2)) for p in (X,Y,Z)]
    assert all(not b for _,b in out)
    ret = tuple(a for a,_ in out)
    assert sum((a*a for a in ret),O)==U
    return ret


def check_echo():
    n = 2
    w = "t"
    R = wm(w)
    scale = 1
    while scale < 4*(n+5):
        scale *= 2
        for d in ("s","hsh"):
            G = wm(d)
            B = adj(G,R)
            candidate = ma(ma(ma(R,B),md(R)),md(B))
            if candidate != I:
                w = w+d+w+wd(d)+wd(w)+d+wd(w)+wd(d)
                R = candidate
                break
        else:
            raise AssertionError("a noncentral rotation cannot fail both tests")
    for d in ["","h","s","hs","sh","shs","hsh"]:
        R1 = adj(wm(d),R)
        z = bloch(adj(R1,X))[2]
        if z:
            w, R = d+w+wd(d), R1
            break
    else:
        raise AssertionError("needs a cardinal off-diagonal Pauli entry")
    assert wm(w)==R
    dif = mminus(R,I)
    norm2 = ma(md(dif),dif)
    assert norm2[0][1]==norm2[1][0]==CZ
    assert norm2[0][0]==norm2[1][1] and not norm2[0][0][1]
    assert norm2[0][0][0] <= F(1,1 << (2*(n+5)))
    U1 = ma(ma(ma(R,X),md(R)),X)
    b = U1[1][0]
    u = b[0]*b[0]+b[1]*b[1]
    assert u == z*z and u.sign()>0
    assert u <= 4*norm2[0][0][0]
    ctrl0, ctrl1 = Z,Z
    for k in w+"!"+wd(w)+"!":
        ctrl0 = adj(md(GM[k]),ctrl0) if k!="!" else ctrl0
        ctrl1 = adj(md(GM[k]) if k!="!" else X,ctrl1)
        v = bloch(ctrl0)
        v1 = bloch(ctrl1)
        L = sum((abs(a) if abs(b)<=abs(a) else abs(b)
                 for a,b in zip(v,v1)),O)
        assert L*L <= 6
    assert ctrl0 == Z
    assert ctrl1 == adj(md(U1),Z)
    assert ctrl1[0][0] == (U-2*u,O)
    for p in (F(0), F(1,2), F(1)):
        assert (1-p)*ctrl0[0][0][0]+p*ctrl1[0][0][0] == U-2*u*p
    print("exact nonzero attenuation, polynomial native word, and every wrapper cut checked")


if __name__ == "__main__":
    check_banks()
    check_echo()
