# Covariance energies as coverage on centered critical flags

For a critical quotient lattice, the entropy fixes a distributive order of coordinate blocks. Under a conditional centering hypothesis, the normalized covariance energy is more rigid than a generic supermodular function: its negative is modular plus a nonnegative weighted coverage function. The coverage spectrum has a canonical support restriction; it is extractable from an explicit rational law without listing the ideals. A converse construction realizes every allowed spectrum, up to a positive scale and modular terms, on an actual integer critical lattice.

## 1. Setup and statements

Let a positive law \(p\) be given on a finite \(S\subset\mathbb Z^d\). Fix \(U\subset\mathbb R^d\) and consider the difference flats \(L\subseteq U\), each spanned by a subset of \(S-S\). Write \(h(L)=H(X\mid\pi_LX)\), where \(\pi_L\) is the affine class label modulo \(L\), and assume \(\lambda=\max_{L\ne0}h(L)/\dim L>0\). Let \(\mathcal C\) be the critical lattice of flats attaining this ratio, together with \(0\). We use the pinned characteristic-zero theorem: this is a finite distributive lattice with genuine subspace meets and joins, and has compatible coordinates indexed by a poset \(P\) of join irreducibles. Its flats are
\[
                  L_I=\bigoplus_{i\in I}E_i
\]
for lower ideals \(I\subseteq P\), with \(w_i=\dim E_i>0\). For example one can take \(E_i\) a complement of the unique lower cover of the join irreducible in that flat. Let \(C\) be the class modulo the greatest critical flat, and choose coordinates \(Y_i\in E_i\) after one fixed translation per \(C\). Thus for the **upper** set \(U_0=P\setminus I\), the quotient \(\pi_{L_I}X\) reveals \((C,Y_{U_0})\). In what follows an upper set never denotes the original ambient \(U\). For an upper set \(A\subseteq P\), set \(\mathscr F_A=\sigma(C,Y_i:i\in A)\), and write \(P_A\) for conditional expectation onto it. The strict upper set of \(i\) is \(U_i=\{j:i<j\}\).

Assume there is such a compatible choice of block coordinates with
\[
                       \mathbb E[Y_i\mid\mathscr F_{U_i}]=0
                           \quad(i\in P).                          \tag{1}
\]
This is a stated hypothesis about the chosen law and coordinates. We do not assert it can always be achieved by a real linear change. Define \(D(L)\) by the mean squared norm of the class covariance whitened by its own flat average; equivalently, if \(\Sigma_c(L)\) is the conditional covariance in one class and \(\Sigma(L)=\mathbb E\Sigma_c(L)\),
\[
             D(L)=\mathbb E\,\operatorname{tr}
                         [(\Sigma(L)^{-1}\Sigma_c(L))^2].
\]
The value at \(0\) is zero. This is invariant under any real coordinate change in the flat and agrees with the intrinsic-lattice energy of the third-order fibre theorem.

For every nonempty upper \(K\subseteq P\), let
\[
             C_K(I)=\mathbf1_{\{I\cap K\ne\varnothing\}} .
\]
An upper set is *principal* if \(K=\uparrow j=\{i:i\ge j\}\) for some \(j\). Call a nonempty \(K\) *allowed* if it has a common strict lower bound, i.e. \(K\subseteq U_i\) for some \(i\in P\). A modular function here means \(\sum_{i\in I}b_i\).

**Theorems.** Under (1), as a function on the lower ideals, \(-D(L_I)\) is modular plus a nonnegative sum of \(C_K(I)\) on allowed nonprincipal upper sets. The coefficients on the nonprincipal sets are unique. Given the explicit rational law, poset, and compatible rational block coordinates, this canonical list can be computed in polynomial bit time without enumerating the ideals. With any added rational modular term, the resulting objective can be minimized over the ideals by one directed minimum cut.

Conversely, for every nonempty finite poset, every positive integer list of block ranks, and every prescribed nonnegative rational list of weights on allowed nonprincipal upper sets, an integer alphabet with centered blocks has exactly that critical lattice and those block ranks. Its energy realizes the prescribed nonprincipal weights up to one positive overall multiplier (modular terms are free). The intrinsic averaged covariance log determinant is modular on the critical lattice, and in unit block ranks it is tied per rank. This is a characterization of the nonprincipal cone up to scale, not a claim to realize a prescribed modular part, and not a polynomial-transformation claim in terms of a succinct poset representation.

## 2. The conditional projections and the coverage formula

For two upper sets \(A,B\), the Shannon equality of the corresponding critical square says
\[
 (C,Y_A)\ \perp\ (C,Y_B)\ \mid\ (C,Y_{A\cap B}).
\]
The statement means conditional independence of the two exclusive sets of blocks given the common label. Indeed the two revealed sets are the two complementary upper sets, their common revelation is for the join of their hidden ideals, and the pair jointly reveals their union. Expanding the entropy defect gives the corresponding conditional mutual information. Therefore if \(f\) is \(\mathscr F_B\)-measurable, \(P_A f=P_{A\cap B}f\). Applying this to \(P_Bg\) and using the tower property proves
\[
                    P_AP_B=P_{A\cap B}.                            \tag{2}
\]
Thus all these orthogonal projections commute. Their joint eigenspaces in the finite real Hilbert space \(L^2(p)\) are indexed by upper sets \(K\): on the \(K\) space \(P_A\) has eigenvalue \(\mathbf1_{\{K\subseteq A\}}\). To see this, the upper sets with eigenvalue one form a nonempty upward closed family, since \(P_P=I\), and (2) makes it closed under intersection. Its least member is the **intersection** of its members and generates a principal filter of upper sets under inclusion. Denote the orthogonal projector onto this eigenspace by \(Q_K\), with zero understood if it is absent. This includes \(K=\varnothing\), the common \(C\)-measurable component. On matrix-valued functions use these projections entrywise.

For \(i\) put \(G_i=\mathbb E[Y_iY_i^{\mathsf T}\mid\mathscr F_{U_i}]\), \(\Sigma_i=\mathbb EG_i\). To compute the covariance on \(L_I\), order \(P\) with every strict upper element before its lower ones, putting the revealed upper set \(A=P\setminus I\) first. This is possible because it is upper. The prefix set \(A_i\) preceding \(i\) is upper, and \(A_i\cap(\{i\}\cup U_i)=U_i\). The same square independence says the conditional law of \(Y_i\) given \(\mathscr F_{A_i}\) is its law given \(\mathscr F_{U_i}\). Thus in the unresolved portion, the later of any pair has conditional mean zero even conditioned on the preceding blocks and on the revelation. This proves that the within-class cross covariances of different unresolved blocks vanish. The \(i\)-th diagonal conditional covariance is exactly \(P_A G_i\), by the same conditional law and the tower property. The average is \(\Sigma_i\), independent of \(I\) when \(i\in I\). It is nonsingular, since the total covariance in the greatest critical flat is nonsingular, and its block decomposition now has no cross blocks.

For symmetric matrix-valued functions define
\[
 \|G\|_i^2=\mathbb E\,\operatorname{tr}(\Sigma_i^{-1}G\,\Sigma_i^{-1}G),
 \qquad b_{i,K}=\|Q_KG_i\|_i^2\ge0 .
\]
This is the Frobenius \(L^2\) norm after a fixed whitening. Because \(G_i=P_{U_i}G_i\), only \(K\subseteq U_i\) can contribute. The \(Q_K\)'s remain orthogonal in the matrix norm, giving
\[
 \begin{split}
 D(L_I)&=\sum_{i\in I}\|P_A G_i\|_i^2\\
       &=\sum_{i}\sum_{K\subseteq U_i}
                   b_{i,K}\,\mathbf1_{\{i\in I,\ I\cap K=\varnothing\}}.
 \end{split}                                                       \tag{3}
\]
If \(K\subseteq U_i\) and \(I\) is an ideal, \(I\cap K\ne\varnothing\) implies \(i\in I\). Therefore the indicator in (3) is \(\mathbf1_{\{i\in I\}}-C_K(I)\), taking \(C_\varnothing=0\). This proves the asserted sign: \(-D\) is modular **plus** coverage. For \(K=\uparrow j\), \(C_K(I)=\mathbf1_{\{j\in I\}}\), already modular.

For uniqueness, nonempty upper sets are in bijection by complement with proper lower ideals \(L\). The functions \(I\mapsto \mathbf1_{\{I\subseteq L\}}\), with \(L\) any ideal, form the columns of the invertible zeta matrix (triangular in any linear extension of the ideal ordering). Replacing each proper-ideal column by the column \(1-\mathbf1_{\{I\subseteq L\}}\) is an invertible column change if the all-one column for \(L=P\) is retained. The new nonempty-upper columns vanish at \(I=\varnothing\), so they form a basis of the zero-normalized functions. The modular subspace is exactly the span of the principal columns. Thus the nonprincipal coefficients of \(-D\) are canonical, and the support restriction follows from (3). For instance on a Boolean interval of ideals the higher mixed differences of \(D\) of order \(r\ge2\) have sign \((-1)^r\) (or are zero), since each nonmodular term is negative coverage. This is stronger than square supermodularity.

The argument up to here only uses the block model, conditional independence of all upper-set revelations over their intersections, and (1). A critical lattice is a source of these conditions; the projection and energy arguments do not require that the coordinates be integral.

## 3. Polynomial extraction and minimum cut

Assume that the explicit finite support and probabilities, the poset, and the compatible rational block coordinates are supplied. The claim here is not to find the critical lattice from the alphabet alone. Put \(s=|S|\). The upper sets \(P\setminus\downarrow j\), \(j\in P\), generate all upper sets by intersection:
\[
              A=\bigcap_{j\notin A}(P\setminus\downarrow j).
\]
If \(i\in A\) and \(i\le j\), upperness forces \(j\in A\); if \(i\notin A\) its own factor removes it. By (2) all \(P_A\) are products of these at most \(|P|\) generating projections. The generator matrices are obtained by conditional averaging within explicit classes. Their entries are rational and polynomial-bit: a conditional weight is a supplied probability divided by a sum of at most \(s\) supplied probabilities. All matrices are self-adjoint for the same positive diagonal weight matrix \(\operatorname{diag}p(x)\).

Split the ambient space successively into \(0\)- and \(1\)-eigenspaces of each generator, discarding zero pieces. At each stage the nonzero pieces are mutually orthogonal and there are at most \(s\). The bases need not be computed from iterated matrix products: for each surviving bit specification, stack the original rational constraints \(P_{P\setminus\downarrow j}v=e_j v\), where \(e_j\) is the specified bit, and solve a single homogeneous rational system. There are at most \(2s|P|\) such tests. Rational Gaussian elimination has polynomial bit complexity with outputs of polynomial bit length, by clearing denominators and bounding minors of the original matrices; dimensions are polynomial in \(s,|P|\). At the final step, a signature's minimal upper set \(K\) is exactly the set of indices with bit zero. Indeed \(K\subseteq P\setminus\downarrow j\) holds precisely when \(j\notin K\), since \(K\) is upper. This also proves that the computed sets are upper without testing any other ideals.

If a basis of an eigenspace has matrix \(B\), its orthogonal projector in the weighted space is
\[
        B(B^{\mathsf T}\operatorname{diag}(p)B)^{-1}
                                           B^{\mathsf T}\operatorname{diag}(p).
\]
The basis is of full column rank, so the inverse exists. This computes \(Q_KG_i\) rationally; compute \(\Sigma_i\) and the trace in (3) in the supplied rational block coordinates, not by a whitening square root. The inputs to these inverses have polynomial bits, and only a fixed sequence of rational matrix operations follows the eigenspace computations. Thus all weights and the resulting modular terms are rational and polynomial-bit, with at most \(s\) nonzero \(K\)'s before aggregation and at most \(s|P|\) pairs. This is an exact algorithm on the stated explicit data.

For minimizing \(-D\) plus any supplied rational modular function, put each selected element \(j\in I\) on the source side of a directed cut. For each cover \(i<j\) put a prohibitive arc \(j\to i\) enforcing lower closure. For each coverage coefficient \(w_K\) put a node \(z_K\), arcs \(j\to z_K\) of prohibitive capacity for \(j\in K\), and an arc \(z_K\to t\) of capacity \(w_K\). Optimizing over \(z_K\) adds exactly \(w_K C_K(I)\). Put modular coefficient \(m_j\) on \(j\to t\) if nonnegative and magnitude \(-m_j\) on \(s_0\to j\) otherwise, using a source \(s_0\) distinct from the support size \(s\); the latter contributes only the known additive constant \(-m_j\) in addition to \(m_j\mathbf1_{\{j\in I\}}\). Use a single prohibitive capacity exceeding the sum of all finite costs (not including the prohibitive arcs); it suffices since a feasible cut exists, e.g. select no variables. Standard rational-capacity flow then gives the minimizer in polynomial bit time. This is a representation of the rational modular-plus-energy objective; no exact bit-time claim is made here for arbitrary transcendental modular terms.

## 4. Exact integer realization

Fix a nonempty finite poset \(P\) and positive block ranks \(w_i\). In block \(i\) take a uniform centered integral alphabet \(T_i\) with \(N_i=2^{w_i}\) letters whose proper nonzero directional entropy density is strictly below \(\log2\). For \(w_i=1\) take \(\{-1,1\}\). For higher rank start with the moment-curve alphabet of the pinned weighted realization theorem, using parameters \(2N_i^2j+j^2\) for \(0\le j<N_i\), then multiply by \(N_i\) and subtract the vector sum to put its mean at zero integrally. This affine change preserves the earlier entropy bounds: in proper dimension \(r\ge2\) a slice has at most \(r+1<2^r\) letters, while in dimension one at most one two-letter class occurs for each direction, because distinct secants are not parallel. The full dimension has entropy \(w_i\log2\). Write \(\eta_i\) for the independent uniform block letters and choose, in each block, a balanced \(\{-1,1\}\)-valued mark \(b_i(\eta_i)\), possible since \(N_i\) is even.

Let \(N=\operatorname{lcm}_iN_i\) and use positive integers
\[
 u=3N+1,\qquad v=N,\qquad k=u^2-v^2,\quad l=2uv,\quad c=u^2+v^2 .
\]
Then \(k>l>0\), \(k^2+l^2=c^2\), and \(k+l,k-l,c,1\) all are \(1\bmod N\). Introduce a finite coarse class coordinate \(C\), independent of the latent blocks. In one sentinel class of mass \(1/2\) all scales are one. In all other classes the default scale is \(c\). A special class has one selected block \(i\) and one nonempty subset \(K\subseteq U_i\), and gives that block the scale
\[
             s_i=k+l\prod_{j\in K}b_j(\eta_j)
\]
instead of \(c\), leaving the others at \(c\). The actual block coordinates are \(X_i=s_i\eta_i\) with the scales of their respective classes. Add one special class of positive probability for each desired nonzero coefficient, choosing a common strict lower bound \(i\) for the allowed nonprincipal \(K\). Also add one special class of positive probability for every poset cover \(i<j\), with marked block \(i\) and \(K=\{j\}\). These latter states enforce exactness of the leading-critical lattice; they will only change modular energy terms. A remaining constant-scale class absorbs spare mass. All class tags are distinct integers in a separate fixed coordinate, and \(U\) is the span of all the latent block coordinate axes, excluding the class coordinate.

### 4.1. No unintended critical flats

Order all strict upper elements before each block. Each scale depends only on earlier latent letters. Within a class the conversion \((\eta_i)\mapsto(X_i)\) is bijective onto the support, with prefixes inverted by successive division by known scales. This shows every lower ideal flat \(L_I\) is critical with density \(\log2\): its revealed upper-set blocks determine exactly the underlying letters for those blocks, so the hidden entropy is \(\sum_{i\in I}w_i\log2\). Every such flat is generated by sentinel differences. Centering holds because the scale of block \(i\) is a function of its strict upper block labels, and its own centered letter is independent of them.

For any difference flat \(L\subseteq U\), not assumed coordinate, use prefix rank increments \(r_i\) of the projection of \(L\) onto the ordered blocks. The allowed translates in block \(i\) at fixed quotient and prefix have directions in a space \(B_i\) of dimension \(r_i\), namely the block-\(i\) projection of the prefix kernel. Since the scale is then known, the quotient of the latent letter \(\eta_i\) modulo \(B_i\) is determined by that data. The chain rule and the block alphabet bound give \(h(L)\le\sum_i r_i\log2=(\dim L)\log2\), with strict inequality if any \(0<r_i<w_i\). At a critical \(L\), call blocks of full increment pivots. Equality in each corresponding chain-rule bound forces the full uniform latent block conditional on any supported quotient and prefix; at nonpivots the next block is forced by prefix and quotient. Thus in each nonempty \(L\)-coset within a coarse class, every combination of pivot latent symbols is realized, by successive extension.

At a nonpivot \(i\), on the subspace \(L\) the \(i\)-coordinate is a fixed linear function \(\ell_i\) of the preceding coordinates because its prefix kernel projects to zero in that block. Extend \(\ell_i\) to the full prefix, so \(X_i-\ell_i(X_{<i})\) is a function of the \(L\)-quotient. The suffix space starting at \(i\), in this upper-first order, is a coordinate ideal space \(W\), hence critical. Its quotient reveals \(C,X_{<i}\). The critical-square entropy equality implies the conditional law of \(X_i-\ell_i(X_{<i})\) given this prefix is constant over all prefixes with the same \((L+W)\)-quotient. Conditional on the prefix that law's support is the full alphabet \(T_i\) scaled by its current positive scale and translated by \(-\ell_i(X_{<i})\). Equality of finite non-singleton dilates forces the same scale by diameter and the same translation by finiteness. All prefixes within one \(L\)-coset have the same join quotient, so \(X_i\) is constant on that coset. This holds for every nonpivot in every coarse class.

If the pivots were not an ideal, some cover \(i<j\) would have \(i\) a nonpivot and \(j\) a pivot. In the special class for that cover, the block \(i\) scale switches between \(k+l\) and \(k-l\) as the mark of block \(j\) varies. Both marks occur within every nonempty \(L\)-coset of this class by the pivot-combination conclusion, contradicting constancy of the scale. Hence the pivot set is an ideal. The constancy of all nonpivot coordinates on each coset implies every alphabet difference in \(L\) vanishes outside the pivot blocks, and these differences span \(L\). Comparing dimensions shows \(L\) equals their coordinate ideal. This excludes every other critical flat, including oblique ones.

### 4.2. Intrinsic covariance and prescribed coverage

Let \(\Lambda_i^0\) be the lattice generated by differences of \(T_i\). The mean-zero condition gives \(N_i\eta_i\in\Lambda_i^0\) for each latent letter, by summing its differences to all letters. All scales are \(1\bmod N_i\). Thus \(s_i\eta_i-\eta_i\in\Lambda_i^0\), and every difference in an ideal lies in the direct sum of its \(\Lambda_i^0\)'s. Conversely, the sentinel class generates every one of these block lattices separately. Therefore \(\Lambda_{L_I}=\bigoplus_{i\in I}\Lambda_i^0\).

Set \(\nu=(1+c^2)/2\), the mean squared scale of every block: each nonsentinel class has mean squared scale \(c^2\), since \(s_i^2=c^2+2kl\prod_{j\in K}b_j(\eta_j)\) in its one special block. By the block covariance calculation, the average in any ideal has blocks \(\nu\Sigma^0_i\), using the unscaled block covariance \(\Sigma_i^0\) in its intrinsic coordinates. The direct lattice sum proves
\[
             \gamma(L_I)=\sum_{i\in I}\tfrac12\log\det(\nu\Sigma_i^0).
\]
In all unit ranks \(\Sigma_i^0=1/4\) since the intrinsic step is two, giving exactly the per-rank tie.

For a fixed nonsentinel special class \((i,K)\), conditioning on an upper revelation \(A\) is the same as conditioning on the revealed latent letters there, since the scales are invertible in that order. The product of balanced independent marks has conditional mean zero unless all members of \(K\) are revealed, when it equals that observed product. Upon averaging its square and the base term, the class's only extra energy contribution is
\[
      \Pr(C)\, w_i (2kl)^2\nu^{-2}
                        \mathbf1_{\{i\in I,\ I\cap K=\varnothing\}}.
\]
The linear cross term with the constant has mean zero. The constant terms of all classes contribute only a modular function. For an upper set \(K\), this contributes to the canonical nonprincipal weight of \(-D\) exactly \(\Pr(C) w_i(2kl)^2/\nu^2\). In a cover enforcer \(K=\{j\}\), the coverage condition is just \(\mathbf1_{\{j\in I\}}\), hence modular (equivalently its upward closure is principal). Therefore the added cover states have no effect on the prescribed nonprincipal spectrum.

Given nonnegative rational target weights \(d_K\), discard zeros and choose a common positive rational \(\rho\) sufficiently small that the target-state probabilities \(\rho d_K\,\nu^2/[w_i(2kl)^2]\) sum to at most \(1/8\). Choose cover-state probabilities positive summing to at most \(1/8\). The sentinel mass remains \(1/2\), and the constant-scale class takes the positive remainder. This realizes exactly weights \(\rho d_K\) on the allowed nonprincipal sets, with rational full-support law and with the prescribed ranks. Its alphabet has one conditional product of the \(2^{w_i}\) block sizes per coarse state; the construction makes no claim that this explicit support is polynomial in the sum of the ranks. An empty list of target weights causes no problem. This completes the converse.

The result is about centered critical laws and a covariance energy, not a claim that every critical score without (1) is graph-representable. The geometric lattice and the center condition are hypotheses for the extraction algorithm; the inverse construction ensures them and is not needed to run that algorithm.
