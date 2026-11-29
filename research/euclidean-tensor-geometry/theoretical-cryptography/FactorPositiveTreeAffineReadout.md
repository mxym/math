# Deterministic sparse readout of positive tree tensor networks

This is a uniform additive simulation result, not a general classical simulation of quantum circuits. It computes all heavy values of a sometimes exponentially large classical readout distribution from an explicitly supplied low-bond network. The key is pruning *relative to the unconditioned memory matrix*, not according to the probability or ordinary norm of a partial branch.

## 1. Input and theorem

Consider a rooted tree with \(N\) nodes and a fixed maximum number \(c\) of children. At node \(v\) with child memory spaces of dimensions \(D_1,\ldots,D_t\), the explicit local instrument has a finite set of outcomes \(a\) and maps
\[
 {\cal L}_{v,a}(R)=\sum_\ell K_{v,a,\ell} R K_{v,a,\ell}^{\dagger}
\]
to a memory of dimension \(D_v\). The matrices have rational real and imaginary parts; fixed algebraic-coordinate variants are discussed below. At a leaf the input is the scalar \(1\) (so a leaf can prepare any explicitly represented positive memory). The dimensions, outcome sets and Kraus matrices are all explicit. The sum over instruments need not preserve trace. At the root apply a positive semidefinite effect \(E\); the total unnormalized weight \(Z\) is positive.

From the local outcomes and child labels the root label is computed by explicit polynomial-time maps
\[
    b_v=F_{v,a}(b_1,\ldots,b_t).
\]
Labels have polynomial bit length and can be compared for equality. The only restriction on a map is **separate injectivity**: with \(a\) and all other arguments fixed, at most one value of the \(j\)-th argument leads to a specified output label. Leaf maps can label their finite outcomes arbitrarily. Typical examples are sums in \(\mathbb F_2^r\) (including any number of affine constraints), and ordered products in a finite group (not necessarily abelian), with a fixed local factor depending on \(a\).

**Theorem.** For each \(0<\epsilon<1\), a deterministic algorithm with running time polynomial in the input size and \(1/\epsilon\), for fixed \(c\), produces a sparse nonnegative subdistribution \(\widetilde p\) of root labels such that, simultaneously for every label,
\[
             0\le p(b)-\widetilde p(b)\le \epsilon .
\]
Zero estimates are implicit. The support can be kept of size at most \(D_{\rm root}N/\epsilon\), before the root effect removes additional zeros. There is no condition-number requirement, and the running time does not depend on \(1/Z\). In particular every label of true mass \(>\epsilon\) is found. The same applies to a non-normalized matrix product state or a bounded-degree tree tensor state observed in its local product outcome bases, with an arbitrarily high-rank affine readout on those outcomes.

This is an additive, not relative, estimate for individual output labels. It is not an estimate for a union of an exponentially large number of labels; that distinction will matter below.

## 2. The relative pruning invariant

Let \(R_v(b)\succeq0\) be the exact unnormalized memory for the subtree restricted to label \(b\), and \(S_v=\sum_b R_v(b)\) the unconditioned memory. The latter is directly computable without tracking labels, by the ordinary contraction
\[
    S_v=\sum_a {\cal L}_{v,a}\left(\bigotimes_{j=1}^t S_j\right).
\]
At a leaf use the scalar as input. At the root \(p(b)=\operatorname{Tr}(E R_{\rm root}(b))/\operatorname{Tr}(E S_{\rm root})\).

Fix \(\tau=\epsilon/N\). Starting at the leaves, compute an explicit candidate dictionary \(\widehat R_v\) by combining only retained child entries and the explicit local outcomes, following \(F_{v,a}\) and accumulating positive memories with the same new label. Then discard an entry when it obeys
\[
                         \widehat R_v(b)\preceq \tau S_v .
\]
This comparison uses the exact \(S_v\). Denote the retained dictionary, extended by zero, by \(\widetilde R_v\). At every node, with \(n_v\) its subtree size, we claim
\[
  0\preceq R_v(b)-\widetilde R_v(b)\preceq n_v\tau S_v
       \quad\hbox{for every }b.
\]

The lower inequality follows from positivity. For the upper one, use the exact telescoping expansion for the difference of tensor products of exact and approximate child memories, replacing one child at a time. All factors other than the replaced factor are exact or retained positive factors. Fix an output label, a local outcome and all other child labels. Separate injectivity means at most one replaced child label is possible. Its error is bounded by \(n_j\tau S_j\). Now summing the other child labels gives at most their unconditioned memories, and applying the positive map and summing over local outcomes yields a bound \((\sum_j n_j\tau) S_v\) for the whole candidate error. The one pruning operation at \(v\) contributes at most \(\tau S_v\) for this specified label. This proves the invariant, including when a label never appears in the candidate dictionary. The leaf case has exact candidates before the pruning.

There cannot be many retained entries. All candidates are supported on \(\operatorname{im}S_v\), and their sum is at most \(S_v\). Whiten them by \(S_v^{-1/2}\) on this support *only for this counting argument*. Their sum is at most identity there. Each retained positive matrix has an eigenvalue \(>\tau\), hence trace \(>\tau\). Thus fewer than \(\operatorname{rank}(S_v)/\tau\) can be retained when the support is nonzero; if \(S_v=0\) retain none. The algorithm does **not** invert \(S_v\) or need its positive eigenvalues bounded below.

Finally apply the positive functional \(\operatorname{Tr}(E\,\cdot)\) to the root invariant and divide by the exact \(Z>0\). This proves the simultaneous additive error \(\epsilon\), even when \(Z\) is extremely small.

The same proof allows bounded noninjectivity: if the \(j\)-th child argument has at most \(\kappa_{v,j}\) possible values for each fixed output and other inputs, replace its error term by \(\kappa_{v,j}n_j\tau\) in the recursion for the error coefficient. A known polynomial bound on the weighted sum of root-to-node path products of the \(\kappa\)'s lets one choose \(\tau\) correspondingly smaller and retain a polynomial-time bound. Nothing in this proof allows an arbitrary terminal predicate that merges exponentially many labels.

## 3. Bit complexity, examples, and what the guarantee gives

Every candidate pass enumerates at most the product of the child dictionary sizes times the explicit number of local outcomes. This is polynomial at bounded arity. Matrices are computed and stored exactly over the rationals. Take a common denominator at each node for its explicitly supplied matrix coefficients. Every retained or unconditioned memory entry is a sum of products involving at most two local coefficients per tree node (with scalar entries from the finite contractions); hence each subtree has a common denominator dividing the product of those node denominators squared. Each numerator has polynomial bit length, since the logarithm of the product of entry norms and dimension/outcome factors is polynomial. This bound still holds for pruned memories, which sum a subset of the same branch weights. The denominator for the pruning comparison also includes the rational \(\tau\); it is not multiplied into any stored memory. The root effect and exact normalization have the same bit bounds. A PSD test on the rational Hermitian difference can use the real symmetric embedding and fraction-free elimination: a negative diagonal disproves PSD, a zero diagonal requires its row to vanish, and a positive pivot is eliminated by the Schur complement. This handles singular reference memories. The same argument extends to any fixed explicitly represented conjugation-stable number field embedded in \(\mathbb C\), using polynomial-time exact arithmetic and sign tests in its real part; use coefficient bounds at the fixed embeddings for the bit bound.

For a matrix product or tree tensor state, fix local computational outcomes (or any explicitly supplied local bases). The corresponding amplitude matrix at a node is a Kraus operator from the child bond spaces to the parent bond space; the double-layer norm contraction is exactly the positive model above. Boundary vectors can be encoded by positive leaf memories and a final positive effect. A syndrome \(Ax=b\) over \(\mathbb F_2\) contributes a local label \(A_i x_i\) at each site; sum labels through the network. No rank bound on \(A\) is needed. In an MPS with a suffix of computational monomial Clifford gates, such as affine CNOT/X transport and diagonal phases, pull the affine test back to the input bit labels; these phases do not affect probabilities. Local measurement rotations can be absorbed into the individual tensors. This does not in general handle arbitrary noncommuting local restrictions of a stabilizer projector.

If \(p\) has at least \(1-\eta\) of its mass on at most \(K\) labels, the retained total mass is at least \(1-\eta-K\epsilon\). Normalizing the retained mass (when positive) yields total variation distance at most \(\eta+K\epsilon\), since the retained estimates are coordinatewise lower bounds. No assumption of sparsity is needed for the pointwise guarantee; sparsity is needed for this stronger distribution guarantee. Likewise, conditioning by a given positive final memory effect or by prescribed allowed local outcomes at each node is already covered exactly by the normalizing contraction. Conditioning on a rare event described by a global output-label predicate is a different matter.

## 4. Two boundaries

**Exact singleton evaluation is already \(\#P\)-hard at bond dimension one.** Take a rational product state with single-bit amplitudes \(4/5,3/5\), so a bit equals one with probability \(p=9/25\). For any binary matrix \(A\) and syndrome \(b\), introduce \(t\) independent copies of every bit and impose equality of the copies together with \(Ax=b\) on one copy. The combined event is still one affine-label singleton. Its probability is
\[
 (1-p)^{tn}\sum_{x:Ax=b}
                  \left((p/(1-p))^t\right)^{|x|}.
\]
Evaluating exactly at \(t=1,\ldots,n+1\) and interpolating recovers the entire weight enumerator on \(Ax=b\) in polynomial bit time. In particular let \(A\) be the incidence matrix of a family of three-element sets on \(3u\) points and \(b=\mathbf1\). A weight-\(u\) solution covers each point an odd positive number of times, while the total incidence count is \(3u\); it is precisely an exact cover. Thus the coefficient is \(\#\mathrm{X3C}\), which is \(\#P\)-hard. This is a polynomial-time Turing reduction and concerns exact, not additive, precision.

**Arbitrary terminal merging subsumes bounded-error randomness.** With bond dimension one, use independent fair bits, append them to the label, and at the end replace the accumulated word by the output of an arbitrary explicitly given polynomial-size Boolean computation. The mass on the terminal label one is its acceptance fraction. Thus deterministic constant-additive estimation in this unconstrained model would give deterministic simulations of all ordinary BPP decision problems. The separately injective update hypothesis prevents this from being a disguised solution of a different open problem. In particular neither boundary claims \(P\ne BQP\).

The finite companion check uses independent full and trimmed contractions on 52 rational tree instruments, including singular memories, gauges with powers \(2^{120}\), arbitrarily small scalar terminal weights, abelian and noncommutative-label cases. It tests 307 normalized root labels and the coefficient recovery in 16 complete replica enumerations.

### Related work

- [Liu and Clark, Classical simulability of Clifford+\(T\) circuits with Clifford-augmented matrix product states](https://arxiv.org/abs/2412.17209), §VI, study Pauli observables and sequential bitstring postselections with a Clifford-augmented MPS. Their exponential-cost general cases do not give the affine-label pruning result here. This note likewise does not give general stabilizer-basis sampling.
- [Pashayan, Bartlett and Gross, From estimation of quantum probabilities to simulation of quantum circuits](https://arxiv.org/abs/1712.02806), develop the distinction between marginal estimators and sampling under sparsity promises. The contribution here is the deterministic positive-matrix pruning of a whole implicit label distribution, not the generic conversion of sparse marginals to weak simulation.
- [Hunt, Marathe, Radhakrishnan and Stearns, The Complexity of Planar Counting Problems](https://arxiv.org/abs/cs/9809017), includes \(\#\mathrm{X3C}\) hardness; the interpolation is a separate short reduction to raw product-state affine readout.
