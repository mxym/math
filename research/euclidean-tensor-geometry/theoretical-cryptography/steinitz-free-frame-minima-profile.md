# The ideal-class profile of short free frames

A projective module can have short independent vectors before its first short vector belonging to a free basis. We determine the exact filtration obstruction to this phenomenon. For a fixed number field, a single free frame realizes all feasible thresholds simultaneously up to a uniform factor growing only like the square root of its position. Each nonprincipal prefix can cost at most one step in the independent minima, and precisely which steps are lost is determined by the Steinitz class of a saturated span. Every allowable pattern of losses occurs in a fixed-covolume family when the class group is nontrivial.

This is a geometric statement about modules and their given metrics. It is not an algorithm for finding successive minima, a claim about arbitrary-lattice computation, or a conclusion about a deployed system.

## 1. The intrinsic thresholds

Let \(K\) be a fixed number field, \(R=\mathcal O_K\), and \(M\) a finitely generated torsion-free \(R\)-lattice of rank \(r\) in a \(K\)-vector space. Its real extension has the direct sum of positive definite forms at its archimedean places, real inner products at real places and the real parts of Hermitian forms at complex ones. We may use arbitrary such forms, with the usual positive place weights folded into the norms. Multiplication by a scalar at a place multiplies the local norm by its absolute value. In particular every usual canonical metric is allowed.

For \(t\ge0\) let \(V_t=\operatorname{span}_K\{x\in M:\|x\|\le t\}\) and \(P_t=M\cap V_t\). Define its free capacity by
\[
 c(t)=
 \begin{cases}
  0,&P_t=0,\\
  \operatorname{rank}_R P_t-1_{\{\operatorname{St}(P_t)\ne1\}},&P_t\ne0 ,
 \end{cases}
 \tag{1}
\]
where \(\operatorname{St}(P_t)\) is the ideal class of its top exterior power. As \(t\) grows, a change in the saturated span increases the rank, so \(c(t)\) is nondecreasing. For positive rank its final value \(s=r-1_{\{\operatorname{St}(M)\ne1\}}\) is the largest rank of a free direct summand. For \(1\le i\le s\) set
\[
             \beta_i=\min\{t:c(t)\ge i\}.
             \tag{2}
\]
The minima exist since the lattice is discrete and its norm ranges can be tested at the attained independent minima.

A *free frame* here is an ordered basis of a free direct summand of \(M\). Let \(\kappa_R\) be the covering radius of the additive lattice \(R\) in \(K_{\mathbb R}\) for the maximum absolute embedding coordinate, finite by compactness.

**Theorem.** For every free frame of rank \(s\), whose lengths in increasing order are \(b_1,\ldots,b_s\), one has \(b_i\ge\beta_i\). Conversely, a single rank-\(s\) free frame has sorted lengths satisfying
\[
             \boxed{\ \beta_i\ \le\ b_i\
                 \le C_K\sqrt{1+(i-1)\kappa_R^2}\ \beta_i\quad(1\le i\le s).\ }
             \tag{3}
\]
The constant \(C_K\) is independent of the rank, lattice, and chosen metrics; below we describe finite field constants from which it can be formed. When \(M\) is free, this is a full ordinary \(R\)-basis. For rank-zero or \(s=0\) cases the frame is empty.

Write \(\ell_i\) for the ordinary \(K\)-independent-vector minima. In particular
\[
        \ell_i\le\beta_i\le\ell_{\min(i+1,r)}.
        \tag{4}
\]
At a strictly isolated minimum \(\ell_i<\ell_{i+1}\), the second value \(\ell_{i+1}\) is necessary in (2) exactly when the saturated rank-\(i\) span at \(\ell_i\) is nonfree. This formulates the obstruction canonically even when several \(\ell_i\)'s coincide, by using the whole rank jump in (1).

## 2. Algebra of a saturated flag

Over a Dedekind maximal order, a torsion-free finitely generated module of positive rank \(k\) is isomorphic to \(R^{k-1}\oplus I\), with \([I]\) its Steinitz class. A saturated quotient is torsion-free and hence projective, so every such inclusion splits. In particular \(P_t\) is a direct summand of \(M\). If \(i\) vectors from a free frame belong to \(P_t\), the projection of \(M\) onto their free span restricts to a splitting **inside** \(P_t\). Thus (1) is the largest possible value of \(i\) without a metric restriction inside this span: a rank-\(k\) direct summand of a rank-\(k\) module would have zero torsion-free complement and force the whole module to be free. This proves the lower bound in (3). The rank term in (1) also gives (4).

Choose independent \(v_j\in M\) with \(\|v_j\|\le\ell_j\) in order, by taking a vector of norm at most \(\ell_j\) outside the span already chosen. Set \(V_j=\operatorname{span}_K(v_1,\ldots,v_j)\), \(P_j=M\cap V_j\), with \(P_0=0\). For each genuine norm level \(t\) in the list, the end of its tied rank interval is \(j=\operatorname{rank}P_t\) and \(P_j=P_t\): the \(j\) independent chosen vectors exhaust the span of all vectors of norm at most \(t\). Thus it suffices to realize the free capacities along the particular full saturated flag \(P_j\), including these endpoints.

Fix one fractional ideal \(I_C\) in every ideal class \(C\), with \(I_1=R\). All are now field constants. In the following induction \(P_j\) is a direct sum of a free frame, which is never removed, and possibly one nonprincipal ideal line \(J y\), called the remaining line, whose ideal is this fixed representative of \(\operatorname{St}(P_j)\). If that class is principal, no line is left: it is immediately added to the free frame. The next rank-one quotient \(P_{j+1}/P_j\) can be lifted as \(I z\) with \(I\) its fixed representative. With no remaining line there is nothing to combine. If \(J\) remains and \(I=R\), simply add \(z\) to the free frame, leaving \(J y\) as the line. If both \(J,I\) are nonprincipal, use a fixed isomorphism
\[
                   R\oplus I_{[J][I]} \ \longrightarrow\ J\oplus I .
                   \tag{5}
\]
For the finitely many ordered pairs choose one such isomorphism once and for all; existence is the rank-two instance of the Steinitz theorem. Its \(K\)-linear extension has columns
\[
                       (a,b),\quad (a',b')
                   \tag{6}
\]
with nonzero determinant. Both \(a\) and \(b\) are nonzero. Indeed if the first column lived in just one of the nonprincipal ideals, the projection onto its free \(R\)-coordinate would restrict to a splitting of a rank-one free submodule in that ideal, forcing the ideal to be principal. The new free vector is \(a y+b z\), and the new line is generated in pseudobasis notation by \(a'y+b'z\) with ideal \(I_{[J][I]}\); promote it if principal. Thus the number of free vectors at every prefix is exactly its algebraic capacity. More specifically the \(i\)th new free vector is created at stage \(j_i\) where that capacity first reaches \(i\); \(\ell_{j_i}=\beta_i\) by the span identity at each distinct norm level. This also proves simultaneity in the absence of a metric. The quantitative part is to prevent the length of the remaining line from accumulating as the procedure continues.

## 3. Keeping the remaining line short independently of the rank

All orthogonal complements and projections below are in the real extensions, **place by place**. This makes them compatible with scalar multiplication in \(K_{\mathbb R}\). Let \(A_K\) be the product of
* the exponential of the covering radius of the logarithmic unit lattice in its weighted zero-sum hyperplane in the maximum coordinate norm; and
* \(\max(1,\max_C N(I_C)^{-1/[K:\mathbb Q]})\).

For the quotient \(P_j/P_{j-1}\) choose any \(K\)-vector \(z\) lifting the fixed coefficient ideal \(I\), so that \(P_j=P_{j-1}\oplus I z\). The vector \(v_j\) projects onto \(c z^\perp\) for \(0\ne c\in I\), where \(z^\perp\) is the orthogonal projection of \(z\) off \(V_{j-1}\). Multiplying \(z\) by a suitable unit changes no ideal line and ensures
\[
                            \|z^\perp\|\le A_K\ell_j .
                            \tag{7}
\]
Indeed choose a unit whose logarithms are within the covering radius of the log embedding vector of \(c\) after subtracting its mean \(\log|N(c)|/[K:\mathbb Q]\). Its absolute value at each place is at most the corresponding \(|\sigma(c)|\) times the field exponential factor divided by \(|N(c)|^{1/[K:\mathbb Q]}\); the latter norm is at least \(N(I)\) because \((c)\subset I\). Thus the projected norm is bounded as claimed. This proof uses only the fixed field, not the particular metrics.

Let \(F\) be the free span already emitted. If a line \(J y\) remains, let \(u\) be the projection of \(y\) off \(F\). The induction invariant is
\[
                              \|u\|\le B_K\ell_{j-1}
                              \tag{8}
\]
for a field constant to be fixed. At each place the projection of \(z\) off \(F\) has the form \(z^\perp+\lambda u\): there is only the one earlier quotient line. The archimedean scalar tuple \(\lambda\) may be reduced modulo \(J I^{-1}\) by changing \(z\) by an allowed multiple of \(y\). Let \(\kappa_*\) be the maximum of the additive covering radii of the finitely many such fractional ideals in the maximum embedding norm. This gives \(|\lambda_\sigma|\le\kappa_*\) at all places and has not changed \(z^\perp\). Where \(I\) is principal and we merely add \(z\), its new orthogonal component thus has norm at most \((A_K+\kappa_* B_K)\ell_j\). The old line's projection cannot increase upon enlarging the free span.

For two nonprincipal ideals, with (6) fixed, **also add a fixed rational integer** \(\delta\in J I^{-1}\) to the reduced scalar tuple \(\lambda\). Such an integer exists of any sufficiently large size by clearing ideal denominators and taking a multiple; choose it larger than \(\kappa_*+1+\max_\sigma|\sigma(a/b)|\). As a result the modified \(\lambda\) is still bounded by a field constant, and every place satisfies \(|a+b\lambda|\ge |b|\). This displacement away from the cancellation locus is the step that makes the estimate independent of the number of transitions.

The new free vector has orthogonal component off earlier \(F\) given placewise by
\[
                      w=(a+b\lambda)u+b z^\perp .
\]
It has norm at most a field constant times \(\ell_j\), by (7) and (8), as all coefficients are uniformly bounded. The prospective new line's vector projects off earlier \(F\) to
\[
                      y'=(a'+b'\lambda)u+b'z^\perp .
\]
After subtracting the placewise scalar \((a'+b'\lambda)/(a+b\lambda)\) times \(w\), the residual equals
\[
                           \frac{ab'-ba'}{a+b\lambda}\,z^\perp .
                           \tag{9}
\]
This subtraction is only used to bound the norm of the orthogonal projection off the additionally emitted free direction. It is not a change of the integral decomposition. By the chosen lower bound on the denominator, its coefficient is bounded by \(\max_\sigma|\sigma((ab'-ba')/b)|\), a fixed constant for the pair. Thus if \(y'\) is kept as the line, (8) is restored at level \(\ell_j\) without any multiplier on the earlier bound. If \(y'\) is promoted because its ideal is principal, its free orthogonal component has this same bound. We can take
\[
       B_K=A_K\max\left(1,\ \max_{J,I,\sigma}
                                |\sigma((ab'-ba')/b)|\right),
\]
using \(1\) if there are no such pairs. When no line was present to begin with, (7) directly initializes it or supplies a free direction. This proves the invariant at all stages. In the statement that \(\delta\) exists, it is enough to note that a nonzero fractional ideal contains a nonzero rational integer (some multiple of any nonzero integral element's norm suffices); then its positive integer multiples are available.

It follows that every free frame vector in the birth order has a placewise Gram–Schmidt orthogonal component of norm at most \(C_K\ell_{j_i}=C_K\beta_i\), for one field constant \(C_K\) also dominating the coefficient bounds just described. Finally apply ordinary size reduction inside the emitted free frame, processing earlier coordinates backward in each new vector. Coefficients are reduced modulo \(R\) and have absolute values at most \(\kappa_R\) in every place. These operations preserve each earlier \(K\)-span and the orthogonal components. Pythagoras and the monotonicity of \(\beta_i\) give the upper bound in (3) in birth order. Sorting cannot worsen it: the first \(i\) vectors in birth order already have lengths bounded by the \(i\)th displayed upper bound. This completes the theorem. In a PID no compensation step is necessary.

## 4. Sharpness of every permitted delay

Fix fractional ideals \(J_1,\ldots,J_r\) with prescribed classes and consider their orthogonal direct sum with the \(j\)th line scaled by \(T^{a_j}\) for \(T\to\infty\) and distinct \(a_1<\cdots<a_r\). At the scale \(T^{a_j}\) there is room for \(j\) independent lines, but no vector involving a later line at a bounded multiple of that scale. The prefix free capacities are therefore precisely
\[
     c_j=j-1_{\{[J_1]\cdots[J_j]\ne1\}},
\]
with \(c_0=0\). More formally a nonzero vector involving a later line has length at least its fixed positive ideal minimum times the corresponding scale, by orthogonality; the earlier lines all have fixed shortest representatives at their own scales. For this family the \(i\)th refined threshold is of order \(T^{a_{j_i}}\), where \(j_i=\min\{j:c_j\ge i\}\). Formula (3) realizes these exponents simultaneously, and the lower bound there proves no free basis can improve a delayed one. This is a full obstruction profile, not just failure of the shortest vector to be a basis member.

If the class group is nontrivial, **any** prescribed pattern of principal/nonprincipal prefix classes with first empty class and last class principal can be chosen: choose a representative class \(C_j\) at each prefix (one fixed nontrivial class is enough), and put \([J_j]=C_j C_{j-1}^{-1}\). The underlying module is then free. Choose the strictly increasing exponents to sum to zero, for example \(a_j=2j-r-1\), to keep covolume fixed. Consequently every arrangement of delays described by (1) is sharp up to field constants, even in one fixed field with a nontrivial class group. The last capacity characterizes in the same way the maximal ordinary frame when the full module is nonfree.

For a free module, the exact multiplicative threshold penalty can also be written as
\[
        \frac{\prod_{i=1}^r\beta_i}{\prod_{i=1}^r\ell_i}
          =\prod_{\substack{1\le j<r:\ \ell_j<\ell_{j+1}\\
                          \operatorname{St}(P_{\ell_j})\ne1}}
                        \frac{\ell_{j+1}}{\ell_j}.
\]
At an index inside a tie the factor is \(1\); at each genuine rank-\(j\) endpoint (4) and the capacity formula give the displayed ratio. This is a lower bound on the analogous penalty for any given ordinary basis, and by (3) it can be realized within a factor depending only on \(K,r\).

## 5. Prior comparison and replay

[Fieker–Stehlé, §§4.1–4.3 and Fig. 5](https://perso.ens-lyon.fr/damien.stehle/downloads/OKLatRed.pdf) give short pseudobases and a sequential conversion to an almost-free representation, with the \(i\)th produced free direction in the span through \(i+1\). Thus a one-prefix allowance by itself is not a new observation. The specific results here are the **exact principal-prefix versus delayed threshold** at every norm level, the simultaneously realizing orthogonal bound uniform in the module rank before size reduction, and the sharpness of arbitrary prefix profiles. The earlier [free-basis obstruction](module-minima-free-basis.md) gives the fixed-covolume rank-two gap and the PID comparison, not the refined capacity or its general sharpness. The evidence here concerns the geometry of the given number-field metrics; no algorithmic complexity is claimed for obtaining the input flag of independent minima.

The verifier checks Steinitz birth profiles, actual ideal-line basis changes and their integral determinant in the small field of discriminant \(-23\), and exact two-dimensional residual identities. The general estimates follow from the proof.
