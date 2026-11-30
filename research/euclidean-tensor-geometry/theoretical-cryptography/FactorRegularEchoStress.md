# Certified cubic tail screens and regular-hypergraph echo stress tests

This note gives a physically normalized **sufficient** criterion to drop a cubic branch, then tests where it and a small conditional Gauss tree do or do not help. The IQP data and the actual single-readout echo data are deliberately separated. Neither sparse cubic support, full-rank contractions alone, nor these finite experiments prove \(P=BQP\).

## 1. A deterministic branch screen using unique opposing pairs

For a Boolean cubic-or-less \(f\) on \(n\) coordinates let \({\cal H}\) denote its cubic hypergraph, and let \(\Delta\) be its maximum vertex degree. For vertex \(i\), let \(c_i\) count its incident hyperedges \(\{i,j,k\}\) such that the opposing unordered pair \(\{j,k\}\) occurs in no other hyperedge. No restriction is placed on the quadratic or linear terms. For every direction \(a\) the derivative \(\Delta_a f\) is quadratic, with polar \(B_a\) obtained by contracting the cubic tensor. Its entry at a unique opposing pair is exactly the corresponding bit \(a_i\). The graph of \(B_a\) has maximum degree at most \(2\Delta\) and at least \(\sum_i c_i a_i\) edges, where the sum counts active bits as ordinary integers rather than modulo two. These guaranteed edges are distinct even when other pairs cancel.

If a symmetric binary matrix is a graph adjacency of degree at most \(D\) on \(v_+\) nonisolated vertices, its rank is at least \(v_+/D\): a spanning family of \(r\) independent rows, each with at most \(D\) nonzeros, covers all nonzero columns. Also \(v_+\ge2|E|/D\). Thus for \(\Delta>0\),
\[
                  \operatorname{rank}B_a\ge
                    \frac{\sum_i c_i a_i}{2\Delta^2}.           \tag{1}
\]
Every individual quadratic Gauss value has absolute magnitude zero or \(2^{-\operatorname{rank}B_a/2}\). The exact autocorrelation identity is
\[
 |\mathbb E_x(-1)^{f(x)}|^2=\mathbb E_a\, \mathbb E_x(-1)^{f(x+a)+f(x)}.
\]
Combining this with (1), and averaging independent uniform direction bits, gives for the **physical** branch value
\[
 \left|\Gamma\,\mathbb E_x(-1)^{f(x)}\right|^2
 \le |\Gamma|^2 \prod_{i=1}^n
            \frac{1+2^{-c_i/(4\Delta^2)}}{2}.                 \tag{2}
\]
A dyadic upper bound for each fractional power can be verified using integer powering and the comparison to \(2^{-c_i}\). The complete right side is therefore a deterministic certificate for dropping a signed branch to zero below a specified physical error. The derivation uses the standard derivative reduction (see [Haramaty–Shpilka, *On the Structure of Cubic and Quartic Polynomials*](https://eccc.weizmann.ac.il/report/2009/080/)); the explicit input statistic here is the unique opposing-pair count. After fixing any coordinates and reducing the polynomial, the same criterion is recomputed on the residual, with its actual normalization.

For a linear 3-uniform 3-regular hypergraph all \(c_i=3\). The common cubic radical is zero because any nonzero direction activates one of its unique pairs. Nonetheless (2) yields exponential suppression of the ordinary bias, at least \(2^{-0.0205n}\) in magnitude. For an IQP all-zero **amplitude** on \(|0\rangle\) using the two outer Hadamard layers there is no amplification: \(\Gamma=1\), and its all-zero probability is the square. A local single-Pauli measurement on a flat cubic phase state instead uses just one derivative Gauss sum (see [the aligned-source note](FactorAlignedCubicInventory.md)). Neither observable is by itself the general signed echo task.

Conversely **rank alone can be quantitatively inadequate** even if all ranks rather than the elementary bound (1) are known. A Cauchy/autocorrelation bound using \(2^{-\operatorname{rank}B_a/2}\) for every term, but not exploiting which Gauss terms actually vanish or have different signs, can never give a numerical upper-bound value less than \(|\Gamma|2^{-n/4}\), since every rank is at most \(n\). This is a lower bound on *that particular error bar*, not a lower bound on the true observable or on all derivative-based methods.

## 2. Conditional Gauss recursion with a true error budget

At each node start from its explicit cubic and dyadic \(\Gamma\). First use exact common-radical Clifford elimination, including affine compatibility and its phase and scale factors as in [local kernel cancellation](FactorLocalKernelCancellation.md). A quadratic remainder is evaluated by a single Gauss sum. Otherwise (2) can certify dropping the node to zero; when it cannot, fix a selected coordinate \(x_i=b\) in the two children. Each child has an additional factor \(1/2\) in its \(\Gamma\) from the uniform average. The two signed children are added. In this way local cubic terms can disappear after conditioning and their new quadratic radicals can be eliminated again. An arbitrary cutoff can leave unresolved branches; if no tighter certificate is known, use the trivial error \(|\Gamma|\) of approximating such a branch by zero. Because these numbers include the branch weights, the sum of their certified budgets is an upper bound on **physical** bias error. A standard acceptance-gap decision would require total acceptance error strictly below \(1/6\) (so strict bias error below \(1/3\)), or appropriate amplified thresholds. One must not confuse those bounds with limits on ordinary unamplified phase bias.

In the replay the recursion is deliberately small: take a maximum local cubic-incidence pivot, break ties by coordinate order, and allow at most four fixed pivots per path. At most 31 nodes, each with polynomial-size Gaussian work; a proposed logarithmic depth tree would likewise be polynomial, but there is no generic depth theorem.

## 3. Finite stress results

Uniform shuffles on \(n\) sites give three partitions into triples, with rejection when any pair occurs twice. Thus the accepted hypergraphs are linear and 3-regular, with an explicit decomposition into three matchings; this does **not** claim uniform sampling over all regular hypergraphs. A fixed seed specifies the experiments. The ordinary IQP experiments and the actual \(U^\dagger Z_tU\) bias are separately compared to direct enumerations or exact independently evolved statevector integer amplitudes.

- **One round, partial Hadamards.** On \(n=9,12,15\), five circuits per size first prepare plus, apply the three CCZ matchings with random Hadamard subsets between their layers, and rotate the nominated readout by a final \(H_t\). Every ordinary hypergraph had zero cubic radical. All 15 echo values were certified exactly by the conditional algorithm, at most 11 tree nodes. There were no approximate cubic drops. This is a finite shallow-depth result, in particular not evidence for arbitrary interleaving depth.
- **Two or three repeated rounds, full interlayer Hadamards.** Six more circuits, one for each combination of \(n=9,12,15\) and two or three repeats of the three-matching sequence, with a full Hadamard layer between consecutive CCZ layers. None of these six was certified to decision accuracy by the four-pivot budget and rank screen. The useful finding is an explicit failure mode despite very sparse cubic residuals, not the (very loose) size of the unresolved bound after cutting off.

The smallest tested deep case uses \(n=9\), two rounds, and the three matchings
\[
 (805,147,623),\quad(782,465,130),\quad(024,375,816)
\]
(triples list distinct zero-indexed wires), with readout \(t=6\). The exact \(Z_t\) bias is \(3309/8192>1/3\). Its raw echo has 101 free bits and \(\Gamma=2^{46}\). Exact Clifford removal leaves 69 variables, 24 cubic terms and \(\Gamma=2^{30}\); the cubic radical there is now zero. The maximum cubic degree of a vertex is just two, and a greedy matching already finds 21 disjoint cubic terms, so a uniform direct hitting set of the surviving monomials would need at least 21 fixed coordinates. That lower bound is for hitting these monomials **directly**, not for hybrid conditional Clifford elimination. Even the stronger exact-rank-only Cauchy error bar cannot be small here because \(30>69/4\). The four-pivot tree uses all 31 nodes and certifies no approximate drop. In the largest deep example, \(n=15\) and nine CCZ layers, the residual still has 185 variables, 65 cubic terms, and \(\Gamma=2^{85}\).

These statements isolate a concrete bottleneck for this linear-kernel/absolute-rank strategy in physically normalized single-readout echoes. They do not establish hardness of the shown inputs, nor rule out another exact simplification, a better tree, or genuinely sign-aware tail estimates.

`python3 verify_factor_regular_echo_stress.py` replays all 21 circuit comparisons and the exact integer rank/error screen. A separate small-scale test exercises certified omission of a genuinely cubic branch. All cutoffs, seeds, and whether the interleaved Hadamards are full or partial are explicit.
