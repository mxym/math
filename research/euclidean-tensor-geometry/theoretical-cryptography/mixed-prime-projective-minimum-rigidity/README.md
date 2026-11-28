# Mixed-prime rigidity at an odd-primary minimum

For a finite rational projective group, prescribe a noncyclic
odd-primary determinant-image type `(p^e_1,...,p^e_r)`.
The least dimension is `(p-1)*p^(L-B)`, where `L=sum(e_i)`
and `B=1+e_4+e_6+...`. At **that entire minimum**, the product of
all other determinant parts is exactly one of the following:
the trivial group, or the specific square class of `sqrt(p)`.
Both occur, and the kernel of the p-primary determinant map has
a commutative rational representative algebra.

For elementary even rank the *whole projective group* is
extraspecial, with an optional central factor of order 2.
Both extraspecial exponents occur. The proof also gives exact
absolute least-lift degree maxima for `d=2*3^a` and for
`d=2^b*p^a` when `2^b<p-1`.

```sh
sha256sum -c SHA256SUMS
python3 -B verify_modules.py
python3 -B verify_packets.py
```

The replays check exact rational group examples, Gauss sums, minimum
packet arithmetic, and a modified local split symbol. This is
abstract rational representation theory, with no statement about
an actual cryptographic system.
