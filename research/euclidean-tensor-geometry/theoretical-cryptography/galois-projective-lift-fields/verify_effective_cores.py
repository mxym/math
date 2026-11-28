"""Test bit-size coordinates and the closed affine-involution catalogue."""
from fractions import Fraction
from itertools import product
from math import gcd, lcm, prod
from random import Random


def int_root(a, k):
    lo, hi = 0, 1 << ((a.bit_length() + k - 1) // k)
    while hi - lo > 1:
        m = (hi + lo) // 2
        if m ** k <= a:
            lo = m
        else:
            hi = m
    return hi if hi ** k == a else lo


def normalize(qs):
    atoms = {a for q in qs for a in (q.numerator, q.denominator) if a > 1}
    while True:
        pair = next(((a, b, gcd(a, b)) for a in sorted(atoms) for b in sorted(atoms)
                     if a < b and gcd(a, b) > 1), None)
        if pair is None:
            break
        a, b, g = pair
        atoms -= {a, b}
        atoms |= {g, a // g, b // g} - {1}
    out = []
    for a in sorted(atoms):
        b = a
        for k in range(a.bit_length(), 1, -1):
            r = int_root(a, k)
            if r ** k == a:
                b = r
                break
        out.append(b)
    return sorted(out)


def expansion(q, bases):
    ans = []
    for b in bases:
        e = 0
        while q.numerator % b == 0:
            q /= b
            e += 1
        while q.denominator % b == 0:
            q *= b
            e -= 1
        ans.append(e)
    assert q == 1
    return ans


def egcd(a, b):
    x, y, z, w = 1, 0, 0, 1
    while b:
        q, r = divmod(a, b)
        a, b = b, r
        x, z = z, x - q * z
        y, w = w, y - q * w
    return (a, x, y) if a >= 0 else (-a, -x, -y)


def lattice(rows, d, s):
    cols = [[d * (i == j) for i in range(s)] for j in range(s)] + list(map(list, rows))
    for i in range(s):
        z = next(j for j in range(i, len(cols)) if cols[j][i])
        cols[i], cols[z] = cols[z], cols[i]
        for j in range(i + 1, len(cols)):
            a, b = cols[i][i], cols[j][i]
            if not b:
                continue
            g, x, y = egcd(a, b)
            P, Q = cols[i], cols[j]
            cols[i] = [x*p + y*q for p, q in zip(P, Q)]
            cols[j] = [(-b//g)*p + (a//g)*q for p, q in zip(P, Q)]
        if cols[i][i] < 0:
            cols[i] = [-v for v in cols[i]]
    assert not any(any(c) for c in cols[s:])
    return cols[:s]


def nullspace(rows, s):
    a = [r for r in rows if r]
    piv = []
    i = 0
    for j in range(s):
        k = next((k for k in range(i, len(a)) if (a[k] >> j) & 1), None)
        if k is None:
            continue
        a[i], a[k] = a[k], a[i]
        for k in range(len(a)):
            if k != i and (a[k] >> j) & 1:
                a[k] ^= a[i]
        piv.append(j)
        i += 1
    return [(1 << j) | sum(((a[i] >> j) & 1) << p for i, p in enumerate(piv))
            for j in range(s) if j not in piv]


def twokernel(W, d, s):
    if d % 2:
        return []
    equations = [0] * s
    for j in range(s):
        x = []
        for i in range(s):
            z = d * (i == j) - sum(W[k][i]*x[k] for k in range(i))
            q, r = divmod(z, W[i][i])
            assert r == 0
            x.append(q)
            equations[i] |= (q & 1) << j
    return nullspace(equations, s)


def subgroup(it):
    ans = [0]
    for g in it:
        ans += [x ^ g for x in ans]
    return set(ans)


def coordinate(raw):
    d = lcm(*(e for _, e in raw))
    B = normalize([a for a, _ in raw])

    def rows(bases):
        return [[(d//e)*u % d for u in expansion(a, bases)] for a, e in raw]

    n = lcm(*(d//gcd(d,*r) for r in rows(B)))
    B = normalize([Fraction(2), Fraction(n), *(a for a, _ in raw)])
    rs = rows(B)
    s = len(B)
    W = lattice(rs, d, s)
    W2 = lattice([[2*x % d for x in r] for r in rs], d, s)
    size = d**s // prod(W[i][i] for i in range(s))
    return B, n, size, twokernel(W,d,s), twokernel(W2,d,s)


def Jacobi(a, b):
    v = 1
    a %= b
    while a:
        while a % 2 == 0:
            a //= 2
            if b % 8 in (3,5):
                v = -v
        if a % 4 == b % 4 == 3:
            v = -v
        a, b = b % a, a
    return v if b == 1 else 0


def invariant_formula(raw, check_affine=False):
    B,n,size,C,C4 = coordinate(raw)
    two = n & -n
    r = len(C)
    h = size >> r

    def lin(z, mask):
        return (z & mask).bit_count() & 1

    def intersect(S, q):
        exps = expansion(Fraction(q), B)
        masks = [1<<i for i,k in enumerate(exps) if not k]
        if q % 8:
            masks.append(1 << B.index(2))
        if q % 4:
            masks.append(sum(1<<i for i,b in enumerate(B) if b % 4 == 3))
        block = [sum(lin(z,mask)<<j for j,z in enumerate(S)) for mask in masks]
        K = nullspace(block, len(S))
        return [xor_from(S,v) for v in K]

    def xor_from(S,v):
        x=0
        for i,z in enumerate(S):
            if (v >> i) & 1:
                x ^= z
        return x

    def rel(S, q):
        assert q % n == 0
        k = q // n
        assert k & (k-1) == 0
        a = k if two > 1 or k == 1 else k//2
        return a << (len(S)-len(intersect(S,q)))

    Mr, Fr = rel(C,n), rel(C4,n)
    if two == 1:
        t = 2
    elif two >= 8:
        t = two
    else:
        t = max(k for k in (2,4,8) if rel(C,lcm(n,k)) == Mr)
    half = (rel(C4,lcm(n,t)) != Fr)
    tbase = t if half else 2*t
    Tr = rel(C,lcm(n,tbase))
    tstar = tbase
    if not half and t==2 and rel(C,lcm(n,8))==Tr:
        tstar=8
    q=lcm(n,tstar)
    count = (Tr//Fr - Tr//rel(C4,q)) << len(C4)

    # Verify the field count by explicitly listing affine sign solutions only on small ranks.
    if check_affine:
        S = intersect(C,q)
        labels = {xor_from(C,j):j for j in range(1<<r)}
        accepted = 0
        for u in range(1,q+1,n):
            if gcd(u,q)!=1 or (u-1)%tstar==0 or (u*u-1)%q:
                continue
            signs = []
            for z in S:
                a = prod(b for i,b in enumerate(B) if (z>>i)&1)
                v = Jacobi(a,u)
                assert v in (-1,1)
                signs.append((labels[z], int(v<0)))
            signs += [(labels[z],0) for z in C4]
            accepted += sum(all(lin(v,z)==b for z,b in signs) for v in range(1<<r))
        assert accepted << len(C4) == count, (raw, accepted, count)
    return size, n, r, len(C4), t, int(half), h*Mr//(1+int(half)), count


def check_coordinates():
    rng = Random(0xC010)
    ps = (2,3,5)
    for _ in range(320):
        es = tuple(rng.choice((1,2,3,4,6,8)) for _ in range(3))
        d=lcm(*es)
        aa=[tuple(rng.randrange(-4,5) for _ in ps) for _ in es]
        raw=[(prod((Fraction(p)**a for p,a in zip(ps,row)), start=Fraction(1)),e)
             for row,e in zip(aa,es)]
        vs=[tuple(d//e*a%d for a in row) for e,row in zip(es,aa)]
        D={tuple(sum(k*v[j] for k,v in zip(ks,vs))%d for j in range(3))
           for ks in product(*(range(e) for e in es))}
        D2={tuple(2*a%d for a in x) for x in D}
        n0=lcm(*(d//gcd(d,*v) for v in vs))
        bs,n,s,C,C4=coordinate(raw)
        def small_expansion(b):
            # n can introduce a prime not among 2,3,5. Such a coordinate must be zero.
            out = []
            for p in ps:
                e = 0
                while b%p==0:
                    b//=p
                    e+=1
                out.append(e)
            return out
        def to_real(C):
            if d%2:
                return {(0,0,0)}
            A=[small_expansion(b) for b in bs]
            return {tuple((d//2)*(sum(((mask>>i)&1)*a[j] for i,a in enumerate(A))%2)
                          for j in range(3)) for mask in subgroup(C)}
        is_two=lambda x: all(2*v%d==0 for v in x)
        assert (s,n,to_real(C),to_real(C4))==(len(D),n0,{x for x in D if is_two(x)},
                                             {x for x in D2 if is_two(x)})
    print("signed rational coprime coordinates, lattice kernels and brute groups:",320)


def main():
    panels = [
        ((),1,1), (((2,2),),2,3), (((2,3),),2,2), (((2,5),),2,2),
        (((3,2),),6,1), (((6,3),),6,1), (((6,21),),12,2),
        (((10,5),),20,1), (((4,2),),8,2), (((4,5),),8,2),
        (((8,2),),16,2), (((4,5),(2,2)),8,2), (((4,6),(2,3)),8,2),
        (((6,3),(2,2)),12,3), (((12,5),(2,2),(2,3)),48,2),
    ]
    for pairs, da, ca in panels:
        m=invariant_formula([(Fraction(a),e) for e,a in pairs],True)
        n=m[1]
        phi=sum(gcd(i,n)==1 for i in range(1,n+1))
        assert (m[-2]*phi,m[-1])==(da,ca), (pairs,m)
        print(pairs, *m)
    check_coordinates()
    k=((1<<61)-1)*((1<<32)+1)
    k1=((1<<61)-1)*((1<<31)-1)
    odd_exp=(2**257+1)*(2**129+3)
    binary_panels = [
        ([(Fraction(2),k),(Fraction(k),2)], (4,1,k,1)),
        ([(Fraction(2),k1),(Fraction(k1),2)], (2,0,k1,1)),
        ([(Fraction(2),1<<80)], (1<<80,0,1<<79,2)),
        ([(Fraction(2),odd_exp)], (2,0,odd_exp,1)),
    ]
    for raw, ans in binary_panels:
        m=invariant_formula(raw,True)
        assert m[-4:]==ans,(raw,m)
    print("binary-exponent degree/field count, no totient or prime factors:",
          [invariant_formula(raw)[1].bit_length() for raw,_ in binary_panels])


if __name__ == "__main__":
    main()
