# Ground-energy rigidity for marked lattice Gaussian quotients

**Scope.** This compares completely given lattice models, or explicit exact tables for them. It concerns equality and factorization across the entire width family, not inference from observations or computation of an unknown map. There are no scheme parameters.

Let \(\Lambda\) be a full lattice in a real Euclidean space, with squared norm from its given positive definite form. Let \(M\subseteq\Lambda\) be a full-rank sublattice, and mark the quotient by a given surjection \(\phi:\Lambda\to G\) to a finite abelian group with kernel \(M\). Put
\[
 E(g)=\min_{\phi(v)=g}\|v\|^2,\qquad
 P_t(g)=\frac{\sum_{\phi(v)=g}e^{-t\|v\|^2}}
                   {\sum_{v\in\Lambda}e^{-t\|v\|^2}},\qquad t>0.
\]
Let \(V(L)\) denote the closed Voronoi cell at 0 of a lattice \(L\). Assume
\[
                    4\,V(\Lambda)\subseteq V(M). \tag{1}
\]
This always holds for \(M=q\Lambda\) with integer \(q\ge4\), and also whenever \(M\subseteq q\Lambda\) for such a \(q\). The proof uses only a weaker hypothesis described below.

**Theorem 1 (complete comparison).** For any two prescribed models with a common label group \(G\), each satisfying (1), the following are equivalent:

1. Their forward laws \(P_t\) agree on a nonempty open interval of \(t>0\).
2. Their labeled ground-energy tables \(E:G\to\mathbb R_{\ge0}\) agree.
3. There is a lattice isometry \(U:\Lambda_1\to\Lambda_2\) respecting labels: \(\phi_2(Uv)=\phi_1(v)\) for all \(v\). This carries \(M_1\) onto \(M_2\).

The isometry respecting all labels is unique under (1). For two forms on \(\mathbb Z^d\) with the standard labels modulo \(q\ge4\), it is exactly an integral unimodular basis change congruent to the identity modulo \(q\). In particular one does not need the entire coset theta series to check the invariant: in the given regime the leading energies suffice, including at Voronoi face ties and without rational-independence assumptions on the form.

**Theorem 2 (factorization).** Fix a decomposition \(G=G_1\oplus\cdots\oplus G_b\) of the given labels. Under the same hypothesis, the following are equivalent:

1. \(P_t\) factors across the indicated blocks throughout a nonempty open interval of widths.
2. \(E(g_1,\ldots,g_b)=\sum_i E(0,\ldots,g_i,\ldots,0)\).
3. \(\Lambda\) has an orthogonal lattice direct sum \(\Lambda=\bigoplus_i\Lambda_i\) with \(\phi(\Lambda_i)=G_i\) in the designated coordinate block. In this case \(M=\bigoplus_i(M\cap\Lambda_i)\), and the laws factor for every \(t>0\).

Where this splitting exists, its sublattices for the given labeled partition are unique. This is a statement about an interval of widths: unrelated forms can have the same forward laws at occasional fixed settings in other families, and no fixed-width characterization is asserted here.

## 1. Selecting short lifts without seeing a lift

The central certificate is the doubling equality. Compute from the supplied table
\[
             S=\{g\in G:E(2g)=4E(g)\}. \tag{2}
\]
A shortest representative \(v\) of a class \(g\) lies in \(V(M)\), since being shortest is exactly \(\|v\|\le\|v-m\|\) for every \(m\in M\). Then \(2v\) is a candidate for \(2g\). Equality in (2) holds exactly when that candidate is shortest, i.e. \(2v\in V(M)\). Thus if \(g\in S\), its representative belongs to \(\tfrac12 V(M)\), which lies strictly inside \(V(M)\) because \(V(M)\) is convex and contains a ball about 0. Its shortest representative \(u_g\) is therefore unique. Conversely any vector of \(\Lambda\cap\tfrac12 V(M)\) is the unique representative of some \(g\in S\). No classification of nearest points outside \(S\) is needed.

For two selected classes \(g,h\), the sum \(u_g+u_h\) lies in \(V(M)\) by convexity. It is therefore a shortest representative of \(g+h\), even if that class has other shortest representatives. This yields the exact Gram table
\[
       \langle u_g,u_h\rangle
        =\tfrac12\big(E(g+h)-E(g)-E(h)\big),\qquad g,h\in S.
        \tag{3}
\]
These two elementary tests encode short lattice vectors and their mutual angles using only labeled energies.

## 2. Why the selected set generates the full lattice

The nonzero translations \(w\) for which \(V(\Lambda)\cap(w+V(\Lambda))\ne\varnothing\) generate \(\Lambda\). For completeness consider a segment from 0 to a lattice point \(v\), and all translates of \(V(\Lambda)\) meeting it. There are finitely many, by local finiteness of the lattice and boundedness of the Voronoi cell; their intersections with the segment form a finite closed interval cover. The intersection graph of that cover is connected (otherwise the segment would be a union of two disjoint nonempty closed subsets). Consequently there is a sequence of touching cells from the cell at 0 to the cell at \(v\); the successive center differences sum to \(v\).

Every such difference \(w\) belongs to \(2V(\Lambda)\). In fact if \(x\in V(\Lambda)\cap(w+V(\Lambda))\), then \(x\) and \(w-x\) both belong to \(V(\Lambda)\) by central symmetry. Their midpoint is \(w/2\in V(\Lambda)\). Thus under (1) every center difference belongs to \(\tfrac12 V(M)\), so all of them occur among the \(u_g\). This proves the generation claim. More generally the entire proof needs only that \(\Lambda\cap\tfrac12 V(M)\) generate \(\Lambda\); (1) is a sufficient condition valid in all dimensions, not an assertion of necessity. For \(M\subseteq q\Lambda\), the inequalities defining \(V(M)\) include no more competitors than those for \(V(q\Lambda)=qV(\Lambda)\), proving the promised examples of (1).

## 3. Proof of the comparison theorem

Each \(P_t(g)\) is real analytic on \(t>0\), since the defining sums are normally convergent on compact subsets of \(\Re t>0\) and the denominator is strictly positive for real \(t>0\). Hence equality on an open interval extends throughout \(t>0\). At large \(t\),
\[
                   -t^{-1}\log P_t(g)\longrightarrow E(g).
\]
To see this, the numerator is at least \(e^{-tE(g)}\). After dividing it by that exponential, for \(t\ge1\) the sum is bounded above by \(\sum_{\phi(v)=g} e^{-(\|v\|^2-E(g))}<\infty\). The denominator tends to 1 by dominated convergence. This proves \(1\Rightarrow2\).

If the tables agree, both models select the same \(S\) and have the same Gram matrix (3). Equality of Gram matrices makes the assignment \(u_{1,g}\mapsto u_{2,g}\) a uniquely defined real linear isometry of their spans: a linear relation among one list has squared norm zero and hence the same relation holds in the other. Both spans are full, and both lists generate the underlying lattice over \(\mathbb Z\), by Section 2. Therefore the isometry is onto at the lattice level. The labels agree on this generating set, so the isometry preserves every label. Any label-preserving isometry necessarily carries each unique shortest selected lift to its matching one, proving uniqueness. This gives \(2\Rightarrow3\), and \(3\Rightarrow1\) follows by changing variables in the defining sums.

If rational energies are given as an **explicit full table**, the comparison and even the abstract Gram presentation of the marked lattice take polynomial bit complexity in that table's size. For clarity form (3), choose a maximal linearly independent family of Gram columns, and express each selected lift in this independent real basis by rational linear elimination. The resulting rational coordinate columns generate a full-rank lattice in \(\mathbb Q^d\); clear a common denominator and take column Hermite normal form with integer preimages. The preimages also give the labels by summing the original marked labels. This yields a basis with its Gram matrix and its map to \(G\). No claim is made that computing \(E\) itself from a succinct lattice representation takes polynomial time, or that the full table is small.

## 4. Proof of the factorization theorem

As before the equalities expressing independence on an open interval extend to all \(t>0\) by real analyticity. The leading energy of the \(i\)-th marginal at \(g_i\) is \(\min_{h_{-i}}E(g_i,h_{-i})\), by the same exponential bound (or the finite number of quotient labels). Independence makes \(E\) the sum of these marginal functions. They all vanish at zero and are nonnegative, since \(E(0)=0\). In such a sum the \(i\)-th function is therefore exactly the restriction of \(E\) to the \(i\)-th coordinate subgroup. This proves \(1\Rightarrow2\).

Under additivity \(E=\sum_i E_i\), each deficit \(4E_i(g_i)-E_i(2g_i)\) is nonnegative: that holds for \(E\) on any subgroup by doubling a shortest candidate. Their sum is zero exactly when each is zero. Thus \(S=S_1\times\cdots\times S_b\) with \(S_i\) selected on the pure subgroup \(G_i\). For pure representatives in different blocks, (3) gives zero inner product by additivity. Further, any \(g\in S\) has \(u_g=\sum_i u_{g_i}\), where \(g_i\) denotes the corresponding pure label. Indeed this sum has label \(g\) and, by mutual orthogonality, squared norm \(\sum_i E_i(g_i)=E(g)\); uniqueness in \(S\) gives the assertion. (This argument works for any number of blocks, without a bound on the sum of \(b\) half-cells.)

The pure lifts generate orthogonal sublattices \(\Lambda_i\). Their union generates all of \(\Lambda\) since all the selected lifts do; their orthogonality implies the sum is direct. Their images lie in the designated groups and together image all of \(G\), so each image is the whole designated group. For an element of \(M\), its lattice summands have separate labels adding to zero and hence each belongs to the appropriate \(M\cap\Lambda_i\). This gives \(2\Rightarrow3\) including the kernel split. The orthogonal decomposition then directly factors the Gaussian sums for every \(t>0\). Uniqueness follows since under any such decomposition a shortest lift of a pure label has all other components zero (zero is the unique zero-length lift in those blocks). Hence every selected pure lift lies in its designated sublattice, and their union already generates the complete direct sum.

## Prior context and scope

* [Dutour Sikirić–Kummer, *Iso Edge Domains*](https://arxiv.org/abs/2102.11139), Section 5, formulates the Conway–Sloane vonorm problem using the labeled minima of \(\Lambda/2\Lambda\), i.e. level-two tropical theta constants, and proves its dimension-five case. This note uses **more residue levels** (uniformly \(q\ge4\)), giving a doubling test that is unavailable at level two. It does not claim any resolution at levels two or three, or any novelty for tropicalizing Gaussian sums.
* [Micciancio–Voulgaris, *Computing the Relevant Vectors of the Voronoi Cell of a Lattice*](https://cseweb.ucsd.edu/~pvoulgar/files/voronoi_draft_22n.pdf), Theorem 1.1, states the classical Voronoi relevant-vector characterization via the unique sign pair in a parity class. The touching-cell argument here is elementary and includes higher-codimension contacts; no general closest-vector algorithm is used.
* [Kannan–Bachem, *Polynomial Algorithms for Computing the Smith and Hermite Normal Forms of an Integer Matrix*](https://doi.org/10.1137/0208040) is the bit-complexity context for the explicit-table postprocessing. The certificate is a comparison of given ground-energy tables, not guidance for obtaining unknown lattice information from samples.
* The [modular Gaussian switching note](modular-gaussian-switching-order.md) studies a different parameter, a perturbation of the off-diagonal precision at fixed diagonal. It shows why single-setting congruence can hide off-diagonal terms. Here the full scalar width family, together with (1), identifies exactly the marked metric equivalence. No assertion about an actual Ring-LWE distribution or unknown multiplier follows.
