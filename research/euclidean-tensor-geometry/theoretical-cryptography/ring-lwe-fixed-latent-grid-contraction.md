# Fixed-latent-dimension wrapped Gaussian contraction at binary-encoded moduli

A finite alphabet interface normally costs a power of the modulus. At a fixed latent dimension that cost can be avoided for small winding numbers, even with arbitrary rational shifts and extremely heterogeneous wrapped Gaussian heats. The local correction after extracting a nearest ordinary Gaussian has bounded logarithmic variation. Then an integer midpoint argument localizes every near-minimal term of a convex quadratic in a small metric box, even when the minimum energy itself is huge.

## 1. Result

Given \(q\ge2\) in binary, integers \(b_i\), rational \(y_i\) and positive rational heats \(t_i\), set
\[
          Z=\frac1q\sum_{h=0}^{q-1}\prod_{i=1}^m f_{t_i}(y_i-b_i h/q),
          \qquad f_t(z)=\sum_{j\in\mathbb Z}e^{-t j^2}e^{2\pi i j z}.
                                                                    \tag{1}
\]
There is a deterministic approximation \(\widetilde L\in\mathbb Q\) with \(|\widetilde L-\log Z|\le\varepsilon\), in time polynomial in the rational input bit lengths, \(m\), \(\log q\), \(1/\varepsilon\), and \(\sum_i |b_i|\). In particular bounded winding numbers give bit-polynomial time, independent of the numerical sizes of \(q\) and the inverse heats. The same bound allows heat factors that are positive rational multiples of \(\pi\).

As a ring consequence, in \((\mathbb Z/q)[X]/(X^n+1)\) give explicitly the rows \(A_i=a_i X^{r_i}\) with bounded signed-integer representatives \(a_i\), one known common input law with independent coefficients, each uniform modulo \(q\) or a given centered integer Gaussian reduced modulo \(q\), and independent wrapped Gaussian output errors of arbitrary supplied rational heats. The forward density for this **fixed given design**, at every supplied rational point and with any declared coordinate subset, has the same deterministic approximation property with an additional polynomial dependence on \(n\). A source coefficient appears in at most one position per row and with multiplier \(\pm a_i\); regrouping the output factors by source position gives independent scalar contractions (1). No assumption of prime modulus or invertible rows is made. The dependence on the windings is numerical, so this does not claim a bound polynomial in the bit size of arbitrary multipliers.

The integer-Gaussian source case with masses \(e^{-\pi j^2/\sigma^2}\) is included by one extra leaf: the residue mass at \(h\) equals \(f_\tau(h/q)/(q f_{q^2\tau}(0))\) for \(\tau=\pi\sigma^2/q^2\), by Poisson. The positive numerator is another factor of (1) and the denominator is a known normalization (adjusted for the \(1/q\) already in (1)). This is a specified input law, not a posterior or a way to find an unknown coefficient. There is no use of a collected observation, a practical parameter set, or a classical/quantum claim for general Ring-LWE search or decision.


More generally, for any **fixed** dimension \(d\ge1\), replace \(h\) in (1) by \(h\in\{0,\ldots,q-1\}^d\), \(b_i\) by the supplied integer row vector \(b_i\in\mathbb Z^d\), and \(1/q\) by \(1/q^d\):
\[
                 Z_d=q^{-d}\sum_h\prod_i
                                f_{t_i}(y_i-b_i^\mathsf T h/q).    \tag{1a}
\]
The same log-accuracy statement holds with \(\sum_i\|b_i\|_1\) in place of \(\sum_i|b_i|\), and with the polynomial exponent allowed to depend on fixed \(d\). It also allows any number of positive rational-times-\(\pi\) heat factors, in particular one centered integer-Gaussian prior factor per latent coordinate. The centered integer-Gaussian normalizations are taken out of the final sum. As a module-ring specialization, give rows \(X^{r_i}(a_{i1},\dots,a_{id})\) with small signed integer \(a_{ij}\), arbitrary rational heats, and the prescribed independent coefficient prior in the \(d\) input rings. A row shift merely changes which position the \(d\) coefficients share, so the points of the full forward density regroup into independent \(d\)-dimensional contractions (1a) even when observations are omitted. More generally a supplied partition into latent blocks of size at most \(d\) works if each output coordinate depends on only one such block. No small-interface assumption is made about the numerical value of \(q\).

The numerical winding parameter can be reduced further. Suppose a decomposition
\[
                    b_i=B_*^{\mathsf T}\lambda_i+b_i^{(0)}
\]
is supplied, with \(B_*\) an arbitrary binary integer \(r\times d\) matrix, \(r\) fixed, and \(\lambda_i,b_i^{(0)}\) integral. Then the bound for (1a) is polynomial in \(\sum_i(\|\lambda_i\|_1+\|b_i^{(0)}\|_1)\) instead of \(\sum_i\|b_i\|_1\), with an exponent depending on the fixed \(d+r\). The large common windings \(B_*\) are charged only their binary lengths. In particular if the number of observed factors is itself fixed, arbitrary binary multipliers are allowed by making each one a common winding row. This is an input decomposition, not a promise that a low-rank winding decomposition can be discovered for every design.

## 2. Extracting the nearest Gaussian

We first give the elementary one-dimensional algorithm and then the fixed-dimensional extension.

Reduce the phases modulo one. On each interval in \(x\in[0,1]\) cut by the points where \(y_i-b_i x\) is an integer or half integer, the nearest lift has a single affine expression \(v_i(x)\in[-1/2,1/2]\); its sign is constant and \(|v_i(x)|\) is monotone. The number of intervals before intersections is \(O(m+\sum_i|b_i|)\). Intersect these rational intervals with the grid \(x=h/q\), using exact endpoints and a half-open convention. At a tie of nearest lifts either expression gives the same squared distance and correction. Constant factors (\(b_i=0\)) require no cuts.

Use the real Poisson formula
\[
  f_t(v)=\sqrt{\pi/t}\,e^{-\pi^2 v^2/t}\,R_t(v),\qquad
  R_t(v)=\sum_{u\in\mathbb Z}
           e^{-\pi^2((v+u)^2-v^2)/t}.
\]
The normalized correction
\[
                       g_t(v)=\log R_t(v)-\log R_t(0)
\]
is even, increasing as a function of \(|v|\) in the half period, and lies between zero and 3. The monotonicity follows by pairing the shifts \(u,-u\): the \(u>0\) term pair is \(2e^{-\pi^2u^2/t}\cosh(2\pi^2uv/t)\). For \(t\le1\), \(R_t(v)\le 1+2+\sum_{|u|\ge2}e^{-\pi^2(u^2-|u|)}<4\), and \(R_t(0)\ge1\). For \(t\ge1\), \(g_t(v)=\log[f_t(v)/f_t(0)]+\pi^2v^2/t\le\pi^2/4<3\), using positive Fourier coefficients. This proves uniform bounded variation on each interval even when \(t\) is extremely small. One can compute \(g_t(v)\) to \(P\) binary places in bit-polynomial time: for \(t\le1\) use \(R_t\) itself, canceling the exponential scale before evaluating; at \(t\ge1\) use the positive, bounded-away-from-zero Fourier density. If \(t\) is a rational times \(\pi\), its scalar evaluations still use a known elementary constant to certified precision.

Fix a rational increment \(\delta=\varepsilon/(100(m+1))\). On each first-level interval, use levels \(j\delta\) for \(0\le j\le\lceil3/\delta\rceil\) for each \(g_{t_i}(v_i)\) to refine the interval. To locate a level on the **integer** indices, perform binary search with values evaluated to absolute error \(\delta/32\), reversing the integer order if the exact function is decreasing. This does not require testing equality of a transcendental expression. For each level, the final pair of adjacent lower/upper brackets (with sentinel endpoints if needed) ensures the exact values to the left are at most the level plus \(\delta/32\) and the values to the right are at least the level minus \(\delta/32\), by exact monotonicity. A sequence of approximate comparisons need not itself be monotone for these bracket guarantees. Collect the resulting split points for all levels and all coordinates. On each resulting run of grid indices the true value of each \(g_{t_i}\) varies by less than \(2\delta\): if it varied more, a level strictly between the two extremes with margins \(\delta/32\) would have split the run. Evaluate all corrections at a representative index in the run. Their sum then approximates the whole logarithmic correction there to error at most \(3m\delta\), using \(\delta/32\) scalar evaluation errors. The total refinement cost is polynomial, with \(O(\log q)\) comparisons per level, not one visit per grid index.

## 3. Summing the remaining quadratic on whole runs

In each run the uncorrected index-dependent logarithm is the negative of the known convex quadratic
\[
                      Q(h)=\sum_i(\pi^2/t_i)\, v_i(h/q)^2 .
\]
Replace each positive coefficient \(\pi^2/t_i\) by a nonnegative rational to absolute accuracy \(\delta\), including the possible factor \(t_i=\pi\tau_i\). Since every \(v_i\) has magnitude at most \(1/2\) throughout the run, the resulting rational convex quadratic \(\widetilde Q\) differs uniformly by at most \(m\delta/4\). Each large coefficient has a polynomial integer-part bit length; this does not assume it is small. Find the exact minimum of \(\widetilde Q\) over the integer interval by rounding its rational real minimum to the neighboring integers and clipping to the endpoints, or treat a constant quadratic directly. Let \(Q_0\) be the resulting minimum and \(D(h)=\widetilde Q(h)-Q_0\ge0\). There are two monotone sides, or just one if the minimizer is an endpoint; count the minimizing index only once.

Ignore \(D(h)\) above \(L=\lceil\log_2(8q/\varepsilon)\rceil\): the discarded Gaussian mass after factoring \(e^{-Q_0}\) is at most \(qe^{-L}\le\varepsilon/8\), whereas the retained mass is at least one. Partition the remaining \(D(h)\)'s into intervals of length at most \(\delta\) and count the number of indices in each cost interval separately on the two monotone sides by integer binary search. Exact comparisons of the rational quadratic avoid any precision issue at equal costs. Weight each group by the exponential of a bin endpoint, giving multiplicative error between \(e^{-\delta}\) and \(e^\delta\) for the retained sum. The normalized sum, computed from \(O(L/\delta)\) counts of polynomial bit length, is well-defined on a logarithmic scale even if \(Q_0\) is huge; add the term \(-Q_0\) separately. Approximate the sum of positive terms and all scalar factors by log-sum-exp with sufficient binary guard precision. Its numerical accuracy depends on \(\log q\), \(\log(1/\varepsilon)\), and the encoded heats, not on the smallest term before rescaling.

Every nonempty run now has a positive approximate weight with log error less than \(\varepsilon/2\) after the choices above and enough guard bits. Combining the run weights, the constant \(\prod_i f_{t_i}(0)\) from the Poisson factors, the known normalizations and \(1/q\) does not amplify relative errors across runs: log-sum-exp is 1-Lipschitz in the sup norm. Small adjustments of the error budgets yield the asserted \(\varepsilon\). Products across source positions use per-position budget \(\varepsilon/n\). This supplies the claimed time bound even at arbitrarily narrow or wide heats. The algorithm evaluates a sum of given weights; it does not output any optimizing grid index or input label.

## 4. The fixed-dimensional summation

**Producing the cells.** For each factor \(i\) consider the integer scalar \(u=b_i^\mathsf T h\). Its possible values are in the explicit integer interval \([-q\|b_i\|_1,q\|b_i\|_1]\). Cut this interval where \(y_i-u/q\) changes nearest period lift or sign, and perform the integer correction refinement from §2 on each monotone segment, using midpoint levels and the same margin comparisons. This yields \(O((1+\|b_i\|_1)/\delta)\) integer runs for that factor; a run may include unattained values of \(u\), which is harmless. Each cut between consecutive integers corresponds to a rational hyperplane \(b_i^\mathsf T h=j+1/2\). Inside the ambient box \([-1/2,q-1/2]^d\), these hyperplanes subdivide the grid into rational convex cells, and no grid point lies on a cut. An arrangement of \(H\) hyperplanes has \(O_d((1+H)^d)\) full-dimensional cells and can be enumerated in polynomial bit time at fixed \(d\), for example by cutting successively and using rational linear programming to test each side's nonempty interior. A strict rational linear inequality on integer points can be made non-strict by clearing denominators and decrementing the integral upper bound. Thus we obtain a polynomial list of bounded closed rational polytopes whose integer points form a disjoint partition of the grid.

On each cell the functions \(v_i\) are rational affine functions of \(h\) in the feasible integer ranges and the sum of the logarithmic corrections is within \(3m\delta\) of its chosen constant. Approximate the positive scalar \(\pi^2/t_i\) for every factor as before by a nonnegative rational, giving a rational convex quadratic \(Q\) uniformly \(\le m\delta/4\) away from the true energy on that cell's integer points. It remains to evaluate the sum of \(e^{-Q(h)}\) on any such bounded rational polytope \(P\) in fixed dimension. We state the argument explicitly, since counting the integer points inside an arbitrary quadratic level set would be a different problem.

**Parity localization near a constrained minimum.** Use exact fixed-dimensional convex integer quadratic optimization to find the integer minimum \(Q_0\) over \(P\), and one minimizer \(v_c\) in each nonempty parity class \(c\bmod 2\). Here [Khachiyan–Porkoláb, Theorem 1.2](https://doi.org/10.1007/s004549910014) suffices: after clearing rational objective denominators, take its convex epigraph in dimension \(d+1\), minimize the integer height, and put \(h=2z+c\) for the parity constraint. Both nonemptiness and the minimum are obtained in polynomial time at fixed \(d\) and degree two, with the number and bit lengths of inequalities allowed to vary. Skip empty cells or classes. The minimizing points are internal to the proof and not outputs.

Use \(L=\lceil\log_2(16q^d/\varepsilon)\rceil\). Dropping all terms with \(Q(h)>Q_0+L\) changes the sum by at most \(\varepsilon/16\) in units of its largest term. A class with \(Q(v_c)>Q_0+L\) need not be examined further. Write \(M\) for the positive-semidefinite quadratic coefficient matrix of \(Q\), not its full Hessian. If \(h\) is a remaining near-minimum in the parity class of \(v_c\), then \((h+v_c)/2\) is an integer point of \(P\). Its parity need not be the same; use the **global** minimum:
\[
  \tfrac14(h-v_c)^{\mathsf T}M(h-v_c)
   =\frac{Q(h)+Q(v_c)}2-Q((h+v_c)/2)\le L .
\]
Consequently the quadratic part of \(Q(h)-Q(v_c)\) in differences is at most \(4L\). The affine part \(\nabla Q(v_c)^{\mathsf T}(h-v_c)\) is between \(-4L\) and \(L\), because \(0\le Q(h)-Q(v_c)\le L\) in this class. These are bounded *excess* ranges even if the original objective minimum or most coordinate values are exponential in the bit lengths.

**Counting only linear cells.** Rational symmetric elimination expresses the homogeneous difference quadratic as \(\sum_{j=1}^{r}D_j L_j(h-v_c)^2\), with \(r\le d\), \(D_j>0\) rational and the \(L_j\) rational linear forms; zero pivots can be discarded since \(M\) is positive semidefinite. Choose positive rational powers of two \(t_j'\) within a factor two of \(\sqrt{D_j}\), from the bit lengths and exact comparisons. The normalized forms \(t_j' L_j(h-v_c)\) are then bounded in absolute value by \(4\sqrt L\) at every near-minimum point, and their squared coefficients \(D_j/(t_j')^2\) are in \([1/4,4]\). Partition their bounded ranges into bins of width \(O(\varepsilon/(d(1+\sqrt L)))\); partition its enclosing affine range \([-4L-1,L+1]\) into bins of width \(O(\varepsilon)\). Bounds can be rounded outward to rational ones, so endpoints require no algebraic decisions. Each bin product defines only rational linear inequalities. At any of its points the difference quadratic plus affine term is within a fixed \(O(\varepsilon)\) of the value calculated from the bin representatives, by the uniform range of the forms. There are polynomially many bins at fixed \(d\). Count lattice points in their intersection with \(P\) in the given parity class using [Barvinok's fixed-dimension rational-polytope counting theorem](https://doi.org/10.1287/moor.19.4.769), again replacing \(h=2z+c\). Empty or boundary bins are handled by exact half-open inequalities, cleared as above.

This may retain some points with excess larger than \(L\), which is permitted: all actual near-minima are in the retained ranges, all retained points have controlled additive approximation of their cost, and every omitted point has negligible total mass. Weight each integer count by the exponential of minus the representative difference cost and by \(e^{-Q(v_c)}\). The counts have polynomial bit length as there are at most \(q^d\) points. Combining the terms in log scale gives the required additive log accuracy by positivity, with constant factors in the bin widths chosen small enough. This finishes the proof of (1a), including singular quadratics and thin polytopes.

## 5. Shared large windings

Introduce an integer lift variable \(u\in\mathbb Z^r\) satisfying
\[
                  0\le B_*h-q u\le q-1
\]
coordinatewise, for each original \(h\in\{0,\ldots,q-1\}^d\). This is a bounded rational polytope in dimension \(d+r\); for every original \(h\) there is exactly one such \(u\), by Euclidean division. Thus the normalization and the count bound are still \(q^d\), not \(q^{d+r}\). The integer magnitudes of \(u\) have polynomial bit lengths in \(B_*,q\). By periodicity the \(i\)-th argument is exactly
\[
  y_i-q^{-1}\big[\lambda_i^\mathsf{T}(B_*h-q u)
                                   +(b_i^{(0)})^\mathsf{T}h\big].
\]
On the feasible domain the bracket is an integer of magnitude at most
\(q(\|\lambda_i\|_1+\|b_i^{(0)}\|_1)\), regardless of the magnitudes in \(B_*\). Apply the same one-dimensional level search to that scalar integer range, then use the resulting rational hyperplanes in the fixed dimension \(d+r\) instead of \(d\). To avoid dropping points on the original domain's boundary, one may enumerate cells in an enclosing half-integer box, and intersect each cell with the lift constraints afterward. All partitions are disjoint on integer points as before, and the parity midpoint argument is applied to the resulting feasible polytopes in **all** the lifted coordinates. This proves the binary-length claim for the shared winds. The method does not enumerate any lift range either.

## 6. Comparison

Standard wrapped Gaussian evaluations use the Fourier series or the real period sums; see, for example, [Kurz, Gilitschenski and Hanebeck on wrapped-normal evaluation](https://isas.iar.kit.edu/pdf/AES16_Kurz.pdf). [Barvinok's theta-series work](https://theoryofcomputing.org/articles/v022a009/) concerns randomized lattice Gaussian approximation under different spectral hypotheses. The earlier [forward tree contraction](ring-lwe-continuous-forward-tree.md) uses supplied small interfaces but pays in the alphabet size. The additional mechanism here is a deterministic positive summation over a **large binary-encoded grid**, with variable row count, using uniformly bounded variation of the correction and monotone cost-bin counts. In higher fixed latent dimension the new part is the parity localization around the *constrained global* minimum, allowing linear-cell counting instead of an oracle for counting points in a quadratic region. It is a sufficient tractable class for a fixed given forward law, not a classification of all ring designs or a replacement for general finite-field convolution.
