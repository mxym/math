# Quantitative ordered Gaussian fluctuations for fixed-locality observables

Consider any list \(H_1,\ldots,H_p\) of Hermitian, at-most-\(k\)-local observables on bounded-dimensional sites, in a common product reference \(\rho\). The observables may be spatially dense, noncommuting, unrelated to one another, and of unequal or zero variance. The list length need not be fixed. Let
\[
    A_j=H_j-\operatorname{Tr}(\rho H_j)I,\quad
    f_j=\sqrt{\operatorname{Tr}(\rho A_j^2)},\quad
    \lambda_j=\max_i\sum_{X\ni i}\|h_{j,X}\| ,
\tag{1}
\]
with full local incidence as in [the single-observable law](FactorFixedLocalityGaussianLaw.md). For signed real durations \(t_j\), define
\[
   T=\sum_j|t_j| f_j,\quad D=\sum_j|t_j|\lambda_j,\quad
   G_{j\ell}=\operatorname{Tr}(\rho A_j A_\ell),\quad
   Q(t)=\sum_j t_j^2 f_j^2+2\sum_{j<\ell}t_j t_\ell G_{j\ell}.
\tag{2}
\]
In particular \(G\) is a Hermitian Gram matrix and \(\operatorname{Re}Q(t)=t^T\operatorname{Re}G\,t\ge0\).

**Theorem.** There is a constant \(C=C_{d,k}\), independent of the list length and of all the particular terms, for which
\[
 \left|\operatorname{Tr}\!\left(\rho\,e^{it_1A_1}\cdots e^{it_pA_p}\right)
                         -e^{-Q(t)/2}\right|
      \le C e^{CD}\left[TD(1+T)+D^2(1+T)^2\right] .
\tag{3}
\]
For bounded total source \(T\) and \(D\to0\) this is a quantitative ordered quasi-free law. The imaginary part in the strict upper triangle of \(G\) is essential: it records the order of noncommuting factors, not a joint classical distribution of their spectral outcomes.

For polynomially described local terms and durations, \(Q(t)\) is computable via bounded-support product contractions. When the error bound in (3) is below a prescribed constant additive budget, this deterministically estimates the complex return matrix element in polynomial bit time. Uncentered phases can be restored from the known means. No accuracy for arbitrary output amplitudes, or full joint measurements of noncommuting observables, is inferred. This does not resolve P versus BQP.

## 1. Cross-commutator estimate with unequal variances

Assume first \(\rho=|u\rangle\langle u|\) is pure and product. Use the same relative excitation count \(M\) for all the observables. For each \(j\), use the decomposition (3) in the single-observable law,
\[
         A_j=C_j+C_j^\dagger+R_j,\qquad
 C_j^\dagger u=R_j u=0,\qquad \|C_j u\|=f_j .
\tag{4}
\]
Let \(C_j=\sum_Y |w_{j,Y}\rangle\langle u_Y|\) as there; each \(w_{j,Y}\) has all of \(Y\) excited. Put \(b_j=C_j^\dagger\). The two families \(R_j\) and \(C_j\) have local incidences \(O(\lambda_j)\). Also
\([C_j^\dagger,C_\ell^\dagger]=0\): on disjoint supports pure creators commute, and on overlapping supports their product in either order is zero, because the second creation requires reference at an already created site. Then use adjunction.

We claim that
\[
        [b_j,A_\ell]=G_{j\ell}I+E_{j\ell},\qquad
        [R_j,A_\ell]=F_{j\ell},
\tag{5}
\]
where all the error operators, and their adjoints, obey
\[
 \|E_{j\ell}\xi\|,\ \|F_{j\ell}\xi\|
  \le C\left[(\lambda_j f_\ell+\lambda_\ell f_j)
                           \|(M+1)^{1/2}\xi\|
             +\lambda_j\lambda_\ell\|(M+1)\xi\|\right],
\tag{6}
\]
and likewise for the adjoints. This uses a full local incidence bound on each commutator and *a source bound for both it and its adjoint*.

For \([C_j^\dagger,C_\ell]\) the vacuum scalar is
\(\langle C_j u,C_\ell u\rangle=G_{j\ell}\). The nonvacuum part on \(u\) contracts a source \(w_{j,Y}\) with \(w_{\ell,Y\cup Z}\), leaving a nonempty support \(Z\). For the norm of the surviving vector at each \(Z\), apply the weighted Cauchy--Schwarz argument of (5) in the single-observable law, now with \(a_Y=\|w_{j,Y}\|\) and \(b_{Y\cup Z}=\|w_{\ell,Y\cup Z}\|\):
\[
   \left(\sum_Y a_Y b_{Y\cup Z}\right)^2
    \le g_\ell \sum_Y a_Y^2 b_{Y\cup Z},\qquad
      g_\ell=\max_i\sum_{W\ni i}\|w_{\ell,W}\|.
\]
Summing over nonempty \(Z\) gives a nonvacuum norm at most \(g_\ell f_j\). For the adjoint interchange \(j,\ell\), to obtain \(g_j f_\ell\). As before all contractions are over disjoint \(Y,Z\), and grouping by \(Z\) is orthogonal. The other commutator \([C_j^\dagger,R_\ell]\) kills \(u\), and its adjoint sends \(u\) to \(R_\ell C_j u\) with norm \(O(\lambda_\ell f_j)\) by the bounded-support sector estimate on sizes through \(k\).

Finally \([R_j,A_\ell]\) has zero vacuum scalar and its vacuum vector is \(R_j A_\ell u\), of norm \(O(\lambda_j f_\ell)\). Its adjoint gives the same source norm since both operators are Hermitian. Every commutator just used is a sum of overlapping local products of incidence \(O(\lambda_j\lambda_\ell)\): each summand on \(Y\) can overlap at most the sum of the other interaction weights incident on \(Y\), bounded by \(k\) times their maximum incidence. Terms have size at most \(2k\). Apply the centered sector estimate (4) of the single-observable law to the Hermitian real and imaginary parts of each commutator, after subtracting the exact scalar. Their sources are bounded by the just established forward and adjoint sources. Use finite bandwidth and the orthogonality of distinct inputs for a fixed output shift. This proves (6), without dividing by any \(f_j\).

## 2. Uniform control of inserted errors

Suppose \(\xi\) is obtained from the vacuum by any suffix of the ordered factors, with possibly a partial interval included at its beginning, at a common radial parameter \(s\in[0,1]\). The sum of absolute duration times source along its trajectory is at most \(sT\), and the corresponding incidence time at most \(sD\). The moment estimate (9) of the single-observable law can be applied segment by segment, without normalization: for \(p_0=1,2\), \(y_{p_0}=\langle(M+1)^{p_0}\rangle\) now has derivative bounded by
\[
                |y_{p_0}'|\le
                C\left[\lambda_j y_{p_0}
                      +f_j y_{p_0}^{1-1/(2p_0)}\right]
\]
per unit absolute physical duration of segment \(j\). The bound uses only the bandwidth and the local sector estimate, so the sign of a duration does not matter. Integrating the inequality for \(y_{p_0}^{1/(2p_0)}\), which is continuous at boundaries, gives
\[
        \|(M+1)^{1/2}\xi\|\le C(1+sT)e^{CsD},\qquad
        \|(M+1)\xi\|\le C(1+sT)^2 e^{CsD}.
\tag{7}
\]
The same applies if the suffix has an error operator to its left: only the ordinary unitary evolution *to its right* is used for this estimate. Nothing grows with the number of segments beyond their summed weighted durations.

## 3. A radial differential equation preserves the phase and avoids cancellation loss

Let \(U_j(s)=e^{ist_j A_j}\) and \(F(s)=\langle u,U_1(s)\cdots U_p(s)u\rangle\). In the \(j\)-th differentiated term insert \(i t_j A_j\) immediately **before** \(U_j(s)\). Split \(A_j=b_j+b_j^\dagger+R_j\).

Move \(b_j\) right through each \(U_\ell\) for \(\ell\ge j\) until it kills the right vacuum. The constant part of \([b_j,U_\ell]\) is \(i s t_\ell G_{j\ell}U_\ell\) by (5) and the integral commutator formula. Similarly move \(b_j^\dagger\) left through \(\ell<j\) until it kills the left vacuum. In this case \([U_\ell,b_j^\dagger]\) has constant part \(i s t_\ell\overline{G_{j\ell}}U_\ell=i s t_\ell G_{\ell j}U_\ell\), because \([A_\ell,b_j^\dagger]=[b_j,A_\ell]^\dagger\). The diagonal contribution happens once, and the off-diagonal contribution for \(j<\ell\) happens twice with the same order-sensitive coefficient \(G_{j\ell}\). For \(R_j\) move right until it kills \(u\); all its commutators have zero scalar, as in (5). A signed duration changes only the orientation of the integral, not the error estimate.

Thus the radial differential equation is
\[
                        F'(s)+sQ(t)F(s)=e(s).
\tag{8}
\]
An insertion error in a commutator with \(U_\ell\) is an integral over length \(s|t_\ell|\), bounded using (6)–(7) on the remaining suffix and norm-one unitaries on the left. Summing over the factors and the derivative indices, with
\[
 \sum_{j,\ell}|t_j t_\ell|(\lambda_j f_\ell+\lambda_\ell f_j)=2TD,\qquad
 \sum_{j,\ell}|t_j t_\ell|\lambda_j\lambda_\ell=D^2 ,
\]
gives
\[
       |e(s)|\le C s e^{CsD}
                     \left[TD(1+sT)+D^2(1+sT)^2\right].
\tag{9}
\]
Since \(\operatorname{Re}Q(t)\ge0\), the propagating factor
\(e^{-(s^2-v^2)Q(t)/2}\) for \(0\le v\le s\) has modulus at most one. Starting at \(F(0)=1\), integrating (8) with (9) gives (3). In particular signed durations, nearly canceling real covariance, and complex ordered phases do not create a reverse-damping instability. If \(T=0\), every evolved factor with nonzero duration fixes the vacuum after centering and the answer is exactly one.

For a mixed local product, use the usual local purification; this preserves every quantity in (1)–(2) and the ordered matrix element. The covariance entries are computable from one- and two-term overlaps of bounded support, including their complex phases. When the input data and durations are rational binary, the sums and phase reduction for restoring the uncentered means require only polynomial bit precision. One may use product Cauchy--Schwarz to bound \(|G_{j\ell}|\le f_j f_\ell\), so the centered exponent is well scaled at bounded \(T\). The real expression can be computed with error and clamped at zero if rounding produces a tiny negative quadratic form. No eigenvalue separation of \(G\) is needed.

As a simple order check, use qubit vacuum with
\(A_1=n^{-1/2}\sum_i X_i,\ A_2=n^{-1/2}\sum_i Y_i\). Here \(f_1=f_2=1,\ G_{12}=i\), and the ordered limit is
\(\exp[-(t_1^2+t_2^2)/2-i t_1 t_2]\), while interchanging the factors conjugates this extra phase. Separate marginal Gaussian laws would not determine that phase.

Ordered quasi-free limits are an established quantum central-limit phenomenon. Compare [Jakšić–Pautrat–Pillet, *A quantum central limit theorem for sums of IID*](https://web.ma.utexas.edu/mp_arc/c/09/09-187.pdf), and [Matsui, arXiv:math-ph/0202011](https://arxiv.org/abs/math-ph/0202011) for noncommuting operators in mixing spin chains. Here the new claim is a uniform finite-system estimate in terms of actual summed variance and local incidence actions for an arbitrary heterogeneous geometric-free list under a product reference. It is not a new quasi-free limit algebra or a result for general correlated inputs.

The accompanying finite checker verifies complex cross-commutator scalars and ordered signed Taylor identities using independent exact expansions of physical matrix products.
