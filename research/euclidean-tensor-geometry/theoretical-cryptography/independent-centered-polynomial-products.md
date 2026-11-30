# Splitting a product of two independently centered polynomial values

This is a deterministic bit-polynomial result for a restricted class of ordinary integers. The output is a verified proper divisor, not necessarily prime. The two factor values need not be coprime, and neither hidden argument nor the product of the shifted arguments is assumed to divide the input. The class has zero natural density. No general factoring bound is asserted.

## 1. The input-only promise

Let \(N\ge 2\) be the sole binary input and write \(L=\operatorname{bitlength}(N)\). Fix a rule that, on \(L\), produces in polynomial bit time a catalogue of monic integer polynomials in dense coefficient encoding. The total catalogue size is polynomial in \(L\). Also fix positive integers \(R=R(L)\), \(H=H(L)\) calculable from \(L\) and polynomial in \(L\) as numerical values. These are part of the public rule, not instance advice.

For a monic polynomial \(P\) of degree \(d\), let \(a_P=[T^{d-1}]P\), \(c_P=-a_P/d\). Thus \(c_P\) is the arithmetic mean of its complex roots counted with multiplicity. Assume that for some \(P,Q\) of the same degree \(d\ge2\) in the catalogue and integers \(s,t\) there are witnesses
\[
N=P(s)Q(t),\qquad P(s),Q(t)>1,\qquad
x=s-c_P>0,\quad y=t-c_Q>0,\quad H^{-1}\le x/y\le H.
\]
Every root of \(P\) lies within distance \(R\) of \(c_P\), and every root of \(Q\) within distance \(R\) of \(c_Q\). The two polynomials, the degree, the two arguments and the witnesses are not supplied. In particular there is no requirement that \(s,t\) are near each other, that their centers coincide, or that either value is prime. Coefficients of the centered polynomials need not be small in magnitude. It is enough that the two witness polynomials have the stated root bounds; the construction does not need to verify the bounds across the catalogue.

**Theorem.** There is a deterministic algorithm of polynomial bit complexity that returns a proper divisor of every promised input. On any input it returns only a verified proper divisor or no result. The exponent in the bit bound can depend on the public rule. The degree need not be fixed. We do not claim a membership test for the exact promise.

## 2. The centered product, without a divisibility assumption

If \(0<x<2R\) for one of the witness polynomials, the integer \(u=dx=ds+a_P\) is positive and less than \(2dR\). For every catalogue polynomial of degree \(d\ge2\), test the integers \(0<u<2dR\) satisfying \(u\equiv a_P\pmod d\). The value \(P((u-a_P)/d)\) is returned only if it lies strictly between 1 and \(N\) and divides \(N\). Do the same for all polynomials; this already covers either near-center case.

Otherwise \(x,y\ge2R\). Let \(\delta_j\) run over the roots of \(P(T+c_P)\), with multiplicity. Then \(\sum_j\delta_j=0\) and \(|\delta_j|\le R\). For \(|z|\le 1/2\), the power series for \(\log(1-z)\) gives
\[
\big|\log|1-z|+\operatorname{Re}z\big|
\le \sum_{k\ge2}|z|^k/k\le |z|^2.
\]
The first-order terms cancel, so \(|\log(P(s)/x^d)|\le dR^2/x^2\), and the same holds for \(Q(t)\). After dividing the sum by \(d\), we obtain
\[
\varepsilon=\frac{\log N}{d}-\log(xy),\qquad
|\varepsilon|\le R^2(x^{-2}+y^{-2})\le \frac12.
\]
Since \(|e^\varepsilon-1|\le 2|\varepsilon|\) in this range, the center obeys
\[
|N^{1/d}-xy|\le 2R^2(x/y+y/x)\le 4R^2H.
\]
In particular, \(K=d^2xy\) is a positive integer with
\[
|K-\lfloor(d^{2d}N)^{1/d}\rfloor|\le4d^2R^2H+1 .
\tag{1}
\]
No logarithm, exponential or root of a catalogue polynomial needs to be approximated in this step. The floor in (1) is an exact integer root, for example by binary search and integer exponentiation. At most \(8d^2R^2H+3\) positive integers are tested per pair. The number being reconstructed here is not itself an asserted factor.

## 3. Exact elimination and the bit budget

For each pair of degree \(d\) and each \(K\) in (1), form the monic integer polynomials
\[
A(U)=d^dP((U-a_P)/d),\qquad B(U)=d^dQ((U-a_Q)/d).
\]
They are obtained by expanding integer powers of \(U-a_P\) and \(U-a_Q\) with integer multipliers. Form the ordinary integer polynomial
\[
F_K(U)=U^d\big[A(U)B(K/U)-d^{2d}N\big],
\tag{2}
\]
which has degree at most \(2d\). The witness \(u=ds+a_P\) is a positive integer root and \(v=dt+a_Q=K/u\). For \(F_K\ne0\), obtain all integer roots by the rational polynomial factorization theorem of [A. K. Lenstra, H. W. Lenstra Jr. and L. Lovasz (1982), §3](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1982f/art.pdf) and inspect the linear factors. Removing the content of (2) uses an integer gcd only, not factorization of the content.

At a positive root \(u\), test the exact divisibility \(u\mid K\) and the two congruences \(u\equiv a_P\pmod d\), \(v\equiv a_Q\pmod d\) with \(v=K/u\). Check that the resulting values at the two integer arguments are \(>1\) and multiply to \(N\), then return either. Every returned integer is therefore a genuine proper divisor, even if a tested pair does not satisfy the promise. If (2) is identically zero, \(A(U)B(K/U)\) is a nonzero constant in \(\mathbb Q[U,U^{-1}]\), so both factors are units there. The Laurent units are nonzero scalar monomials; monicity and degree force \(A(U)=B(U)=U^d\). In this case test whether \(N\) is an exact \(d\)-th power, returning its root if it is. This covers the real witness: \(P(s)=x^d\) and \(Q(t)=y^d\) are integers, and a rational number with an integer \(d\)-th power is an integer. Thus \(N=(xy)^d\).

For completeness, let \(b\) bound the coefficient bit lengths in the public catalogue. The scaled translates have degree \(d\) and coefficient bits \(O((d+1)(b+\log(d+1)+1))\), by binomial expansion. The integer \(d^{2d}N\) has \(O(L+d\log(d+1))\) bits; each candidate \(K\) has \(O(L+\log(d+1)+\log(R+H+1))\) bits. Multiplying a coefficient by \(K^j\) for \(j\le d\), or adding the \(O((d+1)^2)\) terms in (2), leaves polynomial bit length. The integer roots of a nonzero (2) also have polynomial bit length by the usual coefficient root bound. Thus forming, factoring and checking (2) use polynomial bit time even when \(d\) grows, not just a polynomial number of unit-cost arithmetic operations. The catalogue pairs, near-center inspections, and \(K\) candidates are polynomial in count. All exact tests use numbers of polynomial bit length. This proves the theorem.

## 4. A fixed rough family, with its full input count

Take \(P=Q=T^2+1\). For an integer \(T_0\to\infty\), choose integer arguments
\[
a\in[T_0,5T_0/4),\qquad b\in[7T_0/4,2T_0),\qquad
N=(a^2+1)(b^2+1).
\]
The norm factors in this example can be composite. The ratio is at most 2, but the arguments differ by at least \(T_0/2\); there is no common interval of polylogarithmic length. Put \(k=ab\). Since
\[
N-(k+1)^2=(a-b)^2,\qquad
(k+2)^2-N=4ab+3-a^2-b^2>0,
\]
one even has \(\lfloor\sqrt N\rfloor=k+1\). The known sum of squares and product determine the unordered pair \(\{a,b\}\); the two disjoint intervals fix its ordering. Accordingly the map from the indicated ordered pairs to integers \(N\) is injective.

Here is an unconditional quantitative check that this is not merely the small-factor rule. Fix \(C>0\) and set \(z=(10\log T_0)^C\), with natural logarithms. Let \(\rho(d)\) be the number of square roots of \(-1\) modulo squarefree \(d\). The prime values are \(\rho(2)=1\), \(\rho(p)=2\) for \(p\equiv1\pmod4\), and \(\rho(p)=0\) otherwise. By the Chinese remainder theorem \(\rho\) is multiplicative and \(\rho(d)\le\tau(d)\). For either of the argument intervals, of length \(T_0/4+O(1)\), the number with \(d\mid a^2+1\) is its length times \(\rho(d)/d\), up to \(O(\rho(d))\).

Write \(V(z)=\prod_{p\le z}(1-\rho(p)/p)\). From [Williams, Mertens' theorem for arithmetic progressions, Theorem 1](https://people.math.carleton.ca/~williams/papers/pdf/057.pdf), \(V(z)\sim c_0/\log z\) with \(c_0>0\): away from 2 the ratio \((1-2/p)/(1-1/p)^2\) over \(p\equiv1\pmod4\) has a convergent, positive product. Ordinary inclusion–exclusion truncated above and below by the adjacent Bonferroni bounds is enough at this \(z\). Use adjacent even and odd truncation levels within 2 of \(\log T_0/(3\log z)\), not exceeding that number. Every modulus included is \(\le T_0^{1/3}\), and the aggregate interval-count error is \(O(\sum_{d\le T_0^{1/3}}\tau(d))=O(T_0^{1/3}\log T_0)\). For \(\lambda=\sum_{p\le z}\rho(p)/p\le-\log V(z)=O(\log\log z)\), the omitted absolute Euler product terms at and above level \(j\) have total at most \(\sum_{i\ge j}\lambda^i/i!\). Since \(j\asymp\log T_0/\log\log T_0\), this bound is \(o(1/\log z)\), by the factorial lower bound \(j!\ge(j/e)^j\) and a geometric tail. Each interval therefore supplies \((c_0/4+o(1))T_0/\log z\) arguments for which the polynomial value has no prime divisor \(\le z\). Injectivity gives exactly
\[
(c_0^2/16+o(1))\,T_0^2/(\log z)^2
\]
such products from these intervals. They lie between \(T_0^4\) and \(25T_0^4\); for large \(T_0\) they avoid all primes at most \((\log N)^C\). This translates to an \(\Omega_C(\sqrt X/(\log\log X)^2)\) count below \(X\) by taking \(T_0=\lfloor(X/25)^{1/4}\rfloor\). The count makes no claim that the values are prime.

Conversely, on a binary length block with \(N\le X\) and \(L=O(\log X)\), for each catalogued pair in the far-center case the ratio bound and the proof give \(xy\le 2X^{1/d}\) and hence \(x,y\le(2H)^{1/2}X^{1/(2d)}\). Each is on a translated integer grid. This gives \(O((H+1)X^{1/d})\) possible argument pairs per polynomial pair. In the near-center case both arguments after translation are at most \(2RH\), which gives only polynomially many pairs, even for large degree or large unshifted centers. The catalogue has polynomial size in \(L\). Summing over binary length blocks and using \(d\ge2\) bounds the full promise class by \(O(\sqrt X\,\operatorname{polylog}X)\) integers up to \(X\). In particular the theorem does not demonstrate positive natural density.

## 5. Comparison, and exact finite checks

The integer-root reader uses the published rational polynomial factorization theorem, and the roughness count uses Mertens' product in a fixed progression. The new restricted step here is to locate an independent pair's centered *product* and then recover the values by (2); it is not a new polynomial factorization or sieve theorem. In the same research branch, [two quadratic corrections](factor-bare-n-two-quadratic-corrections/PROOF.md) already recovers a leading product of two independent bases, under a promise that the base product divides \(N\). The present hypothesis is instead access to the public polynomials; it does not require that divisibility. In the rough quadratic example both bases are even while \(N\) is odd, so the actual bases do not meet that premise. [Interior recentering](interior-recentered-prime-values/PROOF.md) addresses all prime divisors with hidden arguments in a common short interval, and can recover a full prime factorization; here there are two independent arguments and only a proper divisor is guaranteed, even for composite values. The two promise types are not claimed to be disjoint for arbitrary alternative witnesses.

For a fixed illustrative integer, \((28^2+1)(46^2+1)=785\cdot2117=1661845\), and both value factors are composite. The exact floor square root is \(1289\) and the base product \(1288\) does not divide the integer. A nonintegral-centroid check uses \(P(T)=T^3+2T^2+2T+1\), \(Q(T)=T^3-T^2+3T+5\) at \(s=8,t=13\): \(N=657\cdot2072=1361304\), \(u=26\), \(v=38\) and \(K=988\). Exact arithmetic checks covered 35 nonmonomial elimination cases, 5 monomial returns, 12 near-center cases, and 116,790 ordered quadratic pairs for the floor and injectivity identities. These are fixed mathematical checks, not evidence of a general algorithm. No runnable factorization tool is included.
