# Tilt-balanced log-concave forward contraction on an integer forest

Unwrapped Gaussian differences with arbitrary shifts and widths need not have a common maximizing assignment factor by factor. We use an integral linear relaxation and exactly cancelling local tilts to align their maxima for relative computation. One-dimensional messages can then be compressed while preserving log-concavity itself.

## 1. Statement and scope

Let a forest carry known independent uniform integer variables on finite intervals \([l_i,u_i]\cap\mathbb Z\), given in binary. Supply unary weights \(w(x_i)\) and edge weights \(w(x_i-\sigma x_j)\) with a common sign \(\sigma=\pm1\) per edge (multiple factors of the same argument are allowed). Each weight is positive on its given finite integer support interval and zero elsewhere; its negative logarithm is discretely convex (nondecreasing successive differences) on that interval. Its log values have a supplied binary magnitude bound and an oracle to absolute accuracy \(2^{-P}\), in bit time polynomial in \(P\) and the encoding sizes. All supports may be intersected with the ranges of their linear forms on the vertex boxes.

The expectation \(Z\) of the supplied product is exactly zero if the support constraints are infeasible. Otherwise \(\log Z\) has a deterministic approximation within \(\varepsilon\in(0,1]\) in time polynomial in the number of vertices and factors, their input bit lengths, and \(1/\varepsilon\). There is no dependence polynomial in the numerical alphabet size, reciprocal width of an ordinary Gaussian, or cost dynamic range.

For example, a fully given dyadic ring forward law with binary \(q\) and independent wrapped Gaussians has the real periodized factors
\[
 f_{t_i}(y_i-A_i x/q)=\sqrt{\pi/t_i}\sum_{k_i\in\mathbb Z}
                            e^{-\pi^2(y_i-A_i x/q+k_i)^2/t_i}.
\]
Here \(A_i x\) denotes the specified signed scalar form on unreduced coefficient lifts. If the forms are singletons or signed differences on a forest, as in [the centered graph result](ring-lwe-compressed-circular-messages.md), the contribution of **any stipulated vector** of winding indices, with or without supplied support intervals for the forms, falls under this theorem. The known \(1,1-X\) path with its wrap coefficient omitted is an example. A sum of a polynomially long given list of such contributions also has the same accuracy by positivity. This does not bound how many winding sectors are needed for an arbitrary wrapped law, nor aim to select sectors or recover an unknown input. This is forward unwrapped summation, not a result on Ring-LWE search or decision.

## 2. Integral optimization of the rationalized objective

Reflect variables along each tree to reduce all edge forms to differences, absorbing an overall sign change into a scalar factor. Include vertex boxes as extra unary interval indicators whose zero cost on their domains is kept exact. The feasible polytope \(P\) is the bounded system of integer interval bounds on the forms \(a_jx=x_i\) or \(x_i-x_h\). Its constraint matrix is totally unimodular (directed incidence rows, unit rows and their negatives). Thus [Hoffman–Kruskal](https://doi.org/10.1007/978-3-540-68279-0_3) ensures that a nonempty \(P\) has an integer point, so an ordinary feasibility LP detects exact zero.

Write \(F_j=-\log w_j\) on its support. Replace it by an exactly rational convex sequence \(\widetilde F_j\) within \(2\gamma\) at each integer, with \(\gamma=\varepsilon/[128(m+n+1)]\) for \(m\) factors and \(n\) vertices. For a binary absolute argument bound \(U\ge1\), choose a dyadic step \(h\) within a factor of two of \(\gamma/(16(U+1)^2)\), at most that quantity. Evaluate \(F_j(s)\) to \(h/4\), add \(\gamma s^2/(U+1)^2\), and round to a multiple of \(h\). The second-difference perturbation from oracle and rounding error is at most \(3h\), less than the added positive curvature. All outputs are exact dyadic numbers defined by a deterministic oracle. Interpolate linearly on the integer intervals; if needed extrapolate using endpoint slopes, with a singleton extended as constant.

The bounded epigraph of \(\widetilde F(x)=\sum_j\widetilde F_j(a_jx)\) on \(P\) is a well-described rational polytope. Each inequality uses the sum of one scalar affine supporting piece per factor; coefficient lengths are polynomial even if there are exponentially many possible pieces. At a rational query first check the support constraints; otherwise the active scalar pieces are found by floors and the two adjacent integer queries, giving exact strong separation. A binary bound on the vertical coordinate follows from the supplied cost bounds. By [Grötschel–Lovász–Schrijver, Thm. 6.4.9](https://www.zib.de/userpage/groetschel/pubnew/paper/groetschellovaszschrijver1988.pdf) the linear epigraph minimum and a rational minimizer are computable in polynomial bit time.

Restrict to the closed unit local intervals containing the original arguments at this minimizer, and keep a singleton for an argument already integral if desired. This cell adds only integral interval bounds on the same unimodular rows. The total cost is affine on it and its vertices are integral. Explicit linear optimization on the cell gives an integral minimizer \(x^*\) of exactly the same cost. In particular this is not an integer point obtained by rounding the original LP solution.

## 3. Aligning the maxima by cancelling local tilts

For each argument \(s_j^*=a_jx^*\), choose a rational scalar supporting slope \(b_j\) of its piecewise affine convex cost on its allowed interval, so that
\[
                               \sum_j b_j a_j=0.                 \tag{1}
\]
To see existence, apply the subgradient optimality condition to the finite extrapolated objective on \(P\). The subgradient of the objective is the sum of the individual adjacent-slope intervals in directions \(a_j\), and the normal cone of \(P\) is generated by its active interval-facet normals. The latter can be included in the corresponding supporting slopes, extending the slope range downwards at a lower endpoint and upwards at an upper one. At a singleton its allowed range is all real numbers. The added vertex indicators handle the original box bounds. This works on lower-dimensional feasible faces as well, since the extrapolated objective is finite and continuous. Equation (1) is then just linear feasibility with those explicit rational slope ranges, so one can compute such slopes in polynomial bit time.

Translate \(x^*\) to zero and replace each local factor at its changed argument \(s\) by
\[
       g_j(s)=\exp[-\widetilde F_j(s_j^*+s)+\widetilde F_j(s_j^*)+b_js],
\]
zero outside the translated interval. The supporting-slope inequality gives \(0\le g_j\le1\) and \(g_j(0)=1\). The factors remain log-concave. By (1), their product equals the rationalized original weight times \(e^{\widetilde F(x^*)}\); all tilt terms cancel simultaneously. Thus the normalized tilted average is at least \(D^{-1}\), where \(D=\prod_i(u_i-l_i+1)\), from the one feasible translated zero assignment. We only keep the possibly enormous baseline \(\widetilde F(x^*)\) on the log scale.

## 4. Shape-preserving compressed log-linear messages

For a log-concave sequence \(f\in[0,1]\) with interval support and a polynomial-time arbitrary-precision log oracle there, construct a finite compressed representation satisfying
\[
                     e^{-3\eta}f-e^{-B}\le\widehat f\le f,        \tag{2}
\]
for positive rational \(\eta\le1\) and positive integer \(B\). The output is exactly log-concave and specified by \(O(1+B/\eta)\) rational log-linear pieces. The construction is polynomial in these quantities, the oracle costs, and the bit lengths of the support endpoints.

Apply the previous rounding construction to the **log** sequence with negative quadratic perturbation \(-\eta s^2/(U+1)^2\), rounding with precision \(h/4\) and an additional \(h\) downward correction. It produces an exact rational discretely concave oracle \(L\) with \(\log f-2\eta\le L\le\log f\). Find its mode by binary search on successive differences and retain the interval where \(L\ge-B\). If empty use the zero sequence. Use log levels of spacing \(\eta\) on the two monotone sides of the mode, locating crossings by exact comparisons. Keep both adjoining integer indices of each crossing as well as the endpoints and mode; interpolate consecutively kept values by chords. Consecutive kept indices a distance greater than one apart have their whole values in a common level bin; otherwise there is no interior integer. Hence the interpolation loses at most \(\eta\) in log scale, and is concave and below \(L\) because it is a polygon inscribed in a concave sequence. After exponentiating and setting everything outside the retained interval to zero, (2) follows. This is not the staircase rounding of a log-concave function, which may lose its defining shape.

Pointwise products and integer convolutions preserve log-concavity with interval support. For the convolution, its Toeplitz matrix is the product of the two original Toeplitz matrices, whose ordered two-by-two minors are nonnegative by the decreasing ratio condition and absence of internal zeros; Cauchy–Binet applies, with support finite. Supports are exact interval intersections or Minkowski sums. A point log oracle for the convolution of compressed representations is also practical in bit complexity. For a given point, intersect a pair of log-affine pieces on the summation variable, giving a contiguous integer interval of length \(M\) with summand \(e^{a j+b}\) for rational \(a,b\). Its sum is \(M e^b\) if \(a=0\), and otherwise
\[
             e^{a j_{\max}+b}\,\frac{1-e^{-|a|M}}{1-e^{-|a|}},
\]
where \(j_{\max}\) maximizes \(a j\) on the interval. One computes the logarithm to arbitrary bit precision; for small \(v>0\) use \(\log(1-e^{-v})=\log v+\log((1-e^{-v})/v)\), for large \(v\) use the rapid exponential decay, then sum the positive terms in log scale. All rational argument lengths are polynomial. The exact mathematical product/convolution of already compressed factors is thereby queried to arbitrary precision and remains log-concave before the next compression. There is no recursive approximation oracle depending on already-lost numerical comparisons.

## 5. Relative accounting through the tree

For each vertex multiply its local unaries and incoming messages, enforce the translated interval support, and convolve on \(\mathbb Z\) with its outgoing edge weight (reflected if needed). The restricted first input remains supported inside that vertex's interval at every approximation, so convolution sums over at most its original interval length. Divide by the **original** vertex interval length; at a root take this normalized sum without an outgoing edge. Products and normalized convolutions of functions in \([0,1]\) have values in \([0,1]\) and are Lipschitz in sup error, with Lipschitz error at most the sum of input errors. Each contraction uses disjoint input factors across child subtrees. Combining local factors before convolution and compressing after operations gives only polynomially many representations; each oracle queries these directly. The support endpoints remain binary-sized throughout.

If a formula uses \(g\) compressions of type (2), its approximate output lies between the exact output and the lower bound \(e^{-3g\eta}\) times that exact output minus \(g e^{-B}\). Induct by comparing first to the multiplicatively scaled exact child functions, then paying additive deficits via the Lipschitz bound; no multiplication of unverified signed lower bounds is needed. A final root product over components uses the same bound. Take \(\eta=\varepsilon/[128(g+1)]\) and \(B\ge\lceil\log_2(128(g+1)D/\varepsilon)\rceil\). The lower bound \(D^{-1}\) from §3 now makes the loss a small **relative** error and in particular guarantees a positive output. Add the error of the final log oracle, subtract \(\widetilde F(x^*)\), and account for the uniform objective perturbation \(2m\gamma\). This proves the claimed time and accuracy bounds.

The result uses separately an integral **tilt alignment** and a **log-linear** convolution representation; neither follows from the radial signed cyclic messages available in the centered case. The wrapped phenomenon of many competing winding sectors, and the computational complexity of the general random Ring-LWE problem, are not addressed.

The companion `verify_ring_lwe_unwrapped_forest_tilt.py` uses Python 3 and mpmath. It verifies exact local slope alignment in synthetic forests and checks chord compression and geometric queries, including binary-large support lengths. It does not implement or replace the cited linear optimization theorem.
