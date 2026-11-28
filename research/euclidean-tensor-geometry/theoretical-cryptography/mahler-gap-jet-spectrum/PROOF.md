# The complete two-block rounding spectrum, including neutral roots

## 1. The result

Fix \(F\in\mathbb Q[X]\) of degree \(D>0\) with \(F(0)\ne0\), and let \(x\) be the class of \(X\) in \(\mathbb Q[X,X^{-1}]/(F)\). Write \(F\) up to a scalar as \(\prod_j p_j^{e_j}\), where the \(p_j\) are distinct primitive irreducible integer polynomials. Let \(d_j=\deg p_j\), let \(d_{0,j}\) count its complex roots of modulus one (including both members of a conjugate pair), and set \(\theta_j=d_{0,j}/d_j\). We use the ordinary Mahler measure \(\mathcal M(p)=|\operatorname{lc}p|\prod_{\alpha:p(\alpha)=0}\max(1,|\alpha|)\).

A full block at an integer \(u\) has coefficients at \(u,u+1,\ldots,u+D-1\). Take two such blocks at \(u,u+g\), with \(g\ge D\). The vector observation is evaluation at \(x\), and its real kernel \(V_g\) has dimension \(D\). In that kernel take the full lattice \(L_g=V_g\cap\mathbb Z^{2D}\) and the coefficient maximum norm. By the \(\ell\)-th successive minimum we mean the least radius whose centered ball contains \(\ell\) real-linearly independent lattice vectors. The covering radius is the worst distance of a vector in \(V_g\) to \(L_g\).

**Two-block theorem.** Uniformly in the start and \(g\), the successive minima are, up to positive multiplicative constants depending only on \(F\), the sorted list
\[
 \mathcal M(p_j)^{g/d_j}\,g^{\theta_j\lceil k/2\rceil},
 \qquad 0\le k<e_j,\qquad\text{each repeated \(d_j\) times}.               \tag{1}
\]
The covering radius is, up to the same kind of constants,
\[
 \max_j \mathcal M(p_j)^{g/d_j}\,g^{\theta_j\lfloor e_j/2\rfloor}.       \tag{2}
\]
There are no restrictions on the archimedean roots, on multiplicities, or on the leading coefficient. The statement fixes \(F\); it is not a variable-polynomial algorithm for ideal classes or shortest vectors.

For several blocks there is already a maximum-gap theorem when no root is on the unit circle. The neutral two-block correction in (1) cannot simply be inserted into an arbitrary-block theorem. Section 6 exhibits a sharp geometry-dependent counterpoint.

## 2. Transfer to a field ideal and a pair of Taylor norms

The starting index cancels since \(x\) is invertible. One adjacent transfer variable \(t\) parametrizes the pair of blocks as \((-x^g t,t)\). The rational algebra splits into components \(K_j[\epsilon]/(\epsilon^{e_j})\), \(K_j=\mathbb Q(\alpha_j)\), with \(x\mapsto\alpha_j(1+\epsilon)\). Indeed \(p_j(\alpha_j(1+\epsilon))\) has first nonzero formal term \(\alpha_jp_j'(\alpha_j)\epsilon\), and evaluation of any polynomial coprime to \(p_j\) is a unit; this gives the individual kernels \((p_j^{e_j})\) and dimension gives the decomposition.

In one component write \(K=K_j,\alpha=\alpha_j,e=e_j,p=p_j,d=d_j\). Use one embedding representative \(\sigma\) per real place or complex conjugate pair and \(n_\sigma=1\) or \(2\) respectively. Under the fixed rational change to split coordinates, maximum norms are comparable and the integer block lattice is between \(CR\) and \(C^{-1}R\), for a fixed positive integer \(C\) and \(R=\bigoplus_j\mathcal O_{K_j}[\epsilon]/(\epsilon^{e_j})\). This sandwiches the homogeneous kernel lattices by the same scalings. For the reference lattice in this one component, the transfer coordinate domain is exactly \(I_g^e\), where \(I_g=\mathcal O_K\cap\alpha^{-g}\mathcal O_K\). Indeed \((1+\epsilon)^{\pm g}\) are inverse integral unipotent changes, so the integrality requirements on \(t,\alpha^g(1+\epsilon)^g t\) are precisely \(t_k\in I_g\) for every coefficient. These comparisons transfer both covering radii and all successive minima, by inclusion monotonicity and scaling.

We now make another fixed rational change of coordinates. Let \(\tau=\log(1+\epsilon)\) as a truncated series. The change to \(\tau\) is invertible, and multiplication by \((1+\epsilon)^g\) becomes multiplication by \(\exp(g\tau)\). Identify \(\sum_{j<e}t_j\tau^j\) with
\[
 P(Z)=\sum_{j=0}^{e-1} t_j\,\frac{Z^{e-1-j}}{(e-1-j)!}.
\]
Multiplication by \(\tau\) becomes differentiation and \(\exp(g\tau)\) becomes \(P(Z+g)\). The coefficient array in increasing degrees of \(P\) has a lattice commensurate with \(I_g^e\) uniformly in \(g\): clear the fixed rational denominators of this change and its inverse, using that \(I_g\) is an \(\mathcal O_K\)-module. The resulting real transfer norm at an embedding is, within fixed constants,
\[
 \mathcal N_\sigma(P)=
   \max\!\left(\|P\|_{\mathrm{coeff}},\,|\sigma\alpha|^g\,\|P(Z+g)\|_{\mathrm{coeff}}\right).  \tag{3}
\]
Here \(\|\cdot\|_{\mathrm{coeff}}\) is the maximum absolute coefficient, in the real or complex coefficient field as appropriate.

## 3. A triangular basis for each archimedean norm

For each \(\sigma\) choose a monic basis \(A_\sigma\) in the order of degrees \(0,\ldots,e-1\). If \(|\sigma\alpha|<1\), use \(Z^k\); the coefficients of translation have size \(O_e((g+1)^{e-1})\), suppressed by \(|\sigma\alpha|^g\), so the weights of every degree in (3) can be taken as 1. If \(|\sigma\alpha|>1\), use \((Z-g)^k\) with every weight \(|\sigma\alpha|^g\), by the same reverse-translation bound. 

If \(|\sigma\alpha|=1\), the basis and weights are
\[
 P_k(Z)=Z^{\lfloor k/2\rfloor}(Z-g)^{\lceil k/2\rceil},\qquad
 w_{\sigma,k}=g^{\lceil k/2\rceil}.                                     \tag{4}
\]
Every coefficient of \(P_k(Z)\) and \(P_k(Z+g)\) is \(O_e(w_{\sigma,k})\), by the binomial theorem and the two vanishing powers at the respective endpoints, giving the upper norm bound. For the lower bound, consider first a polynomial of degree at most \(k\). Choose \(a=\lceil(k+1)/2\rceil\), \(b=\lfloor(k+1)/2\rfloor\), then use the first \(a\) Taylor coefficients of \(P(gZ)\) at \(0\) and the first \(b\) at \(1\). Their fixed Hermite measurement matrix in degree \(\le k\) is invertible: its kernel would contain only polynomials divisible by \(Z^a(Z-1)^b\) of degree \(k+1\). Each measured coefficient has modulus \(\le g^{a-1}\mathcal N_\sigma(P)\), by rescaling about each endpoint. Thus the degree \(k\) leading coefficient of \(P\) has modulus \(\le C_e g^{a-1-k}\mathcal N_\sigma(P)=C_e w_{\sigma,k}^{-1}\mathcal N_\sigma(P)\). In the basis (4) this is the \(k\)th coordinate. Subtract that multiple of \(P_k\), whose norm is at most another fixed multiple of \(\mathcal N_\sigma(P)\), and descend in degree. With \(e\) fixed the accumulated lower norm bound is uniform in \(g\). This also proves \(k=0\), when the right endpoint contributes no condition.

Consequently at every place (3) is equivalent, uniformly in \(g\), to the weighted maximum of the local basis coefficients. In each place \(w_{\sigma,0}\le\cdots\le w_{\sigma,e-1}\). This ordering is essential for combining the local changes without losing a power of the gap.

## 4. Glue the triangular changes without losing the ideal lattice

The \(A_\sigma\) have upper triangular unipotent coefficient matrices in increasing degrees: the \(k\)th basis polynomial is monic of degree \(k\). We construct one upper triangular unipotent \(S\) over \(\mathcal O_K\) such that \(R_\sigma=A_\sigma^{-1}\sigma(S)\) and its inverse have uniformly bounded entries. For a column \(k\), set its diagonal entry to 1. Work downwards through rows \(j=k-1,\ldots,0\); the equation \(\sigma(S)=A_\sigma R_\sigma\) is
\[
 (R_\sigma)_{jk}=\sigma(S_{jk})-\sum_{l=j+1}^k (A_\sigma)_{jl}(R_\sigma)_{lk}.
\]
At step \(j\), choose \(S_{jk}\) within uniformly bounded archimedean error of the simultaneous target \(\bigl(\sum_{l=j+1}^k(A_\sigma)_{jl}(R_\sigma)_{lk}\bigr)_\sigma\). This is possible in the fixed Minkowski lattice \(\mathcal O_K\), and the bound is independent of \(g\) or of the target. The resulting upper triangular \(R_\sigma\) have bounded entries, hence their inverses also do, by the finite nilpotent geometric series. These bounds hold for complex as well as real ones. Because nonzero matrix entries have row \(j\le k\), \(w_{\sigma,j}\le w_{\sigma,k}\) implies that both \(R_\sigma\) and its inverse are uniformly bounded operators on the weighted maximum norm.

The integer triangular change \(S\) and its inverse are defined over \(\mathcal O_K\) and therefore preserve \(I_g^e\). The full real norm of the lattice after this change is uniformly equivalent to
\[
 \max_{0\le k<e}\max_\sigma w_{\sigma,k}|\sigma y_k|,
 \qquad y_k\in I_g\text{ for lattice vectors}.                           \tag{5}
\]
This argument matches triangular entries, not local eigenbases without control of their inverse or of their action on the integer module.

## 5. Ideal scales and the spectrum

For a fixed number field \(K\), every nonzero fractional ideal \(I\) in an arbitrary weighted maximum norm \(\max_\sigma w_\sigma|\sigma y|\) has all its \(d\) successive minima and its covering radius within fixed constants of \((N(I)\prod_\sigma w_\sigma^{n_\sigma})^{1/d}\). To see this, write \(I=\gamma J\) using one of finitely many ideal class representatives \(J\). The logarithmic vectors \((\log|\sigma u|)_\sigma\) of units \(u\) give a full lattice in the weighted sum-zero hyperplane. Multiplying \(\gamma\) by such a \(u\) preserves the ideal scale and keeps \(\log(w_\sigma|\sigma\gamma u|)\) within bounded distance of their common weighted mean. Removing the mean leaves a fixed lattice \(J\) in a uniformly comparable norm, proving the claim, since \(N(I)=|\operatorname{Norm}_{K/\mathbb Q}\gamma|N(J)\).

As in the maximum-gap proof, \(N(I_g)=|\operatorname{lc}(p)|^g\): the ideal exponents are \(g\max(0,-v_{\mathfrak p}(\alpha))\), and the leading coefficient of a primitive polynomial exactly clears their local norm product. Explicitly at \(\ell\), the polynomial has Gauss norm \(1\), and its linear factors give \(1=|\operatorname{lc}(p)|_\ell\prod_{\tau:K\to\overline{\mathbb Q}_\ell}\max(1,|\tau\alpha|_\ell)\). The number of embeddings through a prime is \(e_{\mathfrak p}f_{\mathfrak p}\), so this product equals \(\prod_{\mathfrak p\mid\ell}(N\mathfrak p)^{\max(0,-v_{\mathfrak p}(\alpha))}\). In (5) the expanding weights supply \((\prod_{p(\beta)=0}\max(1,|\beta|))^g\), while the neutral weights supply \(g^{d_0\lceil k/2\rceil}\). This proves the degree-\(k\) scale in (1).

In a maximum-norm product lattice, the dimension of the span of its radius-\(r\) lattice vectors is the sum of the individual spans' dimensions: project for one inequality and place each factor's short vectors on its own coordinate axis for the other. Thus the successive minima of the product are the merged sorted list, rather than a sum or a geometric mean. Its covering radius is exactly the largest of the product factors' radii. Applying these facts to (5) and the fixed rational component decomposition proves (1)–(2).

Two examples distinguish the neutral and non-archimedean contributions. For the irreducible \(2X^2+X+2\), the two roots have absolute value one but are not algebraic integers. The two-block radius for its \(e\)-th power is \(\asymp 2^{g/2}g^{\lfloor e/2\rfloor}\), because the exponential part comes entirely from the denominator ideal. For \(p=X^4-X^3-X^2-X+1\), put \(Y=X+X^{-1}\) to get \(p/X^2=Y^2-Y-3\). At \(Y_+=(1+\sqrt{13})/2>2\), the root \(\lambda>1\) of \(X^2-Y_+X+1\) is real. This quadratic is irreducible over \(\mathbb Q(\sqrt{13})\): its discriminant \(Y_+^2-4\) is negative under the other real embedding, and hence not a square there. Since \(\lambda+\lambda^{-1}=Y_+\), this proves the quartic irreducible. The other quadratic at \(Y_-=(1-\sqrt{13})/2\in(-2,2)\) has both roots on the unit circle. Thus the radius for \(p^e\) is \(\asymp \lambda^{g/4}g^{\lfloor e/2\rfloor/2}\), a fractional neutral contribution from a field where the two types of place coexist.

## 6. An exact neutral many-block counterpoint

For \(F=(X-1)^2\), take \(s\ge2\) full blocks, with one designated gap \(g_j=G\ge2\) and every other gap equal to \(2\). Then
\[
 R(W)\asymp 1+G/s^2                                                     \tag{6}
\]
with absolute constants, uniformly even in the position of the wide gap. In particular many neutral blocks can eliminate the large local rounding cost even though the widest gap is unchanged.

Here the reference algebra is \(\mathbb Q[\epsilon]/(\epsilon^2)\), with \(x=1+\epsilon\), and the original power-basis integer change is fixed and unimodular. Use the adjacent transfer coordinates \((a_i,b_i)\) for the error after rounding, \(1\le i<s\). One may choose them arbitrarily within their prescribed individual real cosets modulo \(\mathbb Z\), since the transfer lattice is the product of \(\mathbb Z^2\) over all gaps; before rounding this also follows immediately by solving the transfer recurrence backwards using integer powers of \(x\). Set \(a_0=b_0=a_s=b_s=0\) and \(g_s=0\). The reference error norm is the maximum over \(1\le i\le s\) of
\[
 |a_i-a_{i-1}|,\qquad |b_i-b_{i-1}+g_i a_i|.
\]
For fixed \(a_i\), write \(T=\sum_i g_i a_i\) and choose real \(b_i'\) with \(b_0'=b_s'=0\) and differences \(-g_i a_i+T/s\); these sum to zero. Now round each interior \(b_i'\) into its prescribed coset within \(1/2\). The second displayed error is at most \(1+|T|/s\). Conversely any choices of \(b_i\) with reference error at most \(R\) necessarily satisfy \(|T|\le sR\) by telescoping.

Take as lower-bound target the first transfer coordinate congruent to \(1/2\) at the wide gap and to \(0\) elsewhere. If the error is at most \(R\), \(|a_i|\le R\min(i,s-i)\) and \(|a_j|\ge1/2\) force
\[
 G/2\le |T|+2\sum_{i\ne j}|a_i|\le \bigl(s+2\sum_{i\ne j}\min(i,s-i)\bigr)R.
\]
The coefficient lattice is a nonzero integer kernel lattice, so the radius is also at least \(1/2\): a nonzero integer relation divided by the gcd of its entries is an integer relation having an odd entry, and its half has distance at least \(1/2\) to every integer vector in the original coefficient norm. Fixed norm comparison preserves a positive absolute lower bound. This proves the lower side in (6).

For the upper bound, \(s=2\) follows from (2). For \(s\ge3\) choose each \(a_i^0\) in its required coset with \(|a_i^0|\le1/2\). Put \(f_i=\min(i,s-i,|i-j|)\) for \(0\le i\le s\). The function is 1-Lipschitz, vanishes at \(0,j,s\), and \(\sum_{i\ne j} f_i\ge c s^2\) for an absolute \(c>0\). Indeed on the longer of the integer intervals \([0,j]\), \([j,s]\), its sum is \(\lfloor L^2/4\rfloor\) for a length \(L\ge\max(2,s/2)\). Choose real \(\delta\) so \(\sum_i g_i (a_i^0+\delta f_i)=0\). The denominator in this equation is \(2\sum_{i\ne j} f_i\), so \(|\delta|\le C(G+s)/s^2\). Replace the shifts \(\delta f_i\) by nearest integers, retaining zero at \(j\), and define \(a_i\) using those shifts. The differences \(|a_i-a_{i-1}|\) are \(O(1+|\delta|)\) and the weighted sum error satisfies \(|T|\le s\), since only gaps of length two were affected by rounding. The preceding choice of \(b_i\) gives a uniformly bounded second error. This proves (6). The theorem is a sharp statement about this single-wide-gap layout, not an arbitrary neutral mask formula.
