# Deterministic exact convolution identity by an integer reachable span

Two independent sums of fully supplied finite-group sources can have laws of exponentially large support. At fixed exponent, if the local Fourier transforms never vanish, or vanish exactly outside a subgroup, the two laws can nevertheless be compared in deterministic polynomial **bit** time. The construction tests a short list of genuine characters. It catches complex phases including characteristic-prime torsion, not only absolute values. It does not factor algebraic numbers, compute multiplicative relations, or expand the full law.

The reusable ingredient is an integer version of the reachable-span method for sums of finite-state tables. It handles all abelian output groups at once. The inputs are known descriptions of mathematical laws; there are no observations, unknown parameters or implementation claims.

## 1. An integer evaluation-set theorem

Consider \(m\ge1\) deterministic state machines. The finite state set of machine \(i\) has size \(s_i\), and the initial states are specified. At each of \(b\) stages there is a supplied nonempty finite input alphabet \(C_j\); for each \(c\in C_j\) the transition at that stage is any given function on each state set. A word \(w=(c_1,\ldots,c_b)\) yields final states \(h_i(w)\). Put \(T=\sum_i s_i\).

**Theorem 1.** In deterministic time polynomial in the total sizes of these state and transition tables and the number of stages, one can construct a set \(\mathcal W\) of valid words with
\[
                  |\mathcal W|\le T+\left\lfloor\tfrac T2\log_2 m\right\rfloor
                  \tag{1}
\]
such that the following implication holds simultaneously for **every** abelian group \(B\), written multiplicatively, and every choice of terminal tables \(f_i:\{1,\ldots,s_i\}\to B\):
\[
   \prod_{i=1}^m f_i(h_i(w))=1\quad\hbox{for every }w\in\mathcal W
       \quad\Longleftrightarrow\quad
   \prod_{i=1}^m f_i(h_i(w))=1\quad\hbox{for every valid }w .
   \tag{2}
\]
The construction is independent of the values \(f_i\) and does not operate in \(B\). The same result holds for signed products, by replacing a terminal table by its pointwise inverse.

Here is a finite abelian application of the same theorem. Given generators \(g_1,\ldots,g_d\) of \(D\), with positive binary-encoded order bounds \(M_j\ge\operatorname{ord}(g_j)\), take a list of given homomorphisms \(L_i:D\to H_i\). Each local group \(H_i\) is small in the sense that its whole terminal table is part of the description. Use one binary stage for each bit of a raw coefficient \(a_j\in[0,2^{\lceil\log_2 M_j\rceil})\) of \(g_j\), and use local state \(L_i(\sum_j a_jg_j)\). The bit \(c\) in position \(k\) adds \(c2^k L_i(g_j)\) to that state. All binary words yield valid elements of \(D\) and cover \(D\), even if the generators are dependent or a binary range extends beyond the generator order. Thus (1) is an explicit evaluation set in \(D\), constructible from the maps and the generator data, and independent of all table values. Construction takes polynomial bit time even when \(|D|\) or some \(M_j\) are exponentially large, provided local arithmetic and the specified transition tables have polynomial size. Modular powers here need only repeated doubling, never traversal of an ambient cyclic coordinate. Inverses in (2) do not require reciprocal table values to be represented explicitly.

### Proof of Theorem 1

For a prefix \(w\) at layer \(j\), define \(v(w)\in\mathbb Z^T\) by concatenating the unit vector of the current state of each machine. Thus \(v(w)\) is a zero-one vector with exactly \(m\) ones. At layer \(j\) and fixed letter \(c\), the states advance by a known integer-linear operator \(P_j(c)\): each basis vector is sent to the basis vector of its successor in the same machine. In particular the operator is linear even when the transition is not a permutation. Let
\[
     \mathcal L_j=\operatorname{span}_{\mathbb Z}
                   \{\,v(w):w\text{ a prefix of length }j\,\}.
\]
If selected actual prefixes generate \(\mathcal L_{j-1}\), extending them by every letter in \(C_j\) yields an actual candidate list that generates \(\mathcal L_j\). Indeed applying an integer-linear operator to an integer span commutes with taking the span, and the new lattice is the sum of those image lattices. Start at the single empty word.

We prune a candidate list as follows. First take an independent sublist over \(\mathbb Q\), of size \(r\), spanning the same rational space. Keep these actual vectors, and then scan every candidate, keeping it only if it is not in the current integer span. This last membership is deterministic polynomial bit time using [integer Hermite or Smith normal form](https://doi.org/10.1137/0208040). Equivalently one computes the row Hermite normal form of the existing list and reduces the candidate against its pivot rows. One may keep recomputing from the original actual vectors; no inflated output is carried between stages.

Let \(L_0\) be the integer span of the initial \(r\) independent vectors and \(\widetilde L_0=(\mathbb Q L_0)\cap\mathbb Z^T\) its saturation. Its starting index satisfies
\[
 [\widetilde L_0:L_0]
   =\frac{\operatorname{covol}(L_0)}{\operatorname{covol}(\widetilde L_0)}
   \le m^{r/2}.
   \tag{3}
\]
All covolumes are in the common real span. The numerator is at most the product of the vector norms \(\sqrt m\), by Hadamard; the denominator is at least \(1\), since the squared volume of an independent set of integer basis vectors is a positive integer Gram determinant. Each extra kept vector gives a strictly larger full-rank lattice in the saturation. Its index drops by an integer factor of at least two. Therefore there are at most \(\lfloor(r/2)\log_2m\rfloor\) additions. Every layer is pruned to the bound (1); all prefixes are stored as actual words and never as long formal combinations. Bit complexity follows from the bound on each candidate list and polynomial integer linear algebra on zero-one entries.

Finally all products in (2) arise by a single homomorphism \(\mathbb Z^T\to B\) assigning to the basis vectors the corresponding terminal values. The kept actual final vectors generate the full reachable integer lattice, so vanishing on them is equivalent to vanishing there. In particular, to check (2) one only evaluates one original product per selected word. Exponents from lattice coefficients, which could be large, are never used for evaluation.

## 2. Why rational spans are not sufficient

For three binary coordinate machines on \(\mathbb F_2^3\), the values \(000,110,101,011\) already give a basis of the rational span of the concatenated state indicators. In coordinates consisting of a constant and the three bits, their determinant has absolute value \(2\). But evaluating the product of the three terminal sign tables \(f_i(z)=(-1)^z\) at these four words gives \(1\) every time. It gives \(-1\) on the odd-weight words. Thus the integer span rather than rational rank is essential for a universal test, even for real nonzero Fourier values at prime two.

There are related field-linear reachable-span algorithms, for example [Tzeng's equivalence algorithm for probabilistic automata](https://doi.org/10.1137/0221017). The ingredients used here are the integer module, the index-drop bound for a small sublist of **actual** representatives, and terminal evaluation in any abelian group. The integer observation does not imply efficient evaluation of arbitrary products in every representation of such a group: that issue is separate and handled explicitly below.

## 3. Exact convolution and independence

Let \(G\) be a finite abelian group given by binary invariant-factor coordinates, with each coordinate order dividing \(q\). A supplied forward law is the law of
\[
                      b+\sum_i A_i X_i,\qquad X_i\sim\nu_i
                              \text{ independently}.
   \tag{4}
\]
Here \(b\in G\), each local group \(H_i\) is given in the same way with complete rational probability table \(\nu_i\), and \(A_i:H_i\to G\) is a given homomorphism. Project a factor to the image of \(A_i\) first if desired; it suffices that the orders of the original \(H_i\)'s divide \(q\). Let \(A_i^\vee:\widehat G\to\widehat H_i\) be the adjoint map. Use the usual complex characters and unnormalized expectation transform \(\hat\nu_i(a)=\mathbb E\chi_a(X_i)\).

**Theorem 2.** If each local Fourier nonzero support is a subgroup of \(\widehat H_i\), exact equality of two laws (4) is decidable in deterministic time polynomial in the input bit length and \(q\). Thus it is bit-polynomial for fixed \(q\), and also when \(q\) is supplied in unary or otherwise bounded by a polynomial in the input length. The subgroup condition is itself checkable in that complexity and includes arbitrary nonvanishing complex transforms. The same algorithm tests independence across any supplied finite-abelian direct-sum coordinate blocks, by comparing the full law with the product of its marginals. The result is not an algorithm for evaluating a point mass from (4).

To prove this, compute each local Fourier table exactly, and let \(S_i\) be its nonzero support. This is a complete table on the local group, hence enumerating it is polynomial in the input table length and \(q\). If \(S_i\) is a subgroup, \(S_i=K_i^\perp\) for its annihilator \(K_i\le H_i\); generators of \(K_i\) can even be found by enumerating \(H_i\) and testing every member of \(S_i\). The global support of the product is exactly
\[
                        D=\Big(\sum_i A_iK_i\Big)^\perp.
   \tag{5}
\]
There is no cancellation in finding the support since the Fourier factors multiply, and the translation factor has no zeros. All subgroup sums and annihilators in (5) are computed by integer linear algebra in binary coordinates. For example, in invariant-factor coordinates the condition of annihilating a list of generators is a matrix congruence modulo \(q\), with coefficient of coordinate \(j\) multiplied by \(q/n_j\) for coordinate order \(n_j\). The integral kernel of the matrix with auxiliary columns \(q I\), projected to the original coordinates and then reduced modulo the coordinate orders, gives generators of the solution subgroup. Mutual inclusions of the generator lists test equality of the two supports. These operations use polynomial-time Smith or Hermite operations; zero-dimensional input and a trivial support cause no exception.

If the supports differ the laws differ, so assume the same \(D\). For \(a\in D\) all factors in the two lists are nonzero. Their full Fourier ratio is a product of group-valued terminal functions on the maps \(A_i^\vee|_D\), with inverses for the denominator list and one possible translation phase. The latter is also a local chart: depend on the homomorphism \(D\to\mathbb Z/q\) with value \(s\) defined by \(\chi_a(b-b')=\zeta_q^s\). Apply Theorem 1 to the maps and the generators of \(D\). Each local chart only takes values in the verified support on \(D\), so the terminal functions there are nonzero; the unused values can be set to \(1\). We obtain a short list of genuine characters sufficient to compare the full Fourier transforms. This is a deterministic test for the phase as well as for the magnitude.

At a selected \(a\), each Fourier product is evaluated exactly in the cyclic polynomial algebra \(\mathbb Q[X]/(X^q-1)\), setting each root phase to its appropriate monomial. Each factor in the actual product on either side has nonnegative rational coefficients summing to \(1\). Clearing denominators per table, their common denominator after multiplication has bit length at most the sum of the table denominator bit lengths. Coefficients in the normalized products stay in \([0,1]\). This also applies to a translation factor, a monomial. After computing the two products, subtract and reduce the difference modulo the cyclotomic polynomial \(\Phi_q\). That remainder is zero precisely when the products agree at \(\zeta_q\). With time polynomial in \(q\), \(\Phi_q\) follows recursively from the monic factorization \(X^q-1=\prod_{d\mid q}\Phi_d\), and its coefficient lengths are \(O(q)\) because its roots have modulus one. Monic polynomial division on these degrees and bit lengths is polynomial. No algebraic-number factorization, multiplicative relation basis or precision-based phase test enters.

For independence, a marginal of (4) has the same list of source tables, with the maps composed with the block projection. The product of the marginals is represented by taking independent copies of those lists in the separate blocks. This adds only the number of blocks as a factor in the input size. Both lists continue to meet the local spectral subgroup promise, regardless of any rank loss in their supplied maps. Comparing as above proves the independence assertion.

We do not claim (unconditional) bit-polynomial algebraic evaluation when the common cyclotomic degree is exponentially large. The *construction of the integer evaluation set* in Theorem 1 has no such restriction; in Theorem 2 the bound on \(q\) ensures pointwise arithmetic. Nor does the proof remove the nonzero-on-subgroup promise. Arbitrary zero masks need not give an efficiently representable common testing domain; [fixed-source-convolution-uniformity-dichotomy.md](fixed-source-convolution-uniformity-dichotomy.md) describes hardness of a different, arbitrary-mask setting.

## 4. Relation to the earlier phase bound

The earlier [nonvanishing character-law comparison](nonvanishing-forward-convolutions.md) obtains inverse-polynomial disagreement density without building a reachable lattice; that quantitative assertion remains useful and is not implied by the present small deterministic set. Its deterministic method is quasipolynomial in the full complex-phase case because characteristic-prime torsion was tested using a low-degree Hamming ball. The integer reachable-span theorem replaces that last step by a polynomial-size **map-dependent** set and simultaneously covers the other phases. At fixed composite exponent, it also allows general local multivariate tables with subgroup Fourier support, rather than only cyclic scalar tables as in [spectral-support-forward-identity.md](spectral-support-forward-identity.md).

The verifier uses a direct small-size integer row reduction to check the feature-span theorem on supplied tables and exact Fourier comparisons with real and genuinely complex phases. Its examples do not prove the complexity bound, which uses the stated polynomial bit algorithms for integer normal forms.
