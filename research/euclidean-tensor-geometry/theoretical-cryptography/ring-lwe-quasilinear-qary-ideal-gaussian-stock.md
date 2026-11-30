# Quasilinear fresh Gaussian stock on supplied dyadic q-ary ideals

The classical PRSD comparison needs fresh Gaussian draws on a given ideal at specified canonical widths. A Hermite basis already gives polynomial-time draws on dyadic q-ary ideals, but a dense basis computation need not be repeated in the metric of each requested ellipse. A finite residue generator and the orthogonal power lattice give a different arithmetic cost: after exact public preprocessing, the work of one fresh draw is quasilinear in the field dimension, times a polynomial in the required scalar bit precision. This holds for nonprincipal as well as principal input ideals in the stated class.

## 1. Statement and the original stock interface

Let \(n\) be a power of two, \(K=\mathbb Q(\zeta_{2n})\), \(R=\mathbb Z[\zeta_{2n}]\), and \(I=tJ\) with known \(t\in\mathbb Q_{>0}\) and a supplied full integral \(R\)-ideal \(J\subseteq R\). The input includes an exact additive basis for \(J\). Let
\[
                 g=\exp(R/J),\qquad L_0=tgR\subseteq I .
\]
These are public mathematical data; \(gR\subseteq J\). A rational rescaling specified by an input ideal basis can alternatively be prepared by clearing the common denominators and dividing by the gcd of the resulting coefficients. Use the canonical Euclidean metric counting both conjugate embeddings, with orthonormal real coordinates at every place.

Suppose a supplied spherical baseline \(s_0>0\) satisfies \(s_0\ge\eta_\epsilon(L_0)\) for \(0<\epsilon\le1/8\). Here \(\eta_\epsilon(L)\) uses the sum over nonzero points of the Euclidean dual. The value \(\eta_\epsilon(L_0)\) need not be computed. At each draw request, give a prescribed center \(c\) and the desired width-square matrix \(S\), diagonal in the orthonormal canonical place coordinates with equal width within a complex place, and with \(S\succeq s_0^2 I_n\). Centers may be supplied in power coordinates or canonical coordinates. The target is the probability on \(I\)
\[
 p_{S,c}(x)\ \propto\ \exp[-\pi\langle x-c,S^{-1}(x-c)\rangle].      \tag{1}
\]
Input and output may use power coordinates. Upper magnitude and positive lower-baseline bounds are given by binary powers; the scalar inputs can be rational or polynomial-bit-computable with those bounds.

**Theorem.** There is polynomial-bit preprocessing on \((K,I)\), independent of the requested centers, widths and precision, after which a fresh draw from (1) within TV \(2^{-P}\) costs
\[
              \widetilde O\!\bigl(n\,\operatorname{poly}(P+B+\log(n+2))\bigr)
                                                                        \tag{2}
\]
bit time, for rational or already rounded scalar inputs with at most \(B\) bits each. Choose \(B\) also to bound the absolute binary logarithms of the supplied positive baseline and scale and the positive upper magnitude bounds for the widths and centers. Include \(\log(g+1)\) and the bit size of \(t\) in \(B\). For bit-computable scalars add their cost of evaluation at the stated polynomial guard precision. The tilde allows FFT and integer- and polynomial-multiplication logarithms. No numerical width, inverse width, or condition-number factor is charged. More explicitly the online calculation uses \(O(P+1)\) capped outer attempts, each with one modular negacyclic product, at most one normalized Fourier transform of a canonical Gaussian perturbation, and \(n\) independent scalar integer-Gaussian proposals with one product acceptance test. A supplied canonical center uses a further transform if it varies by request. Sorting or traversing a dense ideal-wide matrix is not part of a draw.

In the [PRSD, Definition 6.4 and Lemma 6.6](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf) interface the supplied radius is \(s_0\ge\sqrt 2\,q\,\eta_\epsilon(I)\). Since \(I\subseteq tR\), dual inclusion gives \(\eta_\epsilon(I)\ge\eta_\epsilon(tR)\), while \(\eta_\epsilon(tgR)=g\eta_\epsilon(tR)\). Thus the theorem covers this same given radius whenever \(g\le\sqrt2\,q\), in particular every supplied dyadic \(qR\subseteq J\subseteq R\). The entire family of prescribed one-place widenings in Definition 6.4 is diagonal of the required sort. No increased radius is needed when \(P\) exceeds \(\log_2(1/\epsilon)\). The output properties hold conditional on any previous history if a requested center and widths are fixed before drawing fresh random coins; this does not recycle the same lattice sample as independent stock.

This changes the classical generation cost on the specified ideal class. It does not cover a general fractional ideal of arbitrary exponent at the same radius, does not find a short ideal generator, and does not remove a decision oracle or the quantum step of the source proof. All centers here are supplied deterministic inputs of known forward distributions, not offsets to recover.

## 2. Uniform cosets using one known ring element

Compute \(g\) from the additive Smith invariant factors, or from the common denominator of the inverse of the supplied integral basis. When \(g=1\), the quotient \(C=J/gR\) is zero. Otherwise put \(A=R/gR\). This is a finite principal ideal ring: prime-ideal factorization in the proof gives a product of quotients of discrete valuation rings, each of which has a principal ideal chain. This fact does not require carrying out that factorization. The given \(C\) is an \(A\)-ideal, hence cyclic as an explicitly supplied \(A\)-module. In deterministic polynomial bit time compute one generator \(\gamma\in C\) and an exact check of its generated additive image; the known intrinsic finite-ring cyclic-generation result applies. The finite ring multiplication table and the action on \(C\) can be formed in polynomial time from the supplied power coordinates and additive bases. Their size is only a preprocessing cost. Store \(g,\gamma,t\) in power coordinates, not the dense table.

Draw \(U\) uniformly from \(A\) using independently uniform integer coefficients modulo \(g\), and compute
\[
                               j=\gamma U\bmod gR .                \tag{3}
\]
Each \(j\in C\) has the same number of additive preimages because multiplication by \(\gamma\) is a surjective additive homomorphism onto \(C\). Use the representative with coefficients in \(0,\ldots,g-1\). It is an element of \(J\), since \(gR\subseteq J\). Formula (3) is one negacyclic modular convolution, of bit cost \(\widetilde O(n\log(g+1))\) via coefficient packing and integer multiplication. It neither assumes that the image digits are independent nor needs a common invertible pivot. This quotient generator is not a generator of the fractional ideal \(I\) over \(R\).

## 3. Exact positive generation by a Gaussian addition and one acceptance

Take \(j\) as above, and independently draw a continuous Euclidean Gaussian \(V\) with covariance \((S-s_0^2 I_n)/(2\pi)\), using zero in any degenerate direction. Put \(d=c+V\). Conditional on these draws, sample
\[
       X \in t j+L_0\quad\hbox{with weights }\quad
                         e^{-\pi\|X-d\|^2/s_0^2}.
\]
This consists of independent scalar integer Gaussian draws. In fact the canonical power vectors \(\zeta_{2n}^i\) are orthogonal of squared length \(n\), so the axes of \(L_0\) all have spacing \(h=tg\sqrt n\), and the common scalar width is \(\sigma=s_0/h\). If \(v_i\) is the scalar coefficient of \(d\), in units of \(h\) on these axes, the integer center is \(v_i-j_i/g\). The output in ordinary field coordinates is \(t\sum_i(j_i+g k_i)\zeta_{2n}^i\) for the sampled integers \(k_i\). Define
\[
 Z(d,j)=\sum_{x\in t j+L_0}e^{-\pi\|x-d\|^2/s_0^2},\qquad
                  Z_0=\sum_{x\in L_0}e^{-\pi\|x\|^2/s_0^2}.
\]
Accept \(X\) with probability \(Z(d,j)/Z_0\). For every translate the centered mass is maximal at a lattice point by Poisson summation, so this is a probability. The smoothing hypothesis gives the pointwise bound
\[
                       Z(d,j)/Z_0\ \ge\ (1-\epsilon)/(1+\epsilon).
                                                                        \tag{4}
\]
In scalar form the ratio is a product of
\(\Theta_\sigma(v_i-j_i/g)/\Theta_\sigma(0)\), where
\(\Theta_\sigma(u)=\sum_{k\in\mathbb Z}e^{-\pi(k-u)^2/\sigma^2}\).
Every factor belongs to \((0,1]\); independent Bernoulli tests with these probabilities implement the product without explicit long products.

To verify the accepted law, multiply the conditional proposal at \(X=x\) by its acceptance probability; the possibly center-dependent \(Z(d,j)\) cancels. There is one coset for each \(x\in I\), all cosets have identical prior probability, and \(V\) was independent of the coset. The unnormalized accepted mass at \(x\) is therefore proportional to
\[
                  \mathbb E_V e^{-\pi\|x-c-V\|^2/s_0^2}.
\]
The continuous Gaussian convolution identity makes this
\(s_0^n(\det S)^{-1/2}e^{-\pi\langle x-c,S^{-1}(x-c)\rangle}\).
The identity holds also if \(S-s_0^2I_n\) is singular, by independent normal components or continuity. Thus the ideal real-arithmetic accepted law is **exact**. The smoothing error was used for time only, not to compare the output to the target. No sampler for \(D_{I,s_0}\), or for any unknown shifted law on \(I\), is supplied.

## 4. Finite bits and the dimension factor in (2)

All computations here are on the disclosed ideal, frequencies and centers. In canonical coordinates \(V\) uses \(n\) independent standard real normal inputs scaled by \(\sqrt{(S_i-s_0^2)/(2\pi)}\); conjugate-pair entries are grouped in the usual orthonormal real chart. The real-linear transform to normalized power coordinates is the odd-root discrete Fourier transform with a unitary normalization, which has a radix-two FFT. It costs \(O(n\log(n+2))\) real arithmetic operations including the powers of the root needed for twiddles. Guard precision polynomial in \(P+B+\log(n+2)\) suffices: on bounded standard-normal ranges all operands have bounded binary magnitude, the \(O(\log n)\) levels have amplification at most polynomial in \(n\), and \(|\sqrt x-\sqrt y|\le\sqrt{|x-y|}\) for nonnegative reals handles widths arbitrarily near equality. Clamp approximations of the nonnegative variance increase at zero. Approximating a supplied center in either chart has the same bit accounting. This step never performs \(n\)-by-\(n\) dense linear algebra for a new requested shape.

For clarity, the scalar sampling and correction can both use elementary high-bit arithmetic. The hypothesis on \(L_0\) implies \(\sigma\ge1/2\) from the two opposite dual vectors along any one axis (in fact it implies \(\pi\sigma^2\ge\log(2/\epsilon)\)). At scalar center \(a\), one exact-real proposal for the integer sample is to round \(Y\sim N(a,\sigma^2/\pi)\) to the nearest integer. Its mass \(\pi_a(k)\) satisfies
\[
 \pi_a(k)\ \ge\ (\sqrt 2\,\sigma)^{-1}e^{-\pi/(4\sigma^2)}
                                  e^{-\pi(k-a)^2/\sigma^2}.
\]
Indeed the density throughout the length-one cell is bounded below by its value at distance \(|k-a|+1/2\), and \((|k-a|+1/2)^2/2\le (k-a)^2+1/4\). An absolute constant \(C\) covers all \(\sigma\ge1/2\), so accepting with probability \(e^{-\pi(k-a)^2/\sigma^2}/(C\sigma\pi_a(k))\) is valid and exact. Its mean is \(\Theta_\sigma(a)/(C\sigma)\), bounded below uniformly for \(\sigma\ge1/2\): for \(\sigma\le1\) retain the nearest term and for \(\sigma\ge1\) count the integers at distance at most \(\sigma\). This gives a constant-acceptance scalar subroutine; there is no enumeration of \(O(\sigma)\) values. The \(\Theta_\sigma\) ratios in the outer acceptance can be evaluated via
\[
 \Theta_\sigma(a)/\sigma
       =1+2\sum_{j\ge1}e^{-\pi\sigma^2j^2}\cos(2\pi j a),
\]
with uniform Gaussian tail; the ratios and the proposal probabilities use only finite-precision elementary functions and one-dimensional Gaussian integrals.

Here is one explicit way to turn these ideal coins into capped algorithms of the stated scalar bit cost. Let \(P'=C_1(P+\log_2(n+2)+\log_2(P+2)+1)\) for a sufficiently large absolute \(C_1\). Cap outer attempts at \(O(P+1)\) and each scalar proposal loop at \(O(P')\). The uniform coefficients modulo \(g\) can likewise use \(O(P')\) trials of ordinary fair-bit integer rejection per coefficient, failing the corresponding branch on a timeout. The combined timeout probability is below \(2^{-P-4}\) for the exact arithmetic version, by (4), the scalar lower bound, and a union bound. Restrict each standard-normal input to \(O(\sqrt{P'})\) outside a joint exceptional probability \(<2^{-P-4}\). Uniform bits and normal CDF inversion or the Box–Muller formula generate dyadic approximations coupled to those real normals, with polynomial guard bits; endpoint cases of the uniforms can be excluded with the same small budget. On the retained range, any nonzero needed scalar proposal probability has a lower bound \(2^{-O(P'+B)}\) from the cell lower bound above. Its CDF difference can be evaluated by integrating the exponential Taylor polynomial on the bounded standardized range with polynomial degree and precision, or by computing both CDFs to the corresponding guarded absolute error. Thus the ratio is computable to enough precision without assuming a library call certifies a very small difference. Scalar rounding changes only in a small neighborhood of a half-integer; the periodized proposal normal density there is bounded by an absolute constant since \(\sigma\ge1/2\). This controls all rounding boundaries without paying for the number of cells numerically.

Finally the conditional scalar integer Gaussian law and the outer coins are stable under the small changes of their center and of \(\log\sigma\) used above. Uniformly for \(\sigma\ge1/2\), centered moments of order 1 and 2 about \(a\) are \(O(\sigma)\) and \(O(\sigma^2)\), by comparing the integer Gaussian tails to integrals and using the same lower bound on \(\Theta_\sigma(a)\). Differentiating the normalized scalar probabilities, their \(L^1\) derivatives in \(a\) and in \(\log\sigma\) are \(O(1/\sigma)\) and \(O(1)\). Differentiating the log theta ratio gives the corresponding bounds for each Bernoulli coin. Slight rationalization can use any fixed lower guard such as \(\sigma\ge 2/5\), where the same estimates hold. The remaining arithmetic errors in the computed proposals and coins are coupled by using the same uniform bits after the certified rounding, with polynomial input precision as above. Choose the individual guards so that all these discrepancies together are \(<2^{-P-3}\) over the polynomially many capped draws. A fixed output on the union of exceptional or timeout branches yields the claimed TV bound. The loops and FFT arithmetic are quasilinear in \(n\) times the polynomial scalar work, and all rounded output coefficients have the stated polynomial bit lengths.

## 5. Literature and scope

[Peikert, *An Efficient and Parallel Gaussian Sampler for Lattices*, §3](https://sites.cc.gatech.edu/fac/cpeikert/pubs/pargauss.pdf) introduced the continuous perturbation plus discrete scalar sampling approach. [Espitau–Wallet–Yu, ePrint 2023/1654](https://eprint.iacr.org/2023/1654) already give the finite-index coset extension with a uniform quotient proposal (Algorithm 2 and Corollary 1), and use FFT-domain diagonal perturbations and quasilinear ring kernels (§3.4.3 and their subsequent cyclotomic discussion). Their general domain extension is stated with statistical error tied to the smoothing budget. The positive lift, rejection correction, and FFT by themselves are not new lattice principles. [Ciocănea-Teodorescu, Theorem 1.3](https://arxiv.org/abs/1512.08365) gives general explicit-ring cyclic generation. The increment here is the combination of an offline *finite quotient* generator, the exact positive correction and canonical FFT with a per-draw bit account for **all supplied dyadic q-ary ideals** at the same declared PRSD baseline, including variable place widenings and arbitrary requested error independent of that baseline's smoothing budget.

The earlier [q-ary interface](ring-lwe-qary-ideal-gaussian-interface.md) already removes the sample-only assumption on this class using sequential Hermite/Gram–Schmidt or exact rejection; it does not assert the quasilinear online construction. This note makes an online complexity improvement relative to that dense-metric route, not a claim about optimized implementations or a new width bound. Nor does it change the earlier [bank of available Gaussian types](ring-lwe-prsd-coarse-type-stock-bank.md) or require reuse of an already opened trial. This computation itself only generates the prescribed stock and contains no recovery step.

The companion checker exercises finite residue fibers, orthogonality and cosine normalizations, and independent toy comparisons of the continuous convolution and acceptance formulas. It is not a production sampler or proof of the bit bound.
