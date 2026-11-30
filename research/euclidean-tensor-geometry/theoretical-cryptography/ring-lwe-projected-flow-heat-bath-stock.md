# High-temperature discrete Gaussian stock on projected flow lattices

A spherical lattice Gaussian on the integer ring of a two-prime cyclotomic field is not a product in its ordinary power chart. It can still be generated using only scalar updates under a graph spectral condition. We give a finite-bit sampler with a precision-independent width threshold, including for fully supplied nonzero centers and a more general anisotropic **quotient** metric. This is a forward theorem, not a method for interpreting unknown-label data.

## 1. Statements

Let a finite bipartite multigraph \(G=(V_0,V_1,E)\) be supplied, with every edge oriented from \(V_0\) to \(V_1\). Write \(m=|E|\), \(N=|V_0|+|V_1|+m+1\), and let \(A\) be its signed vertex-edge incidence matrix, with signs \(+1\) at the tail and \(-1\) at the head. Put
\[
 U=\operatorname{im}_{\mathbb R} A^{\mathsf T},\quad W=U^\perp,\quad
 \Pi=P_W,\quad L=W\cap\mathbb Z^E,\qquad \Lambda=\Pi\mathbb Z^E=L^*.
\]
The asserted duality follows by testing every coordinate vector in \(\mathbb Z^E\); discreteness follows from rationality of \(\Pi\). The inputs also give \(c\in\mathbb Q^E\) and \(t_e\in\mathbb Q_{>0}\). Set \(Q=\operatorname{diag}(t_e)\). The prescribed probability of \(y\in\Lambda\) is proportional to
\[
 \exp\big(-{\cal E}(y-\Pi c)\big),\qquad
 {\cal E}(v)=\min_{g\in U}(v-g)^{\mathsf T}Q(v-g).
 \tag{1}
\]
In particular, when \(t_e=t\) this is \(e^{-t\|y-\Pi c\|^2}\). In general \({\cal E}\) is the inverse of \((\Pi Q^{-1}\Pi)|_W\) as a quadratic form: minimize in the affine space \(\Pi w=v\), or use Lagrange multipliers. This structured quotient covariance is not a claim about every covariance in a lattice basis.

Define \(a_e=e^{-\pi^2/t_e}\) and let \(B\) be the \(|V_0|\times |V_1|\) matrix with \(B_{uv}=\sum_{e=uv}a_e\), counting multiplicity. Suppose that
\[
                         \|B\|_{2\to2}\le 1/64.                 \tag{2}
\]
For every integer \(P\ge1\), there is a classical sampler with total variation error at most \(2^{-P}\), using \(N\operatorname{poly}(P+b+\log N)\) bit operations when the graph is in adjacency lists and the center and inverse widths have at most \(b\) bits per coordinate. It outputs the exact quotient coordinates of the sampled lattice point, not an approximation to a real point. The threshold (2) does not contain \(P\), a basis reduction, or a preliminary lattice sampler. Numerical widths may be arbitrarily large. The spectral condition is a promised sufficient condition; a small fixed margin permits rational upper bounds on the entries followed by an exact positive-definiteness test. The sampling bound does not charge a dense spectral certification to every draw. Rank zero and isolated vertices cause no difficulty.

The same assumptions give a randomized additive-\(\epsilon\) approximation to the **log** normalizer of (1), in time polynomial in the input length, \(1/\epsilon\) and \(\log(1/\delta)\), with failure probability at most \(\delta\). That is not a deterministic or bit-polynomial-in-\(\log(1/\epsilon)\) counting guarantee.

## 2. The exact positive integral

For each edge let
\[
 f_e(x)=\sqrt{t_e/\pi}\sum_{k\in\mathbb Z}e^{-t_e(k-x)^2}
       =1+2\sum_{j\ge1}a_e^{j^2}\cos(2\pi jx).
\]
Give the vertex torus \(\mathbb T^V\) probability Haar, and put
\[
 F(\theta)=\prod_e f_e(c_e+(A^{\mathsf T}\theta)_e),\qquad I=\int F(\theta)\,d\theta.
 \tag{3}
\]
The measure on \(\theta\) with density \(F/I\), followed by independent integer Gaussian draws \(z_e\) of weights \(e^{-t_e(k-c_e-(A^{\mathsf T}\theta)_e)^2}\), and then returning \(\Pi z\), is **exactly** (1). Representatives of angles can be chosen arbitrarily: changing them adds an integer gradient to \(z\) in distribution and cannot change \(\Pi z\).

To prove this, let \(D\) be the matrix of columns of \(A^{\mathsf T}\) after deleting one root vertex per connected component. These columns give an integral basis of \(U\cap\mathbb Z^E\): if the differences of real potentials on edges are integers, subtract their root potential on each component and use a spanning tree to see all remaining potentials are integers. The image of the vertex torus under \(A^{\mathsf T}\) is the quotient of \(U\) by that integral lattice, with probability Haar. Within each fiber of \(\Pi:\mathbb Z^E\to\Lambda\), summing over integral translates of \(U\)'s fundamental domain therefore unfolds (3) to a real integral over \(U\). Completing the square gives exactly the displayed energy (1) and a common factor. Writing \(d=\operatorname{rank}\Lambda=m-\operatorname{rank}D\), the partition function \(Z\) in (1) satisfies
\[
                        Z=\pi^{d/2}
             \sqrt{\frac{\det(D^{\mathsf T}QD)}{\prod_e t_e}}\ I.  \tag{4}
\]
Here the empty determinant is one. In detail the quotient Haar division is by \(\sqrt{\det(D^{\mathsf T}D)}\); the real Gaussian integral on \(U\) contributes
\(\pi^{(m-d)/2}\sqrt{\det(D^{\mathsf T}D)/\det(D^{\mathsf T}QD)}\). Their cancellation yields (4). Crucially the law on the torus in (3) is *not* replaced by uniform angles.

## 3. Two-block spectral contraction

All statements below hold both on the continuous torus and on any common uniform finite angle mesh, including the mesh with only one point. We can also replace \(F\) by \(F^\beta\), \(0\le\beta\le1\). Conditional on one side, vertices on the other side have independent one-angle distributions. At a vertex \(u\) these have weight the product of its incident factors to the power \(\beta\), with the other endpoint held fixed.

Every \(a_e\le1/64\) by (2). From the Fourier series, \(|f_e-1|\le 3a_e\), \(|\log f_e|\le4a_e\), and \(|(\log f_e)'|\le32a_e\). For example bound \(\sum_{j\ge1}a_e^{j^2}\) by \(a_e/(1-a_e)\) and \(\sum_{j\ge1}j a_e^{j^2}\) by \(a_e/(1-a_e)^2\). On changing one neighboring angle \(v\), the conditional log weight changes by at most \(8B_{uv}\) at each \(u\)-angle. After normalization the log ratio is at most \(16B_{uv}\) in absolute value. Its TV is therefore at most \(e^{16B_{uv}}-1\le32B_{uv}\). A telescoping sequence gives the sum over disagreeing neighbors. This is valid uniformly in the specified shifts, phases, and competing conditional laws, not just around the center.

Couple from an arbitrary initial configuration to a stationary chain using maximal couplings in each conditional product block. For the vectors \(h_i\) of probabilities of disagreement on side \(i\), a \(0\)-update gives \(h_0'\le32B h_1\), and a following \(1\)-update gives \(h_1'\le32 B^{\mathsf T}h_0'\). Thus each complete sweep contracts the \(2\)-norm of the side \(1\) vector by a factor at most \(1/4\), and a final \(0\)-update yields joint TV at most \((|V_0|+|V_1|)4^{-k}\) after \(k\) sweeps and that last update. For instance use \(\ell^1\le\sqrt{|V_i|}\ell^2\) and the initial bound \(\|h_1\|_2\le\sqrt{|V_1|}\). This proof does not require conditioning on a small total-probability event or enumerating a set of gauge configurations. In particular (2) depends on the rectangular singular norm, not either maximum row sum taken separately.

## 4. Finite updates in near-linear dimension cost

Here are details ensuring accuracy \(2^{-P}\) even on exponentially fine meshes. Use angle mesh \(2^{-H}\mathbb Z/\mathbb Z\) with \(H=O(P+\log N)\) and sufficiently many guard bits. Coordinatewise rounding down from a continuous configuration changes \(\log F^\beta\) by at most \(64m\,2^{-H}\) by the derivative bound, so rounding stationary continuous angles differs from the exact mesh stationary law by \(O(m2^{-H})\) in TV. Conditional scalar integer Gaussians at the two lifted edge angles can also be coupled at this accuracy. Indeed for parameter \(0<t\le\pi^2/\log64\) their derivative in the center, summed in absolute value, is at most \(4t\,\mathbb E|X-\mu|=O(\sqrt t+t)\), uniformly in \(\mu\). The uniform moment estimate follows by comparing unit-shell sums with Gaussian integrals, and bounding the normalizer below by a constant times \(1+1/\sqrt t\) (sum within \(1+1/\sqrt t\) of \(\mu\)). Thus the total error through the discrete output is \(O(m2^{-H})\). The angle rounding is not claimed to approximate an unquantized continuous output in TV.

One conditional mesh update need not enumerate \(2^H\) points. At a vertex of degree \(l\), use a dyadic partition into \(O(l+1)\) cells so the conditional \(\log\) weight oscillates by at most one on each cell. Use equal-size mesh cells and propose a cell with weight the conditional weight at its left endpoint; propose a uniform mesh point in that cell. Accept using the ratio to \(e\) times its endpoint weight. Every exact acceptance probability is at least \(e^{-2}\); the accepted law is the desired mesh conditional.

There is no need to evaluate an \(l\)-factor product at each of the \(O(l+1)\) endpoints. The [Jacobi triple product](https://dlmf.nist.gov/20.5.E9) gives
\[
 \log f_e(x)=C_e+
   2\sum_{j\ge1}\frac{(-1)^{j+1}a_e^{j}}{j(1-a_e^{2j})}\cos(2\pi jx),
 \quad C_e=\sum_{i\ge1}\log(1-a_e^{2i}).                     \tag{5}
\]
Aggregate the shifted complex coefficients once over the \(l\) edges; both orientations just change the sign of a scalar angle. The conditional log weight's constant is immaterial. At \(O(H+\log N)\) harmonics the total tail is at most \(2^{-H}\) after guard bits; computing all endpoints and each trial then costs \((l+1)\operatorname{poly}(H+b+\log N)\) bits. This also applies to \(F^\beta\) by scaling the log. Trigonometric arguments are reduced modulo one. If \(\pi^2/t_e\) exceeds the exponential-evaluation cutoff one may replace \(a_e\) by zero for the requested absolute arithmetic accuracy. Scaled finite categorical weights are obtained by subtracting the largest approximate log weight, after which at least one is one and arbitrarily tiny weights may be rounded to zero with a controlled absolute probability budget. For coined decisions use a finite dyadic uniform. Capping every rejection at \(O(H+\log N)\) iterations and allocating \(2^{-H}\) with extra guard bits per transition changes the final law by at most the sum of the uniform conditional errors and failure probabilities. There are \(O((|V_0|+|V_1|)(P+\log N))\) vertex updates.

The final scalar integer draws use a uniform integer proposal within distance \(O((H+1)\max(1,t_e^{-1/2}))\) of their given centers, followed by Gaussian acceptance. Their included mass is at least \(1-2^{-H}\), and the acceptance probability is bounded below by an inverse polynomial in \(H+1\) since the normalizer contains \(\Omega(1+t_e^{-1/2})\) mass. Even exponentially large numerical radii have polynomial-bit endpoints; an integer power-of-two upper bound within a constant suffices to choose a radius. Capped integer uniform selection and all Bernoulli evaluations add at most the same error budget. The sampled integer edge vector is then reduced along a spanning forest by subtracting integer vertex gradients to zero its forest coordinates. Its nonforest coordinates uniquely represent \(\Pi z\), since the kernel on \(\mathbb Z^E\) consists exactly of those gradients. This costs linear many additions of polynomial-bit integers. All sampling steps together give the claimed bit complexity. At no step does one need an output with the binary expansion of a probability exponentially long in the encoded widths.

For the log normalizer, put \(I_\beta=\int F^\beta\), \(I_0=1\), and \(K=m+1\). At \(\beta=i/K\) estimate \(I_{\beta+1/K}/I_\beta=\mathbb E_\beta F^{1/K}\) by independent samples from the mesh heat bath. The estimated random variable is in \([e^{-1},e]\) since \(|\log F|\le4m/64\), and can be evaluated by (5) including the constant. The expectation is approximated to \(O(\epsilon/K)\) with failure probability \(\delta/K\) by a polynomial number of trials, choosing the mesh and mixing error at most a sufficiently small constant times \(\epsilon/K\) and using the derivative bound also for the rounding error in that expectation. Summing the logged ratios and adding the prefactor (4) proves the second statement. Exact rational determinant evaluation is polynomial in the explicit graph and encoded widths and is only needed for the count prefactor, not draws.

## 5. The direct cyclotomic scope

For distinct odd primes \(p,r\) take \(G=K_{p,r}\), so \(\Lambda=A_{p-1}^*\otimes A_{r-1}^*\) in the array Frobenius metric. The map from integer arrays to \(\sum_{ij}z_{ij}\zeta_p^i\zeta_r^j\) kills precisely the integer row-plus-column gradients. Its canonical squared norm is \(pr\|\Pi z\|^2\): the two trace Grams on the redundant prime-root generators are \(pI-\mathbf1\mathbf1^{\mathsf T}\) and \(rI-\mathbf1\mathbf1^{\mathsf T}\), and tensor under the coprime embeddings. The tensor of the first \(p-1\) and \(r-1\) generators spans the full integer ring, by the coprime cyclotomic power chart. Consequently, for canonical squared width \(s^2\), use \(t=\pi pr/s^2\) and \(a=e^{-\pi s^2/(pr)}\). The new sufficient range is
\[
                        \pi s^2/(pr)\ \ge\ \log(64\sqrt {pr}). \tag{6}
\]
There is no aspect-ratio restriction, and no precision-dependent enlargement. Stipulated centers may be entered by rational lifts in that power chart. A scalar \(t\) given as \(\pi\) times a positive rational is covered by the same elementary exponential enclosures and width/precision bounds as rational \(t\). The forest with one row and one column gives the usual nonredundant power chart for the output. The result also applies to a known rational scaling of this ring lattice. In bounded-degree bipartite graphs (2) instead permits constant normalized width as the dimension grows. These are sufficient sampler regimes, not statements about the optimum threshold.

Known comparison: [Dyer–Goldberg–Jerrum](https://arxiv.org/abs/math/0702744) develops the dependency-matrix mixing method for spin systems; we give the two-block calculation for these circular conditionals and separately control finite mesh sampling and the discrete output. [Espitau–Wallet–Yu](https://eprint.iacr.org/2023/1654), Lemma 3.1, gives a smoothing-based approximate Gaussian projection, and §6/Corollary 2 uses factor samplers and smoothing for tensor lattices. Here the gauge is sampled from its nonuniform law, and (2) works directly from the supplied edge model; no claim is made that this range beats every tensor sampler. The elementary triangular bound from scalar normalizer errors compares \(n e^{-\pi s_{\rm array}^2}\) to the desired accuracy for a projected edge basis with Gram–Schmidt lengths at most one. This reference is only a sufficient bound for that construction, not a lower bound on its performance. The companion [narrow primal sampler](ring-lwe-primal-bipartite-narrow-gaussian.md) treats the opposite fixed-large-\(t\) range in balanced complete graphs, via a different envelope; the [circulation sampler](ring-lwe-codifferent-circulation-gaussian.md) treats the **dual** lattice \(L\). The [bipartite flow smoothing](bipartite-flow-smoothing.md) fixes a statistical window on the primal torus, rather than giving the conditional generation used here. We do not close the intervening widths by combining these statements.

In [PRSD, Definitions 6.1/6.4 and Lemmas 6.6–6.7](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf), the general reduction takes Gaussian stock on a given ideal, and also needs a decision oracle and a quantum step. The theorem above supplies classical spherical stock only on the specified integer ring (and its known scales). The anisotropic graph condition is about a **given quotient covariance**, not the independent per-place width prior or the entire elliptic stock bank. No assertion about arbitrary ideals, an unknown center, decision or search, or replacing the reduction is implied.

The companion finite checker uses only synthetic graphs to compare the determinant and positive integral against a direct projected Gaussian sum, and exercises rational conditional influence and scalar log-Fourier tails. It is not an implementation of the sampler.
