# Supplied wrapped-Gaussian forests at arbitrary points

Centered circular messages have a radial compression even at arbitrarily narrow heats. At an arbitrary response point that symmetry disappears. We give a different positive mechanism: an outgoing tree message inherits the **smaller** of the edge log-Lipschitz scale and the scale of the weights below it, and the sharply varying local factors can all be integrated over residue intervals with a relative, bit-polynomial calculation. Only the messages propagated upward need to be smooth.

## 1. Model and exact complexity parameter

Let \(q\ge2\) be binary encoded. On a supplied forest, let the vertex variables be independent uniform \(x_v\in C_q=\mathbb Z/q\). The local unary weights \(U_v\) are products of scalar factors
\[
          f_t(y-\sigma x_v/q),\qquad
          f_t(z)=\sum_{j\in\mathbb Z}e^{-t j^2}e^{2\pi i jz},
\]
with supplied binary rational \(t>0,y\) and signs \(\sigma=\pm1\). Across an edge \(vp\), the weight \(\Psi_{vp}(x_v-\sigma_{vp}x_p)\) is a product of any number of scalar factors of the same form, with one common relative sign on the edge; factors in its single scalar argument can use either overall sign. There are no other factors. All phases may be arbitrary rationals, unrelated to one another and with no given alignment.

Use the scaled circular metric \(d(x,x')=\rho(x-x')/q\), and let \(\lambda_v,\lambda_{vp}\) be certified log-Lipschitz bounds on \(U_v,\Psi_{vp}\) in this metric. One explicit choice is the sum, over their scalar factors, of \(200(1+1/t)\), so the bounds are rational and may be numerically huge. Root each tree. For each non-root \(v\) compute
\[
       L_v=\min\left\{\lambda_{vp},
                      \lambda_v+\sum_{w\text{ child of }v}L_w\right\},
       \qquad L_*=\sum_{v\text{ non-root}}L_v.                    \tag{1}
\]
There is a deterministic algorithm for the logarithm of the expectation of the supplied product, with additive error \(\varepsilon\), in bit time polynomial in the input size, \(\log q\), \(1+L_*\), and \(1/\varepsilon\). This is not a bound polynomial in the **bit length** of \(L_*\) when it is huge. The theorem provides a bit-polynomial approximation scheme when \(L_*\) is polynomially bounded. In particular it allows arbitrarily sharp edges when all the unary weights have polynomial summed log-Lipschitz bound. A sharp unary can instead be shielded by a smooth outgoing edge; the root's unary can always be arbitrarily sharp. Choosing the best single root with respect to the displayed bound can be done by trying every root, without a claim that (1) is an optimal Lipschitz estimate.

This is the normalization of a fully specified forward law. For the same declared dyadic coefficient graph with rows \(1\) and \(1-X\) whose retained difference edges form a path, it evaluates the fixed-design forward density at **every** rational response point in the indicated regime. The heat may vary by output coordinate, including extremely small heat on a difference edge. With identical heat, the theorem applies whenever \(1/t\) is polynomially bounded. It does not solve any search or decision Ring-LWE problem.

## 2. Local primitive: arbitrary widths on a binary residue interval

For a nonempty interval \(I\) of consecutive residues, possibly across the wrap, we can approximate
\[
       \log\sum_{z\in I}\prod_{i=1}^m f_{t_i}(\theta_i+\sigma_i z/q)
                                                                    \tag{2}
\]
to additive error \(\varepsilon\) in deterministic bit time polynomial in the binary input and \(1/\varepsilon\). This holds with no dependence on the numerical \(q\) or reciprocals of the heats. An empty interval is detected exactly. We prove the claim because treating a sharply varying local factor by an absolute error truncation would not suffice.

Represent \(I\) by at most two integer intervals within \([0,q-1]\), and split them wherever any \(\theta_i+\sigma_i z/q\) crosses an integer or a half-integer. There are \(O(m+1)\) pieces: every varying affine argument covers length at most one. The crossings and the resulting integer interval endpoints are rational; a boundary tie is assigned to one side. On a piece let \(k_i\) be one fixed nearest integer and \(d_i(z)=|\theta_i+\sigma_i z/q-k_i|\). Each \(d_i\) is monotone on this piece.

For \(t_i\le1\), the real Gaussian formula writes
\[
 \log f_{t_i}(\theta_i+\sigma_i z/q)
 =\tfrac12\log(\pi/t_i)-\pi^2 d_i(z)^2/t_i+\log A_{t_i}(d_i(z)),
\quad
 A_t(d)=1+2\sum_{j\ge1}
             e^{-\pi^2 j^2/t}\cosh(2\pi^2jd/t).                    \tag{3}
\]
For \(0\le d\le1/2\) this correction is increasing with \(d\) and \(1\le A_t(d)\le C_0\) uniformly for \(t\le1\), by bounding the \(j\)-th scalar terms by \(e^{-\pi^2(j^2-j)/t}\). For \(t_i>1\), keep \(\log f_{t_i}(d_i(z))\) itself as a correction. It has uniformly bounded magnitude from its Fourier absolute tail and positive lower bound at \(t\ge1\), and is decreasing with distance by [Jacobi's triple product](https://dlmf.nist.gov/20.5.E9). Thus on a piece the logarithm of the product is exactly
\[
                  C_{\rm piece}-\pi^2 Q(z)+\sum_{i=1}^m R_i(z), 
                                                                    \tag{4}
\]
where \(Q=\sum_{t_i\le1}d_i^2/t_i\) is a rational convex quadratic, \(C_{\rm piece}\) is independent of \(z\), and the \(R_i\) are monotone and bounded by an absolute constant in magnitude. Both the scalar logs and the corrections can be evaluated to \(P\) places in polynomial bit time: in the narrow case (3) use nearest-term factorization or subtract its explicit leading log exponent from the scalar log; all integer-part bit lengths are polynomial. The broad Fourier series has uniform tails.

Find an exact integer minimizer \(z_0\) of \(Q\) in this piece by checking the rounded rational vertex and both endpoints (if constant, take any endpoint). Discard points with \(Q(z)-Q(z_0)>B\), where \(B=O(m+\log q+\log(1/\varepsilon))\) is a sufficiently large integer. Compared with the **one term at \(z_0\)**, the total discarded weight is at most
\[
                   q\,\exp[-\pi^2 B+2 C_1 m]\le\varepsilon/100,
\]
using the bound \(|R_i|\le C_1\). This handles an interval missing the sharp scalar peaks and a numerically enormous baseline \(Q(z_0)\).

On the retained intervals, split the rational quadratic at its minimum and locate its successive thresholds of spacing \(\epsilon/[100(1+m)]\) by monotone binary searches; here and below \(\epsilon\) can be a chosen fixed fraction of \(\varepsilon\). Similarly locate thresholds of that spacing for each bounded \(R_i\), using comparison errors smaller than one eighth of the spacing. True monotonicity guarantees the approximate thresholds separate any values more than twice the spacing apart: a binary search may place uncertain ties on either side, but it has certified both sides up to that margin. Partition into the common refinement of all resulting integer subintervals, using the sorted union of all cuts. Each logarithm (4) varies by at most \(O(\epsilon)\) within a cell. Evaluate one term in each nonempty cell and multiply by its integer length. The number of searches and pieces is polynomial in \(m,\log q,1/\epsilon\), not a product of the per-factor bin counts. Combine by positive log-sum-exp, calculating the rational baseline and transcendental constants with enough guard bits for their polynomial integer-part lengths. Positive addition also permits the same relative accuracy over all pieces of \(I\). This proves (2). Compare the bounded-winding mechanism in [fixed latent grid contraction](ring-lwe-fixed-latent-grid-contraction.md); here the one-dimensional interval primitive is used at arbitrarily many distinct vertices of a dependent graph.

## 3. Smoothness of messages rather than smoothness of each factor

With a rooted tree write the outgoing message in the ordinary normalized form
\[
 M_v(x)=\frac1q\sum_{z\in C_q}
     \Psi_{vp}(z-\sigma_{vp}x)\, U_v(z)
                           \prod_{w}M_w(z),                      \tag{5}
\]
where \(w\) ranges over children. The root formula omits the edge and averages its local unary times the incoming messages. If input weights are not normalized, positive values still make all log comparisons meaningful.

For \(x\) and \(x'\), comparing the edge at fixed \(z\) gives a pointwise factor \(e^{\pm \lambda_{vp}d(x,x')}\); summing preserves it. Alternatively change variables by \(\sigma_{vp}(x'-x)\) inside the finite sum, keeping the edge factor exactly fixed. Comparing the product of the other factors gives factor \(e^{\pm(\lambda_v+\sum_w L_w)d(x,x')}\). Therefore \(\log M_v\) is Lipschitz with constant at most (1), inductively. Neither bound presumes symmetry, and no bound on a child message is inferred from an approximated message.

Take a common residue partition into \(O(1+L_*/\varepsilon+1/\varepsilon)\) consecutive bins of circular diameter at most \(\delta=\varepsilon/[16(1+L_*)]\) in scaled metric; if \(q\) is smaller use singleton bins. Each bin has an integer representative. Evaluate each message only at these representatives of its **parent** argument. When computing (5) at such an argument, approximate each incoming message by its already computed value at the representative of the integration bin. All the remaining factors in that bin are exactly a product of the original unary factors at \(v\) and the edge factors with shifted phases, at most polynomially many. Compute their positive sum over the bin by (2) to the requested relative log accuracy. Multiply by the representative messages, sum over bins, and divide by \(q\). For the root use exactly the same calculation without its missing edge. This is a polynomial number of calls to the local primitive at binary rational phases.

If \(E_v\) is the maximum log evaluation error at the representatives, replacement by a representative adds at most \(\delta L_v\) at other arguments, by the exact message smoothness. Products add errors and positive summation does not increase their maximum. Therefore
\[
 E_v\ \le\ \sum_w(E_w+\delta L_w)+\varepsilon_v,
\]
where \(\varepsilon_v\) includes the local primitive and log summation rounding; the root has the same bound without a propagated \(\delta L_{\rm root}\). Each branch's replacement cost is paid once, not once for every state or level below it. Choose \(\sum_v\varepsilon_v\le\varepsilon/2\) and apply the preceding \(\delta L_*\) budget. Tiny masses are handled by computing (2) on the log scale and by the maximum-shift log-sum-exp; the time depends on their encoded log magnitudes, not their reciprocal. A forest is summed by its components with this same allocated total budget. This completes the polynomial-time assertion.

## 4. What this covers in the dyadic forward law

For scalar wrapped Gaussians the explicit \(200(1+1/t)\) bound follows at \(t\le1\) by differentiation of the positive periodized real formula: \(|(\log f_t)'|\) is at most \(2\pi^2/t\) times the tilted absolute distance to the summation lifts, bounded by four by dividing by the nearest term and using \(1/2+2\sum_{j\ge1}(j+1/2)e^{-\pi^2(j^2-j)}<4\). At \(t\ge1\) use \(f_t\ge1-2\sum_{j\ge1}e^{-j^2}>1/5\) and \(|f'_t|\le4\pi\sum_{j\ge1}j e^{-j^2}<6\). The same bound holds for the scaled residue metric and for arbitrary rational shifts. Products sum their individual constants. In particular even if edge heats are exponentially small, they do not enlarge \(L_*\) when unaries are polynomially smooth; a vertex with no unary below it sends a constant, not a sharp edge profile. This is distinct from requiring the minimum heat of the whole supplied law be at least inverse polynomial.

In the coefficient grid of \((\mathbb Z/q)[X]/(X^n+1)\), the given identity row yields the unary forms, and any declared coefficient of a given row \(1-X^d\) yields a signed difference of two grid coordinates. Declaring these coordinates to form a forest gives the present law, with any supplied rational response values and any positive rational heats. In particular the fixed known rows \(1,1-X\) and omission of the one twisted wrap coefficient give the path example. Centered points and arcs with arbitrary sharp unaries at every depth can instead use [circular message compression](ring-lwe-compressed-circular-messages.md). The present argument concerns point densities, does not assume generic arbitrary arc probabilities, and does not cover arbitrary cycles or arbitrary phases with exponential \(L_*\). Standard iid public coefficients also do not have this pairwise forest scope in general; already one full scalar form has independent uniform multipliers on all its input coordinate positions. The point is a positive, bit-accurate forward mechanism with growing dependent dimension, not a procedure for unknown inputs or a complexity claim for the standard random model.

The companion `verify_ring_lwe_smoothed_forest_messages.py` uses Python 3 and mpmath. It compares synthetic shifted interval tables with direct log sums, includes a binary-large modulus and a narrow off-center interval, and checks the exact cyclic Lipschitz and accumulated message error inequalities separately. These are regression checks for the stated proof, not an attack or an implementation beyond the supplied sample models.
