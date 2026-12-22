# Which sharp radii coincide?

**Yongxian Zhang** · AI-assisted research drafts · [Main guide](README.md) · [Exact formulas](rank.md#1-results)

Let the local dimensions be $2\le m\le n$, put $N=mn$, $K_r=r(r-1)/2$, $J_r=r(r+1)/2$ and take $1\le k\le N$. We compare two largest radii $R$ for the same family
$$
 I+X,\qquad X\succeq0,\qquad \mathrm{rank}\,X\le k,\qquad \|X\|_q\le R .
$$
One radius guarantees absolute PPT (APPT) for the entire family, the other absolute separability (AS). These results use analytic arguments and finite arithmetic certificates. The general APPT versus AS question remains open here. No independent peer review, formal verification or priority is claimed.

## 1. Main statement

The two sharp radii coincide in every row of this table.

| Local dimensions | Rank limit | Schatten exponent |
|---|---|---|
| $m=2,3$ | All $k$ | $1\le q\le\infty$ |
| $m\ge4$ | $k\ne4$ | $1\le q\le\infty$ |
| $m\ge4$ | $k=4$ | $1\le q\le18/7$ |

For $q=2$ the common radius is $\sqrt{2r/(r-1)}$ for the largest $r\le m$ with $K_r\le k$. The [general formulas](rank.md#1-results) involve a finite list of uniform Schmidt ranks for $q\le2$ and a graph maximum for $q\ge2$. The rank bound is on $X$. Every $I+X$ here is positive definite.

The remaining radius question in this table is **$m\ge4$, $k=4$, $18/7<q\le\infty$**. At $q=\infty$ the [four-edge estimate](../rank-four-range.md) bounds the maximum sum of the four largest negative magnitudes of a trace-one block-positive operator by $1.12$ strictly. For pure partial transposes the maximum is $\ell_4/2\simeq1.08504$, where $\ell_4$ is the adjacency spectral radius of a triangle with a pendant edge. Thus the AS radius is strictly greater than $25/28$ and at most the APPT radius $2/\ell_4$. Even equality of all radii would leave the question of individual spectra outside these balls.

### Individual spectra and other norms

Let $k\le K_m$ and let $\ell_k$ denote the adjacency radius of the [clique with one additional vertex](../weighted-spectra.md). The [fixed-weight theorem](../weighted-spectra.md#1-fixed-weights) gives APPT equivalent to AS for each $I+X$ with $X\succeq0$, rank at most $k$ and
$$
 \|X\|_{\rm F}\le\begin{cases}25/14& k=4,\\ 2\sqrt k/\ell_k& k\ne4.\end{cases}
$$
For four and five upper deviations the test is a [single polynomial](../weighted-spectra.md#5-four-independent-upper-deviations) in the indicated range, including examples outside all the uniform Schatten balls with the corresponding rank limit. There is a [further consequence for other norms](../weighted-spectra.md#7-other-families-of-norm-balls), including positive combinations of Schatten norms of exponents at least two for $k\le K_m$, $k\ne4$.

### How the cases fit together

By [duality](rank.md#2-duality-and-graphs) the reciprocal radii maximize the conjugate $\ell_p$ norm of the first $k$ negative magnitudes over pure partial transposes and over all trace-one block-positive operators, respectively.

1. The [initial rank argument](rank.md) covers $k\ge K_m$, triangular $k$ and $k=2$ throughout. This covers $m=2,3$.
2. For $q\le2$, the [cubic estimate](../cubic-radii.md) leaves $k=4,5,9$. The [four and nine proof](../four-nine.md) and [five-edge completion](../five-flip.md#4-consequence-for-every-rank-and-every-exponent-up-to-two) prove the result for every rank. At $q=2$ they also give the full equality classification, including the split of one Schmidt weight at $k=K_{r+1}-1$ when $r<m$.
3. For $q\ge2$, the arguments for [nineteen and above](../rank-nineteen.md), [thirteen and above](../rank-thirteen.md) and [the remaining twelve-edge case](../rank-twelve.md) together cover $k\ge9$. The independent small cases are [five](../rank-five.md) and [seven and eight](../ranks-seven-eight.md). The rank limit six is triangular.
4. For $k=4$, the [conditional four-edge theorem](../rank-four-range.md) and its explicit test state cover the interval through $18/7$. The conditional result also applies whenever a maximizer satisfies the stated moment ratio condition.

### An example at rank five

For $m\ge4$ and a rank-five projection $P$, the common exact condition for $I+bP$ with $b\ge0$ is
$$
 b\le 4/(1+\sqrt{17}).
$$
At the endpoint the perturbation has squared Frobenius norm $5b^2>3$. The [proof for five](../rank-five.md) uses the rank constraint and a graph comparison. The [unrestricted perturbation estimate](../cubic-radii.md) on its own covers squared norms through $2.10$.

## 2. Two levels and ordered extrema

For a two-level spectrum with $1\le k<N$ high entries and $l=N-k$ low entries, the current sufficient ranges for APPT and AS to agree are

| Position | Coverage | Reason |
|---|---|---|
| $k<K_m$ | $k\ne4$ | Take $q=\infty$ above and use a projection onto the high level. |
| $K_m\le k\le N-J_m$ | All | [Midpoint normalization](extrema.md#5-ordered-eigenvalue-bounds-and-uniqueness) |
| $l<J_m$ | $l=1,2$ or $l\ge1891$ | [Two lower deviations](../deficit-disk/README.md) and [two eigenvectors of a Schmidt compression](../two-modes.md) |

In these ranges the [APPT extrema](extrema.md) for each ordered eigenvalue and each prefix sum are attained by AS states. The calculator reports the two remaining ranges as undetermined. For $l=3$, [both marginal norms must exceed $1/21$](../positive-slots.md) for a witness to detect the APPT endpoint. For four independent upper deviations a separating witness must fail the [subunital marginal condition](../normalized-marginal.md) on both sides.

## 3. Reading the longer proofs

* **Concentration around one pure projector.** The [cubic estimate](../cubic-radii.md) and its [weighted version](../weighted-cubic.md) give a large eigenvalue after partial transpose. The [separable compression](../projected-marginals.md) controls a linear term on the orthogonal hyperplane.
* **Norm of the remaining compression.** The [diagonal argument](../hyperplane-diagonal.md) leads to the [pairwise identity](../hyperplane-pairs.md) and a [uniform radius $2/5$](../hyperplane-uniform.md). The [conditional cubic calculation](../conditional-cubic.md), [Schmidt purity argument](../schmidt-purity.md) and [two-weight estimates](../second-weight.md) strengthen the bound in smaller regions.
* **Five directions.** The [cubic reduction](../five-cubic.md) and [concentration bound](../five-concentration.md) are followed by [deleting one row](../five-row.md), [simultaneous trace estimates](../simultaneous-traces.md), [the graph comparison](../five-graphs.md) and [changing the signs of the selected eigenvalues](../five-flip.md).
* **Additional row and graph estimates.** The [conditional row bound](../conditional-row.md), [determinant inequality](../hyperplane-determinant.md), [common error estimate](../coupled-remainder.md) and [coupled rows](../coupled-rows.md) feed into the finite tests for the remaining ranks. The certificates use [rank 12](../rank-twelve-parameters.txt), [rank 5](../rank-five-parameters.txt), [ranks 7 and 8](../ranks-seven-eight-parameters.txt) and [rank 4](../rank-four-range-parameters.txt) integer data. Their verifiers check the supplied inequalities and coverage independently of the numerical search for parameters.
* **Subtractions.** The [square root calculation](../square-comparison.md) leads to the [trace-bounded](../bounded-subtractions.md) and [signed](../signed-compression.md) comparisons. [Adaptive row selection](../subtraction-rows.md) and [odd powers](../alternating-compression.md) give a first reduction. [Two Schmidt coordinates](../joint-compression.md) improve the trace-free results. The [two-eigenvector proof](../two-modes.md) yields the cutoff $1891$.

The [diffuse marginal approximation](../marginal-approximation.md), [linear comparison](../linear-comparison.md) and [adaptive comparison](../adaptive-comparison.md) also give quantitative bounds for arbitrary dimensions and both signs.

## 4. Reproducibility

From the parent directory, run the [standard-library test suite](../verify-spectral-families.py) with Python 3.10 or newer.

~~~sh
python3 -I -B verify-spectral-families.py
~~~

The suite runs 30 programs in fresh interpreters and stops at a failed check. The two groups in [the coupled rank verifier](../coupled-rank-check.py) test 10,780 coefficient matrices for ranks seven and eight and 37,260 for the rank-four interval. A successful run verifies finite computations. The implications between the estimates and the analytic parts of the proofs still require mathematical review.
