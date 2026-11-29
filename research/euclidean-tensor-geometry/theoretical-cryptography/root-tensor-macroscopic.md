# Macroscopic theta law and a subcritical smoothing interval for root-lattice tensors

Let \(\ell\ge4\) be fixed and \(n_i\ge2\). Put
\[
 F_{\boldsymbol n}=\bigotimes_{i=1}^{\ell} A_{n_i-1},\qquad
 \Lambda_{\boldsymbol n}=F_{\boldsymbol n}^*,\quad
 \Theta_{\boldsymbol n}(a)=\sum_{X\in F_{\boldsymbol n}}a^{\|X\|^2}.
\]
Here \(A_{n-1}\) is the integer zero-sum sublattice of \(\mathbb Z^n\). In array coordinates \(F_{\boldsymbol n}\) consists of the integer arrays with every coordinate line summing to zero; the squared norm is the sum of the entry squares. The equivalence follows by using the basis \(e_j-e_n\) on each axis: the entries away from the last coordinate in every axis uniquely determine all the others by the line equations. Suppose \(n_i/N\to\beta_i\in(0,\infty)\).

We give the full macroscopic variational formula for every fixed number of factors, including unequal side ratios, and a direct interval of true subcritical smoothing. The general case requires a weak regularity net for interactions on \((\ell-1)\)-dimensional coordinate faces. In contrast to the earlier three-axis calculation, an ordinary matrix operator-norm net does not apply.

## 1. Statements

Let \(I_0(t)=(2\pi)^{-1}\int_0^{2\pi}e^{t\cos\theta}\,d\theta\) and let
\[
 I(r)=\sup_{t\ge0}\{tr-\log I_0(t)\}, \quad 0\le r\le1,
 \qquad V_{\boldsymbol\beta}=\prod_i\beta_i.
\]
We use \(I(1)=+\infty\). For \(c>0\) put
\[
 M_{\boldsymbol\beta}(c)=
     \max_{0\le r_i<1}\left(2c\prod_i r_i-\sum_i \frac{I(r_i)}{\beta_i}\right),
 \qquad
 c_*(\boldsymbol\beta)=
     \inf_{0<r_i<1}\frac{\sum_i I(r_i)/\beta_i}{2\prod_i r_i}.
\]
Then
\[
                 \lim_{N\to\infty} N^{-(\ell-1)}
                    \log\Theta_{\boldsymbol n}(c/N)
                      =V_{\boldsymbol\beta} M_{\boldsymbol\beta}(c).     \tag{1}
\]
With the finite ratios \(n_i/N\) in place of \(\boldsymbol\beta\), the absolute error in (1), before taking the limit, is \(O((\log N/N)^{1/3})\) for ratios in a fixed compact positive interval and \(c\) in a bounded positive interval.

The transition is first order for all positive ratios: for \(c<c_*\) the unique scalar maximizer is the zero vector; at \(c=c_*\) there are precisely the zero vector and one strictly positive scalar maximizer; above it the latter branch is the unique maximizer. Thus the right derivative of the limiting log-theta at \(c_*\) is positive while the left derivative is zero. We give a one-variable description of the unequal-side optimizer below, as well as the exact phase gauges of the deterministic product-mean variational problem.

For the **unnormalized** theta, let
\[
 c_3^{\max}(\boldsymbol\beta)
    =\max_{\substack{T\subset\{1,\ldots,\ell\}\\ |T|=3}}c_*(\boldsymbol\beta_T)
\]
using the three-axis definition. For each fixed \(0<c<c_3^{\max}\), there is the quantitative bound
\[
                 \Theta_{\boldsymbol n}(c/N)-1
                   =O(N^{q-1-2^q}),\qquad q=\ell-3 .                     \tag{2}
\]
Here \(q\) denotes the number of remaining axes, not a modulus. For \(c>c_*(\boldsymbol\beta)\) the theta diverges by (1). Hence, for every fixed \(\varepsilon>0\),
\[
 -\log c_*(\boldsymbol\beta)
  \ \le\ \liminf(\pi\eta_\varepsilon(\Lambda_{\boldsymbol n})^2-\log N)
  \ \le\ \limsup(\pi\eta_\varepsilon(\Lambda_{\boldsymbol n})^2-\log N)
  \ \le\ -\log c_3^{\max}(\boldsymbol\beta).                              \tag{3}
\]
This is an interval, not a claim that (1) itself supplies the smoothing cutoff.

## 2. Torus representation and the weak regularity net

Let \(X_i=\{1,\ldots,n_i\}\) and \(X_{-i}=\prod_{j\ne i} X_j\). Give all finite Cartesian spaces their uniform measures. Attach an independent uniform unit complex variable \(u_i(x_{-i})\) to each line. With \(B(z,a)=\sum_{j\in\mathbb Z}a^{j^2}z^j\), expanding and integrating gives
\[
  \Theta_{\boldsymbol n}(a)
        =\mathbb E_\mu\prod_{x\in\prod_i X_i} B\!\left(\prod_i u_i(x_{-i}),a\right),
\]
since character orthogonality on each line enforces exactly its zero sum. For \(a=c/N\), uniformly on the unit circle, \(B(z,a)>0\) for all sufficiently large \(N\) and \(\log B(z,a)=2a\operatorname{Re}z+O(a^2)\). Positivity follows from \(|B-1|\le2a+O(a^4)<1\) and reality by conjugation. So the log theta differs by \(O(N^{\ell-2})\) from the log partition function for the Hamiltonian
\[
 H(u)=\frac{2c}{N}\sum_x\operatorname{Re}\prod_i u_i(x_{-i}).
\]

For every array \(A\) on \(X_{-i}\), define
\[
 \|A\|_{\Box,i}
 =\sup\left|\mathbb E_{x_{-i}} A(x_{-i})
                       \prod_{j\ne i}g_j(x_{-\{i,j\}})\right|,
        \qquad |g_j|\le1.
\]
If \(A_i\) and \(B_i\) are disk-valued arrays, then telescoping the product and fixing \(x_i\) in the \(i\)-th summand gives
\[
 \left|\mathbb E_x\prod_i A_i(x_{-i})-\mathbb E_x\prod_i B_i(x_{-i})\right|
       \le\sum_i\|A_i-B_i\|_{\Box,i}.                                   \tag{4}
\]
The norms do not require a rank-one test in the original coordinates; each test function uses an entire codimension-two face.

For \(0<\delta\le1/2\), disk-valued arrays on \(X_{-i}\) admit a \(4\delta\)-net in this seminorm by **disk-valued representatives**, with log size at most
\[
           C_\ell \delta^{-2}\log(1/\delta)
                     \sum_{j\ne i}\prod_{h\ne i,j}n_h .                 \tag{5}
\]
Indeed start an \(L^2\) approximation with error \(R=A\). While \(\|R\|_{\Box,i}>\delta\), choose a witnessing product function with modulus at most one and adjust its phase and conjugation to have \(\operatorname{Re}\langle R,D\rangle>\delta\). Subtract \(\delta D\) from the residual; its squared \(L^2\) norm drops by at least \(\delta^2\). Initial norm at most one implies at most \(\lfloor\delta^{-2}\rfloor+1\) steps. Round the values of each of its factors into a finite disk net of mesh \(c_\ell\delta^2\). Each product changes in sup norm by at most \((\ell-1)c_\ell\delta^2\), and the accumulated rounded approximation by at most \(\delta\) in sup norm. The resulting finite description has log size (5). Its reconstructed array need not be bounded, so for each description attained by at least one disk-valued input, choose one such input as the representative. Any two with that description are within \(4\delta\) of each other in the seminorm, by the residual bound and rounding. Partition deterministically by a first covering representative, giving Borel cells. The seminorm balls are convex, so the mean of any distribution in one cell also lies within \(4\delta\) of its representative.

## 3. Variational upper and lower

For the lower bound, take a product tilt of the phases in each axis group maximizing mean-vector magnitude \(r_i\) in the positive real direction. The mean of \(e^{i\theta}\) under density proportional to \(e^{t\cos\theta}\) is \(I_0'(t)/I_0(t)\), which increases from zero to one, so each \(0\le r_i<1\) is attainable. Its relative entropy is \(I(r_i)\). Testing this distribution in the log-partition relative-entropy identity gives exactly \(N^{\ell-1}V_{\boldsymbol\beta_N}\) times the objective, for \(\beta_{N,i}=n_i/N\).

For the upper bound partition the phase arrays by the nets (5). In a nonzero cell use its normalized tilted law \(\rho\), proportional to \(e^H\) on that cell relative to the product law \(\mu\). Its log contribution is \(\mathbb E_\rho H-D(\rho\|\mu)\). If \(B_i(x_{-i})=\mathbb E_\rho u_i(x_{-i})\), both these means and each configuration in the cell lie within \(4\delta\) of the same representatives. By (4),
\[
       |\mathbb E_\rho H-H(B)|\le C_{\ell,c,\boldsymbol\beta_N}\delta N^{\ell-1}.
\]
No factorization of the tilted conditional law is assumed here. The relative entropy dominates the sum of its single-coordinate relative entropies against uniform, since \(\mu\) is product. Each is at least \(I(|B_i(x_{-i})|)\) by testing the real component in the direction of its mean. Thus for \(r_i=|B_i|\),
\[
 \frac{H(B)-D(\rho\|\mu)}{N^{\ell-1}V_{\boldsymbol\beta_N}}
   \le \mathbb E_x\!\left[2c\prod_i r_i(x_{-i})
                -\sum_i\frac{I(r_i(x_{-i}))}{\beta_{N,i}}\right]
   \le M_{\boldsymbol\beta_N}(c).                                      \tag{6}
\]
The pointwise bound in (6) works for unequal sides as well; it does not require a convexity reduction through an \(L^{\ell-1}\) norm. Summing over cells contributes at most \(O(\delta^{-2}\log(1/\delta)N^{\ell-2})\) to the log partition function. With \(\delta=(\log N/N)^{1/3}\), this and the \(O(\delta N^{\ell-1})\) energy error give the stated rate. For fixed bounded \(c\) and positive bounded ratios, maximizers stay uniformly below \(r=1\), because \(I(r)\to\infty\) there and the zero vector attains value zero. Thus \(M_{\boldsymbol\beta_N}(c)\to M_{\boldsymbol\beta}(c)\) by continuity on a compact common maximization domain. This proves (1).

## 4. The unequal-side transition and the phase gauges

Write \(R(t)=I_0'(t)/I_0(t)\) and \(q(t)=t R'(t)/R(t)\) for \(t>0\) (unrelated to the integer \(q\) of (2)). We use that \(q(t)\) decreases strictly from one to zero. To verify it, \(\log I_0\) has positive second derivative by the nonzero variance of \(\cos\theta\) under tilt, so \(R'>0\). Integration by parts in the circle integral gives \(R'=1-R/t-R^2\). Therefore \(q+1=t(1/R-R)\), and with dot derivative in \(\log t\),
\[
      \dot q=(q+1)-sq,\qquad s=t(1/R+R)
                                 =\sqrt{(q+1)^2+4t^2}.
\]
The Taylor series at zero gives \(R(t)=t/2-t^3/16+O(t^5)\), so \(\dot q<0\) initially. At a first zero of \(\dot q\), \(s\) has strictly positive dot derivative and \(\ddot q=-q\dot s<0\), contradicting a first approach from negative values. Hence \(q\) is strictly decreasing, and its limit must be zero: a positive limit forces the bounded \(R\) to grow as a positive power of \(t\) by logarithmic differentiation. The tilt concentration at \(\cos\theta=1\) gives \(R(t)\to1\). Also \(I(r)\to+\infty\) as \(r\uparrow1\) since \(e^{-t}I_0(t)\to0\) and \(I(1)=\sup_t(t-\log I_0(t))\).

All positive stationary points of the scalar objective must satisfy, for a common \(x>0\),
\[
    r_i I'(r_i)/\beta_i=x,\qquad
    c=C(x):=\frac{x}{2P(x)},\qquad P(x)=\prod_i r_i(x).
\]
The first equation uniquely determines \(r_i(x)\) by the increase of \(r_i I'(r_i)\) from zero to infinity. Set \(t_i=I'(r_i)\), so \(r_i=R(t_i)\), and
\[
       \kappa_i(x):=\frac{d\log r_i}{d\log x}=\frac{q(t_i)}{1+q(t_i)}.
\]
Each \(\kappa_i(x)\) decreases strictly from \(1/2\) to zero. Therefore \(C\) decreases and then increases, with exactly one turning point \(x_0\) where \(\sum_i\kappa_i=1\). It diverges at each end: near zero \(P(x)=\Theta(x^{\ell/2})\), and near infinity \(P(x)\to1\).

Along the path \(\boldsymbol r(x)\), the derivative of the scalar objective at fixed \(c\) has sign \(c-C(x)\), since the derivative equals \((2cP(x)-x)(d\log P/dx)\). Thus a solution on the decreasing branch cannot maximize, and the turning point cannot maximize either (the derivative stays nonpositive on both sides). At an upper-branch stationary point the value is \(J(x)=x-\sum_i I(r_i(x))/\beta_i\). Here \(J(0)=0\) by continuity and \(J'(x)=1-\sum_i\kappa_i(x)\), negative for \(x<x_0\), positive for \(x>x_0\) and tending to one. Hence there is exactly one positive zero \(x_*>x_0\). The only possible boundary maximizer is the zero vector, since any zero coordinate kills the product and \(I(r)>0\) for \(r>0\). This proves the phase statement with \(c_*=C(x_*)\), agreeing with the ratio definition, and the right derivative \(2V_{\boldsymbol\beta}P(x_*)>0\) follows by differentiation of the positive branch. In the balanced case all \(r_i(x)\) coincide, but no balancing assumption was needed.

For completeness, one can classify exact optimizers of the deterministic disk-valued **product-mean** objective used in (6), for \(c>c_*\). Pointwise equality forces the unique positive amplitudes \(r_i^*\) on every face and phases \(z_i(x_{-i})\) satisfying \(\prod_i z_i(x_{-i})=1\) at every tuple. Conversely those conditions suffice. The phase condition is equivalent to pairwise gauges
\[
       z_i(x_{-i})=\prod_{j>i}g_{ij}(x_{-\{i,j\}})
                   \prod_{j<i}g_{ji}(x_{-\{i,j\}})^{-1}.
\]
Necessity follows by fixing a basepoint on every axis and multiplicatively decomposing each \(z_i\) by inclusion–exclusion over the subsets \(S\subseteq[\ell]\setminus\{i\}\). The \(S\)-factor is the product of its basepoint-restricted values over \(T\subseteq S\), with exponents \((-1)^{|S\setminus T|}\). For each \(S\) the factors over \(i\notin S\) multiply to one by the original phase condition and the same inclusion–exclusion. When there is only one such \(i\) its factor is trivial; otherwise use the least index outside \(S\) as a pivot, connecting every other such factor to that pivot in \(g_{ij}\) with the appropriate sign. These factors depend only on \(S\subseteq[\ell]\setminus\{i,j\}\). Product cancellation gives the converse. This concerns equality in the deterministic variational objective, not a classification of all configurations under the torus Gibbs law.

## 5. What the smoothing interval uses

Fix a triple \(T\) with \(c<c_*(\boldsymbol\beta_T)\). For each fixed tuple on the other \(q=\ell-3\) axes, the slice in the triple is a three-axis line-balanced array. The fixed three-factor result [*Actual smoothing cutoff*, Theorem (2)](https://github.com/mxym/math/blob/2d725a6c273b8ab94b81ca1cd4c82a3d52833810/research/euclidean-tensor-geometry/theoretical-cryptography/triple-cyclotomic-smoothing-cutoff.md) shows that the mass of its nonzero choices at \(a=c/N\) is \(w=O(N^{-2})\).

Consider the pattern of nonzero such slices in the remaining \(q\)-axis grid. Each occupied line in that pattern has at least two points, or else a nonzero entry of its sole slice violates the corresponding line equation in the full array. Join grid vertices differing in exactly one coordinate. Every connected component of the occupied pattern separately has the same no-singleton-line property. Such a component has size at least \(2^q\): induct on \(q\), fixing the first coordinate to slice the component; at least two such slices occur and each nonempty slice satisfies the property in the other \(q-1\) coordinates. The grid has \(O(N^q)\) vertices and maximum degree \(D=O(N)\). Rooted connected sets of size \(s\) through a given vertex are at most \((4D)^{s-1}\), by using rooted ordered spanning trees (at most \(4^{s-1}\) shapes) and at most \(D\) choices per edge.

Ignoring remaining constraints after restricting to these occupied patterns only increases their mass, since all theta weights are nonnegative. For each admissible support pattern the upper weight is \(w\) per occupied slice. Summing over all subsets of candidate connected components of size at least \(2^q\), allowing overlaps in this bound, yields
\[
    \Theta_{\boldsymbol n}(c/N)
        \le \exp\!\left(\sum_{s\ge2^q}O(N^q)(4D)^{s-1}w^s\right)
        \le \exp(O(N^{q-1-2^q})).
\]
As \(q-1-2^q<0\), this proves (2). The rank-zero case is the empty pattern with theta weight one. Monotonicity with \(a=e^{-\pi s^2}\) now gives (3), while \(c>c_*\) gives divergence by (1). For \(\ell\ge4\) the interval has a genuine gap: evaluate the full ratio at its positive threshold optimizer. Dropping the non-triple costs and removing the non-triple factors from the denominator strictly decreases the ratio, yielding \(c_*(\boldsymbol\beta)>c_3^{\max}(\boldsymbol\beta)\). The intermediate unnormalized theta, including the actual fixed-\(\varepsilon\) cutoff for the higher-order tensors, is not decided here.

The true shortest squared norm of \(F_{\boldsymbol n}\) is \(2^\ell\), with exactly \(2\prod_i\binom{n_i}{2}\) shortest vectors. Indeed nonzero arrays have at least two nonzero slices along any axis, and by induction every one has at least \(2^{\ell-1}\) norm square. Equality has just two opposite minimal slices, so gives the signed alternating cube. Thus vanishing of the first shell alone is quantitatively much weaker than the subcritical statement (2).

If the \(n_i=p_i\) are distinct odd primes, \(\sqrt{\prod_i p_i}\,\Lambda_{\boldsymbol n}\) is the canonical cyclotomic integer lattice of conductor \(\prod_i p_i\). For one prime the Gram of \(1,\zeta_p,\ldots,\zeta_p^{p-2}\) under the trace metric is \(pI-J\), the Gram of \(\sqrt p\) times the projected coordinate basis of \(A_{p-1}^*\). The independent Galois coordinates for distinct primes make the trace Gram tensorize, and the product rings generate the full ring by the coprime conductors. This transfers the exact stated comparison; it does not imply a distribution claim for a concrete cryptosystem.

## Context and replay

The previous [three-factor macro calculation](https://github.com/mxym/math/blob/9e241e4d3f5a629ea956cc9b64eb83df50fa58cd/research/euclidean-tensor-geometry/theoretical-cryptography/triple-cyclotomic-macroscopic.md) gives the three-factor formula and the balanced scalar transition. The covering argument here is a weak hypergraph regularity construction of the kind used in [Lyall–Magyar, *Weak hypergraph regularity and applications to geometric Ramsey theory*](https://real.mtak.hu/142993/1/S2330-0000-2022-00061-3.pdf); the entropy decomposition is a standard variational method in nonlinear large deviations. We use a direct face-dependent norm because it controls exactly this product interaction and admits a net one order smaller than the full phase entropy. The three-factor smoothing theorem is a necessary input only for (2)–(3), not for (1) or the scalar classification. All results concern pure lattice theta and smoothing with fixed side ratios, not inverse inference, algorithms or schemes.

Run `python3 verify_root_tensor_macroscopic.py` for finite line-balance/shell/polymer checks and numerical checks on the scalar transition, not a substitute for the analytical proof.
