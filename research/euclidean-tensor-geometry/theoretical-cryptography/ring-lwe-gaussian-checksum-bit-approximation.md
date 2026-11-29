# Bit-polynomial Gaussian checksum probabilities at arbitrary widths

A single modular checksum can involve arbitrarily many known noise coordinates. Its alphabet need not be enumerated even when the modulus is binary encoded and some probabilities are far below ordinary floating-point range. The key is to tilt an unwrapped sum to its requested integer value, so that log-concavity certifies adequate mass at the target before narrow components are truncated.

## 1. Model and forward corollary

Let \(X_1,\ldots,X_N\) be independent integer variables with specified probabilities
\[
  \Pr(X_i=j)=Z(s_i,c_i)^{-1}\exp[-\kappa(j-c_i)^2/s_i],\qquad
  Z(s,c)=\sum_{j\in\mathbb Z}\exp[-\kappa(j-c)^2/s],
\]
where \(s_i>0,c_i\) are rational and the common fixed scale \(\kappa\) is one of \(1,\pi,\pi^2\). Put \(X=\sum_i X_i\). For every binary-encoded integer \(h\), there is a deterministic approximation to \(\log\Pr(X=h)\) of additive error \(\varepsilon\), in bit time polynomial in the input lengths, \(N\), and \(\log(1/\varepsilon)\). For every binary-encoded modulus \(q\ge2\) and residue \(r\), there is a deterministic approximation to \(\log\Pr(X\equiv r\bmod q)\) to the same accuracy, in bit time polynomial in those lengths and \(1/\varepsilon\). Negating some \(X_i\) just negates their centers, so signed unit coefficients are allowed. The precision is on log scale and no inverse-variance or numerical-\(q\) dependence is incurred.

For a forward application, let \(C=\ker H\subseteq(\mathbb Z/q)^N\), with a **given** checksum \(H z=\sum_i \epsilon_i z_i\), \(\epsilon_i\in\{-1,0,1\}\), at least one nonzero coefficient. Let the forward law be uniform on the known grid \(C/q\) plus independent wrapped Gaussian errors of arbitrary specified rational heats \(t_i>0\). At a given rational \(y\) write \(q y_i=d_i+u_i\bmod q\) with \(d_i\) the digit and \(u_i\in[0,1)\) the phase, and put \(G(y)=\prod_i f_{q^2t_i}(u_i)\). Then its point density is
\[
       F(y)=q\,G(y)\,\Pr\left(\sum_i\epsilon_i K_i
                                      \equiv H d\bmod q\right),   \tag{1}
\]
where the independent \(K_i\) have the above integer Gaussian law with \(\kappa=\pi^2\), \(s_i=q^2 t_i\), \(c_i=-u_i\). Indeed the conditional noise digits are these \(K_i\bmod q\), by the real periodized Gaussian formula, and uniform grid shifts preserve phases and average uniformly within a checksum fiber. The same computation applies to disjoint declared checksum blocks, with the error budget split across blocks. This includes module-ring charts whose supplied output blocks have a single signed sum relation per coefficient position, e.g. the stipulated output is uniform on the graph of the sum of the other known grid rows. Blocks and numbers of rows can be arbitrarily large. It is a computation for a specified law and a reference point, not an inversion, classifier, posterior maximization, or a claim about general Ring-LWE or a deployed scheme.

## 2. Scalar Gaussian facts and an effective tilt

We record elementary uniform bounds. The mean of the scalar law differs from \(c\) by at most one: its mean is increasing with center (differentiate to get positive variance times \(2\kappa/s\)), is an integer at each integer center by symmetry, and shifts by one when \(c\) does. Its variance is at most \(C(1+s)\) with an absolute \(C\) for the stated \(\kappa\)'s. For \(s\le1\), remove the nearest integer's weight; the other term at offset \(j\) is then at most \(e^{-\kappa(j^2-|j|)/s}\). Summing this bound against squared offsets gives a uniform second moment about the nearest integer. For \(s\ge1\), the mass sum is bounded below by a constant times \(\sqrt s\) by Poisson, while its squared-distance numerator is \(O(s^{3/2})\) by the Gaussian series and integral comparison. This gives the bound about the center.

The log normalizer and the mean are computable to \(P\) binary places in polynomial bit time. For \(s\le1\) subtract the nearest exponent before summing terms as above; the new denominator is at least one, and the bounded-moment tails decay exponentially in the square of the truncation radius. The leading log term is kept separately with polynomial integer-part bit length. For \(s\ge1\), Poisson gives
\[
 Z(s,c)=\sqrt{\pi s/\kappa}\, f_{\pi^2s/\kappa}(c),\qquad
             \mathbb E X_i-c=\frac{s}{2\kappa}
                                 \frac{\partial_c f_{\pi^2s/\kappa}(c)}
                                      {f_{\pi^2s/\kappa}(c)} .
\]
The scalar heat is at least one, so the Fourier tails for the function and its derivative are uniformly exponential and the denominator is bounded away from zero. An extra number of guard bits proportional to the bit length of \(s\) allows for the mean's scalar prefactor, even for huge \(s\). The rational center can be reduced exactly before summing; elementary constants are evaluated with certified error. These same facts apply at arbitrary rational shifted centers encountered below.

Tilting \(X_i\) by \(e^{\kappa u X_i}\) leaves \(s_i\) unchanged and moves its center to \(c_i'=c_i+s_i u/2\). The scalar moment-generating identity is
\[
  \log\mathbb E e^{\kappa u X_i}
       =\kappa(u c_i+s_i u^2/4)+\log Z(s_i,c_i')-\log Z(s_i,c_i).  \tag{2}
\]
Define \(\Psi(u)=\log\mathbb E e^{\kappa u X}-\kappa u h\). Its derivative is \(\kappa(\mathbb E_u X-h)\); its second derivative is the tilted variance times \(\kappa^2\), positive and bounded above by \(C'(N+\sum_i s_i)\) uniformly. If \(R=2(|h-\sum c_i|+N+1)/\sum s_i\), the exact minimizer \(u_*\) lies in \([-R,R]\) by the bound on center-to-mean differences. The bits of \(R\), including when its numerical value is huge, are polynomial.

Find a rational \(u\) with \(0\le\Psi(u)-\Psi(u_*)\le\varepsilon/32\) by bisection with bounded-error mean calls. Use enough accuracy that any ambiguous derivative sign implies derivative magnitude at most \(\varepsilon/[100(1+R)]\). If ambiguity occurs at a midpoint, convexity gives
\(\Psi(u)-\Psi(u_*)\le |\Psi'(u)|\,|u-u_*|\), which is already small. Otherwise exact signs are certified and keep the bracket. A bracket of width \(O(\varepsilon/(1+C'(N+\sum_i s_i)))\) suffices using the second-derivative bound at the minimizer. The number of iterations and the logarithm of the required derivative precision are polynomial in the input bit lengths and \(\log(1/\varepsilon)\). Exact equality of a transcendental derivative is never tested.

## 3. Why narrow terms can now be truncated relatively

Discrete Gaussian sequences are log-concave on the integers, and convolution preserves this property for positive sequences. One elementary proof writes each sequence as a Toeplitz matrix: nonnegative ordered \(2\times2\) minors are precisely the decreasing ratio inequalities. Matrix multiplication corresponds to convolution, and Cauchy–Binet gives nonnegative minors; for these infinite absolutely summable sequences take limits of finite intermediate-index truncations. Thus the piecewise-linear extension of \(\log p(x)\) between consecutive integer values for the tilted sum distribution is concave.

At \(u_*\) the tilted mean is the integer \(h\), so Jensen gives
\[
        \log\Pr_{u_*}(X=h)\ge -H_{u_*}(X)
               \ge -\tfrac12\log(2\pi e(V_0+1/12)),
\]
where \(V_0=C(N+\sum_i s_i)\) is a uniform upper bound on variance. The second bound follows by adding an independent uniform variable of width one: its differential entropy is exactly the discrete entropy, its variance increases by \(1/12\), and the Gaussian maximizes differential entropy at a given variance. The tilt identity makes \(\log\Pr_u(X=h)=\log\Pr(X=h)-\Psi(u)\). Our rational \(u\) therefore has \(\Pr_u(X=h)\ge e^{-B_0}\) for an explicit integer \(B_0=O(1+\log(1+V_0))\), with a sufficiently large absolute constant. This mass may be exponentially small in the bit length, but logarithmic truncation precision is adequate. No assertion that the nearest continuous center already realizes the discrete mean is used.

Split the tilted coordinates into broad and narrow ones. Use a width-squared threshold \(B=C_1\lceil\log_2(N/\varepsilon+2)\rceil\) with \(C_1\) a sufficiently large absolute constant. Two broad tilted distributions at \(s_1,s_2\ge B\) convolve to within uniform multiplicative \(e^{\pm O(\varepsilon/N)}\) of the normalized discrete Gaussian at width square \(s_1+s_2\) and center \(c_1'+c_2'\). Completing squares in the convolution at a given integer image yields an ordinary output Gaussian factor times a scalar period sum with width square \((s_1^{-1}+s_2^{-1})^{-1}\ge B/2\). Poisson makes that period sum constant over every center to the stated relative tolerance; normalization at most doubles the log error. The bounds persist under all further positive convolutions, so the broad coordinates can be represented by one such distribution with cumulative log error at most \(\varepsilon/16\), by the choice of \(C_1\). This is the usual Gaussian smoothing mechanism, not an exact identity of convolutions; compare [Genise–Micciancio–Peikert–Walter](https://web.eecs.umich.edu/~cpeikert/pubs/gaussians.pdf) and [Kairouz–Liu–Steinke](https://proceedings.mlr.press/v139/kairouz21a/kairouz21a-supp.pdf).

For each narrow tilted coordinate keep only offsets of magnitude at most a radius polynomial in \(B,B_0,\log(N/\varepsilon)\) from the closest integer to \(c_i'\). Indeed the same nearest-term bound is at most \(e^{-j^2/(2B)}\) for \(|j|\ge2\). Choose the radius so that each omitted scalar mass is at most \((\varepsilon/100N)e^{-B_0}\); this is possible with the stated polynomial radius by the ordinary one-variable Gaussian tail bound. The absolute omitted mass of the entire convolution is then small relative to \(\Pr_u(X=h)\). The truncated narrow sum is computed on **offsets** by positive finite convolution: the individual nearest integers and their sum have polynomial bit length, even if large, but the offset range is polynomial in \(N\) and the truncation radius. If broad components are present, multiply each offset mass by the single broad substitute at the corresponding remaining integer. Otherwise take the required offset entry. The retained answer is positive by the relative truncation bound, and sums can be evaluated in log scale. Undo the tilt by adding \(\Psi(u)\) to the approximate tilted log probability, computing (2) with enough guard bits for its cancellations. All ranges in this procedure are polynomial in the input and logarithmic accuracy. This proves the first theorem.

## 4. Periodizing without visiting every possible lift

We give the additional reasoning needed for binary-encoded \(q\). First get a rational \(A>0\) with \(\Pr(X=r)\ge e^{-A}\): take any one explicitly specified summand configuration adding to the integer representative \(r\) (e.g. nearest integers to all centers but the first, then assign the first coordinate to make the total). Its product log probability is evaluable by the scalar formulas. Its magnitude and the logarithmic moment-generating functions at tilts \(u=\pm1\) may be large, but each has integer-part bit length polynomial in the inputs. By the exponential Markov inequality choose a binary-encoded integer \(T\ge |r|\) with
\[
           \Pr(|X|>T)\le (\varepsilon/32)e^{-A}.
\]
For example use a rational upper bound on the two log moment-generating functions from (2), add \(A+\lceil\log_2(128/\varepsilon)\rceil+2\), and round up, taking \(T\ge|r|\); since \(\kappa\ge1\), the fixed tilts suffice. Thus it remains to sum a finite sequence on \(h_j=r+jq\in[-T,T]\), with at most negligible relative tail loss. It has \(M\ge1\) entries and \(\log M\) is polynomial even when \(M\) is exponential.

After reindexing \(j=0,\ldots,M-1\), write \(\ell_j=\log\Pr(X=h_j)\). This sequence is concave because it is an arithmetic subsequence of the positive log-concave mass. An approximately determined maximum does not require exact log comparisons. Set \(\delta=\varepsilon/100\), \(\eta=\delta/(M+1)\), and use binary search on the decreasing forward differences \(\ell_{j+1}-\ell_j\), using calls with log error at most \(\eta/4\) to the first theorem. It returns a split \(j_0\) such that the actual differences are at least \(-\eta\) before it and at most \(\eta\) after it, treating endpoints or singleton sequences in the obvious way. For the bracketing assertion, each evaluated index's sign is correct up to \(\eta/2\) and exact monotonicity extends the inequality to its side. Introduce the analytically defined correction
\[
                         \ell'_j=\ell_j-\eta|j-j_0|.
\]
It is truly nondecreasing to \(j_0\) and nonincreasing after it, and differs from the original by at most \(\delta\). The maximum at \(j_0\) is located without enumerating lifts.

Now the costs \(\ell'_{j_0}-\ell'_j\) are nonnegative and monotone on each side. Locate a cutoff at \(L=\lceil\log_2(128 M/\varepsilon)\rceil\) and each cost level of spacing \(\delta\) below it by binary search with additive error \(\delta/32\) in the cost evaluation. As in the [fixed-latent grid contraction](ring-lwe-fixed-latent-grid-contraction.md), uncertain sign comparisons still give lower/upper brackets with that margin because the true costs are monotone. Discarded terms have cost at least \(L-\delta/32\), so their total is small relative to the largest term. Within each retained group the true cost differs by at most \(2\delta\) from a representative value, since otherwise some level with a full precision margin would split it. Count the group's indices by endpoint subtraction. Count \(j_0\) only once. Use the known largest log value plus a log-sum-exp of these \(O(L/\delta)\) groups, weighting by their integer counts. This gives the desired additive log estimate after the initial tail and the \(O(\delta)\) drift of the logs are restored. Crucially, the accurate calls of precision \(\eta/4\) cost only polynomially in \(\log M+\log(1/\varepsilon)\) by the first theorem; there is no iteration over \(M\) or \(q\).

The argument combines standard scalar Gaussian identities, discrete log-concavity, positive finite convolution, and certified tilt/period summation. It extends the repository's [discrete Gaussian convolution analysis](discrete-gaussian-convolution-residues.md), which describes the structural discrepancy from a single wider law, by handling unequal arbitrarily small and large widths and giving a bit-polynomial point calculation for this supplied one-checksum model. The coefficient restriction to signed units matters: scaling individual integers by arbitrary integers can create holes in their supports and invalidate log-concavity on the common unit grid. Multiple generally overlapping checksum rows, unknown inputs, and the standard computational problems are outside this statement.

The companion `verify_ring_lwe_gaussian_checksum.py` uses Python 3 and mpmath to check synthetic tilt identities, central-mass inequalities, broad-width relative bounds, rational periodic cost binning, and the phase/digit identity by direct grid averaging. These are regression checks, not substitutes for the uniform bounds above.
