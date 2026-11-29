# Fully polynomial additive estimation of robust finite-modulus pair phases

Fix an alphabet cap \(K\), an exponent modulus \(m_0\ge2\), and a rational \(\delta>0\). Let \(X_i\) be independent finite random symbols, each having at most \(K\) possible values, with explicit rational probabilities; discard zero-probability symbols and suppose every remaining probability is at least \(\delta\). Write \(e_m(t)=\exp(2\pi it/m)\). For arbitrary supplied pair tables \(V_{ij}(x,y)\in\mathbb Z_{m_0}\), unary weights \(|u_i(x)|\le1\), and additive output labels \(g_i(x)\) in an explicitly represented finite abelian group \(G\), define
\[
 f(g)=\mathbb E\left[
    \prod_i u_i(X_i)\,
    e_{m_0}\!\left(\sum_{i<j}V_{ij}(X_i,X_j)\right)
    \mathbf1_{\{\sum_i g_i(X_i)=g\}}
 \right].
\]
The group may be given as a product of cyclic groups with binary orders and need not have polynomial cardinality. The unary weights may be Gaussian rationals or elements of a fixed cyclotomic field with rational coefficients. A uniform deterministic algorithm outputs a sparse table, absent entries interpreted as zero, with **simultaneous complex additive error** at most \(\varepsilon\) at every \(g\). Its bit time is \(\operatorname{poly}_{K,m_0,\delta}(N,1/\varepsilon)\), with \(N\) the input bit length. This is an additive FPTAS, not a relative-error algorithm. Unlike [the arbitrary-law modular theorem](FactorModularResidueDescent.md), the lower bound on all positive probabilities is essential to the present runtime proof. Pair tables need not be bilinear in the supplied symbol names; in particular odd and even composite moduli are both allowed.

**Quantum consequence.** For every fixed cyclic qudit dimension \(d\), the complex overlap of a phase-specified pure stabilizer state whose Weyl label module is free of rank \(n\) over \(\mathbb Z_d\), with an arbitrary normalized product bra, has an additive deterministic FPTAS. The qudit convention here is cyclic Weyl, not the finite-field convention in prime-power dimensions. In squarefree dimensions the pure stabilizer label module is automatically free of rank \(n\). This extends [the qubit product overlap estimate](FactorOptimalSelectorPolarization.md); it does not provide a general Clifford product-to-product amplitude algorithm, a larger output-normalization scale, or a result about equality or separation of \(\mathsf P\) and \(\mathsf{BQP}\).

## 1. Normalize pair tables and find a disjoint rank witness

Without loss take \(\delta\le1/2\), replacing it by a smaller fixed constant if needed. At any stage let \(m\mid m_0\) be the currently active phase modulus. Choose a reference symbol in each block \(i\). Subtract each pair table's two slices at the reference symbols and restore its constant once, shifting the resulting one-site factors and overall phase into the \(u_i\)'s and an external unit scalar. The normalized pair table is now zero whenever one input is a reference symbol. Use the zero vector for a reference and the one-hot vector \(E_i(x)\) indexed by the nonreference symbols of block \(i\) otherwise. Set up a symmetric type matrix \(B\) with the normalized table as the off-diagonal block \(B_{ij}\), its transpose as \(B_{ji}\), and arbitrary diagonal blocks (initially zero). Only distinct-site blocks contribute to the phase. Empty types or ordinary deterministic sites cause no difficulty.

For \(m>1\) choose any prime \(p\mid m\). Construct over \(\mathbb F_p\) an invertible rectangularly indexed minor \(B[I,J]\) of size \(r\), with all \(2r\) type indices from **distinct sites**. Start empty. At each step let \(W\) be the types of sites not used in either \(I\) or \(J\), form
\[
 L_0=B[W,J] B[I,J]^{-1} B[I,W],\qquad M=B[W,W]-L_0,
\tag{1}
\]
and extend by an ordered pair of types at two distinct sites of \(W\) whenever the corresponding \(M\)-entry is nonzero. The block determinant identity gives invertibility. Fix any deterministic extension order. Stop when no pair works or when reaching the screen threshold of Section 2. Both finding an extension and retesting the current Schur expression are polynomial linear algebra; there is no enumeration of sets of sites.

## 2. A long witness certifies every output fiber small

Put witness sites of \(I\) on the left and those of \(J\) on the right of a fixed cut; assign all other sites arbitrarily. For any character of \(G\), inserting that character of the output merely modifies the unary factors and preserves their unit bounds. Split the integrand into left-local and right-local factors times
\(e_m(U^T B_{\rm LR}V)\), where \(U,V\) concatenate the respective one-hot vectors. The standard two Cauchy–Schwarz inequalities give the fourth-power bound
\[
 \left|\mathbb E[\text{integrand}]\right|^4\le M_{1,1},\qquad
 M_{a,b}=\mathbb E e_m(U_a^T B_{\rm LR}V_b),
\]
where \(U_a\) is the sum of \(a\) independent differences \(U-U'\), and \(V_b\) is defined independently on the right. More explicitly the square after the second Cauchy is \(\mathbb E_{V,V'}|\mathbb E_U e_m(U^T B_{\rm LR}(V-V'))|^2\). For fixed \(V_b\) the expectation over \(U_a\) is a \(2a\)-th power of a character mean's modulus. Jensen, then the same observation with the other side fixed, yields \(M_{a,b}\ge M_{1,b}^a\ge M_{1,1}^{ab}\).

Take \(s=m-1\). At any witness site with chosen nonreference type \(a\), the site's \(s\)-difference law contains a uniform line \(\{kE_i(a):k\in\mathbb Z_m\}\) with mixture weight
\[
                       \gamma=m\delta^{2s}.
\]
For each \(0\le k<m\) one specific event has the first \(k\) of the positive replicas use \(a\), the others use the reference, and every negative replica use the reference. Its probability is at least \(\delta^{2s}\). These configurations are disjoint and cover all line values. Witness sites have at least two supported symbols, so \(\delta\le1/2\) whenever \(r>0\); in particular \(\gamma\le1\). The line flags are independent on all \(2r\) witness sites; fix their values and all nonuniform offsets. With \(R\) the mod-\(p\) rank between flagged witness rows and columns, averaging the uniform left line coordinates first enforces affine equations over \(\mathbb Z_m\). Any solution must obey their reduction mod \(p\), whose probability over the flagged independent uniform right line coordinates is at most \(p^{-R}\). Ignore phases of modulus one from fixed offsets. This argument uses the entire \(\mathbb Z_m\) line for orthogonality; a mod-\(p\) nonzero entry is **not** assumed to be a unit over \(\mathbb Z_m\).

The \(k\) flagged rows are independent as rows of \(B[I,J]\) mod \(p\). Choose a basis of \(k\) witness columns against those rows without observing their flags. Retaining the flagged members of that basis lower-bounds \(R\) and gives the conditional bound \(\mathbb E[p^{-R}\mid\text{row flags}]\le(1-\gamma(1-1/p))^k\). Averaging over row flags gives
\[
 \left|\mathbb E[\text{integrand}]\right|^{4s^2}
 \le M_{s,s}\le \big(1-\gamma^2(1-1/p)\big)^r . 
\tag{2}
\]
For a target error \(\eta\) at this stage choose the least \(r_*\ge1\) with the right side at most \(\eta^{4s^2}\). It can be found by exact rational comparison and is \(O_{m_0,\delta}(1+\log(1/\eta))\). If the greedy construction reaches \(r_*\), the zero table is valid: pointwise Fourier inversion expresses a fiber as an average of these twisted means with coefficient magnitudes summing to one. The proof does not enumerate characters, find high-likelihood outputs, or assume the phase law itself is uniform.

## 3. A short witness gives a symmetric low-rank lift and smaller modulus

If the search stops after \(r<r_*\) pairs, every off-diagonal **site block** of (1) satisfies \(B_{ij}=L_{0,ij}\pmod p\). The discrepancy \(L_0-L_0^T\) is therefore block diagonal by site and has rank at most \(2r\), so at most \(2r\) of its site blocks are nonzero. Condition on the actual symbols in these sites and the \(2r\) pivots, at most \(K^{4r}\) branches; average with their original probabilities. Fixed sites affect remaining terms only by unary factors and known translations. On the other sites the restricted \(L_0\) is symmetric of rank at most \(r\); **no** assumption that the original rectangular Schur product was symmetric within blocks was needed.

Choose independent columns \(F\) spanning the restricted \(L_0\) and a left inverse \(H\) over \(\mathbb F_p\). With \(K_0=HL_0H^T\), symmetry gives \(L_0=FK_0F^T\); \(K_0\) is symmetric. Lift \(F,K_0\) to integer representatives (symmetrically for \(K_0\)) and let \(L=FK_0F^T\) modulo \(m\). Every off-site entry of \(B-L\) is divisible by \(p\) in integer representatives, so the true residual is a pair phase modulo \(m/p\) with coefficients \((B-L)/p\bmod m/p\). This is exact also if \(p\) is repeated or if the lift changes the other prime components of \(B\).

For a symbol \(x\) let \(v_i(x)=F^TE_i(x)\) in \(\mathbb Z^{b}\), \(b\le r\). The lift's phase is entirely determined by two additive labels in the fixed-size cyclic group of order \(2m\):
\[
 U=\sum_i v_i(X_i)\pmod{2m},\qquad
 c=\sum_i v_i(X_i)^TK_0v_i(X_i)\pmod{2m}.
\]
The correction is \(e_m((U^TK_0U-c)/2)\). The numerator is even and changing representatives by \(2m\) changes its half by a multiple of \(m\), including for even \(m\). Across distinct symbols of the same site the one-hot vector activates no pair. There are at most \(D=(2m)^{b+1}\) possible auxiliary labels \((U,c)\).

In each conditioned branch, recurse for \(m/p\) with the augmented labels and per-fiber accuracy \(\eta/D\), multiplying the child entries by their known correction phases and summing over \(U,c\). The error at each original output label is at most \(D(\eta/D)\); branch weights sum to one. The remaining symbol laws are unchanged by conditioning other sites, and all \(\delta\) assumptions persist at every depth. Augmented labels need not be functions of the exponent's residue alphabet: the original finite symbols and their laws never changed. This matters when a modulus has repeated prime factors.

When \(m=1\), process symbols by a signed translation dynamic program on the label group. For every site the operator \(\sum_x P_i(x)u_i(x)\,T_{g_i(x)}\) contracts both \(\ell_1\) and \(\ell_\infty\). After each step discard entries of magnitude \(<\eta/(n+1)\) (or at most this amount). Each truncation costs at most \(\eta/(n+1)\) pointwise, the table has \(\ell_1\) norm \(\le1\) and retains at most \((n+1)/\eta\) entries, and translated states outside the table can be regenerated on later steps. Starting from a single unit at label zero yields the required absolute error. No absolute summation over an exponentially large label space occurs.

There are at most \(\Omega(m_0)\) fixed prime descent steps, where \(\Omega\) counts prime factors with multiplicity. At each stage \(D\) and \(K^{4r}\) are powers of \(1/\eta\) with fixed exponents, while \(\log(1/\eta)\) increases by at most a constant factor plus a constant. Therefore the total work, including merging sparse tables and the sum over all recursive calls, is polynomial in \(N,1/\varepsilon\). Exact coefficients lie in a fixed cyclotomic field. There is a common denominator of polynomial bit length (take the product of the input denominators of all site weights and probabilities, once for each input occurrence); leaf table entries and recombined contributions are sums over subsets of words, each using at most one original coefficient at each site. Fixed-phase powers change only the cyclotomic numerator. The logarithm of the number of summands is polynomial, and trimming uses an exact comparison of squared absolute values in fixed-degree real algebraic arithmetic. The result is uniform in the ordinary bit model, not an exact-real simulation assumption.

## 4. Phase-specified free cyclic stabilizer states

Use \(X^a Z^b|x\rangle=e_d(b\cdot x)|x+a\rangle\). A pure stabilizer is given by commuting Weyl generators with phases in \(\langle e_{2d}(1)\rangle\), with no nonidentity scalar in the group. For the stated theorem assume the label submodule \(L\subseteq(\mathbb Z_d)^{2n}\) is free of rank \(n\), and use \(n\) basis generators. If needed a basis is found by elementary primary-component linear algebra and CRT. Specify a support point \(x_0\) and the unit-modulus global phase \(\alpha\) there; a fixed-degree algebraic encoding or polynomial-time dyadic approximation of the product vectors and \(\alpha\) suffices. The overlap magnitude needs no global phase.

For each \(q=p^a\Vert d\), the basis-label matrix modulo \(q\) has independent rows modulo \(p\): otherwise a nonzero relation with at least one unit coefficient modulo \(q\), multiplied by \(p^{a-1}\), would violate freeness. The mod-\(p\) row space is thus Lagrangian. Choose a column basis \(I\) of its \(X\)-block. Row-reduce so \(X\) vanishes on all bottom rows and the upper rows' restriction to \(I\) is invertible. The bottom \(Z\)-rows are orthogonal to all the upper \(X\)-rows by isotropy. If a bottom linear combination vanishes on \(I^c\), this orthogonality forces it to vanish also on \(I\); independence excludes a nonzero combination. Thus taking the \(X\) column on \(I\) and the \(Z\) column on \(I^c\) makes an invertible matrix. This same column selector has unit determinant mod \(q\). When \(d\) is squarefree, \(|L|=d^n\) and isotropic reductions of dimension at most \(n\) give dimension exactly \(n\) at each prime, proving the advertised automatic freeness.

Implement these choices by local cyclic-factor Fourier transforms: at each physical site identify \(\mathbb C^d=\bigotimes_{q=p^a\Vert d}\mathbb C^q\) by CRT of the computational basis and apply the usual positive-sign Fourier matrix to exactly the selected factors. If \(w_q=(d/q)^{-1}\bmod q\), the local character \(e_d(bx)\) factors as \(\prod_q e_q(w_q b_q x_q)\); Fourier therefore sends label \((a_q,b_q)\) to \((-w_q b_q,w_q^{-1}a_q)\) on those factors, with the calculable Weyl ordering scalar. It normalizes the cyclic Weyl group and has constant local size. CRT recombines the resulting \(X\)-block to an invertible matrix over \(\mathbb Z_d\). This is a local transform \(U\) on physical sites, so it preserves the product form of the bra.

The gauged state has full support of equal modulus \(d^{-n/2}\), since its Weyl shifts are onto. Recombine its generators by invertible \(X\) to get \(s_j=e_{2d}(t_j)X^{e_j}Z^{b_j}\). Commutativity gives \(b_i[j]=b_j[i]\bmod d\). Applying \(\prod_j s_j^{x_j}\) to index zero now shows that its amplitudes are
\[
 \alpha' d^{-n/2}\prod_j f_j(x_j)\,
             e_d\!\left(\sum_{i<j} b_i[j]\,x_i x_j\right),
\]
where \(f_j\) includes \(e_{2d}(t_j x_j)\) and the self-term \(e_d(b_j[j]\binom{x_j}{2})\). Use ordinary integer representatives \(0,\ldots,d-1\). This gives the requisite pair/unary form including signs at even \(d\).

There is no inference of \(\alpha'\) from an exponentially small **additive estimate**. Here is an exact phase transfer. Write the old \(X\)-block as shift map \(A\) so that the states \(|x_0+At\rangle\), \(t\in(\mathbb Z_d)^n\), give its affine support. Indeed a nonzero component gives an orbit of all nonzero components by Weyl invariance, and a second orbit would give a second invariant vector by support restriction, contradicting purity. Each amplitude equals \(\alpha|\operatorname{im}A|^{-1/2}\) times \(e_{2d}(P(t))\), where \(P\) is an integer quadratic modulo \(2d\): multiplying Weyls gives bilinear factors, and \(2\binom{t_j}{2}=t_j(t_j-1)\) for repeats. The phase is well-defined as a function of \(x_0+At\) because the state is stabilized, and is unchanged by adding \(d\) to any generator exponent.

The row \(\langle0|U\) is constant positive on the labels with identity-factor coordinates zero and zero otherwise. Consequently \(\langle0|U|\psi\rangle\) equals the sum of \(e_{2d}(P(t))\) over the linear congruences on \(x_0+At\) enforcing those zero coordinates, times the known positive Fourier row normalization, \(\alpha|\operatorname{im}A|^{-1/2}\), and \(1/|\ker A|\). For exact classical reduction, solve the congruences over each primary ring by Smith elimination, giving a particular \(t_*\) plus a linear image \(Tz\) of \(z\in(\mathbb Z_d)^n\) onto the homogeneous solutions with constant multiplicity, and combine by CRT. The congruences with smaller moduli can equivalently be scaled up to the common modulus before elimination. Summing over \(z\in(\mathbb Z_{2d})^n\) gives an additional constant factor \(2^n\) by periodicity. Thus the remaining sum is an ordinary quadratic polynomial exponential sum at fixed modulus \(2d\) on its full residue space, evaluated exactly by [Cai–Chen–Lipton–Lu](https://arxiv.org/abs/1005.2632). Divide by the known multiplicities, multiply by \(d^{n/2}\), and obtain \(\alpha'\) to any specified precision in polynomial bit time. The \(O(n)\) extra precision required by known powers is affordable. The arbitrary external phase \(\alpha\) can instead be multiplied after computing the exact transfer for \(\alpha=1\).

## 5. Product normalization permits a fixed probability cutoff

In the gauged basis, let the \(j\)-th local bra coefficients be \(z_{jx}\), normalized in \(\ell_2\). Their absolute masses normalized into probabilities give prefactor
\[
 C_j=d^{-1/2}\sum_x|z_{jx}|
     = \left(d\sum_x P_j(x)^2\right)^{-1/2}\le1.
\tag{3}
\]
If a positive or zero probability is below \(1/(2d)\), then \(\sum_x(P_j(x)-1/d)^2\ge1/(4d^2)\) and this site's \(C_j\) is bounded away from one. So many such sites already certify a small overlap; else condition all of them, only \(O_d(1+\log(1/\varepsilon))\) many, and apply the robust phase theorem to the others. The conditional factors have modulus at most one, and the measured error is on the normalized overlap scale.

For a literal bit implementation, approximate each transformed local coordinate by a Gaussian rational and shrink the local vector if needed to ensure norm at most one; one may use a fixed rational scale \(1+\kappa\) if the rounding error in vector norm is at most \(\kappa\). The total tensor-product error is at most the sum of local errors by telescoping, since each local norm is at most one. For approximate coefficients \(z_{jx}\), choose rational upper magnitudes \(w_{jx}\ge|z_{jx}|\) with per-site total upward slack at most \(\kappa\). If any \(S_j=\sum_xw_{jx}=0\) the approximate overlap is zero. Otherwise the exact rational laws \(P_j(x)=w_{jx}/S_j\) and weights \(z_{jx}/w_{jx}\) (zero when \(w_{jx}=0\)) give the actual approximate product amplitude. Without dividing by a small local norm, directly
\[
  S_j/\sqrt d
     =\frac{\|w_j\|_2}{\sqrt{d\sum_xP_j(x)^2}}
     \le \frac{1+\kappa}{\sqrt{d\sum_xP_j(x)^2}} .
\]
Thus if \(\kappa\le 1/(4n)\), the total positive prefactor is less than two times the product of the profile factors in (3), and every site with a computed \(P_j(x)<1/(2d)\) gives that same strict loss. Choose an integer cutoff using \(2(1+1/(4d))^{-b/2}\le \varepsilon/4\). Returning zero past the cutoff therefore incurs at most \(\varepsilon/4\) on the approximate product amplitude. Otherwise use the robust theorem with \(\delta=1/(2d)\) after conditioning all bad sites and allow an additive \(\varepsilon/8\) normalized mean error, giving at most \(\varepsilon/4\) after the prefactor. Set the initial \(\kappa\) sufficiently small, e.g. \(\varepsilon/(100(n+1))\) with local error \(\le 3\kappa\); allocate the remainder to computable scalar multiplication and global phase transfer. The rational magnitudes and thresholds use polynomial bit lengths, not a sampling prescription.

A restriction in the gauge step is real. At \(d=p^2\) the one-site stabilizer \(\langle X^p,Z^p\rangle\) fixes the uniform state on multiples of \(p\), and its labels lie in \(p(\mathbb Z_{p^2})^2\), preserved by every local cyclic Clifford. It has no full-support cyclic-Clifford gauge. It is easy by itself; it is not a hardness claim about the nonfree class.

## Context

The exact uniform quadratic sums in [Cai–Chen–Lipton–Lu](https://arxiv.org/abs/1005.2632) and cyclic Weyl calculus of [Hostens–Dehaene–De Moor](https://arxiv.org/abs/quant-ph/0408190) are used as prior ingredients. [Bermejo-Vega and Van den Nest](https://arxiv.org/abs/1210.3637) give the general abelian stabilizer-state normal form and simulation setting. These deal with exact structured quadratic sums or stabilizer/normalizer operations; they do not directly evaluate the present arbitrary independent product weights and arbitrary two-site phase tables to the stated accuracy. For qubit graph-state overlaps, [Matsuo–Fujii–Imoto](https://arxiv.org/abs/1405.2749) connect overlaps to an additive Ising normalization; their finer MBQC scale is not the normalized overlap here. This note's algorithmic step is the robust rank screen plus low-rank symmetric lift and bounded-depth residue descent, rather than a new claim about standard Weyl normal forms or exact Gauss sums.


## Reproduction

On a normal Python 3 interpreter (not optimized mode), run:

~~~sh
python3 verify_robust_modular_pair_fptas.py
~~~

The self-contained checker compares exact weighted residue-and-output histograms from direct enumeration and recursive descent on 110 instances (6,346 words), including nontrivial lifted corrections when a prime repeats and site blocks where the initial Schur matrix is not symmetric. It checks 66 full-modulus line extractions, 768 affine-congruence bounds, 12 signed sparse DP instances, 35,840 CRT/Weyl label cases and 116,424 exact phase recurrence identities. These checks support the finite identities and implementation cases; the accuracy and runtime guarantees are the analytic proof above.
