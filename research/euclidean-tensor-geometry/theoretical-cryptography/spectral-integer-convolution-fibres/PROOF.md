# Spectral rank, exact integer convolution fibres, and shortest ambiguity

Fix a tap length \(d+1\) and input and output dimensions \(s,r\ge1\). The taps \(A_j\) are \(r\times s\) real matrices (integer matrices in the algorithmic statements). Set
\[
 A(z)=\sum_{j=0}^d A_j z^j,\qquad (A*x)_t=\sum_{j=0}^d A_jx_{t-j}.
\]
All sequences have finite support and are extended by zero. The norm \(\|x\|_\infty\) is the largest absolute scalar entry over all times and components. A word supported on \(\{0,\ldots,n-1\}\) has **all** output times \(0,\ldots,n+d-1\) present, including the terminal \(d\) constraints. This paper studies mathematical convolutions and integer points; nothing is assumed about a cryptographic scheme, key, deployment, or recovery target.

The first question is the smallest output norm among nonzero finite integer words:
\[
             h(A)=\min_{x\ne 0,\ x_t\in\mathbb Z^s}\|A*x\|_\infty.        \tag{1}
\]
The second is the exact size, and if desired lexicographically least member, of a *specified finite fibre*: fix the input length \(n\) and give a finite rational interval for every scalar output coordinate. Optionally also give rational intervals for individual input coordinates. Count the integer input words satisfying all the intervals. Rational intervals have finite endpoints, all bounds are explicit, and integer arithmetic uses binary representations.

**Theorem 1 (strictly stable case).** Suppose \(A(z)\) has full column rank for \(|z|=1\) and let
\[
                           g=\min_{|z|=1}\sigma_{\min}(A(z))>0 .
\]
There is an effectively absolute constant \(C_{r,s,d}\) depending only on the dimensions and tap length such that, for every finite real or complex sequence,
\[
                        \|x\|_\infty\le (C_{r,s,d}/g)\|A*x\|_\infty.     \tag{2}
\]
For integer taps of maximum entry magnitude \(H>0\), \(h(A)\) and a shortest witness attaining it are exactly computable. With any certified rational \(0<\underline g\le g\) the bit time is polynomial in the binary input length and \(1+H/\underline g\) when \(r,s,d\) are fixed. For a length \(n\) fibre with maximum output interval width \(W\), its exact count and lexicographically first member are computable in bit time polynomial in \(n\), the binary input length, and \(1+W/\underline g\). Hence these are bit-polynomial in the input at fixed normalized margin \(g/H\) and fixed normalized width \(W/H\); for (1) no observation width is needed. A positive rational lower bound \(\underline g\) comparable to \(g\) can be found by fixed-degree algebraic tests.

**Theorem 2 (the isolated-zero alternatives).** Suppose \(A(z)\) has full column rank over \(\mathbb R(z)\), but is allowed to lose rank on the unit circle. Let \(R\) be the largest multiplicity of a unit-circle root in any nonzero Smith invariant polynomial of \(A(z)\), with \(R=0\) if none. For padded length \(n\) real inputs,
\[
              \sup_{x\ne0}\frac{\|x\|_\infty}{\|A*x\|_\infty}
                             =\Theta_A(n^R) \quad(n\to\infty).            \tag{3}
\]
For each fixed integer filter in this case, finite fibres have an exact count and lexicographic first member in bit time polynomial in \(n\), input bit length and \(1+W\). This uses a candidate width \(O_A(1+n^R W)\) per coordinate; the constants may now depend on the whole filter. If \(R>0\), there also exist integer finite inputs whose output norms stay bounded while their input norms are \(\Omega_A(n^R)\). Thus uniform constant candidate width based only on output error cannot extend across these isolated zeros. If \(A\) fails full column rank even over \(\mathbb Q(z)\) for integer taps, there is an exact nonzero finite integer kernel word; \(h(A)=0\), and for sufficiently large \(n\), every nonempty length-\(n\) output fibre without additional input bounds is infinite. In particular (3) is about isolated zeros of a generically full rank filter, not an asserted positive lower bound in the rank-deficient case.

**Theorem 3 (a multidimensional barrier).** For every \(k\ge2\) there is a family of scalar multi-affine polynomials in \(k\) variables with bounded coefficient size and torus gap \(g\downarrow0\), for which the padded finite-input inverse norm is of order \(g^{-(k+1)/2}\). The order is exact for the displayed family. After rescaling a rational subfamily to integer coefficients one can keep \(g=1\) and make the padded inverse norm on finite integer words diverge. For any scalar \(k\)-variable polynomial of bounded degrees and coefficient maximum \(H\), a positive torus gap \(g\) gives a universal padded inverse bound
\[
        C\,g^{-1}(1+H/g)^{(k-1)/2}\log(2+H/g),                          \tag{3a}
\]
where \(C\) depends only on the fixed degree bounds and dimension. Thus the family proves the optimal power of the gap among scalar symbols at bounded \(H\), whether or not the extra logarithm is necessary.

## 1. A fixed-degree resolvent estimate without a logarithmic loss

For a scalar rational function \(F(z)\) with numerator and denominator degrees at most \(D\), no poles on the unit circle, and \(a_n=\widehat F(n)\), put \(\|F\|_{\mathcal W}=\sum_{n\in\mathbb Z}|a_n|\). We prove the degree-controlled inequality
\[
                  \|F\|_{\mathcal W}\le (1+\pi D)\max_{|z|=1}|F(z)|.   \tag{4}
\]
No distance to the poles appears.

Let \(H_+=(a_{j+\ell+1})_{j,\ell\ge0}\) and \(H_-=(a_{-j-\ell-1})_{j,\ell\ge0}\). They have operator norm at most \(M=\max_{\mathbb T}|F|\): compress multiplication by \(F\) from Fourier positions \(-\ell-1\) to \(j\) to obtain \(H_+\), and from positions \(\ell\) to \(-j-1\) to obtain \(H_-\). Their ranks sum to at most \(D\). Here are the details to account for both signs and for \(0\) and infinity. Partial fractions give a polynomial part of degree \(q\) (take \(q=0\) if it vanishes or is constant) and the terms \(c_{\lambda,m}(z-\lambda)^{-m}\) at the finite poles. A polynomial part of degree \(q\) only contributes to \(H_+\) and has rank at most \(q\) there. A pole at \(|\lambda|>1\) of order at most \(m\) contributes only to nonnegative coefficients: its positive \(n\)-th coefficient is a polynomial in \(n\) of degree at most \(m-1\) times \(\lambda^{-n}\). Its positive Hankel rank is therefore at most \(m\), by expanding \(j+\ell+1\) in that polynomial. At an interior nonzero pole the negative coefficients instead have form \(\lambda^{n}\) times a polynomial of degree at most \(m-1\) for indices \(-n\), \(n\ge1\); the binomial polynomial \(\binom{n-1}{m-1}\) vanishes at the correct initial indices \(1\le n<m\). A pole at zero just contributes a polynomial in \(z^{-1}\) of degree at most its order, also of that rank bound. All terms at a single pole use the basis for its highest order. Thus the rank sum is at most \(q+\deg Q\le D\) for reduced denominator \(Q\).

For any finite-rank Hankel \(H=(b_{j+\ell+1})_{j,\ell\ge0}\) of this kind with trace norm \(\|H\|_1\),
\[
 \sum_{n\ge1}|b_n|
   =\sum_{j,\ell\ge0}\frac{|H_{j,\ell}|}{j+\ell+1}
   \le \pi\|H\|_1 .
\]
The identity averages the \(n\) equal entries on the \(n\)-th anti-diagonal. For a singular value decomposition, apply the triangle inequality entry by entry and the Hilbert matrix bound to the absolute values of each pair of unit singular vectors. For clarity that bound follows from the weights \(w_j=(j+1/2)^{-1/2}\): midpoint comparison on each unit interval for the positive convex integrand gives
\[
 \sum_{\ell\ge0}\frac{w_\ell}{j+\ell+1}
 \le \int_0^\infty \frac{t^{-1/2}\,dt}{j+1/2+t}=\pi w_j .
\]
The weighted Schur test and symmetry give operator norm at most \(\pi\). Nonnegative sums also justify using this argument without assuming absolute coefficient summability in advance. Now \(\|H_\pm\|_1\le M\operatorname{rank}H_\pm\) and \(|a_0|\le M\); (4) follows. This is the standard finite Hankel rank and Hilbert matrix mechanism applied to both compressions; no claim of sharp dependence on \(D\) is made.

For the real-tap \(A(z)\), put \(A^\sharp(z)=\sum A_j^Tz^{-j}\), so \(A^\sharp(z)=A(z)^*\) on \(\mathbb T\). Then
\[
                  B(z)=(A^\sharp(z)A(z))^{-1}A^\sharp(z)               \tag{5}
\]
is a rational matrix left inverse on the circle when \(g>0\). Clearing Laurent powers in (5), each entry is a quotient of degree at most \(2sd\): the determinant has powers from \(-sd\) to \(sd\), and the adjugate times \(A^\sharp\) fits within the same interval. There are no circle poles. The largest singular norm of \(B\) at a point is \(\sigma_{\min}(A)^{-1}\), so each entry has boundary supremum at most \(g^{-1}\). By (4), the sum of Wiener norms along each row of \(B\) is at most \(r(1+2\pi sd)/g\). From the Laurent identity \(B(z)A(z)=I\), multiplication of Fourier series gives \(x=B*(A*x)\) for any finite sequence. The row sum estimate yields (2) with \(C_{r,s,d}=r(1+8sd)\).

The inverse-gap order in (2) is unimprovable even at degree one and for integer inputs. For \(k\ge1\) take the scalar \(A(z)=k+1-kz\), so \(H=k+1\), \(g=1\). An integer tent \(x_t\) rising by unit steps from zero to \(k\) and falling to zero has \(\max|x_t|=k\) and \(|(A*x)_t|=|k(x_t-x_{t-1})+x_t|\le2k\), including zero padding. Thus at constant normalized output size \(\|A*x\|_\infty/H=O(1)\) the input magnitude can be \(\Omega(H/g)\). This is a statement about localization radius, not a computational lower bound.

## 2. Shortest witnesses as bounded-state paths

For integer taps and \(g>0\), a one-time unit impulse gives \(h(A)\le H\), and (2) implies every candidate in (1) with output norm at most \(H\) has each integer scalar entry in \([-B_0,B_0]\), where \(B_0=\lceil C_{r,s,d}H/\underline g\rceil\). The minimum exists since the nonempty set of norms is an integer set. Make a directed graph with vertices the previous \(d\) input vectors in this finite box. An edge appends one permitted vector, shifts the history, and has weight equal to the maximum output magnitude at that time computed from the \(d+1\) vectors. Augment the state by a flag for whether any nonzero input has appeared. A path from all-zero history with flag zero to all-zero history with flag one is exactly a nonzero finite input with trailing zeros restored, up to the irrelevant option of further zero padding. Conversely every finite input in the box has such a path. In either direction the maximum edge weight is the full padded output norm; no tail cost is dropped.

For a fixed threshold keep only edges of weight at most that threshold and use reachability. Binary search on \(0,\ldots,H\) gives the optimum exactly, and shortest path at that threshold yields a shortest witness. In fact the shortest such flagged path has at most \(2(2B_0+1)^{sd}-1\) edges: if the augmented state repeats, removing the cycle preserves the endpoints and the flag. For \(d>0\) the last \(d\) appends are zeros once the history has returned and the used path already records them. Initial zero appends and any underlying nontrivial trailing zero appends beyond these are unnecessary for a shortest path. Thus path length minimization is exactly support-interval length minimization, since both lengths differ by the fixed \(d\) on a shortest nontrivial path (for \(d=0\) they coincide). Edge enumeration, binary search and witness output have bit time polynomial in the bounds stated in Theorem 1.

There is also a finite geometric description for real coefficients: on any set of normalized taps with \(H=1\) and \(g\ge g_0>0\), put the same uniform bound \(B_0\) on the input integers. The shortest-path argument shows it suffices to take a common finite list of words of bounded width and length. Thus \(h(A)\) on that set is the minimum over a fixed finite list of maxima of finitely many signed linear forms in the tap entries. This is a continuous piecewise-linear homogeneous formula when restricted to that normalized-margin region; it is not asserted to be convex or uniform across a vanishing margin. To justify existence for real taps, in this argument one need not assume a minimum in advance: every word with output norm \(\le1\) has a path, that path can be shortened at its own threshold, and the fixed finite list is nonempty by the impulse witness.

For any integer budget \(T\ge0\), two different finite integer inputs can have output error boxes of radius \(T\) containing the same integer vector exactly when their output difference is coordinatewise at most \(2T\). The reverse direction uses the intersection of two closed integer-endpoint intervals in each coordinate, so the center can be chosen integer even if their midpoint is not. Hence in the abstract observation experiment uniform uniqueness up to that error holds for every length if and only if \(2T<h(A)\), with equality included on the ambiguous side. A shortest witness gives the first possible length at the given threshold by the same graph. This statement concerns a declared mathematical error box.

For a rational lower margin, singular positivity of \(A(z)\) can be tested on the circle by exact univariate polynomial inequalities. For proposed \(a>0\), require Sylvester's leading principal minors of \(A(z)^*A(z)-a^2I\) to be positive at all \(z\in\mathbb T\). Substitute \(z=(1-t^2+2it)/(1+t^2)\), \(t\in\mathbb R\), clear the positive denominator, and also check \(z=-1\). The minors are real; the polynomial degrees are fixed. Real-root counts by Sturm sequences and rational sign evaluation decide strict positivity in polynomial bit time at fixed degree. Test full rank on the circle similarly using positivity of the Gram determinant. When full rank holds, starting with an explicit upper bound on \(g\) (e.g. the sum of operator norm bounds of the taps) and halving until the strict inequality holds supplies \(\underline g\in[g/4,g]\) in \(O(1+\log^+(H/g))\) such tests. This cost fits the claimed bit bound without a numerical promise or a decision at an equality.

## 3. Exact finite fibres from one real feasible point

For the length \(n\) question, solve the rational linear feasibility problem for the specified output intervals and any input box. If empty, the integer count is zero. Otherwise obtain a rational real feasible word \(\bar x\) in polynomial bit time by linear programming. For every other feasible word \(x\), the difference \(q=x-\bar x\) has the same length and \(\|A*q\|_\infty\le W\), because two numbers in the same interval differ by at most its width. In the strict-gap case, (2) puts each coordinate in a known interval of radius \(C_{r,s,d} W/\underline g\) about \(\bar x\). Thus enumerating only integer candidates within each interval and any specified input box needs \(O_{r,s,d}((1+W/\underline g)^s)\) vectors per time, irrespective of the size of the rational center.

Use a layered graph along \(t=0,\dots,n+d-1\) with the previous \(d\) vectors as state, all-zero initial state and only zero inputs permitted at the last \(d\) steps. Each layer permits the computed integer candidates and checks all output intervals at that time. There is a bijection between accepted paths and integer words satisfying all the inequalities. Counts accumulate by addition; suffix counts let one choose the lexicographically least feasible current vector greedily, and recover exact integer lexicographic rank/unrank if desired. If the candidate width per scalar is \(B\), there are at most \(O_{r,s,d}(n(1+B)^{s(d+1)})\) transitions, and the count has \(O(ns\log(2+B))\) bits. All comparisons, including rounding rational interval endpoints and padded output tests, have polynomial bit complexity. The interval could be centered around huge input magnitudes; only the certified width affects the number of paths explored as states. This is a localization prior to the ordinary finite-state count, not a new finite-state method for an already fixed bounded alphabet.

## 4. Sharp polynomial drift at exact singular frequencies

For generic full column rank the ordinary Smith form over the polynomial PID gives unimodular polynomial matrices \(U(z),V(z)\) such that
\[
               U(z)A(z)V(z)=
                 \begin{bmatrix}\operatorname{diag}(a_1(z),\ldots,a_s(z))\\0\end{bmatrix},
              \qquad  a_i\ne0,\quad a_i\mid a_{i+1}.                   \tag{6}
\]
For rational taps work over \(\mathbb Q[z]\); complex or real coefficients suffice for the analytic estimates. The factors are unique up to nonzero constants. Let \(R_i\) be the highest multiplicity of any unit-circle root of \(a_i\), and \(R=\max_i R_i\).

For the upper bound put \(q=V^{-1}*x\); it has nonnegative time support of length \(n+O_A(1)\) because \(V^{-1}\) is polynomial. The first \(s\) coordinates of \(U*(A*x)\) are \(a_i*q_i\). Write \(a_i=b_i u_i\), where \(u_i(z)=\prod_{|\rho|=1}(1-z/\rho)^{r_{i,\rho}}\) uses exactly its unit-circle zeros, has constant coefficient one, and \(b_i\) has none. The two-sided Laurent inverse of \(b_i\) on the circle has summable Fourier coefficients, for instance by (4). It follows that
\[
            \|u_i*q_i\|_\infty\le C_A\|a_i*q_i\|_\infty
                            \le C'_A\|A*x\|_\infty.
\]
When \(R_i=0\), \(u_i=1\). Otherwise partial fractions of \(1/u_i\) at its distinct unit roots give
\[
      |[z^k](1/u_i)|\le C_A(1+k)^{R_i-1}\qquad(k\ge0).
\]
Indeed \((1-z/\rho)^{-j}\) has coefficient \(\rho^{-k}\binom{k+j-1}{j-1}\), and for a fixed polynomial the partial-fraction constants are finite. Taking the coefficientwise causal inverse (only coefficients \(k\le n+O_A(1)\) can enter for the support of \(q\)) gives \(\|q\|_\infty\le C_A n^R\|A*x\|_\infty\). Apply the finite polynomial \(V\) to get the same bound for \(x\). Importantly, the highest multiplicity, not the sum of all singular multiplicities or the multiplicity of a Gram determinant, is what appears. These constants are effective for fixed rational \(A\): use polynomial Smith operations, isolate and compare the finitely many root moduli with one, take lower bounds for nonzero boundary minima of \(b_i\), and upper bounds on the finitely many partial-fraction constants. Exact algebraic arithmetic suffices. This is not a uniform small constant claim for filters approaching another spectral singularity.

To prove the lower bound in (3), first if \(R=0\), an impulse supplies a positive constant independent of \(n\). Otherwise choose a Smith index \(i\) and a unit root \(\rho\) of order \(R\) in \(a_i\). Take a fixed smooth real function \(\eta\) supported in \((0,1)\) and identically one on a nonempty open subinterval. For \(N=n-\deg V\) large, let \(q^{(n)}\) have only coordinate \(i\) nonzero, with values \(q_{i,t}^{(n)}=\rho^{-t}\eta(t/N)\). Then \(x^{(n)}=V*q^{(n)}\) fits in the length \(n\) window. At a time with the full finitely many shifted arguments lying on the plateau,
\[
                   x_t^{(n)}=\rho^{-t} V(\rho)e_i .
\]
This has norm bounded below by a positive constant independent of \(n\), since \(V(\rho)\) is invertible. Meanwhile \(a_i\) includes the factor \((1-z/\rho)^R\), whose convolution acts on this envelope as its order-\(R\) finite difference times \(\rho^{-t}\). Repeated integration of its derivative gives \(\sup|\Delta_{1/N}^R\eta|\le N^{-R}\|\eta^{(R)}\|_\infty\) on the whole padded line. All remaining polynomial factors and \(U^{-1}\) are bounded convolutions. So \(\|A*x^{(n)}\|_\infty=O_A(n^{-R})\). For real taps, multiply the whole complex word by a scalar of modulus one aligning a nonzero plateau coordinate and take real parts. This produces a real word with the same lower bound on input norm and no larger output norm.

For integer taps, scale that real word by \(n^R\) and round each scalar to the nearest integer. The error in the output norm is at most \(\tfrac12\max_i\sum_{j,\ell}|(A_j)_{i\ell}|\); the rounded input still has norm \(\Omega_A(n^R)\) and the output norm stays bounded. This demonstrates the claimed arithmetic drift. Finite-fibre algorithms now use Section 3 with candidate radii \(C_A n^R W\), yielding the stated polynomial bound for fixed \(A\) and numerical interval widths. If instead rank already fails over \(\mathbb Q(z)\), a nonzero rational function vector in the kernel can be cleared of polynomial denominators and then rational coefficient denominators, giving a finite integer kernel word. Pad in a large length window; any integer solution can be altered by arbitrary multiples of that word without changing any output, unless extra input bounds forbid them. This proves the last assertion of Theorem 2.

## 5. Distinctions at the observation boundary

In the scalar case, \(h(A)\) is the least coefficient height of a nonzero integer polynomial multiple of \(A\) (allowing monomial shifts). Fixed-alphabet zero-word recognizers for hyperbolic scalar polynomials and exact minimal height are established. The present mechanism derives an inverse scale uniformly from a *normalized* spectral gap, handles rectangular redundant channels that jointly have no unit-circle rank loss although individual rows can have circle zeros, and counts offset fibres with no imposed alphabet amplitude bound. For an example of jointly stable channels, the single-input symbol \((1-z,1+z)^T\) has constant singular norm \(2\) on the circle, though each component individually has a unit zero. For an example at an actual circle singularity, \((1-z)^R\) has drift power \(R\); extra rows sharing a unit zero need not raise the power to the sum of the individual row orders.

The padded observations are essential. For the circle-invertible scalar symbol \(1-2z\), if one observes only the first \(n\) output times, the integer word \(x_t=2^t\), \(0\le t<n\), has observed output \((1,0,\dots,0)\), while its last omitted output is \(-2^n\). Neither (2) nor the localized algorithm is a guarantee for omitted boundary outputs or arbitrary partial observation. Likewise no polynomial dependence on \(\log W\) alone is claimed for unrestricted binary widths. The results concern the exact geometry and computations of the model defined here.

## 6. Multivariable bound and a matching gap power

First we prove (3a). Let \(\delta=\min(1,g/H)\), assume \(H>0\), and write the argument of a point in \(\mathbb C^k\) as its nearest radial projection to \(\mathbb T^k\) plus logarithmic radii. A bounded-degree monomial changes by at most a fixed constant times the largest change in logarithmic radii when those radii have absolute value at most one (apply the mean value estimate to its exponential radial factor). There are only a fixed number of monomials. Consequently, in the product annulus \(e^{-c\delta}\le |z_j|\le e^{c\delta}\) with a sufficiently small constant \(c>0\), the value of \(P\) differs from its unit-torus counterpart by at most \(g/2\). Thus \(F=1/P\) is holomorphic there and uniformly bounded by \(2/g\).

Take the Laurent coefficients \(a_p(w)\) in the first variable, with \(w\) denoting all the others. Uniformly for \(e^{-c\delta/2}\le|w_j|\le e^{c\delta/2}\),
\[
       |a_p(w)|\ \le C/g\min\{(1+|p|)^{-1},e^{-c\delta |p|/2}\}.       \tag{6a}
\]
The exponential bound follows by shifting the first-variable integration radius to \(e^{\pm c\delta/2}\). For the \(1/|p|\) bound, each circle slice of \(F\) is a rational function of fixed degree. Its real and imaginary parts are each represented on the circle by rational functions of at most twice that degree, using reflection \(z\mapsto1/\bar z\). Their angular derivatives have a fixed number of zeros unless identically zero. The variation is thus at most a fixed constant times the supremum, by splitting into monotonic arcs from one critical point to the next. Integration by parts yields the first bound, including \(p=0\) by the supremum bound.

For the Fourier indices \(q\in\mathbb Z^{k-1}\) of \(a_p\), shifting the \(w\) contours to the \(2^{k-1}\) sign choices of the radii \(e^{\pm c\delta/2}\) and using Parseval gives
\[
        \sum_q e^{c\delta\|q\|_1}|\widehat F(p,q)|^2
                       \le 2^{k-1}\sup_w |a_p(w)|^2.
\]
Indeed separate the sign orthants of \(q\) and use the full Parseval sum on each corresponding torus. Cauchy--Schwarz with the reciprocal weights yields
\(\sum_q|\widehat F(p,q)|\le C\delta^{-(k-1)/2}\sup_w|a_p(w)|\).
Sum (6a) over \(p\): the harmonic part up to \(N=\lceil C_0\delta^{-1}\log(2/\delta)\rceil\) costs \(O(\log(2/\delta))/g\); take \(C_0\) large enough that the remaining exponential geometric sum is \(O(1/g)\). This proves (3a) for the Wiener norm. Its identification with the padded inverse norm is justified below and uses only absolute convergence. This upper bound does not use the special form of the example and leaves open removal of the logarithm in multiple variables.

Fix \(a\in(0,1)\), say \(a=1/2\), let \(b(w)=(w-a)/(1-aw)\), and for \(0<\epsilon<1/2\), set \(r_0=1-\epsilon\). In \(k\) variables \((z,w_1,\ldots,w_{k-1})\) define
\[
 P_\epsilon(z,w_1,\ldots,w_{k-1})
       =\prod_{j=1}^{k-1}(1-aw_j)
                -r_0 z\prod_{j=1}^{k-1}(w_j-a).
\]
This is multi-affine and real. Since \(|b(w)|=1\) on the unit circle, the minimum of \(|1-r_0 z\prod_j b(w_j)|\) over \(z\in\mathbb T\) is \(\epsilon\) at every \((w_j)\). Each factor \(|1-aw_j|\) is minimized at \(w_j=1\), so the torus gap is exactly \(g_\epsilon=(1-a)^{k-1}\epsilon\). The inverse is
\[
           P_\epsilon^{-1}
                =\sum_{n\ge0} r_0^n z^n \prod_{j=1}^{k-1} f_n(w_j),
                  \qquad f_n(w)=\frac{b(w)^n}{1-aw}.                   \tag{7}
\]
The powers \(b^n\) have one-dimensional Wiener norm comparable to \(\sqrt{n+1}\) at fixed \(a\ne0\), a classical Blaschke-power estimate. For completeness, here is an elementary way to obtain just the comparability we need. The \(L^2\) norm of \(b^n\) is one, and its angular derivative has \(L^2\) norm \(O_a(n)\); Cauchy–Schwarz on the first \(n\) Fourier positions and with weights \(1/j\) on the remainder gives the upper bound. For the lower bound write \(b(e^{it})=e^{i\varphi(t)}\) for a smooth phase lift with
\[
            \varphi'(t)=v(t)=\frac{1-a^2}{1-2a\cos t+a^2}.
\]
If \(u_{n,j}\) are the Fourier coefficients, the probabilities \(|u_{n,j}|^2\) on \(j/n\) converge weakly to the law of \(v(t)\) under uniform angle. Indeed the characteristic function at \(\xi\) is the angular average of \(b(e^{i(t+\xi/n)})^n\overline{b(e^{it})^n}\) by Parseval, which tends by dominated convergence to the average of \(e^{i\xi v(t)}\). Choose a closed interval \(I\) of nonempty interior strictly inside the range of \(v\); its limiting probability is positive. For \(j/n\in I\), the oscillatory integral for \(u_{n,j}\) is \(O_{a,I}(n^{-1/2})\) uniformly: the stationary regions stay away from \(t=0,\pi\) and their periodic equivalents. In small endpoint neighborhoods the phase derivative \(v(t)-j/n\) is bounded away from zero, and integration by parts gives \(O(1/n)\). In the two remaining arcs \(v\) is monotone with \(|v'|\) bounded below; where \(|v-j/n|\le n^{-1/2}\) the length is \(O(n^{-1/2})\), and integrating by parts on the rest costs \(O(n^{-1/2})\) since the reciprocal of the phase derivative is monotone there and bounded by \(\sqrt n\). Thus on \(I\) a positive sum of squares divided by the largest coefficient gives \(\sum_j|u_{n,j}|\gg_{a,I}\sqrt n\). This uses bulk mass, not a claim that all coefficients are \(O(n^{-1/2})\).

Multiplication by the fixed factors \(1-aw\) and its inverse costs finite Wiener norms, so \(\|f_n\|_{\mathcal W}\asymp_a\sqrt{n+1}\). The supports in the \(z\) index in (7) are disjoint for different \(n\), and within each layer all other variables tensor exactly. It follows first that (7) converges in the Wiener algebra, and then that
\[
 \|P_\epsilon^{-1}\|_{\mathcal W(\mathbb T^k)}
       =\sum_{n\ge0}(1-\epsilon)^n\|f_n\|_{\mathcal W}^{\,k-1}
       \asymp_{a,k}\epsilon^{-(k+1)/2}.                                 \tag{8}
\]
The upper estimate follows by exponential comparison and integral summation; for the lower take \(1/\epsilon\le n\le 2/\epsilon\) so there are \(\asymp1/\epsilon\) terms with weights bounded below. This proves the stated power.

To see that (8) measures the inverse on **finite padded** scalar inputs and is not an artifact of allowing infinite unknown signals, let \(B\) be the \(\ell^1(\mathbb Z^k)\) coefficient sequence of \(P_\epsilon^{-1}\). The supremum of \(\|B*y\|_\infty/\|y\|_\infty\) over finite \(y\) is \(\|B\|_1\): for arbitrary finite subsets align \(y\)'s signs at the origin with the corresponding real coefficients of \(B\). For a finite such \(y\), \(B*y\in c_0\) (it tends to zero at infinity). Truncate it on growing finite boxes to \(x_J\). Then \(\|x_J-B*y\|_\infty\to0\) and \(P_\epsilon*x_J\to y\) in sup norm because the tap set is finite. Together with the easy upper bound from the convolution identity, this proves equality of the finite-input inverse norm and \(\|B\|_1\); boxes can be shifted to nonnegative coordinates. For integer coefficients the same supremum is obtained with finite integer \(x\): multiply any finite real \(x\) by arbitrarily large real integers and round, which makes the norm ratio converge to that of \(x\) because the filter is finite and nonzero on finite \(x\).

Finally set \(a=1/2,\epsilon=1/L\) for integers \(L\ge3\) and multiply \(P_\epsilon\) by \(2^{k-1}L\). The coefficients are integers and the actual torus gap is then one. The finite integer inverse norm instead grows as \(L^{(k-1)/2}\). This rules out a bound depending only on \(k\), the tap degrees, and \(1/g\) in these dimensions, even for scalar multi-affine full padded convolution. It says nothing about adversarial observations, computational lower bounds, or the best universal upper bound when other condition parameters are available.
