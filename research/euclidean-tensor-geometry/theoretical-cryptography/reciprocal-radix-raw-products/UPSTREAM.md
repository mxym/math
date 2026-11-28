# Closest prior work and scope

1. David Harvey, *Faster polynomial multiplication via multipoint
   Kronecker substitution*, J. Symbolic Computation **44** (2009),
   1502–1510, [DOI](https://doi.org/10.1016/j.jsc.2009.05.004);
   [author preprint](https://arxiv.org/pdf/0712.4046), §3.2, preprint
   pp. 7–9, equations (2)–(8) and Proposition 6. Forward and reversed
   evaluations give two overlapping encodings; Harvey explicitly
   resolves their carries to recover the coefficients. With integer
   radix \(B=2^N\) the displayed recovery assumes each coefficient is
   **strictly less** than \(B(B-1)\), equation (6). For a reciprocal
   polynomial of given degree the two observables coincide, so this
   already gives the interior of the height bound in that setting.
   The related [FLINT development documentation](https://flintlib.org/doc/algorithms/polynomials/kronecker.html),
   “Adding the reciprocal points,” Theorem 3, uses arbitrary integer
   radix \(B\ge4\) for the two-evaluation statement, with high parts
   at most \(B-2\), again height at most \(B(B-1)-1\). The page is
   development documentation, not a priority citation replacing
   Harvey's original paper.

2. N. J. A. Sloane, *2178 and All That*, Fibonacci Quarterly **52** (2014),
   99–120, [journal PDF](https://www.fq.math.ca/Papers1/52-2/Sloan10242013.pdf),
   §§2.1–2.2, and Anne Ludington Young's 1992 papers cited there:
   carrying simultaneously from both ends is a standard technique
   for reverse multiples. Aayush Rajasekaran, Jeffrey Shallit and Tim
   Smith, [*Sums of Palindromes: an Approach via Automata*](https://doi.org/10.4230/LIPIcs.STACS.2018.54),
   STACS 2018, article 54, likewise give finite-state methods for a
   different problem: sums of ordinary palindrome integers. We do not
   claim either two-ended carries or palindromic digit constructions
   as new primitives.

3. Eoin Mackall, *A Factorization Algorithm Based on Cohn’s
   Irreducibility Criterion*,
   [March 15, 2026 manuscript](https://github.com/eoinmackall/eoinmackall.github.io/blob/a70c47e1253ecae99eb25933ceddff974db64e66/Research/articles/factorization-8.pdf),
   printed p. 3, Theorem 2.3; pp. 4–5, Algorithm 1. The fixed PDF
   (459069 bytes) has SHA256 ac9d48699918defbb380b279bb9daf8451a8fbc4c23e744a813f380dc0ca0156.
   Mackall factors the *canonical* base-digit polynomial of the input
   at candidate bases. Here one radix is fixed and the canonical
   digits are observations; the polynomial ultimately factored is
   the generally different *raw* product before carrying.

4. Repository companion
   [*Piecewise-polynomial carry recovery*](https://github.com/mxym/math/tree/04ec7a11c21e23f476597461fbb7a4a4a1d4a4b5/research/euclidean-tensor-geometry/theoretical-cryptography/factor-bare-n-piecewise-polynomial-carries),
   proof blob ba929183c2ba5c6aaaa1c2a3e804a45c80bea09a: that result
   reconstructs a raw product under a bounded piecewise-polynomial
   condition on the carry profile. This result instead uses reflection
   of the unknown coefficient list and the sharp height cutoff, with
   no assumption on the number of pieces of a carry profile. The
   observation-level distinction in PROOF §4 makes no claim about
   infinite families of prime digit products separating the classes.

5. The algebraic tools in the corollary are classical:
   John Brillhart, Michael Filaseta and Andrew Odlyzko,
   [*On an Irreducibility Theorem of A. Cohn*](https://doi.org/10.4153/CJM-1981-080-0),
   Canad. J. Math. **33** (1981), 1055–1059, Corollary 2 (p. 1058);
   A. K. Lenstra, H. W. Lenstra Jr. and L. Lovász,
   [*Factoring Polynomials with Rational Coefficients*](https://doi.org/10.1007/BF01457454),
   Math. Ann. **261** (1982), 515–534, §3;
   Manindra Agrawal, Neeraj Kayal and Nitin Saxena,
   [*PRIMES is in P*](https://doi.org/10.4007/annals.2004.160.781),
   Ann. of Math. **160** (2004), 781–793.

The contribution claimed here is the exact endpoint \(b^2-b\) for
one-observation reciprocal decoding, including degree uncertainty,
an explicit exponential ambiguity at \(b^2-b+1\), and the restricted
prime-product corollary. This bounded literature check does not claim
global priority. In particular we do not claim discovery of reciprocal
Kronecker substitution, a new polynomial factoring method, a general
integer factoring method, or a factoring lower bound from the raw
coefficient collisions.
