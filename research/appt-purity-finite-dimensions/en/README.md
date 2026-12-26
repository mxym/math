# Absolute PPT and absolute separability

**Yongxian Zhang** · AI-assisted research drafts · [Rank and two-level results](rank-guide.md) · [Full index in Chinese](../README.md)

A positive operator is **absolutely PPT** (APPT) if every global unitary conjugate has positive semidefinite partial transpose. It is **absolutely separable** (AS) if every such conjugate is separable. Throughout this guide the spaces are complex, $2\le m\le n$, $N=mn$, and we allow positive scalar rescaling.

The central question is whether APPT implies AS for every spectrum. These drafts give exact results on particular families and bounds valid in every dimension. **The general question remains open here.** The proofs have not had independent peer review or Lean verification. No claim of priority is made.

For background see [Open Quantum Problem 15](https://oqp.iqoqi.oeaw.ac.at/separability-from-spectrum), [Hildebrand's APPT criterion](https://arxiv.org/abs/quant-ph/0502170) and [Johnston's theorem for two rows](https://arxiv.org/abs/1309.2006).

### New proofs for particular orientations and centered spectra

* [Five-dimensional Weyl–Bell basis](../weyl-five.md). Nine inequalities suffice for separability, covering every APPT diagonal state and every coefficient permutation in this basis. The [certificate](../weyl-five-check.py) uses exact arithmetic. [Examples outside the line cone](../weyl-lines.md) include three [direct reconstructions](../weyl-examples-check.py) in dimensions four and five.
* [Standard ququart Weyl–Bell basis](../weyl-four.md). Six inequalities in the ordered coefficients guarantee separability. In particular APPT implies separability in this basis. The [finite proof](../weyl-four-check.py) uses only integer operations for the comparisons. The conclusion allows all coefficient permutations within the basis.
* [Centered cubic comparison](../cubic-center.md). The sharp APPT radius for perturbations measured modulo a scalar extends through $q=3/2$. At that endpoint it is $(36/5)^{1/3}$. The AS radius in the additional interval is open here for $m\ge3$.
* [Local symmetry](../local-symmetry.md). One spectral inequality suffices for separability if all nonzero invariant subspaces on the larger factor have dimension at least $m^2$. Irreducibility on either side suffices for the centered bounds through $q=3/2$.

## 1. Three choices of starting point

### How many eigenvalues can move independently?

Take $m\ge3$, orthonormal $x,y,z$ and $\alpha,\beta,\gamma\ge0$. For
$$
 T=I+\alpha xx^*+\beta yy^*+\gamma zz^*
$$
APPT and AS are both equivalent to
$$
 \boxed{\alpha^2+\beta^2+\gamma^2+\alpha\beta\gamma\le4.}
$$
For instance, $(\alpha,\beta,\gamma)=(1,1,1)$ is on the boundary. Putting $\gamma=0$ gives the entire quarter disk for the two nonnegative deviations. On $3\times n$ one can also allow arbitrary intermediate eigenvalues when the six smallest are equal and positive. Divide by their common value and use the three largest eigenvalues minus one in the test.

Read the [disk proof](disk.md), its [two-row lemma](allocation.md) and the [three-deviation theorem](three.md). The last step of the disk proof has a [fixed polynomial certificate](../upper-coefficients.md) and an alternative integer interval calculation. Both are included in Section 3 below. The proof for three deviations uses the disk at the boundary.

For $m\ge4$, take $X\succeq0$ with at most five nonzero eigenvalues, padded to $a\ge b\ge c\ge d\ge e\ge0$. Set $s=\mathrm{Tr}\,X^2$. If $s\le40/(9+\sqrt{17})$, or $e=0$ and $s\le625/196$, the common APPT and AS test for $I+X$ is
$$
 \boxed{16-4s-4a(bc+de)+(be-cd)^2\ge0.}
$$
The [fixed-weight proof](../weighted-spectra.md) gives [four](../weighted-spectra.md#5-four-independent-upper-deviations) and [five](../weighted-spectra.md#6-five-independent-upper-deviations) distinct deviations on the APPT boundary outside every Schatten guarantee ball with the same rank limit. The AS conclusion still has the stated restriction on $s$. Use the [rational calculator](../weighted-spectra.md#testing-rational-examples) for one to five upper deviations in local dimensions at least four.

### How large can one ordered eigenvalue be?

For each $1\le k<N$ let $c_k$ be the least possible low-to-high ratio in a two-level APPT spectrum with $k$ high entries. The [ordered spectrum theorem](extrema.md) computes $c_k$ from a matrix of order at most three. Write $A_k=(k+(N-k)c_k)^{-1}$. Among all trace-one APPT states,
$$
 \max\lambda_k=A_k,\qquad \min\lambda_{k+1}=c_k A_k,\qquad
 \max\sum_{j=1}^k\lambda_j=kA_k.
$$
Each extremum has the same unique **ordered spectrum**. It contains $k$ copies of $A_k$ and $N-k$ copies of $c_k A_k$. Attainment by AS is proved in [specified ranges](extrema.md#5-ordered-eigenvalue-bounds-and-uniqueness). For example, the case $m\ge4,\ k=4$ is left open in this argument. Run the [calculator](../two-level-extrema.py) from the parent directory to get rationally enclosed values and a conservative flag for AS attainment.

~~~sh
python3 -B two-level-extrema.py 4 7 4 --digits 15
~~~

The [kernel theorem](extrema.md#6-kernel-multiplicity) gives a separate sufficient condition. If the partial transpose of a nonzero APPT operator has nullity at least two in any orientation, the entire orbit is separable. The high and low eigenvalues must have prescribed multiplicities or larger and ratio $(m+1)/(m-1)$. Separability at a minimizing orientation itself follows from [Mergen's local minimum theorem](https://www.gokhanmergen.com/agentic-information-theory/papers/absolute-separability-povm-bounds.html).

### How much positive perturbation is safe?

Let $K_r=r(r-1)/2$, $X\succeq0$ and $1/p+1/q=1$. The largest radius guaranteeing APPT for **every** $I+X$ with $\|X\|_q\le R$ equals the largest such AS radius. For all Schatten exponents $1\le q\le\infty$ it is
$$
 R=\min_{2\le r\le m,\ r\in\mathbb Z} r/K_r^{1/p}.
$$
The [moment theorem](moments.md) proves the dual formula for the negative eigenvalue magnitudes $\mu_i$ of trace-one block-positive operators,
$$
 \max_W\sum_i \mu_i(W)^p=\max_{2\le r\le m,\ r\in\mathbb Z}K_r r^{-p},
 \qquad 1\le p<\infty .
$$
Its proof uses the [marginal inequalities](triangular.md), [marginal purity](half.md) and [disk theorem](disk.md). Equality of the two radii is a statement about balls. An individual APPT spectrum outside the ball needs a separate argument.

With $\mathrm{rank}\,X\le k$, the [rank guide](rank-guide.md) gives equality of the two sharp radii for **all ranks through $q=18/7$**, and at every exponent when $k\ne4$ or $m\le3$. The remaining radius range is $m\ge4,\ k=4,\ q>18/7$. For example, at $q=2$ the radius is $\sqrt{2r/(r-1)}$ for the largest $r\le m$ with $K_r\le k$. See [the formulas](rank.md) and [the graph argument](../colex-radius.md).

For two levels the [current coverage](rank-guide.md#2-two-levels-and-ordered-extrema) leaves $k=4<K_m$ and $3\le N-k<\min(1891,m(m+1)/2)$ undetermined. The [subunital comparison](../normalized-marginal.md) and the [positive eigenvalue bound](../positive-slots.md) impose additional restrictions on possible witnesses.

## 2. Uniform bounds in all dimensions

* **Free scalar center.** For $X\succeq0$ set $d_q(X)=\min_c\|X-cI\|_q$. The [sharp common APPT and AS radii](../centered-schatten.md) for $I+X$ are obtained for $1\le q\le4/3$ and $2\le q\le\infty$, and for every exponent in two rows. The same note gives a test with independent positive and negative norm budgets. At $q=2$, for a positive matrix with decreasing spectrum $\lambda$ the sharp sufficient condition is
$$
 \sum_i(\lambda_i-\bar\lambda)^2\le\frac{m+1}{m-1}\lambda_N^2 .
$$
The [boundary classification](../compatible-minors.md#5-all-boundary-spectra-of-the-variance-criterion) gives the unique nonzero ordered contact spectrum up to scaling. The [shared-decomposition theorem](../compatible-minors.md) handles all two-by-two minors across a specified partition of the rows at once under stated spectral conditions.

* **Sharp inertia bound.** Let $p$ and $q$ count strictly positive and strictly negative eigenvalues of a bipartite entanglement witness. Then $q\le\lfloor(p-1)^2/4\rfloor$. The [proof and sharp examples](../bilinear-inertia.md) determine the entire local support at equality. No witness with $p\le4$ detects PPT. A [witness with $p=5$ detecting APPT](../five-positive.md) must itself be supported on a $3\times3$ tensor product. The case inside those supports remains open here. See also the [convex spectral compression](../local-spectral-compression.md) to local dimensions at most $\lfloor\sqrt{2pq+1}\rfloor$.

* **Single quadratic tests.** A state admits a pure-state decomposition on each individual linear combination of the two-by-two minors, in every global orientation, exactly when $\lambda_1\le\lambda_{N-1}+2\sqrt{\lambda_N\lambda_{N-2}}$. The [proof](../single-quadric.md) includes a weighted singular-value bound. The decomposition can depend on the chosen equation. A common decomposition for all equations would give separability. The [optional NumPy diagnostics](../bilinear-check.py) for these results check finite examples only.

* **APPT and purity.** For a trace-one APPT state, $\mathrm{Tr}\,\rho^2\le1/(mn-1.01)$ implies AS. The [proof](../uniform-purity.md) gives a quantitative approximation of a block-positive operator near maximal Frobenius norm by a global unitary conjugate of a pure partial transpose. See the [hyperplane estimates](../hyperplane-ball.md) and the [sharp bound at a large Schmidt coefficient](../hyperplane-sharp.md).
* **PPT with a positive perturbation.** Suppose $X\succeq0$, $\|X\|_{\mathrm F}^2\le2.10$ and $E=E^*$ with $\|E\|_{\mathrm F}\le0.0005$. If $I+X+E$ is PPT it is separable in that orientation. The [cubic proof](../cubic-radii.md) also classifies the supporting functionals.
* **PPT with a subtraction.** For $0\preceq X\preceq bI$ the [two-eigenvector theorem](../two-modes.md) applies to $b\le1/32$, $b\,\mathrm{Tr}\,X\le2$. Without a trace bound, $b\le1/60$ and $\|X\|_{\mathrm F}^2\le2.04$ suffice by the [two-coordinate calculation](../joint-compression.md). Both give separability when $I-X$ is PPT.
* **Both signs.** For $X=X_+-X_-$ with positive and negative parts, $\|X\|\le1/100$ and $(\|X_+\|_{\mathrm F}+\|X_-\|_{\mathrm F})^2\le2.04$ suffice for the same conclusion. See the [full table](../joint-compression.md) and the [adaptive comparison](../adaptive-comparison.md) for a separate linear error bound.

## 3. Reproducing the finite checks

Run all 31 arithmetic checks from the parent directory with Python 3.10 or newer. They use only the standard library.

~~~sh
python3 -I -B verify-spectral-families.py
~~~

See the [proof and certificate guide](rank-guide.md#3-reading-the-longer-proofs) for the newer arguments. To rerun just the original seven checks with assertions enabled, use

~~~sh
python3 -B upper-end-check.py
python3 -B upper-coefficients-check.py
python3 -B upper-disk-check.py
python3 -B frobenius-204-check.py
python3 -B uniform-purity-check.py
python3 -B flat-subtractions-check.py
python3 -B two-level-extrema.py --self-test
~~~

* The first checks scalar steps for the [allocation lemma](allocation.md) and the first range of the [disk proof](disk.md). The next two check the final range in two different ways. Either of these two suffices after the first check.
* The next three check rational comparisons in the three indicated estimates. The final command tests parts of the [extremum calculator](../two-level-extrema.py), including normalization, cubic root brackets and some thresholds.
* These checks concern finite arithmetic. The analytic reductions, equality arguments and use of external results require mathematical review. Some older independent certificates in the [Chinese index](../README.md#6-复算) use C++20.
