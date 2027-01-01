# A fourth-moment bound of six on single contacts of a clean six-cycle

Zhang, Yongxian

Let K be an induced six-cycle in an SRG(99,14,1,2). Suppose no exterior vertex has more than two neighbors on K. Let L be the 36 vertices having just one neighbor on K. Then

    dim_R {f : Af = −4f, support(f) ⊆ L} ≤ 6.

In particular a fixed K supports at most **seven unordered pairs** of the extreme 339 fields with all three path receipts, without a rank or palette hypothesis. This improves the [cubic bound](../2027-01-01-clean-six-cycle-short-dimension/). It is not an exclusion of all such cycles.

## Physical counts

Use D for the 18 double contacts and B for the 39 misses. At an exterior vertex write j for its number of contacts with K and u for its number of neighbors in D. The adjacency identity A²=12I−A+2J gives 2u+d_L=12−3j by summing over K. Let e be the number of edges induced by D. As in the cubic bound, 0≤e≤27, and the sums of u on D,L,B respectively are 2e, 108−4e, 108+2e. This uses the six neighbors in D of each cycle vertex, obtained by exhausting the remaining codegrees with its five cycle partners.

Write T=A[L], d=T1, x=Σd_i=108+8e and S=Σd_i², where d_i=9−2u_i on L. For b(n,r) the minimum sum of binomial(k,2) over n nonnegative integer k's of sum r, use the balanced allocation (moving one from a larger to a smaller part lowers the cost if they differ by two or more). The total common-neighbor count for pairs in D is 306−e. The six cycle vertices consume 90 of it, so

    b(36,108−4e) ≤ Σ_{i∈L} binom(u_i,2)
                   ≤ w = 306−e−90−b(18,2e)−b(39,108+2e).

This leaves e≤14 and gives S≤S₀=36·81−32(108−4e)+8w.

## Delete seven forced eigenvalues

Set R=J/9−T on L, with J the all-ones matrix of order 36. Then R+3I is seven times the L-principal block of the real −4 projector (27I−9A+J)/63. In particular the eigenvalues of R are at least −3. A real −4 eigenvector supported on L has coordinate sum zero and gives eigenvalue 4 of R upon restriction. Suppose there are seven independent such vectors. Remove seven copies of 4 from the spectrum and write s_i for the i-th power sum of the remaining 29 real eigenvalues.

Expanding the traces using tr T²=x, 1ᵀT²1=S, tr T³≥0 and J²=36J yields

    s₂ = 16 + 7x/9 − 112,
    s₃ = 64 + (S−4x)/3 − tr T³ − 448.

Thus 0≤Σ λ²(λ+3)=s₃+3s₂≤S₀/3+x−672. For 0≤e≤13 the right side is at most −40/3. At the sole remaining value e=14,

    x=220,  S≤1396,  s₂=676/9,  s₃≤−212.

Cauchy–Schwarz on the residual eigenvalues now forces

    tr R⁴ = 7·256 + s₄ ≥ 7·256 + s₃²/s₂ ≥ 403972/169.

## An incompatible fourth moment

At e=14 the margin w−b(36,52) is only two. Since Σu_i=52 on L, we have Σ (u_i−1)(u_i−2)/2 ≤ 2. Thus each u_i is one of 0,1,2,3, with at most two entries in {0,3} combined. Equivalently each d_i is 9,7,5 or 3 and there are at most two vertices of degree 9 or 3 combined.

Consequently (d−5·1)ᵀT(d−5·1)≥−48. Indeed only edges from a degree-three vertex to a degree-seven or degree-nine vertex can give a negative product. With two degree-three vertices, no degree-nine vertex exists, so each of at most six such edges costs at most four per orientation. With one, at most three edges cost at most eight per orientation. It follows that

    dᵀTd ≥ 10S−25x−48.

For distinct i,j, (T²)ᵢⱼ is a common-neighbor count bounded by two. On the diagonal it is d_i. Squaring the entries and summing gives tr T⁴≤S+2(S−x). Expand R⁴ cyclically under the trace, separating terms with two adjacent J factors from the two alternating ones:

    tr R⁴ = tr T⁴ − 4 dᵀTd/9 + (4·36 S + 2x²)/81 − 4·36² x/729 + 256
          ≤ 3S−2x − 4(10S−25x−48)/9 + (4·36 S+2x²)/81 − 4·36² x/729 + 256.

The coefficient of S in this upper bound is 1/3. Substituting 1396 and x=220 gives **192596/81**, smaller than the necessary lower bound by **173008/13689**. This proves the dimension assertion.

## Fixed-cycle consequence

For [the extreme 339 fiber](../2027-01-01-339-six-cycle-fiber/) choose one alternating positive side of K, hence one field per unordered pair. The [independence argument](../2027-01-01-clean-six-cycle-short-dimension/) proves that after subtracting the same fractional target, these fields are linearly independent. Their differences are real −4 vectors supported on L. The number of fields is therefore at most 1+6=7. The absence-of-shell bounds of the fiber paper still apply separately.

Run `python3 -IB verify.py` for all 28 edge-count budgets, the 14 cubic exclusions, the residual degree cases and the rational fourth-moment contradiction. Only the Python standard library is used.

