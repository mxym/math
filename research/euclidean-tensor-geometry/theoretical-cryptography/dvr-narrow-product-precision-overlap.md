# Narrow Haar products over a complete DVR: full Smith law and sharp finite-precision overlap

Let \(\mathcal O\) be a fixed complete discrete valuation ring with finite residue field of size \(q\), and let \(\pi\) be a uniformizer. A supplied forward generator multiplies a finite sequence of independent Haar-entry matrices with endpoint dimensions \(n,n\) and internal widths \(w_i=n+a_i\). The number of factors may grow arbitrarily. Put
\[
 h(a)=q^{-a}/(q-1),\quad \nu_n=\sum_i h(a_i)\delta_{q^{-a_i}},\quad
 H_n=\nu_n([0,\infty)),\quad
 b_n=n-\min(n,w_1,w_2,\ldots).
\]
Write \(Z_n\) for the product and \(U_n\) for one square uniform Haar matrix. A Smith age is the valuation of an invariant factor; an identically zero slot has age \(+\infty\), not a finite age. As usual \(W_j=\prod_{k=1}^j(1-q^{-k})\), \(W_0=1\).

**Theorem.**

1. If \(H_n\) is bounded and \(\nu_n\Rightarrow\nu\), the whole Smith-column sequence of \(Z_n\) converges in total variation to a law determined by \(\nu\), even allowing internal widths below \(n\). Eventually \(b_n=b\) is fixed by \(\nu\), and the limiting Smith columns are eventually equal to \(b\). The finite-prefix laws are the [finite chain-ring kernels](chain-ring-matrix-product-width-laws.md); distinct width measures give distinct full laws. A uniform exponential tail on the *finite* ages allows taking an arbitrary increasing precision cap.
2. Suppose only that \(H_n\) is bounded and \(b_n=b\ge1\) is fixed. For **every** joint sequence \(n\to\infty\), \(e_n\to\infty\),
\[
 \boxed{\quad
 q^{b^2 e_n}\Bigl(1-d_{\rm TV}\bigl(
 \mathcal L(Z_n\bmod\pi^{e_n}),\mathcal L(U_n\bmod\pi^{e_n})\bigr)\Bigr)
                   \ \longrightarrow\ \frac{W_{2b}}{W_b^2}.
 \quad}                                                             \tag{1}
\]
There need not be a convergent width measure for this conclusion. At full DVR precision their TV is identically one, because the product has \(b\) zero slots almost surely whereas \(U_n\) has none.

These statements are only about independent uniform forward factors. Neither assumes entries drawn from another law, concerns inference from data, or gives a security claim.

## 1. The finite valuations stay tight even across rank drops

The generic rank after each width is the minimum dimension reached so far, almost surely. Indeed given rank \(r\) of the current partial matrix \(P\), put it in Smith form by invertible row/column changes. The next uniform factor stays independently Haar conditional on \(P\) after the corresponding change of basis. Omitting zero rows, the nontrivial part of the new matrix is
\[
                        \operatorname{diag}(\pi^{v_1},\ldots,\pi^{v_r})G
\]
with \(G\) uniform Haar of shape \(r\times w\). A Haar rectangular matrix almost surely has full possible rank: any specified square minor of maximal dimensionality has nonzero determinant almost surely, by the row elimination below (equivalently, by the nonzero polynomial and the nonatomic Haar law). This verifies the generic-rank assertion including zero widths.

Let \(V(P)\) denote the sum of the finite ages. It is the minimum valuation among the minors of size equal to the current generic rank, by Smith elimination. If \(w\ge r\), every nonzero maximal minor of the displayed matrix uses all \(r\) nonzero rows, so \(V\) increases exactly by the maximal-minor valuation of \(G\). If \(w<r\), choose just the first \(w\) rows of \(G\). That single minor gives
\[
    V(PG)\le \sum_{i=1}^w v_i+v(\det G_{[w]\times[w]})
                       \le V(P)+v(\det G_{[w]\times[w]}).             \tag{2}
\]
The initial valuation is zero. We used only nonnegativity of the old ages, not that the chosen rows minimize them. For \(w=0\) take the empty determinant valuation zero.

For a Haar \(r\times w\) matrix with \(w\ge r\), the maximal-minor valuation has the law \(\sum_{j=w-r+1}^{w}E_j\) with independent nonnegative geometric variables \(\Pr(E_j\ge s)=q^{-js}\). To verify it, the minimum first-row valuation has the law \(E_w\); a right invertible operation rotates it to a pivot \(\pi^{E_w}\) and zeros. All other rows remain independent Haar conditional on the first row. A nonzero maximal minor uses that pivot column and is the pivot times a maximal minor of the lower \((r-1)\times(w-1)\) block, giving the independent recursion. A fixed square submatrix in (2) is the case \(r=w\). Measurable choices of basis over the DVR, if needed for conditioning across stages, can be made by taking first minimum-valuation pivots in a fixed ordering and performing deterministic elimination.

For fixed \(0<\rho<1\),
\[
    \mathbb E q^{\rho E_j}=\frac{1-q^{-j}}{1-q^{\rho-j}},
             \qquad \log \mathbb E q^{\rho E_j}\le C_{\rho,q}\,q^{-j}
                      \quad(j\ge1).
\]
In a step \(w\ge r\), the logarithm of the factor for the conditional bound on \(q^{\rho V}\) is at most \(C q^{-(w-r)}\le Cq^{-(w-n)}\); in a step \(w<r\) the square bound in (2) gives a constant, also at most \(Cq^{-(w-n)}\). The latter uses \(w<r\le n\). Include the terminal square step separately, as \(a=0\). Iterating conditional expectations yields
\[
                 \mathbb E q^{\rho V(Z_n)}
                                \le \exp[C_{\rho,q}(1+H_n)].         \tag{3}
\]
In particular missing a finite age greater than the precision cap \(e\) has probability \(O_{\rho,q,\sup H_n}(q^{-\rho e})\) uniformly in \(n\). This is a tail bound for the finite ages only, not for the count of infinite ones.

## 2. Restoring the full Smith law

Under bounded \(H_n\), all offsets are bounded below. Each fixed offset eventually has its limiting integer multiplicity if \(\nu_n\Rightarrow\nu\), because \(q^{-a}\) is an isolated countable location away from zero and its mass is an integral multiple of \(h(a)\). There are only finitely many possible negative offsets; thus \(b_n\) stabilizes to the maximal forced deficit \(b\) (zero if none). For each fixed \(e\) the product modulo \(\pi^e\) is exactly the uniform chain-ring model of the [fixed prior theorem](https://github.com/mxym/math/blob/d85440c2bce4cbe97b4e16c65527168b5676c6cf/research/euclidean-tensor-geometry/theoretical-cryptography/chain-ring-matrix-product-width-laws.md). Its limiting law for the first \(e\) Smith columns is given there. These finite laws are compatible under reduction and have each column at least \(b\). They define a law on full nonincreasing sequences, and (3) makes it eventually equal to \(b\) almost surely: the chance column \(e+1\) is greater than \(b\) is at most a uniform \(O(q^{-\rho e})\), also in the finite-prefix limit. Thus the law is supported on a countable set of finite deviations from the constant sequence \(b\).

Reconstructing a complete sequence from its precision-\(e\) prefix by appending the constant \(b\) changes the law by at most that same tail probability. This is true for both the finite-\(n\) and limit laws once the generic deficit has stabilized. Take \(n\to\infty\) at fixed cap and then let the cap grow to obtain full Smith convergence in TV. For varying caps, the same truncation estimate is available uniformly, rather than requiring an a priori exchange of limits. The first column already identifies the width measure by the [field spectral theorem](finite-field-product-width-measure.md). The output distribution is bi-invariant under the endpoint general linear groups, and conditionally uniform on an entire Smith orbit; over the DVR use the unique invariant orbit probability arising from compact Haar actions. Thus TV comparisons reduce exactly to the Smith-column laws. Since a square Haar matrix is almost surely nonsingular over the fraction field, a product with a narrow width is singular at full precision in the strong measure-theoretic sense asserted above.

## 3. The square benchmark has a tilted hitting law down its Smith columns

Let \(X_s\) be the \(s\)-th Smith column of \(U_n\), starting at \(X_0=n\). The process is a time-homogeneous decreasing Markov chain: conditional on \(X_s=i\), the next column is the residue rank deficiency of a fresh square \(i\times i\) Haar matrix. To see this, eliminate a maximal unit pivot block over \(\mathcal O\) and divide the residual block by \(\pi\). Conditional on the residue matrix, the resulting residual has independent Haar entries because the Schur complement translates an independent uniform lift in \(\pi\mathcal O\) entrywise. Repeat at each cap. This is the same pivot argument used for finite chain rings, now iterated in the precision variable rather than the product depth.

Write \(K(i,j)\) for its transition. Counting a rank-\((i-j)\) matrix using two full rank factors gives
\[
           K(i,j)=q^{-j^2}\frac{W_i^2}{W_j^2 W_{i-j}},\qquad
                                  0\le j\le i.                      \tag{4}
\]
In particular \(K(b,b)=\rho_b=q^{-b^2}\). Let \(\tau_b\) be the first hitting time of \(b\), with the convention that it is infinite if the chain skips \(b\). Starting at \(i\), the weighted entrance mass is exactly
\[
 g_b(i):=\mathbb E_i[\rho_b^{-\tau_b}1_{\{\tau_b<\infty\}}]
       =\begin{cases}
          0,&i<b,\\[2mm]
          \displaystyle \frac{W_i^2 W_{2b}}{W_b^2 W_{i-b} W_{i+b}},
                                                        &i\ge b.
         \end{cases}                                                \tag{5}
\]
Here \(b\ge1\). For \(i=b\) the formula gives 1. For \(i>b\), the self-loop \(q^{-i^2}\) is strictly smaller than \(\rho_b\), so first-step decomposition after summing that geometric waiting time shows recursively that the expectation is finite and is uniquely specified by \(K g_b(i)=\rho_b g_b(i)\) and the boundary values. Substitute the proposed formula: after canceling common factors and writing \(j=b+k\), this equality is
\[
   \sum_{k=0}^{i-b}
        q^{-k(k+2b)}
        \frac{W_{i-b}W_{i+b}}{W_k W_{k+2b}W_{i-b-k}}=1 .
\]
This is precisely normalization of the rank probabilities for a uniform \((i-b)\times(i+b)\) residue matrix, indexed by its row deficiency \(k\). Thus (5) is exact, gives a uniform bound in \(i\) for fixed \(b\), and tends to \(W_{2b}/W_b^2\) as \(i\to\infty\).

For \(n>b\), let \(\xi_{n,b}\) be the finite measure on paths \(\gamma=(X_1,\ldots,X_{\tau_b}=b)\) that reach \(b\), weighting each path of length \(\tau\) by \(\rho_b^{-\tau}\) times its probability. Its total mass is \(g_b(n)\). The measures converge in TV to \(\xi_{\infty,b}\): the law of the first column \(X_1\) converges in TV by the classical square rank formula, and conditional on that first value \(i\) the weighted continuation is the same kernel for all \(n\), with total mass at most \(\rho_b^{-1}g_b(i)\) uniformly bounded. This is a positive finite kernel, so TV convergence of the input implies convergence of its image in total mass norm. The limit has total mass
\[
                          C_{q,b}=W_{2b}/W_b^2 .
\]

At precision \(e\), for each such path of length \(\tau\le e\), the probability of the capped benchmark profile obtained by appending \(b\)'s is exactly \(\rho_b^e\,\xi_{n,b}(\{\gamma\})\), since after first entry the path must self-loop at \(b\). Profiles with last column \(>b\) have aggregate probability \(O_q(q^{-(b+1)^2 e})\), uniformly in \(n\). One direct proof covers any \(j\ge1\): if \(X_e\ge j\) then the kernel modulo \(\pi^e\) contains a free rank-\(j\) direct summand, by Smith form. The number of such summands is \(\binom{n}{j}_q q^{(e-1)j(n-j)}\), since over each residue subspace lifts are graphs with \((e-1)j(n-j)\) uniform residue digits. The probability a fixed summand is annihilated is \(q^{-e n j}\). The Gaussian binomial is at most \(W_\infty^{-1}q^{j(n-j)}\), giving the asserted bound with \(j=b+1\). If \(j>n\), the event is empty. Thus \(\xi_{n,b}\) describes all normalized benchmark mass at last column at least \(b\), up to an exponentially smaller term. TV convergence of \(\xi_{n,b}\) implies uniform tightness of these weighted entrance paths as \(n,e\) grow.

## 4. Why all of that rare benchmark mass overlaps the product

Now fix \(b_n=b\ge1\) and \(\sup H_n<\infty\), without assuming a width-measure limit. With probability bounded below independently of \(n\), the preterminal product has generic rank \(n-b\) and all of its finite ages are zero. Indeed move through the widths, and at each step from current rank \(r\) require the fresh residue \(r\times w\) block to have rank \(\min(r,w)\). On that event the nonzero Smith ages remain zero. The single-step probability is \(\prod_{j=|r-w|+1}^{\max(r,w)}(1-q^{-j})\), with negative log at most \(C_q q^{-|r-w|}\). Since \(r\le n\), this is at most \(C_q q^{-(w-n)}\) when \(w\ge r\) and is bounded by the same expression when \(w<r\) (then \(w<n\)). Their product therefore stays above a constant depending only on \(q,\sup H_n\). The preterminal rank includes the narrow width and is exactly \(n-b\) on this event.

Conditional on this preterminal event, the final nonzero-row block is a uniform \((n-b)\times n\) Haar matrix, padded by \(b\) zero rows. Take any fixed entrance path \(\gamma\) from §3 ending at \(b\), and append \(b\)'s forever. Its finite part above \(b\) is the valid row-deficiency column sequence of a rectangular matrix with difference \(b\) between its column and row dimensions. The chance of this exact finite-age profile in the terminal block is bounded below by a positive constant for all sufficiently large \(n\): its first row deficiency \(X_1-b\) has positive limiting rectangular rank probability by the usual field formula, and the subsequent prescribed finite sequence is obtained by pivoting, dividing by \(\pi\), and repeating on the residual \(i\times(i+b)\) matrix. All these finite-rank choices have positive probabilities; when the translated sequence reaches zero, every later finite column is zero automatically. Thus the full product's probability of this profile, and in particular of its cap at any \(e\ge\tau\), is bounded below by a number \(c(\gamma)>0\) independent of \(n,e\).

The capped product has \(X_e\ge b\) almost surely by its generic rank. Since Smith orbits are sufficient, \(1-\mathrm{TV}\) is the sum of minima of the two capped profile probabilities. It is at most the benchmark probability \(X_e\ge b\). By §3 this, divided by \(\rho_b^e\), tends to \(C_{q,b}\) along any joint \(n,e\to\infty\): restrict the weighted measure to \(\tau\le e\), use its TV convergence, and discard \(X_e>b\) by the union bound. For the reverse bound choose a finite set of paths carrying mass within \(\eta>0\) of the total \(\xi_{\infty,b}\) and take \(e\) greater than their lengths. For each such path the product's mass stays above \(c(\gamma)>0\), but the benchmark's mass is \(\rho_b^e\xi_{n,b}(\gamma)\to0\). Thus their minimum equals the benchmark's contribution for all large \(n,e\). Their normalized sum tends to at least \(C_{q,b}-\eta\) by entrance-measure convergence. Let \(\eta\downarrow0\) to prove (1). This step shows why the multiplicative constant does not depend on the locations or multiplicities of narrow layers, provided the total width mass is bounded and the forced deficit \(b\) is fixed.

## Sources and replay

- The single-matrix local Smith and determinant laws are classical; see [Evans](https://www.sciencedirect.com/science/article/pii/S0304414902001874), [Fulman–Kaplan](https://arxiv.org/abs/1803.03722), and [Wang–Stanley](https://doi.org/10.1137/16M1098140). The residue rank law used in (4) and its tight limit are the setting of [Fulman–Goldstein](https://arxiv.org/abs/1211.0504). The new statement here is not the single-matrix count or Smith pivot process: it is the product under arbitrary bounded width mass with permanent generic deficiency, including the **joint** large-\(n\), large-precision overlap constant in (1).
- The fixed precursor [chain-ring width law](chain-ring-matrix-product-width-laws.md) treats every finite cap but excludes narrow widths in its full-DVR statement. Formula (2) treats rank drops and supplies the needed uniform cap removal. The entrance weighting and common profile mass comparison are separate from that precursor.
- Run the adjacent standard-library checker for exact finite-field transition, entrance eigenfunction, finite-cap direct summand and overlap instances. They do not replace the limiting tightness and support arguments.
