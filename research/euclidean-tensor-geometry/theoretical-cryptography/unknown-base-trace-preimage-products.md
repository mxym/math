# Proper divisors of polynomial-trace products at an unknown integer

Fix a nonconstant monic polynomial \(P\in\mathbb Z[X]\). Call a monic, nonconstant irreducible polynomial \(F\in\mathbb Z[X]\) *admissible* if \(P(\alpha)\in[-2,2]\) for every complex root \(\alpha\) of \(F\). The inclusion denotes the real segment; the preimage need not be real or connected. Put \(e=\deg P\) and let \(R=3+\max_{j<e}|[X^j]P|\). Cauchy's bound for \(P(X)-t\), \(|t|\le 2\), gives \(|\alpha|\le R\) for every admissible root.

**Theorem.** Let \(N\ge2\), of bit length \(L\), have a representation
$$
     N=\prod_{i=1}^s F_i(b),\qquad b\in\mathbb Z,\quad b\ge R+2,\quad s\ge2
$$
with admissible \(F_i\). The common evaluation integer \(b\), the number of blocks, their polynomials and their multiplicities are all unknown. There is a deterministic bit-polynomial procedure, given \(N\) alone (with the fixed \(P\)), that returns a proper divisor of \(N\). On arbitrary inputs it only returns divisors verified by integer division; failure is not a membership test. The guarantee is one proper divisor, not complete integer factorization.

Moreover, let \(d_0\) be the smallest admissible degree, and let \(c_P\) be the number of equivalence classes of products of two degree-\(d_0\) admissible polynomials, where \(H,J\) are equivalent if \(H(X)=J(X+a)\) for an integer \(a\). Both \(d_0\) and \(c_P\) are computable from \(P\). The number \(A_P(Y)\) of distinct promised integers at most \(Y\) satisfies, as \(Y\to\infty\),
$$
 A_P(Y)=c_P Y^{1/(2d_0)}
        +O_P\!\left(Y^{1/(2d_0+1)}
                      \exp\!\big(C_P(\log Y)^{3/4}\big)\right),
$$
Here \(C_P>0\) is a constant depending only on \(P\). In particular, this class has zero density. The count concerns promised integers, not prime or squarefree values and not a novelty claim for every counted integer.

## 1. The finite algebraic catalogue

If \(F\) is admissible of degree \(d\) and \(\alpha\) is one root, \(\beta=P(\alpha)\) is an algebraic integer of degree at most \(d\), and its conjugates are in \([-2,2]\). For a root \(z\) of \(Z^2-\beta Z+1\), all conjugates have modulus one, including at the two endpoints. Kronecker's theorem implies that \(z\) is a root of unity, say of order \(k\). In fact, the powers \(z^j\) all have degree bounded by \([\mathbb Q(z):\mathbb Q]\), and their monic minimal polynomials have uniformly bounded coefficients by the elementary symmetric functions. Thus there are only finitely many possible \(z^j\). Consequently
$$
 \varphi(k)\le 2d,\qquad k\le 2\varphi(k)^2\le 8d^2.
$$
The second inequality follows by multiplying the prime-power factors \((p-1)^2p^{a-2}\) of \(\varphi(k)^2/k\); each is at least one except the factor \(1/2\) for \(2^1\).

Let \(C_k(T)\) be the monic minimal polynomial of \(z+z^{-1}\) for primitive \(k\)-th roots. Its degree is \(\varphi(k)/2\) for \(k>2\), and \(C_1=T-2,C_2=T+2\). We obtain \(F\mid C_k(P(X))\), and conversely every monic irreducible factor of those compositions is admissible. Equivalently, we can build the catalogue using the integral recurrence
$$
 B_0(T)=2,\quad B_1(T)=T,\quad B_{j+1}(T)=T B_j(T)-B_{j-1}(T).
$$
All roots of \(B_k(T)-2\) are such traces: for any root \(T\) solve \(Z+Z^{-1}=T\), so \(B_k(T)=Z^k+Z^{-k}=2\), forcing \(Z^k=1\). For every degree-\(\le D\) admissible block it therefore suffices to factor \(B_k(P(X))-2\) over \(\mathbb Q\) for \(1\le k\le 8D^2\) and retain the monic irreducibles of degree at most \(D\). Every factor listed is admissible by the converse just proved. The composed recurrence is exact over \(\mathbb Z\). It has degree at most \(ek\), and the coefficient bit length is \(O_P(k+1)\) by the coefficient \(\ell_1\)-norm recurrence with fixed multiplier \(\|P\|_1\).

## 2. Recovering the unknown evaluation integer

Let \(D=\sum_i \deg F_i\) in a promised representation. A monic real polynomial with roots in \(|\alpha|\le R\) is positive at \(b\ge R+2\): real roots give positive factors and nonreal roots occur in conjugate pairs. Using the product of moduli gives
$$
     2^D \le (b-R)^D \le N \le (b+R)^D .
$$
Thus \(2\le D\le L\), and \(b\) is within \(R\) of \(\lfloor N^{1/D}\rfloor\). For each \(D=2,\ldots,L\), compute that exact integer root and include the at most \(2R+1\) permitted integers in this interval. The real evaluation integer occurs in the union. For each listed base and the catalogue at degree bound \(L\), evaluate the listed polynomials and test proper divisibility into \(N\). At the authentic base every block value is at least two, and there are at least two blocks, so an authentic block value is a proper divisor.

For fixed \(P\), this takes \(O_P(L)\) base candidates and \(O_P(L^2)\) polynomial factorizations, each of degree and coefficient bit lengths \(O_P(L^2)\). The explicitly enumerated factor entries are \(O_P(L^4)\), even without deduplication. All retained coefficient bit lengths are \(O_P(L)\) by the bound on their root moduli, and their evaluations on candidate bases have \(O_P(L^2)\) bits. Binary search with bounded-integer powers computes each root, and schoolbook Horner evaluation and division stay polynomial. For example, [Lenstra–Lenstra–Lovász, Theorem 3.6](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1982f/art.pdf), with its classical-arithmetic bit bound \(O(n^{12}+n^9(\log\|f\|)^3)\), gives a conservative total \(O_P(L^{26})\); no integer factoring subroutine or factor advice is used. This exponent is a convenient uniform bound, not an optimized estimate.

## 3. How many integers does the promise cover?

Let \(a_d\) count admissible irreducibles of degree \(d\). For a block of degree \(d\) arising at order \(k\), necessarily \(\deg C_k\le d\), from \(\mathbb Q(\beta)\subseteq\mathbb Q(\alpha)\). Thus \(C_k(P)\) has degree at most \(ed\), so contributes at most \(e\) different factors of degree \(d\). The order bound gives \(a_d=O_P(d^2)\). The smallest degree \(d_0\) exists and is at most \(e\), since any monic irreducible factor of \(P(X)\) maps to the permitted trace zero. The catalogue with bound \(e\) computes \(d_0\), all degree-\(d_0\) blocks, and hence the finite collection of products at total degree \(D_0=2d_0\).

Indeed the generating function counting all monic products of degree \(D\) by unique irreducible multiplicities is \(\prod_{d\ge1}(1-u^d)^{-a_d}\). At \(u=e^{-s}\), \(0<s\le1\), its log is bounded by
$$
 O_P\!\left(\sum_{r\ge1} \frac1r\sum_{d\ge1}d^2e^{-srd}\right)
 =O_P(s^{-3}).
$$
Here the inner sum is \(O((sr)^{-3})\) for all \(sr>0\), for example from the geometric-series derivative formula. Taking \(s=(1+D)^{-1/4}\) bounds the number of products of degree at most \(D\) by \(\exp(O_P((1+D)^{3/4}))\). For any value at most \(Y\) with degree at least \(D_0+1\), the base bound is \(b\le R+Y^{1/(D_0+1)}\), and the degree bound is \(\log_2Y\). The resulting count of representations bounds the entire higher-degree contribution in the theorem.

At degree \(D_0\), each product is monic and eventually strictly increasing, with \(Y^{1/D_0}+O_P(1)\) distinct positive integer values at most \(Y\) on the allowed bases. It remains to account for shared values. For a fixed degree-\(D_0\) monic polynomial \(H\) with \(X^{D_0-1}\) coefficient \(u\),
$$
       H(b)^{1/D_0}=b+\frac{u}{D_0}+O_H(1/b)
$$
as \(b\to+\infty\). If another such polynomial \(J\), with corresponding coefficient \(v\), has infinitely many values in common, the representing bases \(b,c\) both tend to infinity through those equalities. They satisfy \(c-b=(u-v)/D_0+o(1)\), forcing the limit to be an integer \(a\) and \(c=b+a\) eventually. The polynomials then agree after this translation since \(H(X)-J(X+a)\) has infinitely many roots. Conversely an integer translation gives cofinite overlap between the two sets of values. Comparing the coefficients gives at most one possible translation for each pair; its integrality and the polynomial identity are exact tests. This proves the count.

## 4. Two example constants and comparison with prior work

For \(P(X)=X\), the degree-one blocks are \(X-j\), \(-2\le j\le2\). After translation their pair products are \(X(X+h)\) for \(h=0,\ldots,4\), not mutually equivalent (their quadratic discriminants are distinct). Thus \(d_0=1,\ c_P=5\). The evaluation theorem also applies to \(\det(bI-A)\) for an integer symmetric matrix \(A\) with spectrum in \([-2,2]\), whenever its characteristic polynomial has at least two irreducible factors counted with multiplicity. In particular this applies to block diagonal sums of at least two nonempty such matrices; the graph and the evaluation integer need not be supplied. The spectral description itself is classical, see [McKee–Smyth, introduction](https://webhomes.maths.ed.ac.uk/~chris/papers/mckee_smyth301006.pdf).

For \(P(X)=X^2-12\), an admissible root has square in \([10,14]\). There is no admissible linear block. Two distinct roots of a quadratic irreducible cannot lie in the same sign interval, whose length \(\sqrt{14}-\sqrt{10}\) is less than one, since their distance is the positive square root of the integer discriminant. With opposite signs their sum is an integer of absolute value less than one, hence zero. The degree-two blocks are therefore exactly \(X^2-m\), \(10\le m\le14\), all irreducible. Thus \(d_0=2\), and the 15 unordered products, counting repetitions, are all distinct and have cubic coefficient zero. No nonzero integer translation preserves that coefficient, so \(c_P=15\). This example takes preimages strictly outside the interval of the images.

The classical catalogue and polynomial factoring should not be attributed to this result. An existing [fixed-radix spectral promise](factor-bare-n-cyclotomic-trace-promise/PROOF.md) already uses the same algebraic catalogue to read canonical prime digit polynomials at a *known fixed* radix, and there obtains a different guarantee about complete factoring on eligible primes. A previous [integer-root readout for stripped cyclotomic products](stripped-cyclotomic-products-proper-divisors.md) already handles unknown prime bases under its own promises. We use the same bounded-root readout principle here, for arbitrary integer bases with arbitrary preimage-polynomial blocks, and obtain the exact growth of the promised set. Neither theorem is a claim of general integer factorization. A representation by just one admissible irreducible polynomial does not suffice; it could evaluate to a composite integer with no second polynomial block.

## 5. Exact controls

For seven fixed filters of degree one to four, the trace polynomials for orders \(1\) through \(28\) were obtained independently as the monic square-free factors of the resultants of \(\Phi_k(Z)\) and \(Z^2-TZ+1\). Exact comparison with the recurrence checked 219 irreducible preimage catalogue entries, including the two real endpoints. In 1,260 synthetic products of two to five such blocks, all recovered degree/base bounds and exact proper divisibility checks passed. A separate 175 bounded small inverse cases hid both the product degree and common base and found a checked divisor using the finite catalogue appropriate to those controlled fixtures. These are arithmetic checks; the worst-case guarantee and the counting asymptotic are supplied by the proofs.
