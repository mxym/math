# Exact negative tests of temporal recurrence and wire symmetry on the frozen circuits

The frozen nonflat circuits reuse three CCZ matchings cyclically. This gives a reason to test short time recurrences after the [packed readout certificate](FactorPackedReadout.md) failed to beat a comparably tuned direct vector. Two elementary shortcuts fail on both actual fixtures. The tests below are restricted to a single physical seed and to ordinary wire permutations, respectively. In particular they are not lower bounds for the final readout, general block Krylov methods, circuit simulation, or BQP.

## 1. Single-seed period-orbit distance

Let \(D_j\) be the diagonal sign of matching \(j\in\{0,1,2\}\) and \(\mathcal H=H^{\otimes n}\). Define the true period
\[
 T=\mathcal H D_2\,\mathcal H D_1\,\mathcal H D_0,\qquad v=|+\rangle^{\otimes n}.
\]
Both bank counts have form \(3k+1\), with \(k=5,3\). Immediately before the final bank, the exact state is \(T^kv\). The last readout can be represented as \(X_t\) on \(D_0T^kv\), as in the earlier fixtures. The present diagnostic neither evaluates that readout nor uses its known output.

For \(1\le p\le k\), take \(L_p=\operatorname{span}\{v,Tv,\ldots,T^{p-1}v\}\). This includes even the case where **every** previous period state is available. Write \(\mu_j=\langle v,T^jv\rangle\). Since the circuit is real orthogonal, the exact Gram and cross entries are
\[
 G_{ij}=\mu_{|j-i|},\qquad y_i=\mu_{k-i}.
\]
The squared distance to the closest vector in \(L_p\) is \(1-y^T G^{-1}y\). To compute it purely rationally, scale each orbit column, including the target, by \(\sqrt2\) when \(3nj\) is odd. These scalings remove every square root in the Gram entries. Divide the squared projection onto the scaled target by its squared norm. The positive exact elimination pivots certify that the chosen basis columns are independent.

| Wires / banks | \(k\) | Best squared distance using \(p=1,\ldots,k\) |
|---|---:|---|
| 15 / 16 | 5 | .99485559, .93426058, .91907785, .91340576, **.91291739** |
| 18 / 10 | 3 | .99667868, .99316976, **.99314178** |

The checker asserts exact lower bounds .9129 and .9931 for the full previous spans, not a statement based on float rounding. Even an oracle choice of coefficients in those spans therefore cannot give an arbitrary-observable \(0.05\) bias guarantee by state distance: the best normalized vector there has squared overlap only \(1-e\), and some norm-one observable distinguishes the two states by \(2\sqrt e\). This does **not** rule out the single specified output matching, as the separate rank-one certificate already illustrates.

### Computing the moments without any endpoint vector

Use the unnormalized integer Walsh \(W\), and set \(\widetilde T=W D_2 W D_1 W D_0\). There are integers \(a_j\) such that \(\mu_j=a_j 2^{-3nj/2}\), since \(\mathbf1^{T}W=2^n e_0^T\) and
\[
 a_j=\frac{\big((\widetilde T^T)^{\lfloor j/2\rfloor}\mathbf1\big)^T
                  \big(\widetilde T^{\lceil j/2\rceil}\mathbf1\big)}{2^n}.
\]
Thus no forward route reaches \(T^k v\): the longest forward/bra legs for \(k=5\) are 3/2 periods, and for \(k=3\) are 2/1. Compute both modulo pairwise coprime odd moduli \(m_i<2^{22}\); reducing after each bank bounds all int64 Walsh temporaries and the modular dot products for \(n\le18\). The power \(2^n\) is invertible in each modulus. The product exceeds \(2\cdot 2^{3nk/2}\), and the normalized real unitary implies \(|a_j|\le2^{3nj/2}\), so centered CRT recovers the unique exact integers. Independent small controls compare the modular formula against fully enumerated signed integer Walsh sums.

## 2. Bank-preserving wire permutations

Any permutation of wires preserving each of the three coloured matchings commutes with the corresponding layer, and it preserves the full plus seed. Such a nontrivial group could force equality of many computational amplitudes and reduce workspace. On both fixtures the entire colour-preserving group is trivial (even before requiring that it fix the target).

The exhaustive check starts from a partial injective wire map. For each unmapped vertex, the possible images are the unused vertices in the intersection of all same-colour target triples forced by already mapped neighbors. Branch on the smallest possible set. This deletes no bank-preserving bijection; at a completed injective map the pair constraints place the distinct three images in one target triple for each original triple, so every survivor is valid. The same enumerator is checked against brute-force all permutations on eight tiny controls. This result does not exclude general Clifford, signed, affine or non-obvious operator symmetries, nor transformations that permute the bank colours.

Representative one-thread timings were about 0.16 and 0.55 seconds including matching generation and the diagnostic. This is not an attempted faster full simulation: it is an exact refusal of two proposed compression mechanisms under their stated assumptions. The shortest previously successful verification remains slower than the matched dense baseline.

Run **OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verify_factor_period_krylov.py --test**.
