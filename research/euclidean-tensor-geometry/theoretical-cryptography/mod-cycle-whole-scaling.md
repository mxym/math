# Whole-metric scaling: a diagonal-dominance rigidity theorem and a shear obstruction

The [cycle-visibility theorem](mod-cycle-visibility.md) separates two given lattice-Gaussian residue laws when only the diagonal precision is made large and the interactions are held fixed. In this supplement the usual Gaussian scaling instead multiplies the **entire** Gram matrix by \(t\). We prove the corresponding exact classification under weak row diagonal dominance, with explicit finite-precision separation for rational data. Without a shape hypothesis, there is a dimension-four obstruction with the same diagonal and the same magnitudes of every matrix entry at every precision.

These are exact comparisons of two already specified forward probability laws. They do not ask for a Gram matrix, sample coordinates, or any system parameter to be inferred.

## 1. The two conclusions

For \(q\ge2\), let \(P_{Q,t}\) be the law of \(x\bmod q\) for \(x\in\mathbb Z^n\) weighted by \(\exp(-t x^{\mathsf T}Qx)\), with \(Q\succ0\).

**Theorem.** Suppose both \(Q,Q'\) are symmetric positive definite and satisfy weak row diagonal dominance, meaning \(Q_{ii}\ge\sum_{j\ne i}|Q_{ij}|\) at every row, and likewise for \(Q'\). Then the following are equivalent:

* \(P_{Q,t}=P_{Q',t}\) at every \(t>0\), or at every \(t\) in any nonempty open interval;
* if \(q\ge3\), then \(Q=Q'\); if \(q=2\), then \(Q'=SQS\) for a diagonal matrix \(S\) of signs.

For rational data the same equivalence holds at **any one** real \(t\) above an explicit threshold of polynomial bit length. Given a positive integer \(D\) that clears denominators in both matrices and a real \(M\ge1\) bounding the absolute values of their entries, put
\[
          u=D^{n}(nM)^{n-1},\qquad
          t_\#=u+D\bigl(4n+u n^2 M\bigr).                           \tag{1}
\]
For every \(t\ge t_\#\) the single-law equality already has the classification above. This is a symbolic comparison with supplied matrices, not a probability-estimation guarantee.

**Obstruction.** For every integer \(q\ge2\) there exist positive-definite rational \(4\times4\) matrices \(Q,Q'\) with identical diagonals and identical entrywise magnitudes, such that \(P_{Q,t}=P_{Q',t}\) for every \(t>0\), yet \(Q,Q'\) are not vertex switches. Four is the least possible dimension for an example with these simultaneous properties. This example concerns genuine equality of the normalized residue distributions, not just equality of one mass or a finite part of a theta series.

## 2. Discrete coordinate shortening

Fix a vector \(x\in\mathbb Z^n\) whose coordinates modulo \(q\) lie in \(\{0,1,-1\}\). Let \(b_i=|x_i|\), let \(a_i\) be zero on zero-residue coordinates and one on the remaining coordinates, and let \(\sigma_i=\operatorname{sgn}(x_i)\) (choose \(+1\) at zero). The sign-capped vector is \(z_i=\sigma_i a_i\). Put \(d_i=b_i^2-a_i^2\ge0\) and \(w_{ij}=b_i b_j-a_i a_j\ge0\). If \(a_i\ne a_j\), a multiple of \(q\) and an absolute value congruent to \(\pm1\bmod q\) differ by at least one. Otherwise \(|b_i-b_j|\ge0\) already suffices. In all cases
\[
           (b_i-b_j)^2\ge(a_i-a_j)^2,\qquad
                           2w_{ij}\le d_i+d_j .                    \tag{2}
\]
Knowing this inequality at the integer points, rather than just a triangle inequality for real vectors, is the shortening mechanism.

Row diagonal dominance then gives
\[
\begin{split}
   x^{\mathsf T}Qx-z^{\mathsf T}Qz
       &=\sum_i Q_{ii}d_i+2\sum_{i<j}Q_{ij}\sigma_i\sigma_j w_{ij}\\
       &\ge\sum_i\left(Q_{ii}-\sum_{j\ne i}|Q_{ij}|\right)d_i
         \ \ge0.                                                    \tag{3}
\end{split}
\]
For \(q=2\) the capped vector belongs to the original residue class, so the minimum for any residue label is attained among sign assignments of its \(0/1\) support. We do not need strictness in (3) for parity; in fact it can fail. With \(Q=\left(\begin{smallmatrix}1&-1\\-1&2\end{smallmatrix}\right)\) and \(q=2\), \(x=(2,1)^{\mathsf T}\) and its cap \((0,1)^{\mathsf T}\) both have energy two.

For \(q\ge3\), if any coordinate is shortened then the difference in (3) is in fact strictly positive, even for weak row dominance. Suppose equality. In the support graph of \(Q\), any moved vertex has diagonal margin zero. For every edge equality is required in (2). If one endpoint is not moved, then \(b_i=a_i\). Equality forces the other endpoint to be unmoved too: when the original \(a\)'s are equal the two \(b\)'s must be equal; for \(a_i=0,a_j=1\) the only nonnegative choice is \(b_j=1\); and for \(a_i=1,a_j=0\) the other choice \(b_j=2\) is ruled out because \(b_j\) must be a multiple of \(q\ge3\). Thus every component containing a moved vertex is wholly moved. On such a component all margins are zero and \(w_{ij}>0\) on every edge. Equality in the first bound of (3) forces \(Q_{ij}\sigma_i\sigma_j=-|Q_{ij}|\) there. After the sign switch by \(\sigma\) that component would have every row sum zero, contradicting positive definiteness. This also excludes an isolated zero-margin vertex. The cap need not remain in the original labelled residue when \(q\ge3\); the strict comparison will be used across two related labels.

## 3. Which certified ground energies suffice

For any specified residue \(y\), set \(E_Q(y)=\min_{x\bmod q=y}x^{\mathsf T}Qx\). Positive definiteness ensures a minimum and finiteness below any energy cutoff. Since the zero class has leading mass one,
\[
                 -\lim_{t\to\infty}\frac1t
                    \log\frac{P_{Q,t}(y)}{P_{Q,t}(0)}
                      =E_Q(y).                                    \tag{4}
\]
For example, divide the numerator by its least exponential and use a fixed convergent Gaussian sum to dominate the other terms. Probability entries are real analytic in \(t>0\), by the corresponding locally uniform complex convergence. Equality on an open interval implies equality on the whole connected range.

The singleton labels give \(E_Q(e_i)=Q_{ii}\), since a nonminimal vector only caps to \(\pm e_i\), both of the same energy. If \(q\ge3\), look at the two labels \(e_i+e_j\) and \(e_i-e_j\). The minimum over them is
\[
                           Q_{ii}+Q_{jj}-2|Q_{ij}| .                 \tag{5}
\]
Indeed every cap is one of the four sign choices of \(e_i,e_j\); their energies are realized in the two classes, since changing the global sign preserves energy. By strictness in §2 no vector with an amplitude bigger than one can attain that global minimum. Thus when \(Q_{ij}\ne0\), exactly the class with the preferred relative sign attains (5), and which class wins determines the sign of \(Q_{ij}\). When \(Q_{ij}=0\) both tie. These known ground-energy tests imply that equality of all labelled energies forces \(Q=Q'\); they do not require a formula for the energy of the nonpreferred class by itself.

For \(q=2\), the single two-coordinate label \(e_i+e_j\) recovers the magnitude via (5). Compare common support and magnitude arrays and impose any relative signs along the edges. If they are not vertex switches, let \(S\) be the vertices of a shortest cycle with negative product of relative signs. It has no chord: a chord would split it into two shorter cycles and one would have negative product. By (3) the energy for the parity label \(1_S\) is the ground energy over the sign assignments on this induced cycle. Each edge alone prefers \(\sigma_i\sigma_j=-\operatorname{sgn}Q_{ij}\). All these preferences are jointly possible exactly when their product is \(+1\). Otherwise at least one preference must be violated, and it suffices to violate exactly one edge, necessarily chosen with minimum magnitude to minimize energy. This follows by assigning the desired edge products, with one flipped if needed, and solving them around the cycle starting from any first vertex sign. Thus the ground energy is either
\[
       \sum_{i\in S}Q_{ii}-2\sum_{\{i,j\}\text{ in the cycle}}|Q_{ij}|
       \quad\hbox{or this value plus }4\min_{\{i,j\}\text{ in the cycle}}|Q_{ij}|.
\]
The relative negative product makes opposite cases occur in \(Q,Q'\). Consequently equality of all energies rules out every relative negative cycle, and hence forces a vertex switch by the standard balance argument (or assign signs along spanning trees). Applying the switch directly to the lattice preserves every parity label, proving full sufficiency.

### The single-width bound

When the symbolic criteria fail, the preceding arguments prove that at least one of their specified labels has \(E_Q(y)\ne E_{Q'}(y)\). This also holds in the sign-only \(q\ge3\) case: the two minima in (5) are equal across the forms, but the minimizing label differs. We do not need to compute the actual nonpreferred energy. Every energy lies in \(D^{-1}\mathbb Z\), so a nonzero gap is at least \(D^{-1}\). The energies for the specified labels are at most \(n^2 M\), using a representative with entries \(0,\pm1\).

Each form has determinant at least \(D^{-n}\), since \(D Q\) is an integer positive-definite matrix. Its top eigenvalue is at most \(nM\), so every eigenvalue is at least \(1/u\) with \(u\) as in (1). The full Gaussian sum at \(u\) is consequently less than \(3^n\), using \(\sum_{k\in\mathbb Z}e^{-k^2}<3\). For \(t\ge u\) the observed ratio at any of the witness labels satisfies
\[
   3^{-n} e^{-t E_Q(y)}
     \ \le\ \frac{P_{Q,t}(y)}{P_{Q,t}(0)}
     \ \le\ 3^n e^{-(t-u)E_Q(y)}.                                   \tag{6}
\]
For the lower bound keep one minimizing vector and bound the zero denominator by the full sum at \(u\); for the upper bound use \(\Theta_0(t)\ge1\) and first take out \(e^{-(t-u)E_Q(y)}\) from the numerator. If \(E_1<E_2\), the lower bound for the first ratio strictly exceeds the upper bound for the second once \(t(E_2-E_1)>2n\log3+u E_2\). The threshold (1) implies this by the gap and energy bounds above. Taking \(D\) to be a product of the supplied denominators and \(M\) an integer entry bound gives the stated bit length. The equal cases are still exact by the switch or identical matrices. 

## 4. Arbitrary modulus counterexample and minimality

For each \(q\ge2\) take
\[
 Q=
 \begin{pmatrix}
 1 & -q/2 & 0 & 1\\
 -q/2&q^2/4+4&1&-q/2\\
 0&1&5&1\\
 1&-q/2&1&5
 \end{pmatrix},\qquad
 U=I+q E_{12},\qquad Q'=U^{\mathsf T}QU.                             \tag{7}
\]
Here \(E_{12}\) has its single one in row one, column two. The Schur complement in \(Q\) after its first coordinate is
\(\left(\begin{smallmatrix}4&1&0\\1&5&1\\0&1&4\end{smallmatrix}\right)\), strictly diagonally dominant and positive definite. The shear is unimodular and congruent to the identity modulo \(q\), so \(x\mapsto Ux\) preserves every labelled residue. This gives exact equality of the sums, and of the normalized laws, for all \(t\). The changed entries off diagonal are exactly \(Q_{12},Q_{24}\), whose signs flip; the diagonal of coordinate two stays unchanged because \(2q Q_{12}+q^2Q_{11}=0\). Hence all entry magnitudes match. The sign of the product on the triangle with vertices \(2,3,4\) changes, so this is not a vertex switch.

In dimension at most two every same-magnitude sign pattern is switch-equivalent. In dimension three, if the three edges are not all present, the support graph has no cycles, with the same conclusion. Otherwise, if the same-magnitude sign patterns are not switch-equivalent, the product of the three edges changes sign, so the determinants differ (the only term of the determinant that is not determined by the entry magnitudes and the diagonal is twice this product). Equality of the normalized residue laws at every width rules that out: the all-zero residue is
\[
                    P_{Q,t}(0)=\Theta_Q(q^2t)/\Theta_Q(t),
      \qquad
           \Theta_Q(t)=\sum_{x\in\mathbb Z^n}\exp(-t x^{\mathsf T}Qx).
\]
Equality forces \(F(t)=F(q^2t)\) for \(F=\Theta_Q/\Theta_{Q'}\); iterating toward infinity where both sums tend to one gives \(F(t)=1\). Poisson summation then forces equal determinants from the small-\(t\) leading asymptotic \(\Theta_Q(t)\sim(\pi/t)^{n/2}/\sqrt{\det Q}\). Thus four is minimal for a same-entry-magnitude collision not explained by vertex switches, regardless of whether an integral congruence is assumed in the smaller dimensions.

## 5. Literature boundary

The usual signed-cycle ground-state argument and vertex switching are classical (see [Harary](https://doi.org/10.1307/mmj/1028989917)). In the specific theta context [Lin, *Gram observations and theta-series reconstruction of Euclidean lattices*, Theorem 1.3 and §4](https://hexagonmath.org/2611.00078v1) gives the first unlabelled cutoff discrepancy for a single, equally weighted signed cycle. Its full-support ground-state mechanism is closely related to the cycle step here. The present statements instead give a signed cap inequality for an arbitrary weakly diagonally dominant supplied graph, two labelled comparisons when \(q\ge3\), a single high-width threshold for comparing labelled laws, and an exact same-magnitude modular shear collision without dominance. They do not strengthen Lin's unlabelled observation theorem or use that theorem as an input. The repository's [marked-shell comparison](correlated-gaussian-marked-shell-identity.md) uses a general modular truncation for exact specified rational quadratic forms; the argument here avoids theta evaluation by imposing a shape condition and using only selected residue ground energies. No claim is made about unknown inputs, general unlabeled lattices, or practical schemes.

## Exact replay

Run `node verify-mod-cycle-whole-scaling.js`. The integer-only checks cover 839754 capped lattice vectors and 354 labelled minima in 36 finite boxes, with 324 genuine parity cap ties, 18288 signed cycle configurations, and 21875 exact energy-and-residue checks over 35 moduli for the same-magnitude shear. These finite checks are complementary to the full cap and theta proofs.
