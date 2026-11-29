# Radius-two readout for uniformly near normed quaternion tensors at exponential precision

A real four-dimensional amplitude tensor that is uniformly exponentially close to the product norm on **all independent input angles** can be evaluated from only quadratically many basis entries. This result does not assume a global derivative-axis gap. The required norm guarantee is about the entire tensor, not just coefficient-query noise, a tied-angle slice, or one chosen output. It is not an arbitrary BQP compiler.

## Theorem

For \(n\ge1\), let \(F:(\mathbb R^2)^n\to\mathbb H\) be real multilinear and suppose at all unit pairs
\[
                     \big||F(v)|^2-1\big|\le\epsilon .
\tag{1}
\]
There are absolute \(c,C>0\) such that, if
\(\epsilon\le c\,2^{-8n}(n+1)^{-4}\), there is a deterministic evaluator from \(1+n+\binom n2\) exact basis entries with uniform error at most
\[
                       C n^2\,2^{4n}\sqrt\epsilon.
\tag{2}
\]
The entries are at zero, one or two \(e_1=(0,1)\) input sites, with \(e_0=(1,0)\) elsewhere. If each entry has additive error at most a sufficiently small \(\delta\), the bound is \(C n^2(2^{4n}\sqrt\epsilon+\delta)\). With polynomial bit precision in the entries and the explicitly represented input pairs, the evaluator has polynomial bit cost. The case \(\epsilon=0\) is the [exact quaternion theorem](FactorQuaternionNormedTensor.md).

The proof first obtains a global nearby exact word by analysis, without needing to find its order. The small **local pair errors** of that order, rather than its larger accumulated approximation error, convert the existence proof to an efficient quadratic-entry extractor.

## 1. At each angle the product of opposite direction errors is small

Write \(v_i=(\cos\theta_i,\sin\theta_i)\), \(g=|F|^2\), \(Q=F/\sqrt g\), and \(V_i=Q^{-1}\partial_i Q=\operatorname{Im}(\bar F\partial_i F)/g\). These pure imaginary derivatives have norm \(1+O(\epsilon)\), and their derivatives up to any fixed order are uniformly bounded by absolute constants. These follow by differentiating a multilinear tensor at rotated unit pairs, using \(g\ge1-\epsilon\). Specifically, an angular derivative of \(F\) is another value at unit pairs; first and mixed second derivatives of \(g\) are \(O(\epsilon)\) by the signed squared-norm tests described below. The numerator of \(V_i\) is exactly constant along \(\theta_i\), since \(\partial_i^2F=-F\), proving \(\partial_i V_i=O(\epsilon)\).

Put \(E_{ij}=\partial_i V_j\). The identities
\[
   E_{ij}=Q^{-1}\partial_i\partial_jQ-V_i V_j,\qquad
   E_{ji}-E_{ij}=[V_i,V_j]
\tag{3}
\]
are direct differentiations. At any angle, let \(A=F\), \(B_i=\partial_iF\), \(D=\partial_i\partial_j F\), and \(u_i=V_i/|V_i|\). Comparing the squared lengths of normalized pair sums and differences gives \(\langle A,B_i\rangle=O(\epsilon)\) and \(\langle B_i,D\rangle,\langle B_j,D\rangle=O(\epsilon)\). In the normalized four signed combinations \((A+s B_i+t B_j+stD)/2\), the Fourier coefficient with sign \(st\) gives \(\langle A,D\rangle+\langle B_i,B_j\rangle=O(\epsilon)\). With \(w=Q^{-1}D\), these imply \(\operatorname{Re}w=-\langle u_i,u_j\rangle+O(\epsilon)\), that its imaginary part has inner products \(O(\epsilon)\) with both axes, and \(|w|^2=1+O(\epsilon)\). Replacing \(D\) with \(\partial_i\partial_j Q\) and \(u_i,u_j\) with \(V_i,V_j\) costs \(O(\epsilon)\), by the same bounds on derivatives of \(g\).

Let \(s=|u_i\times u_j|\). If \(s\le\sqrt\epsilon\), then \(|\operatorname{Im}w|=O(\sqrt\epsilon)\), so \(w\) is near both ordered products. If \(s>\sqrt\epsilon\), its imaginary component in the plane of the axes has size \(O(\epsilon/s)\), while its remaining signed perpendicular component has squared length \(s^2+O(\epsilon+\epsilon^2/s^2)\). Taking the nearer sign gives an \(O(\epsilon/s)\) approximation to one of \(u_i u_j,u_j u_i\). By (3), for \(s\le\sqrt\epsilon\) both directional errors are \(O(\sqrt\epsilon)\). For \(s>\sqrt\epsilon\) one is \(O(\epsilon/s)\) and the other is \(O(s+\epsilon/s)=O(s)\), since their difference is a commutator with norm \(O(s)\). In particular, at **each** angle
\[
                          |E_{ij}|\,|E_{ji}|=O(\epsilon).
\tag{4}
\]
The smaller direction might vary with angles; the argument does not assume a nonzero commutator or a common local order.

## 2. A polynomial product bound chooses one globally small direction

Set \(M_j=\operatorname{Im}(\bar F\partial_jF)\) and \(N_{ij}=g\partial_i M_j-(\partial_i g)M_j\), so \(E_{ij}=N_{ij}/g^2\). Introduce \(z_l=e^{2\mathrm i\theta_l}\). The components of \(M_j\) and \(g\), and their angular derivatives, have Laurent exponents in \([-1,1]\) in each \(z_l\): each factor of \(F\) or a derivative has frequencies \(\pm1\) in \(\theta_l\), and products add those frequencies. Thus \(N_{ij}\) has Laurent exponents in \([-2,2]\) in each coordinate, and \(p_{ij}=|N_{ij}|^2\) has Laurent exponents in \([-4,4]\) (sum of squares of real components on the torus). Multiplication by a modulus-one monomial makes each \(p_{ij}\) a polynomial of degree at most eight in every coordinate without changing sup norms or torus Mahler measures.

The elementary product bound for nonzero polynomials \(a,b\) of partial degrees at most eight is
\[
             \|ab\|_\infty \ge 2^{-16n}\|a\|_\infty\|b\|_\infty
\tag{5}
\]
on the product circle. In one variable, factor the polynomial into roots and use \(|e^{it}-r|\le2\max(1,|r|)\); Jensen's formula gives \(\|a\|_\infty\le2^{\deg a}M(a)\), where \(M(a)=\exp\int\log|a|\). Iterating the logarithmic inequality through successive circle variables gives \(\|a\|_\infty\le 2^{8n}M(a)\). Logarithms are integrable for a nonzero polynomial (as also follows by slicing and the one-variable root formula), and exceptional identically zero slices can be omitted. Now \(M(ab)=M(a)M(b)\le\|ab\|_\infty\), proving (5). The same argument applies to Laurent polynomials after monomial clearing.

By (4) and the two-sided bound on \(g\), \(\|p_{ij}p_{ji}\|_\infty=O(\epsilon^2)\). By (5) and taking square roots of the two squared norms, for every pair at least one orientation satisfies
\[
                  \|E_{ij}\|_\infty\le d,\qquad
                  d=C_0\,2^{4n}\sqrt\epsilon,
\tag{6}
\]
with a fixed absolute \(C_0\). Zero numerator polynomials are immediate. Choose such an orientation \(i\to j\) for every pair as a proof device. We will never search for these global sup norms in the algorithm.

## 3. Acyclic order after softening triangle edges

Assume \(d\) is sufficiently small, as follows from the hypothesis. A small directed error has **small derivatives of the same order** here. If \(\|E_{ij}\|_\infty\le d\), then \(\|N_{ij}\|_\infty=O(d)\). With all other angles fixed, each component of \(N_{ij}\) is a trigonometric polynomial of degree at most four in the selected angle. Each Fourier coefficient is bounded by its sup norm, so its derivative is \(O(d)\), with an absolute constant. Differentiating \(E_{ij}=N_{ij}/g^2\) uses only a bounded derivative of \(g\) and gives \(\|\partial_l E_{ij}\|_\infty=O(d)\).

If \(i\to j\to k\to i\) is a directed triangle, differentiate
\(\partial_j V_i=[V_i,V_j]+E_{ij}\) in \(k\), using
\(\partial_k V_i=E_{ki}\) and \(\partial_k V_j=[V_j,V_k]+E_{jk}\), and interchange mixed derivatives. Equation (6) and this derivative bound give
\[
                     [V_i,[V_j,V_k]]=O(d)
\tag{7}
\]
uniformly, and cyclically. This forces **all three** ordinary commutators to be small uniformly, even though they need not be separated from zero.

To see this, start at any fixed angle and vary \(\theta_j\) by \(t\), leaving the others fixed. Write \(W=V_j(0)\) in this local coordinate and \(Z=V_k(0)\). Over a bounded interval \(V_j(t)=W+O(\epsilon)\), since \(\partial_j V_j=O(\epsilon)\), and \(V_k(t)=Z+O(d)\), since \(\partial_jV_k=E_{jk}\). Also
\(\partial_j V_i=[V_i,W]+O(d)\) from (3), and hence
\[
          V_i(t)=e^{-t W}V_i(0)e^{t W}+O(d).
\]
This estimate follows by differentiating the conjugated vector; unit quaternion multipliers do not amplify the error. Take \(t=\pi/(4|W|)\), bounded because \(|W|=1+O(\epsilon)\). Conjugation then rotates the imaginary vectors by a right angle about the line of \(W\). With \(N=W\times Z\), (7) at times zero and \(t\), and \([a,b]=2a\times b\), say that both the initial and the rotated \(V_i(0)\) have cross product with \(N\) of size \(O(d)\). If \(N\ne0\), its line is perpendicular to \(W\), so the squared projections of those two vectors onto the line of \(N\) sum to at most \(|V_i(0)|^2\). At least one cross product therefore has norm at least \(|N||V_i(0)|/\sqrt2\). Thus \(|N|=O(d)\), which bounds \([V_j,V_k]\) at the arbitrary angle, also covering \(N=0\). The cyclic arguments bound the other two edges. By (3), a triangle edge can be reversed at a cost \(O(d)\) in its previously uncontrolled derivative.

Order the vertices of the orientation tournament by decreasing outdegree, breaking ties arbitrarily. An edge \(i\to j\) not in any directed triangle must go forward: every out-neighbor of \(j\) is also an out-neighbor of \(i\), or would close a triangle, and \(i\) also has \(j\) itself. Thus only original triangle edges can be reversed. The resulting total order \(\pi\) satisfies \(\|E_{ij}\|_\infty=O(d)\) for each earlier \(i\), later \(j\). This order is still an existence proof.

## 4. From the word to a computable receiver

Use \(U_i=V_i(0)/|V_i(0)|\) at the actual all-zero-angle anchor. Set the angles one by one in the total order found in the proof, keeping all later angles zero. Along the \(j\)-th segment, \(V_j\) differs from \(U_j\) by \(O(nd)\), integrating earlier-coordinate and self derivative bounds over angles of absolute length at most \(\pi\), and using the norm correction \(O(\epsilon)\). The equation \(\partial_j Q=Q V_j\) differs from right multiplication by \(e^{\theta_j U_j}\) by at most the integrated generator error, by the same unit-multiplier argument. Over \(n\) segments the error is \(O(n^2d)\), and replacing \(Q\) by \(F\) costs \(O(\epsilon)\). Therefore the exact normed word
\[
                Q(0)\prod_{j\in\pi}(a_j+b_jU_j)
\]
has uniform distance at most \(\eta=C_1 n^2 2^{4n}\sqrt\epsilon\) from \(F\). This conclusion includes the radius-two basis entries, but neither \(Q(0)\), the axes, nor the global orientation need be given to the evaluator.

Recover the order without estimating any global derivative norms. The unit leading \(Q(0)\) and axes \(U_i\) come from the empty and singleton entries: normalize \(F_\varnothing\), and normalize \(\operatorname{Im}(Q(0)^{-1}F_{\{i\}})\). All normalizers are bounded below by an absolute constant. At each pair, the proof order satisfies
\[
       \left|Q(0)^{-1}F_{\{i,j\}}-U_iU_j\right|=O(d)
             \quad\hbox{when \(i\) precedes \(j\) in that order}.
\tag{8}
\]
Indeed (3) gives this first for \(Q^{-1}\partial_i\partial_jQ\) and \(V_iV_j\) at the anchor because \(E_{ij}=O(d)\); switching to the raw pair entry and unit axes costs \(O(\epsilon)\). Thus (8) has no accumulated factor \(n^2\).

Set a threshold \(C_2(d+\delta)\) with \(C_2\) a sufficiently large fixed constant. Compare the measured \(Q(0)^{-1}F_{\{i,j\}}\) to both candidate ordered products, using the estimated \(Q(0),U_i\); constrain the order only when exactly one is within that threshold. The proof order always passes, since input perturbations of size \(\delta\) change each of these local comparisons by \(O(\delta)\). The constraints are acyclic. In any unconstrained pair both candidates pass, so the true commutator has size \(O(d+\delta)\). Topologically sort, and use that order in the word. To get from the proof order to this order, move each next vertex left across incomparable vertices, using at most \(\binom n2\) swaps. Each costs at most the corresponding commutator bound, since the other quaternion factors have unit norm. Using the estimated normalized axes and initial unit costs another \(O(n\delta)\) by norm multiplicativity. Together with the word error from §4, this proves (2) and its noisy extension. Arithmetic with precise rational intervals uses squared distances (uncertain comparisons may both pass by protecting the true candidate with a slightly larger threshold); the finite normalizations and final word can be approximated to any required polynomial bit precision. An upper bound on the relevant tolerance \(\epsilon\) can be rounded up to a power of two, so there is no need to compute exponential-size trigonometric or Mahler data.

This gives a concrete conditional bridge: a uniform compiler to four real output coordinates, with the prescribed exponentially accurate **all-angle** norm promise, classically available queried entries and a retained decision gap, would now permit deterministic polynomial-time readout even without the earlier [separated-axis condition](FactorQuaternionNearNormGaps.md). No such general BQP compiler is obtained here. The exponential dimension obstructions to some exact all-parameter pure-output representations and the polynomial-dimensional near-norm sketches have different hypotheses, and do not give this compact approximation for arbitrary circuits.

The product estimate uses the classical Mahler measure (see [Mahler, On Two Extremum Properties of Polynomials](https://carmamaths.org/resources/mahler/docs/150.pdf)); the short multivariable proof is included above. Run `python3 verify_factor_quaternion_exponential_stability.py` for exact checks of the polynomial-degree accounting, the tournament adjustment, and the quarter-turn triangle estimate. Those checks are independent of the analytic argument.
