#!/usr/bin/env python3
"""Exact finite regression for FactorStabilizerAnchor.md (standard library only)."""
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations, product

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

    def __lt__(self, x):
        return (self-x).sign() < 0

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



def qabs2(a):
    return a[0]*a[0]+a[1]*a[1]


def inn(a,b):
    ans = CZ
    for x in a.keys() & b.keys():
        ans = cp(ans, cm(cj(a[x]),b[x]))
    return ans


def clean(a):
    return {x:z for x,z in a.items() if z!=CZ}


def mass(a):
    return sum((qabs2(z) for z in a.values()),O)


def accum(out,x,z):
    out[x] = cp(out.get(x,CZ),z)


def lin(A,mask):
    x = 0
    for i,a in enumerate(A):
        if (mask>>i)&1:
            x ^= a
    return x


def linspace(B):
    return [lin(B,mask) for mask in range(1<<len(B))]


def extend(B,seq):
    B = list(B)
    have = set(linspace(B))
    for x in seq:
        if x not in have:
            B.append(x)
            have |= {x^y for y in have}
    return B


def phases(r):
    pairs = [(i,j) for i in range(r) for j in range(i)]
    for a in product(range(4),repeat=r):
        for b in product(range(2),repeat=len(pairs)):
            yield [sum(a[i]*((x>>i)&1) for i in range(r))
                   +2*sum(k*((x>>i)&1)*((x>>j)&1)
                          for (i,j),k in zip(pairs,b))
                   for x in range(1<<r)]


def affine(o,B,q):
    norm = qpower(RS,len(B))
    return {o^lin(B,x):cscale(PH[q[x]%4],norm) for x in range(1<<len(B))}


def find_anchor(v,rmax,floor):
    support = sorted(v)
    best = (O,None)
    for k in range(1,min(len(support),rmax+1)+1):
        for subset in combinations(support,k):
            o = subset[0]
            B = extend([], (o^x for x in subset[1:]))
            if len(B)!=k-1:
                continue
            # Restrict the search to the spans actually meeting v's support.
            for q in phases(len(B)):
                cand = affine(o,B,q)
                score = qabs2(inn(cand,v))
                if (score-best[0]).sign()>0:
                    best = score,(o,B,q)
    assert (Q.of(floor)*floor) <= best[0]
    return best[1]


def sub(a,b):
    out = a.copy()
    for x,z in b.items():
        accum(out,x,cscale(z,-1))
    return clean(out)


def pauli(v, n, x, z):
    ph0 = (x&z).bit_count()
    return {u^x:cm(a,PH[(ph0+2*parity(z&u))%4]) for u,a in v.items()}


def dmass(v,n):
    ret = O
    for x,z in product(range(1<<n),repeat=2):
        a,b = inn(v,pauli(v,n,x,z))
        assert not b
        ret += abs(a)
    return ret*F(1,1<<n)


def apply_basis(C,v):
    ans = {}
    for z,a in v.items():
        for x,b in C[z].items():
            accum(ans,x,cm(a,b))
    return clean(ans)


def coord(C,v):
    return clean({j:inn(c,v) for j,c in enumerate(C)})


def new_basis(old,o,B,q,n):
    r = len(B)
    A = extend(B,(1<<i for i in range(n)))
    assert len(A)==n
    C = []
    for z in range(1<<n):
        off = o^lin(A,z&~((1<<r)-1))
        ph = [t+2*parity(z&u) for u,t in enumerate(q)]
        C.append(apply_basis(old,affine(off,B,ph)))
    for j,k in product(range(1<<n),repeat=2):
        assert inn(C[j],C[k]) == (CO if j==k else CZ)
    return C


def native(v,gate):
    name,a,*b = gate
    out = {}
    for x,z in v.items():
        if name=="H":
            accum(out, x & ~(1 << a), cscale(z,RS))
            accum(out, x | (1 << a), cscale(z,-RS if (x>>a)&1 else RS))
        elif name=="T":
            accum(out,x,cm(z,ZETA) if (x>>a)&1 else z)
        elif name=="S":
            accum(out,x,cm(z,CI) if (x>>a)&1 else z)
        elif name=="CX":
            accum(out,x^(((x>>a)&1)<<b[0]),z)
        else:
            raise AssertionError(name)
    return clean(out)


def parts_l1(v):
    return sum((abs(a)+abs(b) for a,b in v.values()),O)


def pruned_shrink(dest,v,n,lam,B):
    # Each query below enumerates a small explicit block, independently of
    # the sparse walk. The proof replaces this toy test oracle by exact
    # pairwise Clifford/affine contraction and does not enumerate the block.
    def prefix_mass(k,i):
        shift = n-i
        return sum((qabs2(inn(dest[x],v)) for x in
                    range(k<<shift,(k+1)<<shift)),O)
    res = {}
    open_set = {0}
    visited = []
    for i in range(n+1):
        open_set = {k for k in open_set
                    if not (prefix_mass(k,i) <= lam*lam)}
        visited.append(len(open_set))
        if i==n:
            break
        open_set = {2*k+b for k in open_set for b in (0,1)}
    assert all(Q(F(z)*lam*lam)<=mass(v) for z in visited)
    def soft(x,t):
        return O if abs(x)<=t else (abs(x)-t)*x.sign()
    for k in open_set:
        res[k] = tuple(soft(a,lam) for a in inn(dest[k],v))
    direct = {k:tuple(soft(a,lam) for a in inn(c,v)) for k,c in enumerate(dest)}
    assert clean(res)==clean(direct)
    if not parts_l1(res)<=B:
        seq = sorted((abs(x) for z in res.values() for x in z),
                     reverse=True)
        pref = O
        for j,x in enumerate(seq,1):
            pref += x
            t=(pref-B)*F(1,j)
            if j==len(seq) or seq[j]<=t:
                res={k:tuple(soft(a,t) for a in z) for k,z in res.items()}
                assert parts_l1(res)==B
                break
    return clean(res)


def test_affine_restriction():
    B = [1,2,4]
    phases8 = [3*((x>>1)&1)+2*parity(x&1)*parity(x&4) for x in range(8)]
    full = affine(0,B,phases8)
    support = (1,4,7)
    v = {x: full[x] for x in support}
    B1 = extend([],(support[0]^x for x in support[1:]))
    q1 = [phases8[support[0]^lin(B1,w)] for w in range(1<<len(B1))]
    small = affine(support[0], B1, q1)
    assert qabs2(inn(small,v)) == 2*qabs2(inn(full,v))
    got = find_anchor(v,2,F(1,4))
    assert not (qabs2(inn(affine(*got),v)) <= qabs2(inn(full,v)))
    print("affine-span normalization and exact mod-4 phase candidate search")


def test_native_tracking():
    n = 3
    actual = {0:CO}
    vals = actual.copy()
    C = [{x:CO} for x in range(1<<n)]
    word = [("H",0),("T",0),("CX",0,1),("T",1),("H",2),
            ("CX",2,1),("T",2),("S",1),("H",2),("T",2)]
    lam, B = F(1,4096), Q(F(6))
    err = O
    changed = False
    perturbed = False
    for g in word:
        v = native(apply_basis(C,vals),g)
        actual = native(actual,g)
        assert mass(actual)==U
        basis_data = find_anchor(coord(C,v),n,F(1,8))
        Cnew = new_basis(C,*basis_data,n)
        overlap = qabs2(inn(Cnew[0],actual))
        assert not (overlap <= F(1,64))
        # For both complex and split l1, check (1) without square roots:
        # the simple bound split <= B used by the tracker is independent.
        anchored = coord(Cnew,actual)
        D = dmass(actual,n)
        lhs = coord(Cnew,{x:cm(a,inn(actual,Cnew[0])) for x,a in actual.items()})
        # direct componentwise triangle proof, even for complex phase.
        by_pauli = {}
        anchor_state = Cnew[0]
        for x,z in product(range(1<<n),repeat=2):
            c,b = inn(actual,pauli(actual,n,x,z))
            assert not b
            if c:
                pv = coord(Cnew,pauli(anchor_state,n,x,z))
                assert len(pv)==1
                k,u = next(iter(pv.items()))
                accum(by_pauli,k,cscale(u,c*F(1,1<<n)))
        assert clean(by_pauli)==lhs
        assert parts_l1(anchored) <= B and D<=3
        vals = pruned_shrink(Cnew,v,n,lam,B)
        estima = apply_basis(Cnew,vals)
        err_new = mass(sub(estima,actual))
        assert err_new<=err+2*lam*B
        assert mass(sub(estima,v)) <= 2*lam*B
        changed |= Cnew != C
        perturbed |= bool(err_new)
        C,err = Cnew,err_new
    assert changed and perturbed and err<=2*len(word)*lam*B
    # Actual output bias and short approximate readout, no norm rescaling.
    a,b = inn(actual,pauli(actual,n,0,1))
    c,d = inn(estima,pauli(estima,n,0,1))
    assert not (b or d)
    slack = Q(F(1,6))
    assert abs(a-c) <= slack
    print("native signed anchor updates, prefix pruning, and squared-error recursion")


def test_actual_discard_and_clipping():
    C = [{x:CO} for x in range(8)]
    v = {0:(Q(F(1,2)),O), 2:(Q(F(1,4)),Q(F(1,4))),
         5:(Q(F(1,256)),O)}
    got = pruned_shrink(C,v,3,F(1,16),Q(F(1,2)))
    assert got == {0:(Q(F(1,3)),O),2:(Q(F(1,12)),Q(F(1,12)))}
    print("small tail dropped before the exact real/imag mass projection")


if __name__=="__main__":
    test_affine_restriction()
    test_actual_discard_and_clipping()
    test_native_tracking()
