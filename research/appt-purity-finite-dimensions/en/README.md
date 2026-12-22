# Absolute PPT and absolute separability

**Yongxian Zhang** · AI-assisted research drafts · [Full index in Chinese](../README.md)

A positive operator is **absolutely PPT** (APPT) if every global unitary conjugate has positive semidefinite partial transpose. It is **absolutely separable** (AS) if every such conjugate is separable. Throughout this guide the spaces are complex, $2\le m\le n$, $N=mn$, and we allow positive scalar rescaling.

The central question is whether APPT implies AS for every spectrum. These drafts give exact results on particular families and bounds valid in every dimension. **The general question remains open here.** The proofs have not had independent peer review or Lean verification. No claim of priority is made.

For background see [Open Quantum Problem 15](https://oqp.iqoqi.oeaw.ac.at/separability-from-spectrum), [Hildebrand's APPT criterion](https://arxiv.org/abs/quant-ph/0502170) and [Johnston's theorem for two rows](https://arxiv.org/abs/1309.2006).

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

With the additional constraint $\mathrm{rank}\,X\le k$, the [rank formulas](rank.md) and [trace criterion](../trace-radius.md) give equality of the two sharp radii for all $k\ge1035$, as well as triangular $k$, $k=2$ and further ranges. For $1\le q\le2$, $k\ge91$ suffices. The cutoffs are sufficient. The [graph note](../colex-radius.md) studies the associated extremum for a fixed number of edges.

## 2. Uniform bounds in all dimensions

* **APPT and purity.** For a trace-one APPT state, $\mathrm{Tr}\,\rho^2\le1/(mn-1.01)$ implies AS. The [proof](../uniform-purity.md) gives a quantitative approximation of a block-positive operator near maximal Frobenius norm by a global unitary conjugate of a pure partial transpose. See the [hyperplane estimates](../hyperplane-ball.md) and the [sharp bound at a large Schmidt coefficient](../hyperplane-sharp.md).
* **PPT with a positive perturbation.** Suppose $X\succeq0$, $\|X\|_{\mathrm F}^2\le2.04$ and $E=E^*$ with $\|E\|_{\mathrm F}\le10^{-4}$. If $I+X+E$ is PPT it is separable in that orientation. The [proof](frobenius.md) also classifies the supporting functionals.
* **PPT with a subtraction.** Suppose $X\succeq0$, $\|X\|_\infty\le1/20000$ and $\|X\|_{\mathrm F}^2\le2.0005$. PPT of $I-X$ implies separability. See the [Gaussian comparison](../quantitative-flat.md) and [subtraction theorem](../flat-subtractions.md).
* **Both signs.** The [signed criterion](../signed-margin.md) gives an APPT-to-AS test at $F_\theta\le1.0001$ and a separate PPT-to-separability result with error terms. It also supplies a marginal estimate for the [rank bounds](../trace-radius.md).

## 3. Reproducing the finite checks

Run the following from the parent directory using Python 3.10 or newer, with assertions enabled. These seven checks use only the standard library.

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
