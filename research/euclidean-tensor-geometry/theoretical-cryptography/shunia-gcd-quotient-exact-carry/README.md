# Shunia's GCD quotient: exact remainder and small-base exceptions

The formal polynomial quotient in [Shunia, §2, Conjecture 1](https://arxiv.org/pdf/2407.03357v3) has constant term d=gcd(a,b). More precisely, the remainder of X^(a+ab) by D(X)=(X^a−1)(X^b−1) is X^a+dD(X)/(X^d−1), which also proves the formal remainder statement in Theorem 3.

Evaluating before integer division can introduce a carry. We classify it for every integer base x≥2. In the original domain x>max(2,d), the formulas of Theorems 2 and 4 fail exactly when x=3 and b=1; they are correct everywhere else in that domain. The polynomial conjecture and its integer specialization therefore have different answers.

[Proof](PROOF.md) · [Source versions and scope](UPSTREAM.md) · [Exact checks](RESULTS.txt) · [SHA-256 manifest](SHA256SUMS)

This is an identity and correction for specific GCD formulas, not a new GCD or factoring complexity result.
