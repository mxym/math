# Functional Gaussian elimination at the quantum path normalization

A quadratic sum over selected path directions can leave *nonlinear* support equations. If some of those equations solve uniquely for other path directions, their elimination saves normalization in addition to the usual Gaussian rank. This gives a deterministic bounded-error readout criterion not captured by the rank of any single common quadratic fibre.

## 1. Statement

Let \(M\) be an explicitly coordinatized binary linear or affine path space of dimension \(m\), and let \(P:M\to\mathbb F_2\) be an explicit Boolean polynomial of degree at most three. The value to estimate is
\[
                     A=2^{-h}\sum_{v\in M}(-1)^{P(v)} .
\]
In the [output-matched model](FactorJointCubicSlices.md), this is a basis-input \(Z\) expectation of a circuit over \(H,X,\mathrm{CNOT},Z,\mathrm{CZ},\mathrm{CCZ}\) with \(h\) Hadamards. The algebra below also allows a scalar path object obtained after exact reductions, where \(h\) is its adjusted normalization exponent. In either case \(h,m\) have magnitude polynomial in the explicit input size.

Write \(T\) for the trilinear third difference of \(P\). Suppose a subspace of directions \(Z\) is supplied such that \(T(Z,Z,M_{\rm dir})=0\); this is deterministically checkable. Fix any origin. The restriction \(q=P|_Z-P(0)\) is quadratic with alternating polar form of rank \(2r\); let \(R\) be its radical, of dimension \(s\). Define
\[
 \begin{split}
 {\cal C}&=\{y\in M_{\rm dir}:T(R,y,M_{\rm dir})=0\},\\
 {\cal B}:R\times{\cal C}&\longrightarrow\mathbb F_2,
              \quad {\cal B}(u,y)=D_uD_yP(0), \qquad
 k=\operatorname{rank}{\cal B}.
 \end{split}
\]
The ranks \(r,k\) and all spaces used here are independent of the chosen origin.

**Theorem.** For a rational absolute error \(0<\varepsilon<1\), there is a uniform deterministic estimate of \(A\) to error \(\varepsilon\), in bit time polynomial in the explicit input length, \(1/\varepsilon\), and
\[
                       \max(1,2^{m-h-r-k}).
\]
The new term is \(k\): it is the number of independent radical equations that can be solved along the full space of potential complementary directions \({\cal C}\). Given \(Z\), no particular complementary splitting or set of nonlinear solutions needs to be provided. The algorithm constructs these using binary linear algebra. In particular, \(m-h-r-k=O(\log N)\) suffices for deterministic polynomial-time fixed-gap readout. No claim is made that general BQP circuits admit such efficiently obtainable \(Z\).

## 2. Sum the quadratic fibre and then solve its support

The vanishing \(T(Z,Z,M_{\rm dir})=0\) guarantees that at any complement coordinates \(v=z+b\) one can write
\[
                  P(z,b)=f(b)+q(z)+\ell(b)\cdot z .
\]
To check this, choose a basis on \(Z\) and its complement: there are no cubic coefficients involving two different \(Z\) coordinates. Thus the quadratic-in-\(Z\) coefficients are fixed across the fibre. Each component of \(\ell\) has Boolean degree at most two and can be taken to vanish at \(b=0\). The polar form of \(q\) is origin-independent for the same reason.

Since \(R\subset Z\), \(Z\subseteq{\cal C}\). When \(u\in R,y\in{\cal C}\), the mixed second difference is independent of the basepoint because every third difference in \(u,y\) and another direction is zero. It is linear in each of \(u,y\) on those spaces by the additive difference identity and the same trilinear vanishing. In particular \({\cal B}\) is bilinear and kills \(Z\) in the second slot by definition of \(R\). Choose \(Y\le{\cal C}\) of dimension \(k\) mapping isomorphically onto its image in \(R^*\); then \(Y\cap Z=0\). Use binary elimination to select \(k\) independent equations in that image and a complement \(X\) to \(Z\oplus Y\) in \(M_{\rm dir}\).

Split \(Z=E\oplus R\), with \(E\) nondegenerate of dimension \(2r\) for the polar form of \(q\). There is no cross term between \(E\) and \(R\) in \(q\). Summing the \(E\) variables is completing the square: if \(e_0(b)\in E\) is determined by \(\operatorname{polar}_q(e_0,\cdot)=\ell_E(b)\), their contribution equals
\[
                \sigma\,2^r(-1)^{q(e_0(b))},\qquad \sigma\in\{1,-1\}.
\]
The constant sign is from the ordinary binary quadratic Gauss sum of \(q|_E\) and can be computed by Gaussian elimination. The exponent \(q(e_0)\) has degree at most four because \(e_0\) has degree at most two. The \(R\) sum is \(2^s\) on the support equations \(q|_R+\ell_R(b)=0\) in \(R^*\), and zero otherwise.

Now write \(b=y+x\) in the chosen complements. For each \(u\in R\), the change in its support equation between \(b=x\) and \(b=x+y\) is \({\cal B}(u,y)\). Consequently the \(k\) chosen equations solve **uniquely** for \(y=G(x)\), with \(G\) of degree at most two. The other equations become \(J(x)=0\), where \(J\) is a vector polynomial of degree at most two: these are linear combinations of the support equations at \(y=0\) and of \(G(x)\). Substituting \(G\) into \(f+q(e_0)\) gives a phase \(Q(x)\) of degree at most eight, including reductions \(x_i^2=x_i\).

There were \(m-(2r+s)-k\) free coordinates on \(X\). Thus this procedure proves the exact identity
\[
                 A=\sigma\, 2^{m-h-r-k}
                         \mathbb E_{x\in X}{\bf1}_{J(x)=0}(-1)^{Q(x)} . \tag{1}
\]
In particular the gain by solving the support is \(k\), not \(k/2\). The calculation tracks the original path normalization exactly. When there are no residual support equations it also gives a smaller scalar path polynomial with an exact dyadic factor. No promise is made that repeating the procedure preserves cubics or that different choices of \(Z\) are confluent.

The indicator in (1) is the normalized average of \((-1)^{t\cdot J(x)}\) over a uniform dual vector \(t\), which does not increase the degree past eight or add an exponential multiplier. [Viola's constant-degree polynomial generator](https://www.cs.columbia.edu/~viola/papers/d.pdf) gives a deterministic estimate by enumerating all seeds, with tolerance \(\varepsilon/\max(1,2^{m-h-r-k})\). One may evaluate the indicator directly at each sampled \(x\), with the Fourier expansion justifying the bias guarantee on its expectation with the sign. Dimensions, dyadic factors and monomial-support sizes, including the degree-eight substituted phase, have polynomial bit descriptions. This proves the bit-time bound; for standard decision gap \(\pm1/3\) one may use \(\varepsilon=1/6\).

## 3. A strict separation of the two normalization criteria

We exhibit an actual linear-size-in-data circuit family (quadratic size in the dense calibration option). The old maximal affine Gaussian normal form retains a cubic tensor of zero radical. Moreover **every** common quadratic fibre on that normal form leaves exponential Gaussian normalization, whereas the functional pairing resolves it at scale one. This is a separation of stated sufficient criteria, not a simulation lower bound.

Use \(d\) blocks of five data bits \(a_j,b_j,c_j,d_j,e_j\), prepared with Hadamards, and prepare a flag \(s\) in \(|+\rangle\). Per block compute into clean target bits
\[
                y_{1j}=a_jb_j,\quad y_{2j}=(a_j+b_j)c_j,\quad
                y_{3j}=d_je_j,\quad w_j=y_{1j}y_{2j}.
\]
Each use is one Toffoli on its target, written \(H\)-CCZ-\(H\). The parity control \(a_j+b_j\) uses CNOT before and after its Toffoli. Let \(\Xi\) be any explicit invertible binary \(d\times d\) matrix. Apply the sign \((-1)^{s w^{\mathsf T}\Xi y_3}\) by CCZ gates, then Hadamard the flag and read its \(Z\). The other bits, including the guards, need not be cleaned at output. The displayed path convention has \(13d+2\) Hadamards.

In the paired path sum the data bits and computed-target outputs \(y,w\) are shared by the output match. For a target \(y_i\), the two inner Hadamard variables occur as their sum \(u_i\) times \(y_i+g_i(x)\); for \(w_j\) the corresponding sum is \(v_j\) times \(w_j+y_{1j}y_{2j}\). Each complementary duplicate is a free radical variable. The duplicate flag-preparation variable is similarly free, and summing the shared final flag forces the difference of the flag-preparation bits to one, from the final \(Z\) sign. These exact affine Gaussian reductions leave
\[
 2^{-9d}\sum_{x,y,w,u,v}(-1)^{
 u\cdot(y+g(x))+v\cdot(w+y_1\odot y_2)+w^{\mathsf T}\Xi y_3}.
                                                                    \tag{2}
\]
Here \(\odot\) is coordinate product. The normalization counts \(4d\) free target duplicates, one free flag duplicate, and one flag-character factor of two.

In (2), both \(w\) and the original \(y_3\) are in the trilinear radical. Summing over them jointly imposes \(y_3=\Xi^{-1}v\) in the remaining quadratic phase and contributes \(2^d\). Rename the remaining \(\Xi^{-1}v\) back to \(y_3\); this is the affine Gaussian step, not a nonlinear substitution. One gets dimension \(11d\), normalization \(2^{-8d}\), and phase
\[
           P_{\rm red}(x,y,u)=u\cdot(y+g(x))+f_Y(y),\qquad
           f_Y(y)=\sum_j y_{1j}y_{2j}(\Xi y_3)_j .                   \tag{3}
\]
The cubic tensor of (3) has zero radical. Indeed, under the invertible coordinates \(A_j=a_j+b_j,\ B_j=b_j\) in data and \(\Xi y_3\) in \(Y\), its cubic part splits into, for each \(j\), two volume forms on separate triples and
\[
           A_j(u_{1j}B_j+u_{2j}c_j)
\]
on five distinct variables. In that five-space its tensor is the exterior product of \(A_j\) with a nondegenerate alternating form on the other four directions. Testing a contraction against two of those four first forces the \(A_j\) coefficient to vanish; testing against the \(A_j\) axis and the four directions then forces the rest to vanish. The other triples are nondegenerate in the same contraction sense. Thus (3) is the terminal [affine Gaussian normal form](FactorCubicGaussianReduction.md), up to coordinate changes. Its analytic density is at most \((11/32)^d\): restrict all three tensor slots to the \(Y\) space, where there are \(d\) separate three-dimensional volume forms. This restriction only increases analytic density. For one volume form the contraction is zero iff its first two vectors are dependent, of probability \(1/8+(7/8)(2/8)=11/32\).

Consider any fibre \(W\) with \(T(W,W,M_{\rm dir})=0\) in (3). Its projection to each independent \(Y\)-triple has dimension at most one, since two independent vectors of a volume form have a nonzero joint contraction. Thus its total \(Y\)-projection has dimension at most \(d\), and the quadratic polarization from \(u\cdot y\) on \(W\) has rank at most \(2d\). The \(Y\)-cubic and the disjoint \(u_{3j}d_je_j\) terms restrict linearly to \(W\) by the same projection argument. For each five-space above, if \(A_j\) is nonzero on the projection of \(W\), every projected vector with \(A_j=0\) has zero pairing with every one of the four symplectic directions, by contracting it against a vector with \(A_j=1\). Thus that projection has dimension at most one, and the whole corresponding phase on it is linear. Otherwise \(A_j=0\) throughout the projection, so the only possible nonlinear term of its phase is the quadratic \(u_{1j}B_j\) created by \(a_jb_j=(A_j+B_j)B_j=A_jB_j+B_j\). Its rank is at most two. Summing ranks bounds the total fibre polar rank by \(4d\). These rank assertions are affine-origin independent because \(T(W,W,M_{\rm dir})=0\).

For a criterion using only the quadratic fibre rank, \(r\le2d\) on every such choice, while \(m-h=3d\); the prefactor \(2^{m-h-r}\) is at least \(2^d\). In contrast, choose \(Z=\operatorname{span}(u)\) in (3). It satisfies the trilinear condition and \(r=0\). Its radical pairs with all \(3d\) independent \(y\) axes, giving \(k=3d\). Equation (1) has scale one and phase \(f_Y(g(x))\), identically zero because
\[
                   (a_jb_j)\big((a_j+b_j)c_j\big)=0
                         \quad \text{over binary inputs}.
\]
The signed expectation is exactly \(+1\). The construction demonstrates the difference even with dense invertible \(\Xi\), although it does not exclude independent circuit simplification.

## Sources and scope

The underlying functional substitution is a standard sum-over-paths identity, including the HH rule of [Amy](https://arxiv.org/abs/1805.06908) and the more general rewrite theory of [Vilmart](https://lmcs.episciences.org/13200). We do not claim nonlinear substitution itself, or circuit rewrite completeness, as new. The [joint quadratic fibres](FactorJointQuadraticFibres.md) method already charges the rank of the fixed quadratic form and rewrites its unsolved support as a low-degree indicator. Here binary linear algebra recovers all solvable cross directions for a given fibre, charges their rank *in addition* to the Gaussian half-rank in the original normalization, and proves a separation from the rank-only sufficient criterion even after maximal affine Gaussian preprocessing. This does not assert a separation from arbitrary path rewrites, an optimizer for \(Z\), or a proof of \(P=BQP\).

Run the accompanying checker with ordinary Python (without -O) for finite exact Gauss, support-solving, and normal-form tests. The uniform result is the proof above.
