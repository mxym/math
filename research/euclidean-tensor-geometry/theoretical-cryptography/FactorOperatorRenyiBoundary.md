# The strict half-order boundary for true Heisenberg entropy

For every fixed Rényi order above \(1/2\), a vanishing operator stabilizer Rényi entropy at **all true primitive checkpoints** still allows a standard BQP decision on a specified basis input. Below \(1/2\), [true-trajectory sparse propagation](FactorSparseHeisenbergTruncation.md) gives deterministic P under logarithmic entropy. The equality order is not addressed.

The construction uses a mean of independent spectator signs to scale source rotations. On the actual all-zero spectator input the scale is one. In the Pauli coefficient norms of the entire operator, its high powers are small by explicit moment and interpolation bounds. This is not just a small normalized Hilbert–Schmidt error, which by itself would not imply small Rényi entropy at orders between \(1/2\) and \(1\).

## 1. Statement

For a Hermitian unitary \(O=\sum_P a_P P\), let \(\|O\|_{\mathcal P,p}=(\sum_P|a_P|^p)^{1/p}\), with the Pauli words normalized as an orthonormal basis in normalized Hilbert–Schmidt norm. Then \(p_P=|a_P|^2\) is a probability distribution; its Rényi entropy is \(M_\alpha(O)\).

**Theorem.** Fix \(1<p<2\). Given any positive inverse-polynomial tolerance \(\eta\) (in the source size), arbitrary PromiseBQP reduces uniformly in polynomial time to pure all-zero circuits with two-local nearest-neighbor native gates, polynomial-bit entries in \(\mathbb Q(i,\sqrt2)\), and one standard final \(Z_{\rm out}\) bit, such that the actual backwards-evolved observable \(O_j\) at every listed primitive obeys
\[
                              \|O_j-Z_{\rm out}\|_{\mathcal P,p}\le\eta .
                                                                        \tag{1}
\]
There is no postselection, and the same known one-site Pauli serves at every step. Hence for \(\alpha=p/2\),
\[
        M_\alpha(O_j)\le \frac{p}{1-\alpha}\log_2(1+\eta).
\]
By Rényi monotonicity one can obtain the same small bound for every order at least that fixed \(\alpha\), including Shannon. In particular each fixed order \(\alpha>1/2\) has this arbitrarily small inverse-polynomial **true trajectory** lower result. We do not claim uniform polynomial overhead as \(p\) approaches 1, or a fixed finite gate alphabet.

## 2. Exact mean-scaled local gate words

Amplify the source to accept at most \(1/6\) or at least \(5/6\). As in the [near-single-Pauli construction](FactorHeisenbergPauliBoundary.md), write it with at most \(s\) rotations \(e^{-it_i H_i}\), where \(H_i\) is a target \(X\), target \(Y\), or \(n_c X\) with a second work control, all \(t_i\) are fixed rational multiples of \(\pi\) of modulus at most 4, and \(\|H_i\|_{\mathcal P,1}\le1\). The two single-site axes give Euler rotations and the controlled \(X\) rotation gives CNOT after a fixed control phase, itself expressed in those axes.

On \(M\) fresh spectator qubits put \(F_M=M^{-1}\sum_{j=1}^M Z_j\). Implement the scaled source rotation \(e^{-it_i' F_M\otimes H_i}\) as the product over \(j\) of \(e^{-i(t_i'/M)Z_j\otimes H_i}\). The factors commute **within each source rotation**, so this is exact without Trotterization. For a single-site \(H_i\) the factors are a small target rotation conjugated by \(CZ_{j,\mathrm{target}}\). For \(H_i=n_c X\) use \(n_c=(I-Z_c)/2\) and the two commuting Pauli rotations on \(Z_j X\) and \(Z_j Z_c X\) with opposite half angles; conjugate with the indicated one or two \(CZ\)'s. All actual primitives are one- or two-local.

Use rational unit-circle points to implement the elementary small angles exactly with rational complex entries. Specifically, for a single-axis step choose the half-angle parameter rational so its angle differs from \(t_i/M\) by at most \(1/(100sM)\). Use that **same** phase for all its spectator factors. For a controlled generator approximate \(t_i/(2M)\) to half that tolerance and use exact inverses for the other term. Therefore the actual grouped gates are exactly the stated formula for an effective \(t_i'\) with \(|t_i'-t_i|\le1/(100s)\) and \(|t_i'|\le5\). This is not an estimate of Pauli coefficient error by operator-norm rounding: the actual gates themselves have the factorized form used below. All gates are in the fixed field, with polynomial-bit parameters.

Every actual spectator begins in \(|0\rangle\) and stays in that label outside routing. On that joint component \(F_M\) acts as one. The source rotation product changes in operator norm by at most \(1/100\) from the amplified source, preserving the standard final gap. The number \(M\) chosen below is polynomial in the source and \(1/\eta\) at fixed \(p\); the lists can be written explicitly.

## 3. The power estimate in Pauli coefficient space

For a subset \(J\subseteq\{1,\ldots,M\}\), write \(F_J=M^{-1}\sum_{j\in J}Z_j\) (always with denominator \(M\), even for a partially completed word). Let
\[
              B=\prod_\nu F_{J_\nu}^{d_\nu},\qquad d=\sum_\nu d_\nu\ge1 .
\]
All Pauli coefficients of this spectator-only \(B\) are nonnegative, and their sum is at most one, by expanding the products (each \(Z_j^2=I\)). Normalized Hilbert–Schmidt norm is its \(L^2\) eigenvalue norm under independent uniform spectator signs. For any \(J\) and positive integer \(d\),
\[
 \mathbb E\left|M^{-1}\sum_{j\in J}\sigma_j\right|^{2d}
                              \le (2d/M)^d .
\]
To see this, in the multinomial expansion only index words with all multiplicities even survive. Each such word admits a pairing of its \(2d\) positions with equal labels across pairs; the number is at most \((2d-1)!!\,|J|^d\le(2d)^d M^d\). The normalization is \(M^{-2d}\). Hölder across the factors of \(B\), with exponents \(d/d_\nu\) for \(d_\nu>0\), gives \(\|B\|_{\mathcal P,2}\le(2d/M)^{d/2}\), without any independence of the sets \(J_\nu\). Interpolate with its coefficient \(\ell_1\) bound: for \(a=1-1/p>0\),
\[
                      \|B\|_{\mathcal P,p}\le (2d/M)^{ad}.              \tag{2}
\]

At a completed spectator-factor boundary in the **backward** word, each source block already encountered has a full \(F_M\) or a partial \(F_J\); the rest is absent. Their signed angles in the backward conjugations still satisfy \(A:=2\sum_i|t_i'|\le 10s\). Expand the ordered product of adjoint exponential series on \(Z_{\rm out}\). For each commutator, a spectator factor simply multiplies: \([F_J\otimes H,B'\otimes Q]=F_JB'\otimes[H,Q]\), since the spectator operators are all diagonal. Multiplication by any work Pauli is a signed or phased permutation of coefficient labels, so
\(\|[H,Q]\|_{\mathcal P,p}\le2\|H\|_{\mathcal P,1}\|Q\|_{\mathcal P,p}\le2\|Q\|_{\mathcal P,p}\).
Tensor factors multiply in coefficient \(\ell_p\) norm. The total degree-\(d\) terms have sum of norms bounded by
\[
              \frac{A^d}{d!}(2d/M)^{ad} ,
\]
using (2) and the multinomial identity, without commuting the work commutators. The degree-zero term is \(Z_{\rm out}\). Since \(d!\ge(d/e)^d\), \(2^a e<5\), and \(d^{-(1-a)d}\le1\), the full difference in coefficient \(\ell_p\) norm is bounded by the geometric sum with ratio \(5A/M^a\). Choose \(M\) with \(5(A+1)/M^a\le\eta/8\) and \(M\ge1000/\eta\), decreasing \(\eta\) to at most \(1/100\) if necessary. For fixed \(p\) a sufficiently large fixed integer power of \(s+1\) and \(1/\eta\) suffices, so there is no real-number parameter oracle needed. The boundary error is at most \(\eta/4\).

Inside an unfinished spectator factor, the inserted \(CZ\)'s are Clifford conjugations, which permute Pauli coefficients up to sign and **fix** the comparison \(Z_{\rm out}\). The at most two small rotations have total angle \(O(1/M)\) (at most \(10/M\) with the chosen source bounds). For each primitive rotation of angle \(b\) about a Pauli, conjugation increases the norm bound on \(O-Z_{\rm out}\) from \(d_0\) to at most \(e^{2|b|}(1+d_0)-1\), by the same commutator series. Thus intermediate primitive errors are also below \(\eta\) with the displayed \(M\), not just at grouped gate boundaries. Route swaps among the non-output sites, placing the output at an end as before. They too are Clifford and fix \(Z_{\rm out}\), so inserting the exact routes does not enlarge the bounds on actual backwards prefixes.

Finally \(\|O_j\|_{\mathcal P,p}\le1+\eta\) by (1). The entropy bound follows since \(\sum |a_P|^{2\alpha}=\|O_j\|_{\mathcal P,p}^{p}\). The global operator can still give a significantly different answer from \(Z_{\rm out}\) on the fixed spectator-vacuum input: the strong \(\ell_1\), not the \(\ell_p\) with \(p>1\), would rule that out.

## Prior work and scope

[The operator Rényi resource framework](https://journals.aps.org/prl/abstract/10.1103/p7xt-s9nz) and [Wang–Li's static truncation bounds and counterexamples](https://arxiv.org/abs/2611.07545) already distinguish the orders below and above \(1/2\) for particular approximation questions. This result is dynamic decision hardness on specified pure inputs, at **every real local backward checkpoint**, including the synthesis and routing primitives. It uses a different compilation than the root-twirl Hilbert–Schmidt-only lower bound: the elementary scale is the mean of individual commuting Pauli signs, and its higher Pauli norms are bounded throughout a power series. Together with the companion true-trajectory upper bound for each fixed order below \(1/2\), this distinguishes deterministic polynomial-time estimation under logarithmic entropy below the boundary from PromiseBQP-hard decision even at arbitrarily small entropy above it. No determination of the critical order, no near-relative-accuracy claims, and no separation of unrestricted P and BQP are made.

[Exact regression](verify_factor_operator_renyi_boundary.py) checks mixed spectator power moments, rational rotation identities and numerical budgets by exact rational arithmetic.
