# Counting characters of finite free integer algebras at prime-power precision

Here a character is a unital ring map \(A\to\mathbb Z/p^k\mathbb Z\). The input specifies an additive basis of the finite free commutative integer algebra \(A\) and its multiplication constants.

- At \(k=1,2\), exact counting is deterministic polynomial bit time with \(p\) in binary. Specifying the images of any list of elements is also allowed. At precision two, the homogeneous tangent space is not enough on its own: the algorithm counts by testing the affine obstruction and tangent rank simultaneously across the rational residue algebra, without finding individual characters.
- For every fixed prime \(p\) and fixed \(k\ge3\), even unmarked exact counting is #P-complete under a single-call metric reduction. The hard algebras can be given as explicit full-rank orders in a split rational algebra, with only one residue character at \(p\). A single exact value requirement suffices for NP-complete nonemptiness; the unmarked hard examples themselves always have characters.

The construction over the split generic algebra uses bounded-degree integer interpolation on a simplex. A choice of congruence scales preserves the needed homogeneous relations at the selected precision, while the added directions contribute an exactly calculable count depending only on the minimum valuation.

[PROOF.md](PROOF.md) gives the full proof and [UPSTREAM.md](UPSTREAM.md) distinguishes earlier univariate and bivariate counting, finite algebra operations, and standard first-lift principles.

## Replay

The two stand-alone Python programs are exact small-instance checks, not implementations of the general counting algorithm. They check independent character counts and first-lift conditions, and compare the higher precision counts and the split order multiplication tables against the construction.

```sh
python3 -B verify_first_lifts.py
python3 -B verify_split_order.py
sha256sum -c SHA256SUMS
```

Expected stdout is in [RESULTS.txt](RESULTS.txt).
