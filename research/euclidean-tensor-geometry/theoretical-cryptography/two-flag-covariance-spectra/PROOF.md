# A two-flag spectrum for conditional covariance at singular laws

As probabilities of letters separate, different hidden directions can become visible in the averaged conditional covariance at different scales. The same geometry for just a subcollection of classes gives a second flag. Their relative position, and not simply the two separate lists of dimensions, specifies every logarithmic eigenvalue of the class-whitened covariance. We prove a uniform finite-law error bound and then recover both the limiting exponents and their exact leading constants for power-scaled probabilities.

## 1. Formulation and results

Let \(S\subseteq\mathbb Z^D\) be a finite explicit alphabet of size \(n\), with a full-support law \(p\). Let \(L=\operatorname{span}((S-S)\cap L)\) be a nonzero difference flat of dimension \(r\), and let \(\mathcal C\) be the classes modulo \(L\). Put \(H=\max(1,\max_{x,y\in S}\|x-y\|_\infty)\). Translate each class by one of its letters and use any common linear coordinates in \(L\). Write \(\Gamma_C\) for the conditional covariance within \(C\), \(p_C\) for its probability, and
\[
       K_C=p_C\Gamma_C,\qquad G=\sum_{C\in\mathcal C}K_C .
\]
The average covariance \(G\) is positive definite because the within-class differences generate \(L\). For any subcollection \(\mathcal A\subseteq\mathcal C\), put \(K_{\mathcal A}=\sum_{C\in\mathcal A}K_C\), and consider the eigenvalues of \(G^{-1/2}K_{\mathcal A}G^{-1/2}\), counted with multiplicity. They lie in \([0,1]\) and are unchanged by a common change of coordinates.

For weights \(w_x\) on the letters and a threshold \(u\), let \(V_u\) be the span of differences between two letters in the same class both of weight at most \(u\). For a threshold \(v\), let \(W_v\) be the corresponding span using only classes in \(\mathcal A\). These are nested finite flags. Add \(W_\infty=L\) as the final step of the second flag (it may add no directions). For finite or infinite flag levels define
\[
 d_{uv}=\dim(V_u\cap W_v)-\dim(V_{u^-}\cap W_v)
                    -\dim(V_u\cap W_{v^-})+\dim(V_{u^-}\cap W_{v^-}),       \tag{1}
\]
with the predecessor of a first step interpreted as zero. Include repeated or zero-change levels if desired. Each \(d_{uv}\) is nonnegative, and the multiplicities sum to \(r\). Form a list of gaps \(v-u\) with these multiplicities, with value \(+\infty\) at \(v=\infty\), and sort the finite gaps as \(\alpha_1\le\cdots\le\alpha_\ell\).

**Uniform logarithmic spectrum.** Use weights \(w_x=-\log p(x)\) in (1). There are exactly \(\ell\) positive eigenvalues \(\eta_1\ge\cdots\ge\eta_\ell>0\); the other \(r-\ell\) are zero. Their logarithms satisfy
\[
                 \big|-\log\eta_j-\alpha_j\big|
                          \le 6r\log(2nrH)\quad(1\le j\le\ell).           \tag{2}
\]
The list of approximants \(\alpha_j\) for a rational law can be computed with polynomial-bit rational rank and comparison operations, with no logarithmic comparison. This bound holds uniformly for all masses, not only a family that approaches a limit.

**Leading spectrum.** If instead \(p_t(x)=a_x t^{w_x}(1+o(1))\) as \(t\downarrow0\), with \(a_x>0\), \(\min_xw_x=0\), and the same alphabet for all \(t>0\), use those exponent weights in (1). Then
\[
                              \eta_j(t)\sim \zeta_j t^{\alpha_j},
                   \qquad \zeta_j>0.                               \tag{3}
\]
All constants, including in repeated exponent blocks, are characterized by rational determinant polynomials and can be represented in polynomial bit time when the \(w_x,a_x\) are rational. No Puiseux expansion beyond the stated first term is assumed. The leading exponent of \(\det G(t)\) is the sum of the global flag birth levels, each counted by its rank increment.

For a single class \(C\) with nonzero covariance define \(\alpha_{C,1}\) by (1) for \(\mathcal A=\{C\}\), and let \(m_C=\min_{x\in C} w_x\). For every real \(s>0\), the whitened covariance moment
\[
       \mathcal M_s(t)=\sum_{C}p_C(t)\operatorname{tr}
                          \left[\left(G(t)^{-1/2}\Gamma_C(t)
                                             G(t)^{-1/2}\right)^s\right]
\]
has the exact logarithmic growth rate
\[
             \lim_{t\downarrow0}\frac{\log\mathcal M_s(t)}{\log(1/t)}
               =\max_{C:\operatorname{rank}\Gamma_C>0}
                      \{(s-1)m_C-s\alpha_{C,1}\}.                       \tag{4}
\]
There is an exact leading constant, given below. At \(s=2\) this is the covariance energy; \(s=1\) is identically \(r\). Formula (4) is a statement about finite covariance spectra. It does not assert a probability-recovery or local limit theorem for a varying support.

## 2. Weighted direction flags and generalized eigenvalues

For an unordered within-class pair \(e=\{x,y\}\), write \(v_e=x-y\) in the chosen coordinates, with either orientation. The exact pair expression is
\[
            K_C=\sum_{e\subseteq C}\frac{p(x)p(y)}{p_C}\,v_ev_e^{\mathsf T}.
                                                                    \tag{5}
\]
Choose a reference letter \(o_C\) of maximal probability in each class. The sum of weighted stars \(S_C=\sum_{x\in C}p(x)(x-o_C)(x-o_C)^{\mathsf T}\) satisfies
\[
                         |C|^{-1}S_C\preceq K_C\preceq S_C .
\]
The lower comparison keeps the reference edges in (5), using \(p(o_C)/p_C\ge1/|C|\). The upper comparison is the shift-from-mean identity for the sum of squared variations. In a power-scaled family one can choose any reference of minimum rate \(w_x\); eventual maximality is not needed, as \(p(o_C)/p_C\) tends to a positive constant. For every weight threshold, the star directions \(x-o_C\) with weight \(w_x\) at most that threshold have exactly the same span as all pairs with both endpoints active. Before the reference is active the class contributes no pairs. Consequently the two flags are exactly the global and selected-class range filtrations for the star Gram matrices.

A common adapted basis for \(V,W\) is elementary linear algebra. In \(V_u\cap W_v\) choose a complement of
\((V_{u^-}\cap W_v)+(V_u\cap W_{v^-})\). The dimension of the complement is (1), because the two smaller spaces intersect in \(V_{u^-}\cap W_{v^-}\). Rectangular induction gives a direct sum of the complements with indices at most \((u,v)\); the two smaller decompositions agree on their common rectangle. At the upper right corner this gives a basis of \(L\). A vector of this basis has two grades \(u_i,v_i\), with \(v_i=\infty\) for directions outside the final finite local space. For finite \(v_i\), \(v_i\ge u_i\), because \(W_v\subseteq V_v\).

Here is the basic Gram comparison in any such adapted basis. Let \(M=\sum_e e^{-a_e}b_eb_e^{\mathsf T}\) be a Gram matrix with range filtration by span of vectors of weight at most \(a\). Let \(b_i\) be basis vectors adapted to that filtration, with birth levels \(q_i\). In basis coordinates \(M\) is comparable in the positive-semidefinite order to the diagonal of entries \(e^{-q_i}\), interpreted as zero outside its range. For the upper bound \(b_e\) has coordinates only at \(q_i\le a_e\); after conjugation by the inverse square root of the proposed diagonal on the range, the contribution of \(e\) has bounded norm. For the lower bound, express each basis vector \(b_i\) as a linear combination of \(b_e\) with \(a_e\le q_i\). The Cauchy–Schwarz inequality yields \(e^{-q_i}b_ib_i^{\mathsf T}\preceq c_i M\), with \(c_i\) depending on those coefficients but not the weights. Sum over \(i\). The comparison factors may be selected uniformly for one fixed alphabet and flat, since there are only finitely many pairs of flag orders, and within any such pair both the adapted basis and the spanning expressions may be fixed.

Apply this comparison to both star Grams in the common adapted basis and then to the exact covariances by (5). The generalized Rayleigh quotients for \((K_{\mathcal A},G)\) are bounded above and below, to constant factors, by those for the diagonal pair with entries \(e^{-v_i},e^{-u_i}\), including the common zero local directions. The min–max principle gives the same comparisons for the ordered eigenvalues. With weights scaled by \(\log(1/t)\), this proves the rates \(\alpha_j\), and the positive eigenvalue count, without any cancellation arguments. The next section gives an explicit geometry-uniform bound and a determinant interpretation.

## 3. Positive minors and a uniform bound

Choose \(r\) ambient coordinate projections that are injective on \(L\). The pair vectors now have integer coordinates with absolute values at most \(H\), each nonzero \(r\)-column determinant is an integer of absolute value at least one, and its absolute value is at most \(r!H^r\). The generalized eigenvalues are invariant under this coordinate choice. Assign each pair within a class \(C\) the cost
\[
                       c_e=w_x+w_y-m_C,\qquad m_C=\min_{z\in C}w_z .
\]
Write \(b_0\) for the minimum sum of costs of a vector basis from the pairs, and \(b_k\) for the minimum with at least \(k\) of its pairs in classes of \(\mathcal A\). This is finite exactly for \(0\le k\le\ell\), where \(\ell\) is the rank of the selected difference directions. The same minima are obtained if only stars about minimum-weight references are used: a nonstar pair can be replaced by one of its two reference-pair directions outside the span of the other basis vectors, with no larger cost and with the same class. Repeating leaves a star basis. The usual greedy rank filtration gives \(b_0=\sum_i u_i\), the sum of global birth weights.

The characteristic ratio with positive coefficients is
\[
  \frac{\det(G+zK_{\mathcal A})}{\det G}
             =\prod_{j=1}^{\ell}(1+z\eta_j).
\]
By (5) and Cauchy–Binet, its numerator coefficient at \(z^k\) is a sum over pair bases \(B\) of their squared determinants times the product of their pair weights, multiplied by
\(\binom{|B\cap \mathcal E_{\mathcal A}|}{k}\), where \(\mathcal E_{\mathcal A}\) is the selected edge set. Every contribution is nonnegative; it is positive exactly for feasible bases. For the pure powers \(p_t(x)=t^{w_x}/\sum_y t^{w_y}\), this coefficient has exponent \(b_k-r\min_xw_x\). The elementary symmetric polynomial of order \(k\) of nonnegative eigenvalues lies between the product of the \(k\) largest and \(\binom rk\) times that product. The eigenvalue rate from Section 2 therefore proves the exact equality
\[
                         b_k-b_0=\sum_{j\le k}\alpha_j.               \tag{6}
\]
This argument establishes the identity for any fixed list of real weights, by applying the pure-power scaling to that list. Subtracting a common scalar from all weights subtracts the same scalar from both flags' finite grades and \(r\) times it from all basis costs. In particular the equation does not depend on a normalization convention.

Return to an arbitrary law with \(w_x=-\log p(x)\). Its pair weights in (5) are between \(n^{-1}e^{-c_e}\) and \(e^{-c_e}\). Each feasible numerator coefficient \(N_k\) lies between
\[
             n^{-r}e^{-b_k}\quad\text{and}\quad
             2^r n^{2r}(r!H^r)^2 e^{-b_k}.
\]
The lower bound keeps a minimum-cost basis, and the upper bound counts at most \(n^{2r}\) bases. This also applies to \(N_0=\det G\). Comparing \(N_k/N_0\) with the product of the largest \(k\) eigenvalues gives logarithmic error at most \(3r\log(2nrH)\) in the partial sum of (6), using \(\log r!\le r\log r\). Taking successive differences proves (2).

For a rational law there are at most \(n\) finite levels. Sort the original probabilities, group observed classes using membership in \(L\), and compute the flag intersections and their mixed rank increments with rational linear algebra. Each finite gap is the negative logarithm of a ratio of two input probabilities; even sorting the gaps needs only rational comparison. Basis and rank operations have polynomial bit complexity because all matrices arise by intersections, sums, or coordinate changes formed from a polynomial-size list of rational equations. One can work in the injective coordinate projection above. If only logarithmic rates \(p_t(x)=t^{w_x+o(1)}\) are given, (6) and (2) still give every eigenvalue exponent. In fact the basis minima are continuous functions of the letter weights, being minima of finitely many continuous functions, and after division by \(\log(1/t)\) those weights converge to \(w\). The stronger first-term hypothesis is needed for the leading constants next.

## 4. Exact leading constants without large expansion degrees

Assume \(p_t(x)\sim a_x t^{w_x}\), with \(\min_xw_x=0\), and use any fixed basis simultaneously adapted to the two flags for \(w\). The class mass satisfies \(p_C(t)\sim \beta_C t^{m_C}\), where \(\beta_C=\sum_{x\in C:\,w_x=m_C}a_x\). Formula (5) gives each pair weight leading coefficient \(a_xa_y/\beta_C\) at exponent \(c_e\). Set \(D_u(t)=\operatorname{diag}(t^{u_i/2})\). The global scaled Gram has a finite limit
\[
                    D_u(t)^{-1}G(t)D_u(t)^{-1}\longrightarrow G_0 .
\]
Indeed a pair of exponent \(c_e\) lies in \(V_{c_e}\) and hence can have a coordinate only at \(u_i\le c_e\). A limiting \((i,j)\) term occurs only if \(c_e=u_i=u_j\). In each grade the reference edges born at that level span its new quotient directions, so the resulting block is positive definite. Thus \(G_0\) is positive definite. In the same basis, on the finite local coordinates,
\[
                    D_v(t)^{-1}K_{\mathcal A}(t)D_v(t)^{-1}
                                  \longrightarrow C_0 .
\]
The proof is identical using only selected classes; this limit is positive definite on their total range in those coordinates. Extend it by zero on infinite local grades. The actual matrices have zero entries there before scaling as well. The limits are rational for rational \(a_x,w_x\): one can accumulate just the pair contributions with the equality of grades stated above.

Write \(D_\alpha(t)=\operatorname{diag}(t^{(v_i-u_i)/2})\), zero on infinite grades. After the same global congruence, the generalized eigenvalues of our pair are \(1+o(1)\) times the corresponding generalized eigenvalues of
\[
                  \big(D_\alpha(t) C_0 D_\alpha(t),\,G_0\big).        \tag{7}
\]
For a direct justification, each scaled matrix is bounded between \(1\pm o(1)\) times its limiting form in the positive-semidefinite order (on the fixed local range when singular). This persists under congruence; compare Rayleigh quotients and use min–max. No distinct-rate assumption is involved.

Let \(E_k\) be the leading coefficient of the elementary symmetric polynomial \(e_k\) of the eigenvalues of (7), whose rate is \(\sum_{j\le k}\alpha_j\). Set \(E_0=1\). For \(k>0\) let \(T=\{i:v_i-u_i<\alpha_k\}\) among the finite grades, with \(a=|T|\). Build a diagonal matrix \(D(\epsilon)\) by assigning entry \(1\) to the finite indices in \(T\), \(\epsilon\) to the finite indices tied at \(\alpha_k\), \(\epsilon^2\) to the strictly later finite indices, and zero to the infinite ones. Then
\[
 E_k=[z^k\epsilon^{2(k-a)}]\,
                 \frac{\det\big(G_0+z D(\epsilon)C_0D(\epsilon)\big)}
                      {\det G_0}.                                   \tag{8}
\]
To prove this, the \(z^k\) coefficient is the sum of the order-\(k\) principal minors of \(G_0^{-1}D C_0 D\). Expand each through Cauchy–Binet. A term indexed by a pair of \(k\)-element row and column index sets carries the products of the \(D\)-entries on those two sets. Its exponent in the original \(t\) is minimized precisely when both sets include \(T\) and both fill their remaining slots from the tie at \(\alpha_k\). The same subsets are precisely the ones of total degree \(2(k-a)\) under \(D(\epsilon)\), and none have smaller degree. The candidate leading coefficient is nonzero and positive: the eigenvalues of (7) are comparable to \(t^{\alpha_j}\) by the uniform positive definite bounds of its two fixed forms, which bounds \(e_k/t^{\sum_{j\le k}\alpha_j}\) away from zero. Thus (8) is the leading coefficient even though an individual minor expansion can have signs. Equation (7) transfers the coefficient to our original pair as well.

To extract the limits of the individual rescaled eigenvalues, positivity gives comparability of the product of the largest \(k\) to \(e_k\), hence of each \(\eta_j(t)\) to \(t^{\alpha_j}\) by adjacent division. The rescaled eigenvalues range in a compact interval bounded away from zero. At any convergent subsequence, in a tied block of indices \(a+1,\ldots,b\), the leading elementary symmetric coefficients satisfy
\[
        e_j(\zeta_{a+1},\ldots,\zeta_b)=E_{a+j}/E_a
                                      \quad(0\le j\le b-a).
\]
Indeed a minimum-rate \(a+j\)-term chooses all strictly earlier indices and \(j\) values of this block. The corresponding polynomial in the block of constants is determined by these ratios and has only positive real roots, counted with multiplicity. Within a tied block, ordering fixes the limits from the multiset. Hence all subsequences have the same limit and (3) follows.

All rational computations claimed for leading constants are polynomial bit time. Construct a compatible basis by taking rational complements in the intersection grid; at each step choose independent columns of a basis of the original intersection, not products of successive coordinate changes. Compute \(G_0,C_0\) by the finite pair sums just described. In (8) the two determinant degrees are at most \(r,4r\) in \(z,\epsilon\), independent of the sizes or denominators of the \(w_x\). Evaluate on an integer grid of those sizes and interpolate by rational linear algebra, or use an ordinary bivariate polynomial determinant. Rational determinant bounds and interpolation minors have polynomial bit length. The resulting rational polynomial and its ordered positive roots, with multiplicities, are an exact representation of the constants; standard rational root isolation may be used if real algebraic isolating data are desired. This avoids computing possibly huge-degree polynomial expansions in the original parameter \(t\).

## 5. Moment spectrum and two examples

For a single nonzero class use its eigenvalues \(\eta_{C,j}\) for \(K_C\), not for \(\Gamma_C\). Its contribution to \(\mathcal M_s\) is
\[
                    p_C(t)^{1-s}\sum_j \eta_{C,j}(t)^s .
\]
For \(s>0\), its leading eigenvalue exponent gives the rate in (4). The coefficient of this term is
\(\beta_C^{1-s}\sum_{\alpha_{C,j}=\alpha_{C,1}}\zeta_{C,j}^{\,s}\). Sum these coefficients over the maximizers in (4) to obtain the leading constant of \(t^{\kappa(s)}\mathcal M_s(t)\), where \(\kappa(s)\) denotes that maximum. There is no cancellation. There is also a finite-law uniform analogue: when the weights are \(-\log p(x)\), the maximum in (4) differs from \(\log\mathcal M_s\) by at most
\[
                 6sr\log(2nrH)+\bigl(1+|s-1|\bigr)\log n+\log r .
\]
Indeed \(e^{-m_C}\le p_C\le n e^{-m_C}\), the eigenvalue estimate (2) bounds the leading local eigenvalue, there are at most \(r\) eigenvalues in a class, and the sum has at most \(n\) classes. These statements cover arbitrary disparities among the masses. The maximum of the finitely many affine functions of \(s\) gives a convex piecewise linear phase diagram, with ties treated by summing the displayed constants.

The relative position of the flags cannot be replaced by the two lists of birth grades. For a two-dimensional flat, take three parallel coarse classes with local coordinates
\[
 \{(0,0),(1,0)\},\quad
 \{(0,0),(0,1)\},\quad
 \{(0,0),(1,0),(0,1)\}
\]
and put each class at a distinct integer coarse tag. Use raw weights \(0,0\) in the first class and \(0,1\) in the second. The global flag sees the first axis at \(0\) and the second at \(1\). In the final class, take weights \(2,2,3\) in the order listed, or take \(2,3,2\) instead. Both choices have local birth weights \(2,3\). But the local first axis is respectively the first or second global axis, giving gaps \((2,2)\) or \((1,3)\). Probabilities are proportional to \(t^{w_x}\) throughout.

A moment phase switch already occurs in a flat of rank one. In three distinct coarse classes, take a singleton of weight \(0\), a two-letter class with weights \(1,3\), and another two-letter class with weights \(3,4\). All nonzero within-class differences are one in the flat coordinate. For probabilities proportional to \(t^{w_x}\), the global birth weight is \(3\), the two local visibility gaps are \(0,1\), and the corresponding class mass weights are \(1,3\). Thus
\[
                       \kappa(s)=\max(s-1,\,2s-3).
\]
At \(s=2\) both classes contribute leading coefficient one, giving \(\mathcal M_2(t)\sim 2t^{-1}\). This example includes probabilities vanishing on all classes with nonzero covariance and is not a conclusion of a fixed-positive-minimum-mass approximation.
