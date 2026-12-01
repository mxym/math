# PromiseBQP-hard Jones evaluations beyond every low-width isotopic diagram

A concrete white-box question is whether unrestricted simplification of the **same knot**, followed by a small-treewidth crossing-diagram contraction, could cover the full fifth-root Jones plat problem. The answer is no at the representation level: there is an explicit constant-gap PromiseBQP-complete family for which **no** diagram of the represented knot has small treewidth. This is not a lower bound against all contractions. In fact there is a uniform *nonisotopic*, root-specific word rewrite which removes the inserted geometric complexity without losing the physical decision gap.

**Theorem.** From any explicit circuit with the usual \(1/3,2/3\) acceptance promise one can uniformly obtain a alternating \(2m\)-plat, all twist-box magnitudes in \(\{9,10,11\}\), whose closure is one knot \(K\). Its normalized fifth-root Jones magnitude
\[
               a(K,m)=\frac{|V_K(e^{2\pi i/5})|}{\varphi^{m-1}},
       \qquad \varphi=(1+\sqrt5)/2,
\]
separates \(\le3/8\) from \(\ge5/8\), as before. Both promise sides have \(a(K,m)\ge5/24\). The displayed bridge sphere has curve-complex distance \(2m+1\), the minimum bridge number of \(K\) is \(m\), and every ordinary diagram of this same knot has crossing-graph treewidth at least \(m/4-1\). The parameters can be chosen with \(m\) polynomial in the source size and the explicit output bit length \(L=\Theta(m^3\log m)\), so the diagrammatic treewidth is \(\Omega((L/\log L)^{1/3})\) even after arbitrary Reidemeister simplifications. Membership is the usual bounded-error plat measurement; the promises about geometry need not be verified.

The analytic input is the [AJL path representation and plat normalization](https://arxiv.org/abs/quant-ph/0511096) and the [Wocjan–Yard Jones universality construction](https://arxiv.org/abs/quant-ph/0603069), used with the [corrected one-component connectors](./FactorJonesDerivedFiniteType.md). [Jordan and Wocjan, On the quantum complexity of evaluating the Tutte polynomial](https://doi.org/10.1142/S021821651000808X), already exploit finite-order generators to obtain alternating link evaluations. On the geometric side [de Mesmay, Purcell, Schleimer and Sedgwick](https://arxiv.org/abs/1809.02172) already use highly twisted plats as examples of high diagrammatic treewidth. The additional point here is a gap-preserving, uniform **all-slots** embedding into precisely the highly twisted family, including a lower bound on the bridge number of both decision sides sufficient to apply its published distance theorem. No hardness of computing bridge distance is assumed.

## 1. A knot source with a nonvanishing Jones normalization on both sides

Classically construct a constant-amplified circuit with acceptance \(p\le1/6\) or \(p\ge5/6\) using independent copies and reversible majority. Add two independently prepared Hadamard bits \(r,s\), compute a fresh flag accepting on \((r=0,s=1)\) or \((r=1,\mathrm{accept})\), and retain all workspace. Its true acceptance is
\[
                    p'=\frac14+\frac12 p
                      \in[1/4,3/4],
\]
and the respective promised ranges are \(p'\le1/3\) or \(p'\ge2/3\). Next use the all-zero return unitary that runs this circuit, flips another scratch qubit on rejection, and reverses the original unitary. Its return amplitude is exactly \(p'\), not a signed number with the same modulus on the two promise sides.

Compile adjacent one- and two-qubit gates on four- and eight-strand vacuum windows in the four-step path encoding. Allow any required blank code blocks at the right. The usual fixed-dimensional Solovay–Kitaev synthesis approximates the resulting plat matrix element within \(1/48\) before the connector insertion. Let \(\ell_0\) be the size of this computational braid word. Use pure determinant-one local braid words, as in the width-fixed synthesis of the cited connector construction. This is possible because the pure/determinant-one subgroup has finite index, and its compact closure still projects onto the entire connected projective Jones sector. Polynomial complexity uses only the fixed dimensions 2 and 13.

To make a knot on \(2m\) strands, use the connector skeleton \(\sigma_2\sigma_4\cdots\sigma_{2m-2}\). It has the permutation of the stabilized unknot plat. For each connector append immediately an inverse up to phase on the relevant vacuum window, compiled into a pure braid with error at most \(1/[48(m-1)]\). An inside-block connector uses the four-strand window; an across-block connector uses the two-block eight-strand vacuum window. This makes every **corrected pair** an approximate scalar identity on the encoded subspace while retaining the connector transposition exactly. Thus the product's plat is one knot. The corrections use \(O(m\operatorname{polylog}m)\) written letters. The ideal trajectory stays in the code after each pair, so telescoping gives total matrix element error at most \(1/24\), with phases vanishing under the modulus. Denote the resulting word by \(w\); for every \(m\) used below, its AJL-normalized magnitude is within \(1/24\) of \(p'\).

All of this is independent of the true decision. In particular, the same original additive gap \(3/8,5/8\) holds, and the magnitude is at least \(1/4-1/24=5/24\) even for the NO side. We take \(m\) even so that the \(2m\) strands are a concatenation of four-strand code blocks.

## 2. Exact word embedding into the highly twisted shape

Put \(A=e^{2\pi i/5}\) in the Kauffman bracket convention \(t=A^{-4}=A\). In the unitary path model
\[
 \rho(\sigma_i)= A E_i+A^{-1}I,\qquad
 E_i^2=\varphi E_i,\qquad
 \varphi=-A^2-A^{-2}.
\]
On the two spectral projections of \(E_i\), the generator eigenvalues are \(A^{-1}\) and \(-A^3\). Thus
\[
                  \rho(\sigma_i^{10})=I
                     \quad\text{and}\quad
                  \operatorname{perm}(\sigma_i^{10})=1.       \tag{1}
\]
These are exact full-representation identities, not approximate gate or one-sector identities.

Make a diagram with an **odd** number \(R\) of rows. On its odd rows allow the \(m-1\) even-indexed generators \(\sigma_2,\sigma_4,\ldots,\sigma_{2m-2}\); on even rows use the \(m\) odd-indexed generators \(\sigma_1,\sigma_3,\ldots,\sigma_{2m-1}\). This is the rectangular shape in [Johnson and Moriah, §3](https://doi.org/10.2140/agt.2016.16.3361), with their length parameter \(n=R+1\) **even**. In particular both caps are standard adjacent pairings; the different top cap convention for odd \(n\) is not used.

Reserve two successive rows for each input letter \(\sigma_i^{\pm1}\) of \(w\). Put its exponent \(e=\pm1\) into the row in which its index occurs, and use \(e=0\) in all other slots. Extra rows are all zero in the program. For an even index, the actual exponent is \(10+e\); for an odd index it is \(-10+e\). Each box is present and has magnitude 9, 10 or 11. Operators inside each row act on disjoint pairs. By (1), the **actual full Jones matrix** and endpoint permutation of the whole new word are exactly those of \(w\); every filler box was the identity in this representation. The output is still a knot with the same \(2m\) strands and therefore the same physical normalization. Even the complex Jones evaluation at this particular root is unchanged: the writhe difference is a multiple of ten, since adding a block of ten twists returns the same strand labels and adds ten equal oriented crossing signs, and the usual writhe factor is a power of \(-A\), of order ten.

The drawing is alternating. At a crossing the over-passing incoming endpoint has one fixed position parity, because the exponents at adjacent-generator parities have opposite signs. A crossing swaps the parity of a strand, so its consecutive crossings over/under alternate, regardless of skipped rows. At a cap the two incoming endpoint parities, or the two outgoing endpoint parities, are opposite; the alternation also holds when the knot is followed through the cap in reverse braid direction. Every strand encounters a crossing, since even rows contain all adjacent pairs of one parity. Thus no exceptional component with an untested cap is needed.

Choose
\[
              R=4m(m-2)+1,\qquad n=R+1 .
\]
This has room for \(2|w|\) reserved rows once \(|w|\le2m(m-2)\). To enforce it without a prior constant for a braid compiler, start at an even \(m\ge\max(6,\ell_0,2n_{\rm active})\), where \(n_{\rm active}\) is the number of already used code blocks. Pad by blank code blocks, make the corrected connectors, and if necessary double \(m\) and regenerate the connectors. Since \(|w|\le\ell_0+O(m\operatorname{polylog}m)\), the loop terminates at a polynomially bounded \(m\), with polynomial total work and the measured row budget. Every slot now has bounded nonzero coefficient and \(m\) or \(m-1\) boxes occur per row. Thus the written crossings are \(\Theta(m^3)\), and \(L=\Theta(m^3\log m)\) with a fixed-width binary index for each written crossing. A row metadata file is not essential: reducing maximal same-index runs modulo ten in the complete word decodes the sparse word \(w\) in linear word time. Adjacent rows have different index parity and no index repeats inside a row.

## 3. Why no ambient-isotopic diagram can have small width

Apply the **published** Johnson–Moriah distance theorem. Its hypothesis includes \(m\ge b(K)\ge3\), where \(b(K)\) is the minimum bridge number; just counting the supplied caps does not prove the lower bound. The nonvanishing normalization fixes this issue. For any \(2b(K)\)-plat the normalized Jones magnitude is at most one by unitarity of its cap matrix element. Therefore
\[
       \varphi^{b(K)-1}\ \ge\ |V_K(A)|
                           \ \ge\ (5/24)\varphi^{m-1}.
\]
Since \(\varphi^4>24/5\), we have \(b(K)\ge m-3\ge3\). The distance theorem now gives, for the displayed bridge sphere \(\Sigma\),
\[
            d_{\mathcal C}(\Sigma)
                =\left\lceil\frac{n}{2(m-2)}\right\rceil
                =2m+1 .
\]
Here the distance is measured in the **curve complex**, between boundaries of compressing disks in the two trivial tangles. By [Tomova's comparison of bridge surfaces, Theorem 10.3](https://doi.org/10.2140/agt.2007.7.957) (also the implication discussed after Theorem 1.2 of Johnson–Moriah), a bridge sphere of distance \(>2m\) meeting the knot in \(2m\) points realizes minimum bridge number \(m\). Indeed a smaller inequivalent sphere would give the distance bound at most its number of punctures; the usual perturbations cannot make an equivalent smaller sphere in this direction.

We can now apply the graph-to-topology theorem directly to **any** diagram of \(K\), not only this plat. By [de Mesmay–Purcell–Schleimer–Sedgwick, Theorem 3.7](https://arxiv.org/abs/1809.02172), if its crossing graph has treewidth \(k\), then either \(b(K)\le 4k+4\), or the knot exterior contains an essential planar meridional surface with at most \(8k+8\) boundary circles. For the second alternative we use [Tomova, Theorem 5.7](https://msp.org/agt/2007/7-2/agt-v7-n2-p15-p.pdf) in the same curve-complex convention: an essential planar meridional surface with \(q\) boundary circles gives \(d_{\mathcal C}(\Sigma)\le\max(3,q)\). In particular, an essential annulus gives the bound 3. This avoids confusing curve distance with the version using arcs as well. If \(k<m/4-1\), the first alternative contradicts \(b(K)=m\); the second gives \(q<2m\) and contradicts \(d_{\mathcal C}(\Sigma)=2m+1\). Thus the claimed lower bound holds for all diagrams.

The construction gives explicit reductions to a promised subclass without relying on a program that hypothesizes a large treewidth from the written graph. Quantum membership is still the AJL algorithm on the explicit braid. The lower bound is on the best underlying diagram, not just on a fixed ordering, not just on diagrams near the supplied plat, and not on the treewidth of unrelated triangulations of the knot complement.

## 4. Structural consequences and scope

- **Isotopy alone cannot yield the proposed representation.** An arbitrary word-aware algorithm can rewrite, redraw and perform any number of knot-preserving moves, but cannot output a diagram of the same knot with \(O(\log L)\) crossing-graph treewidth on every promised input. The obstruction is existence of that target diagram, not the complexity of finding it.
- **A nonisotopic root-specific rewrite bypasses this obstruction on the supplied embeddings.** Reducing all twist periods at the specified root recovers \(w\) and preserves the actual desired scalar, while changing the knot in general. The original arbitrary computation remains in those residues. Thus large geometric distance is not itself a lower bound on algebraic fifth-root circuit simulation, and identifying period cancellations is a useful positive preprocessing rule, not a derandomization.
- Computing the resulting full-gap problem in deterministic polynomial time on this subclass would imply \(P=BQP\) for total languages. No class separation, runtime lower bound for arbitrary algebraic contraction, or lower bound for approximation via a different knot with the same special value follows.

The dependency-free [verification script](./verify_jones_high_distance_plat.py) checks the generator-period identity exactly in the rank-two cyclotomic algebra spanned by \(I,E_i\), verifies actual word round trips and cap permutations, and tests alternation across both the braid and the caps. The distance and all-diagram bounds are theorem applications, not measured with the finite tests.
