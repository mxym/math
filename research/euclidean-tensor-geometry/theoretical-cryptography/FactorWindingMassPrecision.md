# Precision boundary for the squared mass of mixed Clifford-winding characters

[Exact prefix masses on a grouped winding tree](FactorWindingGroupedPrefixMass.md) allow deterministic character retrieval when the grouped cut width is low. It is natural to ask whether the mass oracle is always easy, since every individual comparator is Clifford. It is not, even in a family with **ideal one-bit expectation exactly \(+1\)** and only nominally positive \(T\) marks.

**Theorem.** For the [mixed winding circuit and physical masks](FactorCliffordWinding.md), computing the root squared mass
\[
                     M_0=\sum_{d,\lambda}|a_{d,\lambda}|^2
\]
exactly is \(\#\mathsf P\)-hard under one-query polynomial-time reductions. On the same displayed family, a \(1/3\)-relative approximation to \(M_0>0\) is \(\mathsf{NP}\)-hard. On the other hand, an arbitrary additive \(\epsilon\) estimate on the displayed code-to-circuit construction is deterministically computable in \(\operatorname{poly}(L,1/\epsilon)\) bit time; its code data can be read from the supplied Pauli axes in the standard construction. These are different accuracy regimes for a squared mass, not hardness claims for the ideal decision bit.

## 1. Making an affine-code partition sum into a comparator mass

Let \(C\) be an explicit binary \(t\)-by-\(k\) matrix and \(b\in\mathbb F_2^t\). The construction will give
\[
                 M_0=\tfrac14\, \mathbb E_{x\in\mathbb F_2^k}
                                      2^{-\mathrm{wt}(Cx+b)}.        \tag{1}
\]
We first specify the Pauli axes in backward (Heisenberg) order.

Recall that a Clifford \(S^{r}\) about a nonidentity Hermitian Pauli \(P\) has action on unsigned binary Pauli labels
\[
                      q\longmapsto q+(r\bmod2)[p,q]p
\]
for the corresponding label \(p\) and binary symplectic pairing \([p,q]\). Even powers only change signs. Such a rotation is implemented by conjugating a one-qubit \(S\) by a known Clifford, and the corresponding marked source rotation by conjugating one positive \(T\). A sign flip of \(P\) is just another Clifford conjugation; the nominal marked \(T\) remains positive. For example any Pauli is first brought to a product of \(Z\)'s by signed single-qubit Cliffords and then to a single \(Z\) by a CNOT parity network. All these computations take polynomial size and contain no other \(T\) gates.

Use injection axes \(0,1,\ldots,k\), with axis \(0\) a slack bit, and private check axes \(c_1,\ldots,c_t\). Pull the terminal one-bit \(Z\) through a fixed Clifford to
\[
                         Q_0=X_0X_1\cdots X_k .
\]
In backward order, use these rotations:

* \(Z_i\) for \(i=0,\ldots,k\). Since \(Q_0\) anticommutes with all of them and they commute with one another, their independent fair comparator parities choose independent bits \(x_0,x_1,\ldots,x_k\). The label is now that of \(Q_0\prod_i Z_i^{x_i}\).
* \(P_j=X_{c_j} Z_0^{b_j}\prod_{i=1}^k X_i^{C_{ji}}\), for \(1\le j\le t\). These check Paulis commute pairwise: their only possible \(Z\) coordinate is \(0\), where none has \(X\). Thus check \(j\) is eligible to add its label exactly when \((Cx+b)_j=1\), with \(x=(x_1,\ldots,x_k)\). Conditioned on \(x\), the probability that **none** add is \(2^{-\mathrm{wt}(Cx+b)}\). If any do, their private \(X_{c_j}\)'s cannot be removed by the remaining step.
* \(P_*=Y_0X_1\cdots X_k\). In the no-check case its eligibility bit is \(1+\sum_{i=0}^k x_i\bmod2\). To finish with a diagonal Pauli one must add this label, since only it removes all the remaining \(X\) coordinates. Exactly one slack value \(x_0\) makes it eligible for each \(x\), and its independent comparator parity then has probability \(1/2\) of adding the label. This gives the factor \(1/4\).

A comparator expectation \(b_{\rm cmp}(w,r)\) on the all-zero basis input is \(0\) if the resulting Pauli has a nonzero \(X\) part and is \(+1\) or \(-1\) otherwise. The Clifford data-Hadamard faults do not change any Pauli labels and hence do not affect the square. The squared mass of the true winding coefficients is the same as that of the comparator coefficients, by their known unit-modulus phase multipliers. Parseval with the normalized finite mask measure therefore gives \(M_0=\mathbb E_{w,r}|b_{\rm cmp}(w,r)|^2\). This is exactly the probability just computed.

To ensure the promised ideal readout, realize each injection and each check by consecutive marked rotations about \(P,-P\), and the closing rotation by two consecutive marks about \(P_*,P_*\). The effective comparator parity at each of these logical positions is the XOR of two independent physical cyclic flag parities. The two signs of the axis make no difference to this XOR, so the above probability calculation is unchanged. At ideal flags the first pairs cancel up to global phase, and the closing pair is \(S\) about \(P_*\). With the convention \(T_P=e^{i\pi/8}\exp(-i\pi P/8)\), its backward action takes \(Q_0\) to \(iP_*Q_0=Z_0\). Hence the ideal answer is exactly \(+1\), and no intermediate measurement or postselection is involved.

## 2. Exact and relative precision

Repeat each row of \(C,b\) exactly \(J\) times (use fresh private axes for every check). Equation (1) becomes
\[
        M_J=2^{-(k+2)}\sum_{x\in\mathbb F_2^k} 2^{-J\mathrm{wt}(Cx+b)} .
                                                           \tag{2}
\]
If \(J>k\), the integer \(2^{k+2+Jt}M_J\) gives the complete affine-code weight histogram in base \(2^J\), with no carries. Its digit at \(t-w\) is the count of weight \(w\) parameter words. All involved exponents have polynomial magnitude.

For an exact counting reduction, take any bipartite graph with \(n\) vertices on each side and use its mod-two vertex-edge incidence constraints requiring every vertex to have odd selected degree. Inconsistent constraints give no perfect matchings and are detected by elimination. Otherwise write the solution set of edge indicator words as \(Cx+b\) with independent parameters. Any word of weight \(n\) has degree exactly one at each vertex: the sum of degrees is \(2n\) and every degree is odd and positive. These words are exactly the perfect matchings. The weight-\(n\) digit hence computes the \(\#\mathsf P\)-hard counting problem of [Valiant](https://doi.org/10.1016/0304-3975(79)90044-6).

For relative precision, deciding whether an affine coset contains a word of weight at most \(D\) is the binary syndrome-decoding decision of [Berlekamp, McEliece and van Tilborg](https://authors.library.caltech.edu/records/aw9vs-ann16) after elimination. Inconsistent instances can again be rejected directly. Choose \(J=k+3\). In the yes case \(M_J\ge 2^{-(k+2)-JD}\). In the no case \(M_J\le 2^{-2-J(D+1)}\), at most one eighth of the preceding bound. A relative estimate with error \(1/3\) distinguishes these intervals. This is a relative error for the normalized squared mass itself, which can be exponentially small.

## 3. The displayed family is additively easy

Use \(2^{-a}=3/4+(1/4)(-1)^a\) for \(a\in\{0,1\}\). Thus the integrand in (1) is a linear combination of binary parity characters of \(x\) with total absolute coefficient sum at most one: expand the product before collecting duplicate characters. Its expectation changes by at most \(\delta\) when the uniform distribution is replaced by any explicit \(\delta\)-biased set. One may enumerate such a set in polynomial time in \(k,1/\delta\) [Naor–Naor](https://doi.org/10.1137/0222053). For instance take a binary field of size \(q\ge \max\{2,k/\delta\}\), and for each \(u,v\) in the field use bits \(\operatorname{Tr}(uv^i)\) for \(0\le i<k\). For every nontrivial parity the bias is at most \((k-1)/q\) by the univariate root bound, since the average over \(u\) is zero unless the associated polynomial in \(v\) vanishes. A suitable field representation and the \(q^2\) values can be enumerated in polynomial bit time here. If \(k=0\) directly evaluate the single word. All evaluations of \(2^{-\mathrm{wt}}\) use exact dyadics of polynomial bit length. The argument also covers the repeated rows of (2).

## Scope and verification

The affine-code padding and weight extraction are the same algebraic mechanism as in [the precision addendum](FactorOutputFibreCosetPrecisionAddendum.md), where the enumerator is a particular positive **ideal bias**, not the squared Fourier mass. The [earlier fault-mass hardness](FactorFaultMassCounting.md) concerned the direct binary Hadamard-mask transform of actual cubic circuits. Here every fixed value of the **cyclic-flag comparator** is an ordinary Clifford expectation, and the hardness comes from the aggregate randomized sequence of symplectic transvections. The example rules out exact or relative mass evaluation as an automatic consequence of cheap point access; its own additive algorithm shows why the exact result cannot be promoted to constant-gap decision hardness. The ideal expectation was deliberately fixed at one. Neither the theorem nor the successful grouped-tree special case settles general \(P\) versus \(BQP\).

Run the companion verifier normally for exact Pauli-label transitions, integer digit extraction, relative thresholds and small-bias checks.
