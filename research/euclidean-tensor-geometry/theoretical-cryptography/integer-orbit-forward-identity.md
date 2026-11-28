# Integer orbit certificates for exact products of local values

This gives a simpler and uniform strengthening of [the spectral-support forward-identity result](spectral-support-forward-identity.md). The earlier positive test had polynomial complexity for each fixed scalar modulus. The new test is polynomial also when the modulus is part of the input and its rational tables are explicit across all residues. It replaces the separate treatment of phases by an integral relation lattice. The earlier composite-modulus hardness result, where Fourier supports may have holes, is unchanged.

## 1. A general product identity lemma

Let \(u_0\in\{0,1\}^b\) be given, together with explicit coordinate permutations \(P_1,\ldots,P_g\) on \(b\) positions. Write \(\mathcal O\) for its orbit under the group they generate. This orbit can be exponentially large. Let \(a_1,\ldots,a_b\) be elements of any abelian multiplicative group \(H\). Suppose we can evaluate whether a product of at most \(b\) supplied elements equals \(1\).

**Lemma.** There is a deterministic polynomial-time procedure, in \(b,g\) apart from the given product evaluations, to choose
\[
                      \mathcal B\subseteq\mathcal O,\qquad
                      |\mathcal B|=O(b^2\log(2b)),
\]
such that \(\mathbb Z\mathcal B=\mathbb Z\mathcal O\). In particular
\[
                 \prod_{j:u_j=1}a_j=1\quad (u\in\mathcal O) \tag{1}
\]
holds if and only if it holds on \(\mathcal B\). The set \(\mathcal B\) uses only the permutation data and not the group \(H\) or the labels. Each retained vector can have a polynomial-length word from \(u_0\) attached as its certificate.

**Algorithm.** Start with \(u_0\), omitting it if it is zero. Apply each \(P_i\) to each retained vector and add the result if it is not in the current integer span. Continue processing additions until that span is stable under all generators. Use exact integer lattice membership, for instance via Hermite or Smith normal form; rational span membership is not substituted. Store only the actual new orbit vectors, not the entries of a transformed normal-form basis as test vectors.

To see that the algorithm stops in polynomial time, consider an interval during which the rank of the growing lattice is a fixed \(r\ge1\). Its rational span \(W\) stays fixed in that interval. At the start of the interval, select \(r\) independent retained vectors. Some projection to \(r\) coordinate positions is injective on \(W\). The images of these vectors have determinant of absolute value at most \(r^{r/2}\) by Hadamard's bound for zero-one columns. The image of \(W\cap\mathbb Z^b\) lies in \(\mathbb Z^r\). The index inside \(W\cap\mathbb Z^b\) of the starting lattice in this interval is thus at most \(r^{r/2}\): the projected starting lattice contains the subgroup formed by the selected independent columns, and replacing the ambient \(\mathbb Z^r\) by an intermediate subgroup can only decrease the index. Each addition that preserves rank strictly decreases the index by a factor at least two. Sum over \(r\le b\), including the rank-increasing additions, to obtain the claimed retention bound. All membership inputs consist only of polynomially many zero-one vectors. A queue that checks the generator images of each retained vector once suffices, since an earlier member cannot become a nonmember after enlargement. Word lengths grow by at most one per addition along a chain.

At termination, the lattice is invariant under every generator. Each permutation has finite order, so additive stability under it yields stability under its inverse as well. Because the lattice contains \(u_0\), it contains the full orbit. The converse inclusion holds at every step. Finally \(z\mapsto\prod_j a_j^{z_j}\) is a group homomorphism \(\mathbb Z^b\to H\). Its kernel contains \(\mathbb Z\mathcal B\) exactly when it contains every selected vector. Products are evaluated only at actual zero-one vectors, so one never raises an algebraic number to the potentially enormous exponents of a change-of-basis matrix.

### Why the integer lattice is needed

Let the orbit be the one-hot encoding of \(x\in\mathbb F_2^3\), with two feature positions per coordinate. The encodings of \(000,110,101,011\) form a rational basis for the span of all eight encodings: after subtracting the first, the three coordinate contrasts have determinant of magnitude \(2\). But if the feature for a 1 in any coordinate is labeled \(-1\), and those for 0 are labeled \(1\), all four basis probes give \(1\) while the encoding of \(100\) gives \(-1\). The missing integral relation is not a numerical precision issue. The integer test handles all phases in the label group without computing its torsion.

## 2. Uniform application to exact identity of forward laws

Let \(q\ge2\) be part of the input. Write \(C_q=\mathbb Z/q\mathbb Z\). Consider two supplied laws on the same finite abelian group \(G\), given as a product of cyclic groups of orders dividing \(q\), of the form
\[
              \sum_i a_iZ_i,\qquad Z_i\in C_q\text{ independent},
\]
with given directions \(a_i\) and one rational entry for every residue in each scalar table. One deterministic start can be added as a point-mass factor. Suppose the nonzero Fourier support of each scalar table is a subgroup of the scalar dual. This promise is checkable and is automatic for rational scalar tables at any prime \(q\).

**Corollary.** Exact equality of the two forward laws, and exact independence of designated blocks of one forward law, are deterministically decidable in polynomial bit time in the explicit input, uniformly in \(q\). In particular, unlike the earlier proof, the polynomial exponent does not depend on the modulus. The result does not claim time polynomial in \(\log q\) for a scalar table that is instead given by a compressed formula.

**Proof.** The uniform-subgroup quotient step is as in the preceding work. If a scalar Fourier support is \(\operatorname{Ann}(W_i)\), that scalar law is uniform on cosets of \(W_i\), and the output Fourier support is exactly \(\operatorname{Ann}(\sum_i a_iW_i)\). Unequal resulting subgroups certify unequal laws; for equal ones, compare the two quotient laws on \(G/W\). Every reached scalar Fourier value on this quotient is nonzero. These subgroup tests and conversions use integer Smith computations on the supplied cyclic-coordinate relations. Scalar Fourier values are exactly evaluable in \(\mathbb Q(\zeta_q)\). For prime \(q\), the minimal polynomial \(1+X+\cdots+X^{q-1}\) shows directly that a rational scalar law with a nontrivial Fourier zero is uniform, proving the stated automatic case.

Let \(D=\widehat{G/W}\), and write the ratio of the two transforms as
\[
                     F(x)=\prod_{i=1}^N f_i(h_i(x)),\qquad x\in D. \tag{2}
\]
Every \(h_i:D\to C_q\) is the frequency pullback associated with its supplied direction. The local table \(f_i\) on its reached subgroup consists of its nonzero Fourier values or their inverses, according to the side in the ratio. One may leave arbitrary labels at unreachable positions. The test is whether (2) is identically \(1\).

Use \(b=Nq\) feature positions labeled by \((i,t)\) with \(t\in C_q\). Encode \(x\in D\) by placing a 1 at each \((i,h_i(x))\) and 0 elsewhere. Encode zero to obtain \(u_0\). Adding a generator \(v\) of \(D\) permutes positions in block \(i\) by \(t\mapsto t+h_i(v)\). Thus the set of encodings is exactly the orbit of \(u_0\) under these explicit permutations. The lemma finds polynomially many actual encodings that suffice to test (2) with the labels \(f_i(t)\). Equivalently evaluate on each selected encoding the two original products and cross-multiply, avoiding inverses altogether.

All power-basis arithmetic has polynomial bit cost in the input table length: the cyclotomic degree is at most \(q\), and the cyclotomic polynomials used to construct \(\Phi_q\) can be computed by exact monic division in the factorization of \(X^q-1\) over its divisors. Their coefficient bit bounds are \(O(q)\) by the root-of-unity product formula, and multiplying at most \(N\) factors of polynomial bit size and reducing by the fixed monic polynomial preserves polynomial bit length. Here \(q\) itself is bounded by the explicit size of a nonempty scalar table; a list with no factors is trivially a point mass. Thus exact comparisons in (2) and the normal forms both have uniform polynomial complexity.

Finally, the product of the designated marginal laws is another presentation with the same properties: use fresh independent scalar copies for each projected direction. Compare it to the original law by the algorithm. This gives independence, including simultaneous independence of any number of declared blocks.

## 3. Scope and reuse

- The earlier [fixed-modulus result](spectral-support-forward-identity.md) proved the same positive assertion with modulus-dependent complexity through rational Fourier separation and separate finite-phase probes. The integer orbit certificate is a different and shorter proof, uniform for explicit tables, and does not alter the earlier strict-support obstruction: in its absence the independence/equality problems are already coNP-complete at each fixed composite modulus.
- The orbit lemma does not require the permutations to commute, nor the local labels to be Fourier values. It certifies any multiplicative identity along a known permutation orbit with abelian labels and an available equality test. For example, for a group presented through finitely many given homomorphisms into explicit finite groups, local table evaluations on the simultaneous images are a one-hot permutation orbit under left translation. It does not assume that one can enumerate the full group or its stabilizers.
- [Kannan–Bachem](https://doi.org/10.1137/0208040) supplies the polynomial bit algorithms for integer Hermite and Smith forms. [Permutation-invariant construction of glued lattices](https://arxiv.org/abs/2609.20952) uses lattices generated by cyclic permutation orbits for structural lattice questions; here the only property needed is the short greedy sequence of strict lattice inclusions, for arbitrary supplied permutation generators and product identity along their orbit. No novelty is claimed for integer normal forms or for permutation orbit lattices themselves.
- The earlier [progression-specific test](vector-progression-law-identity.md) stays useful for binary-encoded \(p\) and progression lengths that can be given without expanding an explicit table of length \(p\). This supplement is uniform in the explicit representation, not a solution for that compressed representation on arbitrary scalar laws.

No unknown coefficients, observations, or cryptographic target occur. The conclusion is about exact identity of fully supplied forward laws, not evaluation of a target point probability or solving a general inverse problem.
