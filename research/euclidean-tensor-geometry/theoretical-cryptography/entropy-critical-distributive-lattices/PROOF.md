# Critical entropy flats are exactly weighted finite distributive lattices

For a finite alphabet in a characteristic-zero vector space, the subspaces maximizing conditional entropy per unseen dimension form a distributive lattice. This is stronger than closure under intersection and sum. Conversely, every finite distributive lattice occurs, with arbitrary prescribed positive integral dimension increments. The construction uses an explicit uniform integer alphabet and has no extra maximizing subspaces, even oblique ones.

## 1. Statement

Let \(K\) be a field of characteristic zero, \(S\subset K^D\) a finite set, and \(X\) an \(S\)-valued variable giving positive probability to every letter. Let \(\mathcal L\) be the finite set of spans of subsets of \(S-S\). For \(L\in\mathcal L\) use \(\pi_LX\) for the affine coset label of \(X\) modulo \(L\), and \(h(L)=H(X\mid\pi_LX)\), with natural logarithms. Fix a nonzero \(U\in\mathcal L\), and set
\[
   \lambda=\max_{\substack{0\ne L\subseteq U\\L\in\mathcal L}}
                  h(L)/\dim L,\qquad
   \mathcal C=\{L\subseteq U:L\in\mathcal L,\ h(L)=\lambda\dim L\}.
\]
The set \(\mathcal C\) includes \(0\). It has an actual top \(J_*\), not necessarily \(U\).

**Theorem.**
1. The family \(\mathcal C\), with vector-space sums and intersections, is a finite distributive lattice. Let \(P\) be its poset of nonzero join-irreducibles. There are subspaces \(E_i\), \(i\in P\), of positive dimensions \(w_i\) such that all \(L\in\mathcal C\) are exactly
   \[
                   L_I=\bigoplus_{i\in I}E_i
       \qquad\text{for the order ideals }I\subseteq P.                 \tag{1}
   \]
   In particular the dimension of \(L_I\) is \(\sum_{i\in I}w_i\). In these coordinates the letter law, conditional on its \(J_*\)-class, factors over the transitive directed acyclic graph of this poset, with conditional entropy \(\lambda w_i\) for block \(i\) given its strict upper set and the \(J_*\)-class.
2. Conversely, for any nonempty finite poset \(P\) and any positive integers \(w_i\), there is a uniform integer alphabet in \(D=\sum_iw_i\) dimensions for which \(\lambda=\log2\) (with \(U=\mathbb R^D\)), and whose critical spaces are exactly the coordinate-block spaces (1) for that order-ideal family. The alphabet has exactly \(2^D\) letters and each coordinate has \(O(D^2)\) bits. With all \(w_i=1\), it can be taken in the integer cube \([0,D]^D\).

Thus (1) describes precisely the possible pairs of a critical lattice and its dimension function. An arbitrary strictly increasing, nonnegative integral valuation on a finite distributive lattice, zero at the bottom, has these weights on its join-irreducibles. The one-point lattice can be included in the degenerate zero-dimensional case; the maximum defining \(\lambda\) above is stated only for \(U\ne0\).

## 2. Shannon saturation excludes a diamond

The generated-span family has meet \(V\wedge W=\operatorname{span}((S-S)\cap V\cap W)\) and join \(V+W\). The actual intersection \(F=V\cap W\), whether or not generated, gives the same coset partition on \(S\) as this meet \(M=V\wedge W\): equality of two coset labels is tested on one difference of letters. The pair \((\pi_V,\pi_W)\) gives this intersection label. The sum label \(C=\pi_{V+W}\) is a function of each single label, hence the chain rule gives
\[
     h(V)+h(W)-h(V+W)-h(M)
               =-I(\pi_VX;\pi_WX\mid C)\le0.                          \tag{2}
\]
The constant \(\lambda\) is positive, because the nonzero \(U\) contains a nonzero difference of two letters of positive probability. If \(V,W\in\mathcal C\), then
\[
 \lambda(\dim V+\dim W)
 \le h(V+W)+h(M)
 \le\lambda(\dim(V+W)+\dim M)
 \le\lambda(\dim V+\dim W).
\]
All terms are equal. In particular \(M=F\) as a vector space by \(\lambda>0\) and the usual dimension identity, \(J=V+W\) and \(F\) are both critical, and their square saturates (2). This proves closure under actual sums and intersections, and conditional independence of the two quotient labels given their sum label.

A sublattice of the vector-space lattice is modular. To prove distributivity it suffices, by the standard forbidden-sublattice characterization of modular lattices, to rule out a five-element diamond \(M_3\). Suppose it has three intermediate spaces \(V_1,V_2,V_3\), with the same actual pairwise meet \(F\) and pairwise sum \(J\). Modulo \(F\), any two intermediates are complementary. Write \(J/F=A_{\rm sp}\oplus B_{\rm sp}\) using \(V_1/F,V_2/F\). The third subspace \(V_3/F\) is the graph of an isomorphism \(T:A_{\rm sp}\to B_{\rm sp}\), since its projections onto both summands are bijective. Choose a translation in each \(J\)-class \(C\), then write \(A,B\) for the two coordinates of \(X\) modulo \(F\). The three quotient labels are equivalent to \((C,B),(C,A),(C,B-TA)\). Saturation of each critical square gives in particular
\[
                        A\perp B\mid C,\qquad A\perp(B-TA)\mid C .
\]
For \(K=\mathbb R\) or \(\mathbb C\), take the conditional covariance of \(A\) with \(B-TA\) in each \(C\), using conjugate transpose in the complex case. It is zero by the second independence and equals \(-\operatorname{Cov}(A\mid C)T^*\) by the first. The invertibility of \(T^*\) implies that \(A\) is constant within every \(J\)-class. All generating differences inside \(J\) would then have zero \(A\)-component, contradicting the generation of \(J\). This excludes the diamond.

For general characteristic zero, the field generated by the finitely many letter coordinates over \(\mathbb Q\) embeds in \(\mathbb C\): choose images of a finite transcendence basis algebraically independent over \(\mathbb Q\), then embed the finite algebraic extension. All generated subspaces, ranks, letter coset partitions and graph equations for a putative diamond are preserved on this field by linear algebra and its nonzero minors. The same Hermitian covariance argument therefore applies after embedding. Positive characteristic is a genuine boundary. For the uniform alphabet \(\mathbb F_2^2\) every subspace of dimension \(r\) has all its coset sizes equal to \(2^r\), so the three lines are simultaneously critical and form \(M_3\) with \(0\) and the plane.

## 3. Weighted normal form and conditional law

By the finite distributive representation theorem the map \(L\mapsto\{i\in P:i\subseteq L\}\) identifies \(\mathcal C\) with the order ideals of \(P\). For each join-irreducible \(i\), let \(i^-\) be its unique lower cover and choose any vector-space complement \(E_i\) to \(i^-\) in \(i\). To prove the direct sum in (1), remove a maximal element \(i\) of an ideal \(I\), and let \(L'\) denote the space corresponding to \(I\setminus\{i\}\). Under the representation, \(L'\cap i=i^-\) and \(L'+i=L_I\). Thus \(L_I=L'\oplus E_i\), which proves (1) by induction. The same induction shows that an integral valuation adds its increments \(v(i)-v(i^-)\), strictly positive under strict monotonicity. The simultaneous-coordinate-basis property of finite distributive subspace lattices is classical; the block argument specifies the dimensions here.

Let \(C_*=\pi_{J_*}X\). Translate within each \(J_*\)-class and write \(Y_i\) for the coordinates in \(E_i\). The quotient by an ideal \(I\) reveals \(C_*\) and precisely the blocks in the complementary upper set \(P\setminus I\). By (2), for any two upper sets their exclusive blocks are conditionally independent given \(C_*\) and the intersection blocks. Choose a total order with all strict upper elements before each \(i\). The preceding set \(D_i\) is upper, and the principal upper set of \(i\) is \(\{i\}\cup U_i\), where \(U_i=\{j:j>i\}\). Their intersection is \(U_i\). The square independence gives
\[
        Y_i\perp Y_{D_i\setminus U_i}\mid (C_*,Y_{U_i}).
\]
The ordinary probability chain rule now gives the transitive-DAG factorization
\[
              p(y\mid c)=\prod_i p(y_i\mid c,y_{U_i})
\]
on the actual support, and arbitrary unused conditional values are irrelevant. Moreover the quotient entropy drop between the successive upper prefixes \(D_i\) and \(D_i\cup\{i\}\) is \(\lambda w_i\), by criticality and (1). This drop is \(H(Y_i\mid C_*,Y_{D_i})\), which by the square independence equals \(H(Y_i\mid C_*,Y_{U_i})\). The general lattice conditional-independence factorization when a distributive lattice is given is known; here the lattice and its rank-weighted entropy rate are forced by the optimization.

## 4. Exact weighted realization

For each block \(i\) of dimension \(w_i\), first take a uniform alphabet \(T_i\subset\mathbb Z^{w_i}\) of \(N_i=2^{w_i}\) different letters. Use \(T_i=\{0,1\}\) when \(w_i=1\). When \(w=w_i\ge2\), put \(N=2^w\), and for \(0\le j<N\) take
\[
       t_j=2N^2j+j^2,\qquad u_j=(t_j,t_j^2,\ldots,t_j^w).
\]
Index the block letters by \(j\), with index zero assigned to the zero vector. All \(w+1\) distinct letters are affinely independent by a Vandermonde determinant, and the affine span is full. Distinct unordered pairs of indices have distinct sums \(t_j+t_k\): the small two-square part is less than \(2N^2\), so equality of sums gives equality of \(j+k\) and \(j^2+k^2\), forcing the same unordered pair. Consequently no two distinct unordered pairs of letters differ by parallel nonzero vectors, since the ratio of the second difference coordinate to the first is \(t_j+t_k\).

If \(B\) is any subspace of the block and \(r=\dim B\), the uniform letter \(\eta_i\) in \(T_i\) satisfies
\[
   H(\eta_i\mid\pi_B\eta_i)
      \le r\log2,\qquad
   H(\eta_i\mid\pi_B\eta_i)<r\log2\ \text{if }0<r<w_i.               \tag{3}
\]
Indeed for \(r\ge2\) proper every affine \(r\)-plane contains at most \(r+1<2^r\) letters by affine independence. For \(r=1<w_i\), there is at most one two-letter coset of any specified direction by the secant property, and all other cosets are singletons. There are \(N_i\ge4\) letters, giving strictness here as well. At \(r=0\) and at full dimension the displayed bound is exact. This proof applies to arbitrary \(B\), not merely to a generated difference span.

Order the blocks so all greater elements of \(P\) occur before each block. Choose their underlying letters \(\eta_i\) independently and uniformly, and let \(d_i(\eta_i)\in\{0,\ldots,N_i-1\}\) be its index. Define
\[
           X_i=\left(1+\sum_{j>_P i}d_j(\eta_j)\right)\eta_i .       \tag{4}
\]
The sum runs over the strict upper set in the poset. Each scale is a positive integer known from the earlier underlying letters. The code is injective by successively dividing by known scales, and the prefix \(X_{<i}\) uniquely determines \(\eta_{<i}\). Thus the resulting law is uniform on an alphabet of \(\prod_i N_i=2^D\) letters. The all-zero word and the words with only one nonzero underlying block show that every coordinate block is generated by letter differences. In particular \(U=\mathbb R^D\). For any order ideal \(I\), its complement is upper, and the quotient by the block span \(L_I\) determines exactly the underlying letters of that complement by the same triangular inversion. Therefore \(h(L_I)=\sum_{i\in I}\log N_i=(\dim L_I)\log2\). For general weights the points \(t_j^w\) have \(O(w^2)\) bits and the scale in (4) has \(O(D+\log D)\) bits. When all weights are one, each nonzero coordinate value is at most \(1+|P|-1=D\).

We show first that no subspace beats this entropy density. For any \(L\), define its prefix ranks by projecting \(L\) to the first \(i\) blocks. Let \(r_i\) be the increase in rank from prefix \(i-1\) to prefix \(i\), so \(\sum_i r_i=\dim L\). Write \(B_i\) for the projection to block \(i\) of the vectors of \(L\) vanishing on all preceding blocks. Then \(\dim B_i=r_i\), by the exact sequence for the two prefix projections. Given a fixed coset label \(Q=\pi_L X\) and an earlier prefix \(X_{<i}\), all allowed \(X_i\)'s lie in a single affine translate of \(B_i\), since any two extensions differ by such a vector of \(L\). As the scale is fixed on this prefix, the label \(\pi_{B_i}\eta_i\) is determined by \(Q,X_{<i}\). Independence of \(\eta_i\) from the preceding prefix and conditioning reducing entropy give
\[
 \begin{split}
 H(X_i\mid Q,X_{<i})
   &=H(\eta_i\mid Q,X_{<i})\\
   &\le H(\eta_i\mid\pi_{B_i}\eta_i,X_{<i})
     = H(\eta_i\mid\pi_{B_i}\eta_i)
     \le r_i\log2 .
 \end{split}
\]
Summing the chain rule gives \(h(L)\le(\dim L)\log2\), with strict inequality if any block rank is strictly between zero and \(w_i\). Therefore \(\lambda=\log2\). A critical \(L\) has only full or zero block rank increments. Call the full-increment blocks its pivot set \(I\). Equality of entropy at each pivot, which has the maximum possible \(\log N_i\), says that the conditional law of \(\eta_i\) given any supported \(Q,X_{<i}\) is uniform on its entire block alphabet. At zero-rank blocks the value is forced by \(Q\) and the prefix. Hence in any nonempty fixed \(L\)-coset all combinations of the underlying letters on the pivot set occur: recursively choose any pivot letter after the earlier supported prefix, and use the unique forced letter at the other blocks.

It remains to prove that \(I\) must be an ideal and that \(L\) is the actual block span, not a tilted space with the same prefix ranks. At a nonpivot block \(i\), its coordinate projection on \(L\) is a linear function \(\ell_i\) of the preceding coordinate projection on \(L\), because the prefix kernel has zero \(i\)-coordinate. Extend \(\ell_i\) linearly to the whole prefix space. The vector
\[
                     X_i-\ell_i(X_{<i})
\]
is a function of \(\pi_LX\). The suffix space \(W_i\) of blocks \(i,i+1,\ldots\) in the chosen total order is the block span of an ideal, so is critical. Its quotient is the preceding prefix. The square of \(L,W_i\) therefore gives conditional independence of the displayed vector and that prefix given \(\pi_{L+W_i}X\). The latter label is itself a function of the prefix. Thus all supported prefixes in a single \((L+W_i)\)-class give the **same** conditional distribution of \(X_i-\ell_i(X_{<i})\). By (4), its support at a given prefix is a translate by \(-\ell_i(X_{<i})\) of the full block alphabet \(T_i\) dilated by the positive scale for that prefix. Two such translated dilates can be equal only if their scales agree, by the nonzero diameter of \(T_i\), and then their translations agree, since a nonempty finite real set is not invariant under a nonzero translation.

Fix one nonempty \(L\)-coset and examine its blocks in order. Inductively suppose all earlier nonpivot \(X_j\)'s and underlying letters \(\eta_j\) are constant on it. At a nonpivot \(i\), the preceding prefixes in this coset lie in one \((L+W_i)\)-class, so the preceding argument forces a constant scale of \(T_i\). If \(i\) had a strict upper element \(j\) in the pivot set, one could vary the \(j\)-th underlying letter alone among the pivot letters, keeping every other pivot letter fixed, since all combinations occur. The earlier nonpivot underlying letters are constant by the induction, so the \(j\)-th single index change in (4) would change the scale. This is impossible. Thus no nonpivot has a pivot above it. The same equality of conditional supports forces \(\ell_i(X_{<i})\) constant on the fixed \(L\)-coset. Because \(X_i-\ell_i(X_{<i})\) is a function of its fixed \(L\)-label, \(X_i\) itself is constant, and its now fixed scale then also fixes \(\eta_i\). This completes the induction.

It follows that \(I\) is a lower ideal and every difference of alphabet letters in \(L\) vanishes outside the block span \(L_I\). For a generated \(L\) these differences span \(L\), so \(L\subseteq L_I\), and their dimensions agree by the prefix ranks. Thus \(L=L_I\). This proves exact realization including exclusion of all oblique generated flats. The theorem concerns finite alphabets and their entropy geometry; the construction is not a claim of a polynomial-sized explicit alphabet in the total dimension, nor a search algorithm for critical flats in a general input alphabet.
