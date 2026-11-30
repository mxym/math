# Tree-factorability and word separators of the canonical two-stage Fourier block

A small number of Boolean wires and bounded local evaluation do not imply the local tree-factorability hypothesis of the Factor-Tree theorem. The second-stage transform predicate in a specified exact arithmetic network gives a direct counterexample. A separate statement below survives arbitrary rewiring of the whole forward transform, **if its external limbs and spectrum are kept as whole-word indices**. Both statements concern open tensors used inside an exact count. Neither is a lower bound for the computation of a closed scalar, for integer factorization, or for any algorithm.

## 1. The actual local gate and the documented positive theorem

In [Akshima et al., v0.2, Eqs. (7)–(8), Theorem 3 and Figure 1, pp. 8–10](https://github.com/bochum-crypto/subexponential-ecdl/blob/1ee44e562b1b9a50ea339f3b8f81112b5a24b96f/subexponential-ecdl.pdf), the arithmetic word ring is
\[
 A=\mathbb Z/Q\mathbb Z,\quad Q=2^J+1,\qquad
 k=J/4,\quad n=\lceil d/k\rceil,\quad L\ge 2n,\quad L=L_1L_2.
\]
Here \(d\) is the operand bit length, \(J\) is the least power of two whose square is at least \(64(d+1)\), \(L\) is the least power of two at least \(2n\), and \(L_1,L_2\) are the balanced power-of-two split of \(L\). Thus \(J,L=\Theta(\sqrt d)\) and \(L_i=\Theta(d^{1/4})\). Each ring element is encoded as the unique residue from \(0\) through \(Q-1\), on \(J+1\) bits. The power \(\omega=2^{2J/L}\) has \(\omega^{L/2}=-1\) and \(L\) is a unit. The inspected PDF has 523,581 bytes and SHA-256 82e273629b437660607117d5e99f400141ed7aa78b25c6749b03651f42deaa11.

For each fixed \(t_1\), the second-stage forward predicate \(G_{t_1}\) checks (8). Its \(L_2\) input words \(y_{j_2,t_1}\) are mapped to \(L_2\) output words by the length-\(L_2\) Fourier matrix with root \(\omega^{L_1}\). It is invertible over \(A\): the source's root-sum argument applies at length \(L_2\) since \(2\) is a unit and \((\omega^{L_1})^{L_2/2}=-1\) when \(L_2>1\). Length one is the identity. The inverse uses the inverse root and the unit \(L_2^{-1}\).

Regard this predicate as a tensor on separate **binary** ports and flatten across all its input bits versus all its output bits. Restrict row and column labels to the canonical word codes. The submatrix is a permutation matrix of order \(Q^{L_2}\). Its rank is \(Q^{L_2}\) over every coefficient field, including characteristic two. The ring used in the predicate and the coefficient field used for this rank are distinct. The bound needs no assertion about how the predicate is defined at invalid input codes or about which valid inputs reach the gate in a closed computation.

[Dudek–Dueñas-Osorio–Vardi, *Efficient Contraction of Large Tensor Networks for Weighted Model Counting through Graph Decompositions*, arXiv:1908.04381v2, Definition 10 and Theorem 6](https://arxiv.org/pdf/1908.04381v2) provide a positive, different interface. Each supplied tensor must admit an exact replacement on **every** dimension tree on its separate indices, with internal bond dimensions no greater than the alphabet size of some displayed port of that tensor. When this holds for all tensors, the structure graph has a supplied tree decomposition of width \(w\ge1\), and there are at most three remaining free indices, Theorem 6 provides replacements by tensors of order at most three and a contraction tree of max order at most \(\lceil4(w+1)/3\rceil\), without increasing the bond dimension. The source's max-rank in this statement is tensor *order*, not flattening rank. It does not infer tree-factorability from efficient entry evaluation; for a succinct tensor application, the local replacements also need constructive exact descriptions and a bit-cost bound. Closing the network satisfies the free-index restriction but says nothing about the local hypothesis.

Choose a binary dimension tree with an edge separating all the input ports of \(G_{t_1}\) from all the output ports. An exact representation on it with that edge of dimension \(D\) writes the flattening as a sum of at most \(D\) outer products, by conditioning the bond. Consequently it needs
\[
 D\ge Q^{L_2},\qquad \log_2D\ge L_2\log_2 Q=\Theta(d^{3/4}).
\]
Definition 10 would give \(D\le2\). The conclusion extends to exact signed tensor networks over any nonzero commutative coefficient ring, by reducing through one maximal ideal: the identities at entries 0 and 1 and the permutation submatrix are preserved. Grouping into canonical words does not repair universal tree-factorability: the same dimension tree at word level needs \(D\ge Q^{L_2}\), not \(D\le Q\) when \(L_2>1\).

This is a property of the actual supplied gate. [Shunia, Hexagon 2610.00711v1, Theorems 2–3 and Lemma 4](https://hexagonmath.org/pdf/2610.00711v1) uses the above network and imposes pin conditions at the designated external binary edges by changing endpoint predicates. The \(G_{t_1}\) gates are not endpoints of operand or final product edges. Subdividing by equality predicates to apply the exact-contraction theorem does not change the retained \(G_{t_1}\) tensors. Thus the documented Factor-Tree premise is false for these literal networks, not merely absent from the stated hypotheses. This concerns the quantitative proof just cited, not a separate claim about every network in the Rudich–Rousseau formal development. This does **not** prove the rank on the specific dimension tree selected by any particular decomposition of the structure graph, or exclude all trees for one local gate. The [earlier raw topology audit](multiplication-open-interface-width.md) gave a line-graph obstruction without local replacement; the present claim concerns the additional algebraic promise needed to replace those vertices.

## 2. A representation-independent bound with an explicit word boundary

Let \(I\subseteq \mathbb Z/L\mathbb Z\) be \(m>0\) positions of independent live full limbs with alphabet \(D_0=\{0,1,\ldots,2^k-1\}\). Fix the other positions to any legal constants; the partial highest limb, if any, can be fixed as well. Keep all \(L\) canonical spectrum words open. The two forward stages, with the intermediate words summed, give precisely the \(0/1\) tensor
\[
 T(x,y)=[\,y=c+F_{:,I}x\,],
 \qquad x\in D_0^I,\quad y\in A^L,\quad F_{t,j}=\omega^{tj},
 \tag{1}
\]
with a fixed shift \(c\) from the pinned inputs. This follows by (7)–(8), including uniqueness of the canonical intermediate values. The following arguments work for arbitrary \(I,c\), not just consecutive live limbs.

### Exact cut-rank formula

Split the input words into \(I_a,I_b\) and the output words into \(S_a,S_b\), using the corresponding paired sides. The flattening of (1) across those sides has rank
\[
 \big|F_{S_a,I_b}D_0^{I_b}\big|\;
 \big|F_{S_b,I_a}D_0^{I_a}\big|
 \tag{2}
\]
over every field. In fact this formula applies to any block of homomorphisms of finite abelian groups with independent restricted inputs and full output alphabets. On each side, subtract the contribution of the same-side input and the local shift from its output. These are bijections of the row and column labels. The resulting matrix checks two conditions \(z_a=F_{S_a,I_b}x_b\) and \(z_b=F_{S_b,I_a}x_a\). For each pair of cross image values \(u,v\), all rows with \(z_a=u,F_{S_b,I_a}x_a=v\) and all columns with \(z_b=v,F_{S_a,I_b}x_b=u\) form a nonempty all-ones block. The blocks have disjoint row and column sets; all other rows and columns are zero. Each block has rank one, not depending on its size or on characteristic. Pinning one or more whole input words merely changes \(I,c\); marginalizing whole output words just omits those rows of \(F\), with no multiplicity because the omitted outputs are individually determined.

### A clipped-alphabet bound over the composite word ring

For output positions \(S\) and input positions \(U\), define
\[
 h(S,U)=\max_{a\in\mathbb Z/L\mathbb Z}
          |\,U\cap(a+\{0,\ldots,|S|-1\})\,|.
\]
If \(S\) is empty set \(h(S,U)=0\). Then
\[
 |F_{S,U}D_0^U|\ge 2^{k h(S,U)},\qquad
 h(S,U)\ge |S||U|/L.                                       \tag{3}
\]
Indeed, for \(a=0\) the square matrix on \(S\) and the first \(|S|\) columns is Vandermonde. Each difference \(\omega^i-\omega^j\), \(i\ne j\bmod L\), is a unit even if \(Q\) is composite. Write \(i-j=2^v b\) modulo \(L\) with \(b\) odd and \(0\le v<\log_2 L\). For \(r=\omega^{i-j}\) and \(u=L/2^{v+1}\), one has \(r^u=-1\), hence
\[
 (1-r)(1+r+\cdots+r^{u-1})=2.
\]
The Vandermonde determinant is therefore a unit. Translating the interval of columns by \(a\) multiplies each row by the unit \(\omega^{ta}\), so each translated pivot is also invertible. In the shift with largest overlap, hold the other inputs at zero: the overlap columns remain injective on all their ring coordinates, hence on their actual \(k\)-bit alphabet. Averaging overlap sizes over the \(L\) shifts gives the last inequality. Using a minor only over an unknown residue field would not justify this clipped-alphabet estimate. In particular, (2) and (3) give
\[
 \log_2\operatorname{rank}T_{a|b}
 \;\ge\; \frac{k}{L}\bigl(|S_a||I_b|+|S_b||I_a|\bigr).
 \tag{4}
\]

### Weighted primal separators

In any exact representation with these labelled terminals as indivisible indices, make a primal graph on all indices by joining every pair that occurs in a common local factor. Give each index of alphabet size \(D_e\) weight \(\log_2 D_e\), and write \(b\) for the smallest maximum bag weight of a tree decomposition. The network may have arbitrary topology and size, and arbitrary exact signed weights. A canonical output word costs \(\log_2 Q\), not one. An enlarged alphabet with invalid codes rejected only increases its weight; it suffices to restrict the port to canonical codes beforehand.

For the parameters above (\(m\le n\le L/2\) and \(\log_2 Q>4k\)),
\[
                         b\ge km/8.                        \tag{5}
\]
To see this, suppose all bags in one decomposition had weight \(<km/8\). Assign the unit mass of each live input terminal to a bag containing it, and take a weighted centroid bag \(C\). Each component of the primal graph with \(C\) deleted has at most \(m/2\) live input terminals: the bags containing that component form a connected subtree in a single branch away from the centroid. The bag contains fewer than \(m/8\) input words and fewer than \(m/32\) output words. Group whole components into two sides with at least \(m/6\) input terminals each. If one component has at least \(m/6\), use it as the first side (it has at most \(m/2\)). Otherwise add components until the first side reaches \(m/6\); it then has less than \(m/3\). The remaining side has enough in either case.

Pin all separator input words to zero and sum all separator output words. In the resulting cut, (4) shows that the log-rank is at least
\[
 \frac{km}{6L}\bigl(L-\#\text{separator output words}\bigr)
       > \frac{km}{6}(1-1/64) > km/8.
\]
But conditioning all internal indices and all marginalized outputs in \(C\) expresses the same matrix as a sum of outer products, one per assignment of those indices. This is because no factor can meet both sides off the separator. Hence its log-rank is at most the weight of \(C\), a contradiction. The argument over any nonzero commutative coefficient ring again reduces through a maximal ideal, not through a prime of \(Q\).

In particular, use the operand whose bits are not prefix-pinned in the literal arithmetic network, and fix just its incomplete high limb if there is one. Then \(m=\lfloor d/k\rfloor\) and \(km>d-k\) unless no limb is incomplete, in which case \(km=d\). So (5) is \(\Omega(d)\). These are live coordinates of the open forward subnetwork, not a claim that every operand can extend to the closed pinned-product network. The restriction can only lower the width: pinning a coordinate deletes an axis of its local factors, or one may keep the original bags. This rules out logarithmic bag capacity even when completely rewiring the forward box and even over a field, provided the replacement is exact at its separate **whole-word boundary**. The upper bound \(O(d)\) at that boundary is immediate from the original forward box (or its grouped-word form).

As another consequence of (4), a subcubic dimension tree with one leaf per whole word has an edge splitting the \(L\) output leaves with at least \(L/3\) on each side, by taking the largest branch of a weighted centroid. The exact bond there has dimension at least \(2^{km/3}\), regardless of where its input leaves are. This consequence is limited to trees on words, not arbitrary dimension trees on individual bits.

## 3. Boundary and prior art

[Thompson, *Area-Time Complexity for VLSI*, §5](https://caltechconf.library.caltech.edu/180/1/CDThompson.pdf) already relates the full DFT's cross submatrices to information exchange. [Bilardi–Hornick–Sarrafzadeh, *Optimal VLSI Architectures for Multidimensional DFT*, §4, Lemmas 3–5 and Theorem 1](https://doi.org/10.1145/72935.72963) already use translated independent column sets and average intersections for the full-alphabet modular DFT (the [proceedings scan](https://www.academia.edu/121374903/Optimal_VLSI_architectures_for_multidimensional_DFT) includes this proof). Neither translated Fourier pivots nor open-transform information constraints are novelty claims here. The scoped additions are the exact field-independent graph-tensor cut identity for restricted inputs, its clipped-limb unit-minor specialization and weighted separator consequence, and the precisely located failure of the Factor-Tree premise on the gate actually supplied to this exact-count proof. No worldwide priority claim is made.

The first statement is a bit-port obstruction to an **every-tree local promise**. The second is an every-representation obstruction only while the specified forward box remains an open exact interface with indivisible word coordinates. Neither excludes a decomposition that uses only particular compatible bit trees, a circuit with word axes split into bits at an essential cut, or elimination of the word boundary by a global identity with downstream constraints. In particular, a representation of the fully closed count need not retain an isolated transform box and is not constrained by (5). No bit-time lower bound follows from these representation statements. The October 25 exact contraction theorem remains applicable under its own graph and evaluation hypotheses; it does not require Factor-Tree's certificate.

Exact finite checks, only on synthetic Fourier tensors: 224 root-difference unit tests (including composite word rings), 7,176 cyclic overlap instances, 980 clipped-image inequalities, 3,920 direct flattening ranks in characteristics 2, 3, 5 and 7 on 980 affine graph tensors (28,494 legal points), and 88,685 canonical transform points in permutation checks. The weighted separator proof is combinatorial, independent of these checks. No integer factorization or recovery procedure was designed, changed, or run.
