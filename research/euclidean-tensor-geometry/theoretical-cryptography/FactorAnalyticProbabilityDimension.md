# Exact independent-parameter probability maps can require exponential pure output dimension

A low-dimensional pure-output compiler with independent gate parameters would be useful for classical evaluation if it preserved the decision signal and supported cheap coefficient access. Exact preservation of the **entire independently parameterized probability function** with a fixed final effect is much stronger than preserving the decision gap at a few parameters. The following two sharp dimension statements give obstructions to the former, even for elementary source computations. Neither gives a lower bound for classical decision algorithms or for approximate/gap-only compilations.

## 1. Real analytic output: an exact exponentially large minimum

For \(m\ge1\), write \(b_j(x)\) for the binary expansion of nonnegative \(x<2^j\) with exactly \(j\) bits. For \(0\le x<2^m\), let
\[
 u_x=(b_m(x),b_{2m}(x^2)),\qquad c_x=(u_x,\mathbf1-u_x)
                          \in\{0,1\}^{n},\quad n=6m.
\]
The set \(C=\{c_x:0\le x<2^m\}\) has size \(2^m\), and all words have weight \(r=3m\). Membership in \(C\) is deterministic polynomial-time: check the complements, compute the square of the initial integer, and compare. Also all unordered pair sums \(c_x+c_y\), including repeated pairs \(x=y\), are distinct as ordinary integer vectors. Indeed the first blocks of a pair sum determine \(x+y\) and \(x^2+y^2\) by binary place value, hence also \(xy=((x+y)^2-(x^2+y^2))/2\). The sum and product determine the unordered pair. No finite-field construction is needed.

Independently prepare \(n\) real qubits \(\sqrt{1-t_i^2}|0\rangle+t_i|1\rangle\), where \(t\) is near zero in \(\mathbb R^n\). Accept unless measuring these bits gives a word of \(C\). This has a uniform polynomial-size reversible implementation, using the ordinary controlled Boolean gates for the membership predicate if a single final quantum output bit is desired. Its rejection probability is
\[
 L(t)=\sum_{c\in C}\prod_{i:c_i=1}t_i^2\prod_{i:c_i=0}(1-t_i^2).
\]
The lowest-degree homogeneous Taylor term is \(P(t)=\sum_{c\in C} t^{2c}\) of degree \(2r\), where \(t^c=\prod_i t_i^{c_i}\).

Suppose the entire \(1-L(t)\) is represented near zero by **any** real-analytic vector \(F(t)\) in \(\mathbb C^D\), with \(F(0)\ne0\), and a fixed Hermitian effect \(0\preceq E\preceq I\):
\[
             1-L(t)=\frac{\langle F(t),E F(t)\rangle}{\|F(t)\|^2}.
\tag{1}
\]
The vector is not assumed multilinear, polynomial, linear in the original state, or normalized. The minimum \(D\) is exactly \(1+2^{m-1}\). With real vector and real symmetric effect the minimum is \(1+2^m\).

**Lower bound.** Put \(A=(I-E)^{1/2}\), a fixed matrix, and write the real and imaginary coordinates of \(AF(t)\) in an orthonormal basis of its output range. Their squared sum is \(\|F(t)\|^2 L(t)\), whose degree-\(2r\) leading term is \(\|F(0)\|^2 P(t)\). None of those real-analytic coordinates can have a nonzero homogeneous term of degree less than \(r\): taking the least such degree among the components would give a nonzero sum of squares in twice that degree. The degree-\(r\) parts \(h_j\) are thus a real polynomial sum of squares for \(\|F(0)\|^2P\).

We recall the elementary half-Newton-polytope argument (Reznick). For a real weighted order \(\omega\) on exponents, let \(M\) be the largest \(\omega\)-weight of a monomial occurring in any \(h_j\). The weight-\(2M\) part of \(\sum_j h_j^2\) is the sum of squares of the weight-\(M\) parts, including at least one nonzero part. It does not cancel over the reals. Hence \(M=\max_{c\in C}\omega\cdot c\). Separation by a linear functional shows that all exponents of every \(h_j\) lie in \(\operatorname{conv} C\). Its only integer points are the words of \(C\): all coordinates lie between zero and one, and an integer convex combination at either endpoint of each such interval can use only words equal to it at every coordinate. Thus each \(h_j\) is a linear combination of the monomials \(t^c\), \(c\in C\).

Let \(v_c\) be the vector of their coefficients for \(t^c\). The distinct pair sums proven above imply that the coefficient of \(t^{2c}\) determines \(\|v_c\|^2=\|F(0)\|^2\), and every coefficient of \(t^{c+d}\) for \(c\ne d\) gives \(\langle v_c,v_d\rangle_{\mathbb R}=0\). There are \(2^m\) nonzero orthogonal real vectors, so \(2\operatorname{rank}_{\mathbb C}(I-E)\ge2^m\), or \(\operatorname{rank}_{\mathbb R}(I-E)\ge2^m\) in the real case. Also \(AF(0)=0\), since \(L(0)=0\), and \(F(0)\ne0\) gives one more dimension. The argument actually needs only agreement of the first rejection jet through total degree \(2r\), with no lower-degree terms.

**Upper bound.** For each codeword use the real-analytic local amplitude \(a_c(t)=\prod_{i:c_i=1}t_i\prod_{i:c_i=0}\sqrt{1-t_i^2}\). Its squared value is that word's probability. One real accepting coordinate \(\sqrt{1-L(t)}\), analytic near zero, and the \(2^m\) real rejecting coordinates \(a_c(t)\) give norm one. In complex output, put these rejecting amplitudes in pairs \(a_c+\mathrm i a_d\), with no cross term in squared magnitude. In each case accept by projection to the first coordinate. Thus the bounds are sharp as local analytic representations, without claiming a small circuit for an explicit exponentially long vector. For comparison on the tied-angle curve \(t_i=\sin\theta\), the same loss is just \(2^m\sin^{2r}\theta\cos^{2(n-r)}\theta\), representable near zero with **two real coordinates** by the signed square root of this one term and the standard accepting square root. The independent parameters are essential to the lower bound.

## 2. Entire holomorphic output for complex product parameters: all essential bits count

Now let \(f:\{0,1\}^n\to[0,1]\) be a fixed acceptance rule, with \(k\) essential bits (there is a pair of strings differing only at such a bit on which \(f\) differs). Independently supply the input qubits \((|0\rangle+z_i|1\rangle)/\sqrt{1+|z_i|^2}\) for \(z_i\in\mathbb C\). The acceptance probability on these inputs is
\[
     \frac{\sum_{s\in\{0,1\}^n} f(s)\prod_i |z_i|^{2s_i}}
          {\prod_i(1+|z_i|^2)}.
\tag{2}
\]
Any representation by a fixed effect on a pure vector \(F(z)\in\mathbb C^D\) of entire holomorphic amplitudes, normalized by its own norm, needs \(D\ge2^k\). This includes raw polynomial amplitudes of any degrees (particularly a fixed linear map applied to an unnormalized product input). Equality of probabilities need only hold on a nonempty open subset where the denominator of the representation is nonzero. The bound is sharp: ignore all inessential sites, and use the unnormalized \(k\)-qubit product vector with diagonal effect \(f\).

**Proof.** In independent \(z,w\), write \(K(z,w)=\widetilde F(w)^T F(z)\) and \(N(z,w)=\widetilde F(w)^T EF(z)\), with tildes conjugating Taylor coefficients. Define
\[
        G(z,w)=\prod_i(1+z_iw_i),\qquad
        P(z,w)=\sum_s f(s)\prod_i(z_iw_i)^{s_i}.
\]
Equality on an open subset with \(w=\bar z\) gives the entire identity \(G N=P K\): change variables \(z=a+\mathrm i b,w=a-\mathrm i b\) and use the power-series identity on a real open set of \((a,b)\). For an essential bit \(i\), the restriction of \(P\) to \(w_i=-1/z_i\) with \(z_i\ne0\) is the nonzero difference polynomial of its two slices (up to sign); the other monomials are independent. Therefore \(K\) is zero on that hypersurface: first wherever \(P\ne0\) there, and then everywhere by the holomorphic identity on its connected parameter domain. For polynomial amplitudes this is equivalently divisibility of \(K\) by \(1+z_iw_i\): the quotient ring by that factor is a polynomial ring in the other variables with \(z_i\) inverted, so substitution \(w_i=-1/z_i\) has precisely this kernel.

For every essential coordinate, pick a generic positive real \(r_i\) and its alternative \(-1/r_i\); pick unchanged real coordinates for the rest. At all \(2^k\) resulting real points, \(F\) is nonzero for a generic choice. In fact the substitution corresponding to each choice is a real analytic diffeomorphism onto a real open orthant in the coordinates being varied; no nonzero entire component can vanish identically on that real open set. The nonzero set is open dense, and finitely many such sets intersect. At two different points at least one essential coordinate is a reciprocal pair with product \(-1\). The corresponding values of \(F\) are orthogonal by the vanishing of \(K\). Thus \(D\ge2^k\).

### Fixed linear postselection on one input copy

If \(F(z)=B\bigotimes_i(1,z_i)\) with \(B\) a fixed linear map, then \(K,N\) each have degree at most one separately in every \(z_i,w_i\). Let \(I\) be the essential sites and \(J\) the rest. The primitive, pairwise distinct factors \(1+z_iw_i\) for \(i\in I\) divide the polynomial \(K\); after dividing, degree additivity leaves a kernel \(S\) depending only on the other coordinates. Hence
\[
                 K=G_I S,\qquad N=P_I S ,
\]
where \(G_I\) and \(P_I\) use only the essential bits. The formula for \(N\) follows by cancelling the unused denominator \(G_J\) from \(P=P_I G_J\) and then \(G_I\) from the identity. Comparing coefficient matrices yields
\[
             B^\dagger B=I_I\otimes W,\qquad
             B^\dagger EB=\operatorname{diag}(f_I)\otimes W
\]
for a positive semidefinite matrix \(W\) on the inessential bits. Positivity follows from the first displayed matrix. When all bits matter, \(W\) is a positive scalar: a successful branch preserving the whole probability has **constant success** and is proportional to an isometry on the full input space. This corollary assumes one-copy fixed linear postselection; the dimension theorem above does not assume it.

## Limits, references and replay

These are statements about pure analytic amplitude maps and fixed effects. With an arbitrary mixed output, for example, the diagonal qubit state with entries \(p,1-p\) represents any probability \(p\), without asserting that its preparation is classically easy. Allowing the effect to depend arbitrarily on parameters, enforcing only approximate or target-point agreement, or making the selected denominator vanish at the distinguished real anchor also changes the hypotheses. In particular the real lower bound in §1 uses a high-order rejection term and does not imply hardness at constant additive error. The complex and real assertions have different input domains and regularity hypotheses.

* [Reznick, Extremal PSD Forms with Few Terms](https://www.math.ucdavis.edu/~deloera/MISC/LA-BIBLIO/trunk/ReznickBruce/Reznick3.pdf), Theorem 1, is the standard Newton support constraint used above. [Chua, Plaumann, Sinn and Vinzant, Gram Spectrahedra](https://arxiv.org/abs/1608.00234) describe the associated Gram-rank viewpoint.
* [Bluhm, Rauber and Wolf, Quantum compression relative to a set of measurements](https://arxiv.org/abs/1708.04898) study quantum/classical channel compression for selected measurement statistics. Those encoders need not be pure holomorphic amplitude maps on a product chart. The present restrictions and sharp examples concern a different type of proposed exact circuit compilation.

Run `python3 verify_factor_analytic_probability_dimension.py` in ordinary mode for exact code/sum uniqueness, symbolic rejection jets, and off-diagonal product-kernel tests. The replay illustrates the algebra; the universal bounds follow from the proofs.
