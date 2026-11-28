# A simultaneous covariance normal form on critical quotient lattices

For a law on a finite integer alphabet, consider the flats where conditional entropy per hidden dimension is greatest. In characteristic zero these flats form a distributive lattice. Even when the coordinates are not conditionally centered, the mean conditional covariance on **every** critical flat has a common positive-semidefinite normal form. There is one diagonal innovation covariance and a list of matrix increments. An increment becomes active precisely when an ideal hits its specified upper set. A single rational triangular change of basis works for all ideals. The support restriction on the matrix increments is exact: all allowed rational positive-semidefinite lists occur, at their specified values, for integer alphabets with the exact specified critical lattice and block ranks.

## 1. Setting and the normal form

Let \(p>0\) be a full-support law on a finite alphabet \(S\subseteq\mathbb Z^d\), and let \(X\) have that law. Fix a nonzero difference flat \(U\), where a difference flat is the span of a subset of \(S-S\). Put \(h(L)=H(X\mid\pi_L X)\), with \(\pi_L X\) the affine class modulo \(L\), and suppose the maximum ratio \(\lambda=h(L)/\dim L\) among nonzero difference flats \(L\subseteq U\) is positive. Use the pinned characteristic-zero result that the flats with \(h(L)=\lambda\dim L\), including zero, form a distributive lattice with genuine subspace meet and join. There are compatible rational block coordinates, with the lattice indexed by lower ideals \(I\) of a nonempty poset \(P\):
\[
                        L_I=\bigoplus_{i\in I} E_i.
\]
In each coarse class \(C=\pi_{L_P}X\), translate by one of its letters and let \(Y=(Y_i)\) be the resulting block coordinates. For any upper set \(A\), put \(\mathscr F_A=\sigma(C,Y_A)\). Write \(U_i=\{j:i<j\}\), \(\uparrow i=U_i\cup\{i\}\), and \(P_A f=\mathbb E[f\mid\mathscr F_A]\). We use the coordinates on \(L_I\) induced from the common block basis. Write \(\Gamma(I)\) for the average conditional covariance on \(L_I\) in these coordinates. No conditional centering hypothesis is needed.

For each nonempty upper set \(K\subseteq P\), define the common strict lower ideal and the hit indicator
\[
 J_K=\{i: K\subseteq U_i\},\qquad
 H_K(I)=\mathbf1_{\{I\cap K\ne\varnothing\}}.
\]
A matrix supported on \(J_K\) has zero rows and columns outside \(\bigoplus_{i\in J_K}E_i\). When \(H_K(I)=1\), lower closure gives \(J_K\subseteq I\).

**Normal form.** There is a block unitriangular map \(S_0\) preserving every ideal flat. It is rational if the law and initial coordinates are rational. The map is constant across classes. There are positive definite block matrices \(B_i\) and positive-semidefinite full matrices \(M_K\) supported on \(J_K\) such that
\[
 S_{0,I}\Gamma(I)S_{0,I}^{\mathsf T}
       = B|_I+\left.\sum_K H_K(I)M_K\right|_I,
             \qquad B=\bigoplus_{i\in P}B_i .                      \tag{1}
\]
Here \(S_{0,I}\) is the restriction of \(S_0\) to \(L_I\), with determinant one. Zero matrices can be omitted. The construction below gives a canonically determined tuple \((B_i,M_K)\) up to blockwise congruence under any change of compatible block coordinates. For an explicit rational law with supplied compatible critical coordinates, the tuple and \(S_0\) are computable in polynomial bit time without enumerating the ideals or all upper sets.

**Realization.** Fix any nonempty finite poset and any positive integer block ranks. On the resulting common block coordinate space, prescribe an arbitrary list of rational positive-semidefinite \(M_K\) obeying the support rule. A finite integer alphabet and a full-support rational law realize the same \(M_K\), not merely a positive scaling, with exactly the specified critical lattice and ranks. The diagonal \(B\) and all intrinsic lattices in this construction can be chosen once from the poset and ranks independently of the prescribed \(M_K\). This does not say that every prescribed \(B\) is realizable with the same integer alphabet, nor that the explicit alphabet has polynomial size in the ranks.

## 2. Orthogonal interactions and a common triangular normalization

The critical entropy square yields conditional independence of the extra revealed coordinates in two upper sets \(A,A'\), given \(\mathscr F_{A\cap A'}\). This is the equality case of the conditional mutual information identity for the four critical flats; the conditioning, two labels, and joint label reveal respectively the intersection, each set, and the union of the revealed coordinates. Consequently the conditional expectation projections satisfy
\[
                        P_A P_{A'}=P_{A\cap A'}.
\]
They are self-adjoint for the same weighted \(L^2(p)\) inner product. Simultaneously diagonalize these commuting projections: each signature with eigenvalue one on some \(P_A\) is itself closed upward and under intersection, hence has one least eligible upper set \(K\). There is at least one because \(P_P=1\) on \(L^2(p)\). Let \(Q_K\) be the orthogonal projection onto this signature subspace (zero if absent). Then \(P_A=\sum_{K\subseteq A}Q_K\), and \(Q_\varnothing=P_\varnothing=\mathbb E[\cdot\mid C]\). These act entrywise on vector-valued random variables.

Replace \(Y\) by \(\bar Y=Y-P_\varnothing Y\), a translation constant on each coarse class. Its projections for block \(i\) can occur only at \(K\subseteq \uparrow i\), because that block is \(\mathscr F_{\uparrow i}\)-measurable. The only such set containing \(i\) is \(\uparrow i\) itself. Define
\[
 Z_i=Q_{\uparrow i}\bar Y_i=Y_i-P_{U_i}Y_i,\qquad
 B_i=\mathbb E[Z_iZ_i^{\mathsf T}].
\]
The \(Z_i\) are mutually orthogonal in the sense of all coordinate Gram entries. The blocks \(B_i\) are positive definite: \(\Gamma(P\setminus U_i)\) is positive definite because the positive-law within-class differences generate that flat, and \(B_i\) is its \(i\)-th principal block.

Put
\[
            L_{ij}=\mathbb E[\bar Y_i Z_j^{\mathsf T}]B_j^{-1}.
\]
Only \(j\ge i\) can give nonzero \(L_{ij}\), because the signature \(\uparrow j\) must be contained in \(\uparrow i\). The diagonal is the identity. Thus \(L\) and \(S_0=L^{-1}\) are block unitriangular with the same support rule (use powers of the strictly triangular part); they preserve every \(L_I\). Set \(W=S_0\bar Y\) and \(R=W-Z\). By construction all coordinates of \(R\) are orthogonal to all coordinates of \(Z\). Also \(W_i\) remains \(\mathscr F_{\uparrow i}\)-measurable, and its \(\uparrow i\) projection remains \(Z_i\), because the other \(\bar Y_j\) used in \(W_i\) have \(j>i\). Thus \(R_i\) has only nonempty upper signatures \(K\subseteq U_i\). Define
\[
                         M_K=\mathbb E[(Q_KR)(Q_KR)^{\mathsf T}].
\]
It is positive semidefinite and has the required support. The mean conditional covariance of \(W\) for revelation \(A=P\setminus I\) is the Gram matrix of \((1-P_A)W\), restricted to \(I\). The surviving innovations are precisely the \(Z_i\) with \(i\in I\); the surviving remainder signatures are exactly \(K\nsubseteq A\). Cross terms vanish by orthogonality, including a residual and an innovation belonging to the same signature. Since \(S_0\) preserves \(L_I\), changing from \(Y\) to \(W\) inside each such class changes the residual by exactly \(S_{0,I}\), giving (1).

For the covariance tuple's invariance, make any other compatible block coordinate choice. It is a linear change \(T\) preserving all ideal flats and may add a translation depending on \(C\). The linear part has blocks \(T_{ij}=0\) unless \(i\le j\) (apply preservation to the principal ideal \(\downarrow j\)); its diagonal part \(T_0\) is invertible. The sigma fields do not change, since on an upper collection the transformation and its inverse use only those blocks. Coarse centering removes the translations. Thus \(Z'=T_0 Z\), \(L'=TLT_0^{-1}\), and \(W'=T_0 W\). It follows that \(B'=T_0BT_0^{\mathsf T}\) and \(M'_K=T_0 M_K T_0^{\mathsf T}\). The normalized relative determinant formula below is consequently independent of these choices.

For the bit bound let \(n=|S|\). In the value coordinates \(\mathbb Q^n\), each conditional expectation matrix is rational: its entries are zero or \(p(y)\) divided by the mass of the corresponding observed class. Use just the \(|P|\) matrices \(P_{P\setminus\downarrow j}\); all \(P_A\) are products of these for \(j\notin A\), because \(A\) is the corresponding intersection. To split the signatures, maintain the nonzero solution spaces of the tested eigenvalue equations; append a generator's original rational equations twice, for signs \(0,1\), keeping only nonzero spaces. There are at most \(n\) live signatures after each generator, and a signature \(K\) recovers precisely as the indices on which the eigenvalue is zero. Compute rational kernel bases from the stacked original equations. For basis matrix \(V\) and diagonal mass matrix \(D_p\), the rational projector is \(V(V^{\mathsf T}D_p V)^{-1}V^{\mathsf T}D_p\). All listed quantities then use a fixed number of layers of products and rational inverses with dimensions bounded by the explicit input size. Clearing denominators and using minor bounds at each layer proves polynomial bit length. The signature ranks also satisfy
\[
           \sum_K\operatorname{rank}M_K\le n-\#\{C\}-\dim L_P:
\]
the image spans of the remainder coordinates in their different signatures are orthogonal, and together orthogonal to all coarse functions and the full set of independent \(Z\)-coordinate functions.

## 3. Intrinsic determinants and their exact square defect

Let \(\Lambda_I=\langle (S-S)\cap L_I\rangle_{\mathbb Z}\) denote the within-class difference lattice and let \(v_I\) be its covolume using the common product-coordinate measures. Take the rank-zero covolume and determinant to be one. The intrinsic log determinant in the normalization with \(1/2\) is
\[
 \gamma(I)=\tfrac12\log\det\Gamma(I)-\log v_I
   =\tfrac12\sum_{i\in I}\log\det B_i-\log v_I+\tfrac12 g(I),
 \qquad
 g(I)=\log\frac{\det(B+\sum_K H_K(I)M_K)}{\det B}.                  \tag{2}
\]
The determinant of \(S_{0,I}\) is one. In the final expression the unused blocks factor out, since each activated \(M_K\) is supported on \(I\). Thus \(g\) is invariant under compatible block changes, not just the value of an arbitrary fixed-basis determinant.

Let \(I,I'\) be two ideals. Form the lists of atom labels hit by the two ideals and their intersection. Let \(M\) be \(B\) plus the atoms hit by \(I\cap I'\). Let \(C_*\) be the sum of those hit by both \(I,I'\) but not \(I\cap I'\), and \(A_*,B_*\) be the sums hit exclusively by \(I,I'\), respectively. They are positive semidefinite and the union hits precisely the union of the two lists. For \(N\) positive definite and \(A_*,B_*\) positive semidefinite define
\[
 \mathcal J_N(A_*,B_*)=\log\det(N+A_*)+\log\det(N+B_*)
               -\log\det N-\log\det(N+A_*+B_*).
\]
Substitution in (2) shows that the square defect of \(g\) is
\[
 \log\frac{\det(M+C_*)}{\det M}
                  +\mathcal J_{M+C_*}(A_*,B_*).                   \tag{3}
\]
The first term is nonnegative, vanishing exactly for \(C_*=0\). For the second term, integrate the difference of the two marginal derivatives of \(\log\det\) in the \(A_*\) direction, with and without the extra \(B_*\). Inversion reverses positive definiteness order, so each derivative difference is nonnegative. Vanishing of the integral forces it to be zero in particular at the starting point \(N\). The identity
\[
 N^{-1}-(N+B_*)^{-1}
 =N^{-1}B_*^{1/2}(1+B_*^{1/2}N^{-1}B_*^{1/2})^{-1} B_*^{1/2}N^{-1}
\]
then says precisely \(A_*^{1/2}N^{-1}B_*^{1/2}=0\), equivalent to \(A_*N^{-1}B_*=0\). Conversely this condition makes the two \(N\)-whitened increments act on orthogonal subspaces, and the determinant ratio is one. Hence (3) is an exact nonnegative two-term defect with an exact matrix equality test.

For the intrinsic square, put \(V=L_I\), \(V'=L_{I'}\), \(J=V+V'\), \(F=V\cap V'\). Conditional independence gives rectangular support of the two quotient labels within every common class. Splitting each within-\(J\) difference at an actual intermediate letter with the crossed label yields \(\Lambda_J=\Lambda_V+\Lambda_{V'}\). In compatible product-coordinate measures, the covolumes of the sum and intersection of these two lattices multiply to the product of their covolumes. For example, project separately to the two disjoint complement coordinates of \(F\); the projection determinants factor out by lifting a basis and adjoining the kernel basis, leaving the ordinary full-dimensional sum/intersection determinant identity on \(F\). Since \(\Lambda_F\subseteq\Lambda_V\cap\Lambda_{V'}\), this gives
\[
 \frac{v_{I\cup I'}\,v_{I\cap I'}}{v_Iv_{I'}}
               =[\Lambda_V\cap\Lambda_{V'}:\Lambda_F].
\]
Thus the intrinsic defect of \(\gamma\) is log of this index plus one half of (3). This recovers and reorganizes the previous local indexed determinant inequality on critical squares; the advance here is the one simultaneous matrix tuple with a realizable support rule.

There are two inexpensive global consequences. First, if \(M_K\ne0\) for a nonprincipal \(K\), choose two distinct minimal elements \(i,j\) of \(K\). In the square obtained by adding \(i\) and \(j\) separately to \((\downarrow i\cup\downarrow j)\setminus\{i,j\}\), the atom contributes to \(C_*\) and forces a strict geometric defect. Second, modularity of the geometric function \(g\) on the whole ideal lattice is decidable with just two marginal tests per element: compare the marginal of adding \(i\) at its smallest permitted base \(\downarrow i\setminus\{i\}\) and largest permitted base \(P\setminus\uparrow i\). Both are ideals. By submodularity, every other permissible marginal lies between these. If all endpoint marginals agree, any upper-compatible addition order for the elements of an ideal (predecessors before successors) telescopes \(g\) to the sum of its constant element marginals. The converse follows immediately from modularity. This test uses determinant ratios of rational matrices, no logarithmic equality decisions. The same endpoint trick applies to the intrinsic \(\gamma\) itself, which is also submodular; in that case some nongeometric index defect can persist.

An exact bit-complexity consequence for additive costs of the correct form is available, and does not require a new submodular minimization algorithm. Given positive rational \(q_i\), one can minimize
\[
                   f(I)=\gamma(I)+\tfrac12\sum_{i\in I}\log q_i
\]
over all ideals in polynomial bit time from the explicit rational representation. Every value is \(\tfrac12\log r_I\) for a positive rational \(r_I\) of uniformly polynomial bit length, say at most \(b\). Indeed all coordinates and law entries have bounded input denominators, the within-class lists have polynomial size, a lattice basis follows by rational denominator clearing and integer Hermite normal form, and covariance determinants and covolumes have the corresponding minor bounds. The geometric version with \(\tfrac12g\) also has this property. If two such values differ, their gap is at least \(2^{-4b-2}\): the rationals differ by at least \(2^{-2b}\), and the derivative of \(\tfrac12\log\) is bounded below on the interval by \(2^{-b-1}\). Use a dyadic \(\epsilon>0\) with \((|P|^2+1)\epsilon\) much smaller than this gap. Compute a dyadic approximation to \(f(I)\) within \(\epsilon/4\), and subtract \(\epsilon |I|^2\). For incomparable ideals the latter produces a positive submodular square defect at least \(2\epsilon\); approximation can lose at most \(\epsilon\). Comparable pairs have zero square by identity for any function. This produces an exact dyadic submodular oracle and preserves all strict objective comparisons. Logarithms can be approximated to the needed precision by scaling to \([1,2]\) and using the convergent series for \(\log x\) in \((x-1)/(x+1)\), together with the same series for \(\log 2\).

For completeness the usual reduction to a Boolean ground set in this case is explicit. For the resulting dyadic function \(\tilde f\), add \(a|I|\) for a rational \(a\ge0\) greater than twice a uniform magnitude bound; the result \(F\) is increasing under inclusion and still submodular. For any subset \(T\subseteq P\) put \(G(T)=F(\downarrow T)-a|T|\). Taking downward closure commutes with union, and the closure of the intersection lies in the intersection of the closures. With monotonicity and submodularity of \(F\), this proves Boolean submodularity of \(G\). Replacing \(T\) by its closure can only decrease \(G\), and on ideals it equals \(\tilde f\). Apply standard oracle polynomial-time submodular minimization (multiply by the fixed dyadic denominator if an integral oracle is used); the closure of an optimum minimizes \(f\). There is no claim here for arbitrary transcendental comparisons or that this algorithm finds the critical representation itself.

## 4. Exact integer realization

Let the ranks \(w_i\ge1\) and the nonempty finite poset \(P\) be fixed. In block \(i\) choose a centered integral alphabet \(T_i\) with \(N_i=2^{w_i}\) equiprobable symbols of full affine rank. We also require its entropy in directions of any proper nonzero rank \(b<w_i\) to be strictly less than \(b\log2\). As in the pinned characteristic-zero realization, rank one uses \(\{-1,1\}\); higher ranks use the integer moment curve at \(t_j=2N_i^2j+j^2\), for \(0\le j<N_i\), then multiply the coordinates by \(N_i\) and subtract their sum to center. A \(b\)-flat meets the original curve in at most \(b+1\) points by Vandermonde independence. This gives the strict bound for \(b\ge2\). For \(b=1\), in a higher-rank block distinct pairs have distinct slopes in the first two coordinates: \(t_j+t_k\) determines \(j+k\) and then \(j^2+k^2\), and hence the unordered pair. Thus for a given direction at most one two-letter class occurs, and at least one singleton, giving strict average entropy. Write \(\eta_i\) for the independent uniform block letters. Choose one balanced mark \(b_i(\eta_i)\in\{-1,1\}\) on each even block alphabet.

Let \(\Lambda_i^0\) be the full-rank difference lattice of \(T_i\) in its integer coordinates. Every \(N_i\eta_i\) lies in \(\Lambda_i^0\), since its expression is the sum of differences to all other letters. Take \(N\) a common multiple of the \(N_i\), \(u=3N+1\), \(v=N\), \(k=u^2-v^2\), \(l=2uv\), and \(c=u^2+v^2\). Then
\[
           k>l>0,\quad k^2+l^2=c^2,\quad k\pm l,\ c\equiv1\bmod N .
\]
Our integer alphabet has an extra coarse tag coordinate, and \(U\) is the full block space with zero tag. Within each coarse state the blocks are produced by a triangular rule
\[
              Y_i=s_i\eta_i+\xi_i,
\]
where the positive integer scale and integer shift depend only on strict upper latent letters and the tag. The sentinel tag has mass \(1/2\), scales one and shifts zero; all other tags have default scales \(c\) and shifts zero unless specified. Since ancestors can be decoded in an order with upper elements first, this gives a bijection within each tag between latent letters and actual block letters, with the same reversible prefix property for every upper set.

For every cover \(i<j\), add a positive-mass tag with only the scale of block \(i\) changed to \(k+l\,b_j(\eta_j)\). Choose the total mass of all cover tags at most \(1/8\). Their squared scales average to \(c^2\) for every block. They change no conditional means and will enforce the order exactly.

Now decompose each prescribed rational positive-semidefinite matrix \(M_K\) as a sum of \(a\,ww^{\mathsf T}\) with \(a>0\) rational and \(w\) rational supported on \(J_K\). Such a decomposition follows by symmetric elimination on nonzero diagonal pivots, with a zero matrix precisely when no pivots remain. Multiplying \(w\) by a suitably divisible integer makes it a vector \(w'\) in \(\bigoplus_{i\in J_K}\Lambda_i^0\), and by further enlarging this integer we can make the new coefficient \(a'\) in \(a'w'w'^{\mathsf T}=a ww^{\mathsf T}\) as small as desired. For this summand introduce two tags of equal probability \(a'/2\), with constant scales \(c\) and shifts respectively
\[
             +w' \chi_K,\quad -w'\chi_K,\qquad
                    \chi_K=\prod_{j\in K}b_j(\eta_j).
\]
Each shift uses only strict upper letters of every affected block, by the support rule. Take the total mass of these tags at most \(1/8\). A tag with the unchanged defaults absorbs the positive remainder. All tags are distinct integral labels. In every coarse class the latent letters are still independent and uniform.

All ideal flats are critical at ratio \(\log2\), since the reversible upper observations identify exactly the latent upper letters, leaving \(\sum_{i\in I}w_i\log2\) unseen entropy. Each such flat is generated by differences from the sentinel. Conversely, for any difference flat \(L\subseteq U\), use one fixed upper-first order and the successive rank increments \(r_i\) in the projections of \(L\) to its prefixes. Conditional on the tag, the \(L\)-quotient and the earlier blocks, the possible values of \(Y_i\) lie in an affine translate of the block projection of the appropriate prefix kernel, of dimension \(r_i\). In that data its scale and shift are already known, so the corresponding directional quotient of \(\eta_i\) is known. The chain rule now gives
\[
                   h(L)\le\sum_i r_i\log2=(\dim L)\log2.
\]
For clarity, before conditioning on the \(L\)-quotient, \(\eta_i\) is uniform and independent of the tag and earlier blocks. Conditioning on the fixed-direction quotient gives its alphabet entropy bound, and further conditioning on the full \(L\)-quotient cannot increase the average. The bound is strict if any \(0<r_i<w_i\). At equality each block is a full pivot \(r_i=w_i\) or a nonpivot \(r_i=0\). The full pivot attains its maximum alphabet entropy and hence all its latent letters occur uniformly given each supported quotient and prefix. Nonpivots are forced by the prefix and quotient. Thus in each supported \(L\)-coset, every sequence of pivot letters occurs by continuing one block at a time.

The sentinel alone excludes oblique critical flats, and it is important here not to assume nonpivot positions are constant in the shifted tags. For a nonpivot \(i\), the prefix kernel property makes \(Y_i-\ell(Y_{<i})\) a function of the \(L\)-quotient for some linear \(\ell\) extending a map on the projected prefix of \(L\). The suffix block space starting at \(i\) is an ideal flat \(W\), since the order is upper first. The entropy-square equality for \(L,W\) implies that the law of this function of the \(L\)-quotient, conditional on the tag and prefix (the \(W\)-quotient), is unchanged over prefixes having the same \((L+W)\)-quotient. In the sentinel its support given the prefix is exactly \(T_i-\ell(Y_{<i})\). A nonempty finite set cannot equal a nonzero translate of itself. Therefore \(\ell(Y_{<i})\) is constant over prefixes belonging to any fixed sentinel \(L\)-coset. There \(Y_i\) itself is constant. In one sentinel coset the full pivot-combination property now produces all pivot directions independently as differences, with all nonpivot coordinates fixed. This generates the coordinate space of the pivots inside \(L\), and the ranks match, so \(L\) is precisely this coordinate space.

If the pivot set were not a lower ideal, there would be a cover \(i<j\) with \(i\) not a pivot and \(j\) a pivot. Use the cover tag for this pair. In any \(L\)-coset of that tag both marks of \(j\) occur. For nonpivot \(i\) repeat the same quotient conditional-independence argument: the conditional support of \(Y_i-\ell(Y_{<i})\) given earlier blocks is a translated \(T_i\) with the chosen scale. Diameters, which are positive, force this scale to be constant on the prefixes belonging to the fixed \(L\)-coset. The two possible marks yield the two distinct scales \(k+l,k-l\), a contradiction. Thus the entire critical lattice is precisely the intended one.

The tag and upper letters determine all the shifts and scales of hidden block \(i\) at its strict-upper revelation. Its innovation is \(Z_i=s_i\eta_i\), and its conditional mean is \(\xi_i\). Both have unconditional mean zero within a tag after averaging latent letters, and the coarse centering removes nothing in these coordinates even if one initially used different coarse origins. All \(\xi_i\) are orthogonal to all coordinates of \(Z\): the cover, default and sentinel tags have no shifts, and for any paired shifted tags every relevant \(Z_j=c\eta_j\) has the same distribution and the signs cancel with equal masses. Thus \(L\) in Section 2 is the identity matrix and \(R=\xi\). On a shifted tag \(\chi_K\) is in the precise \(K\)-signature: revealing any upper \(A\) is equivalent in that tag to learning the corresponding latent letters, so its conditional mean vanishes if any factor is absent and otherwise is itself. Different tags are disjoint and the prescribed rank-one Grams add exactly. We obtain \(M_K\) with no additional matrices. The baseline \(B_i=(1+c^2)\mathbb E[\eta_i\eta_i^{\mathsf T}]/2\) is independent of the prescribed matrices.

Finally each scale is congruent to one modulo \(N_i\), and each additional shift in block \(i\) lies in \(\Lambda_i^0\). Differences of block letters within a tag therefore lie in \(\Lambda_i^0\): \(s\eta_i\equiv\eta_i\bmod\Lambda_i^0\) and all \(\eta_i\) have the same residue. Hence \(\Lambda_I\subseteq\bigoplus_{i\in I}\Lambda_i^0\), and the sentinel realizes the reverse inclusion. This proves the exact intrinsic-lattice claim and completes the realization.

The results concern finite laws and the geometry of exact entropy-critical flats. They do not assert conditional centering, do not classify energy with a perturbed noncritical law, and do not find the lattice from an alphabet lacking a supplied compatible representation.
