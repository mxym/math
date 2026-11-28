# Bounded-phase-degree quadratic dequantization for arbitrary small-block laws

Let
\[
 Q(x)=c+\sum_{i=1}^n a_i x_i+2\sum_{\{i,j\}\in E}x_i x_j\pmod4
\]
on binary variables, where \(G=(V,E)\) is simple and the linear coefficients are modulo four. Let \(X_i\) be independent bits of arbitrary rational biases. For each fixed bound \(\Delta\) on the **ordinary maximum degree of \(G\)**, there is a uniform deterministic algorithm that estimates
\[
 A=\mathbb E i^{Q(X)}
\]
to complex absolute error \(\varepsilon\) in time polynomial in the input bit length and \(1/\varepsilon\). There is no ellipticity requirement, no requirement that \(\sum_{ij\in E}\Pr(X_i=1)\Pr(X_j=1)\) be bounded, and no relative-error claim. Section 5 proves the stronger result for independent **blocks** of any fixed size with arbitrary joint rational laws inside each block, when the maximum degree of the cross-block phase graph is fixed.

In particular this supplies an **additive FPTAS** for computational transition amplitudes of Pauli rotation circuits with maximum flip multigraph degree two, arbitrary rational tangents, and bounded maximum degree of the phase interaction graph on the resulting free cycle selectors. These are different degrees. The second is an actual hypothesis, not implied by the first. In that block formulation the same removes the angle restriction for the subcubic multiplicity-two decomposition under bounded residual block interaction degree. The claim concerns a single amplitude, not efficient sampling or general \(\mathsf{BQP}\).

## 1. Dense coordinates and their exact affine Fourier spectrum

Complement individual bits so the minority probabilities \(p_i=\Pr(X_i=1)\) are at most \(1/2\). Substituting the complemented bits preserves the phase form and its off-diagonal graph. Constants of unit modulus will be suppressed. Fix an explicit small rational \(\delta>0\) depending only on \(\Delta\), to be chosen in Section 3. Split coordinates into the dense set \(D=\{i:p_i\ge\delta\}\) and the rare set \(R=\{i:p_i<\delta\}\).

Write \(\phi_D=i^{Q_D}\) and \(\phi_R=i^{Q_R}\) for the intra-set phases, and write \(B\) for the binary cross adjacency between \(D\) and \(R\). Let \(r\) be the rank of the binary polar matrix of \(Q_D\), with diagonal the parity of the linear coefficients. Conditional on any rare word, the phase on \(D\) changes only by an even linear form, so its polar matrix is unchanged. Each dense bit law dominates \(2\delta\) times its uniform law. The [two-mask rank bound](FactorPauliDoubleEdges.md), applied with one-bit blocks, bounds every conditional dense expectation by \(e^{-(2\delta)^2r/32}\) in modulus. Thus if
\[
 r\ge 8\delta^{-2}\lceil\log_2(4/\varepsilon)\rceil ,
\]
return zero with error at most \(\varepsilon/4\). Otherwise \(r=O_\Delta(\log(1/\varepsilon))\).

The [affine Walsh spectrum of a mod-four quadratic phase](FactorPauliAllSubcubic.md) can then be obtained exactly in time \(4^r\operatorname{poly}(n)\): its support consists of the \(2^r\) frequencies agreeing on the polar kernel with the character of \(Q_D-Q_D(0)\) restricted to that kernel divided by two. A complementary \(r\)-space suffices to evaluate each coefficient. All coefficients are Gaussian dyadic and have modulus at most one. Thus it remains to estimate, for each such frequency \(y\),
\[
 T_y=\mathbb E_{X_R}\left[
             \phi_R(X_R)\prod_{j\in D}g_j(X_{R\cap N(j)})\right],
 \qquad
 g_j(x)=1-p_j+p_j(-1)^{y_j+(Bx)_j}.
\tag{1}
\]
The value \(A\) is the exact Fourier-weighted sum of the \(T_y\)'s. Error \(\eta=\varepsilon/(8\cdot 2^r)\) on each term is enough. Each \(g_j\) takes values in \([0,1]\), including when some \(p_j=1/2\).

## 2. Too many singular reference fields makes the term small

Call \(j\) bad if \(g_j(0)<1/2\), and call the other indices good. A bad field can be exactly zero at the reference. Its support is among at most \(\Delta\) rare neighbours; each rare bit belongs to at most \(\Delta\) such scopes. Greedily choose a subfamily of bad indices with disjoint rare scopes. An index conflicts with at most \(\Delta^2\) other indices, so at least a \(1/(\Delta^2+1)\) fraction can be chosen. Empty scopes cause no conflict. If \(\Delta\delta\le1/4\), each selected bad field has mean at most \(3/4\), by separating the event that all its scope bits vanish and using \(g_j\le1\) otherwise. Those fields are independent. Since all the other factors of (1) have modulus at most one, if the selected subfamily has size at least \(4\lceil\log_2(4/\eta)\rceil\) then \(|T_y|\le\eta/4\), and we use zero for that term.

In the remaining case there are \(O_\Delta(\log(1/\eta))\) bad indices. Their union of rare scopes, denoted by \(S_0\), has size \(s=O_\Delta(\log(1/\eta))\). Denote by \(F_B\) the product of their fields on these bits. Constant bad fields with empty scope are included as constants; if any vanishes the term is exactly zero. In any case \(F_B\in[0,1]\). We will handle \(F_B\) as one boundary insertion rather than trying to divide by its reference value or directly condition until all new reference problems disappear.

## 3. The good rare partition function and a deletion bound

Form a simple graph \(\Gamma\) on \(R\) by using its phase edges and making a clique on the rare scope of each **good** field. Its maximum degree is at most \(D_0=\Delta+\Delta^2\), and write \(D_1=\max(1,D_0)^2\). For a set of occupied rare vertices \(U\), put
\[
 W(U)=\prod_{i\in U}\frac{p_i}{1-p_i}\,
       \phi_R(1_U)\prod_{j\ {\rm good}}\frac{g_j(1_U)}{g_j(0)}.
\tag{2}
\]
Use \(Q_R(0)=0\) after extracting the constant phase. Each factor is one in the all-zero reference of its active scope. If \(U\) has connected components \(C\) in \(\Gamma\), \(W(U)=\prod_C W(C)\). An individual field with a nonempty active scope has ratio at most two, and each occupied bit is in at most \(\Delta\) scopes. Put \(a=2^\Delta\delta/(1-\delta)\); then
\[
 |W(C)|\le a^{|C|}.
\]
Choose \(\delta\) a positive rational obeying both \(\Delta\delta\le1/4\) and \(2^{D_0+2}D_1 a\le1/16\), for example a sufficiently small fixed inverse power of two.

For an allowed set \(U_0\subseteq R\) (outside it all ratios use reference zeros), let
\[
 Z_{U_0}(z)=\sum_{U\subseteq U_0} W(U) z^{|U|}.
\]
This is a polymer partition function with components the nonempty connected sets \(C\) carrying weight \(W(C)z^{|C|}\). Compatibility means **disjoint and nonadjacent** in \(\Gamma\), as needed for distinct connected components. Let \(N[C]\) denote the closed \(\Gamma\)-neighbourhood. For \(|z|\le2\), the sum over connected \(C\ni v\) obeys
\[
 \sum_{C\ni v} (2^{D_0+2})^{|C|}|W(C)|\le1/15.
\tag{3}
\]
Indeed each size-\(k\) set can be encoded by a traversing walk from \(v\) of length \(2(k-1)\), giving at most \(D_1^{k-1}\) choices. Summing the resulting geometric bound with the choice of \(\delta\) gives (3).

For \(v\in U_0\), split by the component containing \(v\), if any:
\[
 Z_{U_0}=Z_{U_0\setminus v}
       +\sum_{C\ni v,\,C\subseteq U_0}
          z^{|C|}W(C)\, Z_{U_0\setminus N[C]} .
\]
Inductively, if every smaller partition function is nonzero and each smaller single-vertex deletion has ratio in modulus at least \(1/2\), then the ratio of the rightmost \(Z\) to \(Z_{U_0\setminus v}\) is at most \(2^{|N[C]|-1}\) in modulus. By \(|N[C]|\le(D_0+1)|C|\) and (3), the new \(Z_{U_0}/Z_{U_0\setminus v}\) differs from one by less than \(1/2\). The induction starts at the empty set. In particular, all \(Z_{U_0}\) are nonzero on \(|z|\le2\), and for any deletion \(A_0\subseteq U_0\),
\[
 |Z_{U_0\setminus A_0}(z)/Z_{U_0}(z)|\le 2^{|A_0|}.
\tag{4}
\]
The construction did not rely on any lower bound on a **conditioned** good field at a different reference.

## 4. A logarithmic-size arbitrary boundary insertion

Let
\[
 Z_F(z)=\sum_{U\subseteq R}W(U)z^{|U|} F_B(U\cap S_0),
 \qquad H(z)=Z_F(z)/Z_R(z).
\]
First choose the compatible components \(\mathcal C\) that touch \(S_0\), and let \(M=\bigcup_{C\in\mathcal C} C\). The other components avoid \(A_0=S_0\cup N[M]\). Thus
\[
 H(z)=\sum_{\mathcal C} F_B(M\cap S_0)\,z^{|M|}
           \prod_{C\in\mathcal C}W(C)\,
           \frac{Z_{R\setminus A_0}(z)}{Z_R(z)}.
\tag{5}
\]
This includes the empty collection. From (4), \(|F_B|\le1\), and \(|A_0|\le s+(D_0+1)|M|\), the modulus on \(|z|\le2\) is at most
\[
 2^s\prod_{C:\,C\cap S_0\ne\varnothing}\big(1+(2^{D_0+2})^{|C|}|W(C)|\big)
 \le 2^s e^{s/15}\le 4^s
\tag{6}
\]
using (3). Hence the Taylor expansion of \(H(z)\) at zero has tail at \(1\) past degree \(L\) at most \(4^s2^{-L}\). This is bounded independently of the number of far-away coordinates.

For a given \(L\), only collections in (5) with total size at most \(L\) matter. They can be enumerated in \(2^{O_\Delta(L+s)}\) time up to a polynomial factor: assign each connected set to its smallest vertex in \(S_0\) as root. Allocate to these \(s\) roots nonnegative size budgets of sum at most \(L\) using at most \(\binom{L+s}{s}\) allocations. Each positive size \(k\) has at most \(D_1^{k-1}\) connected rooted choices. Verify the root rules and compatibility exactly. This avoids taking an unrestricted Cartesian product of independently large neighbourhoods.

For each retained collection, evaluate its coefficient and compute the quotient \(Z_{R\setminus A_0}/Z_R\) to the needed formal order. For either \(U_0\) the log coefficients through order \(L\) use only connected supports of size at most \(L\) in \(\Gamma[U_0]\). To see this, restrict the partition series to subsets of a proposed support and use Boolean-lattice inversion on the logs. Terms of degree \(<|S|\) cannot use every coordinate of \(S\), while disconnected \(S\) cancels exactly because of multiplicativity of the underlying partitions. For each connected \(S\), enumerate its subsets in (2) and the log coefficients by exact formal division/integration; the cost is \(\operatorname{poly}(N)2^{O(|S|)}\), \(N\) the original bit size. Enumerate the connected supports by graph walks. This costs \((n+1)2^{O_\Delta(L)}\operatorname{poly}(N)\) for each pair of partitions, and their quotient series is the formal exponential of the difference of the two log series. Ordinary rational coefficient bit lengths are polynomial in \(N,L\) (from the explicit finite products of input fractions, followed by at most \(L\) series multiplications and divisions by integers at most \(L\)). This bounds the work for (5) at the claimed scale.

The input-scale term (1) equals
\[
 T_y=\left(\prod_{i\in R}(1-p_i)\prod_{j\ {\rm good}}g_j(0)\right)
             Z_R(1)H(1)=B_R Z_R(1)H(1).
\]
The reference-scaled factor \(|B_R Z_R(1)|\le1\) because it is the expectation without the bad factors, with integrand of modulus at most one. Use \(L=O(s+\log(1/\eta))\) for the additive approximation of \(H(1)\). For \(Z_R(1)\), use its truncated analytic log, exponentiating for relative error \(O(\eta/4^s)\). Its degree is at most \(n\), roots lie outside radius two, and the log remainder at \(1\) is at most \(n2^{-L'}\) after order \(L'\). Thus \(L'=O(\log(n+1)+s+\log(1/\eta))\) suffices. Standard arithmetic for the exponential requires polynomial bit precision because the log magnitude is bounded by \(n\sum_{j\ge1}2^{-j}/j<n\). With constants small in the two accuracy budgets, multiplying gives error at most \(\eta\) for (1), by (6) and the input-scale modulus bound. All these orders are logarithmic in \((n+1)/\varepsilon\) since \(r=O_\Delta(\log(1/\varepsilon))\) and \(\eta=\varepsilon/(8\cdot2^r)\). The final sum of Fourier terms is therefore correct in uniform polynomial time in \(N,1/\varepsilon\).

## 5. Independent bounded-dimensional blocks

Suppose block \(j\) has \(d_j\le d\) binary coordinates, an arbitrary joint rational law \(\nu_j\) on them, and different blocks are independent. The graph on blocks has an edge if their mod-four quadratic phase has any nonzero cross-block bilinear coefficient. Fix \(d\) and an upper bound \(\Delta\) on this graph's maximum degree. We prove the same deterministic additive FPTAS. Crucially we do not assume that significant support on a block is itself an affine subspace, let alone the entire block cube.

**Affine frequent span and an algorithmic cross-rank test.** Fix a small threshold \(\delta\in(0,2^{-d})\) depending only on \(d,\Delta\). In each block take the affine span of all atoms of probability at least \(\delta\), choose one such atom as origin, and choose a basis of its direction space from other significant atoms minus that origin. Complete to an affine coordinate system \((x_j,y_j)\), so significant atoms have \(y_j=0\); call \(x_j\) robust bits. Some \(x_j\) arrays can be empty. The marginal \(y_j\) is rare away from zero, with \(\Pr(y_j\ne0)\le2^d\delta\).

Let \(B\) be the polar matrix on all robust bits, after the affine change of variables. Compute an invertible submatrix \(M=B[I,J]\) greedily with at most one row or column per block, and with all row-blocks disjoint from all column-blocks. Start from the empty matrix. Repeatedly add one row and one column from two distinct, previously unused blocks whenever the enlarged minor is invertible. This stops in polynomial time; only a maximal minor is needed, not a largest one. Write \(r=|I|=|J|\).

At each block the true law is a mixture that assigns mass \(\pi=\delta/d\) to the uniform law on each of its basis lines \(\{(0,0),(e_a,0)\}\), and remaining mass to a residual law. This uses at most \(\delta/2\) of the origin's mass and at most \(\pi/2\) of each indicated atom's mass. Generate the mixtures independently. Conditional on the choices and the residual symbols the free line variables are uniform independent bits, so their Gauss sum has modulus at most \(2^{-\rho/2}\) for their restricted polar rank \(\rho\). Among \(I\), let \(k\) line coordinates turn up. They give \(k\) independent rows on \(J\), and select any \(k\) pivot columns of those rows. The associated column blocks are disjoint from the row blocks, and the selected pivot lines occur independently with probability \(\pi\). Thus the conditional mean bound over the columns is at most \((1-\pi+\pi/\sqrt2)^k\). Averaging over the row choices gives
\[
  |\mathbb E i^{Q(X,Y)}|\le e^{-\pi^2r/8}.
\tag{7}
\]
Indeed with \(c_0=1-1/\sqrt2>1/4\), the first factor is at most \(e^{-\pi c_0 k}\), and its mean is \((1-\pi+\pi e^{-\pi c_0})^r\le e^{-\pi^2c_0r/2}\). Conditioning remaining block choices and residual words does not change this rank lower bound, which uses a submatrix of the free polar matrix. Thus if \(r\ge8\pi^{-2}\lceil\log_2(4/\varepsilon)\rceil\), return zero. No random sampling is required in the algorithm.

**Low-rank completion after conditioning few entire blocks.** Delete all blocks supplying \(I\cup J\), at most \(2r\) blocks, and let \(U\) be all robust coordinates of the rest. Put \(L=B[U,J]M^{-1}B[I,U]\) over \(\mathbb F_2\), or \(L=0\) when \(r=0\). The greedy stopping rule and the one-row/one-column Schur complement give \(L_{ab}=B_{ab}\) whenever \(a,b\in U\) lie in distinct blocks: otherwise those two unused blocks would extend the invertible minor. Consequently \(L+L^T\) is block diagonal of rank at most \(2r\). Any nonzero diagonal block here is alternating of rank at least two. Delete those at most \(r\) additional blocks. On the remaining robust coordinates \(L\) is symmetric, of rank at most \(r\), and still agrees with the desired cross-block entries. The deleted blocks are **conditioned exactly** over their at most \(2^{3dr}\) assignments, averaging with their rational law. Phase interactions involving conditioned blocks now supply only local changes among the remaining variables; they cannot modify cross-block quadratic coefficients.

Choose a mod-four quadratic \(Q_L(x)\) with polar \(L\) on the remaining robust bits (take its off-diagonal coefficients \(2L_{ab}\) and linear coefficient parity \(L_{aa}\)). Then \(Q-Q_L\) has no robust–robust cross terms between different blocks. Expand \(i^{Q_L}\) using its at most \(2^r\) exactly calculable Fourier words. For each word, condition the rare \(y\) symbols conceptually and integrate the \(x_j\) within each block using its conditional law given \(y_j\). These conditional tables are rational; a zero-probability \(y_j\) can be assigned an arbitrary conditional table, as it contributes zero. All factors involving robust coordinates of block \(j\) now form a single function \(g_j\) of \(y_j\) and its neighbouring \(y\) blocks, of modulus at most one. It absorbs the Fourier character on \(x_j\), the block-local phases, and its robust–rare interactions. This integration is exact and finite on at most \(2^d\) values. The remaining pure rare phase has modulus one and factors on the original block graph. We have therefore reduced to the rare boundary-insertion problem, with complex rather than real fields and with each scope size and scope incidence bounded by \(\Delta+1\).

**Rare finite alphabets and complex fields.** Use strict inequality \(|g_j(0)|<1/2\) for bad fields. The same disjoint-scope estimate applies to \(|g_j|\), provided \((\Delta+1)2^d\delta\le1/4\). For the other fields divide by their nonzero complex \(g_j(0)\). Use a graph \(\Gamma\) on rare blocks consisting of the pure rare phase edges and all pairs in each good scope. Its degree is bounded by \(D'_0=\Delta+(\Delta+1)^2\). Given an occupied set \(C\) and a nonzero \(y_i\) symbol on each \(i\in C\), use the weight in (2) replacing each \(p_i/(1-p_i)\) by \(\Pr(y_i)/\Pr(y_i=0)\), and evaluating the phase and fields at this specific symbol assignment. For any connected \(C\), its **sum of absolute weights over symbols** is at most
\[
 \left(2^{\Delta+1}\frac{2^d\delta}{1-2^d\delta}\right)^{|C|}.
\]
The sum of weights factors over disjoint nonadjacent occupied components. Choose \(\delta\) sufficiently small depending only on \(d,\Delta\) for (3) using this bound and \(D'_0\), just as in Section 3. The deletion-ratio proof remains valid. In (5) keep the individual nonreference symbols of the anchored components (since the bad insertion can see them) and use summed component weights elsewhere. Summing their absolute weights proves the same bound (6); enumerating the anchored label assignments costs at most \((2^d-1)^L\) for total occupied size \(L\), and coefficient evaluation on connected size-\(L'\) supports costs an extra factor \(2^{dL'}\). These are fixed-base exponentials in logarithmic orders. The input-scale good factor still has modulus at most one, because all original good fields are contractions; the quantities \(H\) and the exact product of reference factors are treated as in Section 4. This proves the block theorem with arbitrary joint probabilities.

The number of conditioned assignments and Fourier frequencies in the block proof is polynomial in \(1/\varepsilon\); the sum of the absolute Fourier coefficients is at most \(2^r\), and the sum of conditioned weights is one. Thus the common per-term error choice in Section 1 still suffices. All affine changes, rank tests, finite conditional tables, coefficients, and analytic approximations have polynomial bit cost. This is not an appeal to sampling from the affine span or to a positive lower bound on its missing atoms.

## 6. Application and boundaries

The degree-two flip decomposition in [the weighted-minority note](FactorWeightedQuadraticPhase.md) uses one independent rational bit per free cycle (including two-edge cycles) and a scalar of modulus at most one, whatever the rational tangents. It gives exactly the normalized phase expectation used here. Feasibility, affine substitution, and the bounded degree of the induced phase interaction graph can all be checked explicitly. The common scalar square root has polynomial bit complexity and can be applied after the additive estimate. This removes the angle restriction in this bounded-phase-degree regime, even when the total minority interaction score grows with \(n\). For a loopless subcubic flip multigraph of multiplicity at most two, [contract and pack the simple core](FactorPauliDoubleEdges.md) exactly as before. The remaining conditional blocks have at most three free bits and total positive mass at most one, independently of tangent size. When their cross-block phase graph has bounded maximum degree, apply Section 5 in each heavy core branch. Positive prefactors sum to at most one and the omitted core mass is controlled by the packing. Thus there is no angle restriction for this bounded residual interaction-degree class either. Conditioning the core changes the local linear parts and laws, but not the degree bound on the block interaction pattern from its affine parametrization. No unconditional FPTAS is asserted for arbitrary phase graph degree and arbitrary tangent magnitudes at once. Nor is the stronger relative approximation asserted, which cannot follow merely from zero-freeness of the separate good rare partition functions.

Complex Ising approximation from Taylor coefficients has classical precedents, for example [Mann and Bremner](https://arxiv.org/abs/1806.11282) and [Patel and Regts](https://arxiv.org/abs/1607.01167). The proof here concerns **normalized additive error with no uniform lower bound on the biases**. Its two essential steps before using small activities are the conditional high-rank test on the dense region and removal of singular reference fields through a logarithmic-size anchored insertion. Taking a log of the original unseparated phase expectation, which can vanish, would not suffice.

Run [verify_factor_phase_graph_bounded_degree.py](verify_factor_phase_graph_bounded_degree.py) with normal Python 3 for exact finite checks of the Fourier reduction, singular fields, boundary ratio coefficients, the local deletion certificate, and greedy cross-rank completion for bounded blocks.
