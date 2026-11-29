# Bit-polynomial forward densities after a declared torus projection

For a fully supplied Gaussian-smoothed ring forward law, a fixed-dimensional integer torus observable admits deterministic evaluation of its **log density** to \(P\) bits for every binary-encoded modulus, covariance and phase. The complexity is actually governed by the dimension remaining after a provably broad prefix has been integrated out; the ambient observable need not be fixed if this remaining dimension is fixed. There is no numerical condition-number bound. The main estimate is a relative Gaussian-tail bound uniform even when the log density has very large magnitude.

## 1. Statement and exact reduction

Let \(q\ge2\), let \(R=(\mathbb Z/q)[X]/(X^n+1)\), and let \(A\in R^{\ell\times k}\) be supplied. As a map on coefficient groups this is a supplied linear map \(A_{\rm coef}\) from \((\mathbb Z/q)^{kn}\) to \((\mathbb Z/q)^{N}\), \(N=\ell n\). Let \(S\) have the stipulated uniform source law and let
\[
                        Y=A_{\rm coef}S/q+E\pmod{\mathbb Z^N},
\]
where the known wrapped Gaussian \(E\) has integer-frequency Fourier coefficients \(e^{-v^{\mathsf T} T v}\) for a supplied rational positive-definite \(T\). A diagonal \(T\), including equal widths, gives the usual product coefficient form. No distributional assumption is needed on the already supplied \(A\).

Let \(D\in\mathbb Z^{r\times N}\) have full row rank and be prescribed as part of the model, and let \(y\in\mathbb Q^r/\mathbb Z^r\) be an arbitrary specified argument for the density of \(DY\bmod\mathbb Z^r\). For an integer \(P\ge1\), there is an algorithm returning a rational number within \(2^{-P}\) of the log of that density. Its bit complexity is
\[
        2^{O(d^2)}\big(2+P+\log(r+1)\big)^{O(d)}
               \operatorname{poly}(\text{binary input length}+P),             \tag{1}
\]
where \(d\le r\) is the tail dimension defined by the Gram–Schmidt cutoff below. In particular for each fixed \(r\) it is bit-polynomial, uniformly in all positive covariance eigenvalues, and it remains polynomial for unbounded \(r\) if the computed \(d\) stays bounded. The bit time includes computing the cutoff and the image lattice. It does not require factoring \(q\), enumerating residue images, or solving an inference problem.

Indeed, \(D E\) is wrapped Gaussian with Fourier parameter \(C=D T D^{\mathsf T}\succ0\); its coefficients are obtained by using \(D^{\mathsf T}v\) as a frequency before projection. The uniform input image is uniform on the subgroup \(H=\operatorname{im}(D A_{\rm coef}\bmod q)\) of \((\mathbb Z/q)^r\). Lift this to the rational lattice
\[
             \Lambda=q^{-1}(q\mathbb Z^r+
                              D A_{\rm coef}\mathbb Z^{kn}).
\]
A [Hermite normal form](https://doi.org/10.1137/0208040) of the displayed integer generators gives a basis in polynomial bit time, and \([\Lambda:\mathbb Z^r]=|H|\) follows by quotienting; it is also \(1/\det\Lambda\). By unwrapping the scalar heat kernel, or taking its Fourier transform, the density in question is exactly
\[
         \frac{\pi^{r/2}}{|H|\sqrt{\det C}}
                        \sum_{x\in\Lambda} e^{-\pi^2 (x-y)^{\mathsf T} C^{-1}(x-y)}. \tag{2}
\]
The Gaussian normalizing constant is for a Euclidean covariance \(C/(2\pi^2)\); the outer density is with respect to the unit-volume torus. This identity applies more generally to any fully given finite-grid subgroup followed by a known wrapped Gaussian. The rest is a standalone positive lattice-sum argument.

## 2. Partial Poisson elimination with a uniform relative error

Take a size-reduced [LLL basis](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1982f/art.pdf) \(b_1,\ldots,b_r\) for \(\Lambda\) in the rational metric \(M=C^{-1}\), with the standard parameter \(3/4\). Exact LLL on a rational Gram matrix takes polynomial bit time: clearing denominators gives an integer Gram matrix, and the usual leading-Gram-determinant potential, rational Gram–Schmidt, and size-reduction bounds apply. Denote the squared rational Gram–Schmidt lengths by \(a_i\). In particular,
\[
                      a_{i+1}\ge a_i/2 .                                    \tag{3}
\]
In the expansion of the squared distance in this basis, the \(i\)-th term is \(a_i(z_i-\xi_i(z_{i+1},\ldots,z_r))^2\), with an explicit rational affine center. This triangular form follows by orthogonal projection onto the \(i\)-th Gram–Schmidt vector; later terms never depend on earlier integer coefficients.

Set \(B=P+\lceil\log_2(r+1)\rceil+12\). Let the broad prefix comprise all initial directions with \(a_i\le 1/B\), stopping at the first violation, and let \(d\) be the number of remaining directions. For each fixed choice of later coefficients, positive integer summation in a broad direction gives, by the scalar Poisson identity,
\[
 \sum_{z\in\mathbb Z}e^{-\pi^2 a(z-\xi)^2}
      =(\pi a)^{-1/2}\left(1+2\sum_{h\ge1}e^{-h^2/a}\cos(2\pi h\xi)\right).
\]
The parenthesis differs from one by at most \(4e^{-1/a}\le4\,2^{-B}\), uniformly in \(\xi\). We may therefore replace this inner sum by the constant \((\pi a)^{-1/2}\), with log error at most \(8\,2^{-B}\). Replace the entire broad prefix one at a time. Since all still-unsummed weights are nonnegative, the multiplicative bounds are preserved, and the total log error is less than \(2^{-P-4}\). This leaves the product of explicit constants times the analogous theta sum on the orthogonal projection of the last \(d\) basis vectors, at the projected target. The projected Gram matrix, Gram–Schmidt lengths and coordinate centers are rational input data of polynomial bit size. If \(d=0\) there is no tail sum. Otherwise, by (3) and the first violation of the cutoff,
\[
                 \min_{i\ {\rm in\ tail}}a_i\ \ge\ 2^{-d}/B .               \tag{4}
\]
This is a bound on lengths on the tail lattice, not on the full precision matrix eigenvalues; an anisotropy of exponential numerical size has not entered the complexity.

## 3. The positive tail normalized at its minimum

In this section all vectors and norms are in the projected \(d\)-dimensional space. Write \(V(x)=\|x-y\|_M^2\), \(m=\min_{x\in\Lambda'} V(x)\), where \(\Lambda'\) is the projected tail lattice, and set \(\lambda_0=2^{-d}/\sqrt B\). Every nonzero lattice vector has norm at least \(\lambda_0\): inspect the highest-index nonzero integer coefficient in its Gram–Schmidt expansion and use (4).

The absolute distance \(m\) can be exponentially large in the binary size of the matrix. It must not set an enumeration radius. Instead, if \(x,x'\) are in the same class modulo \(2\Lambda'\) and both have \(V\le m+L\), their midpoint is a lattice point and
\[
               m\le V((x+x')/2)=\tfrac12(V(x)+V(x'))
                                          -\tfrac14\|x-x'\|_M^2.
\]
Thus these points are mutually within distance \(2\sqrt L\). Each of the at most \(2^d\) parity classes has a packing bound after choosing any one such point as center. In particular
\[
            \#\{x:V(x)\le m+L\}
                        \le 2^d(1+4\sqrt L/\lambda_0)^d .                    \tag{5}
\]
This is an excess-energy bound independent of the position of \(y\) and of \(m\). For \(L\ge0\) the right side is at most \(K e^{L/4}\) with
\[
                      \log K=O(d^2+d\log(B+d+2)).
\]
For example use \(1+4\sqrt L/\lambda_0\le(1+4/\lambda_0)\sqrt{2(L+1)}\) and \((L+1)^{d/2}\le(2d+1)^{d/2}e^{L/4+1/4}\), the latter by maximizing the logarithmic difference in \(L\). It follows by grouping into unit-width energy shells that the discarded sum after extracting the largest term \(e^{-\pi^2 m}\) is at most
\[
            O(K e^{-(\pi^2-1/4)L_0})\ \le\ 2^{-P-4}
\]
at an explicit integer \(L_0=O(P+d^2+d\log(B+d+2))\), with a sufficiently large absolute constant in its choice. The retained normalized sum is at least one, so this is also a log error bound. In particular the difficulty is not the number of integer points far from \(y\) in some original coordinate; it is the number of unresolved narrow directions.

## 4. Certified finite calculation and its bit size

We describe nearest points only in the **given** projected lattice to normalize the positive sum. The following elementary bounded-coordinate enumeration handles them even for rational metric and center. With later integer coordinates fixed, any minimizing choice of a prefix of length \(i\) must have
\[
                   |z_i-\xi_i|
                   \le \frac{\sqrt{\sum_{j\le i}a_j}}{2\sqrt{a_i}}
                   <2^{i/2}.
\]
In fact the sequential nearest-integer choices from index \(i\) down give a feasible prefix cost at most \(\frac14\sum_{j\le i}a_j\), and a minimizing prefix cannot have an \(i\)-th single term larger than that. The last inequality uses (3). Thus reverse-recursive enumeration of at most \(2^{O(d^2)}\) integer prefixes, with exact rational distance comparisons, finds a minimizer, allowing ties. The same argument applies to any parity coset \(x_0+2\Lambda'\): double the basis vectors and shift the known target. Compute one minimum \(x_\gamma\) per coset and take the smallest of their rational energies to get \(m\).

For a coset whose minimum has \(V(x_\gamma)>m+L_0\), no enumeration is needed. Otherwise every retained point in that coset differs from \(x_\gamma\) by an element of \(2\Lambda'\) of norm at most \(2\sqrt{L_0}\), by the midpoint inequality. Enumerate these **offsets centered at zero** in the triangular Gram–Schmidt form, by running the integer index from last to first and using the remaining radius to bound the next interval. Each interval has at most \(O(1+\sqrt{L_0}/\lambda_0)\) integers, irrespective of its rational center. Conservative rational endpoints followed by exact squared-length filtering give the same bound up to a constant and avoid an exact comparison with an irrational square root. Deduplicate by keeping the parity classification. Filter the candidates at their exact rational \(V\le m+L_0\). The resulting cost is
\[
                       2^{O(d^2)}(2+B+L_0)^{O(d)}
\]
visits times a polynomial in binary input lengths. Coefficient sizes at every visit have polynomial bit length: the centers are rational triangular affine forms in later coefficients, and (for the closest-point stage) the additional integer offsets around each center have only \(O(d)\) bits; at the offset stage the radii and denominators have bit lengths polynomial in \(d,P\). The explicit enumeration, rather than numerical precision dependent on absolute distance, is what ensures these costs.

For every retained point evaluate \(\exp[-\pi^2(V(x)-m)]\) with enough guard bits to sum the indicated number of positive terms to absolute precision \(O(2^{-P})\). Its input exponent is bounded in magnitude by \(\pi^2 L_0\); the sum is at least one. Add its logarithm to \(-\pi^2m\), the broad constants, and the normalizing logarithm in (2). The rational \(m\) itself has polynomial bit length even if its magnitude is large, so multiplying it by \(\pi^2\) requires only its integer-bit size as extra precision for \(\pi\). The needed exponentials, logarithms and constant evaluations use standard convergent series with range reduction. The displayed analytic cutoffs already contribute less than \(2^{-P-3}\); with the remaining error budget allotted among the finitely many numerical terms, all errors sum to at most \(2^{-P}\). This proves (1).

## Relation to other forward evaluations

[Deconinck–Heil–Bobenko–van Hoeij–Schmies](https://arxiv.org/abs/nlin/0206009) give rigorous theta ellipsoid sums, and [Elkies–Kieffer](https://arxiv.org/abs/2505.22382) much faster arbitrary-precision theta algorithms on reduced input. We do not claim to originate computational theta functions or improve general complex theta evaluation. Here positivity permits a simpler multiplicative elimination of a whole broad prefix, and the parity midpoint bound gives a radius for **relative** truncation independent of the magnitude of the density at the supplied phase. In contrast to the repository's [low-rank perturbation of a high-dimensional theta precision matrix](low-rank-shifted-theta-frontier.md), the dimension here is that of an actual projected lattice Gaussian (or its residual after summation), not rank of an additive algebraic perturbation. No bounded-width graph is needed. The [declared linear rank criterion](ring-lwe-forward-modal-rank-certificate.md) gives exact collapse to a full uniform image in favorable cases; the projection formula (2) and the positive evaluator also apply to every nonuniform image subgroup and every covariance at fixed residual dimension. They do not apply an inverse transformation to observed data or imply a polynomial-time solution for general standard Ring-LWE.
