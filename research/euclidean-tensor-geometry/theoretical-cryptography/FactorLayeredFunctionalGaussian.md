# Multi-round functional Gaussian simulation without a supplied solve order

This extends [functional Gaussian path elimination](FactorFunctionalGaussianPath.md) from a single batch of constant-coefficient equations to several dependency layers. It recognizes a hidden *linear* target flag given the multiplier and target spaces, not a proposed order or equation basis. On an explicit basis-input \(H\)/CCZ circuit family, every single-batch certificate has an exponential normalization cost, but two rounds of the new procedure have scale one.

## 1. Path model and theorem

Take a scalar output-matched Boolean cubic path object
\[
                   A=2^{-h}\sum_{v\in M}(-1)^{P(v)}
\]
on an explicit affine space of dimension \(m\). Choose an origin, and supply directions \(Z,Y\) with \(Z\cap Y=0\), where \(Z\) satisfies \(T(Z,Z,M_{\rm dir})=0\) for the cubic polarization \(T=D^3P\). These conditions are checked by linear algebra. The algorithm takes any complement \(X\) to \(Z\oplus Y\). Write \(k=\dim Y\), and let \(2r\) be the rank of the fixed quadratic form on \(Z\). The exact Gaussian step on \(Z\) gives
\[
 A=\sigma\,2^{r+s-h}\sum_{x\in X,y\in Y}
            {\bf1}_{E(x,y)=0}(-1)^{F(x,y)},                        \tag{1}
\]
where \(s=\dim Z-2r\), \(E\) consists of \(s\) frequency equations of degree at most two and \(F\) has degree at most four. All are constructible as in the previous note. In particular, the \(\mathbb F_2\)-linear span of \(E\)'s scalar equations is unchanged by the choice of basis of the radical of the quadratic form.

**Hidden flag promise.** There is a flag \(0=W_0\le W_1\le\cdots\le W_L=Y^*\) such that for each \(j\) a basis of \(W_j/W_{j-1}\) has representatives \(\alpha\in W_j\) with an equation in the linear span of \(E\) of the form
\[
                 \alpha(y)+Q_\alpha\big(x,W_{j-1}(y)\big)=0,       \tag{2}
\]
with \(Q_\alpha\) of degree at most two in its listed coordinates. Here \(W_{j-1}(y)\) means evaluation of any basis of that subspace. The promise depends on the decomposition \(Z\oplus Y\oplus X\); if a particular complement is intended it is supplied together with \(Z,Y\). There may be leftover equations after solving this flag.

**Theorem.** For a fixed \(L\), without being given the flag, the choices of \(\alpha\), or the combinations of equations, a deterministic algorithm either finds a verified reduction
\[
 A=\sigma\,2^{m-h-r-k}\;
          \mathbb E_{x\in X}{\bf1}_{J(x)=0}(-1)^{G(x)},              \tag{3}
\]
or reports that its \(L\)-round search failed. On the flag promise it succeeds. The output constraints have degree at most \(2^{L+1}\) and the phase at most \(4\cdot2^L\). The bit complexity of estimating (3) within rational absolute error \(\varepsilon>0\) is polynomial in the explicit input length, \(1/\varepsilon\) and \(\max(1,2^{m-h-r-k})\), with an exponent depending on \(L\). The algorithm does not decide whether arbitrary equations have unique solutions, nor does it find the multiplier/target spaces for arbitrary quantum computations.

## 2. Solve all constant-coefficient consequences available in a round

Maintain a space \(W\le Y^*\) of already solved coordinates, a basis for it, and their values as Boolean polynomials in \(x\). The invariant is that **every** solution of \(E(x,y)=0\) has these coordinate values. This imposes no assumption of existence at a given \(x\).

Use a basis of \(Y^*\) extending the current \(W\), substitute the solved coordinates into the original equations \(E\), and use explicit Boolean multilinear coefficient lists. Mark as forbidden all monomials containing an unsolved \(y\) coordinate except its singleton monomial. These include products of two unsolved coordinates or of a free \(x\) coordinate with an unsolved coordinate. The linear map from equation combinations to their forbidden coefficients is explicit. Its kernel gives **all** combinations now constant-coefficient linear in the unsolved coordinates, with a possibly nonlinear \(x\)-dependent constant term. Take a basis of their unsolved linear coefficient space, remember one originating combination per basis element, and use the equations to solve those independent coordinates as polynomials in \(x\). This enlarges \(W\) and preserves the invariant. Equations with zero unsolved linear coefficient are not discarded from the final consistency check.

Under (2), induction gives \(W\supseteq W_j\) after round \(j\). Indeed, if all coordinates in \(W_{j-1}\) are solved, the right-hand side of every equation (2) has no unsolved term. Its unsolved linear row is therefore among those added in round \(j\). Additional early solves cannot remove a promised row: each such equation, after any extra substitutions, still has its unsolved part constant-coefficient linear. This argument uses identities of polynomials and does not assume every free \(x\) satisfies all residual equations.

If \(W=Y^*\) after at most \(L\) rounds, there is exactly one candidate \(y=y(x)\) for each \(x\). It is a solution exactly when the *original* frequency equations hold there, so compute \(J(x)=E(x,y(x))\) and \(G(x)=F(x,y(x))\) by substitution. Thus in (1) the \(y\)-sum has no multiplicity on its support, and the number of free \(x\) coordinates is \(m-(2r+s)-k\). This proves the factor in (3). When a round yields no new coordinates the algorithm may stop, without implying nonexistence of other solving strategies.

A substituted coordinate after round \(j\) has degree at most \(2^j\) because the original equation degrees are two. There are polynomially many possible monomials in the input size for fixed \(L\); computing all kernel and row bases and all substitutions has polynomial bit complexity. The indicator in (3) is an average of linear signs on an independent dual vector against \(J(x)\). Therefore [Viola's fixed-degree generator](https://www.cs.columbia.edu/~viola/papers/d.pdf), enumerated to accuracy \(\varepsilon/\max(1,2^{m-h-r-k})\), gives the stated deterministic estimate. The Fourier expansion is used only in the analysis: a sampled indicator can be evaluated directly. Allowing residual constraints is important; no solver is being invoked to find their satisfying \(x\)'s.

## 3. A physical two-layer example and its exact normal form

Take an odd integer \(q\ge3\), put \(p=2q\) and \(d=(q-1)/2\). Use \(p\) independent pairs of data bits \(x=(a_i,b_i)_{i=1}^p\) prepared with Hadamards. Compute the following target and guard bits starting from zero:
\[
       y_i=a_i b_i=g_i(x),\qquad
       t_j=y_{2j-1}y_{2j}=h_j(y)\quad(1\le j\le q),\qquad
       w_j=t_1 t_{2j}\quad(1\le j\le d).
\]
Prepare a flag in \(|+\rangle\), apply \(\mathrm{CCZ}\) to the flag, \(w_j\) and \(t_{2j+1}\) for every \(j\), then Hadamard the flag and read its \(Z\). Each computational Toffoli is written as \(H\)-CCZ-\(H\) on its target. The flag can be prepared at any point before its CCZ gates. No target needs to be erased.

The displayed circuit uses \(4p+2q+2d+2\) Hadamards. In the two-path expansion the data and all computational targets are shared output bits. As in the previous note, each targeting Toffoli yields a difference multiplier times its defining equation, with a free duplicate. The shared final flag forces the phase-control difference to one, contributing one factor of two, and the duplicate flag-preparation bit contributes another. Thus excluding the \(p+q+d\) target duplicates as well leaves the phase
\[
 u\cdot(y+g(x))+v\cdot(t+h(y))+
             z\cdot(w+(t_1 t_{2j})_{j=1}^d)+\sum_{j=1}^d w_jt_{2j+1}
\]
with normalization exponent \(3p+q+d\). The \(w_j\) and the original odd \(t_{2j+1}\), \(1\le j\le d\), are all cubic radical directions. Summing each such pair imposes \(t_{2j+1}=z_j\) and contributes 2. Renaming \(z_j\) to the new \(t_{2j+1}\) gives the exact affine Gaussian normal form
\[
       P=u\cdot(y+g(x))+v\cdot(t+h(y))+f(t),\quad
       f(t)=t_1\sum_{j=1}^d t_{2j}t_{2j+1},\quad
       h_{\rm eff}=3p+q,\quad m=4p+2q.                              \tag{4}
\]
To see terminality, the homogeneous cubic tensor is the direct sum on disjoint coordinates of volume forms on \((u_i,a_i,b_i)\), on \((v_j,y_{2j-1},y_{2j})\), and the tensor \(t_1\wedge\omega\) on \(t\), with \(\omega\) nondegenerate on the remaining \(2d\) directions. Every volume form has zero radical; in the last summand a contraction first tested on the remaining directions forces its \(t_1\) coefficient zero, and then testing against the \(t_1\) axis forces all remaining coefficients zero. Hence the full radical is zero. By the [affine Gaussian normal-form theorem](FactorCubicGaussianReduction.md) there is no different affine Gaussian reduction with a smaller space.

In (4) supply \(Z=\operatorname{span}(u,v)\), \(Y=\operatorname{span}(y,t)\) and free \(x\). There is no nondegenerate quadratic part on \(Z\), and the two-round flag solves \(y=g(x)\) followed by \(t=h(y)\). The phase after substitution has degree at most twelve, and (3) has scale one because \(m-h_{\rm eff}=p+q=\dim Y\). It is not necessary for an intervening phase to be cubic. For this family the exact readout is also elementary: each \(t_j\) is the AND of four distinct uniform data inputs, the \(t_j\)'s are independent, and for \(a=1/16\) the expectation is
\[
               (1-a)+a(1-2a^2)^d\ge 15/16.
\]
Thus the comparison is meaningful at the standard bounded-error decision gap. It does not rely on an exponentially small physical expectation.

## 4. Every one-round constant-coefficient pairing has a deficit here

The claim is about **all** choices of \(Z\) in (4) for the [previous single-batch theorem](FactorFunctionalGaussianPath.md), not just the displayed multipliers. It remains true under arbitrary affine reparametrization of this normal form. Let \(D=p+q=m-h_{\rm eff}\). We prove
\[
                       D-r-k\ \ge\ \left\lceil\frac{q+1}{6}\right\rceil . \tag{5}
\]

Let \(S\) denote the \(2D\) coordinates \((u,y,v,t)\), forgetting data \(x\), and let \(B_0\) be the bare symplectic quadratic polarization pairing \(u\) with \(y\) and \(v\) with \(t\). For any subspace \(W\) with \(T(W,W,M_{\rm dir})=0\), its projection on each volume-form triple has dimension at most one. On the \(t\) summand, if its projection has a vector with \(t_1=1\), every vector there with \(t_1=0\) is zero: contract that pair against the remaining directions and use nondegeneracy of \(\omega\). Otherwise \(t_1=0\) throughout and the projection is isotropic for \(\omega\), hence of dimension at most \(d=(q-1)/2\). The cubic phase of each summand is linear on such a projected space: the volume-form case or \(t_1\ne0\) case has dimension at most one, and when \(t_1=0\) its phase vanishes. It follows that the polar form on \(Z\) is \(B_0|_Z\). Also for each \(u\in R\), \(y'\in{\cal C}\) in the notation of the first note, their span meets the same isotropy condition by definition, so the mixed second difference used to define \(k\) is \(B_0(u,y')\). Its value is independent of the basepoint.

In the middle volume triples \((v_j,y_{2j-1},y_{2j})\), let \(a'\) denote the number on which \(R\) has nonzero projection; each projection is a line. Write \(b'=\dim\pi_t R\). For every activated middle triple, the projection of \({\cal C}=\{z:T(R,z,M_{\rm dir})=0\}\) must stay in that same line, losing two dimensions on these coordinates. On the \(t\) coordinates, if \(\pi_t R\) contains a vector with \(t_1=1\), then \(b'=1\) and the allowed projection of \({\cal C}\) is in its line, by the same symplectic test. If \(b'>0\) and \(t_1=0\) throughout \(\pi_t R\), the allowed projection has \(t_1=0\) and is \(\omega\)-orthogonal to a \(b'\)-dimensional space, so loses at least \(b'\) dimensions. If \(b'=0\), impose no loss. Since these coordinate blocks are disjoint,
\[
                        \dim\pi_S{\cal C}\le 2D-2a'-b'.
\]
The \(2r\) nondegenerate directions in \(Z\subseteq {\cal C}\) and \(k\) independent paired directions in \(R\) and \({\cal C}\) together give \(B_0\)-rank at least \(2(r+k)\) on a subspace of \({\cal C}\). Indeed, remove interactions with the \(2r\)-block by row/column elimination; the remaining paired block has a zero \(R\)-corner and invertible cross pairing, so is nondegenerate regardless of its other corner. As \(B_0\) depends only on coordinates \(S\), this gives
\[
                             D-r-k\ge a'+b'/2.                       \tag{6}
\]

For a second bound, \(r\le \dim\pi_{(y,t)}Z\le \dim\pi_y Z+d\), since the kernel of that projection is a \(B_0\)-isotropic subspace and the \(t\)-projection bound just proved is \(d\). Put \(R_0=R\cap\ker\pi_{(y,v,t)}\). It loses at most \(a'+b'\) dimensions in \(R\). Pairing on \(R_0\) uses only its \(u\)-projection, which annihilates \(\pi_y Z\) because \(R\) is radical for \(B_0|_Z\). Hence this part of the cross pairing has rank at most \(p-\dim\pi_y Z\), and \(k\le p-\dim\pi_y Z+a'+b'\). Combining the \(r\) and \(k\) bounds yields
\[
                             D-r-k\ge (q+1)/2-a'-b'.
\]
Now \(a'+b'\le 2(D-r-k)\) by (6). This proves (5).

The same bound applies if a proposed one-round procedure uses only a subset of the radical equations to solve its targets with constant coefficients while leaving other equations nonlinear in those targets. Keep a nondegenerate complement of the original radical and **only** the selected independent radical directions as the new \(Z\). The Gaussian half-rank is unchanged. The selected equations' fixed coefficients on the target directions mean all mixed third differences involving one selected direction and one target direction are zero on the old complement; they are also zero in the old \(Z\) directions by its two-slot hypothesis. Thus the new \({\cal C}\) contains those target directions and its cross pairing attains at least the claimed solve rank. Bound (5) applies to that new \(Z\). This does not rule out solves with parameter-dependent inverse matrices, nonlinear changes of variables, different circuit descriptions, or other simulation methods.

## Relation and limits

The local Boolean substitution and Gaussian sum are standard [sum-over-paths rules](https://arxiv.org/abs/1805.06908), and [nonlinear relational analyses](https://doi.org/10.1145/3704873) use such rules in circuit simplification. The new search takes the linear span of frequency equations before each solve, recognizing an unspecified bounded-length target flag and paying all its ranks in the original quantum normalization. The example proves an all-fibres lower bound on the **single-round parameter**, not a runtime lower bound for the circuit and not a barrier to every path rewrite. The open \(P=BQP\) question still requires a uniform route obtaining usable multiplier/target spaces and a sufficiently small final normalization defect for general bounded-error circuits.

Run the finite checker in ordinary Python, not with -O. It exercises hidden-coordinate scheduling, exact quantum amplitudes and normalizations, and the middle/terminal projection bounds. The general theorem is the proof above.
