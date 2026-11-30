#!/usr/bin/env python3
"""Finite exact checks for FactorFermatResidualPartition.md.

The ranges are deliberately small and fixed.  Trial factorization is used
only to verify the theorem's predicted partition on those toy inputs.
"""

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


def primes_upto(n):
    return [m for m in range(2, n + 1) if len(factor(m)) == 1 and factor(m)[0][1] == 1]


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def valuation(n, p):
    assert n > 0
    assert p > 1
    out = 0
    while n % p == 0:
        n //= p
        out += 1
    return out


def v2(n):
    return valuation(n, 2)


def order_mod(a, p):
    assert gcd(a, p) == 1
    x = 1
    for d in range(1, p):
        x = x * a % p
        if x == 1:
            return d
    raise AssertionError((a, p))


def residual_order(n, p, a):
    if a % p == 0:
        return None  # infinity
    d = order_mod(a % p, p)
    return d // gcd(d, n - 1)


def saturated_splitter(n, a, k):
    b = (n - 1).bit_length()
    r = pow(a, k * (n - 1), n)
    h = gcd(n, r - 1)
    return gcd(n, pow(h, b, n))


def predicted_splitter(n, a, k):
    d = 1
    for p, e in factor(n):
        t = residual_order(n, p, a)
        if t is not None and k % t == 0:
            d *= p ** e
    return d


def fingerprint(n, p, A, K):
    bits = []
    for a in range(2, A + 1):
        t = residual_order(n, p, a)
        bits.extend(t is not None and k % t == 0 for k in range(1, K + 1))
    return tuple(bits)


def computed_partition(n, A, K):
    blocks = [n]
    for a in range(2, A + 1):
        for k in range(1, K + 1):
            d = saturated_splitter(n, a, k)
            nxt = []
            for c in blocks:
                g = gcd(c, d)
                if 1 < g < c:
                    nxt.extend((g, c // g))
                else:
                    nxt.append(c)
            blocks = nxt
    return sorted(blocks)


def predicted_partition(n, A, K):
    groups = {}
    for p, e in factor(n):
        groups.setdefault(fingerprint(n, p, A, K), 1)
        groups[fingerprint(n, p, A, K)] *= p ** e
    return sorted(groups.values())


def check_pairwise_properties(blocks, n):
    prod = 1
    for i, x in enumerate(blocks):
        prod *= x
        for y in blocks[i + 1:]:
            assert gcd(x, y) == 1
    assert prod == n


def is_carmichael(n):
    fs = factor(n)
    if len(fs) < 2 or any(e != 1 for _, e in fs):
        return False
    return all((n - 1) % (p - 1) == 0 for p, _ in fs)


def main():
    splitter_checks = 0
    partition_checks = 0
    semiprime_checks = 0
    sequence_checks = 0
    korselt_endpoint_checks = 0
    korselt_defect_checks = 0
    strong_chain_checks = 0
    strong_chain_split_checks = 0
    strong_signature_checks = 0
    prime_adic_chain_checks = 0
    prime_adic_split_checks = 0
    overpseudoprime_checks = 0

    # The local formula and whole-primary-component saturation.
    for n in range(2, 4001):
        for a in range(2, 9):
            for k in range(1, 11):
                got = saturated_splitter(n, a, k)
                want = predicted_splitter(n, a, k)
                assert got == want, (n, a, k, got, want)
                splitter_checks += 1

    # Exact fingerprint partition, including nonsquarefree inputs.
    for n in range(2, 2001):
        for A, K in ((2, 1), (3, 2), (5, 4), (8, 10)):
            got = computed_partition(n, A, K)
            want = predicted_partition(n, A, K)
            assert got == want, (n, A, K, got, want)
            check_pairwise_properties(got, n)
            partition_checks += 1

    # The truncated divisibility sequence is characterized exactly by
    # inequality of residual orders with a minimum at most K.
    vals = [None] + list(range(1, 31))
    for K in range(1, 21):
        for t in vals:
            for u in vals:
                bt = tuple(t is not None and k % t == 0 for k in range(1, K + 1))
                bu = tuple(u is not None and k % u == 0 for k in range(1, K + 1))
                finite_min = min(x for x in (t, u) if x is not None) if (t is not None or u is not None) else 10**9
                criterion = t != u and finite_min <= K
                assert (bt != bu) == criterion, (K, t, u)
                sequence_checks += 1

    # Semiprime specialization (7).
    ps = primes_upto(139)
    for i, p in enumerate(ps):
        for q in ps[i + 1:]:
            n = p * q
            for a in range(2, 21):
                if gcd(a, n) != 1:
                    continue
                dp = order_mod(a % p, p)
                dq = order_mod(a % q, q)
                assert residual_order(n, p, a) == dp // gcd(dp, q - 1)
                assert residual_order(n, q, a) == dq // gcd(dq, p - 1)
                semiprime_checks += 2

    # Over all unit bases, every non-Korselt-local prime is a singleton and
    # all Korselt-local primes have the same constant acceptance signature.
    for n in range(2, 1001):
        fs = factor(n)
        units = [a for a in range(2, n) if gcd(a, n) == 1]
        signatures = {}
        for p, _ in fs:
            sig = tuple(pow(a, n - 1, p) == 1 for a in units)
            signatures.setdefault(sig, []).append(p)
        observed = sorted(sorted(v) for v in signatures.values())
        core = sorted(p for p, _ in fs if (n - 1) % (p - 1) == 0)
        expected = [[p] for p, _ in fs if (n - 1) % (p - 1) != 0]
        if core:
            expected.append(core)
        expected = sorted(sorted(v) for v in expected)
        assert observed == expected, (n, observed, expected)
        korselt_endpoint_checks += 1

    # The residual orders over all unit residues are precisely the divisors
    # of the local Korselt defect (p-1)/gcd(p-1,N-1).
    for n in range(2, 501):
        units = [a for a in range(1, n) if gcd(a, n) == 1]
        for p, _ in factor(n):
            got = sorted({residual_order(n, p, a) for a in units})
            defect = (p - 1) // gcd(p - 1, n - 1)
            want = divisors(defect)
            assert got == want, (n, p, got, want)
            korselt_defect_checks += 1

    # On odd squarefree Carmichael numbers, the strong-witness gcd chain is
    # exactly the threshold partition by v_2 of each local order.  It is
    # nontrivial at some level iff those valuations are not all equal.
    carmichaels = [n for n in range(3, 20001, 2) if is_carmichael(n)]
    assert carmichaels
    for n in carmichaels:
        ps = [p for p, _ in factor(n)]
        s = v2(n - 1)
        u = (n - 1) >> s
        units = [a for a in range(1, n) if gcd(a, n) == 1]
        signatures = {p: [] for p in ps}
        for a in units:
            orders = {p: order_mod(a % p, p) for p in ps}
            vals = {p: v2(orders[p]) for p in ps}
            for p in ps:
                signatures[p].append(vals[p])
            has_nontrivial = False
            for j in range(s + 1):
                got = gcd(n, pow(a, (1 << j) * u, n) - 1)
                want = 1
                for p in ps:
                    if vals[p] <= j:
                        want *= p
                assert got == want, (n, a, j, got, want, vals)
                has_nontrivial |= 1 < got < n
                strong_chain_checks += 1
            assert has_nontrivial == (len(set(vals.values())) > 1), (n, a, vals)
            strong_chain_split_checks += 1

            # The same threshold formula for every odd prime-adic part of
            # N-1; ell=2 was checked immediately above.
            for ell, _ in factor(n - 1):
                if ell == 2:
                    continue
                ss = valuation(n - 1, ell)
                uu = (n - 1) // (ell ** ss)
                ell_vals = {p: valuation(orders[p], ell) for p in ps}
                ell_nontrivial = False
                for j in range(ss + 1):
                    got = gcd(n, pow(a, (ell ** j) * uu, n) - 1)
                    want = 1
                    for p in ps:
                        if ell_vals[p] <= j:
                            want *= p
                    assert got == want, (n, a, ell, j, got, want, ell_vals)
                    ell_nontrivial |= 1 < got < n
                    prime_adic_chain_checks += 1
                assert ell_nontrivial == (len(set(ell_vals.values())) > 1), (
                    n, a, ell, ell_vals
                )
                prime_adic_split_checks += 1

        # Over all unit bases the valuation signatures of distinct local
        # prime factors are pairwise different (the finite CRT endpoint).
        sigs = [tuple(signatures[p]) for p in ps]
        assert len(sigs) == len(set(sigs)), (n, ps)
        strong_signature_checks += len(ps)

    # The odd-prime-adic chain can split when the strong (2-adic) chain at
    # the same base does not: 561=3*11*17, base 50, ell=5.
    assert gcd(561, pow(50, 112, 561) - 1) == 51

    # A certified Carmichael overpseudoprime to base 2: even the complete
    # prime-adic signature at that base is constant on its prime factors.
    over_n = 65700513721
    over_ps = [2221, 4441, 6661]
    assert over_n == 2221 * 4441 * 6661
    assert all(factor(p) == [(p, 1)] for p in over_ps)
    assert all((over_n - 1) % (p - 1) == 0 for p in over_ps)
    assert [order_mod(2, p) for p in over_ps] == [2220, 2220, 2220]
    for ell, _ in factor(over_n - 1):
        ss = valuation(over_n - 1, ell)
        uu = (over_n - 1) // (ell ** ss)
        for j in range(ss + 1):
            got = gcd(over_n, pow(2, (ell ** j) * uu, over_n) - 1)
            assert got in (1, over_n), (ell, j, got)
            overpseudoprime_checks += 1

    # A mutation witness showing why saturation cannot be dropped.
    n, a, k = 27, 2, 1
    raw = gcd(n, pow(a, k * (n - 1), n) - 1)
    assert raw == 3
    assert saturated_splitter(n, a, k) == 27

    print("PASS")
    print("splitter identities:", splitter_checks)
    print("partition identities:", partition_checks)
    print("truncated-order identities:", sequence_checks)
    print("semiprime identities:", semiprime_checks)
    print("all-unit Korselt endpoint identities:", korselt_endpoint_checks)
    print("Korselt-defect divisor-range identities:", korselt_defect_checks)
    print("2-adic strong-chain identities:", strong_chain_checks)
    print("2-adic split-criterion identities:", strong_chain_split_checks)
    print("all-unit 2-adic signature separations:", strong_signature_checks)
    print("odd-prime-adic chain identities:", prime_adic_chain_checks)
    print("odd-prime-adic split-criterion identities:", prime_adic_split_checks)
    print("odd-prime-adic strict witness: N=561, a=50, ell=5, gcd=51")
    print("base-2 Carmichael overpseudoprime chain checks:", overpseudoprime_checks)
    print("repeated-prime saturation witness: N=27, raw=3, saturated=27")


if __name__ == "__main__":
    main()
