# Primary sources and contribution boundary

- **[AK] Roy L. Adler and Alan G. Konheim**, *A note on translation
  invariants*, Proc. AMS 13 (1962), 425–428,
  [DOI](https://doi.org/10.1090/S0002-9939-1962-0146652-1).
  Their p. 428 word-width argument is quoted explicitly as Theorem 1.3
  in [ABW]. It gives order 3v when every element of the Fourier-generated
  subgroup is a word of length v from the actual full support. Here the
  radius is only for the *scalar* Galois subgroup. We use the short word
  locally on each ray and a separate short-order primary alignment, not
  a new general Fourier theorem. The single live step gives 2w+1 on a ray.
- **[ABW] Aaron Agulnick and Toby Busick-Warner**, *Higher-Order
  Autocorrelations on Finite Abelian Groups*,
  [arXiv:2604.13310v1](https://arxiv.org/pdf/2604.13310v1).
  Equation (2) is the standard Fourier product; Theorem 1.5 already
  gives Fourier Galois covariance over an arbitrary coefficient field,
  including the conjugate orbit support property. Lemma 4.4 explicitly
  gives equality of ratio products on two short words of equal sum.
  Their Theorem B and
  Theorem 4.2 study other hypotheses on word powers and a large support.
  Sections 2–3 give norm-one and finite cyclic examples. The new theorem
  is not the Galois criterion, the use of Fourier supports as such, or
  the standard norm-one phase family; it is the scalar-radius bound
  in terms of the coefficient index and rank plus its field-rank lower
  growth, including the additional logarithmic factor when there is
  no restriction on the number of exponent primes.
- **[CO] W. Riley Casper and Bobby Orozco**, *Reconstructing Rational
  Functions on Finite Abelian Groups with Higher Autocorrelations*,
  [fixed arXiv:2503.21022v2](https://arxiv.org/pdf/2503.21022v2),
  [published DOI](https://doi.org/10.1016/j.acha.2026.101908).
  The Main Theorem on p. 3 and §§3.1–3.2 give the sharp universal rational
  orders 2r+2 and 3r+3, using Galois techniques and a primary CRT alignment;
  Theorem 3.8 implements the alignment. Our proof takes a related
  primary decomposition but does not recover individual cyclotomic
  powers by the same algorithm. Their §4, particularly Examples 4.3–4.4,
  already gives axial and marked diagonal Fourier supports for sharp
  rank lower bounds over Q. Remark 4.5 already uses a root-of-unity
  twist on an odd-order axial/diagonal example. Our lower family supplies the new unbounded
  field-index cost on each axis via the modulus ell*M^2 and a real
  cyclotomic subfield, with an explicit signed residue count in both
  odd and even cases. Allowing M to have many prime factors gives the
  sharp logarithmic overhead in the unrestricted exponent case.
- **[Do] Mátyás Domokos**, *Separating polynomial invariants over
  non-closed fields of finite abelian groups*,
  [arXiv:2506.22889v1](https://arxiv.org/pdf/2506.22889),
  [published DOI](https://doi.org/10.1016/j.acha.2026.101877).
  Theorem 4.1 and its corollaries cover rational prime-order separation.
  Theorem 5.4 and Corollary 5.6 already turn integral generation on
  Galois-stable supports into a separating-degree upper bound (also
  beyond the regular representation). We invoke that criterion; the
  new argument bounds the generation degree in terms of the actual
  scalar subgroup and, uniformly, its index. The probability-deck
  statement separately allows an arbitrary real comparator with the
  same Fourier support forced by the second deck.
- **[GM] F. Alberto Grünbaum and Calvin C. Moore**, *The use of
  higher-order invariants in the determination of generalized Patterson
  cyclotomic sets*, Acta Cryst. A51 (1995), 310–323,
  [publisher](https://journals.iucr.org/paper?buy=yes&cnor=gr0371).
  The classical cyclic rational orders discussed on p. 318 (and
  stated as Theorem 1.4 of [ABW]) are not claimed anew.
  See also [Luke Pebody, *The Reconstructibility of Finite Abelian
  Groups*](https://doi.org/10.1017/S0963548303005807), which sharply
  resolves multiset reconstruction numbers in the rational theory.
- **[HL] Oleksiy Babanskyy**, *Autocorrelation Phase Lattices on Cyclic
  Groups: Unit Supports, 2pq Orbit Profiles, and Binary Reconstruction*,
  [fixed Hexagon draft](https://hexagonmath.org/pdf/2611.00241v1).
  Proposition 2.1 describes the local phase-relation lattice, Section
  10 gives Galois-realized lower witnesses, and Lemma 10.1 uses the same
  norm-one quotient as our final prime local sharpness example. Its
  classification concerns full-unit or rational-auto-invariant
  supports and explicit 2pq profiles. We do not count that framework,
  norm-one construction, or its examples as new.
- **[Fo] Kevin Ford**, *An explicit sieve bound and small values of
  σ(φ(m))*,
  [author manuscript](https://www.ford126.web.illinois.edu/wwwpapers/sigphi.pdf),
  [DOI](https://doi.org/10.1023/A:1015273313270).
  Theorem 1 counts primes p whose predecessor p−1 is supported on a
  given prime set; its integral explicitly records that set's Euler
  product. Section 3.2 of our proof applies it with the prime support
  of J, then uses partial summation to bound the bad-prime Euler
  product. No new bound for shifted-prime counts is claimed.
- **P. Erdős**, *On the sum \(\sum_{d\mid 2^n-1}d^{-1}\)*, Israel J. Math. 9 (1971), 43–48,
  [author reprint](https://www.renyi.hu/~p_erdos/1971-14.pdf).
  Theorem (2) and prime sum (4), printed pp. 43–44, already imply the
  order of the bad-prime Euler-product upper bound: every odd p with
  p−1 dividing J divides 2^J−1, and for n≥1 the full Euler product
  over prime divisors of n is at most ζ(2)σ(n)/n. See also
  [Zebediah Engberg and Paul Pollack, *The reciprocal sum of divisors
  of Mersenne numbers*](https://par.nsf.gov/servlets/purl/10237446),
  §1 equation (2) and §2.3 equation (6), which explicitly uses
  a p−1-divisibility proxy and develops finer conditional constants
  for the Mersenne maximum. Our unconditional Ford-sieve derivation
  in §3.2 is an alternative proof of the order of the upper bound,
  not a new analytic extremal estimate. The contribution is the
  connection of that bound to scalar word lengths and deck orders.
- **[RS] J. Barkley Rosser and Lowell Schoenfeld**, *Approximate
  formulas for some functions of prime numbers*,
  [DOI](https://doi.org/10.1215/ijm/1255631807).
  We use the standard Chebyshev and Mertens estimates as in Theorems
  4 and 8, as well as Bertrand's postulate recorded with (3.9).
- **Neighboring unit sums and reflections.** [Todd Cochrane, Derrick
  Hart, Christopher Pinner and Craig Spencer, *Waring's number for
  large subgroups of ℤₚ^∗*](https://www.impan.pl/shop/en/publication/transaction/download/product/82206)
  give refined prime-field sumset results. [Ricardo A. Podestá and
  Denis E. Videla, *Waring numbers over finite commutative local
  rings*](https://arxiv.org/pdf/2212.12396v1), Theorem 2.3 and
  Proposition 3.4, give residue-field blow-ups and diameter
  reductions for power-unit graphs in their local, coprime degree
  setting. Here local signed differences may have p dividing J, and
  the fixed-index subgroup in the composite ring may correlate
  different local factors; the reduction and alignment in §3.1
  explicitly allow both. These are not new prime-field Waring bounds.
  [Gabriela Putinar, *Structural invariants in crystallography
  and isometry of cyclotomic measures*](https://www.smm.org.mx/boletin_anterior/v11/n1.pdf), pp. 11–18,
  treats real symmetrized cyclic invariants and dihedral ambiguity.
  We use an oriented deck; no new dihedral upper bound is claimed.
  The pinned [circle reflection-cost theorem](https://github.com/mxym/math/commit/454f6abe2ca88fdd24e29134bdcf3115a866f36e)
  concerns prescribed Fourier supports on a continuous circle rather
  than the finite-field-index bound for all Galois-stable supports.
