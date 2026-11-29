# A sharp signed separation-rank rate for the supplied ring forward likelihood

A small positive mixture is one proposed way of evaluating a supplied forward law. Signed separated functions are a substantially larger class. For the same-width wrapped heat forward law, their optimal whole-row \(L^2\) approximation has an exact exponential rank threshold in the order-two window. In the very same window the rank-one product reference is already exponentially close in total variation. Thus the norm in the representation claim cannot be omitted.

## 1. Statement

Fix an odd prime \(q\), \(1\le k<\ell\), and dyadic \(n\). Put \(R=\mathbb F_q[X]/(X^n+1)\), and draw a public matrix \(A\in R^{\ell\times k}\) with independent uniform entries. Conditional on \(A\), the completely specified law \(P_A\) is that of \(Y=AS/q+E\bmod1\), with stipulated uniform \(S\in R^k\) and independent scalar wrapped heat noise with density
\[
                    f_t(x)=\sum_{h\in\mathbb Z}e^{-th^2}e^{2\pi i h x}.
\]
The product reference \(G\) has density \(\prod_i f_{q^2t}(q y_i)\). It gives the noise-phase vector its true marginal and uses independent uniform digits conditional on that vector. Let \(L_A=dP_A/dG\).

For one scalar error, use digit \(J=\lfloor qE\rfloor\bmod q\), phase \(U=qE\bmod1\), and \(p_u(j)=\Pr(J=j\mid U=u)\). On the finite digit alphabet define
\[
      c_u(r)=\sum_{j\in\mathbb F_q}p_u(j)e^{-2\pi i rj/q},\qquad
      \beta_t(r)=\mathbb E_U|c_U(r)|^2,\qquad B_t=\sum_r\beta_t(r),
      \qquad \nu_t(r)=\beta_t(r)/B_t .                                        \tag{1}
\]
Write \(b=k\log q\) and \(U_n=q^{-kn}B_{t_n}^{\ell n}\). Suppose \(t=t_n\to t_*>0\) and \(U_n\to u_*\in(0,\infty)\); in particular \(\ell\log B_{t_*}=b\). Such a window is nonempty: \(B_t/q=\mathbb E\sum_j p_U(j)^2\), which tends to \(1\) as \(t\downarrow0\) and to \(1/q\) as \(t\to\infty\). For the first limit, using the digit closest to zero for each phase gives probability tending to one of choosing the correct digit; its expected conditional squared mass is also tending to one. The second limit follows from uniform convergence of \(f_t\) to one. Continuity supplies at least one positive root and setting \(t_n=t_*\) gives \(U_n=1\).

Split the complete output rows into groups of sizes \(a,c>0\), \(a+c=\ell\); \(G=G_L\otimes G_R\) is a product on this cut. For \(r\ge1\), define the best **squared** error
\[
 {\cal E}_r(A)=\inf_{f_j,g_j}
          \left\|L_A-\sum_{j=1}^r f_j(y_L)g_j(y_R)\right\|_{L^2(G)}^2,          \tag{2}
\]
where the factors are arbitrary real \(L^2\) functions on their sides. In particular they may have either sign and are not constrained to be probability densities. Put \(h_*=H(\nu_{t_*})\), with entropy in nats, and
\[
                \Gamma=\min(a h_*,b)+\min(c h_*,b)-b .                        \tag{3}
\]
Then \(\Gamma>0\). For any fixed rate \(\rho\in(0,\Gamma)\),
\({\cal E}_{\lceil e^{\rho n}\rceil}(A)\to u_*\) in probability; for fixed \(\rho>\Gamma\) it tends to zero in probability. Equivalently, for each fixed error tolerance \(0<\delta<u_*\), the least \(r\) with \({\cal E}_r(A)\le\delta\) satisfies
\[
            \frac{1}{n}\log r\longrightarrow \Gamma
                                  \qquad\text{in probability over }A.        \tag{4}
\]
In particular every polynomial or subexponential rank has asymptotic squared error \(u_*\). These approximating functions are an allowed representation class; the statement about the best rank is not an algorithm for computing that best approximation.

At the same times \(t_n\),
\[
                         \mathbb E_A\operatorname{TV}(P_A,G)
                                   \le e^{-\Omega(n)} .                      \tag{5}
\]
Thus a product works very well as an absolute probability approximation even when achieving a fixed improvement in signed relative-density \(L^2(G)\) needs exponentially many separated terms. None of these statements bounds unrestricted numerical algorithms, search, decision, or inverse inference.

## 2. Exact singular spectrum by the row-cut match

At a point \(y\) write \(D_i=\lfloor q y_i\rfloor\bmod q\) and \(U_i=q y_i\bmod1\). For a frequency vector \(x\) on one side of the cut let
\[
       \psi_x(y)=\prod_i c_{U_i}(x_i)e^{2\pi i x_i D_i/q}
\]
on that side. These functions are pairwise orthogonal in its \(L^2(G_{\rm side})\): conditional on all phases, the independent digits are uniform. Their squared norms are \(w(x)=\prod_i\beta_t(x_i)\). All weights are strictly positive. Indeed \(c_0(r)\) is a ratio of sums of positive scalar Fourier coefficients over residue classes, nonzero for every residue, and continuity gives \(\beta_t(r)>0\). For \(r\ne0\) the full digit support gives \(\beta_t(r)<1\). Also \(\beta_t(0)=1\), and its inverse finite Fourier transform is the averaged probability table of \(J-J'\) for two conditionally independent digits at the same phase. This inverse table is bounded below pointwise uniformly on any fixed compact heat interval, as are all positive \(\beta_t(r)\). We can thus apply the [positive-envelope forward theorem](ring-lwe-product-query-envelopes.md) with identical fully soft tables \(\beta_t\).

Let \(H_L(x)=A_L^*x\) and \(H_R(z)=A_R^*z\), where the star is coefficient adjoint. Fourier inversion conditional on phases, followed by averaging the stipulated uniform grid label, yields the finite orthogonal expansion
\[
          L_A(y_L,y_R)=
             \sum_{x,z:\,H_L(x)+H_R(z)=0}\psi_x(y_L)\psi_z(y_R).              \tag{6}
\]
Dividing each \(\psi\) by its norm, the coefficient matrix in these orthonormal families has entries \(\sqrt{w(x)w(z)}\) exactly at the indicated matches. Organize its rows and columns by the common label \(v=H_L(x)=-H_R(z)\). Each occupied label block is rank one, and blocks for distinct labels have disjoint row and column supports. The complete nonzero squared singular values are therefore the nonzero entries of
\[
 \sigma_v^2=
    \left(\sum_{x:H_L(x)=v}w(x)\right)
    \left(\sum_{z:H_R(z)=-v}w(z)\right)
         = B_t^{\ell n}\,P_{L,A}(v)P_{R,A}(-v),\qquad v\in R^k.              \tag{7}
\]
Here \(P_{L,A}\) is the distribution of \(H_L(X)\) for a fully specified independent coordinate source \(X\) of law \(\nu_t\), and likewise for the other side. The orthonormal computation may use complex functions, but \(L_A\) is real. Its real integral operator has the same singular values as its complexification (conjugation preserves each eigenvalue space of its squared operator). Equivalently conjugate frequency pairs may be converted to real cosine and sine blocks. Thus (7) gives exactly the errors in (2) by the Schmidt approximation theorem, including arbitrary real factors.

## 3. The mass outside the trivial label

By (6),
\[
            \sum_v \sigma_v^2=\|L_A\|_{L^2(G)}^2=1+D_A(\beta_t),
\]
where \(D_A\) is the annihilator sum of the forward envelope theorem. Its finite-window theorem gives \(D_A(\beta_t)-U_n=o(1)\) in \(L^1(A)\). Applying its simple first-moment bound to the \(a\)-row and \(c\)-row submatrices gives \(\mathbb E D_{A_L}(\beta_t)+\mathbb E D_{A_R}(\beta_t)\le e^{-\Omega(n)}\): each side has strict margin \(s\log B_t-b<0\) since \(s<\ell\). The trivial-label weight in (7) is \((1+D_{A_L})(1+D_{A_R})\), which is \(1+o(1)\) in probability (and mean, by independence of the two public row sets). Consequently
\[
                     \sum_{v\ne0}\sigma_v^2\ \longrightarrow u_*             \tag{8}
\]
in probability. We will show that essentially its entire mass is carried by labels with individual squared weight \(\exp[-n(\Gamma+o(1))]\).

## 4. Self-information of a specified independent source under an ordinary random ring map

For a fixed number \(s>0\) of rows let \(H:R^s\to R^k\) have independent uniform ring matrix entries, let \(X\in R^s\) have iid coordinates with law \(\nu_t\), independent of \(H\), and let \(p_H\) be the output distribution. Put \(h_t=H(\nu_t)\). For each fixed \(\epsilon>0\), outside probability \(e^{-\Omega_\epsilon(n)}\) over the true draw of \(H,X\),
\[
             \left|-\frac1n\log p_H(HX)-\min(s h_t,b)\right|\le\epsilon.        \tag{9}
\]
For the upper self-information bound use both \(p_H(HX)\ge\Pr(X)\), whose surprisal concentrates about \(s n h_t\), and the elementary cardinality bound \(p_H(HX)\ge e^{-bn-\epsilon n}\) except with probability at most \(e^{-\epsilon n}\), for each fixed \(H\).

For the lower self-information bound, for each fixed true \(X=x\) and an independent hypothetical \(X'\), the probability over \(H\) of a collision is \(|I(x-X')|^{-k}\), with \(I(v)\) the ideal generated by the entries of \(v\). Let \(d_I=\dim I\), and \(\nu_I\) denote the law of \(X\) projected modulo \(I^s\). Then
\[
             \mathbb E_H p_H(Hx)\le
                      \sum_{I\le R} q^{-k d_I}\nu_I(x+I^s).                 \tag{10}
\]
As in the [base-block decomposition](ring-lwe-product-query-envelopes.md), for fixed odd \(q\) all ideals lift from a fixed dyadic base, and each projection has independent fixed-size coefficient blocks. In each base block pick pivots spanning the quotient; their source entropy is the quotient dimension times \(h_t\), and independent nonpivot translations can only increase the entropy by concavity. Thus the projected entropy is at least \(s(n-d_I) h_t\). The block log masses are uniformly bounded since \(\nu_t\) is uniformly positive. Hoeffding and a finite union give \(\nu_I(X+I^s)\le \exp[-s(n-d_I)h_t+\epsilon' n]\) for all \(I\), except with probability \(e^{-\Omega_{\epsilon'}(n)}\) on the given source. Each term in (10) is now at most \(\exp[-n\min(s h_t,b)+\epsilon' n]\) because its exponent interpolates linearly in \(d_I/n\) between the two endpoints. Markov over \(H\) with an additional factor \(e^{\epsilon' n}\) proves (9), taking \(\epsilon'\) small relative to \(\epsilon\). The constants are uniform for \(t\) in a compact neighborhood of \(t_*\).

## 5. Passing to the weighted matching ensemble without rare-event amplification

Use independent sources \(X,Z\) of respective dimensions \(a n,c n\), both iid \(\nu_t\), and write \(\mathsf M=\{H_L(X)+H_R(Z)=0\}\). The total spectral mass of label \(v\) in (7) is exactly its match probability for these sources on fixed public \(A\), multiplied by \(B_t^{\ell n}\). One must not infer concentration in this tiny match event from an unconditioned estimate by simply dividing by its probability.

Call a side vector primitive if its entries generate the full ideal \(R\). Its source probability of nonprimitivity is exponentially small. For each proper ideal \(I\), the event that all its entries are in \(I\) requires membership in the corresponding proper subspace in each of linearly many independent fixed-size base blocks. That subspace misses at least one assignment with probability uniformly bounded below by positivity of \(\nu_t\). There are only finitely many ideals.

For a pair \((x,z)\) whose joint ideal is proper and nonzero, its total expected **weighted matching mass** is bounded by the proper-sector sum \(W_1\) of the [envelope theorem, Eq. (7)](ring-lwe-product-query-envelopes.md). This is exponentially small because \(U_n=O(1)\); it is a bound after the match condition, not a bare probability of an exceptional source tuple. The contribution of \(x=z=0\) is the known deterministic unit at the trivial label, excluded in (8). If the joint ideal is full but one side is not primitive, the match probability is exactly \(q^{-kn}\), so the total expected weighted matching mass on these pairs is at most \(U_n\) times the exponentially small source probability of a nonprimitive side.

Finally take both sides primitive. Conditional on fixed \(x,z\), each \(H_L x,H_R z\) is uniform on \(R^k\), independently across sides. In particular, for any event \(\mathsf B_L\) depending only on \(H_L,x\), fixing \(H_L,x,z\) gives
\[
       \Pr(\mathsf M\mid H_L,x,z)=q^{-kn}.
\]
Thus restricting to the double-primitive set, the expected weighted matching mass on \(\mathsf B_L\) is bounded by \(U_n\) times its unconditioned probability under the true \(H_L,X\) draw in (9). The right side works identically. This is the exact independence step that prevents dividing a high-probability assertion by a rare-event probability. A union bound and (9) show that the expected weighted matching mass for which either self-information fails its rate is exponentially small. Using Markov and (8), the remaining nonzero-label mass tends to \(u_*\) in probability.

On every match with both estimates in (9), taking logs in (7) yields
\[
       \left|-\frac1n\log\sigma_v^2
             -\{\min(a h_t,b)+\min(c h_t,b)-\ell\log B_t\}\right|
                       \le 2\epsilon.
\]
This property depends only on the label and public design, so summing over good matches means the total squared mass at labels outside the claimed exponential window is \(o(1)\) in probability. Since \(h_t\to h_*\) and \(\ell\log B_t\to b\), the center tends to (3). Moreover \(H(\nu_t)=\log B_t+\mathbb E_{\nu_t}[-\log\beta_t]\) and the extra expectation is strictly positive. Therefore \(a h_*+c h_*>b\); if neither term reaches \(b\) their sum exceeds \(b\), and if one reaches \(b\) the other is positive. This gives \(\Gamma>0\).

## 6. Rank conclusion and the contrast with total variation

For arbitrary \(\epsilon>0\) and good designs, a squared mass \(u_*+o(1)\) lies at individual weights between \(e^{-(\Gamma+\epsilon)n}\) and \(e^{-(\Gamma-\epsilon)n}\), while the remaining nontrivial mass is \(o(1)\). No rank \(e^{\rho n}\) with \(\rho<\Gamma-\epsilon\) can retain more than \(o(1)\) of that mass; the trivial label alone can already retain the asymptotic unit contribution. Conversely those weights number at most \((u_*+o(1))e^{(\Gamma+\epsilon)n}\); keeping all of them and the trivial label discards only \(o(1)\). The exact optimal truncation in (2) is the real Schmidt truncation; it can only improve on these choices. Equations (3)–(4) follow by taking \(\epsilon\) arbitrarily small. At the same times \(L_A-1\) itself has squared norm \(D_A(\beta_t)\to u_*\), so the explicitly evaluable rank-one reference reaches the limiting subexponential-rank error.

To prove (5), put \(C_t=\mathbb E_{U,J}\log(qp_U(J))\). This is \(\log q-H(J\mid U)\). Parseval in (1) gives \(B_t=\mathbb E_{U,J}[q p_U(J)]\), so strict Jensen gives \(C_t<\log B_t\). Strictness follows because the digit table is nonuniform on a neighborhood of phase zero and all its digits have positive probability there. It follows that \(\ell C_t<b\) by a fixed margin near \(t_*\). The [strict-margin product bound](ring-lwe-positive-mixture-rank.md) gives (5). No \(L^2\)-to-TV implication in the opposite direction is being used.

The finite noiseless version of (7) is the familiar linear-code cut dimension, related to the exact [forward tree-width comparison](ring-lwe-fully-split-tree-width.md); the use of singular truncation is classical ([Eckart–Young](https://doi.org/10.1007/BF02288367)). [Debris-Alazard–Ducas–Resch–Tillich](https://arxiv.org/abs/2205.10552) give general Fourier-based smoothing estimates. The new calculation is the **weighted spectrum** in the phase-aware Hilbert space and the exponential rank rate for its nontrivial mass in this specific random ring window. It is not the Shannon constant-TV positive-rank result, nor an exact-rank calculation for arbitrary weights. All laws and queries are fully specified, and no actual parameter set or inverse algorithm is considered.
