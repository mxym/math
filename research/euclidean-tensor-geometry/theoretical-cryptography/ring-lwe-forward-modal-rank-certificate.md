# Factorization-free rank certificates for declared linear ring observations

The full-dimensional forward Ring-LWE mixture can require a large calculation. A supplied linear marginal can instead collapse exactly to a uniform grid shift plus its prescribed noise. Whether this collapse is possible for any public design is a deterministic polynomial-time question, even without a complete CRT factorization or a supplied primitive root. We also prove a finite-field attainability claim and a quantitative probability bound that sees Frobenius orbits rather than treating all split slots as independent at the base prime.

## 1. Model and theorem

Let \(n\) be dyadic, \(q\) an odd prime, \(R=\mathbb F_q[X]/(X^n+1)\), and \(\ell\ge1\). A declared linear observation is specified by \(B=(B_1|\cdots|B_\ell)\) with \(B_i\in\mathbb F_q^{r\times n}\); in a torus marginal these are reductions of supplied integer matrices. In the coefficient basis put
\[
             H(A)=\sum_{i=1}^{\ell}B_i M_{A_i}\in\mathbb F_q^{r\times n},
\]
where \(M_{A_i}\) is multiplication by \(A_i\in R\). The map is part of the given forward model, not chosen from a noisy output. Let \(r_*\) denote the rank of the symbolic matrix \(H(A)\) with all public coefficients algebraically independent.

**Theorem.**
1. The maximum rank attained by \(H(A)\) on actual public rows in \(R^\ell\) is \(r_*\). It can be computed deterministically in bit time polynomial in \(n,r,\ell,\log q\) from the given \(B_i\)'s, without factoring \(X^n+1\) or supplying a splitting field.
2. There is an explicit matroid criterion for \(r_*\). In a splitting field choose a primitive \(2n\)-th root \(\zeta\), index the \(n\) odd residues \(j\bmod 2n\), and let
   \[
    e_j=n^{-1}(1,\zeta^{-j},\ldots,\zeta^{-j(n-1)})^{\mathsf T},
             \qquad W_j=\operatorname{span}\{B_ie_j:1\le i\le\ell\}.
   \]
   Then
   \[
     r_*=\min_{T\subseteq\{j:j\ {\rm odd}\}}
                  \left(n-|T|+\dim\sum_{j\in T}W_j\right).        \tag{1}
   \]
   In particular full observation rank is characterized by these subspace dimensions, not merely by the rank of the full displayed \(B\).
3. For independent uniform public rows let \(f=\operatorname{ord}_{2n}(q)\), \(Q=q^f\). A witness for (1) selects \(r_*\) distinct slots. If it selects \(t_O>0\) slots in a Frobenius orbit \(O\) of size \(f\), let \(D_O\) be the largest gap between consecutive selected positions in the cyclic Frobenius order (with gap \(f\) for one position). Then
   \[
  \Pr(\operatorname{rank}H(A)=r_*)\ \ge\
       \prod_{O:t_O>0}(1-\delta_O),\qquad
  0\le\delta_O\le \min\left\{\frac{1-Q^{-1}}{q-1},
                             \frac q{q-1}q^{-D_O}\right\}.        \tag{2}
   \]
   Here each \(\delta_O\) can be taken to be the sum of the selected rotated Frobenius powers divided by \(Q\), as defined below. In particular the failure probability is at most both \(r_*/q\) (the usual symbolic bound) and
   \[
                      \frac q{q-1}r_*\,q^{-\lceil f/r_*\rceil}
                                                 \quad(r_*>0).   \tag{3}
   \]
   The rank-zero case is deterministic. A maximizing independent representative set is part of the matroid output, so its bound (2) also takes bit-polynomial time to compute, using only modular Frobenius orbits and integer powers up to q^f. At fixed odd prime and bounded \(r_*>0\), (3) is exponentially small in \(n\), since \(f=\Theta_q(n)\) in the dyadic tower.

If a supplied \(B\) has \(r_*=r\), the rank-success event means that the projected coefficient vector \(H(A)S\) is exactly uniform on \(\mathbb F_q^r\) for the **stipulated uniform** \(S\in R\). Thus for the standard equal-width wrapped spherical coefficient noise the claimed marginal is exactly a known \(q\)-grid-uniform translate of the projected Gaussian, at all heats. It has no remaining dependence on the public design on that event. Conversely, at finite Gaussian heat this exact equality cannot hold at rank less than r, as seen from the positivity of every noise Fourier multiplier. This is a structural certificate for a declared forward marginal, not a solver for an input label, a decision test on data, a certificate of full-dimensional uniformity, or a statement about a deployed system.

## 2. Diagonalization and independent representatives

For the \(n\) roots \(\zeta^j\), inverse interpolation gives the vectors \(e_j\): evaluation of their coefficient vectors at \(\zeta^k\) equals one at \(j=k\) and zero otherwise, by the geometric sum. In this basis multiplication by \(a\) is diagonal with entries \(a(\zeta^j)\). Therefore \(H(A)\), right multiplied by the matrix with columns \(e_j\), has columns
\[
                         \sum_{i=1}^{\ell} a_i(\zeta^j)\,B_ie_j. \tag{4}
\]
Over the splitting field, passing from each public row's coefficient variables to its evaluations at all \(n\) roots is an invertible linear variable substitution. In particular, the variables in (4) are independent **for symbolic rank**.

A \(k\)-minor selecting \(k\) slots is multilinear in the \(k\) independent slots. Each choice of one \(B_i e_j\) per slot gives its minor determinant as the coefficient of a distinct monomial. Hence the largest nonzero minor is exactly the maximum number of linearly independent representatives, taking at most one vector from a slot. This is linear/partition matroid intersection on the ground elements \((j,i)\), each represented by its column \(B_i e_j\) and grouped by \(j\). The [Edmonds matroid-intersection min–max theorem](https://www.sciencedirect.com/science/article/pii/S0167506008708173) gives (1): for a candidate ground subset \(S\) in its rank minimum, replace \(S\) by the union of all slot groups contained in \(S\). This cannot increase its linear rank and leaves the partition rank of the complement unchanged. Thus the minimum becomes the rank of the entire selected slot subsets plus the number of other slots. The usual augmenting matroid-intersection algorithm uses polynomially many independence queries.

## 3. Computing the rank without a full splitting factorization

It suffices to simulate the column linear-independence oracle over **some one fixed irreducible factor** of \(X^n+1\); it need not be chosen in advance. Start with \(g=X^n+1\), treat \(Z\) as the class of \(X\) in \(\mathbb F_q[Z]/g\), and form the columns from \(\zeta=Z\). Negative powers use that \(Z\) is a unit. The maintained polynomial \(g\) is always a nonzero positive-degree divisor of \(X^n+1\). It is squarefree because \(q\) is odd and \(n\) a power of two.

Simulate Gaussian elimination in the current quotient. A prospective pivot \(a\) reduced modulo \(g\) is zero if its residue is zero, a unit if \(\gcd(a,g)=1\), and otherwise either zero or nonzero depending on the chosen factor. In the last case replace \(g\) by \(g/\gcd(a,g)\), reduce all retained state, and use the now invertible \(a\). This replacement is legal because the discarded and retained factors are coprime. Every earlier division occurred by a unit in its then-current quotient and remains valid after reduction. Every earlier zero test remains zero, and every earlier nonzero test made a unit or was already a unit, so also remains valid. In particular a finished elimination returns the correct rank over **every irreducible factor still retained**. The same invariant holds across successive matroid queries; it is not valid to select unrelated factor branches afresh for each query.

At the end, choose any irreducible factor of the remaining \(g\) for interpretation, without computing it. The entire sequence of decisions is exactly the sequence of valid independence-query answers in its field. Every root of any such factor is primitive of order \(2n\). Replacing one primitive root by any other relabels all slots by multiplication by an odd residue, preserving the matroid-intersection optimum. Thus the final optimum is the intended \(r_*\), even though the oracle may have discarded most components to make progress. There are fewer than \(n\) strict specialization steps, polynomially many Gaussian-elimination operations and matroid queries, and the quotient arithmetic uses only \(\mathbb F_q\)-coefficient polynomials of degree at most \(n\). This is a bit-polynomial algorithm. The individual gcd specialization is an instance of [dynamic evaluation](https://membres-ljk.imag.fr/Dominique.Duval/Research/evdyn.html); the use of a single branch justified by the root-relabeling invariance is specific to the present rank problem.

## 4. Attainment and finite-field probability

The symbolic witness from (4) uses some fixed \(r_*\) slots and a fixed row set of size \(r_*\). Its determinant is a nonzero polynomial in the corresponding evaluations, with exactly one variable factor per selected slot in every monomial. Its coefficients are in \(\mathbb F_Q\), the splitting field, and A has the same rank in the coefficient and interpolation bases at every evaluation.

Under actual independent uniform public rows over \(\mathbb F_q\), evaluate each \(a_i\) at one representative of each Frobenius orbit. These residue field values \(u_{i,O}\in\mathbb F_Q\) are independent uniform by CRT. If the slot is the \(k\)-th Frobenius iterate of that representative, its evaluation equals \(u_{i,O}^{q^k}\). Substitute these powers into the witness polynomial. Different choice functions \(j\mapsto i\) yield different exponent vectors, since in every variable \(u_{i,O}\) the exponents have base-\(q\) digits zero or one, with the \(k\)-th digit saying whether that slot chose row \(i\). Thus there is no cancellation after restriction to the genuine CRT dependence. In orbit \(O\) the total degree in its \(\ell\) variables is exactly
\[
                             d_O=\sum_{\text{selected }k}q^k
                    \le (Q-1)/(q-1)<Q .
\]
A nonzero polynomial of degree \(d_O<Q\) in that block is nonzero with probability at least \(1-d_O/Q\) by the finite-field root bound. To apply this jointly in all blocks, choose a nonzero coefficient when the polynomial is viewed in the final block variables, apply induction to this coefficient as a polynomial in the other blocks (each having the stated degree budget), then use the single-block bound. Hence the determinant is nonzero with probability at least \(\prod_O(1-d_O/Q)\). In particular this is positive for every odd \(q\); the formal rank is not an unattainable extension-field rank.

We may rotate each orbit's representative independently, since it only applies a Frobenius permutation to its uniformly chosen value. Rotate so the gap \(D_O\) is the terminal gap, i.e. the selected exponents range from 0 to \(f-D_O\). This gives
\[
            d_O/Q\le (q/(q-1))q^{-D_O},\qquad
                           D_O\ge\lceil f/t_O\rceil .
\]
This establishes (2) and then (3) by the union bound and \(t_O\le r_*\). Separately, the degree of a symbolic nonzero coefficient-basis minor is \(r_*\) in the original \(\mathbb F_q\)-valued public coefficient variables, giving the \(r_*/q\) bound when useful. These two estimates need not have the same precision.

For a small illustration of a genuine obstruction, take \(n=2,q=5,\ell=2\) and let row one observe the value at one specified root of \(X^2+1\) of the first ring output, and row two its value at the same root of the second. These two observation rows are linearly independent as a map on the full output space. But their nonzero \(W_j\)'s are both at a single slot, so \(r_*=1\) rather than 2. This is a structural rank example, independent of all noise assumptions.

## 5. Forward consequence and comparisons

If the observation matrix is integral, it defines a homomorphism of coefficient tori. At rank \(r\), the uniform \(S\) pushes through \(H(A)\) to uniform digits, independently of the supplied noise. For scalar heat noise the projected Fourier coefficient at \(k\in\mathbb Z^r\) is exactly
\[
     \mathbf 1_{\{k\in q\mathbb Z^r\}}
                             \exp[-t\|B_{\mathbb Z}^{\mathsf T}k\|^2],
\]
where \(B_{\mathbb Z}\) is the integer observation matrix. Conversely if the rank is smaller, the annihilator of the mod-q image contains a nonzero residue. At such a frequency the actual Gaussian multiplier is positive, while the all-grid-uniform reference has coefficient zero. Hence this is an exact criterion for equality of the declared forward laws at every finite positive heat. It remains a statement about a declared marginal, not about using it on any transcript. At fixed odd prime, the order growth follows by the ordinary \(2\)-adic order formula also used in the [fixed-modulus dyadic theorem](ring-lwe-grid-forward-resolvability.md).

The independent-representative reduction is classical Rado/Edmonds, and ordinary root bounds and CRT are not new. The combination here is the factorization-free symbolic rank computation for **arbitrary supplied linear ring observations**, exact finite-field attainability in place of a purely generic assertion, and the selected-orbit-gap probability bound. This is distinct from the [fully split random coordinate-rank/width result](ring-lwe-fully-split-tree-width.md), which concerns simultaneously chosen coordinate subsets rather than an arbitrary predeclared observation and uses a different asymptotic. The scalar theta evaluation of a known marginal is not presented as a new method; see [Elkies–Kieffer](https://arxiv.org/abs/2505.22382). We do not infer any complexity result for full-dimensional Ring-LWE search or decision, or for choosing a statistic from data. No concrete scheme, parameters, or recovery code are studied.
