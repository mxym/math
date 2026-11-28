# Exact determinant-field realizability for abelian rational projective groups

For a finite abelian subgroup of `PGL_d(Q)), take the positive
absolute-determinant classes modulo rational `d`-th powers. Let
the desired abstract image have odd part of order `n_o` and cyclic
2-primary factors of orders `2^e_1, …, 2^e_r`. The admissible
rational dimensions are exactly the positive multiples of

```text
n_o * 2^(sum(e_i) - floor(r/2)).
```

The least real field containing a finite lift in the given rational
coordinates has degree equal to the order of this image. Its exact
maximum in dimension `d=2^a d_o`, with `d_o` odd, is
`2^(2a) d_o`. The proof also describes the rational tensor form
at this maximum: a single odd-degree central field and a split
rational matrix factor carrying the anticommuting elementary
2-quotient. The construction and both directions appear in PROOF.md.

An explicit dimension-eight example with determinant image
`C4 × C4` exemplifies why projective commutativity is weaker
than actual matrix commutativity. The dimension-six example
attains the maximum `12`.

Replay with Python 3.10+ (standard library only) from this directory:

```sh
sha256sum -c SHA256SUMS
python3 -B verify_field.py
python3 -B verify_rational.py
```

The programs make finite exact checks of the fixtures and dimension
consequences. They do not replace the global number-field proof.
UPSTREAM.md explains the classical prior machinery and the scope.
This is abstract rational algebra; there is no factorization or
cryptographic security claim.
