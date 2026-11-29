# Exact prefix masses and character retrieval on a grouped winding tree

The [tree aggregation theorem](FactorWindingBranchAggregation.md) sums the eight winding bins without listing physical characters. If the Gaussian marginal is formed with more labels retained, the same tree construction also gives **exact prefix mass queries** and deterministic retrieval of an unknown small or heavy character list. This is a distinct cost question from evaluating a supplied character in [the mixed normal form](FactorCliffordWinding.md).

## 1. Output-specific Gaussian data and site grouping

For a basis-input Clifford+\(T\) circuit and the usual one-bit Pauli-\(Z\) readout, denote the original data-Hadamard count by \(h\) and the marked phase count by \(m\). Use the mixed flag and data mask groups \(\mathbb F_2^h\times\mathbb Z_4^m\) of the winding normal form. For paired paths, retain the following affine binary data:
\[
  d_1,\ldots,d_h,\qquad (x_1,y_1),\ldots,(x_m,y_m).
\]
Here \(d_i\) is the XOR of the two outgoing path bits at the \(i\)-th data Hadamard, and \(x_j,y_j\) are the two basis bits at source phase \(j\). The terminal basis matching is linear. All phases except the marked \(T\)'s form a Clifford quadratic modulo four, including the final sign. Applying the same exact kernel elimination as in the winding marginal gives an explicit tensor
\[
                    U(d,x,y)=\gamma\,1_A(d,x,y)i^{Q(d,x,y)}
\]
with \(A\) affine, \(Q\) Clifford quadratic, and \(\gamma=2^{-h}\kappa\) retained exactly. An inconsistent reduction gives the identically zero tensor. The construction never enumerates the image of the label map.

At a marked site project its two bits to the one cyclic orientation \(\lambda_j=x_j-y_j\bmod4\); thus \(00,11\) have image zero, \(10\) has image one and \(01\) image three. Two always has zero coefficient. For the comparator the individual physical coefficient is
\[
                 b_{d,\lambda}=\sum_{x,y:\ x_j-y_j=\lambda_j\ \forall j}
                                          U(d,x,y).
\]
For the target \(a_{d,\lambda}=b_{d,\lambda}
   \prod_j\zeta^{\sigma_j\widetilde\lambda_j}\), where \(\zeta=e^{i\pi/4}\), \(\sigma_j\) is the marked gate sign, and the oriented lift \(\widetilde\lambda\) is \(0,1,-1\) at the three possible labels. The formula follows by Fourier-filtering each path pair, not by separately estimating amplitudes of individual paths. In particular the orientation-zero entries must be **summed coherently**.

Use \(h+m\) sites for the tree: one site for each \(d_i\), and **one indivisible site containing both bits** \(x_j,y_j\) for each \(j\). Let \(k\) be the minimum width of a subcubic branch tree of these sites, using the log complex matrix rank of \(1_A i^Q\) across every site cut. This parameter is not the qubit-by-qubit width of the prior note and not the prior width after dropping the \(d_i\)'s.

## 2. Deterministically finding a grouped tree and contracting the local maps

Every site cut is a cut of a union of label bits, so the affine-coset/cross-polar formula and flat Schmidt spectrum in the [tree theorem](FactorWindingBranchAggregation.md) still apply. In particular the connectivity function is explicit, integer, symmetric and submodular. Its singleton value is at most two because a site has dimension at most four. The general singleton-\(c\) version of Oum–Seymour's approximation, as stated in [Korhonen and Oum, Branch-width of connectivity functions is fixed-parameter tractable, Section 5](https://arxiv.org/html/2601.04756v2), gives a tree of width at most \(3b+c\) or correctly certifies optimum greater than \(b\), in \(2^{O(b+c)}\operatorname{poly}(L)\) time. Here \(c\le2\), and the value computations are binary elimination. Try increasing \(b\) starting at one (the zero-width case is also covered at constant cost). If there are at most one site, directly contract its at most four entries. The resulting bit time is \(2^{O(k)}\operatorname{poly}(L)\).

The same representative rows and columns and exact interpolation construction give a tree tensor with bond dimensions \(2^{O(k)}\), now with physical indices of size two or four. At each marked site apply the fixed local linear map that sends \(00,11\) to the same basis label zero, \(10\) to one and \(01\) to three, and if taking \(a\), also multiply by the indicated local eighth root. At a data site use the identity. Since the two bits are on the same leaf, none of these operations increases any bond dimension. The resulting amplitude tensor, at its true scalar \(\gamma\), is the complete physical Fourier coefficient table \(a\) (or \(b\)), in compressed form; no assertion of sparse support is needed.

## 3. Exact mass and deterministic retrieval

Fix any order of the physical character sites. For a supplied prefix \(\omega\), define
\[
                 M(\omega)=\sum_{\alpha\ {\rm extending}\ \omega}|a_\alpha|^2 .
\]
Compute this by contracting the tree with a conjugate copy. At a fixed leaf keep just the prescribed value in both copies; at an unspecified leaf sum the two copies with the same physical label. The bond dimension squares, still \(2^{O(k)}\). The arithmetic is exact in the fixed cyclotomic field, with the same polynomial bit bound as in the single copy, including \(|\gamma|^2\). It is also possible to compute a signed or complex sum over any supplied prefix by replacing the double contraction by a single one. All calculations preserve the original output normalization.

This yields two retrieval procedures, neither given the unknown labels.

1. Given a cap \(K\), search the finite prefix tree, pruning an entire branch exactly when \(M(\omega)=0\). Output all nonzero coefficients if there are at most \(K\), or certify more than \(K\) by finding a \((K+1)\)-st leaf. A depth-first traversal before that stopping rule visits at most \(O((h+m)(K+1))\) positive prefixes and at most a constant factor as many tested prefixes, by charging each positive visited prefix to a leaf that is reached before the stop. The bit time is \(2^{O(k)}\operatorname{poly}(L,K)\). This includes arbitrarily small nonzero amplitudes: there is no dependence on their inverse magnitudes.
2. Given a rational \(\tau>0\), find all characters with \(|a_\alpha|\ge\tau\) by pruning \(M(\omega)<\tau^2\). Use exact real algebraic comparisons, possible in polynomial bit time since the represented field is fixed. Parseval for the actual masked expectation gives \(M(\varnothing)\le1\). Thus at each depth at most \(\tau^{-2}\) positive-mass prefixes survive this threshold, the search cost is \(2^{O(k)}\operatorname{poly}(L,1/\tau)\), and the returned labels and coefficients are exact. The total squared mass of omitted terms is computed from the root mass and the returned squares.

A small complement in squared mass does not by itself promise small error for the signed sum of omitted coefficients. For the decision readout one can instead contract the full tree exactly against the needed product weights, or if the first procedure has returned the full support, sum it directly.

For example, the [physical point-query obstruction](FactorWindingPhysicalQueryBound.md) consists of independent bounded-size blocks, so its grouped width stays constant even though the number of nonzero characters is exponential. A tree contraction can bundle the prefixes or compute the signed readout; the theorem does not attempt to recover all exponentially many labels in polynomial time. In the general problem we do not know a gap-preserving compiler making \(k=O(\log L)\). The result separates finding a tree, finding characters, and evaluating the decision value under one explicit sufficient hypothesis, not a general proof of \(P=BQP\).

Run the companion script in normal Python mode for exact small tests of the coherent orientation map, squared prefix masses, and both search procedures.
