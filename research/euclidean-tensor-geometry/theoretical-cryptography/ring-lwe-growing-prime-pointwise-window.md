# The fixed-row forward uniform window at every growing prime

Let the odd prime modulus grow, possibly so slowly that the fine grid phase still affects the answer and possibly through fully split primes. The known uniform-input forward mixture still has a sharp pointwise window. The proof does not bound the number of CRT ideals: it uses stability of normalized cyclotomic ideal lattices to control every CRT sector, with a smaller base field only in the slowly growing case.

This is a statistical statement for a specified forward distribution, with a uniform input prior, independent uniform public rows, and spherical wrapped Gaussian noise. No unknown-input recovery, practical inference procedure, hardness claim, or concrete parameter study is included.

## 1. Model and statements

Take \(n\to\infty\) dyadic, a sequence of odd primes \(q=q_n\to\infty\), and a fixed integer \(\ell\ge2\). Put \(R=(\mathbb F_q)[X]/(X^n+1)\) and \(N=\ell n\). Given independent uniform public \(A_i\in R\), \(1\le i\le\ell\), let \(F_{A,t}\) be the coefficient-torus density obtained by adding independent identical scalar noise to \((A_i S/q)_i\), for the stipulated uniform input \(S\in R\). The scalar noise is \(f_t(y)=\sum_{j\in\mathbb Z}e^{-t j^2}e^{2\pi i j y}\). Put
\[
 \Theta(t)=f_t(0),\qquad
 G_t(y)=\prod_{i=1}^{N} f_{q^2t}(q y_i),\qquad
 D_A(t)=\|F_{A,t}/G_t-1\|_\infty,\qquad
 U(t)=q^{-n}\left(\frac{\Theta(t)}{\Theta(q^2t)}\right)^N.          \tag{1}
\]
Thus \(G_t\) preserves the actual grid phase. Write \(f=\operatorname{ord}_{2n}(q)\) for the common residue degree, \(g=n/f\) for the number of factors, and \(Q=q^f\) for their size. Let \(M_A\) be the cardinality of the kernel of the public linear map \(S\mapsto(A_iS)_i\). Then exactly
\[
    M_A=Q^Z,\qquad Z\sim\operatorname{Binom}(g,Q^{-\ell}),\qquad
    \mathbb E M_A=(1+(Q-1)Q^{-\ell})^g.                           \tag{2}
\]

**Theorem.** Uniformly for \(tq^{2/\ell}/\pi\) in any fixed compact subinterval of \((0,\infty)\),
\[
 \mathbb E_A |D_A(t)-M_A U(t)|
       \le C_{\ell,\mathrm{interval}}\frac{(\log n)^{3/2}}{\sqrt n}\,(1+U(t))
                                                                    \tag{3}
\]
for all sufficiently large \(n\) along the sequence. The absolute mean estimate used below is stronger:
\[
  |\mathbb E_A D_A(t)-(\mathbb E M_A)U(t)|
     \le \epsilon_n(1+U(t)),\qquad \epsilon_n=n^{-\omega(1)}.     \tag{4}
\]
Here \(n^{-\omega(1)}\) means smaller than every inverse power along the given prime sequence, uniformly in the stated heat range.

Let \(t_*(q)\) be the unique time at which \(\ell\log(\Theta(t)/\Theta(q^2t))=\log q\). It satisfies \(t_*(q)\sim \pi q^{-2/\ell}\). If \(t_n=t_*(q)\exp(2x/(\ell n)+o(1/n))\), then
\[
 D_A(t_n)\longrightarrow e^{-x}\quad\hbox{in probability}.        \tag{5}
\]
Centering here is at the exact \(t_*(q)\); the leading equivalence alone is not an \(o(1/n)\) approximation when \(q\) grows very slowly. At the same window,
\(\mathbb E D_A(t_n)=e^{-x}(1+(Q-1)Q^{-\ell})^g+o(1)\).
The mean multiplier need not be replaced by one on the basis of convergence in probability. If \(gQ^{1-\ell}\to0\), including when \(\ell\ge3\), (5) also holds in \(L^1\). If that expression has a positive limit \(\rho\) along a prime sequence, the limiting mean is instead \(e^{\rho-x}\); no existence of a special prime sequence is needed or asserted.

There is also an exact connection to Haar, without replacing the phase reference by Haar:
\[
 \|F_{A,t}-1\|_\infty=\Theta(q^2t)^N(1+D_A(t))-1.                 \tag{6}
\]
For example in (5), if \(n e^{-q^2t_n}\to\zeta<\infty\), the Haar error tends in probability to \(e^{2\ell\zeta}(1+e^{-x})-1\). If \(ne^{-q^2t_n}\to\infty\), (6) describes its divergent phase factor. At fixed \(tq^{2/\ell}/\pi>1\) separated from one, \(D_A(t)\) is smaller than any inverse power with probability \(1-n^{-\omega(1)}\), after any prescribed inverse power is chosen. This gives a uniformly accurate product evaluation of the given forward density in that range. For supplied rational \(t,y\), each factor of \(G_t\) can be evaluated to the required bits by its one-dimensional Fourier series, since \(q^2t\to\infty\); multiplication by \(q\) in its argument is charged only in the bit length. If the phase factor is also negligible at the requested accuracy, the reference is genuinely Haar to that accuracy. None of these statements recovers any input from an observation.

## 2. The exact CRT expansion

All Fourier coefficients of the unnormalized forward heat density are nonnegative: the uniform shift average retains exactly the characters of the annihilator of the given image. Thus \(F_{A,t}(0)-1=\|F_{A,t}-1\|_\infty\). The phase-normalized maximum is also at the origin, by the scalar Jacobi duplication argument in §2 of [the fixed-modulus pointwise note](ring-lwe-grid-pointwise-window.md), which is exact for every \(q\) and every fixed design. In brief, the conditional Gaussian digit law at any given phase is the reduction of an integer Gaussian about a shifted center; its characteristic-function modulus is at most that of the centered law. At phase zero all retained Fourier terms are positive. This gives
\[
 H_A(t):=\Theta(q^2t)^N D_A(t)
    =\sum_{\substack{v\in\mathbb Z^N\\0\ne v\bmod q\in C_A^\perp}}
          e^{-t\|v\|^2},\qquad
 B(t)=q^{-n}\Theta(t)^N,\qquad
 H_A(t)\ge M_A B(t)-\Theta(q^2t)^N .                              \tag{7}
\]
The last bound keeps just the \(M_A\) zero-shift terms in the positive primal average. These identities immediately give (6).

Let \(J_T\) be the ideal of vectors zero on CRT coordinates in \(T\subseteq[g]\). Its preimage lattice \(L_T\subset\mathbb Z^n\) in the coefficient basis has index \(Q^{|T|}=q^{\alpha n}\), with \(\alpha=|T|/g\). Define \(\Theta_{L_T}(t)=\sum_{v\in L_T}e^{-t\|v\|^2}\). The probability that a Fourier tuple \(v\) annihilates the random image is a product over CRT slots: in a slot with some nonzero \(v_i\), the contribution is \(Q^{-1}\), and otherwise it is 1. This uses the adjoint \(X\mapsto X^{-1}\) on the \(A_i\)'s, which preserves independent uniformity. Expanding each factor as \(Q^{-1}[1+(Q-1)\mathbf 1_{\text{all zero}}]\) gives
\[
 \mathbb E D_A(t)=
 \sum_{T\subseteq[g]}
       q^{-n}(Q-1)^{|T|}
       \left(\frac{\Theta_{L_T}(t)^\ell}{\Theta(q^2t)^N}-1\right).
                                                                    \tag{8}
\]
The subtraction removes exactly the all-zero-residue tuples, including integer multiples of \(q\). The term for \(T=[g]\) is zero. The term for \(T=\varnothing\) is \(U-q^{-n}\). Every summand is nonnegative, since \(q\mathbb Z^n\subseteq L_T\). Similarly, the exact expected contribution of any set of Fourier energies is an expansion with the same coefficients and nonnegative, energy-restricted sums over \(L_T^\ell\setminus(q\mathbb Z^n)^\ell\), before division by \(\Theta(q^2t)^N\).

For (2), a CRT slot is unconstrained in the kernel precisely when every \(A_i\) in that slot is zero. All these events are independent. Every root of \(X^n+1\) modulo an odd prime has order \(2n\), so \(Q\equiv 1\pmod {2n}\) and \(Q\ge2n+1\). In particular \(1\le\mathbb E M_A\le e^{1/2}\) uniformly, whereas \(\Pr(M_A\ne1)\le gQ^{-\ell}\to0\). These statements distinguish typical behavior from expectation.

## 3. An irreducible rotation gives stable lattice shapes

Every \(L_T\) is invariant under multiplication by \(X\), an orthogonal signed permutation of the coefficient basis. The determinant-normalized lattice
\(\Lambda_T=q^{-\alpha}L_T\) is **stable**: all its sublattices have covolume at least one in their spans. Its dual is stable as well. Here is a direct argument for both. For a rational lattice subspace \(V\), write \(d(V)=\det(\Lambda\cap V)\), \(d(0)=1\). Then
\[
                   d(V+W)d(V\cap W)\le d(V)d(W).                 \tag{9}
\]
Extend a basis of the intersection in each of the two primitive sublattices. Orthogonally projecting away that intersection, the volume of the concatenated bases is at most the product of their two projected volumes; saturating their sum in \(\Lambda\) can only decrease the covolume. This gives (9). Let \(\mu\) be the minimum of \(d(V)^{1/\dim V}\) over nonzero rational subspaces. It is attained: in each rank the corresponding exterior product is a nonzero vector of a discrete exterior lattice. Choose a minimizer of maximal dimension. If \(W\) is its image under rotation, \(W\) is also a minimizer. In (9) the lower bound from \(\mu\) for the product equals its upper bound; hence \(V+W\) is a minimizer. By maximal dimension \(V=W\). Since \(X^n+1\) is irreducible over \(\mathbb Q\) in dyadic degree, the invariant rational subspace is the entire space, of determinant one. Orthogonality gives the same invariance, and the same irreducible rational action in a rational lattice basis, for the determinant-one dual. This proves the stability assertion.

We use [Regev–Stephens-Davidowitz, *A Reverse Minkowski Theorem*](https://annals.math.princeton.edu/2024/199-1/p01). In the heat notation here it gives \(\Theta_\Lambda(a_d)\le3/2\) for a stable rank-\(d\) lattice with \(a_d=\pi[10(\log d+2)]^2\). Also \(\lambda_1(\Lambda)\ge1\). Hence for \(u\ge2a_d\),
\[
    \Theta_\Lambda(u)-1\le\tfrac12 e^{-u/2}.                      \tag{10}
\]
For \(0<u\le a_d\), Poisson and monotonicity of the dual theta sum give
\(\Theta_\Lambda(u)\le(3/2)(a_d/u)^{d/2}\). Together with monotonicity, this gives the useful uniform weaker bound
\[
 \Theta_\Lambda(u)\le
          [C\log(2+d)\max(1,u^{-1/2})]^d.                       \tag{11}
\]
These bounds and Poisson apply to every ideal individually, whether principal or not.

For slowly growing \(q\) we also need \(d\) in (10)–(11) to depend on \(q\) rather than on \(n\). In fact all \(L_T\) split into repeated **orthogonal coefficient blocks** from one base of size at most \(q+1\). Take
\[
 n_0=\min\{n,2^{v_2(q^2-1)-1}\}\le q+1 .
\]
If \(n>n_0\), the residue degree doubles on doubling \(n\) from \(n_0\) onward, as follows from \(v_2(q^{2^j}-1)=v_2(q^2-1)+j-1\). Each irreducible factor at \(n_0\) therefore remains irreducible after substitution \(X\mapsto X^{n/n_0}\): its roots have the required exact order and its degree is already the common factor degree at \(n\). The ideals are the extensions of the base CRT ideals. The decomposition via the residue of each coefficient index modulo \(n/n_0\) consists of \(n/n_0\) unaltered Euclidean copies of the base preimage lattice. This applies also after determinant normalization and to the dual. In particular \(g\le q+1\) and \(\log Q\ge n\log q/(q+1)\). If \(n_0=n\), these last observations hold trivially.

## 4. The mean, including rare public kernels

Write \(w=tq^{2/\ell}/\pi\), restricted to a fixed positive compact interval. Fix \(\delta=1/(4\ell)\) and divide the CRT sets into
\[
 \text{near full: }\alpha\le1/\ell-\delta,\qquad
 \text{middle: }|\alpha-1/\ell|<\delta,\qquad
 \text{near zero: }\alpha\ge1/\ell+\delta.
\]
Labels “full” and “zero” refer to \(J_T\), not to the set \(T\). At the endpoints of the inequalities one may use the displayed non-strict assignment. For a near-full set, Poisson gives
\[
 \frac{\Theta_{L_T}(t)}{\Theta(t)^n}
   =Q^{-|T|}
       \frac{\Theta_{\Lambda_T^*}(\pi^2/(tq^{2\alpha}))}
            {\Theta(\pi^2/t)^n};                                \tag{12}
\]
the dual heat argument is at least a constant times \(q^{2\delta}\). For a near-zero set the primal heat argument \(tq^{2\alpha}\) has the same lower bound. The intermediate case uses (11):
\[
 \Theta_{L_T}(t)
 \le [C\log(2+n_0)]^n q^{\,n(1/\ell-\alpha)_+}.                  \tag{13}
\]
Indeed use the repeated base of size \(n_0\) (the full dimension also works for fast \(q\)). Its contribution to (8), even dropping the subtraction by 1, is at most
\[
 [C\log(2+n_0)]^{\ell n}\,
   q^{-n\min((\ell-1)\alpha,\,1-\alpha)} .
\]
The exponent fraction is bounded away from zero in the middle; \(n_0\le q+1\) makes the logarithm of the prefactor per coordinate \(o(\log q)\). The \(2^g\le2^n\) potential subsets do not change this conclusion. Thus the middle contribution is \(n^{-\omega(1)}\).

First suppose \(q\ge(\log n)^{20\ell}\). Now \(q^{2\delta}\ge(\log n)^{10}\), and (10) works even in the full \(n\) dimensions. Uniformly in near-full \(T\), (12) equals \(Q^{-|T|}(1+n^{-\omega(1)})\): also \(\Theta(\pi^2/t)^n=1+n^{-\omega(1)}\). The subtractions in those terms of (8) total at most \(2^g q^{-(1-1/\ell+\delta)n}\). Multiplying the near-full terms by \(U\), we obtain the partial sum of
\(\sum_T (Q-1)^{|T|}Q^{-\ell |T|}\), with error \(n^{-\omega(1)}(1+U)\). Extending to all \(T\) costs another such error since \(|T|/g\) in the omitted part is bounded below and \(Q^{g}=q^n\). The full sum equals \(\mathbb E M_A\). In the near-zero range the bracket in (8) is at most \(\Theta_{L_T}(t)^\ell-1=n^{-\omega(1)}\), including the all-zero ideal with bracket exactly zero. The sum of the associated coefficients is at most
\[
       \sum_{k=0}^{g}\binom gk Q^{-k}=(1+Q^{-1})^g\le e^{1/2}.
\]
This proves (4) in the fast case.

Suppose next \(q<(\log n)^{20\ell}\) but \(q\to\infty\). Put \(e_q=\exp(-c q^{2\delta})\) with an appropriate fixed \(c>0\). Since \(\log(2+n_0)\le\log(q+3)\), (10) on the base gives from (12) the upper bound \(Q^{-|T|}\exp(Cn e_q)\) in the near-full region. Its aggregate over nonempty near-full \(T\), relative to \(U\), is at most
\[
       \exp(Cn e_q)\bigl[(1+Q^{1-\ell})^g-1\bigr]
                              \le \exp[-c_1 n\log q/q]          \tag{14}
\]
for sufficiently large \(n\) along the sequence. To see this, \(\log Q\ge n\log q/(q+1)\), \(g\le q+1\), and \(e_q=o(\log q/q)\). This also gives \(\mathbb E M_A-1=n^{-\omega(1)}\). For near-zero \(T\ne[g]\), use the bound \(\exp(Cn e_q)\) on the bracket in (8) from the primal estimate. The corresponding coefficients sum to at most \((1+Q^{-1})^g-1\), giving the same suppression as in (14); the omitted full set has precisely zero contribution. The empty near-full set is exact, \(U-q^{-n}\). Thus (4) also holds in the slow case. Notice why one cannot simply use a dimension-\(n\) smoothing bound for slowly growing \(q\), or multiply a small base-block error by the number of blocks without comparing it to the ideal index gap.

## 5. The maximum itself: transferring an energy cut

Uniformly when \(U(t)\ge1\) in the given \(w\)-range, the part \(H_A^{\mathrm{tail}}(t)\) of (7) with
\[
       t\|v\|^2>t\,m_t+C_0\sqrt{n\log n},\qquad
       m_t=N\mathbb E_t k^2,\quad
       \Pr_t(k)=e^{-tk^2}/\Theta(t),
\]
satisfies
\[
                   \mathbb E H_A^{\mathrm{tail}}(t)/B(t)=O(n^{-3}).
                                                                    \tag{15}
\]
The Fourier-energy version of (8) is nonnegative term by term. In the slow case, all nonempty CRT subsets' total mass divided by \(B(t)\) is \(n^{-\omega(1)}\) by §4 and \(U\ge1\). For the empty set the tail is bounded by that for \(N\) independent \(t k^2\)'s. Their log moment-generating functions have uniformly bounded second derivative for \(|z|\le1/4\), since
\(\sum_k (t k^2)^j e^{-(1-z)t k^2}/\Theta(t)=O_j(1)\) for \(j=0,1,2\) and \(t\to0\), by comparison with the corresponding rescaled Gaussian integrals. Chernoff gives an arbitrarily large inverse power for large \(C_0\).

In the fast case the middle and near-zero sectors again have negligible whole mass divided by \(B(t)\). For each near-full \(T\), apply Chernoff directly to the lattice Gaussian in \(L_T^\ell\), without dropping its membership restriction. For \(0\le z\le1/4\), its moment-generating function of \(t\|v\|^2\) is
\[
                  \left(\frac{\Theta_{L_T}((1-z)t)}
                                   {\Theta_{L_T}(t)}\right)^\ell
                  =(1-z)^{-N/2}(1+n^{-\omega(1)}),               \tag{16}
\]
uniformly by (12) and (10) at both times. The independent scalar center \(t m_t=N/2+n^{-\omega(1)}\) here by differentiating one-dimensional Poisson; multiplying an exponential correction by \(N\) remains negligible. Take \(z\) of order \(\sqrt{\log n/n}\) to get the required tail. The combined near-full unrestricted contribution is \(O(B(t))\), as in §4. This proves (15).

Uniformly in the \(w\)-range, \(d\log(\Theta(t)/\Theta(q^2t))/d\log t=-1/2+o(1)\) by Poisson at the small argument and direct Gaussian tails at the large argument. Also \(|m_t'|=N\operatorname{Var}_t(k^2)=O(n/t^2)\). As in the fixed-parameter note, the function \(\log(\Theta(t)/\Theta(q^2t))\) is strictly decreasing from \(\log q\) to 0 by strict convexity of \(\log\Theta(e^s)\). The uniform Poisson estimates imply \(t_*(q)\sim \pi q^{-2/\ell}\), and the log derivative gives \(U(t_n)\to e^{-x}\) at the exact center in (5).

If \(U(t)<n^{-1}\), (4) and the bounded \(\mathbb E M_A\) already imply (3). Otherwise take \(\varepsilon=C_1\log n/n\) and \(t'=(1-\varepsilon)t\), with \(C_1\) large enough that \(U(t')\ge n^2\) by the log derivative. Positivity, (7) and (15) give
\[
 \frac{H_A(t)}{B(t)}
 \ge\frac{B(t')}{B(t)}
       e^{-(t-t')(m_{t'}+C_0\sqrt{n\log n}/t')}
 \left(M_A-U(t')^{-1}-\frac{H_A^{\mathrm{tail}}(t')}{B(t')}\right).
\]
The prefactor lies in \([1-O(n\varepsilon^2+\varepsilon\sqrt{n\log n}),1]\), since \((\log B)'=-m_t\), the mean decreases, and the above derivative bound controls its variation across the tilt. Thus the expected negative part of \(D_A/U-M_A\) is \(O((\log n)^{3/2}/\sqrt n)\). By (4) its signed expectation is \(n^{-\omega(1)}\) when \(U\ge n^{-1}\). Adding twice the negative part proves (3). Equation (2) now proves (5) and the assertions about means. For the large-heat side separated by a fixed factor, \((\log U)/N\) stays below a strictly negative constant by Poisson; (4) and Markov's inequality yield the stated uniform upper guarantee.

## 6. Scope and sources

The circular noise convention and dyadic coefficient coordinates are as in [Lyubashevsky–Peikert–Regev, *On Ideal Lattices and Learning with Errors over Rings*](https://sites.cc.gatech.edu/fac/cpeikert/pubs/ideal-lwe.pdf). The Fourier formula for unnormalized flatness is classical; see [Ling–Luzzi–Belfiore–Stehlé, *Semantically Secure Lattice Codes for the Gaussian Wiretap Channel*](https://arxiv.org/abs/1210.6673). [Debris-Alazard–Ducas–Resch–Tillich](https://arxiv.org/abs/2205.10552), §§3–4, study smoothing for classical random-code and lattice ensembles, including means of statistical distance, not the uniform pointwise profile of the specified negacyclic ensemble. [Gargava–Viazovska, *Mean Value for Random Ideal Lattices*](https://arxiv.org/abs/2411.14973) sample determinant-one ideal lattices in a different space; their averaging does not give the CRT expansion for the public linear design. The determinant inequality and reverse Minkowski theorem here are general lattice tools; new in this argument are their use for all CRT phases together and the exact kernel-corrected pointwise window without a prime-growth lower bound beyond \(q\to\infty\).

This differs from the [fixed-modulus pointwise theorem](ring-lwe-grid-pointwise-window.md), which relies on a nonvanishing finite-base scalar gap at fixed positive heat time, and from the [earlier growing-modulus statistical search-window note](ring-lwe-growing-odd-modulus-broad-threshold.md), which uses very broad noise and a different observable. Even when (6) becomes an exact asymptotic Haar profile, it is about a fully specified uniform-input forward law and a fixed number of rows, not a positive search or decision procedure for general Ring-LWE, unrestricted sample counts, or an alteration of the [PRSD quantum hardness reduction](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf). Composite growing moduli, variable \(\ell\), and general error shapes are not claimed. The checker tests generated finite CRT and lattice identities, not a replacement for the analytic argument.
