#!/usr/bin/env python3
"""Finite exact checks for FactorCofactorAKSPartition.md."""

from math import gcd


def factor(n):
    out = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            out.append((p, e))
        p += 1 if p == 2 else 2
    if n > 1:
        out.append((n, 1))
    return out


def cyclic_mul(u, v, modulus):
    r = len(u)
    out = [0] * r
    for i, x in enumerate(u):
        for j, y in enumerate(v):
            out[(i + j) % r] = (out[(i + j) % r] + x * y) % modulus
    return out


def cyclic_pow(base, exponent, modulus):
    out = [0] * len(base)
    out[0] = 1
    while exponent:
        if exponent & 1:
            out = cyclic_mul(out, base, modulus)
        base = cyclic_mul(base, base, modulus)
        exponent >>= 1
    return out


def aks_residual(exponent, r, a, modulus):
    base = [0] * r
    base[0] = a % modulus
    base[1 % r] = (base[1 % r] + 1) % modulus
    out = cyclic_pow(base, exponent, modulus)
    out[exponent % r] = (out[exponent % r] - 1) % modulus
    out[0] = (out[0] - a) % modulus
    return out


def saturated_splitter(n, r, a):
    coeffs = aks_residual(n, r, a, n)
    h = n
    for coeff in coeffs:
        h = gcd(h, coeff)
    b = (n - 1).bit_length()
    return gcd(n, pow(h, b, n))


def local_accepts(n, p, r, a):
    return all(c == 0 for c in aks_residual(n, r, a, p))


def predicted_splitter(n, r, a):
    out = 1
    for p, e in factor(n):
        if local_accepts(n, p, r, a):
            out *= p ** e
    return out


def fingerprint(n, p, R, A):
    return tuple(
        local_accepts(n, p, r, a)
        for r in range(2, R + 1)
        for a in range(A + 1)
    )


def computed_partition(n, R, A):
    blocks = [n]
    for r in range(2, R + 1):
        for a in range(A + 1):
            d = saturated_splitter(n, r, a)
            nxt = []
            for block in blocks:
                g = gcd(block, d)
                if 1 < g < block:
                    nxt.extend((g, block // g))
                else:
                    nxt.append(block)
            blocks = nxt
    return sorted(blocks)


def predicted_partition(n, R, A):
    groups = {}
    for p, e in factor(n):
        sig = fingerprint(n, p, R, A)
        groups[sig] = groups.get(sig, 1) * (p ** e)
    return sorted(groups.values())


def permute_frobenius(coeffs, p):
    r = len(coeffs)
    out = [0] * r
    for i, coeff in enumerate(coeffs):
        out[(p * i) % r] = (out[(p * i) % r] + coeff) % p
    return out


def is_carmichael_korselt(n):
    """Korselt's criterion, used only to enumerate finite check cases."""
    fac = factor(n)
    return (
        len(fac) >= 2
        and all(e == 1 for _, e in fac)
        and all((n - 1) % (p - 1) == 0 for p, _ in fac)
    )


def r2_fermat_accepts(n, p, a):
    """The two evaluations of the r=2 residual at X=+1,-1."""
    return (
        (pow((a + 1) % p, n, p) - (a + 1)) % p == 0
        and (pow((a - 1) % p, n, p) - (a - 1)) % p == 0
    )


def is_prime(n):
    return n >= 2 and factor(n) == [(n, 1)]


def main():
    selector_checks = 0
    cofactor_checks = 0
    partition_checks = 0
    r2_checks = 0
    carmichael_checks = 0
    split_modulus_checks = 0
    separating_family_checks = 0

    # Exact selector and repeated-prime saturation.
    for n in range(2, 1501):
        for r in range(2, 9):
            for a in range(6):
                got = saturated_splitter(n, r, a)
                want = predicted_splitter(n, r, a)
                assert got == want, (n, r, a, got, want)
                selector_checks += 1

                # When gcd(N,r)=1, the local N-residual is the Frobenius
                # permutation of the unknown-cofactor residual.
                if gcd(n, r) == 1:
                    for p, _ in factor(n):
                        lhs = aks_residual(n, r, a, p)
                        rhs0 = aks_residual(n // p, r, a, p)
                        rhs = permute_frobenius(rhs0, p)
                        assert lhs == rhs, (n, p, r, a, lhs, rhs)
                        assert local_accepts(n, p, r, a) == all(x == 0 for x in rhs0)
                        cofactor_checks += 1

    # Canonical fingerprint partition, including nonsquarefree inputs.
    for n in range(2, 701):
        for R, A in ((2, 1), (3, 2), (5, 3), (8, 5)):
            got = computed_partition(n, R, A)
            want = predicted_partition(n, R, A)
            assert got == want, (n, R, A, got, want)
            prod = 1
            for i, x in enumerate(got):
                prod *= x
                for y in got[i + 1:]:
                    assert gcd(x, y) == 1
            assert prod == n
            partition_checks += 1

    # For odd p, X^2-1=(X-1)(X+1), so the r=2 local test is exactly
    # the pair of Fermat residuals at a+1 and a-1.
    for n in range(3, 3001, 2):
        for p, _ in factor(n):
            for a in range(21):
                got = local_accepts(n, p, 2, a)
                want = r2_fermat_accepts(n, p, a)
                assert got == want, (n, p, a, got, want)
                r2_checks += 1

    # Every odd Carmichael number is a simultaneous pass at r=2 for every
    # a.  We enumerate a finite prefix only as a regression check of the
    # proved Korselt argument.  The theorem itself is not inferred from it.
    carmichaels = [n for n in range(3, 50001, 2) if is_carmichael_korselt(n)]
    assert carmichaels and carmichaels[0] == 561
    for n in carmichaels:
        fac = factor(n)
        for a in range(21):
            assert saturated_splitter(n, 2, a) == n, (n, a)
            assert all(local_accepts(n, p, 2, a) for p, _ in fac)
            carmichael_checks += 1

        # Conditional extension: if r | p-1 for every p|N, then all local
        # r-th roots lie in F_p and every component passes for every a.
        for r in range(2, 13):
            if all((p - 1) % r == 0 for p, _ in fac):
                for a in range(11):
                    assert saturated_splitter(n, r, a) == n, (n, r, a)
                    split_modulus_checks += 1

    # Uniform separating family: N=pq, q=1 mod (p-1), r=p-1, a=1.
    # For each p in this finite prefix, check several q in the progression.
    for p in [3, 5, 7, 11, 13, 17, 19, 23, 29, 31]:
        qs = []
        k = 2
        while len(qs) < 5:
            q = 1 + k * (p - 1)
            if q > p and is_prime(q):
                qs.append(q)
            k += 1
        for q in qs:
            n = p * q
            r = p - 1
            assert local_accepts(n, p, r, 1), (p, q, "p must pass")
            assert not local_accepts(n, q, r, 1), (p, q, "q must fail")
            assert saturated_splitter(n, r, 1) == p, (p, q)
            # The proof's rejecting coefficient is the constant p in the
            # cofactor-p residual reduced modulo X^(p-1)-1.
            assert aks_residual(p, r, 1, q)[0] == p
            separating_family_checks += 1

    # Repeated-prime saturation is genuinely used here.
    witness = None
    for n in range(4, 500):
        if all(e == 1 for _, e in factor(n)):
            continue
        for r in range(2, 8):
            for a in range(6):
                coeffs = aks_residual(n, r, a, n)
                raw = n
                for coeff in coeffs:
                    raw = gcd(raw, coeff)
                sat = saturated_splitter(n, r, a)
                if raw != sat:
                    witness = (n, r, a, raw, sat)
                    break
            if witness:
                break
        if witness:
            break
    assert witness is not None

    # Order-signature obstruction broken by the AKS residual selector.
    big_n = 65700513721
    assert saturated_splitter(big_n, 8, 1) == 4441
    assert saturated_splitter(561, 4, 2) == 51
    assert saturated_splitter(1105, 3, 2) == 65

    print("PASS")
    print("local selector identities:", selector_checks)
    print("cofactor-Frobenius identities:", cofactor_checks)
    print("fingerprint partition identities:", partition_checks)
    print("r=2 evaluation identities:", r2_checks)
    print("Carmichael simultaneous-pass checks:", carmichael_checks)
    print("split-modulus simultaneous-pass checks:", split_modulus_checks)
    print("uniform separating-family checks:", separating_family_checks)
    print("Carmichael prefix checked through 50000:", carmichaels)
    print("repeated-prime saturation witness:", witness)
    print("order-obstruction split: N=65700513721, r=8, a=1, D=4441")
    print("toy splits: D_4,2(561)=51; D_3,2(1105)=65")


if __name__ == "__main__":
    main()
